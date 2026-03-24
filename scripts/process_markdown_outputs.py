#!/usr/bin/env python3
"""Process markdown zip outputs for msr-archive OCR pipeline.

Steps:
1. Find markdown_output*.zip files in ocr/markdown.
2. Extract each zip to its own temporary directory.
3. Identify unique markdown files across extracted content and copy them into ocr/markdown.
4. Write a report listing ocr/*.txt files that still have no matching markdown file.
"""

from __future__ import annotations

import hashlib
import shutil
import tempfile
import zipfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
OCR_DIR = REPO_ROOT / "ocr"
MARKDOWN_DIR = OCR_DIR / "markdown"
MISSING_REPORT = MARKDOWN_DIR / "txt_without_markdown.txt"


def sha256_file(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def extract_zip_to_temp(zip_path: Path, temp_root: Path) -> Path:
    extract_dir = temp_root / zip_path.stem
    extract_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(extract_dir)
    return extract_dir


def main() -> int:
    if not MARKDOWN_DIR.exists():
        raise FileNotFoundError(f"Markdown directory does not exist: {MARKDOWN_DIR}")

    zip_files = sorted(MARKDOWN_DIR.glob("markdown_output*.zip"))
    if not zip_files:
        print(f"No zip files matched in {MARKDOWN_DIR}: markdown_output*.zip")
        return 0

    copied_count = 0
    duplicate_same_content = 0
    duplicate_conflict = 0

    with tempfile.TemporaryDirectory(prefix="markdown_unzip_", dir=str(MARKDOWN_DIR)) as temp_dir_str:
        temp_root = Path(temp_dir_str)
        extracted_dirs = [extract_zip_to_temp(zip_path, temp_root) for zip_path in zip_files]

        # Keyed by destination file name in ocr/markdown.
        seen_hash_by_name: dict[str, str] = {}

        for extracted_dir in extracted_dirs:
            for md_path in extracted_dir.rglob("*.md"):
                dest_path = MARKDOWN_DIR / md_path.name
                source_hash = sha256_file(md_path)

                if dest_path.exists():
                    dest_hash = sha256_file(dest_path)
                    seen_hash_by_name[dest_path.name] = dest_hash
                    if dest_hash == source_hash:
                        duplicate_same_content += 1
                    else:
                        duplicate_conflict += 1
                    continue

                existing_hash = seen_hash_by_name.get(dest_path.name)
                if existing_hash is not None:
                    if existing_hash == source_hash:
                        duplicate_same_content += 1
                    else:
                        duplicate_conflict += 1
                    continue

                shutil.copy2(md_path, dest_path)
                seen_hash_by_name[dest_path.name] = source_hash
                copied_count += 1

    txt_basenames = {p.stem for p in OCR_DIR.glob("*.txt")}
    md_basenames = {p.stem for p in MARKDOWN_DIR.glob("*.md")}
    missing_txt_files = sorted(f"{name}.txt" for name in txt_basenames if name not in md_basenames)

    MISSING_REPORT.write_text("\n".join(missing_txt_files) + ("\n" if missing_txt_files else ""), encoding="utf-8")

    print(f"Zip files processed: {len(zip_files)}")
    print(f"Unique markdown files copied: {copied_count}")
    print(f"Duplicates with same content skipped: {duplicate_same_content}")
    print(f"Duplicates with conflicting content skipped: {duplicate_conflict}")
    print(f"Missing markdown report written: {MISSING_REPORT}")
    print(f"TXT files without markdown: {len(missing_txt_files)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
