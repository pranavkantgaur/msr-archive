# ORNL-TM-1960



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
NUCLEAR DIVISION
for the
U.S. ATOMIC ENERGY COMMISSION
ORNL - TM - 1960

OPERATION OF MOLTEN-SALT CONVECTION LOOPS IN THE ORR

H. C. Savage
E. Compere
J. M. Baker
E. G. Bohlmann

NOTICE This document contains information of a preliminary nature and was prepared primarily for internal use at the Oak Ridge National Laboratory. It is subject to revision or correction and therefore does not represent a final report.

---

## Page 2

LEGAL NOTICE

This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe privately owned rights; or
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.
As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

---

## Page 3

Contract No. W-7405-eng-26

REACTOR CHEMISTRY

OPERATION OF MOLTEN-SALT CONVECTION LOOPS IN THE ORR

H. C. Savage
E. L. Compere
J. M. Baker
E. G. Bohlmann

LEGAL NOTICE
This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe privately owned rights; or
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.
As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

DECEMBER 1967

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

---

## Page 4

\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage{url}
\usepackage{listings}
\usepackage{color}
\usepackage{float}
\usepackage{caption}
\usepackage{subcaption}
\usepackage{tikz}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}
\usepackage{pgfmath}
\usepackage{pgfplots}
\usepackage{pgfplotstable}
\usepackage{pgfmath}
\usepackage{pgfkeys}

---

## Page 5

TABLE OF CONTENTS

Page
ABSTRACT ................................................................. 1
1. INTRODUCTION .......................................................... 1
2. DESCRIPTION OF REACTOR IRRADIATION FACILITY ..................... 2
3. DESCRIPTION AND OPERATION OF FIRST LOOP EXPERIMENT ............. 2
  3.1 Description ....................................................... 2
  3.2 Operation ........................................................ 4
4. EVALUATION OF SYSTEM PERFORMANCE, IN-PILE SALT LOOP NO. 1 ...... 13
  4.1 Temperature Control ............................................. 13
  4.2 Problems Encountered During In-Pile Operation ................. 14
5. DESCRIPTION AND OPERATION OF IN-PILE SALT LOOP NO. 2 ........... 18
  5.1 Loop Description ................................................ 18
    5.1.1 Core Cooling Coils .......................................... 18
    5.1.2 Salt Sample Line ........................................... 18
    5.1.3 Cooler for the Gas Separation Tank ....................... 20
    5.1.4 Salt Flow by Convection ................................... 20
  5.2 Operation of In-Pile Salt Loop No. 2 .......................... 20
    5.2.1 Out-of-Pile Test Operation ............................... 20
    5.2.2 In-Pile Operation of Loop No. 2 .......................... 22
6. EXAMINATION OF FAILURE IN CORE OUTLET PIPE ..................... 25
7. DISCUSSION AND CONCLUSIONS ........................................ 29
ACKNOWLEDGEMENT ....................................................... 33

---

## Page 6

LIST OF FIGURES

<table>
  <tr>
    <th>Figure Number</th>
    <th>Title</th>
    <th>Page Number</th>
  </tr>
  <tr>
    <td>1</td>
    <td>In-Pile Molten-Salt Loop Facility, ORR HN-1</td>
    <td>3</td>
  </tr>
  <tr>
    <td>2</td>
    <td>In-Pile Molten-Salt Convection Loop No. 1</td>
    <td>5</td>
  </tr>
  <tr>
    <td>3</td>
    <td>Photograph of Partially Assembled Salt Loop No. 1</td>
    <td>6</td>
  </tr>
  <tr>
    <td>4</td>
    <td>Salt Sampling and Addition System, In-Pile Molten-Salt Loop</td>
    <td>7</td>
  </tr>
  <tr>
    <td>5</td>
    <td>Photograph of Salt Sampling and Addition System</td>
    <td>8</td>
  </tr>
  <tr>
    <td>6</td>
    <td>Thermocouple Locations for Molten-Salt Loop No. 1</td>
    <td>11</td>
  </tr>
  <tr>
    <td>7</td>
    <td>Nuclear Heat Generation in Molten-Salt Loop No. 1</td>
    <td>12</td>
  </tr>
  <tr>
    <td>8</td>
    <td>Photograph of Broken Coolant Coil, Molten-Salt Loop No. 1</td>
    <td>15</td>
  </tr>
  <tr>
    <td>9</td>
    <td>Photomicrograph of Coolant Coil Break, Molten-Salt Loop No. 1</td>
    <td>16</td>
  </tr>
  <tr>
    <td>10</td>
    <td>Photograph of In-Pile Molten-Salt Loop No. 2</td>
    <td>19</td>
  </tr>
  <tr>
    <td>11</td>
    <td>Photograph of Partially Assembled Loop No. 2</td>
    <td>21</td>
  </tr>
  <tr>
    <td>12</td>
    <td>Nuclear Heat Generation in Molten-Salt Loop No. 2</td>
    <td>23</td>
  </tr>
  <tr>
    <td>13</td>
    <td>Thermocouple Locations for Molten-Salt Loop No. 2</td>
    <td>27</td>
  </tr>
  <tr>
    <td>14</td>
    <td>Postirradiation Photograph of Molten-Salt Loop No. 2 Showing Location of Leak in Core Outlet Pipe</td>
    <td>28</td>
  </tr>
  <tr>
    <td>15</td>
    <td>Photomicrograph of Crack in Hastelloy N Outlet Pipe, Molten-Salt Loop No. 2 (~20x)</td>
    <td>30</td>
  </tr>
</table>

---

## Page 7

LIST OF TABLES

<table>
  <tr>
    <th>Table Number</th>
    <th>Title</th>
    <th>Page Number</th>
  </tr>
  <tr>
    <td>1</td>
    <td>Operating Time Under Various Conditions for In-Pile Molten-Salt Loop No. 1</td>
    <td>9</td>
  </tr>
  <tr>
    <td>2</td>
    <td>Typical Loop Temperatures with Solvent Salt and Fuel Salt with the ORR at 30 Mw for In-Pile Molten-Salt Loop No. 1</td>
    <td>10</td>
  </tr>
  <tr>
    <td>3</td>
    <td>Tabulation of Component Failures Observed in In-Pile Loop No. 1</td>
    <td>17</td>
  </tr>
  <tr>
    <td>4</td>
    <td>Operating Time Under Various Conditions for In-Pile Molten-Salt Loop No. 2</td>
    <td>25</td>
  </tr>
  <tr>
    <td>5</td>
    <td>Typical Loop Temperatures with Solvent Salt and Fuel Salt with the ORR at 30 Mw for In-Pile Molten-Salt Loop No. 2</td>
    <td>26</td>
  </tr>
</table>

---

## Page 8

