# ORNL-TM-1810



---

## Page 1

LEGAL NOTICE
This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe privately owned rights.
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.
As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

Contract No. W-7405-eng-26

Reactor Division

A MODEL FOR COMPUTING THE MIGRATION OF VERY SHORT-LIVED NOBEL GASES INTO MSRE GRAPHITE

R. J. Kedl

JULY 1967

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

---

## Page 2

\[
\frac{1}{\rho}
\]

---

## Page 3

iii

CONTENTS

<table>
  <tr>
    <th> </th>
    <th>Page</th>
  </tr>
  <tr>
    <td>Abstract</td>
    <td>1</td>
  </tr>
  <tr>
    <td>Introduction</td>
    <td>1</td>
  </tr>
  <tr>
    <td>Diffusion in Salt</td>
    <td>3</td>
  </tr>
  <tr>
    <td>Diffusion in Graphite</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Daughter Concentrations in Graphite</td>
    <td>7</td>
  </tr>
  <tr>
    <td>Results for MSRE Graphite Samples</td>
    <td>8</td>
  </tr>
  <tr>
    <td>Conclusions</td>
    <td>17</td>
  </tr>
  <tr>
    <td>References</td>
    <td>19</td>
  </tr>
  <tr>
    <td>Appendix A. Derivation of Equation Describing Diffusion in Salt Flowing Between Parallel Plates</td>
    <td>20</td>
  </tr>
</table>

---

## Page 4

