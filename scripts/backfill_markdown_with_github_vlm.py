#!/usr/bin/env python3
"""Backfill missing markdown files using a VLM via GitHub Models API.

Workflow:
1. Read the list of OCR .txt files without markdown from ocr/markdown/txt_without_markdown.txt.
2. For each missing basename, find docs/<basename>.pdf.
3. Render PDF pages to images and query a vision-capable model through GitHub Models API.
4. Save generated markdown to ocr/markdown/<basename>.md.
5. Recompute missing markdown list by comparing ocr/*.txt and ocr/markdown/*.md.

Environment:
- GITHUB_TOKEN: required for GitHub Models API authentication.

Example:
  python3 scripts/backfill_markdown_with_github_vlm.py \
      --model openai/gpt-4.1 \
      --batch-pages 2
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


API_BASE = "https://models.inference.ai.azure.com"
CHAT_COMPLETIONS_PATH = "/chat/completions"

SYSTEM_PROMPT = (
    "You are an expert document transcription model for historical technical PDFs. "
    "Extract all visible text faithfully and return clean Markdown only. "
    "Preserve section hierarchy, equations, tables (as Markdown tables when feasible), "
    "lists, figure captions, and page markers. "
    "Do not summarize. Do not omit content intentionally. "
    "If a token is unreadable, keep best guess and add [unclear]."
)


def parse_args() -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Backfill markdown via GitHub Models VLM")
    parser.add_argument("--repo-root", type=Path, default=repo_root)
    parser.add_argument("--ocr-dir", type=Path, default=repo_root / "ocr")
    parser.add_argument("--docs-dir", type=Path, default=repo_root / "docs")
    parser.add_argument("--markdown-dir", type=Path, default=repo_root / "ocr" / "markdown")
    parser.add_argument(
        "--missing-list",
        type=Path,
        default=repo_root / "ocr" / "markdown" / "txt_without_markdown.txt",
    )
    parser.add_argument("--model", default="openai/gpt-4.1")
    parser.add_argument("--batch-pages", type=int, default=2)
    parser.add_argument("--max-pages", type=int, default=120)
    parser.add_argument("--dpi", type=int, default=170)
    parser.add_argument("--max-files", type=int, default=0, help="0 means no limit")
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing markdown files if present.",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help="Skip files where markdown already exists (default behavior).",
    )
    parser.add_argument("--sleep-seconds", type=float, default=0.5)
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument(
        "--auto-lfs",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Automatically fetch Git LFS-backed PDFs when pointers are encountered.",
    )
    parser.add_argument(
        "--fallback-from-txt",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Create markdown from ocr/*.txt when PDF cannot be fetched/read.",
    )
    return parser.parse_args()


def load_pdf_renderer() -> object:
    try:
        import fitz  # type: ignore
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError(
            "PyMuPDF is required. Install with: pip install pymupdf"
        ) from exc
    return fitz


def read_missing_txt_list(missing_list: Path, ocr_dir: Path, markdown_dir: Path) -> list[str]:
    if missing_list.exists():
        lines = [line.strip() for line in missing_list.read_text(encoding="utf-8").splitlines()]
        return [line for line in lines if line and line.lower().endswith(".txt")]

    txt_basenames = {p.stem for p in ocr_dir.glob("*.txt")}
    md_basenames = {p.stem for p in markdown_dir.glob("*.md")}
    return sorted(f"{name}.txt" for name in txt_basenames if name not in md_basenames)


def is_git_lfs_pointer(path: Path) -> bool:
    if not path.exists() or not path.is_file() or path.stat().st_size > 8192:
        return False

    try:
        raw = path.read_bytes()
    except OSError:
        return False

    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return False

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) < 3:
        return False

    return (
        lines[0] == "version https://git-lfs.github.com/spec/v1"
        and lines[1].startswith("oid sha256:")
        and lines[2].startswith("size ")
    )


def ensure_pdf_materialized_from_lfs(pdf_path: Path, repo_root: Path) -> None:
    if pdf_path.exists() and not is_git_lfs_pointer(pdf_path):
        return

    try:
        rel_path = pdf_path.relative_to(repo_root).as_posix()
    except ValueError as exc:
        raise RuntimeError(f"PDF path is outside repo root: {pdf_path}") from exc

    cmd = ["git", "lfs", "pull", "--include", rel_path, "--exclude", ""]
    try:
        result = subprocess.run(
            cmd,
            cwd=repo_root,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
    except FileNotFoundError as exc:  # pragma: no cover
        raise RuntimeError("git is not available on PATH") from exc

    if result.returncode != 0:
        stderr = (result.stderr or "").strip()
        stdout = (result.stdout or "").strip()
        details = stderr if stderr else stdout
        raise RuntimeError(f"git lfs pull failed for {rel_path}: {details}")

    if not pdf_path.exists() or is_git_lfs_pointer(pdf_path):
        raise RuntimeError(f"Git LFS pull completed but PDF is still unresolved: {pdf_path}")


def make_markdown_from_txt(txt_path: Path, stem: str) -> str:
    text = txt_path.read_text(encoding="utf-8", errors="replace").strip()
    if not text:
        return ""

    return (
        f"# {stem}\n\n"
        "_Fallback markdown generated from OCR text because source PDF could not be accessed via Git LFS._\n\n"
        "```text\n"
        f"{text}\n"
        "```\n"
    )


def render_pdf_pages_to_png_b64(pdf_path: Path, fitz_mod: object, dpi: int, max_pages: int) -> list[str]:
    zoom = dpi / 72.0
    matrix = fitz_mod.Matrix(zoom, zoom)
    b64_images: list[str] = []

    doc = fitz_mod.open(pdf_path)
    try:
        total_pages = min(doc.page_count, max_pages)
        for page_index in range(total_pages):
            page = doc.load_page(page_index)
            pix = page.get_pixmap(matrix=matrix, alpha=False)
            png_bytes = pix.tobytes("png")
            b64_images.append(base64.b64encode(png_bytes).decode("ascii"))
    finally:
        doc.close()

    return b64_images


def github_models_chat_completion(
    *,
    token: str,
    model: str,
    system_prompt: str,
    user_content: list[dict],
    retries: int,
    timeout: int,
) -> str:
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        "temperature": 0.0,
    }

    data = json.dumps(payload).encode("utf-8")
    url = f"{API_BASE}{CHAT_COMPLETIONS_PATH}"

    for attempt in range(1, retries + 1):
        req = urllib.request.Request(
            url=url,
            data=data,
            method="POST",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                response_json = json.loads(resp.read().decode("utf-8"))
                content = response_json["choices"][0]["message"]["content"]
                if isinstance(content, str):
                    return content
                if isinstance(content, list):
                    joined = []
                    for item in content:
                        if isinstance(item, dict) and item.get("type") == "text":
                            joined.append(item.get("text", ""))
                    return "\n".join(joined).strip()
                return str(content)
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            if attempt >= retries:
                raise RuntimeError(f"HTTP {exc.code}: {body}") from exc
            sleep_s = min(2**attempt, 15)
            print(f"  API HTTP error (attempt {attempt}/{retries}): {exc.code}. Retrying in {sleep_s}s")
            time.sleep(sleep_s)
        except urllib.error.URLError as exc:
            if attempt >= retries:
                raise RuntimeError(f"Network/API error: {exc}") from exc
            sleep_s = min(2**attempt, 15)
            print(f"  API network error (attempt {attempt}/{retries}): {exc}. Retrying in {sleep_s}s")
            time.sleep(sleep_s)

    raise RuntimeError("Unexpected error: retries exhausted")


def extract_markdown_for_pdf(
    *,
    pdf_path: Path,
    token: str,
    model: str,
    fitz_mod: object,
    dpi: int,
    batch_pages: int,
    max_pages: int,
    retries: int,
    timeout: int,
    sleep_seconds: float,
) -> str:
    page_images = render_pdf_pages_to_png_b64(pdf_path, fitz_mod=fitz_mod, dpi=dpi, max_pages=max_pages)
    if not page_images:
        return ""

    all_chunks: list[str] = []
    total = len(page_images)

    for start in range(0, total, batch_pages):
        end = min(start + batch_pages, total)
        page_span = f"{start + 1}-{end}"

        user_content = [
            {
                "type": "text",
                "text": (
                    f"These are pages {page_span} of PDF {pdf_path.name}. "
                    "Transcribe exactly into markdown. Start with a level-2 heading: "
                    f"## Pages {page_span}."
                ),
            }
        ]

        for b64 in page_images[start:end]:
            user_content.append(
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/png;base64,{b64}"},
                }
            )

        chunk_md = github_models_chat_completion(
            token=token,
            model=model,
            system_prompt=SYSTEM_PROMPT,
            user_content=user_content,
            retries=retries,
            timeout=timeout,
        ).strip()

        all_chunks.append(chunk_md)
        if sleep_seconds > 0:
            time.sleep(sleep_seconds)

    return "\n\n".join(chunk for chunk in all_chunks if chunk)


def update_missing_report(ocr_dir: Path, markdown_dir: Path, report_path: Path) -> list[str]:
    txt_basenames = {p.stem for p in ocr_dir.glob("*.txt")}
    md_basenames = {p.stem for p in markdown_dir.glob("*.md")}
    missing = sorted(f"{name}.txt" for name in txt_basenames if name not in md_basenames)
    report_path.write_text("\n".join(missing) + ("\n" if missing else ""), encoding="utf-8")
    return missing


def main() -> int:
    args = parse_args()

    if args.overwrite and args.skip_existing:
        print("Cannot use both --overwrite and --skip-existing", file=sys.stderr)
        return 2

    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        print("Missing GITHUB_TOKEN environment variable.", file=sys.stderr)
        print("Set it before running, e.g.: export GITHUB_TOKEN=...", file=sys.stderr)
        return 2

    fitz_mod = load_pdf_renderer()

    args.markdown_dir.mkdir(parents=True, exist_ok=True)

    missing_txt_files = read_missing_txt_list(args.missing_list, args.ocr_dir, args.markdown_dir)
    if args.max_files > 0:
        missing_txt_files = missing_txt_files[: args.max_files]

    print(f"Missing txt files queued: {len(missing_txt_files)}")

    processed = 0
    skipped = 0
    failed = 0

    for txt_name in missing_txt_files:
        stem = Path(txt_name).stem
        pdf_path = args.docs_dir / f"{stem}.pdf"
        txt_path = args.ocr_dir / txt_name
        md_path = args.markdown_dir / f"{stem}.md"

        if md_path.exists() and not args.overwrite:
            print(f"[SKIP] Markdown already exists: {md_path.name}")
            skipped += 1
            continue

        if args.auto_lfs and (not pdf_path.exists() or is_git_lfs_pointer(pdf_path)):
            try:
                print(f"[LFS ] Resolving {pdf_path.name} from Git LFS")
                ensure_pdf_materialized_from_lfs(pdf_path, args.repo_root)
            except Exception as exc:  # pragma: no cover
                print(f"[WARN] LFS fetch failed for {pdf_path.name}: {exc}")
                if args.fallback_from_txt and txt_path.exists():
                    fallback_md = make_markdown_from_txt(txt_path, stem)
                    if fallback_md.strip():
                        md_path.write_text(fallback_md, encoding="utf-8")
                        print(f"[FALL] Wrote fallback markdown from {txt_path.name}")
                        processed += 1
                        continue
                failed += 1
                continue

        if not pdf_path.exists():
            print(f"[WARN] PDF not found for {txt_name}: {pdf_path}")
            if args.fallback_from_txt and txt_path.exists():
                fallback_md = make_markdown_from_txt(txt_path, stem)
                if fallback_md.strip():
                    md_path.write_text(fallback_md, encoding="utf-8")
                    print(f"[FALL] Wrote fallback markdown from {txt_path.name}")
                    processed += 1
                    continue
            failed += 1
            continue

        print(f"[RUN ] {pdf_path.name} -> {md_path.name}")
        try:
            markdown = extract_markdown_for_pdf(
                pdf_path=pdf_path,
                token=token,
                model=args.model,
                fitz_mod=fitz_mod,
                dpi=args.dpi,
                batch_pages=args.batch_pages,
                max_pages=args.max_pages,
                retries=args.retries,
                timeout=args.timeout,
                sleep_seconds=args.sleep_seconds,
            )
            if not markdown.strip():
                print(f"[FAIL] Empty markdown output: {pdf_path.name}")
                failed += 1
                continue

            md_path.write_text(markdown.strip() + "\n", encoding="utf-8")
            processed += 1
        except Exception as exc:  # pragma: no cover
            print(f"[FAIL] {pdf_path.name}: {exc}")
            failed += 1

    missing_after = update_missing_report(args.ocr_dir, args.markdown_dir, args.missing_list)

    print("\nSummary")
    print(f"Model: {args.model}")
    print(f"Processed: {processed}")
    print(f"Skipped: {skipped}")
    print(f"Failed: {failed}")
    print(f"Still missing markdown: {len(missing_after)}")
    print(f"Updated report: {args.missing_list}")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