<table>
  <tr>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
    <th>7</th>
    <th>8</th>
    <th>9</th>
    <th>10</th>
    <th>11</th>
    <th>12</th>
    <th>13</th>
    <th>14</th>
    <th>15</th>
    <th>16</th>
    <th>17</th>
    <th>18</th>
    <th>19</th>
    <th>20</th>
    <th>21</th>
    <th>22</th>
    <th>23</th>
    <th>24</th>
    <th>25</th>
    <th>26</th>
    <th>27</th>
    <th>28</th>
    <th>29</th>
    <th>30</th>
    <th>31</th>
    <th>32</th>
    <th>33</th>
    <th>34</th>
    <th>35</th>
    <th>36</th>
    <th>37</th>
    <th>38</th>
    <th>39</th>
    <th>40</th>
    <th>41</th>
    <th>42</th>
    <th>43</th>
    <th>44</th>
    <th>45</th>
    <th>46</th>
    <th>47</th>
    <th>48</th>
    <th>49</th>
    <th>50</th>
    <th>51</th>
    <th>52</th>
    <th>53</th>
    <th>54</th>
    <th>55</th>
    <th>56</th>
    <th>57</th>
    <th>58</th>
    <th>59</th>
    <th>60</th>
    <th>61</th>
    <th>62</th>
    <th>63</th>
    <th>64</th>
    <th>65</th>
    <th>66</th>
    <th>67</th>
    <th>68</th>
    <th>69</th>
    <th>70</th>
    <th>71</th>
    <th>72</th>
    <th>73</th>
    <th>74</th>
    <th>75</th>
    <th>76</th>
    <th>77</th>
    <th>78</th>
    <th>79</th>
    <th>80</th>
    <th>81</th>
    <th>82</th>
    <th>83</th>
    <th>84</th>
    <th>85</th>
    <th>86</th>
    <th>87</th>
    <th>88</th>
    <th>89</th>
    <th>90</th>
    <th>91</th>
    <th>92</th>
    <th>93</th>
    <th>94</th>
    <th>95</th>
    <th>96</th>
    <th>97</th>
    <th>98</th>
    <th>99</th>
    <th>100</th>
    <th>101</th>
    <th>102</th>
    <th>103</th>
    <th>104</th>
    <th>105</th>
    <th>106</th>
    <th>107</th>
    <th>108</th>
    <th>109</th>
    <th>110</th>
    <th>111</th>
    <th>112</th>
    <th>113</th>
    <th>114</th>
    <th>115</th>
    <th>116</th>
    <th>117</th>
    <th>118</th>
    <th>119</th>
    <th>120</th>
    <th>121</th>
    <th>122</th>
    <th>123</th>
    <th>124</th>
    <th>125</th>
    <th>126</th>
    <th>127</th>
    <th>128</th>
    <th>129</th>
    <th>130</th>
    <th>131</th>
    <th>132</th>
    <th>133</th>
    <th>134</th>
    <th>135</th>
    <th>136</th>
    <th>137</th>
    <th>138</th>
    <th>139</th>
    <th>140</th>
    <th>141</th>
    <th>142</th>
    <th>143</th>
    <th>144</th>
    <th>145</th>
    <th>146</th>
    <th>147</th>
    <th>148</th>
    <th>149</th>
    <th>150</th>
    <th>151</th>
    <th>152</th>
    <th>153</th>
    <th>154</th>
    <th>155</th>
    <th>156</th>
    <th>157</th>
    <th>158</th>
    <th>159</th>
    <th>160</th>
    <th>161</th>
    <th>162</th>
    <th>163</th>
    <th>164</th>
    <th>165</th>
    <th>166</th>
    <th>167</th>
    <th>168</th>
    <th>169</th>
    <th>170</th>
    <th>171</th>
    <th>172</th>
    <th>173</th>
    <th>174</th>
    <th>175</th>
    <th>176</th>
    <th>177</th>
    <th>178</th>
    <th>179</th>
    <th>180</th>
    <th>181</th>
    <th>182</th>
    <th>183</th>
    <th>184</th>
    <th>185</th>
    <th>186</th>
    <th>187</th>
    <th>188</th>
    <th>189</th>
    <th>190</th>
    <th>191</th>
    <th>192</th>
    <th>193</th>
    <th>194</th>
    <th>195</th>
    <th>196</th>
    <th>197</th>
    <th>198</th>
    <th>199</th>
    <th>200</th>
    <th>201</th>
    <th>202</th>
    <th>203</th>
    <th>204</th>
    <th>205</th>
    <th>206</th>
    <th>207</th>
    <th>208</th>
    <th>209</th>
    <th>210</th>
    <th>211</th>
    <th>212</th>
    <th>213</th>
    <th>214</th>
    <th>215</th>
    <th>216</th>
    <th>217</th>
    <th>218</th>
    <th>219</th>
    <th>220</th>
    <th>221</th>
    <th>222</th>
    <th>223</th>
    <th>224</th>
    <th>225</th>
    <th>226</th>
    <th>227</th>
    <th>228</th>
    <th>229</th>
    <th>230</th>
    <th>231</th>
    <th>232</th>
    <th>233</th>
    <th>234</th>
    <th>235</th>
    <th>236</th>
    <th>237</th>
    <th>238</th>
    <th>239</th>
    <th>240</th>
    <th>241</th>
    <th>242</th>
    <th>243</th>
    <th>244</th>
    <th>245</th>
    <th>246</th>
    <th>247</th>
    <th>248</th>
    <th>249</th>
    <th>250</th>
    <th>251</th>
    <th>252</th>
    <th>253</th>
    <th>254</th>
    <th>255</th>
    <th>256</th>
    <th>257</th>
    <th>258</th>
    <th>259</th>
    <th>260</th>
    <th>261</th>
    <th>262</th>
    <th>263</th>
    <th>264</th>
    <th>265</th>
    <th>266</th>
    <th>267</th>
    <th>268</th>
    <th>269</th>
    <th>270</th>
    <th>271</th>
    <th>272</th>
    <th>273</th>
    <th>274</th>
    <th>275</th>
    <th>276</th>
    <th>277</th>
    <th>278</th>
    <th>279</th>
    <th>280</th>
    <th>281</th>
    <th>282</th>
    <th>283</th>
    <th>284</th>
    <th>285</th>
    <th>286</th>
    <th>287</th>
    <th>288</th>
    <th>289</th>
    <th>290</th>
    <th>291</th>
    <th>292</th>
    <th>293</th>
    <th>294</th>
    <th>295</th>
    <th>296</th>
    <th>297</th>
    <th>298</th>
    <th>299</th>
    <th>300</th>
    <th>301</th>
    <th>302</th>
    <th>303</th>
    <th>304</th>
    <th>305</th>
    <th>306</th>
    <th>307</th>
    <th>308</th>
    <th>309</th>
    <th>310</th>
    <th>311</th>
    <th>312</th>
    <th>313</th>
    <th>314</th>
    <th>315</th>
    <th>316</th>
    <th>317</th>
    <th>318</th>
    <th>319</th>
    <th>320</th>
    <th>321</th>
    <th>322</th>
    <th>323</th>
    <th>324</th>
    <th>325</th>
    <th>326</th>
    <th>327</th>
    <th>328</th>
    <th>329</th>
    <th>330</th>
    <th>331</th>
    <th>332</th>
    <th>333</th>
    <th>334</th>
    <th>335</th>
    <th>336</th>
    <th>337</th>
    <th>338</th>
    <th>339</th>
    <th>340</th>
    <th>341</th>
    <th>342</th>
    <th>343</th>
    <th>344</th>
    <th>345</th>
    <th>346</th>
    <th>347</th>
    <th>348</th>
    <th>349</th>
    <th>350</th>
    <th>351</th>
    <th>352</th>
    <th>353</th>
    <th>354</th>
    <th>355</th>
    <th>356</th>
    <th>357</th>
    <th>358</th>
    <th>359</th>
    <th>360</th>
    <th>361</th>
    <th>362</th>
    <th>363</th>
    <th>364</th>
    <th>365</th>
    <th>366</th>
    <th>367</th>
    <th>368</th>
    <th>369</th>
    <th>370</th>
    <th>371</th>
    <th>372</th>
    <th>373</th>
    <th>374</th>
    <th>375</th>
    <th>376</th>
    <th>377</th>
    <th>378</th>
    <th>379</th>
    <th>380</th>
    <th>381</th>
    <th>382</th>
    <th>383</th>
    <th>384</th>
    <th>385</th>
    <th>386</th>
    <th>387</th>
    <th>388</th>
    <th>389</th>
    <th>390</th>
    <th>391</th>
    <th>392</th>
    <th>393</th>
    <th>394</th>
    <th>395</th>
    <th>396</th>
    <th>397</th>
    <th>398</th>
    <th>399</th>
    <th>400</th>
    <th>401</th>
    <th>402</th>
    <th>403</th>
    <th>404</th>
    <th>405</th>
    <th>406</th>
    <th>407</th>
    <th>408</th>
    <th>409</th>
    <th>410</th>
    <th>411</th>
    <th>412</th>
    <th>413</th>
    <th>414</th>
    <th>415</th>
    <th>416</th>
    <th>417</th>
    <th>418</th>
    <th>419</th>
    <th>420</th>
    <th>421</th>
    <th>422</th>
    <th>423</th>
    <th>424</th>
    <th>425</th>
    <th>426</th>
    <th>427</th>
    <th>428</th>
    <th>429</th>
    <th>430</th>
    <th>431</th>
    <th>432</th>
    <th>433</th>
    <th>434</th>
    <th>435</th>
    <th>436</th>
    <th>437</th>
    <th>438</th>
    <th>439</th>
    <th>440</th>
    <th>441</th>
    <th>442</th>
    <th>443</th>
    <th>444</th>
    <th>445</th>
    <th>446</th>
    <th>447</th>
    <th>448</th>
    <th>449</th>
    <th>450</th>
    <th>451</th>
    <th>452</th>
    <th>453</th>
    <th>454</th>
    <th>455</th>
    <th>456</th>
    <th>457</th>
    <th>458</th>
    <th>459</th>
    <th>460</th>
    <th>461</th>
    <th>462</th>
    <th>463</th>
    <th>464</th>
    <th>465</th>
    <th>466</th>
    <th>467</th>
    <th>468</th>
    <th>469</th>
    <th>470</th>
    <th>471</th>
    <th>472</th>
    <th>473</th>
    <th>474</th>
    <th>475</th>
    <th>476</th>
    <th>477</th>
    <th>478</th>
    <th>479</th>
    <th>480</th>
    <th>481</th>
    <th>482</th>
    <th>483</th>
    <th>484</th>
    <th>485</th>
    <th>486</th>
    <th>487</th>
    <th>488</th>
    <th>489</th>
    <th>490</th>
    <th>491</th>
    <th>492</th>
    <th>493</th>
    <th>494</th>
    <th>495</th>
    <th>496</th>
    <th>497</th>
    <th>498</th>
    <th>499</th>
    <th>500</th>
    <th>501</th>
    <th>502</th>
    <th>503</th>
    <th>504</th>
    <th>505</th>
    <th>506</th>
    <th>507</th>
    <th>508</th>
    <th>509</th>
    <th>510</th>
    <th>511</th>
    <th>512</th>
    <th>513</th>
    <th>514</th>
    <th>515</th>
    <th>516</th>
    <th>517</th>
    <th>518</th>
    <th>519</th>
    <th>520</th>
    <th>521</th>
    <th>522</th>
    <th>523</th>
    <th>524</th>
    <th>525</th>
    <th>526</th>
    <th>527</th>
    <th>528</th>
    <th>529</th>
    <th>530</th>
    <th>531</th>
    <th>532</th>
    <th>533</th>
    <th>534</th>
    <th>535</th>
    <th>536</th>
    <th>537</th>
    <th>538</th>
    <th>539</th>
    <th>540</th>
    <th>541</th>
    <th>542</th>
    <th>543</th>
    <th>544</th>
    <th>545</th>
    <th>546</th>
    <th>547</th>
    <th>548</th>
    <th>549</th>
    <th>550</th>
    <th>551</th>
    <th>552</th>
    <th>553</th>
    <th>554</th>
    <th>555</th>
    <th>556</th>
    <th>557</th>
    <th>558</th>
    <th>559</th>
    <th>560</th>
    <th>561</th>
    <th>562</th>
    <th>563</th>
    <th>564</th>
    <th>565</th>
    <th>566</th>
    <th>567</th>
    <th>568</th>
    <th>569</th>
    <th>570</th>
    <th>571</th>
    <th>572</th>
    <th>573</th>
    <th>574</th>
    <th>575</th>
    <th>576</th>
    <th>577</th>
    <th>578</th>
    <th>579</th>
    <th>580</th>
    <th>581</th>
    <th>582</th>
    <th>583</th>
    <th>584</th>
    <th>585</th>
    <th>586</th>
    <th>587</th>
    <th>588</th>
    <th>589</th>
    <th>590</th>
    <th>591</th>
    <th>592</th>
    <th>593</th>
    <th>594</th>
    <th>595</th>
    <th>596</th>
    <th>597</th>
    <th>598</th>
    <th>599</th>
    <th>600</th>
    <th>601</th>
    <th>602</th>
    <th>603</th>
    <th>604</th>
    <th>605</th>
    <th>606</th>
    <th>607</th>
    <th>608</th>
    <th>609</th>
    <th>610</th>
    <th>611</th>
    <th>612</th>
    <th>613</th>
    <th>614</th>
    <th>615</th>
    <th>616</th>
    <th>617</th>
    <th>618</th>
    <th>619</th>
    <th>620</th>
    <th>621</th>
    <th>622</th>
    <th>623</th>
    <th>624</th>
    <th>625</th>
    <th>626</th>
    <th>627</th>
    <th>628</th>
    <th>629</th>
    <th>630</th>
    <th>631</th>
    <th>632</th>
    <th>633</th>
    <th>634</th>
    <th>635</th>
    <th>636</th>
    <th>637</th>
    <th>638</th>
    <th>639</th>
    <th>640</th>
    <th>641</th>
    <th>642</th>
    <th>643</th>
    <th>644</th>
    <th>645</th>
    <th>646</th>
    <th>647</th>
    <th>648</th>
    <th>649</th>
    <th>650</th>
    <th>651</th>
    <th>652</th>
    <th>653</th>
    <th>654</th>
    <th>655</th>
    <th>656</th>
    <th>657</th>
    <th>658</th>
    <th>659</th>
    <th>660</th>
    <th>661</th>
    <th>662</th>
    <th>663</th>
    <th>664</th>
    <th>665</th>
    <th>666</th>
    <th>667</th>
    <th>668</th>
    <th>669</th>
    <th>670</th>
    <th>671</th>
    <th>672</th>
    <th>673</th>
    <th>674</th>
    <th>675</th>
    <th>676</th>
    <th>677</th>
    <th>678</th>
    <th>679</th>
    <th>680</th>
    <th>681</th>
    <th>682</th>
    <th>683</th>
    <th>684</th>
    <th>685</th>
    <th>686</th>
    <th>687</th>
    <th>688</th>
    <th>689</th>
    <th>690</th>
    <th>691</th>
    <th>692</th>
    <th>693</th>
    <th>694</th>
    <th>695</th>
    <th>696</th>
    <th>697</th>
    <th>698</th>
    <th>699</th>
    <th>700</th>
    <th>701</th>
    <th>702</th>
    <th>703</th>
    <th>704</th>
    <th>705</th>
    <th>706</th>
    <th>707</th>
    <th>708</th>
    <th>709</th>
    <th>710</th>
    <th>711</th>
    <th>712</th>
    <th>713</th>
    <th>714</th>
    <th>715</th>
    <th>716</th>
    <th>717</th>
    <th>718</th>
    <th>719</th>
    <th>720</th>
    <th>721</th>
    <th>722</th>
    <th>723</th>
    <th>724</th>
    <th>725</th>
    <th>726</th>
    <th>727</th>
    <th>728</th>
    <th>729</th>
    <th>730</th>
    <th>731</th>
    <th>732</th>
    <th>733</th>
    <th>734</th>
    <th>735</th>
    <th>736</th>
    <th>737</th>
    <th>738</th>
    <th>739</th>
    <th>740</th>
    <th>741</th>
    <th>742</th>
    <th>743</th>
    <th>744</th>
    <th>745</th>
    <th>746</th>
    <th>747</th>
    <th>748</th>
    <th>749</th>
    <th>750</th>
    <th>751</th>
    <th>752</th>
    <th>753</th>
    <th>754</th>
    <th>755</th>
    <th>756</th>
    <th>757</th>
    <th>758</th>
    <th>759</th>
    <th>760</th>
    <th>761</th>
    <th>762</th>
    <th>763</th>
    <th>764</th>
    <th>765</th>
    <th>766</th>
    <th>767</th>
    <th>768</th>
    <th>769</th>
    <th>770</th>
    <th>771</th>
    <th>772</th>
    <th>773</th>
    <th>774</th>
    <th>775</th>
    <th>776</th>
    <th>777</th>
    <th>778</th>
    <th>779</th>
    <th>780</th>
    <th>781</th>
    <th>782</th>
    <th>783</th>
    <th>784</th>
    <th>785</th>
    <th>786</th>
    <th>787</th>
    <th>788</th>
    <th>789</th>
    <th>790</th>
    <th>791</th>
    <th>792</th>
    <th>793</th>
    <th>794</th>
    <th>795</th>
    <th>796</th>
    <th>797</th>
    <th>798</th>
    <th>799</th>
    <th>800</th>
    <th>801</th>
    <th>802</th>
    <th>803</th>
    <th>804</th>
    <th>805</th>
    <th>806</th>
    <th>807</th>
    <th>808</th>
    <th>809</th>
    <th>810</th>
    <th>811</th>
    <th>812</th>
    <th>813</th>
    <th>814</th>
    <th>815</th>
    <th>816</th>
    <th>817</th>
    <th>818</th>
    <th>819</th>
    <th>820</th>
    <th>821</th>
    <th>822</th>
    <th>823</th>
    <th>824</th>
    <th>825</th>
    <th>826</th>
    <th>827</th>
    <th>828</th>
    <th>829</th>