\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage{color}
\usepackage{float}
\usepackage{caption}
\usepackage{subcaption}
\usepackage{listings}
\usepackage{verbatim}
\usepackage{enumitem}
\usepackage{tikz}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgffor}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgfcalendar}
\usepackage{pgf

---

## Page 5

A MODEL FOR COMPUTING THE MIGRATION OF VERY SHORT-LIVED NOBLE GASES INTO MSRE GRAPHITE

R. J. Kedl

ABSTRACT

A model describing the migration of very short-lived noble gases from the fuel salt to the graphite in the MSRE core has been developed. From the migration rate, the model computes (with certain limitations) the daughter-product distribution in graphite as a function of reactor operational history. Noble-gas daughter-product concentrations (140Ba, 141Ce, 89Sr, and 91Y) were measured in graphite samples removed from the MSRE core after 7800 Mwhr of power operation. Concentrations of these isotopes computed with this model compare favorably with the measured values.

INTRODUCTION

On July 17, 1966, some graphite samples were removed from the MSRE core after 7800 Mwhr of power operation. While in the reactor, these samples were exposed to flowing fuel salt, and as a result they absorbed some fission products. After removal from the reactor, the concentrations of several of these fission-product isotopes were measured as a function of depth in the samples. Details of the samples, their geometry, analytical methods, and results are presented in Refs. 1 and 2. Briefly, the graphite samples were rectangular in cross section (0.47 × 0.66 in.) and from 4 1/2 to 9 in. long. All samples were located near the center line of the core. Axially, the samples were located at the top, middle, and bottom of the core. The top and middle samples were grade CGB graphite and were taken from the stock from which the core blocks were made. The bottom sample was a modified grade of CGB graphite that is structurally stronger and has a higher diffusivity than regular CGB. (This graphite was used to make the lower grid bars of the core.) The analytical technique was to mill off successive layers of graphite from the surfaces and determine the mean isotropic concentration in each layer by radiochemical means.

---

## Page 6

A model was formulated that predicts quantitatively the amount of certain of these isotopes in the graphite as a function of the reactor operational parameters. Specifically the model is applicable only to very short-lived noble gases and their daughters. This diffusional model may be described as follows: As fission takes place, the noble gases (xenon and krypton) are generated in the salt either directly or as daughters of very short-lived precursors, so they can be considered as generated directly. These noble gases diffuse through the salt and into the graphite according to conventional diffusion laws. As they diffuse through the graphite they decay and form metal atoms. These metal atoms are active, and it is assumed that they are adsorbed very shortly after their formation by the graphite. It is also assumed that once they are adsorbed, they (and their daughters) remain attached and migrate no more, or at least very slowly compared with the time scales involved.

The derivations of the formulas involved in working with this model are given in the next few sections of this report. The first section considers diffusion through fuel salt, where the noble-gas flux leaving the salt and migrating to the graphite is determined. In this section the "very short half-life" restriction is placed on the model. The next section takes this flux and determines the noble-gas concentration in the graphite. The following section determines the noble-gas decay-product concentration in the graphite as a function of reactor operating history. The last section compares computed and measured concentrations of four isotopes \(^{140}\)Ba (from \(^{140}\)Xe), \(^{141}\)Ce (from \(^{141}\)Xe), \(^{89}\)Sr (from \(^{89}\)Kr), and \(^{91}\)Y (from \(^{91}\)Kr) in the MSRE graphite samples.

It is of interest to point out the difference between this model and a previously derived model used to compute nuclear poisoning from \(^{135}\)Xe (Ref. 3). In the \(^{135}\)Xe-migration model, all the xenon that migrates to the graphite comes from the bulk of the salt and is transmitted through the boundary layer. The xenon generated within the boundary layer is considered negligible. In this noble-gas model, all the xenon (or krypton) that migrates to the graphite is generated in the boundary layer and that which comes from the bulk of the salt is negligible. This is a direct consequence of the very short half-life restriction placed on the noble-gas

---

## Page 7

model in contrast to \(^{135}\mathrm{Xe}\)-migration model, which specifies a long half-life (9.2 hr).

DIFFUSION IN SALT

The equation that describes the concentration distribution of a diffusing material in a flowing stream between two parallel plates and includes a mass generation and decay term is (see derivation in Appendix A)

\[
\frac{\partial^2 C_s}{\partial r^2} + \frac{\partial^2 C_s}{\partial z^2} + \frac{Q}{D_s} - \frac{\lambda C_s}{D_s} = \frac{v}{D_s} \frac{\partial C_s}{\partial z},
\]

where

\(C_s\) = noble-gas concentration in salt (atoms/ft\(^3\)),
\(Q\) = noble-gas generation rate (atoms/hr per ft\(^3\) of salt),
\(\lambda\) = noble-gas decay constant (hr\(^{-1}\)),
\(D_s\) = noble-gas diffusion coefficient in salt (ft\(^2\)/hr),
\(v\) = salt velocity (ft/hr),
\(z\) = axial distance (ft),
\(r\) = traverse distance (ft),
\(r_0\) = half the distance between the plates.

In the case of laminar flow,

\[
v = \frac{3}{2} \overline{v} \left(1 - \frac{r^2}{r_0^2}\right),
\]

where \(\overline{v}\) is the mean fluid velocity.

If we restrict the formulation to very short-lived isotopes of noble gases, we can say

\[
\frac{\partial C_s}{\partial z} = 0;
\]

that is, as the fuel salt is moving through the core the noble-gas generation and decay rates are balanced and the noble-gas concentration is close

---

## Page 8

to steady state. Even though the mean salt velocity past the samples is in the order of 1 or 2 ft/sec, this analysis is restricted to a salt layer next to the graphite only a few thousandths of an inch thick. At this position the salt velocity is very low, and this assumption is quite adequate. The original differential equation then reduces to

\[
\frac{d^2 C_S}{dr^2} = \frac{\lambda C_S}{D_S} - \frac{Q}{D_S}
\]

The result of this assumption is that all velocity terms disappear, and the model of flowing salt reduces to that of a solid. Integrating once with the boundary conditions that at \( r = 0 \), \( dC_S/dr = 0 \) and \( C_S = C_{SS} \), where \( C_{SS} \) = steady-state isotope concentration at \( r = 0 \), we find that

\[
\frac{dC_S}{dr} = \left[ \frac{2Q}{D_S} (C_{SS} - C_S) - \frac{\lambda}{D_S} (C_{SS}^2 - C_S^2) \right]^{1/2}
\]

In the analysis of \( ^{135}Xe \) poisoning in the MSRE (Ref. 3), it was seen that the xenon concentration in salt at the interface was very small compared with the concentration in bulk salt. If a similar situation is assumed in this case, the analysis can be simplified considerably. The assumption is therefore made that

\[
(C_S)_{r=r_0} \ll C_{SS}
\]

and later it will be seen that this is true. The above equation can now be evaluated at \( r = r_0 \):

\[
\left( \frac{dC_S}{dr} \right)_{r=r_0} = \left( \frac{2QC_{SS}}{D_S} - \frac{\lambda C_{SS}^2}{D_S} \right)^{1/2}
\]

where the negative root gives the proper sign to \( (dC_S/dr)_{r=r_0} \). The noble gas flux leaving the salt at \( r = r_0 \) is related to the concentration

---

## Page 9

gradient as

\[
\text{Flux}_{r=r_0} = -D_s \left( \frac{dC_s}{dr} \right)_{r=r_0}
\]

By substituting,

\[
\text{Flux}_{r=r_0} = (2Q D_s C_{ss} - \lambda D_s C_{ss}^2)^{1/2}
\]

With the very short half-life restriction on this model, the isotope concentration in the bulk salt is always at steady state, and it can be evaluated by equating the generation and decay terms as follows:

\[
Q = \lambda C_{ss}
\]

Substituting this value of \( C_{ss} \) into the above equation, gives

\[
\text{Flux}_{r=r_0} = Q \left( \frac{D_s}{\lambda} \right)^{1/2}
\]

(1)

DIFFUSION IN GRAPHITE

In the previous section we determined the noble-gas flux leaving the salt and going into the graphite. It is now necessary to relate this noble-gas flux to the noble-gas concentration in graphite.

The equation that describes diffusion of a gas in graphite at steady state and includes a decay term is\(^4\)

\[
\frac{\partial^2 C_g}{\partial x^2} + \frac{\partial^2 C_g}{\partial y^2} + \frac{\partial^2 C_g}{\partial z^2} = \frac{\epsilon}{D_g} \lambda C_g
\]

where
\( C_g \) = noble-gas concentration in graphite (atoms per ft\(^3\) of graphite),
\( \epsilon \) = graphite void fraction available to gas,
\( D_g \) = noble-gas diffusion coefficient in graphite (ft\(^3\) void/hr per ft of graphite),

---

## Page 10

\[
\lambda = \text{noble-gas decay constant (hr}^{-1}\text{)},
\]
x, y, z = coordinates (ft).

There is no generation term in this expression because these gases are generated only in the salt. It will also be assumed that the cross sections are sufficiently low that burnup can be neglected. Since we have restricted the formulation to very short-lived isotopes, we need consider only the one-dimensional case because the isotopes are present only near the surface of the graphite. The above equation then reduces to

\[
\frac{d^2 C_g}{dx^2} = \frac{\epsilon \lambda}{D_g} C_g.
\]

Solving with the boundary conditions that \( C_g = 0 \) as \( x \to \infty \) and \( C_g = C_{gi} \) at \( x = 0 \), we obtain

\[
C_g = C_{gi} \ e^{-x (\epsilon \lambda / D_g)^{1/2}}.
\] (2)

Differentiating and evaluating at \( x = 0 \), we obtain

\[
\left( \frac{dC_g}{dx} \right)_{x=0} = -C_{gi} \left( \frac{\epsilon \lambda}{D_g} \right)^{1/2}.
\]

The noble-gas flux into the graphite is represented by

\[
\text{Flux}_{x=0} = -\frac{D_g}{\epsilon} \left( \frac{dC_g}{dx} \right)_{x=0},
\]

and by substituting we obtain

\[
\text{Flux}_{x=0} = C_{gi} \left( \frac{D_g \lambda}{\epsilon} \right)^{1/2}
\]

---

## Page 11

or

\[
C_{gi} = \text{Flux}_{x=0} \left( \frac{\epsilon}{D_{g\lambda}} \right)^{1/2},
\]

which is the equation that relates the noble-gas concentration at the graphite surface to the noble-gas flux. By combining Eqs. (2) and (3), we can relate the flux to concentration anywhere in the graphite,

\[
C_g = \text{Flux}_{x=0} \left( \frac{\epsilon}{D_{g\lambda}} \right)^{1/2} e^{-x(\epsilon\lambda/D_g)^{1/2}},
\]

and by combining this equation with Eq. (1), we can relate \( C_g \) to known reactor operational parameters.

\[
C_g = \frac{Q}{\lambda} \left( \frac{D_{se}}{D_g} \right)^{1/2} e^{-x(\epsilon\lambda/D_g)^{1/2}}.
\]

DAUGHTER CONCENTRATIONS IN GRAPHITE

As an example consider the \( ^{140}\mathrm{Xe} \) chain for which data from the MSRE graphite samples are available (specifically \( ^{140}\mathrm{Ba} \)). The decay chain is as follows:

\[
\begin{align*}
(16\ \text{sec})^{140}\mathrm{Xe} &\rightarrow (66\ \text{sec})^{140}\mathrm{Cs} \rightarrow (12.8\ \text{day})^{140}\mathrm{Ba} \\
\text{Yield} - 3.8\% &\qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad

---

## Page 12

graphite as a function of time is

\[
\frac{dC_g^{Ba}}{dt} = \lambda^{Xe}C_g^{Xe} - \lambda^{Ba}C_g^{Ba}
\]

If we specify that the equation is applicable only for intervals of time when the reactor power level is constant, and recognize that \( C_g^{Xe} \) will approach equilibrium very shortly after the reactor is brought to power, the term \( \lambda^{Xe}C_g^{Xe} \) is a constant and the equation can be integrated. With the boundary condition that at zero time, \( C_g^{Ba} = C_{g0}^{Ba} \), the solution is

\[
C_g^{Ba} = \frac{\lambda^{Xe}C_g^{Xe}}{\lambda^{Ba}} (1 - e^{-\lambda^{Ba}t}) + C_{g0}^{Ba} e^{-\lambda^{Ba}t}
\] (6)

Then, when the reactor is shut down, the \( ^{140}Ba \) concentration will decay as

\[
C_g^{Ba} = C_{g0}^{Ba} e^{-\lambda^{Ba}t}
\] (7)

With these equations, the \( ^{140}Ba \) concentration in the graphite can be determined as a function of time and can be taken through the "reactor on" and "reactor off" cycles by solving the equations the appropriate number of times.

RESULTS FOR MSRE GRAPHITE SAMPLES

The concentrations of four isotopes from noble-gas precursors were measured in the MSRE graphite samples in order to determine the applicability of the model to the MSRE. The decay chains involved are the following:

\[
\begin{align*}
(16-s)^{140}Xe &\rightarrow (66-s)^{140}Cs \rightarrow (12.8d)^{140}Ba \rightarrow (40.2-h)^{140}La \rightarrow (\text{stable})^{140}Ce, \\
&\phantom{\rightarrow} 3.8 \phantom{.0} \phantom{6.35} \phantom{6.35} \phantom{6.44} \\
&\phantom{\rightarrow} 6.0 \phantom{.0} \phantom{6.35} \phantom{6.35} \phantom{6.44} \\
(1.7-s)^{141}Xe &\rightarrow (25-s)^{141}Cs \rightarrow (18-m)^{141}Ba \\
&\phantom{\rightarrow} 1.33 \phantom{.0} \phantom{6.3} \\
&\phantom{\rightarrow} 4.6 \phantom{.0} \phantom{6.3} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom{6.0} \phantom{.0} \\
&\phantom{\rightarrow} \phantom{.0} \phantom{6.4} \phantom

---

## Page 13

(2.8-h)88Kr + neutron
(4.4-s)89Br \xrightarrow{0.85} (3.2-m)89Kr \rightarrow (15.4-m)89Rb
4.59
\xrightarrow{0.0002} (16-s)89mY
\xrightarrow{0.9998} (stable)89Y,
\xrightarrow{0.0002} (50.5-d)89Sr
4.79
\xrightarrow{0.9998} (stable)89Y,
(10-s)91Kr \rightarrow (72-s)91Rb \rightarrow (9.7-h)91Sr \xrightarrow{0.60} (51-m)91mY
3.45 5.43 5.81
\xrightarrow{0.40} (58-d)91Y \xrightarrow{0.015} (stable)91Zr
~5.4 5.84

The underlined element is the particular isotope whose concentration was measured. The measured concentration profiles are shown in Figs. 1 through 4. The three curves shown on each plot are for the top, middle, and bottom graphite samples. Although data are available from three sides of the rectangular sample that was exposed to salt, for the sake of clarity, only data from the wide face are shown. Concentrations from the other faces exposed to salt are in good agreement with these.

The noble-gas diffusion coefficient in graphite that was used in these calculations was determined from the daughter-product concentration profiles. The assumption was made earlier that as a noble gas in graphite decays, its metal daughter is immediately adsorbed and migrates no more. If this is true, it can be shown that the daughter distribution in graphite will follow the same exponential as the noble-gas distribution. Equation (2) represents the noble-gas distribution for the one-dimensional case, and this equation can be evaluated for the "half thickness" case as follows:

\[
\frac{C_g}{C_{g1}} = \frac{1}{2} = e^{-x_{1/2}(\epsilon \lambda / D_g)^{1/2}} = e^{-0.693}
\]

Therefore

\[
D_g = \frac{\epsilon \lambda x_{1/2}^2}{(0.693)^2},
\]

(8)

---

## Page 14

ORNL-DWG 67-3516

SAMPLE FROM TOP OF CORE - WIDE FACE
SAMPLE FROM MIDDLE OF CORE - WIDE FACE
SAMPLE FROM BOTTOM OF CORE - WIDE FACE
CIRCLED POINTS AT DEPTH = 0 INDICATE COMPUTED VALUES

140Ba CONCENTRATION IN GRAPHITE (dpm per gram of graphite)

DEPTH IN GRAPHITE (in.)

Fig. 1. 140Ba Distribution in MSRE Graphite Samples at 1100 hr on July 17, 1966.

---

## Page 15

O  SAMPLE FROM TOP OF CORE - WIDE FACE
●  SAMPLE FROM MIDDLE OF CORE - WIDE FACE
△  SAMPLE FROM BOTTOM OF CORE - WIDE FACE
CIRCLED POINTS AT DEPTH = 0 INDICATE COMPUTED VALUES

141Ce CONCENTRATION IN GRAPHITE (dpm per gram of graphite)

DEPTH IN GRAPHITE (in.)

Fig. 2.  141Ce Distribution in MSRE Graphite Samples at 1100 hr on July 17, 1966.

---

## Page 16

ORNL-DWG 67-3518

O SAMPLE FROM TOP OF CORE - WIDE FACE
● SAMPLE FROM MIDDLE OF CORE - WIDE FACE
△ SAMPLE FROM BOTTOM OF CORE - WIDE FACE
CIRCLED POINTS AT DEPTH = 0 INDICATE COMPUTED VALUES

89Sr CONCENTRATION IN GRAPHITE (dpm per gram of graphite)

DEPTH IN GRAPHITE (in.)

Fig. 3. 89Sr Distribution in MSRE Graphite Samples at 1100 hr on July 17, 1966.

---

## Page 17

ORNL-DWG 67-3519

DATA NOT AVAILABLE FOR TOP AND BOTTOM SAMPLES
CIRCLED POINT AT DEPTH = 0 INDICATES COMPUTED VALUE

91Y CONCENTRATION IN GRAPHITE (dpm per gram of graphite)

DEPTH IN GRAPHITE (in.)

Fig. 4. 91Y Distribution in MSRE Graphite Samples at 1100 hr on July 17, 1966.

---

## Page 18

where

\( x_{1/2} \) = graphite thickness where daughter isotope concentration is reduced by 1/2,
\( \epsilon \) = graphite void available to noble gas (taken to be 10%),
\( \lambda \) = appropriate noble-gas decay constant.

Since the distributions of the noble gas and its daughters follow the same exponential, the value of \( x_{1/2} \) will be the same for both. Half-thickness data can therefore be obtained from Figs. 1 through 4 and Eq. (8) evaluated for \( D_g \) in graphite. The diffusion coefficient in graphite is not constant throughout but, rather, is a function of depth. In drawing the line through the data points in the figures, more weight was attached to the surface concentration distribution than the interior distribution because the diffusion coefficient at the surface is of primary interest. Actually, some of the concentration profiles tend to level out at greater depths in the graphite. This implies that \( D_g \) increases with depth. The diffusion coefficient was computed for each sample of each decay chain and the results are shown in column 4 of Table 1. The diffusion coefficient selected for the remainder of these calculations is shown in the following tabulation, where the values of \( D_g^{Xe} \) have been averaged for each sample, and the values of \( D_g^{Kr} \) from the \( ^{89}Kr \) chain were given precedence over the \( ^{91}Kr \) chain.

<table>
  <tr>
    <th></th>
    <th>Top Sample</th>
    <th>Middle Sample</th>
    <th>Bottom Sample</th>
  </tr>
  <tr>
    <th>\( D_g^{Xe} \)</th>
    <td>1.6 \times 10^{-5}</td>
    <td>2.0 \times 10^{-5}</td>
    <td>6.9 \times 10^{-5}</td>
  </tr>
  <tr>
    <th>\( D_g^{Kr} \)</th>
    <td>0.3 \times 10^{-5}</td>
    <td>0.9 \times 10^{-5}</td>
    <td>14.4 \times 10^{-5}</td>
  </tr>
</table>

From this tabulation it may be seen that the bottom sample has a higher \( D_g \) than either of the others. This was expected because it was a more permeable grade of graphite. In the case of \( D_g^{Xe} \) the top and middle samples agree fairly well whereas in the case of \( D_g^{Kr} \) the top sample is about 30% of the middle sample. Probably the greatest inconsistency in the tabulation is that \( D_g^{Xe} \) is greater than \( D_g^{Kr} \) for the top and middle samples, whereas it would be expected that \( D_g^{Kr} \) would be greater than \( D_g^{Xe} \). The reason for this is not known. There may be some question about the assumption that the

---

## Page 19

Table 1. Computed Values for MSRE Graphite Samples

<table>
  <tr>
    <th rowspan="2">Noble-Gas Precursor</th>
    <th rowspan="2">Measured Daughter Isotope</th>
    <th rowspan="2">Sample Position in Core</th>
    <th rowspan="2">D<sub>g</sub> (ft<sup>2</sup>/hr)<sup>a</sup></th>
    <th rowspan="2">Q (atoms/hr per ft<sup>3</sup> of salt)<sup>b</sup></th>
    <th rowspan="2">C<sub>g1</sub> (atoms per ft<sup>3</sup> of graphite)<sup>c</sup></th>
    <th rowspan="2">C<sub>g1</sub> (atoms per ft<sup>3</sup> of salt)<sup>d</sup></th>
    <th rowspan="2">C<sub>g2</sub> (atoms per ft<sup>3</sup> of salt)<sup>e</sup></th>
    <th rowspan="2">Flux (atoms/hr per ft<sup>2</sup> of salt)<sup>f</sup></th>
    <th rowspan="2">Flux/g (in.)<sup>g</sup></th>
    <th colspan="2">Calculated Daughter Concentration</th>
  </tr>
  <tr>
    <th>Atoms per ft<sup>3</sup> of Graphite</th>
    <th>dpm per g of Graphite at Date of Sampling</th>
  </tr>
  <tr>
    <td>140Xe</td>
    <td>140Ba</td>
    <td>Top</td>
    <td>0.9 × 10<sup>-5</sup></td>
    <td>0.68 × 10<sup>18</sup></td>
    <td>2.43 × 10<sup>15</sup></td>
    <td>5.01 × 10<sup>12</sup></td>
    <td>4.33 × 10<sup>12</sup></td>
    <td>3.85 × 10<sup>14</sup></td>
    <td>0.0068</td>
    <td>1.20 × 10<sup>20</sup></td>
    <td>0.86 × 10<sup>11</sup></td>
  </tr>
  <tr>
    <td>140Xe</td>
    <td>140Ba</td>
    <td>Middle</td>
    <td>1.2 × 10<sup>-5</sup></td>
    <td>2.28 × 10<sup>18</sup></td>
    <td>7.38 × 10<sup>15</sup></td>
    <td>15.4 × 10<sup>12</sup></td>
    <td>14.6 × 10<sup>12</sup></td>
    <td>12.9 × 10<sup>14</sup></td>
    <td>0.0068</td>
    <td>3.65 × 10<sup>20</sup></td>
    <td>2.60 × 10<sup>11</sup></td>
  </tr>
  <tr>
    <td>140Xe</td>
    <td>140Ba</td>
    <td>Bottom</td>
    <td>4.9 × 10<sup>-5</sup></td>
    <td>1.22 × 10<sup>18</sup></td>
    <td>2.09 × 10<sup>15</sup></td>
    <td>4.34 × 10<sup>12</sup></td>
    <td>7.82 × 10<sup>12</sup></td>
    <td>6.94 × 10<sup>14</sup></td>
    <td>0.0068</td>
    <td>1.04 × 10<sup>20</sup></td>
    <td>0.74 × 10<sup>11</sup></td>
  </tr>
  <tr>
    <td>141Xe</td>
    <td>141Ce</td>
    <td>Top</td>
    <td>2.4 × 10<sup>-5</sup></td>
    <td>2.39 × 10<sup>17</sup></td>
    <td>0.91 × 10<sup>14</sup></td>
    <td>1.89 × 10<sup>11</sup></td>
    <td>1.63 × 10<sup>14</sup></td>
    <td>4.41 × 10<sup>13</sup></td>
    <td>0.0022</td>
    <td>7.44 × 10<sup>19</sup></td>
    <td>2.06 × 10<sup>10</sup></td>
  </tr>
  <tr>
    <td>141Xe</td>
    <td>141Ce</td>
    <td>Middle</td>
    <td>2.7 × 10<sup>-5</sup></td>
    <td>8.04 × 10<sup>17</sup></td>
    <td>2.77 × 10<sup>14</sup></td>
    <td>5.76 × 10<sup>11</sup></td>
    <td>5.49 × 10<sup>14</sup></td>
    <td>14.8 × 10<sup>13</sup></td>
    <td>0.0022</td>
    <td>22.6 × 10<sup>19</sup></td>
    <td>6.29 × 10<sup>10</sup></td>
  </tr>
  <tr>
    <td>141Xe</td>
    <td>141Ce</td>
    <td>Bottom</td>
    <td>8.9 × 10<sup>-5</sup></td>
    <td>4.31 × 10<sup>17</sup></td>
    <td>0.78 × 10<sup>14</sup></td>
    <td>1.62 × 10<sup>11</sup></td>
    <td>2.94 × 10<sup>14</sup></td>
    <td>7.97 × 10<sup>13</sup></td>
    <td>0.0022</td>
    <td>6.41 × 10<sup>19</sup></td>
    <td>1.78 × 10<sup>10</sup></td>
  </tr>
  <tr>
    <td>85Kr</td>
    <td>85Sr</td>
    <td>Top</td>
    <td>0.3 × 10<sup>-5</sup></td>
    <td>0.82 × 10<sup>18</sup></td>
    <td>0.85 × 10<sup>17</sup></td>
    <td>5.47 × 10<sup>14</sup></td>
    <td>6.29 × 10<sup>16</sup></td>
    <td>1.68 × 10<sup>15</sup></td>
    <td>0.025</td>
    <td>7.32 × 10<sup>20</sup></td>
    <td>1.32 × 10<sup>11</sup></td>
  </tr>
  <tr>
    <td>85Kr</td>
    <td>85Sr</td>
    <td>Middle</td>
    <td>0.9 × 10<sup>-5</sup></td>
    <td>2.73 × 10<sup>18</sup></td>
    <td>1.65 × 10<sup>17</sup></td>
    <td>1.0 × 10<sup>14</sup></td>
    <td>21.1 × 10<sup>16</sup></td>
    <td>5.65 × 10<sup>15</sup></td>
    <td>0.025</td>
    <td>14.2 × 10<sup>20</sup></td>
    <td>2.55 × 10<sup>11</sup></td>
  </tr>
  <tr>
    <td>85Kr</td>
    <td>85Sr</td>
    <td>Bottom</td>
    <td>14.4 × 10<sup>-5</sup></td>
    <td>1.48 × 10<sup>18</sup></td>
    <td>0.22 × 10<sup>17</sup></td>
    <td>1.42 × 10<sup>14</sup></td>
    <td>11.4 × 10<sup>16</sup></td>
    <td>3.04 × 10<sup>15</sup></td>
    <td>0.025</td>
    <td>1.94 × 10<sup>20</sup></td>
    <td>0.348 × 10<sup>11</sup></td>
  </tr>
  <tr>
    <td>91Kr</td>
    <td>91Y</td>
    <td>Middle</td>
    <td>0.4 × 10<sup>-5</sup></td>
    <td>2.06 × 10<sup>18</sup></td>
    <td>6.46 × 10<sup>15</sup></td>
    <td>4.17 × 10<sup>13</sup></td>
    <td>8.28 × 10<sup>15</sup></td>
    <td>9.70 × 10<sup>14</sup></td>
    <td>0.0056</td>
    <td>1.11 × 10<sup>21</sup></td>
    <td>1.75 × 10<sup>11</sup></td>
  </tr>
</table>

aDiffusion coefficient in graphite near surface.
bNoble-gas generation rate at 7.5 Mw.
cNoble-gas concentration in graphite at surface at 7.5 Mw.
dNoble-gas concentration in salt at interface at 7.5 Mw (in equilibrium with C<sub>g1</sub>). Henry's law constant for Xe in molten salt: 2.75 × 10<sup>10</sup> moles of Xe per cc of salt per atm; Henry's law constant for Kr in molten salt: 8.5 × 10<sup>10</sup> moles of Kr per cc of salt per atm.
eNoble-gas concentration in bulk salt at 7.5 Mw (Q/λ).
fNoble-gas flux from salt to graphite.
gEquivalent film thickness.
hIn graphite at surface at date of sampling.

---

## Page 20

noble-gas daughters do not migrate. This assumption should be good for all daughters involved, except possibly cesium and rubidium. These elements have boiling points of 1238°F and 1290°F, respectively, and therefore their vapor pressures could be significant at the reactor operating temperature of approximately 1200°F, and they may diffuse a little. Nevertheless the above values of D_g are in the expected range, and since the following calculations are not strong functions of D_g the values will be used as listed above.

The diffusion coefficients of noble gases in molten salt were taken to be (Ref. 3):

\[
D_{a}^{Xe} = 5.0 \times 10^{-5} \text{ ft}^2/\text{hr}
\]

and

\[
D_{a}^{Kr} = 5.5 \times 10^{-5} \text{ ft}^2/\text{hr}
\]

and represent an average of coefficients estimated from the Stokes-Einstein equation, the Wilke-Chang equation, and an indirect measurement based on analogy between the noble gas-salt system and heavy metal ion-water system.

The noble-gas generation rate (Q) was evaluated for each sample position (top, middle, and bottom) from computed thermal-flux distribution curves (Refs. 5 and 6).

The operational history of the MSRE was taken to be as listed below. The first significant power operation of appreciable duration started on April 25, 1966, and the graphite sample concentrations were extrapolated back to the sampling date (1100 hr on July 17, 1966).

<table>
  <tr>
    <th>Power Level (Mw)</th>
    <th>Time at Indicated Power (hr)</th>
  </tr>
  <tr>
    <td>5.0</td>
    <td>88 Starting date</td>
  </tr>
  <tr>
    <td>0</td>
    <td>248</td>
  </tr>
  <tr>
    <td>5.0</td>
    <td>64</td>
  </tr>
  <tr>
    <td>0</td>
    <td>12</td>
  </tr>
  <tr>
    <td>7.0</td>
    <td>86</td>
  </tr>
  <tr>
    <td>0</td>
    <td>44</td>
  </tr>
  <tr>
    <td>5.0</td>
    <td>28</td>
  </tr>
  <tr>
    <td>0</td>
    <td>42</td>
  </tr>
  <tr>
    <td>5.5</td>
    <td>60</td>
  </tr>
  <tr>
    <td>7.5</td>
    <td>68</td>
  </tr>
  <tr>
    <td>0</td>
    <td>430</td>
  </tr>
</table>

---

## Page 21

<table>
  <tr>
    <th>Power Level (Mw)</th>
    <th>Time at Indicated Power (hr)</th>
  </tr>
  <tr>
    <td>7.0</td>
    <td>26</td>
  </tr>
  <tr>
    <td>0</td>
    <td>12</td>
  </tr>
  <tr>
    <td>7.2</td>
    <td>292</td>
  </tr>
  <tr>
    <td>0</td>
    <td>100</td>
  </tr>
  <tr>
    <td>7.2</td>
    <td>320</td>
  </tr>
  <tr>
    <td>0</td>
    <td>16</td>
  </tr>
  <tr>
    <td>7.2</td>
    <td>50</td>
  </tr>
  <tr>
    <td>0</td>
    <td>1 Sampling date</td>
  </tr>
</table>

For each isotope involved and for each sampling position, Eq. (5) was evaluated for the noble-gas concentration in the graphite. The concentration of the appropriate daughter isotope was then solved for and carried through the reactor operational history with Eqs. (6) and (7). The results of these calculations are listed in Table 1 and shown in Figs. 1 through 4. For the sake of clarity, the daughter-product concentration in the table and on the figures is given only at the surface of the graphite. On the figure it is indicated by a circle around the appropriate symbol.

CONCLUSIONS

The following observations can be made from studying the table and the figures.

1. The model predicts very short-lived noble-gas and daughter-product concentrations in graphite fairly well. This is especially true when we consider the degree of uncertainty of some of the parameters, such as fission yields of short-lived noble gases and their half-lives, D_g and D_s, and detailed information on fission density distribution.

2. From comparing columns 7 and 8 of the table, it can be seen that the assumption \((C_s')_{r=r_0} \ll C_{ss}\) in the section "Diffusion in Salt" is quite good.

3. Column 10 of the table is the thickness of an imaginary salt film next to the graphite if all the xenon (or krypton) generated in this film goes into making up the computed noble-gas flux. Specifically, it is column 9 divided by column 5. It can be shown that the dissolved gas concentration will reach 63% of its steady-state concentration (\(C_{ss}\)) at this

---

## Page 22

distance from the graphite. The film thickness for \(^{140}\mathrm{Xe}\), \(^{141}\mathrm{Xe}\), and \(^{91}\mathrm{Kr}\) is very thin and the salt velocities this close to the graphite are indeed very low. It may be recalled that the differential equation for diffusion in a flowing stream in the section "Diffusion in Salt" reduced to an equation for diffusion in a solid, but since the salt film thickness involved is small, this is an adequate reduction.

4. In the case of \(^{89}\mathrm{Kr}\), the film thickness is substantial and it is probably coincidental that the model fits this decay chain as well as it does. Krypton-89 is not a short-lived noble gas in the sense of this development. As a matter of fact, its half-life (3.2 min) is equivalent to almost eight circuit times of fuel salt around the loop (25 sec). The \(^{89}\mathrm{Kr}\) concentration in the external loop will therefore become appreciable, and effects of the xenon stripper and circulating bubbles as additional krypton sinks must be considered.

---

## Page 23

REFERENCES

1. Oak Ridge National Laboratory, MSRP Semiann. Progr. Rept. Aug. 31, 1965, USAEC Report ORNL-3872.

2. Oak Ridge National Laboratory, MSRP Semiann. Progr. Rept. Aug. 31, 1966, USAEC Report ORNL-4037.

3. R. J. Kedl, Development of a Model for Computing the \(^{135}\)Xe Migration in the MSRE, USAEC Report ORNL-4069, Oak Ridge National Laboratory (to be published).

4. G. M. Watson and R. B. Evans, Xenon Diffusion in Graphite: Effects of Xenon Absorption in Molten Salt Reactors Containing Graphite, Oak Ridge National Laboratory, unpublished internal document, Feb. 15, 1961.

5. P. N. Haubenreich et al., MSRE Design and Operations Report, Part III. Nuclear Analysis, USAEC Report ORNL-TM-730, Oak Ridge National Laboratory, February 1964.

6. B. E. Prince, Oak Ridge National Laboratory, personal communication.

---

## Page 24

1

---

## Page 25

APPENDIX A

Derivation of Equation Describing Diffusion in Salt Flowing Between Parallel Plates

Consider two parallel plates, as shown below, with flow in the z direction only.

![Diagram of two parallel plates with flow direction, diffusion, and convection labeled](https://i.imgur.com/3Q5z5QG.png)

Let \( \Delta z \Delta r (1) \) be an element of volume one unit in width. Consider the flow to be viscous, that is, no turbulent mixing. Dissolved material may enter and leave the volume element by diffusion in both the z and r directions. It may enter and leave the volume element by convection only in the z direction. Mass is generated in the volume element at a constant rate resulting from fission, and mass is depleted from the volume as a result of decay. The noble-gas decay rate is proportional to its concentration. A material balance around the element of volume will yield the following terms in units of atoms/hr:

mass in by diffusion at r \hspace{1cm} \( q_{r}/r \) \( \Delta z(1) \)
mass out by diffusion at r + \( \Delta r \) \hspace{1cm} \( q_{r}/r+\Delta r \) \( \Delta z(1) \)
mass in by diffusion at z \hspace{1cm} \( q_{z}/z \) \( \Delta r(1) \)
mass out by diffusion at z + \( \Delta z \) \hspace{1cm} \( q_{z}/z+\Delta z \) \( \Delta r(1) \)
mass in by convection at z \hspace{1cm} \( vC_{sz} \) \( \Delta r(1) \)
mass out by convection at z + \( \Delta z \) \hspace{1cm} \( vC_{s}(z+\Delta z) \) \( \Delta r(1) \)

---

## Page 26

mass generation \hspace{1cm} Q \Delta r \Delta z(1)
mass decay \hspace{1cm} \lambda C_{sz} \Delta r \Delta z(1)

where the terms are defined as follows:

q_{r}/r = mass flux in the direction of r and at position r (atoms/hr \cdot ft^2)
q_{r}/r+\Delta r = mass flux in the direction of r and at position r + \Delta r (atoms/hr \cdot ft^2)
z = axial dimension (ft)
r = traverse dimension (ft)
v = salt velocity (ft/hr)
C_s = noble-gas concentration dissolved in salt (atoms per ft^3 of salt)
Q = noble-gas generation rate (atoms/hr per ft^3 of salt)
\lambda = noble-gas decay constant (hr^{-1})
D_s = noble-gas diffusion coefficient in salt (ft^2/hr)

By equating the input and output terms and dividing by \Delta r \Delta z(1) we obtain

\[
\frac{q_{r}/r+\Delta r - q_{r}/r}{\Delta r} + \frac{q_{z}/z+\Delta z - q_{z}/z}{\Delta z} + \frac{v(C_s(z+\Delta z) - C_{sz})}{\Delta z} - Q + \lambda C_{sz} = 0 .
\]

If \Delta r and \Delta z are allowed to approach zero,

\[
\frac{\partial q_r}{\partial r} + \frac{\partial q_z}{\partial z} + v \frac{\partial C_s}{\partial z} - Q + \lambda C_s = 0
\]

and, by definition,

\[
q_r = -D_s \frac{\partial C_s}{\partial r} \quad \text{and} \quad q_z = -D_s \frac{\partial C_s}{\partial z} .
\]

Therefore

\[
\frac{\partial q_r}{\partial r} = -D_s \frac{\partial^2 C_s}{\partial r^2} \quad \text{and} \quad \frac{\partial q_z}{\partial z} = -D_s \frac{\partial^2 C_s}{\partial z^2} .
\]

---

## Page 27

Substituting we get

\[
\frac{\partial^2 C_s}{\partial r^2} + \frac{\partial^2 C_s}{\partial z^2} + \frac{Q}{D_s} - \frac{\lambda}{D_s} C_s = \frac{v}{D_s} \frac{\partial C_s}{\partial z},
\]

and in the case of fully developed laminar flow between parallel plates

\[
v = \frac{3}{2} \frac{v}{r^2} \left(1 - \frac{r^2}{r_0^2}\right).
\]

---

## Page 28

1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1

---

## Page 29

Internal Distribution

1. G. M. Adamson
2. R. G. Affel
3. L. G. Alexander
4. C. F. Baes
5. S. J. Ball
6. W. P. Barthold
7. H. F. Bauman
8. S. E. Beall
9. M. Bender
10. E. S. Bettis
11. R. E. Blanco
12. F. F. Blankenship
13. J. O. Blomeke
14. E. G. Bohlmann
15. C. J. Borkowski
16. M. A. Bredig
17. R. B. Briggs
18. J. R. Bronstein
19. G. D. Brunton
20. S. Cantor
21. W. L. Carter
22. G. I. Cathers
23. J. M. Chandler
24. E. L. Compere
25. W. H. Cook
26-27. D. F. Cope
28. W. B. Cottrell
29. J. L. Crowley
30. F. L. Culler
31. S. J. Ditto
32. J. R. Engel
33. E. P. Epler
34. R. B. Evans
35. D. E. Ferguson
36. L. M. Ferris
37. A. P. Fraas
38. H. A. Friedman
39. J. H. Frye, Jr.
40. H. E. Goeller
41. W. R. Grimes
42. R. H. Guymon
43. P. H. Harley
44. D. G. Harmon
45. C. S. Harrill
46. P. N. Haubenreich
47. F. A. Heddleson
48. J. R. Hightower
49. H. W. Hoffman
50. R. W. Horton
51. W. H. Jordan
52. P. R. Kasten
53-57. R. J. Kedl
58. M. J. Kelley
59. M. T. Kelley
60. T. W. Kerlin
61. H. T. Kerr
62. S. S. Kirslis
63. D. J. Knowles
64. J. A. Lane
65. R. B. Lindauer
66. A. P. Litman
67. M. I. Lundin
68. R. N. Lyon
69. H. G. MacPherson
70. R. E. MacPherson
71. C. L. Matthews
72. R. W. McClung
73. H. C. McCurdy
74. H. F. McDuffie
75. C. J. McHargue
76. L. E. McNese
77. A. J. Miller
78. R. L. Moore
79. J. P. Nichols
80. E. L. Nicholson
81. L. C. Oakes
82. P. Patriarca
83. A. M. Perry
84. H. B. Piper
85. B. E. Prince
86. R. C. Robertson
87. M. W. Rosenthal
88. H. C. Savage
89. A. W. Savolainen
90. C. E. Schilling
91-94. Dunlap Scott
95. H. E. Seagren
96. W. F. Schaffer
97. J. H. Shaffer
98. M. J. Skinner
99. G. M. Slaughter
100. A. N. Smith

---

## Page 30

101. F. J. Smith
102. O. L. Smith
103. P. G. Smith
104. W. F. Spencer
105. I. Spiewak
106. H. H. Stone
107. J. R. Tallackson
108. R. E. Thoma
109. D. B. Trauger
110. J. S. Watson
111. S. S. Watson
112. C. F. Weaver
113. A. M. Weinberg
114. J. R. Weir
115. K. W. West
116. M. E. Whatley
117. G. D. Whitman
118. H. C. Young
119-120. Central Research Library
121-122. Document Reference Section
123-125. Laboratory Records Department
126. Laboratory Records, RC

External Distribution

127. A. Giambusso, AEC, Washington
128. T. W. McIntosh, AEC, Washington
129. H. M. Roth, AEC, ORO
130. W. L. Smalley, AEC, ORO
131-132. Reactor Division, AEC, ORO
133. Research and Development Division, AEC, ORO
134-148. Division of Technical Information Extension (DTIE)