---

## Page 9

OPERATION OF MOLTEN-SALT CONVECTION LOOPS IN THE ORR

H. C. Savage
E. L. Compere
J. M. Baker
E. G. Bohlmann

ABSTRACT

Two molten-salt convection loops have been operated in beam hole HN-1 of the Oak Ridge Research Reactor. Both loops contained molten-fluoride fuel salt (7LiF-BeF2-ZrF4-UF4) with enriched uranium varying in concentration up to 2.1 mole %.

Irradiation of the first molten-salt convection loop experiment in the ORR was terminated on August 8, 1966, after 1484 hr of in-pile operation and development of 1.1 × 10^{18} fissions/cc (0.27% 235U burnup) in the 7LiF-BeF2-ZrF4-UF4 (65.16-28.57-4.90-1.36 mole %) fuel. Average fuel power densities up to 105 w/cc of salt were obtained in the fuel channels of the core of MSRE-grade graphite.

Irradiation of the second loop experiment in the ORR was terminated on April 4, 1967, after 1955 hr of in-pile operation and development of 8.2 × 10^{18} fissions/cc (1.2% 235U burnup) in the 7LiF-BeF2-ZrF4-UF4 (65.26-28.17-4.84-1.73 mole%) fuel. (The uranium concentration was increased to 2.1 mole % for a short time near the end of the experiment.) Average fission heat density in the fuel salt channels of the graphite core was 165 w/cc when at full power.

Successful operation of the major heating, cooling, temperature control, and sampling systems was demonstrated; however, both loop experiments were terminated because of breaks in the primary loop systems.

1. INTRODUCTION

The molten-salt convection loops are designed to irradiate a representative molten-salt fuel circulating in contact with graphite and Hastelloy N at fuel fission power densities up to 200 w/cc in the Oak Ridge Research Reactor. Long-term in-pile operation (one year) to achieve high uranium burnup (up to 50%) is an objective of the irradiation experiments. Provisions for sampling and replacement of both gas and salt permit conditions in the loop to be determined and to be altered during operation.

---

## Page 10

Irradiation experiments in the loop allow us to study the graphite-salt compatibility, Hastelloy N-salt compatibility, fuel-salt stability, and fission-product chemistry. The interaction of fission products with graphite, metal, fuel and gas phases can be investigated, as can the effects of irradiation on the respective materials.

In order to maintain and control temperatures around the loop circuit, sufficient heating and cooling capacity is provided to remove up to 14 kw of fission and gamma heat generated at full power operation and to maintain the salt molten when the reactor is shut down.

Operational experience with two in-pile molten-salt loop experiments is described in this report.

2. DESCRIPTION OF REACTOR IRRADIATION FACILITY

Both in-pile molten-salt loops were operated in horizontal beam hole HN-1 of the ORR (Fig. 1), which is approximately 8 in. diam and extends 12 ft from a point adjacent to the reactor lattice to the outside face of the reactor shielding. Two shielded equipment chambers contain the necessary auxiliary equipment needed for the salt sampling and addition system. Beam hole HN-1 and the associated instrumentation were previously used to operate in-pile loop experiments with uranyl sulfate solutions and thorium oxide slurries in support of the Homogeneous Reactor Program.

3. DESCRIPTION AND OPERATION OF FIRST LOOP EXPERIMENT

3.1 Description

The main body of the loop assembly was fabricated of 2-in. sched-40 Hastelloy N (INOR-8) pipe which contained a graphite core. The graphite core had eight 1/4-in. holes which served as fuel passages. Fuel volume in the graphite core was ~43 cm^3 in a total loop fuel volume of ~75 cm^3. A gas separation tank served as a salt reservoir and provided for a liquid-vapor interface. A return line from the gas separation tank to the bottom of the graphite core completed the loop circuit. Calrod electric heaters and cooling coils imbedded in a sprayed nickel matrix surrounded the core section, gas separation tank, and return line to provide temperature control and to maintain the thermal gradients necessary to induce convective

---

## Page 11

ORNL-DWG 56-7152

GAS SAMPLE LINE
REACTOR LATTICE
AUTOCLAVE (ROTATED 90°)
SALT SAMPLE LINE
NORTH FACILITY
REACTOR SHIELD
BEAMHOLE LINER
SHIELD PLUG
SMALL EQUIPMENT CHAMBER
LARGE EQUIPMENT CHAMBER

Fig. 1. In-Pile Molten-Salt Loop Facility, ORR HN-1.

---

## Page 12

flow. A drawing of the convection loop assembly is shown in Fig. 2, and Fig. 3 is a photograph of the partially assembled loop showing the fuel flow channels in the core graphite.

Tubes of capillary dimensions interconnected the vapor space of the gas separation tank with remotely located pressure monitoring equipment and a gas sampling and addition system. The salt sample line (0.100 in. OD × 0.050 in. ID) was ~12 ft long and was traced with electric calrod heaters which were imbedded, along with the sample line, in a sprayed nickel matrix. The sample line was routed to the salt sampling and addition system in the shielded equipment chamber at the reactor shield face.

A manually operated retraction screw was used to position the loop so that the neutron flux and resultant nuclear power generation in the loop could be varied from the maximum (fully inserted position) to ~1% of maximum by retracting the loop package some 9 in. away from the reactor lattice. Figure 4 is a diagram of the salt sampling and addition system, and Fig. 5 is a photograph of the system as fabricated for the second in-pile loop.

3.2 Operation

The loop package (shield plug, sampling and addition system, and loop assembly) was operated in an out-of-pile mockup facility for 187 hr with solvent salt without uranium. Composition of the solvent salt was 7LiF-BeF2-ZrF4 (64.7-30.1-5.2 mole %). Nominal operating temperatures around the loop ranged from 650°C in the core section to 550°C in the cold leg return line. During this out-of-pile test period, three salt samples were removed from the loop and five salt additions were made without difficulty. Salt circulation in the loop was estimated to be 5 to 10 cc/min based on heat balance measurements around the cold leg.

The loop was removed from the mockup facility and installed in beam hole HN-1 of the ORR and brought to operating temperature on June 9, 1966. Operation with solvent salt continued until July 27, 1967, when enriched uranium (as 7LiF-UF4 eutectic) was added. In-pile operation was continued until August 10, 1966, when the reactor was shut down and the loop removed because of a fuel leak from a break in the capillary sample line near its point of attachment to the loop core section.

---

## Page 13

SALT RESERVOIR
HEATER
GAS SAMPLE LINE
THERMOCOUPLE WELL
SALT LEVEL
PRESSURE MONITOR LINE
SALT FLOW PASSAGE
THERMOCOUPLE WELL
GRAPHITE CORE
HEATER
COOLING JACKET
HEATER
COOLER
COOLING COIL
AUTOCLAVE
HEATER
THERMOCOUPLE
COLD LEG
SALT SAMPLE LINE
HEATER

Fig. 2. In-Pile Molten-Salt Convection Loop No. 1.

---

## Page 14

FIG. 3. Photograph of Partially Assembled Salt Loop No. 1.

GAS SEPARATION TANK
ELECTRIC HEATERS
RETURN LINE
HASTELLLOY N BODY
GRAPHITE CORE

---

## Page 15

Fig. 4. Salt Sampling and Addition System, In-Pile Molten-Salt Loop.

---

## Page 16

Fig. 5. Photograph of Salt Sampling and Addition System.

---

## Page 17

During in-pile operation two salt samples were removed from the loop and three salt additions were made. While preparing to remove salt sample No. 8, a leak was detected in the sampling system. This leak precluded further sampling operation. Even though no additional samples could be taken, the addition of \( ^7 \)LiF-UF\(_4\) fuel and one final addition of solvent salt to adjust the loop inventory were subsequently made.

A tabulation of the operating time for the first loop is given in Table 1. Operating temperatures around the loop circuit with the reactor down and at full power (30 Mw) and with the loop fully inserted are shown in Table 2. Thermocouple locations for the temperatures shown in Table 2 are noted in Fig. 6. Total nuclear heat generated in the loop as a function of distance from the reactor tank is shown in Fig. 7.

Table 1. Operating Time Under Various Conditions for In-Pile Molten-Salt Loop No. 1

<table>
  <tr>
    <th>Salt in Loop</th>
    <th>Reactor Power</th>
    <th>Operating Time (hr)</th>
  </tr>
  <tr>
    <td>Solvent<sup>a</sup></td>
    <td>0</td>
    <td>330<sup>b</sup></td>
  </tr>
  <tr>
    <td></td>
    <td>30 Mw</td>
    <td>1025</td>
  </tr>
  <tr>
    <td>Fuel<sup>c</sup></td>
    <td>0</td>
    <td>27</td>
  </tr>
  <tr>
    <td></td>
    <td>30 Mw</td>
    <td>289</td>
  </tr>
  <tr>
    <td colspan="2">Total</td>
    <td>1671</td>
  </tr>
</table>

<sup>a</sup>Solvent salt composition = \( ^7 \)LiF-BeF\(_2\)-ZrF\(_4\) (64.7-30.1-5.2 mole %).
<sup>b</sup>Includes 187 hr of out-of-pile mockup operation.
<sup>c</sup>Fuel salt composition = \( ^7 \)LiF-BeF\(_2\)-ZrF\(_4\)-UF\(_4\) (65.16-28.57-4.90-1.36 mole %).

---

## Page 18

Table 2. Typical Loop Temperatures with Solvent Salt and Fuel Salt with the ORR at 30 Mw for In-Pile Molten-Salt Loop No. 1

<table>
  <tr>
    <th rowspan="2">Thermocouple Number</th>
    <th rowspan="2">Location<sup>a</sup></th>
    <th colspan="2">Core Section</th>
    <th colspan="2">Gas Separation Tank</th>
    <th colspan="2">Return Line (Cold Leg)</th>
  </tr>
  <tr>
    <th>Solvent Salt Temp, °C</th>
    <th>Fuel Salt Temp, °C</th>
    <th>Solvent Salt Temp, °C</th>
    <th>Fuel Salt Temp, °C</th>
    <th>Solvent Salt Temp, °C</th>
    <th>Fuel Salt Temp, °C</th>
  </tr>
  <tr>
    <td>1</td>
    <td>Core bottom</td>
    <td>624</td>
    <td>568</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>2</td>
    <td>Lower fuel passage</td>
    <td>635</td>
    <td>625</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>3</td>
    <td>Upper fuel passage</td>
    <td>670</td>
    <td>784</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>4</td>
    <td>Graphite center</td>
    <td>671</td>
    <td>634</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>5</td>
    <td>Graphite OD</td>
    <td>656</td>
    <td>648</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>6</td>
    <td>Core top</td>
    <td>657</td>
    <td>762</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>7</td>
    <td>Inlet well</td>
    <td></td>
    <td></td>
    <td>604</td>
    <td>721</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>8</td>
    <td>Outlet well</td>
    <td></td>
    <td></td>
    <td>602</td>
    <td>636</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>9</td>
    <td>Gas space</td>
    <td></td>
    <td></td>
    <td>589</td>
    <td>626</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>10</td>
    <td>Top</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td>597</td>
    <td>598</td>
  </tr>
  <tr>
    <td>11</td>
    <td>Center</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td>579</td>
    <td>591</td>
  </tr>
  <tr>
    <td>12</td>
    <td>Bottom</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td>514</td>
    <td>540</td>
  </tr>
  <tr>
    <td>13</td>
    <td>At core inlet</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td>584</td>
    <td>590</td>
  </tr>
</table>

<sup>a</sup>Refer to Fig. 6.

---

## Page 19

* THERMOCOUPLES (2) AND (3) WERE IN TWO DIFFERENT FUEL CHANNELS

Fig. 6. Thermocouple Locations for Molten-Salt Loop No. 1.

---

## Page 20

![Nuclear Heat Generation in Molten-Salt Loop No. 1.](https://i.imgur.com/3Q5z5QG.png)

Fig. 7. Nuclear Heat Generation in Molten-Salt Loop No. 1.

---

## Page 21

4. EVALUATION OF SYSTEM PERFORMANCE, IN-PIIE SALT LOOP NO. 1

Several failures of component parts of the loop and associated systems occurred during in-pile operation. Finally, leakage of fuel salt from a break in the salt sample line caused the first loop experiment to be terminated. All parts of the system which failed were examined in hot cell facilities to determine the cause of failure before proceeding with design and fabrication of loop No. 2. These failures and the loop performance are discussed below.

4.1 Temperature Control

Heaters. The molten-salt loop package used 21 heaters to control salt temperature in the loop and to heat the salt sample line and associated sampling and addition system. All heaters were 1/8 in. OD, Inconel sheathed, magnesium-oxide insulated, with a Nichrome V heating element. These heaters are designed for continuous operation at temperatures to 870°C. The heaters on the loop circuit were operated continuously at various power levels while those on the sampling and addition systems were used intermittently as required. There were no heater failures during the 1671 hr of loop operation.

Coolers. Four separate coolers were used to remove the 8.8 kw of fission and gamma heat produced when the loop was fully inserted and, in conjunction with the electric heaters, provided temperature control. Two of these coolers consisting of 1/4-in. × 0.035-in. wall, 304 stainless steel cooling coils, which used air and/or an air-water mixture as coolant, surrounded the core section where the maximum nuclear heat generation occurred. The two coolers provided for countercurrent coolant flow. Coolant for the No. 1 cooler entered at the top of the core section and exited at the bottom. Coolant for the No. 2 cooler entered at the bottom and exited at the top. Both cooling coils were wrapped around the core section in machined grooves, tack welded at each end to hold the coil in place, and then bonded to the Hastelloy N core body with nickel-sprayed material.

Another cooler consisting of a 3/16-in. OD × 0.035-in. wall, Inconel cooling coil, which used only air as coolant, was used on the cold leg. For the gas separation tank an annular jacket cooler of 1/16-in. thick 304

---

## Page 22

stainless steel with air as the coolant medium was used. Although calculations indicated that this cooling method would be adequate, air alone proved to be inadequate to maintain the temperature of the gas separation tank at temperatures below 600°C and a water injection system was added to the incoming air after in-pile operation had commenced.

The heat removal rate of the loop coolers was entirely adequate, except for the gas separation tank as noted above, to remove the 8.8 kw of fission and gamma heat generated when the reactor was at its maximum power of 30 Mw and with the loop in the fully inserted position. Even after the loss of one of the two cooling coils (see below) around the loop core section, the loop could be operated at full power (8.8 kw).

4.2 Problems Encountered During In-Pile Operation

Shortly before the addition of uranium to the loop, tests indicated that the No. 1 core cooler was leaking at a point near the loop (inside the loop container can). This cooler was removed from service by plugging off both ends. However, by referring to Table 2, it can be seen that temperatures in the top section of the loop core were quite high (up to 784°C in the upper fuel passage) because of the loss of the No. 1 cooler. Subsequent examination of the loop in the hot cells showed that this cooling coil had broken at the point of attachment to the core body on the exit end. A photograph of the break is shown in Fig. 8, and a photomicrograph of the break is shown in Fig. 9.

After the uranium addition, the reactor was brought to 30 Mw and the loop was inserted in incremental steps over a period of ~160 hr in order to measure nuclear heat generation and to test operation. After ~92 hr of operation in the fully inserted position, a leak in the cooling jacket around the gas separation tank (using an air-water mixture as coolant) allowed water to enter the loop container causing erratic temperatures in the bottom part of the loop - especially at the salt sample line. Subsequently, water entered the small equipment chamber at the face of the reactor shielding where it was detected by a water level probe.

The reactor was shut down, the equipment chamber opened and dried, and reactor operation resumed. Because of the leak in the jacket cooler, water

---

## Page 23

Fig. 8. Photograph of Broken Coolant Coil, Molten-Salt Loop No. 1.

---

## Page 24

Fig. 9. Photomicrograph of Coolant Coil Break, Molten-Salt Loop No. 1.

---

## Page 25

injection could not be used in the cooling air to the gas separation tank, and this loss of cooling capacity limited the loop operation to a position at 1 in. retracted (~70% of full power). A few hours after reactor startup the loop was retracted out of the high flux region and the salt was frozen when high radiation levels were observed in the charcoal trap in the loop container off-gas line - indicating fission-product leakage from the loop.

Preparations for loop removal were begun, and on August 10, 1966, the reactor was shut down and the loop removed from beam hole HN-1.

Examination of the loop in hot cell facilities showed that fuel salt had leaked from the loop at a break in the salt sample line near its point of attachment to the loop core section. It appears that this failure can be attributed to the water leakage described above, which caused the nickel spray bonding the heaters to the salt sample line to break, leaving the capillary sample line (0.100 in. OD × 0.050 in. ID) unsupported. This line then failed because of excessive mechanical stresses.

Table 3 is a tabulation of the component failures which occurred during in-pile operation of loop No. 1.

Table 3. Tabulation of Component Failures Observed in In-Pile Loop No. 1

<table>
  <tr>
    <th>Description of Failure</th>
    <th>Material</th>
    <th>Probable Cause</th>
  </tr>
  <tr>
    <td>Break in a capillary tube in the sampling and addition system</td>
    <td>Hastelloy N</td>
    <td>Mechanical stress</td>
  </tr>
  <tr>
    <td>Break in 1/4-in. tubing used for loop cooler No. 1 at point of attachment to loop</td>
    <td>304 SS</td>
    <td>Unknown, but probably associated with mechanical forces from thermal expansion of cooler discharge line</td>
  </tr>
  <tr>
    <td>Leak in seal weld of cooler jacket around gas separation tank</td>
    <td>304 SS</td>
    <td>Unknown, but probably due to poor quality of seal weld</td>
  </tr>
  <tr>
    <td>Break in salt sample line near point of attachment to loop</td>
    <td>Hastelloy N</td>
    <td>Mechanical stress resulting from loss of support when nickel spray matrix surrounding line cracked off</td>
  </tr>
</table>

---

## Page 26

5. DESCRIPTION AND OPERATION OF IN-PILE SALT LOOP NO. 2

5.1 Loop Description

The design of the second in-pile salt convection loop was essentially identical to the first loop experiment and is shown in Fig. 10. Problems encountered in the first experiment, described previously, and subsequent postirradiation hot-cell examination led to modifications to the second loop which were designed to eliminate these problems. These modifications are described below.

5.1.1 Core Cooling Coils

The material for the 1/4-in. OD × 0.035-in. wall core coolant tubes was changed from 304 stainless steel to Inconel for the second loop. Although stainless steel tubing should have been entirely adequate for the intended service, Inconel is the preferred material for exposure to high-temperature steam (~400°C) generated when air-water mixtures are used as coolant. Since the rupture of the No. 1 core cooler occurred adjacent to a point where the tube was tack welded to the core wall, the tack weld was eliminated in favor of a mechanical strap attachment. Further, an expansion loop to relieve stresses was included in each of the coolant tube outlet lines. A test of the adequacy of the modified core cooling coils was made by operating a mockup of the redesigned coil with air-water mixtures as coolant for more than 400 hr at temperatures expected in-pile, including 120 thermal shock cycles (600-350°C), with no sign of difficulty. Thermal cycling occurs during a reactor setback and startup, and it was estimated that no more than about 20 such thermal cycles would occur during a year of operation.

5.1.2 Salt Sample Line

The two failures which occurred in the capillary tube (0.100 in. OD × 0.050 in. ID) used in the salt sampling and addition system of loop No. 1 resulted from excessive mechanical stress. Consequently, the wall thickness of these tubes was increased (0.170 in. OD × 0.060 in. ID), and additional mechanical support was added - particularly on the section of the line for a distance of ~9 in. from its point of attachment to the loop core.

---

## Page 27

Fig. 10. Photograph of In-Pile Molten-Salt Loop No. 2.

---

## Page 28

5.1.3 Cooler for the Gas Separation Tank

The cooling jacket of 1/16-in.-thick stainless steel surrounding the reservoir tank used in the first loop was replaced by an Inconel tube wrapped around the outside of the tank and attached by means of sprayed-on nickel. Also, provisions for use of an air-water mixture as coolant were added since it was found that air alone did not provide sufficient cooling in the first experiment.

5.1.4 Salt Flow by Convection

Continuous salt circulation by thermal convection was not maintained in the first experiment, and salt flow rates of 5 to 10 cm^3/min were substantially below the calculated rate of ~45 cm^3/min for a temperature difference of 100°C between the salt in the loop core section and in the cold leg. It was concluded that the occasional loss of salt circulation was caused by gas accumulation in the top of the core section where salt from the eight 1/4-in. fuel passages in the graphite was collected in an annular ring before entering the gas separation tank. The low salt flow rate could also be partially attributed to flow restriction caused by the design of the top and bottom salt flow passages in the graphite core. Accordingly, the salt flow channels at the top and bottom of the eight 1/4-in. holes in the graphite core were redesigned to provide a better flow pattern as shown in Fig. 11 which can be compared with the original design (Fig. 3). Further, the top and bottom of the core section, horizontally oriented on the first loop, were inclined at 5° to minimize trapping of gas.

5.2 Operation of In-Pile Salt Loop No. 2

5.2.1 Out-of-Pile Test Operation

The loop package was operated in the out-of-pile mockup facility for 248 hr. In order to remove potential contaminants such as oxygen, water, etc., the empty loop was flushed with argon gas and vacuum pumped at 600°C for 20 hr. The loop was charged with solvent salt (without uranium) and operated for 77 hr and then drained to flush the loop. A second charge of

---

## Page 29

GRAPHITE CORE
CORE OUTLET
SALT CHANNELS
HASTELLOY N BODY
COLD LEG RETURN LINE

Fig. 11. Photograph of Partially Assembled Loop No. 2.

---

## Page 30

solvent salt was subsequently added, and operation at temperature was continued for an additional 171 hr. During these mockup operations, 15 salt samples were removed from the loop and 12 salt additions were made. No. problems were encountered.

Salt circulation by convective flow was estimated to be 30 to 40 cc/min as determined both by heat balance measurements around the cold leg return line and by adding an increment of heat in a stepwise fashion to one point in the loop and recording the time required for the heated salt to traverse a known distance as recorded on thermocouples around the loop circuit. This flow rate is a five-fold increase over the rate observed in loop No. 1 and is attributed to the modifications described previously. However, occasional loss of flow still occurred. One possible explanation for this is that a sufficient temperature difference was not maintained between the salt in the hot and cold legs. This is supported by the fact that flow, when lost, could be restored by adjusting the temperature around the loop circuit. Since occasional flow loss did not adversely affect the loop operation in-pile, this was not considered to be a problem of any serious consequence.

After satisfactorily completing out-of-pile testing, the loop was transferred to the ORR, installed in beam hole HN-1, and in-pile operation was begun on January 12, 1967.

5.2.2 In-Pile Operation of Loop No. 2

At the start of in-pile operation, the loop contained the solvent salt charged to the loop during the mockup operation. In-pile operation with this solvent salt continued for 417 hr during which the loop was operated at various distances from the reactor lattice to determine operating parameters and to measure gamma heat generation. Uranium as \( ^7 \)LiF-UF\(_4\) eutectic (93% enriched) was added on January 30, 1967, to bring the uranium concentration in the salt to 1.72 mole %, which was expected to produce an average fission-power generation of 200 w/cm\(^3\) in the 43 cm\(^3\) of fuel salt in the core section. This estimate was based on an expected average thermal neutron flux of \( \sim 2 \times 10^{13} \) in beam hole HN-1. Subsequent measurements of the nuclear power generation as a function of distance from the reactor lattice gave a value of 165 w/cm\(^3\) for average core fission-power density with the loop fully inserted (Fig. 12). This indicated that the flux was \( \sim 1 \times 10^{13} \).

---

## Page 31

ORNL-DWG 67-10155

NUCLEAR HEAT (kilowatts)

FISSION AND GAMMA
FISSION
GAMMA

LOOP POSITION, DISTANCE FROM REACTOR TANK TO CENTER OF GRAPHITE CORE (in.)

Fig. 12. Nuclear Heat Generation in Molten-Salt Loop No. 2.

---

## Page 32

In order to increase the fission-power density in the loop, a second addition of enriched uranium (as \( ^7\mathrm{LiF}\)-UF\(_4\) eutectic) was made on March 7, 1967, to bring the uranium concentration in the fuel salt to 2.1 mole \%. This addition was expected to increase the average fission-power density to the desired value of 200 w/cm\(^3\) average in the loop core (graphite) region. However, as a result of a rearrangement of the fuel loading in the ORR just prior to the second addition of uranium, there was essentially no increase in fission power. This rearrangement of the reactor fuel reduced the thermal flux in beam hole HN-1 in an amount sufficient to compensate for the increased uranium in the fuel salt. Previous rearrangements presumably also accounted for the lower than anticipated neutron flux observed initially.

Loop operation was continued and the ORR was brought to full power (30 Mw) on March 11, 1967. On March 14 the reading of the radiation monitor on the charcoal trap in the loop container sweep gas line had increased to 18 mr/hr from the normal level of essentially zero. Some 8 hr later the radiation level had increased to 3.4 r/hr. This reading did not increase further until March 17 when it increased rapidly (over a period of ~3 hr) to ~100 r/hr which indicated leakage of fission products from the loop into the container can surrounding it. At this point the loop was retracted out of the high flux and the loop temperatures were reduced to ~400°C to freeze the salt. This caused the radiation in the charcoal trap to decrease to ~1 r/hr over a 15-hr period.

From March 17 to March 23, 1967, the loop was operated in a position where the flux levels were 1 to 2% of that when the loop was fully inserted. During this time, the fuel salt was kept frozen (~400°C) except for brief periods when it was melted in an attempt to locate the point of leakage. It was concluded that the leak was in the vicinity of the gas separation tank and continued operation of the loop was not possible.

From March 27 to March 31, 1967, the fuel salt was drained from the loop by sampling. By this procedure, requiring removal of 10 samples (12 to 25 g per sample), the loop inventory was reduced from 216.8 g to 2.1 g. The ORR was shut down on April 4, 1967, and the loop removed from beam hole HN-1 and transferred to hot cell facilities for examination.

Hours of operation with both solvent salt and fuel salt and with the ORR at zero power and 30 Mw are tabulated in Table 4. Typical operating

---

## Page 33

temperatures around the loop with fuel salt and solvent salt when the loop was in the maximum thermal flux position are shown in Table 5. Figure 13 shows the location of thermocouples on molten-salt loop No. 2.

Table 4. Operating Time Under Various Conditions for In-Pile Molten-Salt Loop No. 2

<table>
  <tr>
    <th>Salt in Loop</th>
    <th>Reactor Power</th>
    <th>Operating Time (hr)</th>
  </tr>
  <tr>
    <td rowspan="2">Solvent<sup>a</sup></td>
    <td>0</td>
    <td>325<sup>b</sup></td>
  </tr>
  <tr>
    <td>30 Mw</td>
    <td>341</td>
  </tr>
  <tr>
    <td rowspan="2">Fuel<sup>c</sup></td>
    <td>0</td>
    <td>168</td>
  </tr>
  <tr>
    <td>30 Mw</td>
    <td>1369</td>
  </tr>
  <tr>
    <td colspan="2"></td>
    <td>2203</td>
  </tr>
</table>

<sup>a</sup> Solvent salt composition = \( ^7\mathrm{LiF}\)-\( \mathrm{BeF}_2\)-\( \mathrm{ZrF}_4 \) (65.7-30.1-5.2 mole %).
<sup>b</sup> Includes 248 hr of out-of-pile mockup operation.
<sup>c</sup> Fuel salt composition = \( ^7\mathrm{LiF}\)-\( \mathrm{BeF}_2\)-\( \mathrm{ZrF}_4\)-\( \mathrm{UF}_4 \) (65.3-28.2-4.8-1.7 mole %) and (65.4-27.8-4.8-2.1 mole %).

6. EXAMINATION OF FAILURE IN CORE OUTLET PIPE

Following its removal from the reactor, the loop package was transferred to hot-cell facilities where the convection loop was removed from its container can for examination. No evidence of salt leakage from the loop was seen by visual examination. The loop was then pressurized to ~100 psig with helium and "Leak Tec" solution applied to the external surfaces of the loop. By this technique a gas leak was observed in the core outlet tube adjacent to the point where it was attached to the core body. Figure 14 is a photograph of the loop taken in the hot cell and indicates the point where the gas leak was seen. Subsequently, sections of the loop were cut out for metallographic examination and a crack through the wall

---

## Page 34

Table 5. Typical Loop Temperatures with Solvent Salt and Fuel Salt with the ORR at 30 Mw for In-Pile Molten-Salt Loop No. 2

<table>
  <tr>
    <th rowspan="2">Thermocouple Number</th>
    <th rowspan="2">Location<sup>a</sup></th>
    <th colspan="2">Core Section</th>
    <th colspan="2">Gas Separation Tank</th>
    <th colspan="2">Return Line (Cold Leg)</th>
  </tr>
  <tr>
    <th>Solvent Salt Temp, °C</th>
    <th>Fuel Salt Temp, °C</th>
    <th>Solvent Salt Temp, °C</th>
    <th>Fuel Salt Temp, °C</th>
    <th>Solvent Salt Temp, °C</th>
    <th>Fuel Salt Temp, °C</th>
  </tr>
  <tr>
    <td>1</td>
    <td>Core bottom</td>
    <td>590</td>
    <td>535</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>2</td>
    <td>Lower fuel passage</td>
    <td>619</td>
    <td>588</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>3</td>
    <td>Upper fuel passage</td>
    <td>661</td>
    <td>655</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>4</td>
    <td>Graphite center</td>
    <td>651</td>
    <td>543</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>5</td>
    <td>Graphite OD</td>
    <td>648</td>
    <td>510</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>6</td>
    <td>Core top</td>
    <td>698</td>
    <td>672</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>7</td>
    <td>Core outlet pipe</td>
    <td>668</td>
    <td>730</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>8</td>
    <td>Inlet well</td>
    <td></td>
    <td></td>
    <td>524</td>
    <td>543</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>9</td>
    <td>Outlet well</td>
    <td></td>
    <td></td>
    <td>577</td>
    <td>578</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>10</td>
    <td>Gas space</td>
    <td></td>
    <td></td>
    <td>529</td>
    <td>450</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>11</td>
    <td>Top</td>
    <td></td>
    <td>535</td>
    <td></td>
    <td></td>
    <td>535</td>
    <td>544</td>
  </tr>
  <tr>
    <td>12</td>
    <td>Center</td>
    <td></td>
    <td>548</td>
    <td></td>
    <td></td>
    <td>548</td>
    <td>560</td>
  </tr>
  <tr>
    <td>13</td>
    <td>Bottom</td>
    <td></td>
    <td>586</td>
    <td></td>
    <td></td>
    <td>586</td>
    <td>617</td>
  </tr>
  <tr>
    <td>14</td>
    <td>At core inlet</td>
    <td></td>
    <td>575</td>
    <td></td>
    <td></td>
    <td>575</td>
    <td>577</td>
  </tr>
</table>

<sup>a</sup>Refer to Fig. 13.

---

## Page 35

Fig. 13. Thermocouple Location for Molten-Salt Loop No. 2.

---

## Page 36

LEAK AREA
GAS SEPARATION TANK
COLD LEG
CORE
SALT SAMPLE LINE

Fig. 14. Postirradiation Photograph of Molten-Salt Loop No. 2 Showing Location of Leak in Core Outlet Pipe.

---

## Page 37

of the Hastelloy N pipe (0.406 in. OD × 0.300 in. ID) was found. Figure 15 is a photomicrograph of the crack which extended almost completely around the circumference of the pipe. There was no evidence that fuel salt had leaked through the crack and only gaseous fission products had escaped.

7. DISCUSSION AND CONCLUSIONS

The four failures encountered during operation of loop No. 1 were examined in hot-cell facilities. Based on this examination and the operating history of the loop, corrective measures were taken in the design and construction of loop No. 2 (refer to Section 5). None of these failures were encountered during the operation of in-pile salt loop No. 2.

Analysis of the causes of the failure of the outlet pipe in loop No. 2 had led to the conclusion that this failure was probably caused by excessive stresses resulting from differential thermal expansion of the loop components (core, cold leg, gas separation tank, and outlet pipe). Computer code MEC-21 (ref. 1) was used to determine the stresses developed due to the thermal expansion of the piping system. Calculations of the piping stresses in the loop were made for two conditions: (1) for the temperature profile around the loop at full power operating conditions, and (2) for the temperature profile changes observed during a reactor setback.

For both conditions (1) and (2) the piping stress analysis indicates that the maximum stress from thermal expansion occurs in the core outlet pipe where the failure occurred. For the normal operating condition the bending moment produces a stress of ~10,000 psi in the pipe wall (tension on the top and compression on the bottom). For the temperatures encountered during a reactor setback, the direction of the bending moment is reversed causing a stress of ~17,000 psi in the pipe wall (compression on top and tension on bottom).

The entire loop was fabricated on Hastelloy N (INOR-8) which is also the material used for the MSRE. Materials used in the loop were obtained from the MSRE stock of specially ordered heats of Hastelloy N. Data on the

1James H. Griffin, A Piping Flexibility Analysis Program, LA-2929 (July 1964).

---

## Page 38

Fig. 15. Photomicrograph of Crack in Hastelloy N Outlet Pipe, Molten-Salt Loop No. 2 (~200x).

---

## Page 39

properties of Hastelloy N at temperatures of interest in the Molten-Salt Reactor Program and the effect of irradiation on these properties have been summarized by R. B. Briggs.2

Data contained in the referenced report2 indicate that, for a temperature of 1200°F (650°C) and for an irradiation dose of \( 5 \times 10^{19} \) nvt, stresses of 8000 to 10,000 psi would produce rupture after 10,000 hr. Stress-rupture properties of Hastelloy N at the 1350°F (732°C) temperature of the core outlet pipe and after an irradiation dose of \( 5 \times 10^{19} \) nvt are below those at the temperature of 1200°F (650°C) used for design purposes.3

For the in-pile molten-salt loop there are no significant primary stresses since the loop is operated at or near the ambient pressure (loop pressure is maintained between 12 and 20 psia). Thermal stresses, although important, are usually of less concern because once encountered they tend to be self-limiting provided the material has sufficient ductility. However, tests indicate that the ductility of Hastelloy N is reduced such that strains of 1 to 3% can result in fracture at temperatures of 1200 to 1300°F and an irradiation dose of \( 1 \times 10^{19} \) nvt or more.

For the design of the in-pile salt loop, thermal stresses in the core wall (Hastelloy N) and in the core cooling coil (304 stainless steel for loop No. 1 and Inconel for loop No. 2) were evaluated. Based on heat flow at 10 kw of nuclear heat generation, these stresses were estimated to be about 10,000 psi. For the core wall at 650°C and a dose rate of up to \( 1 \times 10^{13} \) n/cm\(^2\).sec, this thermal stress was considered acceptable for operating times to 10,000 hr or more than the one year projected as the maximum time of in-pile operation. Stresses caused by differential thermal expansion of the loop pipe were not calculated prior to in-pile operation. For normal operating conditions temperature differences of 50 to 100°C around the loop circuit did not seem sufficient to produce undue stresses. In particular, no evidence of stress or any other failure was observed during in-pile operation of loop No. 1.

2R. B. Briggs, Effects of Irradiation on Service Life of MSRE, ORNL-CF-66-5-16 (May 4, 1966).

3H. E. McCoy, Jr., and J. R. Weir, Jr., In- and Ex-Reactor Stress-Rupture Properties of Hastelloy N Tubing, ORNL-TM-1906 (Sept. 1967).

---

## Page 40

It now appears that several factors could have caused the failure in the core outlet pipe. First, the temperature of the section of pipe where failure occurred was at a temperature of ~1350°F (732°C). Thus, a thermal stress of ~10,000 psi calculated to exist in the outlet pipe may have been sufficient to cause failure. A second and more likely cause of failure is the rapid stress reversal (+10,000 psi to -17,500 psi) calculated for the thermal shock caused by a reactor setback. Approximately six such cycles were encountered during in-pile operation. In particular one such cycle occurred on March 3 after a dose accumulation of ~2 × 10^{19} nvt. It was on March 11 that evidence of fission-product leakage from the loop was first observed. Whether or not such thermal cycles caused the failure is speculative, but the stress reversal resulting from such cycles would certainly appear likely to contribute to failure at the point of maximum stress where the temperature was 1350°F and after accumulation of a radiation dose sufficient to affect the strength and ductility of Hastelloy N.

Some thought has been given to possible design changes that might eliminate or at least reduce thermal stresses - possibly expansion joints for example. However, such designs, as well as the present loop configuration, require a material with more strength and ductility than the present Hastelloy N possesses at temperatures and radiation doses anticipated for meaningful in-pile loop experiments. Therefore, a material exhibiting better physical properties under these conditions is needed for future in-pile loops designed to obtain data at high fuel fission power and long-term operation. Improvement in the physical properties of Hastelloy N - especially improving its resistance to neutron irradiation - is being given major attention.4 Work has shown that additions of titanium, zirconium, and hafnium will reduce the radiation damage of Hastelloy N. In-pile and out-of-pile tests are being run on these modified Hastelloy N alloys. To date, laboratory-size vacuum melts and small 100-lb commercial melts are being evaluated. A commercial melt of an improved Hastelloy N containing 1/2% Ti addition has been ordered, and it is anticipated that this material will be used for the next in-pile convection loop assembly.

4H. E. McCoy, Jr., and J. R. Weir, Jr., Materials Development for Molten-Salt Breeder Reactors, ORNL-TM-1854 (June 1967).

---

## Page 41

ACKNOWLEDGEMENT

Credit is due to Mr. C. W. Collins of the Reactor Division for assistance in the thermal stress analysis of the loop piping.

---

## Page 42

<table>
  <tr>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
    <th>7</th>
    <th>8</th>
    <th>9</th>
    <th>10</th>
    <th>11</th>
    <th>12</th>
    <th>13</th>
    <th>14</th>
    <th>15</th>
    <th>16</th>
    <th>17</th>
    <th>18</th>
    <th>19</th>
    <th>20</th>
    <th>21</th>
    <th>22</th>
    <th>23</th>
    <th>24</th>
    <th>25</th>
    <th>26</th>
    <th>27</th>
    <th>28</th>
    <th>29</th>
    <th>30</th>
    <th>31</th>
    <th>32</th>
    <th>33</th>
    <th>34</th>
    <th>35</th>
    <th>36</th>
    <th>37</th>
    <th>38</th>
    <th>39</th>
    <th>40</th>
    <th>41</th>
    <th>42</th>
    <th>43</th>
    <th>44</th>
    <th>45</th>
    <th>46</th>
    <th>47</th>
    <th>48</th>
    <th>49</th>
    <th>50</th>
    <th>51</th>
    <th>52</th>
    <th>53</th>
    <th>54</th>
    <th>55</th>
    <th>56</th>
    <th>57</th>
    <th>58</th>
    <th>59</th>
    <th>60</th>
    <th>61</th>
    <th>62</th>
    <th>63</th>
    <th>64</th>
    <th>65</th>
    <th>66</th>
    <th>67</th>
    <th>68</th>
    <th>69</th>
    <th>70</th>
    <th>71</th>
    <th>72</th>
    <th>73</th>
    <th>74</th>
    <th>75</th>
    <th>76</th>
    <th>77</th>
    <th>78</th>
    <th>79</th>
    <th>80</th>
    <th>81</th>
    <th>82</th>
    <th>83</th>
    <th>84</th>
    <th>85</th>
    <th>86</th>
    <th>87</th>
    <th>88</th>
    <th>89</th>
    <th>90</th>
    <th>91</th>
    <th>92</th>
    <th>93</th>
    <th>94</th>
    <th>95</th>
    <th>96</th>
    <th>97</th>
    <th>98</th>
    <th>99</th>
    <th>100</th>
    <th>101</th>
    <th>102</th>
    <th>103</th>
    <th>104</th>
    <th>105</th>
    <th>106</th>
    <th>107</th>
    <th>108</th>
    <th>109</th>
    <th>110</th>
    <th>111</th>
    <th>112</th>
    <th>113</th>
    <th>114</th>
    <th>115</th>
    <th>116</th>
    <th>117</th>
    <th>118</th>
    <th>119</th>
    <th>120</th>
    <th>121</th>
    <th>122</th>
    <th>123</th>
    <th>124</th>
    <th>125</th>
    <th>126</th>
    <th>127</th>
    <th>128</th>
    <th>129</th>
    <th>130</th>
    <th>131</th>
    <th>132</th>
    <th>133</th>
    <th>134</th>
    <th>135</th>
    <th>136</th>
    <th>137</th>
    <th>138</th>
    <th>139</th>
    <th>140</th>
    <th>141</th>
    <th>142</th>
    <th>143</th>
    <th>144</th>
    <th>145</th>
    <th>146</th>
    <th>147</th>
    <th>148</th>
    <th>149</th>
    <th>150</th>
    <th>151</th>
    <th>152</th>
    <th>153</th>
    <th>154</th>
    <th>155</th>
    <th>156</th>
    <th>157</th>
    <th>158</th>
    <th>159</th>
    <th>160</th>
    <th>161</th>
    <th>162</th>
    <th>163</th>
    <th>164</th>
    <th>165</th>
    <th>166</th>
    <th>167</th>
    <th>168</th>
    <th>169</th>
    <th>170</th>
    <th>171</th>
    <th>172</th>
    <th>173</th>
    <th>174</th>
    <th>175</th>
    <th>176</th>
    <th>177</th>
    <th>178</th>
    <th>179</th>
    <th>180</th>
    <th>181</th>
    <th>182</th>
    <th>183</th>
    <th>184</th>
    <th>185</th>
    <th>186</th>
    <th>187</th>
    <th>188</th>
    <th>189</th>
    <th>190</th>
    <th>191</th>
    <th>192</th>
    <th>193</th>
    <th>194</th>
    <th>195</th>
    <th>196</th>
    <th>197</th>
    <th>198</th>
    <th>199</th>
    <th>200</th>
    <th>201</th>
    <th>202</th>
    <th>203</th>
    <th>204</th>
    <th>205</th>
    <th>206</th>
    <th>207</th>
    <th>208</th>
    <th>209</th>
    <th>210</th>
    <th>211</th>
    <th>212</th>
    <th>213</th>
    <th>214</th>
    <th>215</th>
    <th>216</th>
    <th>217</th>
    <th>218</th>
    <th>219</th>
    <th>220</th>
    <th>221</th>
    <th>222</th>
    <th>223</th>
    <th>224</th>
    <th>225</th>
    <th>226</th>
    <th>227</th>
    <th>228</th>
    <th>229</th>
    <th>230</th>
    <th>231</th>
    <th>232</th>
    <th>233</th>
    <th>234</th>
    <th>235</th>
    <th>236</th>
    <th>237</th>
    <th>238</th>
    <th>239</th>
    <th>240</th>
    <th>241</th>
    <th>242</th>
    <th>243</th>
    <th>244</th>
    <th>245</th>
    <th>246</th>
    <th>247</th>
    <th>248</th>
    <th>249</th>
    <th>250</th>
    <th>251</th>
    <th>252</th>
    <th>253</th>
    <th>254</th>
    <th>255</th>
    <th>256</th>
    <th>257</th>
    <th>258</th>
    <th>259</th>
    <th>260</th>
    <th>261</th>
    <th>262</th>
    <th>263</th>
    <th>264</th>
    <th>265</th>
    <th>266</th>
    <th>267</th>
    <th>268</th>
    <th>269</th>
    <th>270</th>
    <th>271</th>
    <th>272</th>
    <th>273</th>
    <th>274</th>
    <th>275</th>
    <th>276</th>
    <th>277</th>
    <th>278</th>
    <th>279</th>
    <th>280</th>
    <th>281</th>
    <th>282</th>
    <th>283</th>
    <th>284</th>
    <th>285</th>
    <th>286</th>
    <th>287</th>
    <th>288</th>
    <th>289</th>
    <th>290</th>
    <th>291</th>
    <th>292</th>
    <th>293</th>
    <th>294</th>
    <th>295</th>
    <th>296</th>
    <th>297</th>
    <th>298</th>
    <th>299</th>
    <th>300</th>
    <th>301</th>
    <th>302</th>
    <th>303</th>
    <th>304</th>
    <th>305</th>
    <th>306</th>
    <th>307</th>
    <th>308</th>
    <th>309</th>
    <th>310</th>
    <th>311</th>
    <th>312</th>
    <th>313</th>
    <th>314</th>
    <th>315</th>
    <th>316</th>
    <th>317</th>
    <th>318</th>
    <th>319</th>
    <th>320</th>
    <th>321</th>
    <th>322</th>
    <th>323</th>
    <th>324</th>
    <th>325</th>
    <th>326</th>
    <th>327</th>
    <th>328</th>
    <th>329</th>
    <th>330</th>
    <th>331</th>
    <th>332</th>
    <th>333</th>
    <th>334</th>
    <th>335</th>
    <th>336</th>
    <th>337</th>
    <th>338</th>
    <th>339</th>
    <th>340</th>
    <th>341</th>
    <th>342</th>
    <th>343</th>
    <th>344</th>
    <th>345</th>
    <th>346</th>
    <th>347</th>
    <th>348</th>
    <th>349</th>
    <th>350</th>
    <th>351</th>
    <th>352</th>
    <th>353</th>
    <th>354</th>
    <th>355</th>
    <th>356</th>
    <th>357</th>
    <th>358</th>
    <th>359</th>
    <th>360</th>
    <th>361</th>
    <th>362</th>
    <th>363</th>
    <th>364</th>
    <th>365</th>
    <th>366</th>
    <th>367</th>
    <th>368</th>
    <th>369</th>
    <th>370</th>
    <th>371</th>
    <th>372</th>
    <th>373</th>
    <th>374</th>
    <th>375</th>
    <th>376</th>
    <th>377</th>
    <th>378</th>
    <th>379</th>
    <th>380</th>
    <th>381</th>
    <th>382</th>
    <th>383</th>
    <th>384</th>
    <th>385</th>
    <th>386</th>
    <th>387</th>
    <th>388</th>
    <th>389</th>
    <th>390</th>
    <th>391</th>
    <th>392</th>
    <th>393</th>
    <th>394</th>
    <th>395</th>
    <th>396</th>
    <th>397</th>
    <th>398</th>
    <th>399</th>
    <th>400</th>
    <th>401</th>
    <th>402</th>
    <th>403</th>
    <th>404</th>
    <th>405</th>
    <th>406</th>
    <th>407</th>
    <th>408</th>
    <th>409</th>
    <th>410</th>
    <th>411</th>
    <th>412</th>
    <th>413</th>
    <th>414</th>
    <th>415</th>
    <th>416</th>
    <th>417</th>
    <th>418</th>
    <th>419</th>
    <th>420</th>
    <th>421</th>
    <th>422</th>
    <th>423</th>
    <th>424</th>
    <th>425</th>
    <th>426</th>
    <th>427</th>
    <th>428</th>
    <th>429</th>
    <th>430</th>
    <th>431</th>
    <th>432</th>
    <th>433</th>
    <th>434</th>
    <th>435</th>
    <th>436</th>
    <th>437</th>
    <th>438</th>
    <th>439</th>
    <th>440</th>
    <th>441</th>
    <th>442</th>
    <th>443</th>
    <th>444</th>
    <th>445</th>
    <th>446</th>
    <th>447</th>
    <th>448</th>
    <th>449</th>
    <th>450</th>
    <th>451</th>
    <th>452</th>
    <th>453</th>
    <th>454</th>
    <th>455</th>
    <th>456</th>
    <th>457</th>
    <th>458</th>
    <th>459</th>
    <th>460</th>
    <th>461</th>
    <th>462</th>
    <th>463</th>
    <th>464</th>
    <th>465</th>
    <th>466</th>
    <th>467</th>
    <th>468</th>
    <th>469</th>
    <th>470</th>
    <th>471</th>
    <th>472</th>
    <th>473</th>
    <th>474</th>
    <th>475</th>
    <th>476</th>
    <th>477</th>
    <th>478</th>
    <th>479</th>
    <th>480</th>
    <th>481</th>
    <th>482</th>
    <th>483</th>
    <th>484</th>
    <th>485</th>
    <th>486</th>
    <th>487</th>
    <th>488</th>
    <th>489</th>
    <th>490</th>
    <th>491</th>
    <th>492</th>
    <th>493</th>
    <th>494</th>
    <th>495</th>
    <th>496</th>
    <th>497</th>
    <th>498</th>
    <th>499</th>
    <th>500</th>
    <th>501</th>
    <th>502</th>
    <th>503</th>
    <th>504</th>
    <th>505</th>
    <th>506</th>
    <th>507</th>
    <th>508</th>
    <th>509</th>
    <th>510</th>
    <th>511</th>
    <th>512</th>
    <th>513</th>
    <th>514</th>
    <th>515</th>
    <th>516</th>
    <th>517</th>
    <th>518</th>
    <th>519</th>
    <th>520</th>
    <th>521</th>
    <th>522</th>
    <th>523</th>
    <th>524</th>
    <th>525</th>
    <th>526</th>
    <th>527</th>
    <th>528</th>
    <th>529</th>
    <th>530</th>
    <th>531</th>
    <th>532</th>
    <th>533</th>
    <th>534</th>
    <th>535</th>
    <th>536</th>
    <th>537</th>
    <th>538</th>
    <th>539</th>
    <th>540</th>
    <th>541</th>
    <th>542</th>
    <th>543</th>
    <th>544</th>
    <th>545</th>
    <th>546</th>
    <th>547</th>
    <th>548</th>
    <th>549</th>
    <th>550</th>
    <th>551</th>
    <th>552</th>
    <th>553</th>
    <th>554</th>
    <th>555</th>
    <th>556</th>
    <th>557</th>
    <th>558</th>
    <th>559</th>
    <th>560</th>
    <th>561</th>
    <th>562</th>
    <th>563</th>
    <th>564</th>
    <th>565</th>
    <th>566</th>
    <th>567</th>
    <th>568</th>
    <th>569</th>
    <th>570</th>
    <th>571</th>
    <th>572</th>
    <th>573</th>
    <th>574</th>
    <th>575</th>
    <th>576</th>
    <th>577</th>
    <th>578</th>
    <th>579</th>
    <th>580</th>
    <th>581</th>
    <th>582</th>
    <th>583</th>
    <th>584</th>
    <th>585</th>
    <th>586</th>
    <th>587</th>
    <th>588</th>
    <th>589</th>
    <th>590</th>
    <th>591</th>
    <th>592</th>
    <th>593</th>
    <th>594</th>
    <th>595</th>
    <th>596</th>
    <th>597</th>
    <th>598</th>
    <th>599</th>
    <th>600</th>
    <th>601</th>
    <th>602</th>
    <th>603</th>
    <th>604</th>
    <th>605</th>
    <th>606</th>
    <th>607</th>
    <th>608</th>
    <th>609</th>
    <th>610</th>
    <th>611</th>
    <th>612</th>
    <th>613</th>
    <th>614</th>
    <th>615</th>
    <th>616</th>
    <th>617</th>
    <th>618</th>
    <th>619</th>
    <th>620</th>
    <th>621</th>
    <th>622</th>
    <th>623</th>
    <th>624</th>
    <th>625</th>
    <th>626</th>
    <th>627</th>
    <th>628</th>
    <th>629</th>
    <th>630</th>
    <th>631</th>
    <th>632</th>
    <th>633</th>
    <th>634</th>
    <th>635</th>
    <th>636</th>
    <th>637</th>
    <th>638</th>
    <th>639</th>
    <th>640</th>
    <th>641</th>
    <th>642</th>
    <th>643</th>
    <th>644</th>
    <th>645</th>
    <th>646</th>
    <th>647</th>
    <th>648</th>
    <th>649</th>
    <th>650</th>
    <th>651</th>
    <th>652</th>
    <th>653</th>
    <th>654</th>
    <th>655</th>
    <th>656</th>
    <th>657</th>
    <th>658</th>
    <th>659</th>
    <th>660</th>
    <th>661</th>
    <th>662</th>
    <th>663</th>
    <th>664</th>
    <th>665</th>
    <th>666</th>
    <th>667</th>
    <th>668</th>
    <th>669</th>
    <th>670</th>
    <th>671</th>
    <th>672</th>
    <th>673</th>
    <th>674</th>
    <th>675</th>
    <th>676</th>
    <th>677</th>
    <th>678</th>
    <th>679</th>
    <th>680</th>
    <th>681</th>
    <th>682</th>
    <th>683</th>
    <th>684</th>
    <th>685</th>
    <th>686</th>
    <th>687</th>
    <th>688</th>
    <th>689</th>
    <th>690</th>
    <th>691</th>
    <th>692</th>
    <th>693</th>
    <th>694</th>
    <th>695</th>
    <th>696</th>
    <th>697</th>
    <th>698</th>
    <th>699</th>
    <th>700</th>
    <th>701</th>
    <th>702</th>
    <th>703</th>
    <th>704</th>
    <th>705</th>
    <th>706</th>
    <th>707</th>
    <th>708</th>
    <th>709</th>
    <th>710</th>
    <th>711</th>
    <th>712</th>
    <th>713</th>
    <th>714</th>
    <th>715</th>
    <th>716</th>
    <th>717</th>
    <th>718</th>
    <th>719</th>
    <th>720</th>
    <th>721</th>
    <th>722</th>
    <th>723</th>
    <th>724</th>
    <th>725</th>
    <th>726</th>
    <th>727</th>
    <th>728</th>
    <th>729</th>
    <th>730</th>
    <th>731</th>
    <th>732</th>
    <th>733</th>
    <th>734</th>
    <th>735</th>
    <th>736</th>
    <th>737</th>
    <th>738</th>
    <th>739</th>
    <th>740</th>
    <th>741</th>
    <th>742</th>
    <th>743</th>
    <th>744</th>
    <th>745</th>
    <th>746</th>
    <th>747</th>
    <th>748</th>
    <th>749</th>
    <th>750</th>
    <th>751</th>
    <th>752</th>
    <th>753</th>
    <th>754</th>
    <th>755</th>
    <th>756</th>
    <th>757</th>
    <th>758</th>
    <th>759</th>
    <th>760</th>
    <th>761</th>
    <th>762</th>
    <th>763</th>
    <th>764</th>
    <th>765</th>
    <th>766</th>
    <th>767</th>
    <th>768</th>
    <th>769</th>
    <th>770</th>
    <th>771</th>
    <th>772</th>
    <th>773</th>
    <th>774</th>
    <th>775</th>
    <th>776</th>
    <th>777</th>
    <th>778</th>
    <th>779</th>
    <th>780</th>
    <th>781</th>
    <th>782</th>
    <th>783</th>
    <th>784</th>
    <th>785</th>
    <th>786</th>
    <th>787</th>
    <th>788</th>
    <th>789</th>
    <th>790</th>
    <th>791</th>
    <th>792</th>
    <th>793</th>
    <th>794</th>
    <th>795</th>
    <th>796</th>
    <th>797</th>
    <th>798</th>
    <th>799</th>
    <th>800</th>
    <th>801</th>
    <th>802</th>
    <th>803</th>
    <th>804</th>
    <th>805</th>
    <th>806</th>
    <th>807</th>
    <th>808</th>
    <th>809</th>
    <th>810</th>
    <th>811</th>
    <th>812</th>
    <th>813</th>
    <th>814</th>
    <th>815</th>
    <th>816</th>
    <th>817</th>
    <th>818</th>
    <th>819</th>
    <th>820</th>
    <th>821</th>
    <th>822</th>
    <th>823</th>
    <th>824</th>
    <th>825</th>
    <th>826</th>
    <th>827</th>
    <th>828</th>
    <th>829</th>

---

## Page 43

INTERNAL DISTRIBUTION

1. C. F. Baes
2. J. M. Baker
3. H. F. Beuman
4. S. E. Beall
5. M. Bender
6. E. S. Bettis
7. F. F. Blankenship
8. E. G. Bohlmann
9. G. E. Boyd
10. R. B. Briggs
11. C. W. Collins
12. E. L. Compere
13. W. H. Cook
14. F. L. Culler
15. J. H. Deven
16. S. J. Ditto
17. E. P. Epler
18. D. E. Ferguson
19. W. R. Grimes
20. A. G. Grindell
21. P. N. Haubenreich
22. P. R. Kasten
23. R. J. Kedl
24. M. J. Kelly
25. E. M. King
26. S. S. Kirslis
27. C. E. Lamb
28. A. P. Litman
29. E. L. Long
30. M. I. Lundin
31. R. E. MacPherson
32. R. W. McClung
33. H. E. McCoy
34. H. F. McDuffie
35. A. S. Meyer
36. R. L. Moore
37. E. L. Nicholson
38. L. C. Oakes
39. A. M. Perry
40-41. M. W. Rosenthal
42. H. C. Savage
43. J. E. Savolainen
44. D. Scott
45. J. H. Shaffer
46. M. J. Skinner
47. R. E. Thoma
48. G. M. Watson
49. J. R. Weir
50. M. E. Whatley
51. J. C. White
52. E. I. Wyatt
53-54. Central Research Library
55-56. Document Reference Section
57-59. Laboratory Records
60. Laboratory Records (IRD-RC)

EXTERNAL DISTRIBUTION

61-75. Division of Technical Information Extension (DTIE)
76. Laboratory and University Division, ORO