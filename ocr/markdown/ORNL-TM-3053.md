# ORNL-TM-3053



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

ENGINEERING DEVELOPMENT STUDIES FOR
MOLTEN-SALT BREEDER REACTOR PROCESSING NO. 1

L. E. McNeese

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

ORNL-TM-3053

Contract No. W-7405-eng-26

CHEMICAL TECHNOLOGY DIVISION

ENGINEERING DEVELOPMENT STUDIES FOR MOLTEN-SALT BREEDER REACTOR PROCESSING NO. 1

L. E. McNeese

NOVEMBER 1970

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

---

## Page 4

Reports previously issued in this series are as follows:

    ORNL-4094    Period Ending December 1966
    ORNL-4139    Period Ending March 1967
    ORNL-4204    Period Ending June 1967
    ORNL-4234    Period Ending September 1967
    ORNL-4235    Period Ending December 1967
    ORNL-4364    Period Ending March 1968
    ORNL-4365    Period Ending June 1968
    ORNL-4366    Period Ending September 1968

---

## Page 5

CONTENTS

SUMMARIES ............................................. v

1. INTRODUCTION ........................................ 1

2. SEMICONTINUOUS ENGINEERING EXPERIMENTS ON REDUCTIVE EXTRACTION 1
  2.1 General Operating Procedure ....................... 3
  2.2 Description of Major Processing Equipment ........ 3
  2.3 Extraction Column ............................... 5
  2.4 Jackleg ....................................... 5
  2.5 Feed and Catch Tanks for Salt and Metal ........ 6
  2.6 Treatment Vessel for Salt and Metal ............ 6
  2.7 Tank Samplers .................................. 7
  2.8 Filters, Freeze Valves, and Lines .............. 9
  2.9 Instrumentation and Control .................... 9
  2.10 Gas Purification and Supply Systems ........... 12

3. ELECTROLYTIC CELL DEVELOPMENT ..................... 14
  3.1 Experimental Equipment .......................... 15
  3.2 Results ....................................... 16

4. SEPARATION OF RARE EARTHS FROM THORIUM BY FRACTIONAL CRYSTALLIZATION FROM BISMUTH ................................. 22
  4.1 Physical Properties of Materials Considered ...... 23
  4.2 Conceptual Design of a ThBi$_2$ Precipitator ..... 24
  4.3 Estimation of the Minimum Cross Section for the Precipitator Section ................................. 26
  4.4 Estimated Length of Precipitator Section ........ 28
  4.5 Summary and Conclusions ......................... 37

5. MATERIAL BALANCE CALCULATIONS FOR AN MSBR .......... 38
  5.1 Compilation of MSBR Nuclear Data ............... 38
  5.2 Material Balance Equations ...................... 39
  5.3 Computation of Neutron Reaction Rates ........... 41

---

## Page 6

CONTENTS (Continued)

5.4 Model for Diffusion of Noble Gases into Graphite . . . 42
5.5 Model for the Migration of Noble Gases and Noble Metals to Circulating Helium Bubbles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

---

## Page 7

SUMMARIES

SEMICONTINUOUS ENGINEERING EXPERIMENTS
ON REDUCTIVE EXTRACTION

Equipment has been installed in Bldg. 3592 to permit engineering studies on reductive extraction in countercurrent contactors. The system will allow the countercurrent contact of up to 15 liters each of molten salt and bismuth at flow rates of 0.05 to 0.5 liter/min. Almost all of the components that contact salt or bismuth are fabricated of carbon steel. The contactor presently being studied is a 0.82-in.-ID, 2-ft-long column (excluding end sections) that is packed with solid 1/4-in. right circular cylinders of molybdenum.

The salt and bismuth can be purified by contact with H_2-HF mixtures followed by filtration through porous molybdenum filters. The two phases can be sampled at various points in the system.

ELECTROLYTIC CELL DEVELOPMENT

The flowsheet under consideration for processing fuel from the proposed MSBR uses an electrolytic cell. Fluorides of thorium or lithium in a molten-salt stream are reduced at the bismuth cathode, while metals that are extracted into bismuth are oxidized at the bismuth anode. Preliminary experiments made in static cells constructed of quartz show that the current varies linearly with the applied potential. This indicates the absence of a limiting current in the range of the experiments for which the highest average current density was 4.35 amp/cm^2.

SEPARATION OF RARE EARTHS FROM THORIUM BY FRACTIONAL CRYSTALLIZATION FROM BISMUTH

The feasibility of separating rare earths from thorium in a bismuth solution by fractional crystallization of ThBi_2 was examined. A possible

---

## Page 8

equipment configuration was considered, and an analysis was made of factors affecting the fraction of ThBi$_2$ that could be potentially recovered. It was concluded that operation in the envisioned manner might be difficult because of the need for close control of nucleation rates.

MATERIAL BALANCE CALCULATIONS FOR AN MSBR

We have developed a computer code, MATADOR, to perform steady-state material-balance calculations that describe the nuclear, chemical, and physical processes occurring in the fuel stream of an MSBR. This code allows us to investigate the effects of chemical processing on the nuclear performance of an MSBR, to determine fission-product inventories and heat-generation rates, and to specify flow rates of streams in the chemical processing plant. The buildup of transuranium isotopes, the production of activation products by neutron capture in the carrier salt, and chain-branching in the decay fission products are considered.

The MATADOR code has been used to compute inventories and heat-generation rates in the fuel stream of a 1000-Mw (electrical) single-fluid MSBR; this information is summarized for the reference reactor.

---

## Page 9

1. INTRODUCTION

A molten-salt breeder reactor (MSBR) will be fueled with a molten fluoride mixture that will circulate continuously through the blanket and core regions of the reactor and through the primary heat exchanger. We are developing methods for use in a close-coupled processing facility for removing fission products, corrosion products, and fissile materials from the molten fluoride mixture.

Several operations associated with MSBR processing are under study. This section describes: (1) a recently completed facility for semi-continuous engineering experiments on reductive extraction, (2) experiments related to the development of electrolytic cells for use with molten salt and bismuth, (3) consideration of selective crystallization of thorium bismuthide from bismuth-thorium-rare earth solutions as a means for separating thorium from the rare earths, and (4) a computer code that calculates the nuclear, chemical, and physical processes occurring in the fuel stream of an MSBR. This work was carried out in the Chemical Technology Division during the period October through December 1968.

2. SEMICONTINUOUS ENGINEERING EXPERIMENTS ON REDUCTIVE EXTRACTION

L. E. McNeese    B. A. Hannaford
H. D. Cochran, Jr.

The proposed MSBR processing method is based on reductive extraction, using countercurrent contact of molten salt and bismuth in multistage contactors. Equipment has been fabricated and installed in Bldg. 3592 for engineering studies of reductive extraction in countercurrent contactors. These studies will be made using molten salt (72-16-12 mole % LiF-BeF2-ThF4) and liquid bismuth metal. Uranium (about 0.3 mole % UF4 in the salt) will be transferred between the salt and the metal, using thorium as the reductant in the bismuth. The salt and the metal will be contacted countercurrently at 600°C.

---

## Page 10

One planned objective of these experiments is the investigation of mass transfer between the salt and bismuth under different flow conditions in various contacting devices. The effective overall mass-transfer coefficient (or, equivalently, the height equivalent to a theoretical stage) will be determined in several experiments with various contactors which include packed and baffled columns. The mass-transfer performance is determined, in part, by the hydrodynamic conditions in the contactor; information on hydrodynamic conditions in packed columns will be inferred from measurements of the pressure drop through the column by analogy to a water-mercury system being studied by Watson.1 The experiments should answer the following questions: (1) What is the limiting flow rate beyond which the column will flood? (2) Is the bismuth well dispersed, or does channel type flow occur? (3) How much interfacial area exists for mass transfer? (4) Is disengagement of the phases complete in the end sections, or does entrainment present a problem? (5) How severe a problem will be caused by axial backmixing, particularly in the salt phase at high metal rates?

A second objective is the evaluation of the performance of auxiliary equipment necessary to perform experiments of this type. Such information will be used in designing subsequent experimental facilities. The following components will be included in the evaluation: freeze valves, filters, instrumentation, and supply systems for argon, hydrogen, and hydrogen fluoride.

We plan to determine the probable lifetime for freeze valves subjected to repeated freeze-thaw cycles since we expect them to fail eventually under such stress; in addition, we will study the performance of freeze valves containing two fluid phases. The performance of filters with the possible entrainment of a second fluid is also of interest. As a part of these studies, we wish to determine whether carbon steel is a suitable structural material for short-term use in experiments of this kind, and whether graphite is a suitable material in which to hydrofluorinate the salt and metal mixture.

---

## Page 11

In carrying out the experiments outlined above, we will gain operating experience and confidence in handling the process fluids. We will also uncover areas of unforeseen difficulty, where further developmental work may be needed.

2.1 General Operating Procedure

Prior to an experiment, slightly more than 15 liters of salt and 15 liters of bismuth will be present in the treatment vessel. This material will be hydrofluorinated to return lithium, thorium, uranium, etc. to the salt phase, and to remove oxides from the salt. After suitable sparging with argon to remove HF and H2, salt (15 liters) will be transferred to the salt feed tank, leaving a heel about 1/2 in. deep in the treatment vessel. Then bismuth (15 liters) will be transferred to the bismuth feed tank, leaving an additional heel of about 1 in. Finally, reductant will be added to the bismuth in the metal feed tank. Samples of salt and metal feed will be withdrawn.

During an experiment, salt and metal may be transferred through the column at controlled flow rates from 0.05 to 0.5 liter/min. During this transfer, the pressure drop across the column can be monitored, and samples can be taken from the salt and the metal streams exiting from the column. After an experiment, the salt and the metal may be sampled in the catch tanks before being transferred back to the treatment vessel. Hydrofluorination would be repeated to return lithium, thorium, and uranium to the salt phase prior to the next run. Thus, there will be a constant amount of each component in the system (notably uranium), except for a known amount of thorium which will be added to the system in each run. Material-balance determinations will be greatly facilitated by this fact.

2.2 Description of Major Processing Equipment

All components that contact molten salt or bismuth are fabricated of carbon steel, except as noted. The major components in the system for handling salt and metal are described below and are shown schematically in Fig. 1.

---

## Page 12

Fig. 1. Simplified Salt and Metal Flowsheet.

---

## Page 13

2.3 Extraction Column

The four contactors that have been fabricated have the same physical dimensions: 0.82 in. ID x 2 ft long, excluding end sections. In each, bismuth is introduced through a tube (0.259 in. ID, 0.058-in. wall thickness) that projects at right angles into the end section about 7/16 in. above a slotted grid. The grid acts as a distributor and restrainer for the packing. Salt is withdrawn through an overflow line 1-11/16 in. above the bismuth feed port. In the bottom end section, salt is introduced through a 0.259-in. tube at right angles to the column 7/16 in. below a slotted restraining grid similar to that at the top. Bismuth flows from the bottom of the end section through a tube 1-11/16 in. below the salt feed port.

Internally, the four columns contain one of the following: (1) 1/4-in. right circular cylinders of molybdenum (void fraction, about 40%); (2) 1/8-in. right circular cylinders of molybdenum (void fraction, about 40%); (3) segmental baffles covering 96% of the column cross section at 1/2-in. spacing; or (4) open column area that could be packed later or could be used as a spray column. On the basis of studies with the water-mercury system, the 1/4-in. packing looks most promising. Therefore, it will be studied first.

2.4 Jackleg

The pressure drop across the column will be measured with a jackleg by using the following procedure. The salt level in the jackleg will be measured using an argon bubbler. The sum of the pressure resulting from this head of salt and the difference in the pressures in the gas spaces above the fluids in the jackleg and the column will be equal to the salt pressure at the bottom of the column. The pressure at the bottom of the column will, in turn, equal the pressure drop across the column. The salt head in the column, the bismuth held up in the column, and the viscous drag in the column will contribute to this pressure drop.

---

## Page 14

The jackleg can accommodate a head of approximately 4 ft of salt. Preliminary estimates indicate that the pressure drop across the column may be 3 to 6 ft of salt under conditions of maximum flow. The jackleg will be pressurized in order to operate under conditions where the pressure drop is greater than 4 ft of salt.

2.5 Feed and Catch Tanks for Salt and Metal

The duplex feed and catch tanks for salt and bismuth are identical in construction. The feed tank, an inner cylinder of 8-in. sched 80 pipe, is designed to operate at pressures up to 50 psig at 600°C. Both the inner feed tank and the outer catch tank will hold about 20 liters of fluid. We plan to use only about 15 liters of salt and 15 liters of bismuth.

The top of each feed tank contains seven ports: (1) an inlet port (1/2-in. pipe with a fitting for 3/8-in. tubing), which does not extend into the tank; (2) an outlet line (1/2-in. pipe with a fitting for 3/8-in. tubing), which extends to within 1/2 in. of the bottom of the tank; (3) a sparge and pressurization port (with a fitting for 3/8-in. tubing), which extends to within 1/2 in. of the bottom of the tank; (4) a 1/2-in. pipe (with a fitting for 3/8-in. tubing) used as a thermocouple well, which extends to within 1/2 in. of the bottom of the tank; (5) a 1/2-in. pipe with a fitting for a 1/2-in. ball valve and sampler and a fitting for 1/4-in. tubing below the valve; (6) a 1-in. pipe with a 1-in. ball valve as an addition port; and (7) a 1/2-in. capped pipe as a spare port. Each catch tank has the same ports as the feed tanks except that no addition port is provided. The outer surfaces of the feed and catch tanks are coated with nickel aluminide to retard oxidation.

2.6 Treatment Vessel for Salt and Metal

The treatment vessel consists of a 304L stainless steel pressure vessel that holds a graphite crucible. The cylindrical portion of the

---

## Page 15

pressure vessel is 26.5 in. long (1/4-in. wall thickness) and has a standard pipe cap on each end. It is designed to withstand H2-HF at 600°C at a pressure of 50 psig.

The inner crucible, machined of graphite,* has an outer diameter of 16.75 in. and is 26.75 in. (overall) high. The wall thickness tapers from 1.75 in. at the bottom to 0.75 in. at 16.75 in. from the bottom, and is uniform from there to the top. The bottom of the crucible is 1.75 in. thick. The crucible has a 16.75-in.-diam lid, whose thickness varies from 1 in. at the rim to 0.5 in. at the center. The graphite crucible rests on a support plate inside the pressure vessel, and the lid is held loosely in position by three studs projecting from inside the top of the pressure vessel. The vessel has 13 nozzles, which are described in Table 1.

2.7 Tank Samplers

The treatment vessel and the feed and catch tanks are each provided with a 1/2-in. sched 40 pipe nozzle fitted with a ball valve and sampler. These tank samplers hold four fritted filter sticks that extend through a Teflon plug in the top and can be lowered (while the system is under argon pressure) through the ball valve into the tank below. Samples can be drawn into the filter sticks by vacuum. Four samples can be taken during one run.

In addition to the five samplers on the vessels, there are two flowing-stream samplers, which operate in a manner similar to that of the tank samplers. These flowing-stream samplers allow seven samples to be taken from each of two flowing streams during column operation. One sampler is located on the salt return line (between the column and the salt catch tank), and one is located on the metal return line (between the column and the metal catch tank).

* No. 8735, Speer Carbon Co., a Division of Air Reduction Co., St. Marys, Pa.

---

## Page 16

Table 1. Description of Nozzles on Treatment Vessel

<table>
  <tr>
    <th>Nozzle No.</th>
    <th>Used For</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>1</td>
    <td>Bismuth charging</td>
    <td>2-in. sched 40 pipe, flanged at the top to accommodate a chute for loading bismuth. The graphite lid below this nozzle has a 1.625-in.-diam hole with a removable plug.</td>
  </tr>
  <tr>
    <td>2</td>
    <td>Bismuth sampling; salt sampling; gas-phase pressure connection.</td>
    <td>0.5-in. sched 40 pipe with ball valve and sampler. The lid is fitted with a 1-in.-ID graphite pipe into which the 0.5-in. pipe slips. The graphite pipe extends through the graphite lid and into the crucible for a distance of 1 in.</td>
  </tr>
  <tr>
    <td>3</td>
    <td>Returning salt from the salt receiver</td>
    <td>0.5-in. sched 40 pipe nozzle containing a sleeved 0.375-in.-OD tube. Below the carbon-steel-to-molybdenum transition, the 0.375-in.-OD molybdenum tubing extends 4 in. below the graphite lid.</td>
  </tr>
  <tr>
    <td>4</td>
    <td>Returning bismuth from the bismuth receiver</td>
    <td>Identical to nozzle No. 3.</td>
  </tr>
  <tr>
    <td>5</td>
    <td>Transferring bismuth to bismuth feed tank</td>
    <td>0.5-in. sched 40 pipe nozzle containing a sleeved 0.375-in.-OD tube that extends to within 0.5 in. of the bottom of the crucible. The tubing that extends into the crucible is made of molybdenum.</td>
  </tr>
  <tr>
    <td>6</td>
    <td>Transferring salt to the salt feed tank</td>
    <td>Similar to nozzle No. 5; set so that 15 liters of salt can be transferred to the salt feed tank, leaving a 0.5-in. heel of salt on top of the bismuth.</td>
  </tr>
  <tr>
    <td>7</td>
    <td>Monitoring liquid level<sup>a</sup></td>
    <td>Similar to nozzle No. 5.</td>
  </tr>
  <tr>
    <td>8</td>
    <td>Sparging with H<sub>2</sub>-HF</td>
    <td>Similar to nozzle No. 5.</td>
  </tr>
  <tr>
    <td>9</td>
    <td>Adding salt</td>
    <td>Similar to nozzle No. 3.</td>
  </tr>
  <tr>
    <td>10</td>
    <td>Spare</td>
    <td>Similar to nozzle No. 3.</td>
  </tr>
  <tr>
    <td>11</td>
    <td>Thermocouple well</td>
    <td>0.5-in. sched 40 pipe with fittings for 0.375-in.-OD tubing</td>
  </tr>
  <tr>
    <td>12</td>
    <td>Making miscellaneous additions, or vessel venting</td>
    <td>1-in. sched 40 pipe, with ball valve.</td>
  </tr>
  <tr>
    <td>13</td>
    <td>Draining vessel</td>
    <td>0.5-in. sched 40 pipe extending from the bottom of the pressure vessel; this line is capped.</td>
  </tr>
</table>

<sup>a</sup>Acts as a bubbler type of liquid-level monitor.

---

## Page 17

2.8 Filters, Freeze Valves, and Lines

The experimental facility has two filters, one of which is located on each of the lines between the treatment vessel and the salt and metal feed tanks. These filters, made of fritted molybdenum, have a nominal pore size of 25 \( \mu \). The permeability of each filter was measured before and after fabrication, and was found to be about \( 400 \ \mathrm{cm}^3 \) (STP) \( \mathrm{cm}^{-2} \) \( (\mathrm{cm} \ \mathrm{Hg})^{-1} \) at a pressure differential of 1.5 cm Hg. Both filters can be bypassed if necessary.

Salt and metal flows through the facility are directed by 10 freeze valves in the transfer lines, located as indicated in Fig. 1. These valves are simply dips (in the carbon steel tubing), which are fitted with air cooling lines. Those freeze valves that must be closed before any salt or metal can be transferred from the treatment vessel were equipped with small reservoirs (about 50 \( \mathrm{cm}^3 \)) of bismuth prior to being welded into the lines. The facility, which is of welded construction, contains approximately 200 ft of salt and metal transfer lines (5/8-in. and 1/2-in. pressure tubing).

2.9 Instrumentation and Control

The principal objective of the instrumentation and control system is to provide closely-regulated flows of bismuth and molten salt to the extraction column. The range of flow rates provided for both bismuth and molten salt is nominally 40 to 500 ml/min, corresponding to experiment durations of about 5 to 0.5 hr. Pressures and liquid levels in the six vessels (treatment vessel, feed and catch tanks, and jackleg) of the facility are sensed by Foxboro differential-pressure transmitters, which send signals to miniature pneumatic recorders or controllers. Liquid level is inferred from the pressure of the argon that is supplied to a dip-leg bubbler in each tank. Flow rates of bismuth and salt to the column are controlled by regulating the rate of change of liquid level in the two feed tanks. The locations of salt-argon and salt-

---

## Page 18

bismuth interfaces in the column are not directly measured, but can be determined from pressure measurements. The feed and catch tanks and the treatment vessel are maintained at the desired temperatures by automatic controllers; transfer-line temperatures and temperatures of small components are controlled by manually regulating the appropriate voltage transformers that supply power to Calrod tubular heaters.

Figure 2 is a schematic diagram of the control system that regulates the flow of bismuth or salt to the extraction column. It is designed to circumvent the flow-control problems that sometimes occur when gas pressure is used to maintain a constant flow of liquid from a heated feed tank. An adjustable ramp generator and an electric-to-pneumatic converter are used to linearly decrease the set point of a controller that senses liquid level in the feed tank and controls the level by controlling the flow rate of pressurizing argon to the gas space of the feed tank. The result should be a uniformly decreasing bismuth level and, hence, a uniform discharge rate of bismuth or salt from the tank. This control system should be unaffected by small increases in back pressure caused by changing column hydraulics, partial plugging of transfer lines, decreasing feed tank level, etc., or leakage of pressurizing argon (a small argon bleed is provided to improve pressure control). Small gas pressure oscillations caused by the temperature cycling of a conventional temperature controller will be minimized by the time-proportioning controller. Rates of transfer of salt and metal between the collection tanks and the treatment vessel need not be closely regulated; therefore, manual control of pressurization is used.

Heating circuits are manually controlled for 11 transfer lines, 3 flowing-stream samplers, the salt jackleg, and the extraction column. On the transfer lines, the Calrods rated at 230 v are run at 140 v or less, and provide up to 185 w per foot of line. Typically, temperatures at three points on each line are recorded. Approximately 100 points are recorded for the system.

For obvious reasons the gas bubbler method for measuring static head cannot be used directly in the small-diameter extraction column.

---

## Page 19

ADJUSTABLE RAMP GENERATOR (E vs t)

CONVERTER E/P

FOXBORO RECORDER CONTROLLER

d/P CELL

ARGON PURGE

ARGON BLEED

ARGON

BISMUTH OUT
50-500 ml/min.

L & N TEMPERATURE RECORDER CONTROLLER (TIME PROPORTIONING)

T-2
T-1

Fig. 2. Schematic Diagram of Control System for Metering Bismuth from the Pressurized Feed Tank, T-1.

---

## Page 20

However, the bubbler that terminates near the bottom of the jackleg can be used to determine the pressure at the base of the column. This liquid level measurement, in conjunction with the measurement of gas phase pressure in the jackleg, will accommodate a bismuth holdup in the column approaching 100% of the open column volume.

2.10 Gas Purification and Supply Systems

Three gases are required for the experimental facility: HF, hydrogen, and argon. Because of the highly deleterious effect of small amounts of oxygen, the nominally pure bottled hydrogen and argon are further purified to remove traces of oxygen or water. The anhydrous HF is given no additional purification; it, along with hydrogen, is used only in the treatment vessel for hydrofluorination of the metal and the salt. A schematic diagram for each of the three supply systems is shown in Fig. 3.

Highly purified argon is used for all applications requiring an inert gas: pressurization of tanks for transferring bismuth and molten salt, dip-leg bubblers for liquid-level measurements, purging of apparatus for sampling bismuth and salt, etc. Cylinder argon with a minimum purity of 99.995% is fed, first, to a bed of molecular sieves [Fig. 3(a)], which reduces the water content to about 2 ppm (-100°F dew point). The argon then flows through a bed of uranium metal turnings, where the remaining oxygen and water are removed. A porous stainless steel filter removes any uranium oxide dust that might be carried from the uranium bed by the gas stream. The maximum argon flow rate, based on the capacity of the molecular sieve bed, is about 6 scfm.

The hydrogen purification system is a commercially available device* that purifies hydrogen by the selective diffusion of hydrogen across a palladium alloy barrier. Impurities, along with a small flow of hydrogen, are continuously bled from the upstream side of the barrier. The capacity of the unit is 15 scfh. Controls for the purifier are self-contained.

* Serfass Hydrogen Purifier, product of Milton Roy Co., St. Petersburg, Fla.

---

## Page 21

(a)

ARGON CYLINDERS (4)

MOLECULAR SIEVE BED (WATER REMOVAL) ~25°C

MOISTURE MONITOR

URANIUM CHIP BED (OXYGEN REMOVAL) ~650°C

FILTER

~360 scfh (max.)

ARGON PURIFICATION SYSTEM

(b)

HYDROGEN CYLINDERS (2)

SERFASS HYDROGEN PURIFIER

IMPURITIES BLEED

~15 scfh (max.)

HYDROGEN PURIFICATION SYSTEM

(c)

WEIGH CELL

HF TANK

HOT WATER BATH

HOT WATER SUPPLY

HOT AIR BATH FOR CAPILLARIES

d/p

P1

P1

PRESSURE RECORDER CONTROLLER

~6 lb/hr (max.)

HF SUPPLY SYSTEM

Fig. 3. Simplified Diagram of the Gas Supply Systems.

---

## Page 22

The anhydrous HF supply system utilizes small capillaries for metering; a pneumatic controller maintains a specified pressure drop across a capillary by controlling the HF gas supply pressure. This is achieved by regulating the temperature of the water bath in which the HF supply tank is suspended. Accidental overheating of the HF supply tank is prevented by a switch that releases cold water into the bath if the temperature exceeds 60°C. The minimum flow range for the HF supply is nominally 0 to 0.25 lb of HF per hour; the maximum range is 0 to 6 lb per hour. A calibrated weigh cell provides a means of checking the rate of HF delivery and the HF inventory.

3. ELECTROLYTIC CELL DEVELOPMENT

M. S. Lin    L. E. McNeese

In the proposed MSBR fuel flowsheet\(^2\) using reductive extraction, an oxidizer-reducer is required (1) to convert extracted materials to their fluorides in the presence of a salt stream, and (2) to reduce the fluorides of lithium and thorium at a bismuth cathode. Electrolytic cells for simultaneously carrying out these operations are being developed.

The advantages of using an electrolytic cell are as follows:

1. The oxidizer and reducer are coupled together; thus the amounts of the oxidized and reduced products are always in the correct proportion.
2. A cell can be adapted for continuous operation.
3. The rate of oxidation-reduction can be regulated by varying the current flowing through the cell.
4. Use of a cell provides a closed system and makes the use of additional materials unnecessary.

The major information needed for designing an electrolytic cell is similar to that needed for designing a conventional chemical reactor,

---

## Page 23

namely, information concerning capacity, efficiency, and suitable materials of construction. The capacity is mainly determined by the current density obtainable in a practical cell configuration. The obtainable current density, in turn, is determined by the electrode kinetics, which must be evaluated experimentally. The cell configuration depends upon the state of the reactants and the method for dissipating the heat that is generated by the cell resistance. Factors which should be considered are: (1) the oxidation-reduction potential of the redox reaction, (2) the energy spent in overcoming the internal cell resistance, (3) the overvoltage caused by diffusion polarization, if any, and (4) the occurrence of side reactions between the oxidation and reduction products.

Some of this information can be estimated from currently available data. For example, consideration was given initially to selectively oxidizing metals, such as uranium, at the anode. However, we then realized that, under this condition, the operating current density would be limited by the rate of transfer of the material to be oxidized to the anode surface. In the case of uranium with a concentration of 0.0016 mole fraction in the bismuth, the estimated limiting current density is 0.15 amp/cm\(^2\) (based on a uranium diffusivity in bismuth\(^3\) of \(2.5 \times 10^{-5}\) cm\(^2\)/sec, an estimated diffusion layer thickness of \(5 \times 10^{-5}\) cm, and a bismuth volume of 21.3 cc/g-atom). A current density this low would require an anode area of 21.7 ft\(^2\) for the protactinium isolation system, which is larger than desired. The alternative is to oxidize a major component, bismuth, at the anode to produce bismuth fluoride. An additional salt-metal contactor would be used to simultaneously reduce the bismuth fluoride and oxidize the metals (uranium, lithium, thorium, etc.) in the bismuth stream from the reductive extraction contactor. The net effect is the same as for direct, selective oxidation at the anode.

3.1 Experimental Equipment

Experimental work to date has consisted of experiments in simple static cells constructed of quartz. Quartz, a transparent material that is compatible with bismuth, is a good electrical insulator. Although it

---

## Page 24

is attacked slowly by fluoride salt, it has proved to be quite satisfactory for these experiments. The flat-bottomed quartz tube (4 in. OD) shown in Fig. 4 was potted to a metal flange by using a silicone rubber preparation.2 The bottom of the cell is separated into two equal compartments by a vertical quartz divider 3 in. high. The compartments were filled with bismuth to within about 1/2 in. of the top of the divider to produce electrodes having an exposed area of about 30 cm\(^2\) each. A 6-in.-deep layer of molten salt (66-34 mole % LiF-BeF\(_2\)) covering the electrodes served as the electrolyte. Two molybdenum tubes contained within quartz sleeves were introduced from the top of the vessel; they extended through the molten salt and terminated near the bottom of the electrode compartments, serving as the electrode leads as well as gas sparge lines. These two tubes were electrically insulated from the argon supply line with short sections of plastic tubing. Means for obtaining filtered samples of salt or bismuth were provided.

Prior to each experiment, the bismuth was sparged with hydrogen at 700°C for about 16 hr. About 1.8 kg of molten salt, which had been previously purified by hydrofluorination, hydrogen reduction, and filtration, was then introduced into the cell. Viewing slits were provided in the furnace to allow observation of the salt-bismuth interface in the vicinity of the quartz divider. Prior to the transfer of molten salt to the cell, the bismuth surface was clean and shiny although it contained a small amount of film. After its transfer to the cell, the salt appeared to be colorless and quite transparent. To prevent air inleakage, a slight positive pressure was maintained in the gas space above the salt by a continuous flow of argon gas. Figure 5 shows the quartz cell after installation. A 0- to 12-v dc power supply was used that had a maximum output of 250 amp at 12 v. Both the cell current and the voltage difference between electrodes were recorded continuously.

3.2 Results

Two series of experiments have been made in cells of this type. During each series of experiments, the voltage applied across the

---

## Page 25

Fig. 4.  Static Electrolytic Cell Made of Quartz.

---

## Page 26

Fig. 5.  Static Electrolytic Cell After Installation.

---

## Page 27

electrodes was increased incrementally from an initial value of 2.6 v, in steps of about 0.6 v, and operation of the cell was observed. Neither the salt nor the bismuth electrodes were sparged with gas during the first series of experiments; however, the cathode was sparged with argon during most of the second series of experiments.

The initial potential difference between the bismuth electrodes was less than 0.05 v (below recorder sensitivity) before dc voltage was applied to the cell. The cell potential (measured with the power supply turned off) increased rapidly to 2 v after the passage of 60 coulombs in 10 sec, to 2.1 v after the passage of 625 coulombs in 125 sec, and to 2.25 v after the passage of 9300 coulombs in 61 min. The cell potential remained at about 2.2 v thereafter. The cell potential was decreased when the cathode was mixed via argon sparging, but sparging the anode produced no change in cell potential. This indicates that, as expected, the composition within the bismuth phase of the anode compartment does not change, but that the bismuth in the cathode contained lithium after the passage of electrical current.

The current-vs-voltage plot obtained from the experimental data (Fig. 6) suggests that essentially no limiting current exists in the range covered by the experiments. The slight upward trend seen in one of the curves indicates a slight decrease in cell resistance, which can be attributed to an increase in cell temperature. This effect is consistent with values calculated from the published equation\(^4\) for specific conductivity of the molten salt as a function of temperature. The highest average current density obtained was 4.35 amp/cm\(^2\) (4040 amp/ft\(^2\)). Higher current densities would be expected as the applied potential is increased.

During each series of runs, the formation of a very finely divided dark material was noted at the anode. With the first cell, the material was observed to spread slowly throughout the salt during the first 10 min of operation. This cell was operated without externally induced circulation; circulation was due only to thermal convection. The salt remained opaque during the remaining cell operation; however, it became transparent after the cell had stood overnight, and only a small amount of dark

---

## Page 28

Fig. 6. Variation of Current Density with Applied Potential for Quartz Cell Experiments.

---

## Page 29

material was noted at the salt-bismuth interface. After the second cell had been operated for 10 sec (i.e., 60 coulombs had been passed), the salt immediately above the anode appeared to be light brown. At this point the cathode was sparged with argon; the salt remained clear. Then the anode was stirred by an argon sparge, which resulted in dispersion of the material above the anode throughout the salt. The formation of black material at the anode continued for an additional 125 sec (passage of 625 additional coulombs). After the cell had stood overnight, the salt became clear and contained only a small amount of black material. No further formation of black material was noted throughout the cell operation that followed. During this time (i.e., a period of several hours), circulation of the salt was promoted by an argon sparge in the cathode chamber.

Gas was evolved from the anode during the electrolytic process, even at an average current density as low as 0.15 amp/cm\(^2\). There was no evidence of fluorine evolution. A starch solution, through which the cell off-gas bubbled, remained clear throughout the cell operation although it did become slightly tinted at the end of the experiment when the cell was internally shorted and arcing was noted between the electrodes. Mass spectrometric analysis of the collected off-gas indicated that the gas evolved from the anode was SiF\(_4\) and that the SiF\(_4\) concentration in the samples increased as the current density of the cell was increased. The gas was produced on the anode side of the quartz divider which separated the bismuth anode and the cathode. It was produced only during, or immediately after, the passage of current. These observations strongly suggest that the gas evolution was the result of a reaction of BiF\(_3\) (produced at the anode) with the quartz divider.

Sparging the cathode with argon improved the convective heat transfer in the cell and kept the temperature low in the vicinity of the quartz divider. This allowed operation with a higher average current density (4.35 amp/cm\(^2\) with sparging vs 2.5 amp/cm\(^2\) without sparging).

---

## Page 30

The concentration of bismuth (probably present as BiF\(_3\)) in the salt increased with the number of coulombs passed through the cell, although the concentration was only 10 to 50% of that which would result if only BiF\(_3\) were produced and it all remained in the salt.

The following conclusions have been drawn from the experimental results:

1. There is no evidence of a limiting current. Operation of the cell at a higher current density will depend on the availability of a suitable means for removing the heat that is generated by the internal cell resistance.

2. A suitable electrical insulator that will withstand the cell environment is needed. Attention is being given to the use of frozen salt, which is a sufficiently good electrical insulator.

3. The current efficiency for the cell can be measured only in a flow cell. Use of a static cell results in rapid attainment of steady state, where the net effect of cell operation is the transfer of bismuth from the anode to the cathode.

4. A more-detailed study of the heat-removal problem should be made.

4. SEPARATION OF RARE EARTHS FROM THORIUM BY FRACTIONAL CRYSTALLIZATION FROM BISMUTH

J. R. Hightower, Jr.    L. E. McNeese

As presently envisioned, removal of the lanthanide fission products from an MSBR\(^5\) will be effected by a multistage reductive-extraction system from which there will be a daily discard of about 0.5 ft\(^3\) of salt containing 0.69 mole % rare-earth fluorides. The metal stream leaving the lower contactor of the rare-earth removal system will contain appreciable concentrations of thorium and the rare earths. Since the solubility

---

## Page 31

of thorium in bismuth is significantly lower than that of the rare earths, much of the thorium could possibly be separated from the rare earths by selectively precipitating thorium (as ThBi$_2$) from the metal stream. Ideally, the precipitated thorium would be redissolved in bismuth for return to the rare-earth removal system. The potential benefits of such operation are twofold: (1) the required capacity of the electrolytic cell used in the system would be reduced, and (2) an appreciable separation of the rare earths from thorium might be achieved.

Although the physical chemistry involved in the above procedure appears favorable, the practicability of the operation has not been established. However, we have attempted to evaluate the feasibility of such an operation by considering possible equipment configurations, the bismuth holdup required, and anticipated areas of difficulty.

4.1 Physical Properties of Materials Considered

Bismuth melts at 271$^\circ$C. At 350$^\circ$C it has a density of 9.97 g/cm$^3$ and a viscosity of 1.37 centipoises; at 600$^\circ$C it has a density of 9.66 g/cm$^3$ and a viscosity of 1.0 centipoise. Thorium is believed to exist in a bismuth solution as dissolved ThBi$_2$. The density of ThBi$_2$ is 11.5 g/cm$^3$ at 25$^\circ$C; its density has been estimated to be 11.4 g/cm$^3$ at 550$^\circ$C. Thus, ThBi$_2$ particles should settle in liquid bismuth.

When a thorium-bismuth solution (containing 5 to 10 wt \% ThBi$_2$) is cooled rapidly from 1000$^\circ$C (complete solution) to 600$^\circ$C, ThBi$_2$ precipitates in the form of fine platelets having diameter/thickness ratios greater than 50. If these platelets are heat-treated for 20 min at 800$^\circ$C, or for 5 min at 900$^\circ$C, dispersions of ThBi$_2$ particles having maximum dimensions of about 100 $\mu$ and diameter/thickness ratios equal to or less than 5 are produced.

In batch precipitation experiments with a Th-Bi solution that was rapidly cooled, the rate of nucleation on the vessel wall was not

---

## Page 32

detectably greater than that in the bulk of the solution. However, when the Th-Bi solution was cooled slowly, ThBi$_2$ plates nucleated at the wall and tended to remain there. This tendency can be reduced by vigorous agitation.\footnote{7}

4.2 Conceptual Design of a ThBi$_2$ Precipitator

A possible design for a ThBi$_2$ precipitator is shown schematically in Fig. 7. Bismuth that is fed to the precipitator is assumed to contain rare earths and to be saturated with thorium at 600$^\circ$C. The precipitator consists of three sections. The feed enters the precipitation section (section 1 on the diagram) at 10 gpm, and is cooled to about 350$^\circ$C. Particles of ThBi$_2$ start to grow, and are carried upward until they grow large enough to have a terminal velocity greater than the velocity of the upflowing bismuth. Thus, for a given bismuth flow rate, the cross section of the precipitator determines the size of the ThBi$_2$ particles that will settle out. The length of the precipitator section will be determined by the growth rate of the ThBi$_2$ particles.

The precipitated ThBi$_2$ particles produced in section 1 pass through section 2 against an upward flow of lanthanide-free bismuth. The purpose of the upward bismuth flow is to minimize mixing between the feed stream, which contains a high concentration of lanthanides, and the stream into which the ThBi$_2$ is redissolved. The velocity should be sufficiently high to prevent backmixing but must be lower than the settling velocity of the particles. The section must be of sufficient length to provide the desired resistance to backmixing between the two streams. In the final section, the ThBi$_2$ particles are dissolved in bismuth; this section will probably consist of a length of pipe at about 600$^\circ$C. An analysis of the precipitator section is made in the sections that follow. The analyses of the other sections will be made at a later date.

---

## Page 33

Th
Ln
SECTION 1
Th-Ln-Bi
Feed Solution
SECTION 2
FALLING PARTICLES
RISING BISMUTH
SECTION 3
Fig. 7. Conceptual Flow Diagram of a Thorium Bismuthide Precipitator.

---

## Page 34

4.3 Estimation of the Minimum Cross Section for the Precipitator Section

The fluid velocity in the precipitation section must be less than the terminal velocity of the ThBi$_2$ particles that are produced. These particles were assumed to be right-circular cylinders with a diameter/length ratio of 20. This ratio was assumed to be constant during the entire particle growth period.

For circular cylinders, the "sphericity" (i.e., the ratio of the surface area of a sphere having the volume of the particle to the surface area of the particle) can be shown to be:

\[
\Psi = \frac{2(3/2)^{2/3}}{\lambda^{2/3} (1 + \frac{1}{\lambda})},
\]

where \( \Psi \) = sphericity,
\( \lambda = D_p / l \),
\( l \) = length of the cylinder,
\( D_p \) = diameter of the cylinder.

For a cylinder with a diameter/length ratio of 20, the sphericity is 0.339. The drag coefficient for a particle having a sphericity of 0.3 can be estimated from the curves in ref. 8, as follows:

\[
C_D \approx \frac{70}{N_{Re}},
\]

where \( C_D \) = the drag coefficient,
\( N_{Re} \) = the Reynolds number of the particle = \( \frac{v D_p \rho}{\mu} \),
\( v \) = velocity of the particle,
\( \rho \) = density of the fluid through which the particle is moving,
\( \mu \) = viscosity of the fluid through which the particle is moving.

---

## Page 35

When a particle is falling at its terminal velocity, the downward force on the particle exerted by gravity is equal to the force produced by the drag of the fluid, and the following relation holds:9

\[
\frac{3C_D v_t^2}{4 \rho_p \rho_s} = g(1 - \rho/\rho_s),
\]

where \( v_t \) = terminal velocity of the particle,
\( \rho_s \) = density of the particle,
\( g \) = gravitational acceleration.

Substituting Eq. (2) into Eq. (3) and solving for the terminal velocity yields:

\[
v_t = \frac{g(\rho_s - \rho)}{52.5 \mu} D_p^2.
\]

This equation is valid when \( N_{Re} < 1 \). Using the values \( \rho_s = 11.4 \) g/cm\(^3\), \( \rho = 9.97 \) g/cm\(^3\), and \( \mu = 0.0157 \) g/cm·sec, Eq. (4) becomes:

\[
v_t = 1948 \ D_p^2,
\]

where \( v_t \) has units of cm/sec and \( D_p \) has units of cm.

This equation provides a sufficiently good estimate of terminal velocities of single particles having diameters of less than 100 \( \mu \).

Assuming that the precipitation of 100-\( \mu \)-diam particles is desired (larger particles would require a longer column, whereas smaller particles would require a larger cross section), the minimum cross section will be the cross section that results in a fluid velocity equal to the terminal velocity of 100-\( \mu \)-diam particles. For a bismuth flow of 10 gpm, the minimum precipitator cross section necessary for the production of 100-\( \mu \)-diam particles would be 3.4 ft\(^2\), which corresponds

---

## Page 36

to a precipitator diameter of 2.1 ft. The cross-sectional area calculated in this manner must be regarded as the minimum area since, in the event that the particle concentration is sufficiently high, the terminal velocity of the particles will be a hindered settling velocity instead of the single-particle terminal velocity. For very thick slurries, the hindered settling velocity could be as much as two orders of magnitude less than the single-particle terminal velocity.

4.4 Estimated Length of Precipitator Section

The length of the precipitator section will depend on the growth rate of the ThBi$_2$ particles since the particles must remain in this section until they are large enough to have a terminal velocity greater than that of the upflowing bismuth. The longer it takes a particle to grow to this size, the longer the precipitator section will be. A rough estimate of the required precipitator length is made below.

Crystallization from a solution takes place in two steps: nucleation and growth. We will assume that the nucleation rate can be controlled. However, this assumption may be unwarranted. Consider a single crystal that is growing in a solution containing y mole fraction of a solute. Let y$_e$ be the mole fraction of solute at saturation and y' the concentration of the solute at the interface between the crystal and the liquid. If supersaturation occurs, this will allow y' to be greater than y$_e$. In this case, the rate of mass transfer from the bulk liquid to the interface is given by:

\[
\frac{dm}{A\ d\theta} = k_y (y - y'),
\]

where dm is the number of moles of solute transferred to the crystal across an area A in time d\theta, and k$_y$ is a mass-transfer coefficient. Assuming that the rate of reaction is proportional to the extent of supersaturation at the interface, the following equation applies:

---

## Page 37

\[
\frac{\mathrm{dm}}{A\,d\theta} = k_s (y' - y_e) ,
\]
(7)

where \( k_s \) is a reaction rate constant. Eliminating \( y' \) from Eqs. (6) and (7), one obtains:

\[
\frac{\mathrm{dm}}{A\,d\theta} = \frac{(y - y_e)}{(1/k_y + 1/k_s)} .
\]
(8)

Mass-transfer coefficients for crystal growth, \( k_y \), have been correlated by the equation 10

\[
\frac{k_y D \bar{M}}{\rho_D} = \alpha \left( \frac{D v_D}{\mu} \right)^{0.6} \left( \frac{\mu}{D} \right)^{0.3} ,
\]
(9)

where \( k_y \) = mass-transfer coefficient,
\( D \) = diffusivity of solute in solvent,
\( v \) = velocity of particle relative to liquid,
\( D_p \) = particle diameter,
\( \rho \) = density of liquid,
\( \bar{M} \) = average molecular weight of liquid,
\( \mu \) = viscosity of liquid,
\( \alpha \) = a constant (assumed to be 0.2 for this study).

If we assume that \( v \) is the previously estimated terminal velocity of the single particle and \( D \) is \( 10^{-5} \) cm\(^2\)/sec, and if we use the values 209 g/g-mole, 9.97 g/cm\(^3\), and 1.37 centipoises (corresponding to a temperature of 350°C) for \( \bar{M} \), \( \rho \), and \( \mu \), respectively, in Eq. (9), the following expression for the mass-transfer coefficient is obtained:

\[
k_y = (2.051 \times 10^{-5}) D_p^{0.8} ,
\]
(10)

---

## Page 38

where \( k_y \) has the units of g-mole per square centimeter per second per unit mole fraction, and \( D_p \) has the units of centimeter.

Values for the surface reaction-rate constant \( k_s \) are not available. Therefore, we will assume that the surface reaction takes place infinitely fast. This may be a poor assumption; however, it will place a lower limit on the length of time required to grow 100-\(\mu\)-diam particles. Equation (8) then becomes:

\[
\frac{dm}{A\ d\theta} = k_y (y - y_e).
\] (11)

Equation (11) will be used to estimate the growth rate of the ThBi$_2$ particles, as follows. The surface area of a cylinder with a diameter/length ratio of \( \lambda \) is given by:

\[
A = \pi (1/2 + 1/\lambda) D_p^2,
\] (12)

and the volume of a cylinder with a diameter/length ratio of \( \lambda \) is given by:

\[
V = (\pi/4\lambda) D_p^3,
\] (13)

Thus, the number of moles of ThBi$_2$ in one particle is obtained from:

\[
m = \frac{\pi}{4\lambda} D_p^3 \frac{\rho_s}{M_s},
\] (14)

where \( \rho_s \) = the density of solid ThBi$_2$ = 11.4 g/cm$^3$,
\( M_s \) = the molecular weight of ThBi$_2$ = 650 g/g-mole.

Differentiating Eq. (14) results in:

\[
dm = 3 \left( \frac{\pi}{4\lambda} \right) \frac{\rho_s}{M_s} D_p^2 \frac{dD_p}{d\theta}.
\] (15)

Substitution of Eqs. (12) and (15) into Eq. (11) gives the following equation for the rate of increase of particle diameter:

\[
\frac{dD_p}{d\theta} = \frac{4}{3} \left( \frac{\lambda}{2} + 1 \right) \frac{M_s}{\rho_s} k_y (y - y_e),
\] (16)

---

## Page 39

where \( D_p \) is the particle diameter in cm,
    \( \theta \) is the time in sec,
    y is the mole fraction of Th in Bi.

The reduction of the bulk solute concentration as ThBi$_2$ is precipitated must also be taken into account. Some simplifying assumptions are necessary. We will assume the system is at steady state, with a constant concentration of nuclei (N per cm$^3$) in the incoming bismuth stream. We will further assume that (1) as these nuclei grow into larger particles, the concentration of particles does not change; (2) only mass transfer to rising particles is important; and (3) mass transfer to falling particles can be neglected. Although these assumptions will produce an error in the nuclei concentration necessary to decrease the thorium concentration to an acceptable value while 100-$\mu$-diam particles are growing, the sensitivity necessary in controlling nucleation rates can be seen. The required column length calculated in this manner will be indicative of that required in an actual precipitator.

A ThBi$_2$ balance over a differential section of the precipitator yields the following differential equation:

\[
\frac{V}{d\xi} \frac{dy}{d\xi} = k_y N \left( \frac{1}{2} + \frac{1}{\lambda} \right) A_c (y - y_e),
\]

where N = number of nuclei per cm$^3$,
    y = mole fraction of ThBi$_2$ at point \( \xi \),
    \( \xi \) = distance above feed inlet point in precipitator,
    A$_c$ = cross section of precipitator,
    V = molar flow rate of bismuth in precipitator,
    k$_y$ = mass-transfer coefficient to growing crystal.

Substitution of Eq. (10) into Eq. (17), with the condition that \( \lambda = 20 \), yields the following relationship:

\[
\frac{dy}{d\xi} = -(5.544 \times 10^{-3}) \frac{NA_c}{V} D_p^{2.8} (y - y_e).
\]

---

## Page 40

Equation (18) can be transformed from an equation in \( \xi \) (spatial coordinate) to one in \( \theta \) (temporal coordinate) by using the following relationship:

\[
\frac{dy}{d\theta} = \frac{dy}{d\xi} \frac{d\xi}{d\theta} ,
\]

where \( \xi = 0 \) is taken to be the bottom of the precipitator section. In this case, \( \frac{d\xi}{d\theta} \) is the velocity of a particle with respect to the precipitator walls and is given by:

\[
\frac{d\xi}{d\theta} = U - v_t ,
\]

where \( U \) = velocity of the fluid,
\( v_t \) = velocity of the particle with respect to the fluid (which is assumed to be equal to the single-particle terminal velocity).

Substituting Eqs. (18) and (20) into Eq. (19), and using Eq. (5) for \( v_t \), yields the following equation:

\[
\frac{dy}{d\theta} = -(3.544 \times 10^{-3}) \frac{NA_c}{V} D_p^{2.8} (U - 1948 D_p^2) (y - y_e),
\]

where \( U \) = velocity of the fluid \( = \frac{\rho_{Bi} V}{M_{Bi} A_c} \),
\( V \) = flow rate in precipitator, g-moles Bi/sec,
\( A_c \) = cross-sectional area, \( \text{cm}^2 \),
\( \theta \) = time, sec,
\( N \) = nuclei \( \text{cm}^{-3} \),
\( y \) = mole fraction of ThBi$_2$ in bismuth,

---

## Page 41

\[
\begin{align*}
\rho_{\text{Bi}} &= \text{density of bismuth, g/cm}^3, \\
M_{\text{Bi}} &= \text{molecular weight of bismuth} = 209, \\
y_e &= \text{mole fraction of ThBi}_2 \text{ at saturation.}
\end{align*}
\]

This equation must be solved simultaneously with Eq. (16), using the conditions \( y = 0.00165 \) and \( D_p = 0 \) when \( \theta = 0 \).

As the particles move in the precipitator, the distance from the feed inlet can be determined by integrating Eq. (20) to obtain:

\[
\xi = \int_0^{\theta} \left\{ U - v \left[ D_p (\theta) \right] \right\} d\theta.
\]

Equations (16), (21), and (22) were solved numerically; results are shown in Figs. 8 and 9 for a \( V/A_c \) ratio of 0.5776 g-mole cm\(^{-2}\) sec\(^{-1}\), which represents a fluid velocity equal to the terminal velocity of a 100-\(\mu\)-diam ThBi\(_2\) particle. The initial ThBi\(_2\) concentration was 0.00165 mole fraction, and an operating temperature equivalent to \( y_e = 0.00003 \) mole fraction (i.e., about 370°C) was assumed.

Under the assumptions of the previous calculations, the nuclei concentration necessary for a specified recovery of thorium (from the bottom of the precipitator) as ThBi\(_2\) platelets of a specified diameter can be determined by material balance. A material balance on thorium yields the following relation:

\[
N = \frac{y_o}{100} \frac{R}{D_p} \frac{M_s}{\rho_s} \frac{4\lambda}{\pi},
\]

---

## Page 42

Fig. 8. Effect of Nuclei Concentration on Length of Precipitator Required to Grow 100-\(\mu\)-diam Particles When Fluid Velocity Equals Settling Velocity of 100-\(\mu\)-diam Particle.

---

## Page 43

Fig. 9. Effect of Nuclei Concentration on the Fraction of Thorium Recovered as ThBi$_2$ Particles from the Bottom of a 272-cm-long ThBi$_2$ Precipitator Producing 100-$\mu$-diam Particles.

---

## Page 44

where R = percent of initial thorium recovered,
    y_0 = inlet thorium mole fraction (0.00165 in this case),
    N = nuclei/cm^3,
and the other quantities are as defined previously.

The maximum amount of thorium that can be recovered in a precipitator which cools bismuth containing 0.00165 mole fraction of thorium to 370°C (the temperature at which the bismuth contains only 0.00003 mole fraction of thorium) is 98.2% of the initial thorium present. If one desires to recover 99% of this value, or 97% of the initial thorium present, then, according to Eq. (23), one needs 1.109 \times 10^5 nuclei/cm^3 in a precipitator producing 100-\mu-diam particles. From Fig. 8, the length of the precipitator necessary to produce 100-\mu-diam particles and give 97% thorium recovery is 272 cm. Equation (23) shows that, in order to recover a higher fraction of the initial thorium, one must have a higher nuclei concentration, N; Fig. 8, in turn, shows that the precipitator must be longer. To obtain the maximum recovery possible, one would need 1.122 \times 10^5 nuclei/cm^3 and an infinitely long precipitator.

In order to obtain a high thorium recovery from the precipitator, one must be able to control the initial concentration of nuclei precisely. Figure 9 illustrates the sensitivity of the thorium recovery to the nuclei concentration in a 272-cm-long precipitator producing 100-\mu-diam particles. The optimum operating point in this case is just at the peak of the curve. If the nuclei concentration in the feed were to decrease (because of imperfect control), the recovery of thorium as ThBi_2 would decrease proportionally, according to Eq. (23). However, if the nuclei concentration should increase, no recovery could

---

## Page 45

occur because there would not be enough thorium to allow the increased number of particles to attain a diameter of 100 \( \mu \); the smaller particles would be swept through the precipitator. Thus, it is obvious that control of nucleation rate will be extremely important.

In commercial crystallization operations, nucleation is controlled by seeding the supersaturated feed solution. This type of nucleation control is not likely to be possible in the present case since solids handling would be involved. Programmed cooling of the feed to the precipitator might be used for controlling the extent of nucleation. However, no satisfactory method for predicting the rate of nucleation from solutions\(^{11}\) is available at the present time. It is obvious that control of the nucleation rate must be considered further.

4.5 Summary and Conclusions

Even without examining the second and third sections of the precipitator-redissolver complex closely, one can conclude that the operation of a ThBi\(_2\) precipitator in the described manner will be difficult. The estimated bismuth holdup in the precipitator section is about 30 ft\(^3\), and additional volumes will be held up by the other sections. The economic penalty associated with this holdup could be significant.

Three factors that could make the process unsuitable are: (1) the requirement for precise control of nucleation rate, (2) the impossibility of rapid particle growth at low temperatures due to a temperature-sensitive surface reaction, and (3) coprecipitation of the thorium and rare earths. Further study will be required to completely assess the feasibility of selective crystallization for separating thorium and the rare earths.

---

## Page 46

5. MATERIAL BALANCE CALCULATIONS FOR AN MSBR

M. J. Bell      L. E. McNeese

A computer code, MATADOR, has been developed to perform steady-state material-balance calculations that describe, in detail, the nuclear, chemical, and physical processes taking place in the fuel stream of an MSBR. Such calculations are necessary to determine fission-product inventories and heat-generation rates, to specify flow rates of streams in the chemical processing plant, and to investigate the effects of changes in chemical processing on the nuclear performance of the MSBR. MATADOR also takes into account the buildup of transuranium isotopes, the production of activation products by neutron capture in the carrier salt, and chain-branching in the fission-product decay schemes not included in earlier investigations.12

5.1 Compilation of MSBR Nuclear Data

In order to perform the steady-state material-balance calculations, we have compiled a library of nuclear data for MSBR applications. This library contains half-lives and radioactive decay schemes, three-group neutron-capture cross sections, and beta and gross gamma disintegration energies for 687 nuclides. Of these, 178 are isotopes of elements that comprise the carrier salt, graphite, and structural materials and their activation products; 461 are fission products and their daughters; and 48 are isotopes of the actinide elements and their daughters. Each isotope in the library is identified by its chemical symbol, its atomic weight, and its isomeric state (a blank for the ground state and the character "M" for an isomeric state). Several nuclides appear in more than one place in the library; for example, \( ^3\mathrm{H} \) is included in both the fission products and the activation products. The radioactive decay schemes allowed include beta and positron emission (to isomeric states and ground states of daughter nuclides), alpha emission, and isomeric transition. These decay schemes are based, primarily, on the compilation of Lederer et al.13 The three-group cross-section library consists of a thermal cross section, a resonance integral, and a fast cross section

---

## Page 47

which was generated by averaging over MSR spectra given by Prince\(^{14,15}\) for E > 1 Mev. In addition to the total neutron-absorption cross section, the library also contains, for each group, the fractions of neutron captures that lead to fission and to (n,\(\gamma\)), (n,\(\alpha\)), (n,p), and (n,2n) reactions. These data are based on the compilations of Stehn \emph{et al.},\(^{16}\) and Drake.\(^{17}\) The fission-product library includes a compilation of direct fission yields from five fissile species — \(^{235}\)U, \(^{235}\)U, \(^{236}\)U, \(^{232}\)Th, and \(^{239}\)Pu — based on the data of Katcoff.\(^{18}\) The beta disintegration energies were calculated by using the computer code SPECTRA. This code was written by Arnold, of ORNL, to compute the average energy of a beta particle by integration of the Fermi beta-ray spectrum, taking into account changes in spin and parity.\(^{19}\) A listing of the computer library is presented in Appendix A. A computer code that reads the data in the nuclear library from cards has been written. The code also prepares an array of transition coefficients to be used in the material balance calculations described below.

5.2 Material Balance Equations

For many purposes, it is adequate to consider the recirculating fuel salt in a proposed MSBR to be a well-mixed fluid at steady state. In this case, the average concentration of a nuclide i is defined by the equation

\[
0 = \sum_j \left( V e_{ij} \lambda_j + \phi V_c f_{ij} \sigma_j + A_g g_{ij} + A_b h_{ij} + \phi V_c y_{ij} \sigma_{fj} \right) N_j
+ F N_{i0} - ( \lambda_i V + \sigma_i \phi V_c + F + A_g G_i + A_b H_i + P_i ) N_i,
\]

where \(A_b\) = surface area of circulating bubbles, cm\(^2\),
\(A_g\) = surface area of graphite, cm\(^2\),
\(F\) = volumetric flow rate of fuel salt to the reactor, cc/sec,
\(G_i\) = coefficient for loss of species i by diffusion into graphite, cm/sec,

---

## Page 48

H_i = coefficient for loss of species i by migration to bubbles, cm/sec,
N_i = concentration of species i, moles/cc,
N_{io} = feed concentration of species i, moles/cc,
P_i = effective chemical processing rate for species i, cc/sec,
V = volume of fuel salt, cc,
V_c = volume of fuel salt in core, cc,
e_{ij} = fraction of disintegrations by species j which lead to formation of species i,
f_{ij} = fraction of neutron captures by species j which lead to formation of species i,
g_{ij} = coefficient for production of species i by diffusion of species j into graphite, cm/sec,
h_{ij} = coefficient for production of species i by migration of species j to gas bubbles, cm/sec,
y_{ij} = fission yield of species i from fission of species j,
\lambda_i = radioactive disintegration constant of species i, sec^{-1},
\sigma_i = average neutron-capture cross section of species i, cm^2,
\sigma_{fi} = average fission cross section of species i, cm^2,
\Phi = average neutron flux, cm^{-2} sec^{-1}.

This equation states that, under steady-state conditions, the rate of input of species i to the fuel salt by direct feed, fission, and radioactive decay and neutron capture in the fuel salt, graphite, and circulating bubbles must equal the rate of loss of species i from the salt by radioactive decay, neutron capture, diffusion into the graphite, migration to gas bubbles, salt discard, and chemical processing.

For the conditions of interest, Eq. (24) is a simultaneous system of N linear algebraic equations in N unknowns:

\[
0 = \sum_{k=1}^{N} a_{ik} x_k + b_i, \quad i = 1,2,\ldots,N.
\]

To solve this system of equations, MATADOR employs the Gauss-Seidel successive substitution algorithm, which is a well-known iterative technique for solving systems of equations of this type.

---

## Page 49

5.3 Computation of Neutron Reaction Rates

A number of quantities must be computed by the code for use in Eq. (24). Most important of these are the neutron flux, the average neutron cross sections, the coefficients for diffusion into the graphite and migration to the gas bubbles, and the chemical processing rates. The average neutron cross sections are computed from the 2200-m/sec cross sections, infinite dilution resonance integrals, and fast average cross sections contained in the nuclear library by using a modification of a convention discussed by Stoughton and Halperin.21 In this treatment, the spectrum-averaged neutron reaction rate of an isotope is:

\[
R = n \bar{v} \left[ \mathrm{THERM} \times \sigma(\mathrm{th}) + \mathrm{RES} \times \mathrm{RI} + \mathrm{FAST} \times \sigma(f) \right].
\] (26)

Here, THERM is defined as the ratio of the reaction rate of a 1/v absorber with a Maxwell-Boltzmann distribution of neutrons at temperature T to the reaction rate of the absorber with neutrons whose velocity is 2200 m/sec (i.e., \( \pi T_0^2 / 4T \)); RES is the ratio of the resonance flux per unit lethargy to the average thermal flux; FAST is the ratio of the neutron flux with energy greater than 1 Mev to the average thermal flux; and RI is the resonance integral of the isotope corrected for self-shielding. Also, \( \sigma(\mathrm{th}) \) is the cross section of the isotope for 2200-m/sec neutrons multiplied by the Wescott correction for non-1/v behavior, and \( \sigma(f) \) is a neutron cross section, averaged over a fission spectrum, for reactions with a high-energy threshold. The value of THERM is readily computed from the reactor temperature. Values for \( n \bar{v} \) and RES are obtained from the output of the ROD reactor design code for a given reactor configuration and processing scheme. (ROD is a multiregion, nine-energy-group diffusion code used for the primary design calculations for the MSBR.22) ROD supplies, for the important neutron absorbers, average neutron reaction rates that take into account deviations of their cross sections from 1/v behavior and resonance self-shielding. For these materials, the MATADOR cross sections and resonance integrals have been adjusted to yield the same average reaction rates predicted by ROD. The value of FAST was estimated by numerically integrating typical MSR spectra reported by Prince.14,15

---

## Page 50

5.4 Model for Diffusion of Noble Gases into Graphite

Coefficients for the loss of noble gases by diffusion into the graphite moderator and for the production of daughters by radioactive decay and neutron capture are computed in MATADOR, using a model developed by Kedl and Houtzeel.23 The model replaces the graphite prisms of the moderator with semi-infinite solid cylinders of the same total area and surface-to-volume ratio. The surface of the graphite is assumed to be coated with a low-permeability material to a depth of 1 mil. Diffusion of gases to the bulk graphite is assumed to occur through an external liquid film and the coating, using a lumped-resistance model. The concentration of a noble gas isotope in the graphite moderator under steady-state conditions is described by the following time-independent diffusion equation in cylindrical coordinates (z, r):

\[
0 = \frac{D}{r} \frac{d}{dr} \left( r \frac{dy_i}{dr} \right) - (\lambda_i + \sigma_i \phi) y_i.
\] (27)

Here, D is the diffusion coefficient of the gas in the bulk graphite, in cm\(^2\)/sec, and \( y_i \) is the concentration of the gas per unit volume of voids in the graphite. Equation (27) must be solved subject to the conditions of zero concentration gradient at the graphite center line and equality of flux across the outer surface of the graphite cylinder of radius R. One obtains the following solution:

\[
y_i(r) = \frac{h I_0(mR) k x_i}{h I_0(mR) + Dem I_1(mR)},
\] (28)

where \( x_i \) = concentration of noble gas i dissolved in the fuel salt, moles/cc,
\( \epsilon \) = void fraction of the bulk graphite,
k = Henry's law constant for the gas in the fuel salt,
\[
\frac{\text{mole/cc of void}}{\text{mole/cc of liquid}},
\]

---

## Page 51

m = characteristic reciprocal length \( \equiv \left( \frac{\lambda_1 + \sigma_i \Phi}{D} \right)^{1/2} \)

\( I_p(x) \) = modified Bessel function of the first kind of order p,

h = lumped surface-film resistance \( = \frac{D' \epsilon' h'}{D' \epsilon' k + h' t} \),

\[
\frac{\text{cc of void}}{\text{sec (cm}^2 \text{ of graphite)}}
\]

D' = diffusion coefficient of the noble gas in the graphite coatings,

t = thickness of graphite coating,

\( \epsilon' \) = porosity of graphite coating,

h' = mass-transfer coefficient through the salt layer at the graphite surface, cm/sec.

In obtaining the expression for h, both layers are assumed to be sufficiently thin that the effects of curvature and nuclear transmutation within the layers are negligible. The rate at which a noble gas isotope is lost from the fuel salt per unit area of graphite surface is equal to the flow rate of gas i to the surface of the graphite:

\[
- D \epsilon \left. \frac{dy_i}{dr} \right|_{r=R} = - \frac{D_{em} h k \ I_1(mR) \ x_i}{h \ I_0(mR) + D_{em} \ I_1(mR)}.
\] (29)

The poisoning per unit surface area of graphite by a noble gas isotope that has diffused into the graphite may be computed by multiplying the concentration of noble gas by the average neutron reaction rate per absorber atom in the graphite (assumed to be constant at the same value as for fuel salt) and integrating over the radius of the rod as follows:

\[
\overline{\sigma \Phi} \ \frac{\epsilon}{R} \int_0^R r \ y_i(r) \ dr = \frac{\overline{\sigma \Phi}}{m} \ \frac{\epsilon h k \ I_1(mR) \ x_i}{h \ I_0(mR) + D_{em} \ I_1(mR)}.
\] (30)

Similarly, the deposition of a nonvolatile daughter of a noble gas per square centimeter of graphite surface is:

---

## Page 52

\[
\lambda_i \frac{\epsilon}{R} \int_0^R r \, y_i(r) \, dr = \frac{\lambda_i}{m} \frac{\epsilon h k \, I_1(mR) x_i}{h \, I_0(mR) + D_{cm} \, I_1(mR)}.
\] (31)

The concentration of a volatile daughter in the graphite can be obtained by solving the diffusion equation with a distributed source,

\[
\frac{D}{r} \frac{d}{dr} \left( r \frac{dy_j}{dr} \right) - (\lambda_j + \sigma_j \Phi) \, y_j = -\epsilon_{ji} \lambda_i \, y_i(r),
\] (32)

subject to the conditions of zero flux at the graphite center line and continuity of flux at the outer surface,

\[
- D \epsilon \left( \frac{dy_j}{dr} \right)_{r=R} = h [y_j(R) - k \, x_j].
\] (33)

For the concentration of the daughter as a function of position, one obtains:

\[
y_j(r) = \frac{h \, k [\alpha x_j + x_j] \, I_0(\ell r)}{h \, I_0(\ell R) + D \epsilon \ell \, I_1(\ell R)} - \frac{\alpha h k \, I_0(mR) \, x_i}{h \, I_0(mR) + D_{cm} \, I_1(mR)},
\] (34)

where \( \ell \) is the characteristic reciprocal length for species j defined by \( \ell^2 = (\lambda_j + \sigma_j \Phi)/D \), and \( \alpha \) is the dimensionless ratio \( \alpha = -\epsilon_{ji} \lambda_i/(\lambda_j + \sigma_j \Phi - \lambda_i - \sigma_i \Phi) \).

The flow rate of material j across a unit surface into the fuel salt is given by:

\[
h \left[ y_j(R) - k x_j \right] = \left[ \frac{h^2 k \alpha \, I_0(\ell R)}{h \, I_0(\ell R) + D \epsilon \ell \, I_1(\ell R)} - \frac{h^2 k \alpha \, I_0(mR)}{h \, I_0(mR) + D_{cm} \, I_1(mR)} \right] x_i
- \left[ \frac{h k D \epsilon \ell \, I_1(\ell R)}{h \, I_0(\ell R) + D \epsilon \ell \, I_1(\ell R)} \right] x_j.
\] (35)

---

## Page 53

The quantity in the first bracket on the right-hand side of Eq. (55) is the coefficient for the production of species j in the fuel salt by diffusion of species i into the graphite, introduced as \( g_{ji} \) in Eq. (24); the quantity in the second bracket is the coefficient for the loss of material j by diffusion into the graphite, \( G_j \). Expressions for the poisoning by material j and the deposition rate due to the decay of species j (which has diffused into the graphite) may also be obtained by integrating the concentration as a function of position over the volume of the moderator, but they are not presented here. MATADOR uses these expressions to compute: (1) the concentrations of the noble gases in the fuel salt, and (2) the poisoning and the deposition rates, in the graphite, of the noble gases and their first-generation nonvolatile daughters.

5.5 Model for the Migration of Noble Gases and Noble Metals to Circulating Helium Bubbles

A model for the migration of noble gases and noble metals to helium bubbles that are circulating in the MSBR fuel salt has been developed for use in the MATADOR code. This model is an extension of the model proposed by Kedl and Houtzeel to treat xenon poisoning in the MSRE;23 it treats the bubbles as a separate well-mixed volume in contact with the fuel salt, and makes use of Kedl's results,24 which demonstrate that the concentration of noble gas in the bubbles is sufficiently low that it can be neglected when calculating the rate of transfer of noble gases from the fuel salt to the helium. It is assumed that a fraction of the bubbles is stripped on each complete pass of the fuel salt through the primary salt loop. Nonvolatile daughters of the noble gases and noble metals are assumed to return immediately to the fuel salt. With these assumptions, one may write:

\[
0 = h_b A_b X_i + \sum_{j \neq i}^1 (e_{ij} \lambda_j V_b + f_{ij} \sigma_j \phi V_b) N_j
- (\lambda_i V_b + \sigma_i \phi V_b + E_s Q_b) N_i'
\]

(56)

---

## Page 54

where \( A_b \) = surface area of circulating bubbles, \( \text{cm}^2 \),
    \( E_s \) = efficiency with which the gas bubbles are stripped of i,
    \( N_i \) = concentration of species i in the gas bubbles, moles/cc,
    \( Q_b \) = volumetric flow rate of the gas bubbles, cc/sec,
    \( V_b \) = volume of bubbles, cc,
    \( X_i \) = concentration of species i in the fuel salt, moles/cc,
    \( h_b \) = film coefficient for mass transfer to the bubbles, cm/sec.

The other terms have been defined earlier; the prime on the summation sign indicates that the sum includes only the noble gases and noble metals. There is one equation of this type [i.e., Eq. (36)] for each noble-gas and noble-metal isotope; and, since the equations are linear, the system can easily be solved by standard techniques.20

5.6 Assumed Chemical Behavior of Fission Products

The MATADOR code treats the chemical processing of the fuel salt by combining the fission products into groups of elements of similar chemical behavior. Each group of elements is assumed to be processed on a characteristic cycle, and individual elements are assigned a removal efficiency. Thus, with this procedure, the removal time for each element is equal to the cycle time for its characteristic group divided by its removal efficiency. The principal groups of chemical elements and their processing cycle times are given in Table 2. The efficiency for each element except europium (efficiency, 0.222) is, at present, equal to 1.0.

---

## Page 55

Table 2. Chemical Groups and Process Cycle Times in Reference MSBR

<table>
  <tr>
    <th>Chemical Groups</th>
    <th>Principal Elements</th>
    <th>Processing Cycle Time</th>
  </tr>
  <tr>
    <td>Noble gases</td>
    <td>Kr, Xe</td>
    <td>50 sec</td>
  </tr>
  <tr>
    <td>Noble metals</td>
    <td>As, Se, Nb, Mo, Tc, Ru, Rh, Pd, Ag, Te</td>
    <td>50 sec</td>
  </tr>
  <tr>
    <td>Seminoble metals</td>
    <td>Zn, Ga, Ge, Zr, Cd, In, Sn, Sb</td>
    <td>200 days</td>
  </tr>
  <tr>
    <td>Rare earths</td>
    <td>Y, La, Ce, Pr, Nd, Pm, Sm, Eu, Gd, Tb, Dy, Ho, Er</td>
    <td>50 days</td>
  </tr>
  <tr>
    <td>Halogens</td>
    <td>Br, I</td>
    <td>50 days</td>
  </tr>
  <tr>
    <td>Active metals</td>
    <td>Rb, Sr, Cs, Ba</td>
    <td>3000 days</td>
  </tr>
</table>

5.7 Material Balance Calculations for a 1000-Mw (electrical) Single-Fluid MSBR

The MATADOR code has been used to compute inventories and heat-generation rates in the fuel stream of a 1000-Mw (electrical) single-fluid MSBR [which is equivalent to a 2250-Mw (thermal) single-fluid MSBR]. The reactor is fueled with 1461 ft\(^3\) of salt having the nominal composition 71.7--16.0--12.0--0.3 mole % LiF-BeF\(_2\)-ThF\(_4\)-UF\(_4\). Protactinium is removed from the system on a 3-day cycle, and fuel salt is discarded on a 3000-day cycle. The fission products are removed as described in Sect. 4.4.6. Typical MATADOR output is given in Appendix B. Table B-1 includes pertinent input data (such as reactor power, thermal neutron flux, spectral indexes and parameters for diffusion of noble gases to the graphite) for the calculation. Removal times for the chemical elements are given in Table B-2. Table B-3 gives the molar density, mole fraction, neutron absorptions, activity, specific heat-generation rate, specific gamma power, and molar processing rate for each isotope in the fuel salt. This table concludes with summaries of the specific heat-generation rates, neutron absorption rates, and chemical processing rates for the elements. Table B-4 lists: (1) the 25 most important

---

## Page 56

fission products and heat sources in the fuel salt, (2) the most concentrated isotopes in each of the streams of fission products leaving the primary salt circuit, and (3) the most important heat sources in each of the fission-product streams. Table B-5 gives the flow rates and heat-generation rates of each of the fission-product streams. Table B-6 includes a material balance for thorium consumption in the reactor.

---

## Page 57

6. REFERENCES

1. M. E. Whatley et al., Unit Operations Section Quarterly Progress Report, July-September 1968, ORNL-4366.

2. L. E. McNeese and M. E. Whatley, MSR Program Semiann. Progr. Rept. Feb. 29, 1968, ORNL-4254, p. 248.

3. J. C. Hesson, H. E. Hootman, and L. Burris, Jr., Electrochem. Technol. 3, 204 (1965).

4. J. W. Cooke, ORNL-TM-2316, p. 14.

5. L. E. McNeese, MSR Program Semiann. Progr. Rept. Feb. 28, 1969, ORNL-4396, p. 273.

6. J. A. Lane, H. G. MacPherson, and F. Maslan, Fluid Fueled Reactors, p. 275, Addison-Wesley Publishing Co., Inc., Reading, Mass., 1958.

7. J. Brynner, Progr. Rept. Nucl. Engr. Dept., May 1-Sept. 30, 1957, BNL-477.

8. A. S. Foust et al., Principles of Unit Operations, p. 450, Wiley, New York, 1964.

9. Ibid, p. 451.

10. W. L. McCabe and J. C. Smith, Unit Operations of Chemical Engineering, p. 815, McGraw-Hill, New York, 1956.

11. C. S. Grove, Jr., et al., "Crystallization from Solution," p. 22 in Advances in Chemical Engineering, vol. 3, ed. by T. B. Drew et al., Academic, New York, 1962.

12. J. S. Watson, L. E. McNeese, and W. L. Carter, MSR Program Semiann. Progr. Rept. Aug. 31, 1967, ORNL-4191.

13. C. M. Lederer, J. M. Hollander, and I. Perlman, Table of Isotopes, 6th ed., Wiley, New York, 1967.

14. B. E. Prince, MSR Program Semiann. Progr. Rept. Feb. 28, 1967, ORNL-4119, pp. 79-83.

15. B. E. Prince, MSR Program Semiann. Progr. Rept. Aug. 31, 1967, ORNL-4191, pp. 50-58.

16. J. R. Stehn et al., Neutron Cross Sections, BNL-325, suppl. 2, 2d ed. (1964), pp. 1-111.

17. M. K. Drake, Nucleonics 24, 108 (1966).

---

## Page 58

18. S. Katcoff, Nucleonics 18, 163 (1960).

19. E. D. Arnold, Handbook of Shielding Requirements, ORNL-3576 (1964), p. 21 ff.

20. L. Lapidus, Digital Computation for Chemical Engineers, McGraw-Hill, New York, 1967.

21. R. W. Stoughton and J. Halperin, Nucl. Sci. Eng. 6, 100-118 (1959).

22. O. L. Smith, W. R. Cobb, and H. T. Kerr, MSR Program Semiann. Progr. Rept. Aug. 31, 1968, ORNL-4344, p. 68.

23. R. J. Kedl and A. Houtzeel, Development of a Model for Computing 135Xe Migration in the MSRE, ORNL-4069 (1967).

24. R. J. Kedl, MSR Program Semiann. Progr. Rept. Aug. 31, 1968, ORNL-4344, pp. 72-75.

---

## Page 59

APPENDIX A.  LIBRARY OF NUCLEAR DATA FOR MSBR APPLICATIONS

---

## Page 60

NUCLEAR TRANSMUTATION DATA

NUCL = NUCLEIDE = 10000 + ATOMIC NO + 10 * MASS NO + ISOMERIC STATE (0 OR 1)
OLAM = DECAY CONSTANT (1/SEC).
F8, FP, FA, FT = FRACTIONAL DECAY BY BETA, POSITRON (OR ELECTRON CAPTURE), ALPHA, INTERNAL TRANSITION. FB = 1 - FP - FA - FT
F81, F81, F811, F81N1 = FRACTION OF BETA, POSITRON, N-CAVMA, N-2N TRANSITIONS TO EXCITED STATE OF PRODUCT NUCLEIDE
SIGTH, SIGN, SIGF, SIGNA, SIGNP = THERMAL CROSS SECTIONS (BARNs) FOR ABSORPTION, N-GAMMA, FISSION, N-ALPHA, N-PROTON.
SIGA = SIGTH * (1 - FNA - FNP). SIGA = SIGTH * FNA. SIGA = SIGTH * FNP. FNA, FNP = FRACTION THERMAL N-ALPHA, N-PROTON.
RITH, RING, RIF, RINA, RINP = RESONANCE INTEGRAL FOR ABSORPTION, N-GAMMA, FISSION, N-ALPHA, N-PROTON.
RING = RITH * (1 - FNA - FNP). RINA = RITH * FINA. RINP = RITH * FINP. FINA, FINP = FRACTION RESONANCE N-ALPHA, N-PROTON.
SIGMEV, SIGF, SIGZN, SIGNAF, SIGNPF = FAST CROSS SECTIONS (BARNs) FOR ABSORPTION, FISSION, N-2N, N-ALPHA, N-PROTON.
SIGZN = SIGMEV * (1 - FENA - FFNP). SIGNAF = SIGMEV * FENA. SIGNPF = SIGMEV * FFNP. FFNA, FFNP = FRACTION FAST N-ALPHA, N-P.
Y23, Y25, Y02, Y28, Y49 = FISSION YIELD (PERCENT) FROM 233-U, 235-U, 232-Th, 238-U, 239-Pu.
Q = HEAT PER DISINTEGRATION. FG = FRACTION OF HEAT IN GAMMAS OF ENERGY GREATER THAN 0.2 MEV.

EFFECTIVE CROSS SECTIONS FOR A VOLUME AVERAGED THERMAL (LT 0.876 EV) FLUX ARE AS FOLLOWS.

N-GAMMA = SIGNS * THERM + RING * RES.
FISSION = SIGF * THERM + RIF * RES + SIGFF * FAST.
N-2N = SIGZN * FAST.
N-ALPHA = SIGNA * THERM + RINA * RES + SIGNAF * FAST.
N-PROTON = SIGNP * THERM + RINP * RES + SIGNPF * FAST.

THERM = 1/V CORRECTION FOR THERMAL SPECTRUM AND TEMPERATURE.
RES = RATIO OF RESONANCE FLUX PER LETHARGY UNIT TO THERMAL FLUX.
FAST = RATIO OF FAST (GT 1.0 MEV) TO THERMAL FLUX.

FLUX = 1.50E 13, THERM = 0.4360, RES = 0.0805, FAST = 0.0780 FOR 235-U FUELED MSRE AT 7.5 MW(TH)
FLUX = 2.70E 13, THERM = 0.4660, RES = 0.1100, FAST = 0.043 FOR 233-U FUELED MSRE AT 7.5 MW(TH)
FLUX = 3.70E 14, THERM = 0.3791, RES = 0.1027, FAST = 0.05 FOR TWC REGION MSBR AT 556 MW(TH)
FLUX = 4.00E 14, THERM = 0.3791, RES = 0.1027, FAST = 0.05 FOR ONE REGION MSBR AT 4444 MW(TH)
FLUX = 2.31E 14, THERM = 0.306, RES = 0.0693, FAST = 0.05 FOR SINGLE FLUID MSBR AT 2250 MW(TH), CASE HK=G-30

REFERENCES

HALF LIVES, DECAY SCHEMES, AND THERMAL POWER
C M LEDEPER, J M HOLLANDER, AND I PERLMAN *TABLE OF ISOTYPES - SIXTH EDITION* JOHN WILEY AND SONS, INC (1967)
B S DZHELEPOV AND L K PEKER *DECAY SCHEMES OF RADIOACTIVE NUCLEI* PERGAMON PRESS (1961)
D T GOLDMAN AND JAMES R ROSER *CHART OF THE NUCLEI* NINTH EDITION GENERAL ELECTRIC CO (JULY 1966)
E D ARNOLD *PROGRAM SPECTRA* APPENDIX A OF CRNL-3576 (APRIL 1964)

CROSS SECTIONS AND FLUX SPECTRA
B E PRINCE *NEUTRON REACTION RATES IN THE MSRE SPECTRUM* ORNL-4119, PP 79-83 (JULY 1967)
B E PRINCE *NEUTRON ENERGY SPECTRA IN MSRE AND MSBR* ORNL-4191, PP 50-58 (DEC 1967)
M D GOLDBERG ET AL *NEUTRON CROSS SECTIONS* ERL-325, SECURE ED, SUPP NO 2 (MAY 1964 - AUG 1966 ALSO EARLIER EDITIONS
H T KERR, UNPUBLISHED ERC COMPILATION (FEB 1968)
M K WAKA *A COMPILATION OF RESONANCE INTEGRALS* NUCLEONICS, VOL 24, NO 8, PP 108-111 (AUG 1966)
BNWL INVESTIGATION OF 232N CROSS SECTIONS* BNWC-98, PP 44-68 (JUNE 1965)
H ALTER AND C F WEBER *PRODUCTION OF H AND HE IN METALS DURING REACTOR IRRADIATION* J NUCL MATELS, VOL 16, PP 68-73 (1965)
L L BENNETT *RECOMMENDED FISSION PRODUCT CHAINS FOR USE IN REACTOR EVALUATION STUDIES* CRNL-TM-1658 (SEPT 1965)

FISSION PRODUCT YIELDS
S KATCOFF *FISSION PRODUCT YIELDS FROM NEUTRON INDUCED FISSION* NUCLEONICS, VOL 18, NO 11, (NOV 1960)
J H GOODE *HOT CELL EVALUATION OF THE RELEASE OF TRITIUM AND 85-KR DURING PROCESSING OF UO2-THO2 FUELS* ORNL-3956 (JUNE 1966)

---

## Page 61

LIGHT ELEMENTS, MATERIALS OF CONSTRUCTION, AND ACTIVATION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAW</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FP1</th>
    <th>FT</th>
    <th>FA</th>
    <th>SIGTH</th>
    <th>FNG1</th>
    <th>FNA</th>
    <th>FNP</th>
    <th>RITH</th>
    <th>FINA</th>
    <th>FINP</th>
    <th>SIGMEV</th>
    <th>FN2N1</th>
    <th>FFNA</th>
    <th>FFNP</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>H</td><td>1</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.32E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.66E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>H</td><td>2</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>H</td><td>3</td><td>1.79E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>H</td><td>4</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>HE</td><td>3</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.38E-03</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>HE</td><td>4</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>HE</td><td>5</td><td>8.56E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>HE</td><td>6</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.50E-02</td><td>0.0</td><td>1.000</td><td>0.0</td><td>2.75E-02</td><td>1.000</td><td>0.0</td><td>5.15E-01</td><td>0.0</td><td>0.992</td><td>0.006</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>LI</td><td>1</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.70E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.00E-03</td><td>0.0</td><td>0.0</td><td>2.58E-03</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>LI</td><td>2</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>LI</td><td>3</td><td>8.25E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BE</td><td>8</td><td>6.93E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.095</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BE</td><td>9</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.50E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.60E-02</td><td>0.0</td><td>0.0</td><td>5.10E-01</td><td>0.0</td><td>0.287</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BE</td><td>10</td><td>8.79E-15</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BE</td><td>11</td><td>5.10E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BE</td><td>12</td><td>3.47E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BE</td><td>13</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BE</td><td>14</td><td>3.83E-12</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.050</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N</td><td>13</td><td>1.16E-02</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.490</td><td>0.68</td><td>0.0</td></tr>
  <tr><td>N</td><td>14</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.88E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N</td><td>15</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N</td><td>16</td><td>9.76E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.520</td><td>0.66</td><td>0.0</td></tr>
  <tr><td>N</td><td>17</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.78E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.55E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N</td><td>18</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.35E-01</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N</td><td>19</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N</td><td>20</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.80E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.50E-02</td><td>0.0</td><td>0.0</td><td>1.87E-02</td><td>0.0</td><td>0.916</td><td>0.084</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NE</td><td>20</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NE</td><td>21</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.24E-01</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NE</td><td>22</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.60E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NE</td><td>23</td><td>1.84E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NA</td><td>23</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.34E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.15E-01</td><td>0.0</td><td>0.0</td><td>1.25E-03</td><td>0.0</td><td>0.512</td><td>0.488</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NA</td><td>24</td><td>1.28E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NA</td><td>25</td><td>1.15E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>MG</td><td>26</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>MG</td><td>27</td><td>1.22E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AL</td><td>27</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.35E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.79E-01</td><td>0.0</td><td>0.0</td><td>3.29E-03</td><td>0.0</td><td>0.059</td><td>0.941</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AL</td><td>28</td><td>5.00E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AL</td><td>29</td><td>1.75E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SI</td><td>28</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.00E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SI</td><td>29</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.80E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SI</td><td>30</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SI</td><td>31</td><td>7.35E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SI</td><td>32</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SI</td><td>33</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.92F-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SI</td><td>34</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.70E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
</table>

---

## Page 62

LIGHT ELEMENTS, MATERIALS OF CONSTRUCTION, AND ACTIVATION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FP1</th>
    <th>FP2</th>
    <th>FP1</th>
    <th>FT</th>
    <th>FA</th>
    <th>SIGHT</th>
    <th>FNGL</th>
    <th>FN1</th>
    <th>FN2</th>
    <th>RITH</th>
    <th>FINA</th>
    <th>FINP</th>
    <th>SIGMEV</th>
    <th>FN2N1</th>
    <th>FN2N1</th>
    <th>FFNA</th>
    <th>FFNP</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>S 35</td><td>0.12E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>S 36</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.40E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>S 37</td><td>2.28E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.560</td><td>0.78</td></tr>
  <tr><td>Cl 35</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.44E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Cl 36</td><td>7.09E-14</td><td>0.0</td><td>0.019</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Cl 37</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.33E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Cl 38</td><td>3.10E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ar 36</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ar 37</td><td>2.29E-07</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ar 38</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ar 39</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ar 40</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.30E-01</td><td>0.0</td><td>1.000</td><td>0.0</td><td>4.20E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ar 41</td><td>1.05E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.590</td><td>0.20</td></tr>
  <tr><td>K 39</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.20E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>K 40</td><td>1.65E-17</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.40E-01</td><td>0.0</td><td>0.0</td><td>0.054</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>K 41</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>K 42</td><td>1.55E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>K 43</td><td>8.60E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>K 44</td><td>5.25E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 40</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 41</td><td>2.15E-13</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 42</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 43</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 44</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 45</td><td>4.86E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 46</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 47</td><td>1.77E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 48</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ca 49</td><td>1.51E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Sc 45</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.50E Cl</td><td>0.0</td><td>0.0</td><td>1.02E 01</td><td>0.0</td><td>1.02E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Sc 46</td><td>9.56E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Sc 47</td><td>2.26E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Sc 48</td><td>4.38E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Sc 49</td><td>2.01E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Sc 50</td><td>6.72E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ti 46</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ti 47</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.70E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ti 48</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ti 49</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ti 50</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.40E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ti 51</td><td>1.99E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>V 49</td><td>2.43E-08</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>V 50</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.90E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0

---

## Page 63

LIGHT ELEMENTS, MATERIALS OF CONSTRUCTION, AND ACTIVATION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FP1</th>
    <th>FT</th>
    <th>FA</th>
    <th>SIGTH</th>
    <th>FNGL</th>
    <th>FNA</th>
    <th>FNP</th>
    <th>RITH</th>
    <th>FINA</th>
    <th>FINP</th>
    <th>SIGMEV</th>
    <th>FN2N1</th>
    <th>FFNA</th>
    <th>FFNP</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>MN 56</td><td>7.46E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.700</td><td>0.67</td></tr>
  <tr><td>MN 57</td><td>6.80E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.530</td><td>0.46</td></tr>
  <tr><td>MN 59</td><td>1.05E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.820</td><td>0.44</td></tr>
  <tr><td>FE 54</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.90E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.95E-02</td><td>0.0</td><td>0.035</td><td>0.65</td><td>0.0</td></tr>
  <tr><td>FE 55</td><td>9.05E-09</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>FE 56</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.80E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.22E-03</td><td>0.0</td><td>0.286</td><td>0.714</td><td>0.0</td></tr>
  <tr><td>FE 57</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.50E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.90E-03</td><td>0.0</td><td>0.897</td><td>1.030</td><td>0.0</td></tr>
  <tr><td>FE 58</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.20E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.15E 00</td><td>0.0</td><td>0.0</td><td>5.00E-06</td><td>0.0</td><td>0.500</td><td>0.500</td><td>0.0</td></tr>
  <tr><td>FE 59</td><td>1.78E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.306</td><td>0.91</td></tr>
  <tr><td>CO 58M</td><td>2.14E-05</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>1.40E 05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.025</td><td>0.0</td></tr>
  <tr><td>CO 58</td><td>1.13E-07</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>2.50E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.160</td><td>0.58</td></tr>
  <tr><td>CO 59</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.72E 01</td><td>0.540</td><td>0.0</td><td>7.50E 01</td><td>0.400</td><td>1.96E-01</td><td>0.0</td><td>0.352</td><td>0.459</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CO 60M</td><td>1.10E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.997</td><td>1.00E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.063</td><td>0.06</td></tr>
  <tr><td>CO 60</td><td>4.21E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.630</td><td>0.95</td></tr>
  <tr><td>CO 61</td><td>1.17E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.556</td><td>0.0</td></tr>
  <tr><td>CO 62</td><td>2.31E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.850</td><td>0.74</td></tr>
  <tr><td>Ni 58</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ni 59</td><td>2.75E-13</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.002</td><td>0.998</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ni 60</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.60E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.55E-04</td><td>0.0</td><td>0.286</td><td>0.714</td><td>0.0</td></tr>
  <tr><td>Ni 61</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E-03</td><td>0.0</td><td>0.685</td><td>0.315</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ni 62</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.18E-04</td><td>0.0</td><td>0.394</td><td>0.606</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ni 63</td><td>2.30E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.027</td><td>0.0</td></tr>
  <tr><td>Ni 64</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.210</td><td>0.45</td></tr>
  <tr><td>Ni 65</td><td>7.52E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.330</td><td>0.44</td></tr>
  <tr><td>Cu 63</td><td>1.18E-03</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.030</td><td>0.19</td></tr>
  <tr><td>Cu 64</td><td>2.00E-05</td><td>0.620</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.160</td><td>0.08</td></tr>
  <tr><td>Cu 65</td><td>2.27E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.30E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.160</td><td>0.08</td></tr>
  <tr><td>Cu 66</td><td>7.90E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Nb 93M</td><td>1.67E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.030</td><td>0.0</td></tr>
  <tr><td>Nb 93</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.970</td><td>0.80</td></tr>
  <tr><td>Nb 94</td><td>1.10E-15</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.809</td><td>0.94</td></tr>
  <tr><td>Nb 95</td><td>2.29E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.610</td><td>0.90</td></tr>
  <tr><td>Nb 96</td><td>8.37E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.160</td><td>0.56</td></tr>
  <tr><td>Nb 97</td><td>1.60E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td></tr>
  <tr><td>Nb 98</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E-01</td><td>0.020</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.90E-03</td><td>0.0</td><td>1.000</td><td>0.0</td></tr>
  <tr><td>Nb 99</td><td>1.44E-12</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td></tr>
  <tr><td>Nb 93M</td><td>2.19E-05</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td></tr>
  <tr><td>Nb 94</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.45E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.01E 02</td><td>0.0</td><td>3.90E-05</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Nb 95</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.70E-05</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Nb 96</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.70E 00</td><td>0.0</td><td>3.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Nb 97</td><td>2.87E-06</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.758</td><td>0.29</td></tr>
  <tr><td>Mo 90</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.15E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Mo 91</td><td>7.91E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.950</td><td>0.58</td></tr>
  <tr><td>Mo 92</td><td>3.21E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.143</td><td>0.0</td></tr>
  <tr><td>Mo 93</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.290</td><td>0.0</td></tr>
  <tr><td>Mo 94</td><td>8.25E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Ru101</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.90E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>W180</td><td>

---

## Page 64

LIGHT ELEMENTS, MATERIALS OF CONSTRUCTION, AND ACTIVATION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>OLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FPI</th>
    <th>FT</th>
    <th>FA</th>
    <th>SIGTH</th>
    <th>FNG1</th>
    <th>FNA</th>
    <th>FNP</th>
    <th>RITH</th>
    <th>FINA</th>
    <th>FINP</th>
    <th>SIGMEV</th>
    <th>FNZN1</th>
    <th>FFNA</th>
    <th>FFNP</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr>
    <td>W183</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.02E 01</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>W184</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.80E 00</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>W185M</td>
    <td>7.22E-03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.000</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>W185</td>
    <td>1.07E-07</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>W186</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>3.80E 01</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>4.80E 02</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>W187</td>
    <td>8.05F-06</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>PB206</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>PB208</td>
    <td>9.23E-05</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>B1208</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>B1209</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>3.40E-02</td>
    <td>0.559</td>
    <td>0.0</td>
    <td>7.50E-02</td>
    <td>0.0</td>
    <td>1.90E-03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.003</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>B1210M</td>
    <td>8.45F-15</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.996</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>B1210</td>
    <td>1.60E-06</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>P0210</td>
    <td>5.80E-08</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.000</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>5.408</td>
    <td>0.0</td>
  </tr>
</table>

---

## Page 65

ACTINIDES

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FP1</th>
    <th>FT</th>
    <th>FA</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>FNG1</th>
    <th>SIGF</th>
    <th>RIF</th>
    <th>SIGFF</th>
    <th>SIGN2N</th>
    <th>FN2NL</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>HE 4</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TL208</td><td>3.73E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.300</td><td>0.82</td></tr>
  <tr><td>PB208</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BI212</td><td>1.81E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BI212</td><td>1.91E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PO212</td><td>6.93E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PO212</td><td>4.60E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RA224</td><td>2.04E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RA224</td><td>2.20E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>1.20E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TH228</td><td>1.15E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>1.20E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TH228</td><td>3.01E-12</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>3.20E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.100</td><td>0.0</td></tr>
  <tr><td>TH228</td><td>2.75E-13</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>2.30E 01</td><td>1.00E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.767</td><td>0.0</td></tr>
  <tr><td>TH231</td><td>7.52E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TH232</td><td>1.56E-18</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>7.00E 00</td><td>3.61E 01</td><td>0.0</td><td>0.0</td><td>1.15E-01</td><td>1.59E-02</td><td>0.0</td><td>4.080</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TH233</td><td>5.23E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E 03</td><td>3.85E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PA230</td><td>4.53E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.360</td><td>0.02</td></tr>
  <tr><td>PA232</td><td>6.17E-15</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>2.00E 02</td><td>4.80E 02</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PA232</td><td>2.08E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PA233</td><td>2.63E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.44E 02</td><td>7.42E 02</td><td>5.12E 00</td><td>0.0</td><td>1.49E 00</td><td>7.05E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PA234M</td><td>9.87E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PA234M</td><td>2.45E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>U232</td><td>3.05E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>7.80E 01</td><td>2.20E 02</td><td>0.0</td><td>7.70E 01</td><td>3.20E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.414</td><td>0.0</td></tr>
  <tr><td>U233</td><td>1.36E-13</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>6.01E 01</td><td>9.40E 01</td><td>0.0</td><td>5.77E 02</td><td>7.25E 02</td><td>0.0</td><td>7.00E-03</td><td>0.0</td><td>4.909</td><td>0.0</td></tr>
  <tr><td>U234</td><td>8.99E-14</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>8.29E 01</td><td>5.70E 02</td><td>0.0</td><td>2.35E 00</td><td>5.20E-03</td><td>0.0</td><td>4.856</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>U235</td><td>3.09E-19</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>9.52E 01</td><td>1.78E 02</td><td>0.0</td><td>5.10E 02</td><td>3.40E 02</td><td>0.0</td><td>8.34E-03</td><td>0.0</td><td>4.680</td><td>0.0</td></tr>
  <tr><td>U236</td><td>9.19E-16</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>5.55E 00</td><td>3.06E 02</td><td>0.0</td><td>0.0</td><td>9.27E-01</td><td>7.00E-03</td><td>0.0</td><td>4.573</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>U237</td><td>1.15E-17</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>U238</td><td>4.75E-18</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>U239</td><td>4.92E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NP236</td><td>8.75E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NP237</td><td>1.03E-14</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.14E 02</td><td>8.54E 02</td><td>0.0</td><td>3.70E-02</td><td>0.0</td><td>0.0</td><td>9.80E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NP238</td><td>3.82E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NP239</td><td>3.41E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PU236</td><td>7.11E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>1.70E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.870</td><td>0.0</td></tr>
  <tr><td>PU238</td><td>2.47E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>5.00E 02</td><td>1.50E 02</td><td>0.0</td><td>1.75E 01</td><td>2.50E 01</td><td>0.0</td><td>8.30E-04</td><td>0.0</td><td>5.587</td><td>0.0</td></tr>
  <tr><td>PU239</td><td>9.00E-13</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>1.02E 02</td><td>1.10E 03</td><td>0.0</td><td>1.71E 03</td><td>1.49E 03</td><td>0.0</td><td>1.60E-03</td><td>0.0</td><td>5.253</td><td>0.0</td></tr>
  <tr><td>PU241</td><td>3.25E-15</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>3.52E 02</td><td>8.75E 02</td><td>0.0</td><td>0.0</td><td>2.23E 00</td><td>1.10E-03</td><td>0.0</td><td>5.050</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PU241</td><td>5.80E-14</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>2.00E 01</td><td>1.28E 03</td><td>0.0</td><td>1.48E 03</td><td>8.00E 02</td><td>0.0</td><td>2.00E-03</td><td>0.0</td><td>4.980</td><td>0.0</td></tr>
  <tr><td>PU243</td><td>3.87E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AM241</td><td>4.80E-11</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>1.66E 03</td><td>9.00E 02</td><td>0.162</td><td>3.13E 00</td><td>0.0</td><td>1.50E-04</td><td>0.0</td><td>5.600</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AM242</td><td>1.45E-10</td><td>0.0</td><td>0.0</td><td>1.000</td><td>2.00E 03</td><td>0.0</td><td>0.0</td><td>6.00E 03</td><td>0.0</td><td>5.60E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AM242</td><td>1.20E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.90E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AM243</td><td>2.87E-12</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>1.80E 02</td><td>2.20E 03</td><td>0.943</td><td>4.50E-01</td><td>1.50E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.009</td><td>0.0</td></tr>
  <tr><td>AM244</td><td>4.44E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AM244</td><td>1.91E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.30E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.130</td><td>0.88</td></tr>
  <tr><td>CM244</td><td>4.22E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>3.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CM244</td><td>6.06E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>2.50E 02</td><td>0.0</td><td>5.90E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.151</td><td>0.0</td></tr>
  <tr><td>CM244</td><td>1.21E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>1.00E 01</td><td>6.50E 02</td><td>2.70E 00</td><td>7.20E 01</td><td>0.0</td><td>0.0</td><td>5.860</td><td>0.0</td><td>0.0</td></tr>
</table>

---

## Page 66

FISSION PRODUCTS

<table>
  <tr>
    <th>NUC</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FPI</th>
    <th>FT</th>
    <th>SIGN</th>
    <th>RING</th>
    <th>ENG1</th>
    <th>Y25</th>
    <th>Y25</th>
    <th>Y25</th>
    <th>Y28</th>
    <th>Y49</th>
    <th>2</th>
    <th>FG</th>
  </tr>
  <tr><td>H 3</td><td>1.79E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E-02</td><td>1.30E-02</td><td>8.00E-03</td><td>2.00E-02</td><td>2.50E-02</td><td>0.00</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>ZN 72</td><td>4.14E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E-04</td><td>1.60E-05</td><td>3.30E-04</td><td>1.00E-04</td><td>1.20E-04</td><td>0.246</td><td>0.084</td><td>0.0</td></tr>
  <tr><td>GA 72</td><td>1.37E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.460</td><td>0.660</td><td>0.0</td></tr>
  <tr><td>GE 72</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GA 73</td><td>3.93E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-04</td><td>1.10E-04</td><td>4.50E-04</td><td>2.00E-04</td><td>2.00E-04</td><td>0.673</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GE 73</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GA 74</td><td>1.46E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-03</td><td>5.50E-04</td><td>2.00E-04</td><td>1.00E-04</td><td>4.030</td><td>0.720</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GE 74</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GA 75</td><td>5.18E-03</td><td>0.960</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E-03</td><td>8.00E-04</td><td>5.00E-03</td><td>1.00E-03</td><td>5.00E-04</td><td>2.030</td><td>0.285</td><td>0.0</td></tr>
  <tr><td>GE 75</td><td>1.44E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.140</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GE 75M</td><td>1.44E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.464</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GE 75</td><td>1.41E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-03</td><td>2.50E-03</td><td>1.30E-02</td><td>2.00E-03</td><td>3.00E-03</td><td>3.280</td><td>0.170</td><td>0.0</td></tr>
  <tr><td>AS 75</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.10E 00</td><td>3.61E 01</td><td>1.50E-05</td><td>4.00E-06</td><td>2.50E-05</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GA 76</td><td>2.17E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-03</td><td>2.50E-03</td><td>1.30E-02</td><td>2.00E-03</td><td>3.00E-03</td><td>3.280</td><td>0.170</td><td>0.0</td></tr>
  <tr><td>GE 76</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.60E-01</td><td>1.50E-01</td><td>1.00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AS 76</td><td>7.27E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 76</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.50E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.370</td><td>0.160</td></tr>
  <tr><td>GE 77</td><td>1.28E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GE 77</td><td>7.08E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 77</td><td>4.76E-06</td><td>0.03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.235</td><td>0.021</td></tr>
  <tr><td>SE 77</td><td>3.96E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GE 78</td><td>1.31E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AS 78M</td><td>1.93E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AS 78</td><td>1.27E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 78</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.30E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AS 79</td><td>1.28E-03</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 79M</td><td>2.96E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 79</td><td>3.95E-13</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.096</td><td>0.0</td></tr>
  <tr><td>BR 79</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.09E 01</td><td>1.55E 02</td><td>0.248</td><td>2.00E-04</td><td>5.00E-06</td><td>3.00E-05</td><td>3.00E-06</td><td>4.00E-06</td></tr>
  <tr><td>AS 80</td><td>4.53E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 80</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.10E-01</td><td>6.3CE-01</td><td>0.130</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 80M</td><td>4.40E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 80</td><td>6.56E-04</td><td>0.0</td><td>0.380</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 80</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.40E 01</td><td>9.7CE 02</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AS 81</td><td>2.10E-02</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 81M</td><td>2.03E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 81</td><td>6.21E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 81</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 81M</td><td>5.33E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 81</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 82</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 82M</td><td>1.89E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 82</td><td>5.45E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 83M</td><td>9.90E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 83</td><td>4.62E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 83M</td><td>1.99E-05</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 83</td><td>1.04E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.05E 02</td><td>1.89E 02</td><td>0.300</td><td>3.40E-02</td><td>9.00E-02</td><td>1.50E-01</td><td>2.06E-01</td><td>0.0</td></tr>
  <tr><td>BR 84</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 84</td><td>3.50E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 84M</td><td>1.93E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 84</td><td>3.63E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 84</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.45E-01</td><td>4.7CE 00</td><td>0.710</td><td>1.19E 01</td><td>6.10E-02</td><td>2.20E-01</td><td>5.20E-02</td><td>2.90E-02</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SE 85</td><td>1.78E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.15E 00</td><td>1.10E 00</td><td>3.70E 00</td><td>4.27E-01</td><td>4.56E-01</td><td>3.200</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 85</td><td>3.85E-02</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.050</td><td>0.0</td><td>0.0</td></tr>
</table>

---

## Page 67

FISSION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>OLAM</th>
    <th>FR1</th>
    <th>FP</th>
    <th>FP1</th>
    <th>FT</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>FG1</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y22</th>
    <th>Y28</th>
    <th>Y49</th>
    <th>FG</th>
  </tr>
  <tr><td>KR 85M</td><td>4.39E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.80E-01</td><td>1.43E-01</td><td>7.50E-02</td><td>2.20E-01</td><td>5.90E-02</td><td>0.407</td><td>0.172</td></tr>
  <tr><td>KR 85</td><td>2.04E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.00E 01</td><td>1.45E 01</td><td>0.0</td><td>1.10E-01</td><td>5.70E-02</td><td>3.00E-02</td><td>8.90E-02</td><td>2.40E-02</td><td>0.271</td><td>0.008</td></tr>
  <tr><td>RB 85</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.10E-01</td><td>6.70E-01</td><td>0.080</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 86</td><td>1.28E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.27E 00</td><td>2.02E 00</td><td>6.40E 00</td><td>1.38E 00</td><td>7.60E-01</td><td>3.230</td><td>0.0</td></tr>
  <tr><td>KR 86</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-02</td><td>5.60E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RB 86M</td><td>1.11E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.30E-04</td><td>2.90E-05</td><td>8.60E-05</td><td>2.40E-06</td><td>2.30E-05</td><td>0.560</td><td>1.000</td></tr>
  <tr><td>RB 86</td><td>4.30E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.794</td><td>0.116</td></tr>
  <tr><td>SR 86</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.00E-01</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 87</td><td>1.26E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.56E 00</td><td>2.49E 00</td><td>6.50E 00</td><td>1.80E 00</td><td>9.20E-01</td><td>5.650</td><td>0.670</td></tr>
  <tr><td>KR 87</td><td>1.52E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.430</td><td>0.440</td></tr>
  <tr><td>SR 87</td><td>4.18E-19</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.20E-01</td><td>1.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.110</td><td>0.0</td></tr>
  <tr><td>SR 87M</td><td>2.00E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.093</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.388</td><td>0.000</td></tr>
  <tr><td>SR 87</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 88</td><td>4.33E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.37E 00</td><td>3.57E 00</td><td>6.70E 00</td><td>2.50E 00</td><td>1.42E 00</td><td>4.050</td><td>0.0</td></tr>
  <tr><td>KR 88</td><td>6.88E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.030</td><td>0.830</td></tr>
  <tr><td>SR 88</td><td>6.49E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.690</td><td>0.210</td></tr>
  <tr><td>SR 88</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BR 89</td><td>1.54E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.42E 00</td><td>4.59E 00</td><td>6.42E 00</td><td>2.78E 00</td><td>1.64E 00</td><td>3.270</td><td>0.0</td></tr>
  <tr><td>KR 89</td><td>3.61E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.740</td><td>0.475</td></tr>
  <tr><td>BR 89</td><td>7.80E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.990</td><td>0.800</td></tr>
  <tr><td>SR 89</td><td>1.54E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-01</td><td>2.00E-01</td><td>0.001</td><td>2.40E-01</td><td>2.00E-01</td><td>1.20E-01</td><td>7.10E-02</td><td>0.607</td><td>0.0</td></tr>
  <tr><td>Y 89</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.28E 00</td><td>8.40E-01</td><td>0.001</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KP 90</td><td>2.10E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.55E 00</td><td>3.00E 00</td><td>5.90E 00</td><td>2.77E 00</td><td>1.98E 00</td><td>2.110</td><td>0.700</td></tr>
  <tr><td>SR 90</td><td>2.98E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.700</td><td>0.650</td></tr>
  <tr><td>SR 90</td><td>7.82E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>1.80E 00</td><td>0.0</td><td>7.80E-01</td><td>7.70E-01</td><td>4.10E-01</td><td>4.30E-01</td><td>2.36E-01</td><td>0.220</td><td>0.0</td></tr>
  <tr><td>Y 90</td><td>6.21E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.685</td><td>1.000</td></tr>
  <tr><td>Y 90</td><td>3.01E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.50E CC 1.40E 00</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.965</td><td>0.0</td></tr>
  <tr><td>ZF 90</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>4.00E-02</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 91</td><td>6.93E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.31E 00</td><td>3.45E 00</td><td>4.27E 00</td><td>2.38E 00</td><td>1.44E 00</td><td>1.570</td><td>0.0</td></tr>
  <tr><td>R 91</td><td>9.63E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.90E 00</td><td>1.98E 00</td><td>2.45E 00</td><td>1.34E 00</td><td>8.30E-01</td><td>2.950</td><td>0.305</td></tr>
  <tr><td>SR 91</td><td>1.99E-05</td><td>0.590</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.40E-01</td><td>3.80E-01</td><td>4.70E-01</td><td>2.60E-01</td><td>1.60E-01</td><td>1.740</td><td>0.620</td></tr>
  <tr><td>Y 91</td><td>2.31E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.551</td><td>1.000</td></tr>
  <tr><td>Y 91</td><td>1.26E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.07E 00</td><td>4.20E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.642</td><td>0.006</td></tr>
  <tr><td>ZR 91</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>8.99E 00</td><td>0.0</td><td>8.00E-01</td><td>3.00E-02</td><td>4.00E-02</td><td>4.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 92</td><td>3.12E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.65E 00</td><td>1.77E 00</td><td>2.23E 00</td><td>4.00E 00</td><td>9.73E-01</td><td>1.250</td><td>0.0</td></tr>
  <tr><td>SR 92</td><td>1.31E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.79E 00</td><td>3.43E 00</td><td>4.10E 00</td><td>2.56E 00</td><td>1.79E 00</td><td>3.490</td><td>0.0</td></tr>
  <tr><td>SR 92</td><td>7.10E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.00E-01</td><td>7.30E-01</td><td>8.70E-01</td><td>5.40E-01</td><td>3.80E-01</td><td>1.780</td><td>0.210</td></tr>
  <tr><td>Y 92</td><td>5.45E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>1.00E-01</td><td>1.00E-01</td><td>8.80E-02</td><td>7.00E-02</td><td>2.910</td><td>0.0</td></tr>
  <tr><td>Y 92</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.50E-01</td><td>5.50E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 93</td><td>3.47E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.20E-01</td><td>4.80E-01</td><td>5.30E-01</td><td>3.70E-01</td><td>3.00E-01</td><td>3.680</td><td>0.0</td></tr>
  <tr><td>RB 93</td><td>1.24E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.08E 00</td><td>5.62E 00</td><td>6.17E 00</td><td>4.35E 00</td><td>3.46E 00</td><td>2.750</td><td>0.0</td></tr>
  <tr><td>SR 93</td><td>1.44E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.220</td><td>0.620</td></tr>
  <tr><td>Y 93</td><td>1.49E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.380</td><td>0.200</td></tr>
  <tr><td>ZR 93</td><td>1.44E-14</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>2.00E 01</td><td>0.0</td><td>3.00E-01</td><td>1.00E-01</td><td>2.00E-01</td><td>2.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NR 93</td><td>1.52E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NR 93</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E 00</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>KR 94</td><td>4.95E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>1.00E-01</td><td>1.00E-01</td><td>8.80E-02</td><td>7.00E-02</td><td>2.910</td><td>0.0</td></tr>
  <tr><td>Y 94</td><td>2.39E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.51E 00</td><td>2.40E 00</td><td>2.62E 00</td><td>2.10E 00</td><td>1.68E 00</td><td>4.170</td><td>0.0</td></tr>
  <tr><td>Y 94</td><td>8.89E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.03E 00</td><td>2.90E 00</td><td>3.17E 00</td><td>2.54E 00</td><td>2.03E 00</td><td>2.250</td><td>0.630</td></tr>
  <tr><td>Y 94</td><td>5.69E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.720</td><td>0.340</td></tr>
  <tr><td>Y 94</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.50E-02</td><td>2.00E-01</td><td>0.0</td><td>1.04E 00</td><td>1.00E 00</td><td>1.09E 00</td><td>5.80E-01</td><td>7.00E-01</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Y 95</td><td>2.77E-01</td><td>0.0

---

## Page 68

FISSION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FP1</th>
    <th>FT</th>
    <th>SIGN</th>
    <th>RING</th>
    <th>FSGL</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y02</th>
    <th>Y28</th>
    <th>Y4?</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>N8 95M</td><td>2.14E-06</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.235</td><td>1.00</td></tr>
  <tr><td>N8 95</td><td>2.29E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E-00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.809</td><td>0.545</td></tr>
  <tr><td>M0 95</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.45E-01</td><td>1.01E-02</td><td>0.0</td><td>6.00E-02</td><td>7.00E-02</td><td>7.70E-02</td><td>7.70E-02</td><td>6.40E-02</td><td>5.4CE-02</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Y 96</td><td>5.02E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.500</td><td>5.58E-00</td><td>6.33E-00</td><td>6.60E-00</td><td>5.90E-00</td><td>5.17E-00</td><td>5.02C</td><td>0.700</td></tr>
  <tr><td>ZR 96</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.30E-02</td><td>7.00E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N8 96</td><td>8.37E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.50E-03</td><td>6.10E-04</td><td>7.00E-03</td><td>7.00E-03</td><td>3.60E-03</td><td>2.610</td><td>0.900</td></tr>
  <tr><td>MO 96</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.20E-00</td><td>2.60E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>Y 97</td><td>1.16E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.23E-00</td><td>5.90E-00</td><td>5.10E-00</td><td>5.85E-00</td><td>5.50E-00</td><td>2.250</td><td>0.0</td></tr>
  <tr><td>ZR 97</td><td>1.13E-05</td><td>0.90</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.855</td><td>0.881</td></tr>
  <tr><td>N8 97M</td><td>1.16E-02</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.741</td><td>1.000</td></tr>
  <tr><td>N8 97</td><td>1.60E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.480</td><td>0.580</td></tr>
  <tr><td>MO 97</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E-01</td><td>1.60E-01</td><td>0.0</td><td>1.40E-01</td><td>1.90E-01</td><td>1.50E-01</td><td>1.50E-01</td><td>1.50E-01</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>ZR 98</td><td>1.16E-02</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.95E-00</td><td>5.72E-00</td><td>3.50E-00</td><td>6.00E-00</td><td>5.49E-00</td><td>0.550</td><td>0.0</td></tr>
  <tr><td>N8 98M</td><td>5.78E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.040</td><td>0.0</td></tr>
  <tr><td>N8 98</td><td>2.27E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.500</td><td>2.00E-01</td><td>6.40E-02</td><td>1.00E-01</td><td>2.00E-01</td><td>2.00E-01</td><td>2.830</td><td>0.530</td></tr>
  <tr><td>MO 98</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E-01</td><td>6.70E-00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N8 99</td><td>4.81E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.80E-00</td><td>5.00E-00</td><td>2.70E-00</td><td>5.30E-00</td><td>6.10E-00</td><td>1.150</td><td>0.0</td></tr>
  <tr><td>MO 99</td><td>2.87E-06</td><td>0.870</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.758</td><td>0.290</td></tr>
  <tr><td>TC 95M</td><td>3.21E-05</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.143</td><td>0.0</td></tr>
  <tr><td>TC 95</td><td>1.04E-13</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.20E-01</td><td>9.20E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.114</td><td>0.0</td></tr>
  <tr><td>RU 99</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>N8100</td><td>3.55E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.41E-00</td><td>8.30E-00</td><td>1.00E-00</td><td>6.00E-00</td><td>1.00E-00</td><td>2.990</td><td>1.180</td></tr>
  <tr><td>MO100</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TC100</td><td>4.09E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.460</td><td>0.0</td></tr>
  <tr><td>RU100</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NB101</td><td>1.16E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.91E-00</td><td>5.00E-00</td><td>5.50E-01</td><td>6.50E-00</td><td>5.91E-00</td><td>1.150</td><td>0.0</td></tr>
  <tr><td>MO101</td><td>7.91E-34</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.070</td><td>0.800</td></tr>
  <tr><td>TC101</td><td>8.25E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.803</td><td>0.410</td></tr>
  <tr><td>RU101</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E-00</td><td>7.90E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>MO102</td><td>1.05E-03</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.22E-00</td><td>4.10E-00</td><td>2.20E-01</td><td>6.60E-00</td><td>5.99E-00</td><td>0.492</td><td>0.0</td></tr>
  <tr><td>TC102M</td><td>2.47E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.980</td><td>0.720</td></tr>
  <tr><td>TC102</td><td>1.05E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.920</td><td>0.0</td></tr>
  <tr><td>RU102</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>MO103</td><td>1.12E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E-00</td><td>3.00E-00</td><td>1.60E-01</td><td>6.60E-00</td><td>5.47E-00</td><td>1.200</td><td>0.0</td></tr>
  <tr><td>TC103</td><td>1.39E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.060</td><td>0.0</td></tr>
  <tr><td>RU103</td><td>2.03E-07</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.551</td><td>0.880</td></tr>
  <tr><td>RH103M</td><td>2.03E-04</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RH103</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E-02</td><td>1.06E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>MO104</td><td>8.89E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.40E-01</td><td>1.80E-00</td><td>9.00E-02</td><td>5.00E-00</td><td>5.93E-00</td><td>1.814</td><td>0.560</td></tr>
  <tr><td>TC104</td><td>6.42E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.520</td><td>0.770</td></tr>
  <tr><td>RU104</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RH104M</td><td>2.62E-03</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RU104</td><td>1.41E-02</td><td>0.005</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.007</td><td>0.012</td></tr>
  <tr><td>MO105</td><td>1.73E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TC105</td><td>8.66E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.390</td><td>0.0</td></tr>
  <tr><td>RU105</td><td>4.34E-05</td><td>1.000</td><td>0.0</td><td>0.0</td><td>2.00E-01</td><td>8.00E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.140</td><td>0.640</td></tr>
  <tr><td>RH105M</td><td>1.54E-02</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.129</td><td>0.0</td></tr>
  <tr><td>RH105</td><td>5.36E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E-04</td><td>1.65E-05</td><td>0.310</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.227</td><td>0.350</td></tr>
  <tr><td>PO105</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E-01</td><td>7.60E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TC106</td><td>1.87E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.40E-01</td><td>3.80E-01</td><td>4.20E-02</td><td>2.70E-00</td><td>4.57E-00</td><td>2.500</td><td>0.200</td></tr>
  <tr><td>RU106</td><td>2.19E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.40E-01</td><td>2.00E-00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.010</td><td>0.0</td></tr>
  <tr><td>RH106M</td><td>8.99E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.180</td><td>0.910</td></tr>
  <tr><td>RH106</td><td>2.31E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.630</td><td>0.120</td></tr>
  <tr><td>PO106</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.92E-01</td><td>5.96E-00</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td

---

## Page 69

FISSICIA PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FP1</th>
    <th>FT</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>FNGL</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y02</th>
    <th>Y28</th>
    <th>Y49</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>RU107</td><td>2.75E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.60E-01</td><td>1.90E-01</td><td>6.00E-02</td><td>2.00E 00</td><td>3.50E 00</td><td>1.490</td><td>0.134</td><td></td></tr>
  <tr><td>RH107</td><td>5.25E-04</td><td>0.200</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.796</td><td>0.390</td></tr>
  <tr><td>PD107M</td><td>3.15E-02</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.210</td><td>1.000</td></tr>
  <tr><td>PD107</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.014</td><td>0.0</td></tr>
  <tr><td>AG107</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.50E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RU108</td><td>2.57E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.00E-02</td><td>6.50E-02</td><td>5.90E-02</td><td>6.00E-01</td><td>2.50E 00</td><td>0.501</td><td>0.0</td><td></td></tr>
  <tr><td>RH108</td><td>4.09E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.150</td><td>0.160</td></tr>
  <tr><td>PD108</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.23E 01</td><td>1.54E 02</td><td>0.21</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AG108</td><td>4.77E-03</td><td>0.0</td><td>0.025</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.623</td><td>0.018</td></tr>
  <tr><td>CD108</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>RH109</td><td>2.31E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.40E-02</td><td>3.00E-02</td><td>5.50E-02</td><td>3.20E-01</td><td>1.40E 00</td><td>1.550</td><td>0.530</td><td></td></tr>
  <tr><td>PD109M</td><td>2.46E-03</td><td>1.000</td><td>0.0</td><td>0.0</td><td>1.00C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.188</td><td>0.0</td></tr>
  <tr><td>PD109</td><td>1.47E-05</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.033</td><td>0.0</td></tr>
  <tr><td>AG109</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.10E 01</td><td>1.44E 03</td><td>0.038</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.088</td><td>0.0</td></tr>
  <tr><td>CD109</td><td>1.77E-08</td><td>0.0</td><td>1.000</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.080</td><td>0.0</td></tr>
  <tr><td>RH110</td><td>1.39E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E-02</td><td>2.00E-02</td><td>5.50E-02</td><td>1.50E-01</td><td>5.00E-01</td><td>2.320</td><td>0.224</td><td></td></tr>
  <tr><td>PD110</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.37E-01</td><td>1.00E 01</td><td>0.156</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AG110M</td><td>3.17E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.13C 00</td><td>8.20E 01</td><td>0.0</td><td>1.00C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.72C 0.560</td><td></td></tr>
  <tr><td>AG110</td><td>2.84E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.224</td><td>0.027</td></tr>
  <tr><td>CD110</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E-01</td><td>3.00E 01</td><td>0.032</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PD111M</td><td>3.50E-05</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.750</td><td>0.0</td><td>0.0</td><td>2.40E-04</td><td>1.90E-04</td><td>5.20E-04</td><td>7.60E-04</td><td>2.30E-03</td><td>0.373</td><td>0.0</td><td></td></tr>
  <tr><td>PD111</td><td>5.25E-04</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.40E-02</td><td>1.90E-02</td><td>5.20E-02</td><td>7.60E-02</td><td>2.30E-01</td><td>0.846</td><td>0.0</td><td></td></tr>
  <tr><td>AG111</td><td>9.37E-03</td><td>0.0</td><td>0.0</td><td>1.00C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CD111</td><td>2.37E-04</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.396</td><td>0.624</td></tr>
  <tr><td>CD111</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 00</td><td>5.20E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PD112</td><td>9.17E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.60E-02</td><td>1.00E-02</td><td>5.70E-02</td><td>4.60E-02</td><td>1.20E-01</td><td>0.096</td><td>0.0</td><td></td></tr>
  <tr><td>AG112</td><td>6.02E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.315</td><td>0.422</td></tr>
  <tr><td>CD112</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E-02</td><td>1.30E 01</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PD112</td><td>8.25E-03</td><td>0.100</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E-02</td><td>3.14E-02</td><td>3.53E-02</td><td>3.45E-02</td><td>7.00E-02</td><td>1.250</td><td>0.0</td><td></td></tr>
  <tr><td>AG113M</td><td>9.63E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.830</td><td>0.0</td></tr>
  <tr><td>AG113</td><td>3.63E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.350</td><td>0.740</td></tr>
  <tr><td>CD113M</td><td>1.57E-09</td><td>0.0</td><td>0.0</td><td>0.001</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.223</td><td>0.001</td></tr>
  <tr><td>CD113</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 04</td><td>6.52E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PD113</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E 01</td><td>1.55E 03</td><td>0.73C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PD114</td><td>4.81E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E-02</td><td>1.20E-02</td><td>5.50E-02</td><td>4.00E-02</td><td>5.20E-02</td><td>1.250</td><td>0.0</td><td></td></tr>
  <tr><td>AG114</td><td>1.29E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.280</td><td>0.250</td></tr>
  <tr><td>CD114</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.24E-01</td><td>2.33E 01</td><td>0.11C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.240</td><td>0.240</td></tr>
  <tr><td>IN114M</td><td>1.60E-07</td><td>0.0</td><td>0.035</td><td>0.0</td><td>0.965</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.240</td><td>0.240</td></tr>
  <tr><td>IN114</td><td>9.63E-03</td><td>0.0</td><td>0.019</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.794</td><td>0.001</td></tr>
  <tr><td>SN114</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PO115</td><td>1.54E-02</td><td>0.280</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.10E-02</td><td>1.04E-02</td><td>7.50E-02</td><td>3.70E-02</td><td>4.10E-02</td><td>2.000</td><td>0.0</td><td></td></tr>
  <tr><td>AG115M</td><td>3.47E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.360</td><td>0.0</td></tr>
  <tr><td>AG115</td><td>5.78E-04</td><td>0.090</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.990</td><td>0.570</td></tr>
  <tr><td>CD115M</td><td>1.87E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.681</td><td>0.147</td></tr>
  <tr><td>CD115</td><td>2.80E-06</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.922</td><td>0.346</td></tr>
  <tr><td>IN115M</td><td>1.87E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.95C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.335</td><td>0.551</td></tr>
  <tr><td>IN115</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.99E 02</td><td>3.40E 03</td><td>0.790</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.198</td><td>0.0</td></tr>
  <tr><td>SN115</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-03</td><td>1.40E 01</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>AG116</td><td>4.62E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E-02</td><td>1.05E-02</td><td>5.50E-02</td><td>3.80E-02</td><td>2.700</td><td>0.0</td><td></td></tr>
  <tr><td>CD116M</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.10E 00</td><td>1.20E 00</td><td>0.333</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.830</td><td>0.896</td></tr>
  <tr><td>IN116M</td><td>2.14E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.400</td><td>0.009</td></tr>
  <tr><td>IN116</td><td>4.95E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN116</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-03</td><td>1.40E 01</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
</table>

---

## Page 70

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAW</th>
    <th>FB1</th>
    <th>FB</th>
    <th>FT</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>ENG1</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y02</th>
    <th>Y28</th>
    <th>Y49</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>AG117</td><td>1.05E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.70E-02</td><td>1.10E-02</td><td>5.40E-02</td><td>4.00E-02</td><td>3.90E-02</td><td>1.250</td><td>0.0</td></tr>
  <tr><td>CD117M</td><td>5.66E-05</td><td>0.440</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.660</td><td>0.570</td></tr>
  <tr><td>CD117</td><td>8.46E-05</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.780</td><td>0.720</td></tr>
  <tr><td>IN117M</td><td>9.98E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.533</td><td>0.280</td></tr>
  <tr><td>IN117</td><td>2.62E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.976</td><td>0.570</td></tr>
  <tr><td>SN117M</td><td>5.73E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.317</td><td>0.0</td></tr>
  <tr><td>SN117</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.70E 01</td><td>1.60E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CD118</td><td>2.76E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>0.0</td><td>0.0</td><td>0.50C 00</td><td>1.70E-02</td><td>1.10E-02</td><td>5.50E-02</td><td>4.00E-02</td><td>3.90E-02</td><td>2.66E-02</td></tr>
  <tr><td>IN118M</td><td>2.63E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.280</td><td>0.810</td></tr>
  <tr><td>IN118</td><td>1.39E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.920</td><td>0.096</td></tr>
  <tr><td>SN118M</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-02</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CD119M</td><td>4.28E-03</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.50E-03</td><td>8.00E-03</td><td>2.80E-02</td><td>2.00E-02</td><td>2.00E-02</td><td>1.500</td><td>0.0</td></tr>
  <tr><td>CD119</td><td>1.16E-02</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.50E-03</td><td>5.00E-03</td><td>2.80E-02</td><td>2.00E-02</td><td>2.00E-02</td><td>1.500</td><td>0.0</td></tr>
  <tr><td>IN119M</td><td>6.42E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.05C 00</td><td>1.00E 00</td><td>0.0</td><td>0.50C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.120</td><td>0.011</td></tr>
  <tr><td>IN119</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.050 00</td><td>1.000 00</td><td>0.0</td><td>0.500 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.470</td><td>0.560</td></tr>
  <tr><td>SN119M</td><td>3.21E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.089</td><td>0.0</td></tr>
  <tr><td>SN119</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.50E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CD120M</td><td>1.16E-02</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.250</td><td>0.0</td></tr>
  <tr><td>IN120M</td><td>2.17E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-02</td><td>1.30E-02</td><td>7.00E-02</td><td>4.10E-02</td><td>4.00E-02</td><td>2.550</td><td>0.699</td></tr>
  <tr><td>IN120</td><td>1.51E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.10</td><td>0.670</td></tr>
  <tr><td>SN120</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.41E-01</td><td>8.10E-01</td><td>0.007</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CO121</td><td>3.30E-02</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E-02</td><td>1.50E-02</td><td>5.00E-02</td><td>4.20E-02</td><td>4.40E-02</td><td>1.980</td><td>0.750</td></tr>
  <tr><td>IN121M</td><td>3.73E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.530</td><td>0.0</td></tr>
  <tr><td>IN121</td><td>2.46E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.060</td><td>0.450</td></tr>
  <tr><td>SN121M</td><td>2.86E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.177</td><td>0.0</td></tr>
  <tr><td>SN121</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB121</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>IN122M</td><td>0.66E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN122M</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.86E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB122M</td><td>2.75E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB122</td><td>2.87E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TE122</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.333 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>IN123M</td><td>1.93E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>IN123</td><td>6.93E-02</td><td>1.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN123M</td><td>5.42E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN123</td><td>2.89E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB123</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TE123M</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.65E 00</td><td>1.83E 02</td><td>0.013</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TE123</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>IN124M</td><td>1.73E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN124</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.40E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB124M</td><td>7.45E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB124</td><td>1.34E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.40F 04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TE124</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN125M</td><td>1.19E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN125</td><td>8.55E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB125M</td><td>5.14E-09</td><td>0.390</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.56E 00</td><td>0.0</td><td>0.50C 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.566</td><td>0.550</td></tr>
  <tr><td>SB125</td><td>1.38E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TE125M</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.56E 00</td><td>2.40E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN126M</td><td>2.20E-13</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB126M</td><td>6.08E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB126</td><td>6.42E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TE126</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN127M</td><td>2.89E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN127</td><td>9.17E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E-01</td><td>1.30E-01</td><td>1.20E-01</td><td>1.20E-01</td><td>3.90E-01</td><td>1.810</td><td>0.530</td></tr>
</table>

---

## Page 71

FISSION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>Fai</th>
    <th>FP</th>
    <th>Fpl</th>
    <th>FT</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>FAKL</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y02</th>
    <th>Y28</th>
    <th>Y49</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>SA127</td><td>2.07E-06</td><td>0.220</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.927</td><td>0.507</td></tr>
  <tr><td>TE127M</td><td>7.36E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.095</td><td>0.0</td></tr>
  <tr><td>TE127</td><td>2.05E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.275</td><td>0.015</td></tr>
  <tr><td>1127</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN128</td><td>1.96E-04</td><td>0.970</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>1.10E 00</td><td>3.70E-01</td><td>1.80E-01</td><td>3.50E-01</td><td>1.10E 00</td><td>0.846</td><td>0.550</td></tr>
  <tr><td>SB128M</td><td>1.05E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>1.10E-01</td><td>3.90E-02</td><td>1.80E-02</td><td>3.40E-02</td><td>1.10E-01</td><td>3.557</td><td>0.858</td></tr>
  <tr><td>SB128</td><td>2.14E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>1.10E-01</td><td>3.90E-02</td><td>1.80E-02</td><td>3.40E-02</td><td>1.10E-01</td><td>3.557</td><td>0.858</td></tr>
  <tr><td>TF128</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.70E-01</td><td>1.00E 01</td><td>0.110</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>1128</td><td>4.62E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>9.00E-05</td><td>3.00E-05</td><td>1.00E-05</td><td>3.00E-05</td><td>9.00E-05</td><td>0.955</td><td>0.173</td></tr>
  <tr><td>XF128</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E 00</td><td>0.0</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN129M</td><td>1.46E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 00</td><td>8.00E-01</td><td>4.00E-01</td><td>1.30E 00</td><td>2.00E 00</td><td>1.930</td><td>0.570</td></tr>
  <tr><td>SN129</td><td>2.86E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>2.00E 00</td><td>8.00E-01</td><td>4.00E-01</td><td>1.30E 00</td><td>2.00E 00</td><td>1.930</td><td>0.570</td></tr>
  <tr><td>SB129M</td><td>4.48E-05</td><td>0.360</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.360</td><td>0.440</td></tr>
  <tr><td>SB129</td><td>2.36E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.120</td></tr>
  <tr><td>TE129M</td><td>1.67E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.612</td><td>0.150</td></tr>
  <tr><td>1129</td><td>1.29E-15</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.80E 01</td><td>5.04E 01</td><td>0.680</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.073</td><td>0.0</td></tr>
  <tr><td>XE129M</td><td>1.00E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.236</td><td>0.0</td></tr>
  <tr><td>XE129</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.10E 01</td><td>0.0</td><td>0.0</td><td>0.000</td><td>7.00E-04</td><td>4.00E-04</td><td>1.00E-04</td><td>4.00E-04</td><td>6.00E-04</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN130M</td><td>4.44E-03</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.60E 00</td><td>2.00E 00</td><td>8.00E-01</td><td>2.00E 00</td><td>2.60E 00</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN130</td><td>1.65E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.320</td><td>0.630</td></tr>
  <tr><td>SB130M</td><td>3.50E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.320</td><td>0.630</td></tr>
  <tr><td>TE130M</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.50E-01</td><td>2.00E-01</td><td>0.150</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>1130M</td><td>2.76E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>1130</td><td>1.59E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 01</td><td>0.0</td><td>0.000</td><td>0.000E-04</td><td>2.00E-04</td><td>2.00E-04</td><td>0.000E-04</td><td>1.48C 00</td><td>0.780</td></tr>
  <tr><td>XE130</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E 00</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.560</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN131M</td><td>3.40E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.90E 00</td><td>2.93E 00</td><td>1.20E 00</td><td>3.20E 00</td><td>3.78E 00</td><td>2.00C 00</td><td>0.0</td></tr>
  <tr><td>SB131M</td><td>4.62E-04</td><td>0.150</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.850</td><td>0.510</td></tr>
  <tr><td>TE131M</td><td>6.42E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.638</td><td>0.805</td></tr>
  <tr><td>TE131</td><td>4.62E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.15C 00</td><td>0.250</td></tr>
  <tr><td>1131</td><td>9.97E-07</td><td>0.009</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.00E-01</td><td>8.00E 00</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.694</td><td>0.574</td></tr>
  <tr><td>XE131M</td><td>6.80E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.164</td><td>0.0</td></tr>
  <tr><td>XE131</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 02</td><td>8.11E 02</td><td>0.490</td><td>0.000</td><td>4.20E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SN132M</td><td>2.52E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.00E 00</td><td>4.24E 00</td><td>2.77E 00</td><td>4.56E 00</td><td>5.15E 00</td><td>2.00C 00</td><td>0.0</td></tr>
  <tr><td>SB132M</td><td>5.56E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.360</td><td>0.0</td></tr>
  <tr><td>SB132</td><td>5.50E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.360</td><td>0.0</td></tr>
  <tr><td>TE132</td><td>2.47E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.230</td><td>0.380</td></tr>
  <tr><td>XE132</td><td>8.37E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>1.40E-01</td><td>1.00E-01</td><td>1.40E-01</td><td>1.60E-01</td><td>2.700</td><td>0.780</td></tr>
  <tr><td>SB133M</td><td>2.75E-03</td><td>0.720</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.38E 00</td><td>3.87E 00</td><td>2.46E 00</td><td>3.22E 00</td><td>4.04E 00</td><td>2.760</td><td>0.610</td></tr>
  <tr><td>TE133M</td><td>2.31E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.96E 00</td><td>2.24E 00</td><td>1.42E 00</td><td>1.86E 00</td><td>2.34E 00</td><td>2.350</td><td>0.610</td></tr>
  <tr><td>TE133</td><td>9.24E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.920</td><td>0.680</td></tr>
  <tr><td>1133</td><td>9.17E-06</td><td>0.024</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.00E-01</td><td>5.00E-01</td><td>3.20E-01</td><td>4.20E-01</td><td>1.53E-01</td><td>1.100</td><td>0.510</td></tr>
  <tr><td>XE133M</td><td>9.17E-06</td><td>0.024</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.233</td><td>0.0</td></tr>
  <tr><td>XE133</td><td>5.29E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.682</td><td>0.0</td></tr>
  <tr><td>CS133</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.16E 01</td><td>4.20E 02</td><td>0.085</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SB134</td><td>4.62E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.09E 00</td><td>6.90E 00</td><td>4.60E 00</td><td>5.65E 00</td><td>6.39E 00</td><td>3.680</td><td>0.0</td></tr>
  <tr><td>TE134</td><td>2.75E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.800</td><td>0.0</td></tr>
  <tr><td>1134</td><td>2.19E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.60E-01</td><td>9.00E-01</td><td>6.00E-01</td><td>7.40E-01</td><td>8.30E-01</td><td>3.270</td><td>0.814</td></tr>
  <tr><td>XE134</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.28E-01</td><td>1.758</td><td>0.960</td><td>1.90E-01</td><td>2.60E-01</td><td>1.70E-01</td><td>2.10E-01</td><td>2.40E-01</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CS134M</td><td>6.64E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.99C 00</td><td>2.60E 00</td><td>0.450</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.153</td><td>0.098</td></tr>
  <tr><td>CS134</td><td>1.07E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.34E 02</td><td>6.50E 01</td><td>0.500</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.770</td><td>0.890</td></tr>
  <tr><td>RA134</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>0.0</td><td>0.160</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TE135</td><td>2.39E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.05E 00</td><td>6.09E 00</td><td>4.50E 00</td><td>4.92E 00</td><td>5.70E 00</td><td>2.630</td><td>0.0</td></tr>
  <tr><td>1135</td><td>2.87E-05</td><td>0.0</

---

## Page 72

FISSION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP1</th>
    <th>FI</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>FN61</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y02</th>
    <th>Y28</th>
    <th>Y49</th>
    <th>Q</th>
    <th>FG</th>
  </tr>
  <tr><td>XE135</td><td>2.09E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.72E 06</td><td>4.54E 03</td><td>0.0</td><td>1.11E 00</td><td>3.20E-01</td><td>1.00E 00</td><td>1.08E 00</td><td>1.47E 00</td><td>0.567</td><td>0.460</td></tr>
  <tr><td>CS135</td><td>2.18E-04</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.621</td><td>1.000</td></tr>
  <tr><td>CS135</td><td>7.32E-15</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.7CE OC 8.05E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BA135</td><td>6.71E-06</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BA135</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E OC 0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>1136</td><td>8.35E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E 00</td><td>3.10E 00</td><td>2.71E 00</td><td>2.83E 00</td><td>2.10E 00</td><td>4.250</td><td>0.520</td></tr>
  <tr><td>XE136</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.81E-01</td><td>0.0</td><td>0.0</td><td>4.83E 00</td><td>3.36E 00</td><td>2.94E 00</td><td>3.07E 00</td><td>4.53E 00</td><td>0.0</td></tr>
  <tr><td>CS136</td><td>6.17E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.20E-01</td><td>0.0</td><td>0.0</td><td>8.86E-03</td><td>1.00E-01</td><td>1.00E-01</td><td>1.00E-01</td><td>2.810</td><td>0.940</td></tr>
  <tr><td>BA136</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.00E-01</td><td>1.30E 01</td><td>0.50C 0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>1137</td><td>1.01E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>XE137</td><td>2.96E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>3.00E-01</td><td>1.60E-01</td><td>1.50E-01</td><td>1.50E-01</td><td>1.60E-01</td><td>0.273</td></tr>
  <tr><td>CS137</td><td>7.32E-10</td><td>0.935</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BA137</td><td>4.53E-03</td><td>0.0</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BA137</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.10E OC 2.00E 01</td><td>0.0</td><td>0.0</td><td>6.31E 00</td><td>5.74E 00</td><td>6.00E 00</td><td>6.31E 00</td><td>3.420</td><td>0.0</td></tr>
  <tr><td>1138</td><td>1.17E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>XE138</td><td>6.80E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CS138</td><td>5.99E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BA138</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.50E-01</td><td>1.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>1139</td><td>2.94E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.22E 00</td><td>5.40E 00</td><td>5.69E 00</td><td>4.84E 00</td><td>2.000</td><td>0.0</td></tr>
  <tr><td>XE139</td><td>1.61E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CS139</td><td>1.22E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>BA139</td><td>1.39E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.00E-02</td><td>8.00E-02</td><td>7.00E-02</td><td>7.00E-02</td><td>0.936</td><td>0.007</td></tr>
  <tr><td>LA139</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.20E OC 1.10E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>XE140</td><td>4.33E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.23E 00</td><td>3.80E 00</td><td>4.71E 00</td><td>3.41E 00</td><td>3.32E 00</td><td>1.690</td></tr>
  <tr><td>CS140</td><td>1.05E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.87E 00</td><td>2.20E 00</td><td>2.15E 00</td><td>1.97E 00</td><td>1.93E 00</td><td>3.490</td></tr>
  <tr><td>BA140</td><td>6.27E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.20E 01</td><td>4.7CE OC 0.0</td><td>3.00E-01</td><td>3.50E-01</td><td>3.40E-01</td><td>3.10E-01</td><td>3.10E-01</td><td>0.569</td><td>0.470</td></tr>
  <tr><td>LA140</td><td>4.76E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E OC 2.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CE141</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>6.00E OC 4.00E-01</td><td>0.0</td><td>1.70E 01</td><td>9.00E-02</td><td>8.80E-02</td><td>8.10E-02</td><td>7.90E-02</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>XE141</td><td>3.47E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.47E 00</td><td>1.33E 00</td><td>1.87E 00</td><td>1.23E 00</td><td>1.18E 00</td><td>2.670</td><td>0.0</td></tr>
  <tr><td>CS141</td><td>2.85E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.02E 00</td><td>3.27E 00</td><td>4.00E 00</td><td>3.01E 00</td><td>2.31E 00</td><td>2.046</td></tr>
  <tr><td>BA141</td><td>6.42E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.88E 00</td><td>1.70E 00</td><td>2.30E 00</td><td>1.81E 00</td><td>1.370</td><td>0.0</td></tr>
  <tr><td>LA141</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E-01</td><td>1.00E-01</td><td>9.70E-02</td><td>8.00E-02</td><td>0.910</td><td>0.027</td></tr>
  <tr><td>CE141</td><td>2.48E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.90E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PP141</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.68E 01</td><td>1.55E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>XE142</td><td>4.62E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.00E-01</td><td>3.50E-01</td><td>4.00E-01</td><td>3.30E-01</td><td>2.90E-01</td><td>3.000</td></tr>
  <tr><td>CS142</td><td>3.01E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.53E 00</td><td>3.11E 00</td><td>3.83E 00</td><td>2.94E 00</td><td>2.59E 00</td><td>3.000</td></tr>
  <tr><td>BA142</td><td>1.05E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.55E 00</td><td>2.24E 00</td><td>2.85E 00</td><td>2.13E 00</td><td>1.87E 00</td><td>0.927</td><td>0.0</td></tr>
  <tr><td>LA142</td><td>1.26E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.50E-01</td><td>3.10E-01</td><td>3.50E-01</td><td>2.90E-01</td><td>2.60E-01</td><td>3.309</td><td>0.715</td></tr>
  <tr><td>CE142</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.30E-01</td><td>1.30E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PR142</td><td>1.00E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E 01</td><td>7.10E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>NO143</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E 01</td><td>7.10E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>XE143</td><td>6.93E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.10E-02</td><td>5.10E-02</td><td>4.50E-02</td><td>5.20E-02</td><td>4.80E-02</td><td>0.990</td></tr>
  <tr><td>CS143</td><td>6.47E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.79E 00</td><td>1.80E 00</td><td>2.58E 00</td><td>1.35E 00</td><td>1.36E 00</td><td>2.870</td></tr>
  <tr><td>BA143</td><td>5.78E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.90E 00</td><td>2.92E 00</td><td>3.57E 00</td><td>2.50E 00</td><td>2.21E 00</td><td>1.870</td></tr>
  <tr><td>LA143</td><td>8.25E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.25E 00</td><td>9.60E-01</td><td>1.11E 00</td><td>1.20E 00</td><td>9.50E-01</td><td>1.560</td><td>0.190</td></tr>
  <tr><td>CE143</td><td>5.83E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PR143</td><td>5.86E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.90E 01</td><td>1.90E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>ND143</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.35E 02</td><td>5.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>LA144</td><td>1.73E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.61E 00</td><td>5.62E 00</td><td>7.10E 00</td><td>4.50E 00</td><td>3.93E 00</td><td>2.610</td><td>0.0</td></tr>
  <tr><td>CE144</td><td>2.82E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.90E OC 2.2E 00</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PR144</td><td>5.68E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>ND144</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CE145</td><td>3.05E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PR145</td><td>5.22E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>ND145</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.20E 01</td><td>1.54E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
</table>

---

## Page 73

FISSION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FPI</th>
    <th>FT</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>FNGL</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y02</th>
    <th>Y22</th>
    <th>Y49</th>
    <th>C</th>
    <th>FG</th>
  </tr>
  <tr><td>CE146</td><td>8.25E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.63E 00</td><td>3.07E 00</td><td>4.00E 00</td><td>4.20E 00</td><td>2.50E 00</td><td>0.474</td><td>0.450</td></tr>
  <tr><td>PR146</td><td>4.81E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.710</td><td>0.620</td></tr>
  <tr><td>ND146</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 01</td><td>2.50E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CE147</td><td>1.07E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.98E 00</td><td>2.36E 00</td><td>2.80E 00</td><td>3.50E 00</td><td>2.07E 00</td><td>2.000</td><td>0.0</td></tr>
  <tr><td>PR147</td><td>9.63E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.060</td><td>0.210</td></tr>
  <tr><td>ND147</td><td>7.23E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.472</td><td>0.443</td></tr>
  <tr><td>PM147</td><td>8.38E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.35E 02</td><td>3.22E 03</td><td>0.472</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.087</td></tr>
  <tr><td>SM147</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.70E 01</td><td>7.08E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>CE148</td><td>4.61E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 00</td><td>1.71E 00</td><td>9.00E-01</td><td>2.50E 00</td><td>1.73E 00</td><td>2.000</td><td>0.0</td></tr>
  <tr><td>PR148</td><td>5.88E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.830</td><td>0.140</td></tr>
  <tr><td>ND148</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.90E 00</td><td>1.87E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PM148M</td><td>1.91E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.07C</td><td>2.90E 04</td><td>3.50E 04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.142</td><td>0.910</td></tr>
  <tr><td>PM148</td><td>1.49E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E 03</td><td>4.80E 04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.380</td><td>0.460</td></tr>
  <tr><td>SM148</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>9.00E 00</td><td>5.00E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PR149</td><td>5.02E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>7.60E-01</td><td>1.13E 00</td><td>5.00E-01</td><td>1.80E 00</td><td>1.32E 00</td><td>2.000</td><td>0.0</td></tr>
  <tr><td>ND149</td><td>1.07E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.866</td><td>0.390</td></tr>
  <tr><td>PM149</td><td>3.63E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.70E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.421</td><td>0.020</td></tr>
  <tr><td>SM149</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.44E 04</td><td>3.32E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>ND150</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.00E 00</td><td>1.00E 01</td><td>0.0</td><td>5.60E-01</td><td>5.70E-01</td><td>2.50E-01</td><td>1.01E 00</td><td>1.01E 00</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PM150</td><td>7.19E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.700</td><td>0.660</td></tr>
  <tr><td>SM150</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.02E 02</td><td>2.27E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>ND151</td><td>9.63E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.35E-01</td><td>4.40E-01</td><td>1.70E-01</td><td>1.20E 00</td><td>8.00E-01</td><td>1.220</td><td>0.0</td></tr>
  <tr><td>PM151</td><td>6.88E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.614</td><td>0.430</td></tr>
  <tr><td>SM151</td><td>2.52E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.92E 03</td><td>2.49E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.294</td><td>0.0</td></tr>
  <tr><td>EU151</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.80E 03</td><td>0.0</td><td>0.352</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PM152</td><td>1.93E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.20E-01</td><td>2.81E-01</td><td>5.50E-02</td><td>8.50E-01</td><td>6.20E-01</td><td>2.260</td><td>0.550</td></tr>
  <tr><td>SM152</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.10E 02</td><td>3.01E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>EU152M</td><td>2.07E-06</td><td>0.0</td><td>0.0</td><td>0.230</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.190</td><td>0.0</td></tr>
  <tr><td>EU152</td><td>1.83E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.00E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.060</td><td>0.0</td></tr>
  <tr><td>PM152</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.80E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>PM153</td><td>2.10E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E-01</td><td>1.50E-01</td><td>1.80E-02</td><td>4.60E-01</td><td>3.70E-01</td><td>0.625</td><td>0.0</td></tr>
  <tr><td>PM153</td><td>1.10E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E-02</td><td>2.90E-02</td><td>4.70E-02</td><td>4.70E-02</td><td>4.70E-02</td><td>0.373</td><td>0.005</td></tr>
  <tr><td>EU153</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.90E 02</td><td>1.43E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>GM153</td><td>3.32E-08</td><td>0.0</td><td>1.000</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.243</td><td>0.0</td></tr>
  <tr><td>PM154</td><td>4.62E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.50E-02</td><td>7.70E-02</td><td>1.00E-02</td><td>2.50E-01</td><td>2.90E-01</td><td>1.010</td><td>0.0</td></tr>
  <tr><td>SM154</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.50E 00</td><td>2.50E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>EU154</td><td>1.37E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E 03</td><td>5.44E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.580</td><td>0.840</td></tr>
  <tr><td>GM154</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.00E 02</td><td>5.30E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SM155</td><td>5.02E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.30E-02</td><td>3.30E-02</td><td>4.50E-03</td><td>1.30E-01</td><td>2.30E-01</td><td>0.680</td><td>0.180</td></tr>
  <tr><td>EU155</td><td>1.21E-08</td><td>0.0</td><td>0.0</td><td>1.40E 04</td><td>5.54E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.142</td><td>0.0</td></tr>
  <tr><td>GM155</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>5.45E 04</td><td>1.40E 03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SM156</td><td>2.05E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.10E-02</td><td>1.40E-02</td><td>2.00E-03</td><td>7.10E-02</td><td>1.10E-01</td><td>0.421</td><td>0.430</td></tr>
  <tr><td>EU156</td><td>5.39E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.780</td><td>0.760</td></tr>
  <tr><td>GM156</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.15E 01</td><td>2.30E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>SM157</td><td>2.31E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>4.50E-03</td><td>7.80E-03</td><td>7.50E-04</td><td>3.50E-02</td><td>8.00E-02</td><td>0.921</td><td>0.620</td></tr>
  <tr><td>EU157</td><td>1.27E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.728</td><td>0.440</td></tr>
  <tr><td>GM157</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.54E 05</td><td>7.40E 02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>EU158</td><td>2.51E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.50E-03</td><td>2.00E-03</td><td>2.50E-04</td><td>1.30E-02</td><td>4.00E-02</td><td>2.120</td><td>0.560</td></tr>
  <tr><td>GM158</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>3.50E 00</td><td>2.90E 01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>EU159</td><td>5.42E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>8.00E-04</td><td>1.07E-03</td><td>1.30E-04</td><td>8.40E-03</td><td>2.10E-02</td><td>1.350</td><td>0.390</td></tr>
  <tr><td>GM159</td><td>1.07E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.410</td><td>0.120</td></tr>
  <tr><td>TM160</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>EU160</td><td>4.62E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>2.00E-04</td><td>3.00E-04</td><td>2.00E-05</td><td>5.00E-03</td><td>5.00E-03</td><td>1.900</td><td>0.900</td></tr>
  <tr><td>GM160</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td></tr>
  <tr><td>TB160</td><td>1.11E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>1.420</td><td>0.820</td></tr>
</table>

---

## Page 74

FISSION PRODUCTS

<table>
  <tr>
    <th>NUCL</th>
    <th>DLAM</th>
    <th>FB1</th>
    <th>FP</th>
    <th>FP1</th>
    <th>FT</th>
    <th>SIGNG</th>
    <th>RING</th>
    <th>FNGL</th>
    <th>Y23</th>
    <th>Y25</th>
    <th>Y02</th>
    <th>Y28</th>
    <th>Y49</th>
    <th>C</th>
    <th>FG</th>
  </tr>
  <tr>
    <td>DY160</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>5.50E 01</td>
    <td>1.16E 03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>GO161</td>
    <td>3.12E-03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>6.00E-05</td>
    <td>7.60E-05</td>
    <td>1.00E-05</td>
    <td>1.60E-03</td>
    <td>3.90E-03</td>
    <td>1.630</td>
    <td>0.390</td>
  </tr>
  <tr>
    <td>TB161</td>
    <td>1.16E-06</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>DY161</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>GD162</td>
    <td>2.20E-07</td>
    <td>1.000</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>2.70E-05</td>
    <td>3.90E-05</td>
    <td>7.00E-06</td>
    <td>8.00E-04</td>
    <td>2.00E-03</td>
    <td>0.474</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>TB162M</td>
    <td>1.54E-03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.130</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>TR162</td>
    <td>8.75E-05</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.130</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>DY162</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.60E 02</td>
    <td>3.32E 03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>TR163M</td>
    <td>1.65E-03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.20E-05</td>
    <td>1.80E-05</td>
    <td>0.0</td>
    <td>1.80E-04</td>
    <td>4.50E-04</td>
    <td>0.825</td>
    <td>0.310</td>
  </tr>
  <tr>
    <td>TB163</td>
    <td>2.56E-05</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>DY163</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.25E C2</td>
    <td>1.56E 03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>TR164</td>
    <td>8.75E-06</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>5.00E-06</td>
    <td>0.0</td>
    <td>1.20E-04</td>
    <td>3.00E-04</td>
    <td>1.280</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>DY164</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>2.40E 03</td>
    <td>2.77E 02</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>DY165M</td>
    <td>9.17E-03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>DY165</td>
    <td>8.30E-05</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>4.70E 03</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>HO165</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>6.70E C1</td>
    <td>9.60E 02</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>DY166</td>
    <td>2.36E-06</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>2.70E-05</td>
    <td>6.80E-05</td>
    <td>0.143</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>HO166M</td>
    <td>1.83E-11</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>1.817</td>
    <td>0.588</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>HO166</td>
    <td>7.16E-06</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>ER166</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>4.50E 00</td>
    <td>9.00E 02</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>ER167</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>7.00E 02</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
</table>

---

## Page 75

APPENDIX B. TYPICAL MATADOR OUTPUT FOR A 2250-Mw (thermal) SINGLE-FLUID MSBR

---

## Page 76

Table B-1. Sample Conditions for a Typical MATADOR Calculation for a 2250-Mw (thermal) MSBR

<table>
  <tr>
    <th>Parameter</th>
    <th>Value</th>
  </tr>
  <tr>
    <td>Mean thermal neutron flux, cm<sup>-2</sup> sec<sup>-1</sup></td>
    <td>6.62 x 10<sup>15</sup></td>
  </tr>
  <tr>
    <td>Power, Mw (thermal)</td>
    <td>2250</td>
  </tr>
  <tr>
    <td>Salt feed rate, g-atom/sec</td>
    <td>0.02148</td>
  </tr>
  <tr>
    <td>Thermal spectrum factor</td>
    <td>0.5</td>
  </tr>
  <tr>
    <td>Resonance spectrum factor</td>
    <td>0.108</td>
  </tr>
  <tr>
    <td>Fast spectrum factor</td>
    <td>0.075</td>
  </tr>
  <tr>
    <td>Graphite area, cm<sup>2</sup></td>
    <td>2.57 x 10<sup>7</sup></td>
  </tr>
  <tr>
    <td>Salt volume, cm<sup>3</sup></td>
    <td>4.14 x 10<sup>7</sup></td>
  </tr>
  <tr>
    <td>Graphite rod radius, cm</td>
    <td>3.1</td>
  </tr>
  <tr>
    <td>Graphite porosity, cc of voids / cc of graphite</td>
    <td>0.1</td>
  </tr>
  <tr>
    <td>Mass transfer coefficient for Kr to graphite, cm/sec</td>
    <td>9.2 x 10<sup>-7</sup></td>
  </tr>
  <tr>
    <td>Diffusivity of Kr in graphite pores, cm<sup>2</sup>/sec</td>
    <td>3.1 x 10<sup>-5</sup></td>
  </tr>
  <tr>
    <td>Solubility of Kr in fuel salt, (moles/cm<sup>3</sup> of salt)/(moles/cm<sup>3</sup> of gas)</td>
    <td>5.0 x 10<sup>-4</sup></td>
  </tr>
  <tr>
    <td>Ratio of graphite volume to salt volume in core</td>
    <td>2.0</td>
  </tr>
  <tr>
    <td>Mass transfer coefficient of Xe to graphite, cm/sec</td>
    <td>9.2 x 10<sup>-7</sup></td>
  </tr>
  <tr>
    <td>Diffusivity of Xe in graphite pores, cm<sup>2</sup>/sec</td>
    <td>2.5 x 10<sup>-5</sup></td>
  </tr>
  <tr>
    <td>Solubility of Xe in fuel salt, (moles/cm<sup>3</sup> of salt)/(moles/cm<sup>3</sup> of gas)</td>
    <td>2.0 x 10<sup>-4</sup></td>
  </tr>
</table>

---

## Page 77

Table B-2. Removal Times for the Chemical Elements in a Typical MSBR Reprocessing Plant

<table>
  <tr>
    <th>Atomic No.</th>
    <th>Element</th>
    <th>Removal Time</th>
    <th>Atomic No.</th>
    <th>Element</th>
    <th>Removal Time</th>
  </tr>
  <tr><td>1</td><td>H</td><td>50 sec</td><td>51</td><td>Sb</td><td>200 days</td></tr>
  <tr><td>2</td><td>He</td><td>50 sec</td><td>52</td><td>Te</td><td>50 sec</td></tr>
  <tr><td>3</td><td>Li</td><td>3000 days</td><td>53</td><td>I</td><td>50 days</td></tr>
  <tr><td>4</td><td>Be</td><td>3000 days</td><td>54</td><td>Xe</td><td>50 sec</td></tr>
  <tr><td>5</td><td>B</td><td>50 days</td><td>55</td><td>Cs</td><td>3000 days</td></tr>
  <tr><td>6</td><td>C</td><td>3000 days</td><td>56</td><td>Ba</td><td>3000 days</td></tr>
  <tr><td>7</td><td>N</td><td>50 sec</td><td>57</td><td>La</td><td>50 days</td></tr>
  <tr><td>8</td><td>O</td><td>50 days</td><td>58</td><td>Ce</td><td>50 days</td></tr>
  <tr><td>9</td><td>F</td><td>3000 days</td><td>59</td><td>Pr</td><td>50 days</td></tr>
  <tr><td>10</td><td>Ne</td><td>50 sec</td><td>60</td><td>Nd</td><td>50 days</td></tr>
  <tr><td>11</td><td>Na</td><td>3000 days</td><td>61</td><td>Pm</td><td>50 days</td></tr>
  <tr><td>12</td><td>Mg</td><td>3000 days</td><td>62</td><td>Sm</td><td>50 days</td></tr>
  <tr><td>13</td><td>Al</td><td>3000 days</td><td>63</td><td>Eu</td><td>50 days</td></tr>
  <tr><td>14</td><td>Si</td><td>50 days</td><td>64</td><td>Gd</td><td>50 days</td></tr>
  <tr><td>15</td><td>P</td><td>50 days</td><td>65</td><td>Tb</td><td>50 days</td></tr>
  <tr><td>16</td><td>S</td><td>50 days</td><td>66</td><td>Dy</td><td>50 days</td></tr>
  <tr><td>17</td><td>Cl</td><td>50 days</td><td>67</td><td>Ho</td><td>50 days</td></tr>
  <tr><td>18</td><td>Ar</td><td>50 sec</td><td>68</td><td>Er</td><td>50 days</td></tr>
  <tr><td>19</td><td>K</td><td>3000 days</td><td>69</td><td>Tm</td><td>a</td></tr>
  <tr><td>20</td><td>Ca</td><td>3000 days</td><td>70</td><td>Yb</td><td>a</td></tr>
  <tr><td>21</td><td>Sc</td><td>50 days</td><td>71</td><td>Lu</td><td>a</td></tr>
  <tr><td>22</td><td>Ti</td><td>50 days</td><td>72</td><td>Hf</td><td>a</td></tr>
  <tr><td>23</td><td>V</td><td>50 days</td><td>73</td><td>Ta</td><td>a</td></tr>
  <tr><td>24</td><td>Cr</td><td>200 days</td><td>74</td><td>W</td><td>200 days</td></tr>
  <tr><td>25</td><td>Mn</td><td>200 days</td><td>75</td><td>Re</td><td>a</td></tr>
  <tr><td>26</td><td>Fe</td><td>200 days</td><td>76</td><td>Os</td><td>a</td></tr>
  <tr><td>27</td><td>Co</td><td>200 days</td><td>77</td><td>Ir</td><td>a</td></tr>
  <tr><td>28</td><td>Ni</td><td>200 days</td><td>78</td><td>Pt</td><td>a</td></tr>
  <tr><td>29</td><td>Cu</td><td>200 days</td><td>79</td><td>Au</td><td>a</td></tr>
  <tr><td>30</td><td>Zn</td><td>200 days</td><td>80</td><td>Hg</td><td>a</td></tr>
  <tr><td>31</td><td>Ga</td><td>200 days</td><td>81</td><td>Tl</td><td>200 days</td></tr>
  <tr><td>32</td><td>Ge</td><td>200 days</td><td>82</td><td>Pb</td><td>200 days</td></tr>
  <tr><td>33</td><td>As</td><td>50 sec</td><td>83</td><td>Bi</td><td>200 days</td></tr>
  <tr><td>34</td><td>Se</td><td>50 sec</td><td>84</td><td>Pd</td><td>50 sec</td></tr>
  <tr><td>35</td><td>Br</td><td>50 days</td><td>85</td><td>At</td><td>50 days</td></tr>
  <tr><td>36</td><td>Kr</td><td>50 sec</td><td>86</td><td>Rn</td><td>50 sec</td></tr>
  <tr><td>37</td><td>Rb</td><td>3000 days</td><td>87</td><td>Fr</td><td>3000 days</td></tr>
  <tr><td>38</td><td>Sr</td><td>3000 days</td><td>88</td><td>Ra</td><td>3000 days</td></tr>
  <tr><td>39</td><td>Y</td><td>50 days</td><td>89</td><td>Ac</td><td>a</td></tr>
  <tr><td>40</td><td>Zr</td><td>200 days</td><td>90</td><td>Th</td><td>3000 days</td></tr>
  <tr><td>41</td><td>Nb</td><td>50 sec</td><td>91</td><td>Pa</td><td>3 days</td></tr>
  <tr><td>42</td><td>Mo</td><td>50 sec</td><td>92</td><td>U</td><td>8200 days</td></tr>
  <tr><td>43</td><td>Tc</td><td>50 sec</td><td>93</td><td>Np</td><td>8200 days</td></tr>
  <tr><td>44</td><td>Ru</td><td>50 sec</td><td>94</td><td>Pu</td><td>8200 days</td></tr>
  <tr><td>45</td><td>Rh</td><td>50 sec</td><td>95</td><td>Am</td><td>50 days</td></tr>
  <tr><td>46</td><td>Pd</td><td>50 sec</td><td>96</td><td>Cm</td><td>50 days</td></tr>
  <tr><td>47</td><td>Ag</td><td>50 sec</td><td>97</td><td>Bk</td><td>a</td></tr>
  <tr><td>48</td><td>Cd</td><td>200 days</td><td>98</td><td>Cf</td><td>a</td></tr>
  <tr><td>49</td><td>In</td><td>200 days</td><td>99</td><td>Es</td><td>a</td></tr>
  <tr><td>50</td><td>Sn</td><td>200 days</td><td>100</td><td>Fm</td><td>a</td></tr>
</table>

a Isotopes of these elements are not included in the calculations.

---

## Page 78

Table B-3. Calculated Nuclear Properties of Isotopes in the Fuel Salt of a Typical 2250-Mw (thermal) Single-Fluid MSBR

STEADY STATE VALUES FOR THE LIGHT ELEMENTS
NUCLIDE CONCENTRATION MOLE FRACTION POISONING ACTIVITY POWER DENSITY GAMMA HEAT PROCESS RATES
C4/ATOM/CC ABS/ABS(FUEL) CURIES KW/LITER KW/LITER MOLES/DAY

<table>
  <tr>
    <th>NUCLIDE</th>
    <th>CONCENTRATION C4/ATOM/CC</th>
    <th>MOLE FRACTION</th>
    <th>POISONING ABS/ABS(FUEL)</th>
    <th>ACTIVITY CURIES</th>
    <th>POWER DENSITY KW/LITER</th>
    <th>GAMMA HEAT KW/LITER</th>
    <th>PROCESS RATES MOLES/DAY</th>
  </tr>
  <tr><td>H 3</td><td>0.64444E-12</td><td>0.12391E-10</td><td>0.0</td><td>0.77556E 00</td><td>0.66667E-12</td><td>0.0</td><td>0.46102E-01</td></tr>
  <tr><td>H 4</td><td>0.95426E-15</td><td>0.18448E-13</td><td>0.35206E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.68267E-04</td></tr>
  <tr><td>HE 3</td><td>0.57540E-19</td><td>0.11063E-17</td><td>0.32655E-14</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.41164E-08</td></tr>
  <tr><td>HE 4</td><td>0.64999E-10</td><td>0.18186E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.75106E 00</td></tr>
  <tr><td>HF 6</td><td>0.15120E-13</td><td>0.29120E-12</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.10740E-02</td></tr>
  <tr><td>LI 6</td><td>0.36120E-06</td><td>0.67526E-05</td><td>0.37753E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.48466E-02</td></tr>
  <tr><td>LI 7</td><td>0.37253E-01</td><td>0.71625E 00</td><td>0.15634E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.51409E 03</td></tr>
  <tr><td>LI 8</td><td>0.57809E-13</td><td>0.11115E-11</td><td>0.0</td><td>0.32148E 08</td><td>0.39103E-01</td><td>0.0</td><td>0.79777E-05</td></tr>
  <tr><td>RE 8</td><td>0.12089E-16</td><td>0.23244E-15</td><td>0.0</td><td>0.56473E 08</td><td>0.76860E-03</td><td>0.0</td><td>0.16683E-12</td></tr>
  <tr><td>RE 9</td><td>0.82946E-02</td><td>0.15952E 00</td><td>0.17867E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.11449E 03</td></tr>
  <tr><td>SE 10</td><td>0.14039E-05</td><td>0.25978E-04</td><td>0.0</td><td>0.00058E 02</td><td>0.0</td><td>0.0</td><td>0.22314E-01</td></tr>
  <tr><td>SI 10</td><td>0.6039E-13</td><td>0.74683E-12</td><td>0.18112E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.33151E-07</td></tr>
  <tr><td>SI 11</td><td>0.6802E-30</td><td>0.12844E-28</td><td>0.35800E-31</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.55312E-24</td></tr>
  <tr><td>SI 12</td><td>0.32044E-44</td><td>0.61121E-43</td><td>0.0</td><td>0.74844E-22</td><td>0.68625E-31</td><td>0.82350E-33</td><td>0.26533E-38</td></tr>
  <tr><td>C 12</td><td>0.28785E-34</td><td>0.55346E-33</td><td>0.12121E-35</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.39724E-30</td></tr>
  <tr><td>C 13</td><td>0.11703E-11</td><td>0.22502E-10</td><td>0.22555E-13</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.16151E-07</td></tr>
  <tr><td>C 14</td><td>0.26624E-15</td><td>0.49958E-14</td><td>0.0</td><td>0.77090E-06</td><td>0.55222E-17</td><td>0.0</td><td>0.41140E-11</td></tr>
  <tr><td>N 13</td><td>0.26624E-42</td><td>0.39659E-41</td><td>0.0</td><td>0.16121E-24</td><td>0.04112E-34</td><td>0.23400E-34</td><td>0.44101E-51</td></tr>
  <tr><td>N 14</td><td>0.57195E-25</td><td>0.10997E-23</td><td>0.13551E-23</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.40917E-14</td></tr>
  <tr><td>N 15</td><td>0.71505E-35</td><td>0.13748E-33</td><td>0.39971E-39</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.51154E-24</td></tr>
  <tr><td>N 16</td><td>0.13877E-12</td><td>0.26811E-11</td><td>0.0</td><td>0.91299E 07</td><td>0.98361E-02</td><td>0.64918E-02</td><td>0.99273E-02</td></tr>
  <tr><td>O 16</td><td>0.69492E-07</td><td>0.13361E-05</td><td>0.12050E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.57540E-01</td></tr>
  <tr><td>O 17</td><td>0.14300E-12</td><td>0.27695E-11</td><td>0.35782E-12</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.11841E-06</td></tr>
  <tr><td>O 18</td><td>0.64212E-12</td><td>0.12151E-11</td><td>0.0</td><td>0.00087E 07</td><td>0.39399E-03</td><td>0.06510E-03</td><td>0.94777E-07</td></tr>
  <tr><td>F 19</td><td>0.81883E-01</td><td>0.15741E-01</td><td>0.21955E-01</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.11300E-06</td></tr>
  <tr><td>Fe 20</td><td>0.70740E-12</td><td>0.15139E-10</td><td>0.0</td><td>0.33433E 08</td><td>0.19785E-01</td><td>0.77161E-02</td><td>0.10866E-07</td></tr>
  <tr><td>Ne 20</td><td>0.24808E-11</td><td>0.47699E-10</td><td>0.18490E-12</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.17748E 00</td></tr>
</table>

---

## Page 79

STEADY STATE VALUES FOR THE ACTINICS
NUCLIDE CONCENTRATION GM-ATOM/CC MOLE FRACTION
PCISOAING ABS/ABS(FUEL) ACTIVITY CURIES POWER DENSITY KW/LITER GAMMA HEAT KW/LITER PROCESS RATES MCLES/DAY

HE 4 0.16170E-13 0.31090E-12 0.0 0.0 0.0 0.0 0.0 0.0 0.11568E-02
TL208 0.16564E-16 0.31847E-15 0.0 0.0 0.41597E 02 0.19666E-07 0.16165E-07 0.34287E-11
PB208 0.29628E-11 0.56965E-10 0.0 0.0 0.0 0.0 0.0 0.0 0.61329E-06
PB212 0.94777E-14 0.18233E-12 0.0 0.0 0.11558E 03 0.49512E-08 0.29806E-08 0.19619E-08
B1212 0.89494E-15 0.17296E-13 0.0 0.0 0.11558E 03 0.44862E-07 0.14356E-08 0.19618E-09
PO212 0.15831E-22 0.30434E-21 0.0 0.0 0.73951E 02 0.97166E-07 0.0 0.11325E-11
PO214 0.15831E-22 0.30434E-21 0.0 0.0 0.59018E 02 0.29176E-07 0.0 0.11325E-11
RN220 0.72035E-17 0.13850E-15 0.0 0.0 0.60087E 02 0.55059E-07 0.0 0.51532E-06
RA224 0.10582E-12 0.20346E-11 0.13522E-10 0.15718E 03 0.13020E-06 0.26040E-09 0.14603E-08
TH228 0.20320E-10 0.39365E-09 0.25962E-07 0.15746E 03 0.12465E-06 0.0 0.28041E-06
TH229 0.29597E-08 0.56995E-07 0.10082E-05 0.60096E 01 0.43845E-08 0.0 0.40839E-04
TH230 0.28631E-09 0.55050E-08 0.72860E-06 0.52578E 01 0.36181E-10 0.0 0.39511E-05
TH231 0.15305E-09 0.28726E-08 0.0 0.75776E 05 0.25061E-04 0.11135E-04 0.21212E-05
TH232 0.15305E-09 0.28726E-08 0.0 0.81766E 05 0.25061E-04 0.11135E-04 0.21212E-05
TH233 0.58465E-08 0.11241E-06 0.98566E-04 0.20566E 01 0.12393E-09 0.0 0.80682E-06
PA231 0.49512E-09 0.95196E-08 0.16039E-05 0.22551E 00 0.16632E-09 0.0 0.40996E-02
PA232 0.60710E-12 0.11673E-10 0.0 0.24867E 04 0.19950E-06 0.79800E-07 0.50268E-05
PA233 0.11674E-05 0.22446E-04 0.37878E-02 0.23305E 01 0.13465E-01 0.10772E-01 0.95664E-01
PA234M 0.61235E-12 0.11773E-10 0.0 0.40744E 07 0.50726E-03 0.76088E-05 0.50701E-05
PA235 0.18586E-09 0.36121E-08 0.0 0.33056E 03 0.88416E-03 0.71621E-03 0.15635E-05
PA237 0.10690E-09 0.20553E-08 0.0 0.27732E-05 0.20515E-05 0.0 0.15635E-05
U233 0.10690E-09 0.20553E-08 0.0 0.97675E 04 0.43695E-05 0.0 0.54006E-05
U234 0.39008E-04 0.73078E-03 0.79201E-01 0.22778E 04 0.15847E-05 0.0 0.19202E-05
U235 0.96291E-05 0.18512E-03 0.73513E-01 0.20747E-02 0.13459E-11 0.0 0.46463E-01
U236 0.11204E-04 0.21542E-03 0.86336E-02 0.69391E 01 0.45463E-08 0.0 0.56604E-01
U237 0.22555E-07 0.43367E-06 0.0 0.18066E 08 0.93655E-07 0.0 0.66523E-03 0.11395E-03
U238 0.29200E-11 0.56144E-10 0.0 0.95841E-08 0.58403E-17 0.0 0.14753E-07
U239 0.13112E-12 0.26224E-11 0.0 0.42141E-10 0.20999E-19 0.0 0.23393E-09
NP236 0.19112E-13 0.38747E-12 0.0 0.11273E 03 0.76873E-08 0.0 0.96559E-10
NP237 0.14659E-05 0.28924E-04 0.79209E-02 0.10147E 02 0.0 0.0 0.74110E-02
NP238 0.63930F-08 0.12273E-06 0.18747E-03 0.16434E 08 0.20399E-02 0.14068E-02 0.32248E-04
NP239 0.75948E-14 0.14603E-12 0.48519E-11 0.17473E 02 0.12517E-08 0.81357E-09 0.33370E-10
PU235 0.64543E-11 0.12410E-09 0.11683E-07 0.33523E 02 0.28192E-07 0.0 0.32648E-07
PU236 0.12120E-05 0.23303E-04 0.71659E-02 0.20158E 06 0.16135E-03 0.0 0.61232E-02
PU237 0.95795E-06 0.18759E-05 0.25463E-02 0.23220E 03 0.16116E-06 0.0 0.53573E-03
PU240 0.10694E-06 0.20388E-05 0.25463E-02 0.23220E 03 0.16116E-06 0.0 0.53573E-03
PU241 0.91166E-07 0.17529E-05 0.24535E-02 0.10381E 06 0.10411E-06 0.0 0.46066E-03
PU242 0.17777E-06 0.34084E-05 0.55591E-03 0.69237E 01 0.49398E-08 0.0 0.89561E-03
PU243 0.45198E-10 0.86907E-09 0.0 0.11777E 07 0.40492E-04 0.76935E-06 0.22835E-05
AM241 0.52521E-09 0.10098E-07 0.12388E-04 0.16975E 02 0.13619E-07 0.0 0.43487E-03
AM242M 0.10525E-10 0.20270E-09 0.85806E-08 0.10267E 01 0.70622E-11 0.0 0.87290E-05
AM243 0.26955E-09 0.47010E-08 0.67769E-07 0.23355E 02 0.95836E-08 0.0 0.10135E-05
AM243M 0.65017E-08 0.32707E-06 0.22056E-04 0.13355E 02 0.95836E-08 0.0 0.57146E-02
AM244M 0.31995E-12 0.61324E-11 0.0 0.95503E 05 0.82093E-05 0.0 0.26409E-06
AM244 0.44242E-12 0.85065E-11 0.12835E-07 0.56389E 04 0.92016E-06 0.80974E-06 0.36632E-06
CM242 0.76904E-10 0.14786E-08 0.24565E-07 0.25506E 04 0.22720E-05 0.0 0.63676E-04
CM243 0.29693E-12 0.56707E-11 0.26376E-08 0.13643E 00 0.12047E-09 0.0 0.24421E-06
CM244 0.63007E-09 0.12114E-07 0.11314E-05 0.51529E 03 0.42818E-06 0.0 0.52170E-03

---

## Page 80

STEADY STATE VALUES FOR THE FISSION PRODUCTS
NUCLIDE CONCENTRATION GM-ATOM/CC MOLE FRACTION POISONING ARS/ABS(FUEL) ACTIVITY CUPLES POWER DENSITY KW/LITER GAMMA HEAT KW/LITER PROCESS RATES MOLES/DAY

<table>
  <tr>
    <th>NUCLIDE</th>
    <th>CONCENTRATION GM-ATOM/CC</th>
    <th>MOLE FRACTION</th>
    <th>POISONING ARS/ABS(FUEL)</th>
    <th>ACTIVITY CUPLES</th>
    <th>POWER DENSITY KW/LITER</th>
    <th>GAMMA HEAT KW/LITER</th>
    <th>PROCESS RATES MOLES/DAY</th>
  </tr>
  <tr><td>H 3</td><td>0.15793E-13</td><td>0.30365E-12</td><td>0.0</td><td>0.15006E-01</td><td>0.52900E-13</td><td>0.0</td><td>0.11298E-02</td></tr>
  <tr><td>ZN 72</td><td>0.12622E-11</td><td>0.24269E-10</td><td>0.0</td><td>0.35222E-04</td><td>0.12413E-06</td><td>0.10427E-07</td><td>0.26128E-06</td></tr>
  <tr><td>GA 72</td><td>0.38112E-12</td><td>0.73279E-11</td><td>0.0</td><td>0.35073E-04</td><td>0.17386E-05</td><td>0.14952E-05</td><td>0.78492E-07</td></tr>
  <tr><td>GF 72</td><td>0.89427E-10</td><td>0.17194E-08</td><td>0.93313E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.18511E-04</td></tr>
  <tr><td>GA 73</td><td>0.40531E-12</td><td>0.77928E-11</td><td>0.0</td><td>0.10733E-05</td><td>0.10348E-05</td><td>0.0</td><td>0.83898E-07</td></tr>
  <tr><td>GE 73</td><td>0.27350E-09</td><td>0.55857E-08</td><td>0.40776E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.56615E-04</td></tr>
  <tr><td>GA 74</td><td>0.19533E-13</td><td>0.35634E-12</td><td>0.0</td><td>0.18264E-05</td><td>0.10545E-04</td><td>0.75922E-05</td><td>0.38364E-08</td></tr>
  <tr><td>GE 74</td><td>0.10507E-09</td><td>0.90407E-09</td><td>0.22538E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.97764E-04</td></tr>
  <tr><td>GA 75</td><td>0.13235E-13</td><td>0.24765E-12</td><td>0.0</td><td>0.56196E-05</td><td>0.15762E-04</td><td>0.44921E-05</td><td>0.26820E-08</td></tr>
  <tr><td>GE 75M</td><td>0.53462E-14</td><td>0.10279E-12</td><td>0.0</td><td>0.52030E-05</td><td>0.10436E-05</td><td>0.0</td><td>0.11047E-08</td></tr>
  <tr><td>GE 75</td><td>0.57046E-12</td><td>0.10972E-10</td><td>0.27342E-10</td><td>0.54178E-05</td><td>0.16015E-05</td><td>0.25570E-06</td><td>0.11812E-06</td></tr>
  <tr><td>AS 75</td><td>0.40397E-14</td><td>0.77671E-13</td><td>0.55476E-12</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.28899E-03</td></tr>
  <tr><td>GA 76</td><td>0.63194E-14</td><td>0.12146E-12</td><td>0.0</td><td>0.92213E-05</td><td>0.43332E-04</td><td>0.73664E-05</td><td>0.13076E-03</td></tr>
  <tr><td>SE 76</td><td>0.23619E-08</td><td>0.45451E-07</td><td>0.98765E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.44832E-03</td></tr>
  <tr><td>SE 76M</td><td>0.96462E-25</td><td>0.18624E-24</td><td>0.84865E-22</td><td>0.0</td><td>0.43996E-06</td><td>0.15696E-14</td><td>0.20823E-15</td></tr>
  <tr><td>GE 77M</td><td>0.27621E-13</td><td>0.53106E-12</td><td>0.0</td><td>0.23853E-06</td><td>0.37545E-04</td><td>0.64012E-06</td><td>0.57175E-08</td></tr>
  <tr><td>GE 77</td><td>0.17426E-10</td><td>0.33505E-09</td><td>0.0</td><td>0.20010E-06</td><td>0.50742E-04</td><td>0.33489E-04</td><td>0.36072E-05</td></tr>
  <tr><td>AS 77</td><td>0.28312E-13</td><td>0.54635E-12</td><td>0.0</td><td>0.94926E-02</td><td>0.10223E-07</td><td>0.21468E-09</td><td>0.20243E-02</td></tr>
  <tr><td>SE 77M</td><td>0.70890E-20</td><td>0.13630E-18</td><td>0.0</td><td>0.18923E-06</td><td>0.17904E-10</td><td>0.0</td><td>0.71508E-09</td></tr>
  <tr><td>SE 77</td><td>0.90315E-19</td><td>0.18129E-17</td><td>0.56156E-14</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.14109E-05</td></tr>
  <tr><td>SE 79</td><td>0.12011E-11</td><td>0.23767E-09</td><td>0.0</td><td>0.10893E-07</td><td>0.81307E-04</td><td>0.33906E-04</td><td>0.14109E-05</td></tr>
  <tr><td>AS 78</td><td>0.40309E-12</td><td>0.15441E-11</td><td>0.0</td><td>0.68705E-04</td><td>0.70199E-05</td><td>0.25272E-05</td><td>0.56661E-05</td></tr>
  <tr><td>SE 78</td><td>0.50074E-15</td><td>0.90098E-14</td><td>0.23338E-14</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.11559E-03</td></tr>
  <tr><td>AS 79</td><td>0.12686E-12</td><td>0.24741E-11</td><td>0.0</td><td>0.11131E-06</td><td>0.0</td><td>0.0</td><td>0.80664E-02</td></tr>
  <tr><td>SE 79K</td><td>0.71928E-14</td><td>0.13830E-12</td><td>0.0</td><td>0.14358E-05</td><td>0.12504E-05</td><td>0.0</td><td>0.12471E-02</td></tr>
  <tr><td>SE 79</td><td>0.10653E-14</td><td>0.20482E-13</td><td>0.49290E-13</td><td>0.0</td><td>0.24268E-06</td><td>0.33211E-15</td><td>0.48256E-03</td></tr>
  <tr><td>AS 80</td><td>0.82517E-12</td><td>0.16047E-11</td><td>0.0</td><td>0.10503E-07</td><td>0.0</td><td>0.0</td><td>0.14109E-05</td></tr>
  <tr><td>SE 80</td><td>0.16012E-12</td><td>0.33632E-11</td><td>0.15893E-11</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.18503E-01</td></tr>
  <tr><td>BR 80M</td><td>0.23219E-12</td><td>0.44644E-11</td><td>0.0</td><td>0.68786E-04</td><td>0.84750E-07</td><td>0.0</td><td>0.19225E-06</td></tr>
  <tr><td>BR 80</td><td>0.15538E-13</td><td>0.29961E-12</td><td>0.0</td><td>0.69828E-06</td><td>0.86406E-06</td><td>0.11233E-06</td><td>0.12902E-07</td></tr>
  <tr><td>KR 80</td><td>0.47041E-15</td><td>0.90444E-14</td><td>0.43069E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.33613E-04</td></tr>
  <tr><td>AS 81</td><td>0.15775E-13</td><td>0.30311E-12</td><td>0.0</td><td>0.22331E-06</td><td>0.88932E-04</td><td>0.0</td><td>0.34090E-03</td></tr>
  <tr><td>SE 81</td><td>0.52046E-14</td><td>0.10370E-12</td><td>0.0</td><td>0.22401E-04</td><td>0.21955E-06</td><td>0.0</td><td>0.11358E-02</td></tr>
  <tr><td>SE 81M</td><td>0.42784E-08</td><td>0.82260E-07</td><td>0.74144E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.35625E-02</td></tr>
  <tr><td>KR 81M</td><td>0.24475E-22</td><td>0.47058E-21</td><td>0.0</td><td>0.87946E-03</td><td>0.91828E-13</td><td>0.0</td><td>0.22588E-11</td></tr>
  <tr><td>KR 81</td><td>0.33690E-19</td><td>0.64776E-18</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.43316E-08</td></tr>
  <tr><td>SE 82</td><td>0.93834E-12</td><td>0.19041E-10</td><td>0.19582E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.67128E-01</td></tr>
  <tr><td>BR 82M</td><td>0.13438E-13</td><td>0.31432E-12</td><td>0.0</td><td>0.08464E-05</td><td>0.13750E-06</td><td>0.0</td><td>0.13536E-07</td></tr>
  <tr><td>BR 82</td><td>0.14936E-14</td><td>0.28717E-13</td><td>0.0</td><td>0.29133E-05</td><td>0.80388E-05</td><td>0.16369E-05</td><td>0.10685E-05</td></tr>
  <tr><td>KR 82</td><td>0.45840E-12</td><td>0.91136E-11</td><td>0.0</td><td>0.30509E-07</td><td>0.15116E-02</td><td>0.0</td><td>0.15656E-01</td></tr>
  <tr><td>SE 83</td><td>0.49629E-12</td><td>0.95423E-11</td><td>0.0</td><td>0.15456E-06</td><td>0.18299E-03</td><td>0.13716E-03</td><td>0.33787E-01</td></tr>
  <tr><td>BR 83</td><td>0.12516E-09</td><td>0.24056E-08</td><td>0.0</td><td>0.67388E-07</td><td>0.37362E-03</td><td>0.0</td><td>0.10343E-02</td></tr>
  <tr><td>KR 83M</td><td>0.47453E-12</td><td>0.91239E-11</td><td>0.45324E-06</td><td>0.33104E-05</td><td>0.63250E-06</td><td>0.0</td><td>0.33567E-01</td></tr>
  <tr><td>BR 83</td><td>0.42222E-12</td><td>0.81771E-11</td><td>0.42500E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.30610E-01</td></tr>
  <tr><td>SE 84</td><td>0.49632E-12</td><td>0.93955E-11</td><td>0.0</td><td>0.80303E-07</td><td>0.23212E-02</td><td>0.0</td><td>0.10734E-00</td></tr>
  <tr><td>BR 84M</td><td>0.52426E-12</td><td>0.10086E-10</td><td>0.0</td><td>0.68024E-06</td><td>0.25669E-03</td><td>0.28178E-03</td><td>0.43409E-06</td></tr>
  <tr><td>BR 84</td><td>0.51805E-10</td><td>0.99605E-09</td><td>0.0</td><td>0.12683E-08</td><td>0.52147E-02</td><td>0.26074E-02</td><td>0.42894E-04</td></tr>
  <tr><td>KR 84</td><td>0.11538E-11</td><td>0.22184E-10</td><td>0.55002E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.82563E-01</td></tr>
  <tr><td>SE 85</td><td>0.15519E-11</td><td>0.29838E-10</td><td>0.0</td><td>0.19588E-08</td><td>0.14866E-01</td><td>0.0</td><td>0.37549E-01</td></tr>
  <tr><td>BR 85M</td><td>0.12495E-10</td><td>0.26023E-09</td><td>0.0</td><td>0.32424E-08</td><td>0.48715E-02</td><td>0.0</td><td>0.10346E-04</td></tr>
  <tr><td>BR 85</td><td>0.26623E-11</td><td>0.51188E-10</td><td>0.22746E-07</td><td>0.78512E-05</td><td>0.14616E-04</td><td>0.25140E-05</td><td>0.18983E-00</td></tr>
</table>

---

## Page 81

STEADY STATE VALUES FOR THE FISSION PRODUCTS
NUCLIDE CONCENTRATION GM-ATOM/CC
MOLE FRACTION
PCISONING ABS/ABS(FUEL)
ACTIVITY CURIES
POWER DENSITY KW/LITER
GAMMA HEAT KW/LITER
PROCESS RATES MOLES/DAY

<table>
  <tr>
    <th>NUCLIDE</th>
    <th>CONCENTRATION GM-ATOM/CC</th>
    <th>MOLE FRACTION</th>
    <th>PCISONING ABS/ABS(FUEL)</th>
    <th>ACTIVITY CURIES</th>
    <th>POWER DENSITY KW/LITER</th>
    <th>GAMMA HEAT KW/LITER</th>
    <th>PROCESS RATES MOLES/DAY</th>
  </tr>
  <tr><td>KR 85</td><td>0.1772E-12</td><td>0.3417E-11</td><td>0.7394E-08</td><td>0.2449E 00</td><td>0.3072E-10</td><td>0.2457E-12</td><td>0.1292E-01</td></tr>
  <tr><td>Rb 85</td><td>0.7356E-07</td><td>0.1414E-05</td><td>0.8261E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.1015E-02</td></tr>
  <tr><td>Rb 86</td><td>0.6995E-11</td><td>0.1346E-09</td><td>0.0</td><td>0.6054E 08</td><td>0.2801E-01</td><td>0.0</td><td>0.5795E-05</td></tr>
  <tr><td>KR 86</td><td>0.4462E-11</td><td>0.8673E-10</td><td>0.1310E-08</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.3213E-03</td></tr>
  <tr><td>Rb 86M</td><td>0.5650E-15</td><td>0.1087E-13</td><td>0.3</td><td>0.4232E 04</td><td>0.3396E-06</td><td>0.3396E-06</td><td>0.7803E-11</td></tr>
  <tr><td>Rb 86</td><td>0.1995E-10</td><td>0.3846E-09</td><td>0.0</td><td>0.5780E 04</td><td>0.6575E-06</td><td>0.7628E-07</td><td>0.2753E-06</td></tr>
  <tr><td>Rb 87</td><td>0.2208E-08</td><td>0.4265E-07</td><td>0.1880E-07</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.3047E-04</td></tr>
  <tr><td>Rb 87</td><td>0.8770E-11</td><td>0.1899E-09</td><td>0.0</td><td>0.3905E 08</td><td>0.6791E-01</td><td>0.5504E-01</td><td>0.8179E-04</td></tr>
  <tr><td>Rb 87M</td><td>0.1014E-11</td><td>0.1906E-09</td><td>0.3112E-06</td><td>0.6030E 06</td><td>0.6641E-03</td><td>0.2922E-03</td><td>0.4102E-03</td></tr>
  <tr><td>Rb 87</td><td>0.7327E-06</td><td>0.1408E-04</td><td>0.1222E-05</td><td>0.2165E 03</td><td>0.3419E-14</td><td>0.0</td><td>0.1012E-01</td></tr>
  <tr><td>Rb 87M</td><td>0.8632E-15</td><td>0.1659E-13</td><td>0.0</td><td>0.3582E 02</td><td>0.2200E-08</td><td>0.2200E-08</td><td>0.1191E-10</td></tr>
  <tr><td>SR 87</td><td>0.1505E-10</td><td>0.2896E-09</td><td>0.6416E-10</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.2079E-06</td></tr>
  <tr><td>Rb 88</td><td>0.3411E-11</td><td>0.6550E-10</td><td>0.0</td><td>0.9956E 08</td><td>0.5778E-01</td><td>0.0</td><td>0.2824E-05</td></tr>
  <tr><td>KR 88</td><td>0.7031E-11</td><td>0.1353E-09</td><td>0.0</td><td>0.3261E 06</td><td>0.3019E-03</td><td>0.2506E-03</td><td>0.4995E-04</td></tr>
  <tr><td>Rb 88</td><td>0.2276E-11</td><td>0.4575E-10</td><td>0.2533E-10</td><td>0.1047E 07</td><td>0.4010E-03</td><td>0.8422E-04</td><td>0.3283E-04</td></tr>
  <tr><td>Rb 88M</td><td>0.2004E-11</td><td>0.3852E-09</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.1042E-02</td></tr>
  <tr><td>Rb 89</td><td>0.1014E-11</td><td>0.1906E-09</td><td>0.0</td><td>0.1502E 09</td><td>0.4932E-01</td><td>0.0</td><td>0.8398E-06</td></tr>
  <tr><td>KR 89</td><td>0.6302E-11</td><td>0.1215E-09</td><td>0.0</td><td>0.1537E 08</td><td>0.1554E-01</td><td>0.7381E-02</td><td>0.3236E-03</td></tr>
  <tr><td>Rb 89</td><td>0.7831E-10</td><td>0.1505E-08</td><td>0.0</td><td>0.3956E 08</td><td>0.1695E-01</td><td>0.1356E-01</td><td>0.1080E-05</td></tr>
  <tr><td>SR 89</td><td>0.4138E-06</td><td>0.7956E-05</td><td>0.2395E-05</td><td>0.4302E 08</td><td>0.3741E-02</td><td>0.0</td><td>0.5711E-02</td></tr>
  <tr><td>Y 89</td><td>0.2757E-06</td><td>0.5301E-05</td><td>0.4291E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.2283E-03</td></tr>
  <tr><td>KR 90</td><td>0.5104E-11</td><td>0.7201E-10</td><td>0.0</td><td>0.3015E 08</td><td>0.3919E-01</td><td>0.2634E-01</td><td>0.8093E-04</td></tr>
  <tr><td>Rb 90</td><td>0.3287E-10</td><td>0.6281E-09</td><td>0.0</td><td>0.9324E 08</td><td>0.5942E-01</td><td>0.1000E-01</td><td>0.4508E-03</td></tr>
  <tr><td>SP 90</td><td>0.3247E-04</td><td>0.6281E-03</td><td>0.8213E-03</td><td>0.1721E 08</td><td>0.5424E-03</td><td>0.0</td><td>0.1779E-09</td></tr>
  <tr><td>Y 90M</td><td>0.2145E-15</td><td>0.4132E-14</td><td>0.0</td><td>0.8971E 01</td><td>0.8829E-09</td><td>0.8829E-09</td><td>0.1779E-09</td></tr>
  <tr><td>Y 90</td><td>0.7866E-08</td><td>0.1516E-06</td><td>0.3192E-06</td><td>0.1598E 08</td><td>0.2210E-02</td><td>0.0</td><td>0.6529E-02</td></tr>
  <tr><td>ZR 90</td><td>0.4095E-06</td><td>0.7482E-05</td><td>0.4742E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.8486E-01</td></tr>
  <tr><td>KR 91</td><td>0.1047E-11</td><td>0.2013E-10</td><td>0.0</td><td>0.4461E 08</td><td>0.1380E-01</td><td>0.0</td><td>0.8686E-02</td></tr>
  <tr><td>Rb 91</td><td>0.1504E-10</td><td>0.2891E-09</td><td>0.0</td><td>0.9757E 08</td><td>0.4123E-01</td><td>0.1257E-01</td><td>0.2075E-06</td></tr>
  <tr><td>SP 91</td><td>0.7866E-08</td><td>0.1516E-06</td><td>0.3192E-06</td><td>0.1598E 08</td><td>0.2210E-02</td><td>0.0</td><td>0.6529E-02</td></tr>
  <tr><td>Y 91</td><td>0.3959E-09</td><td>0.7682E-08</td><td>0.0</td><td>0.6221E 08</td><td>0.4913E-02</td><td>0.2158E-04</td><td>0.3525E-03</td></tr>
  <tr><td>Y 91M</td><td>0.4254E-06</td><td>0.8176E-05</td><td>0.5257E-05</td><td>0.3517E 08</td><td>0.3597E-02</td><td>0.2158E-04</td><td>0.3525E-03</td></tr>
  <tr><td>ZR 91</td><td>0.1390E-05</td><td>0.2672E-04</td><td>0.5148E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.2877E-03</td></tr>
  <tr><td>KR 92</td><td>0.2296E-12</td><td>0.4416E-11</td><td>0.0</td><td>0.3576E 08</td><td>0.1248E-01</td><td>0.0</td><td>0.6220E-03</td></tr>
  <tr><td>Rb 92</td><td>0.1246E-11</td><td>0.2400E-10</td><td>0.0</td><td>0.1106E 09</td><td>0.5502E-01</td><td>0.0</td><td>0.1723E-07</td></tr>
  <tr><td>SP 92</td><td>0.2304E-08</td><td>0.4434E-07</td><td>0.0</td><td>0.1143E 08</td><td>0.2309E-01</td><td>0.1940E-01</td><td>0.3182E-04</td></tr>
  <tr><td>Y 92</td><td>0.3413E-09</td><td>0.6823E-08</td><td>0.0</td><td>0.1150E 08</td><td>0.3187E-01</td><td>0.8496E-02</td><td>0.6634E-03</td></tr>
  <tr><td>ZR 92</td><td>0.3207E-05</td><td>0.6170E-04</td><td>0.1259E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.6634E-03</td></tr>
  <tr><td>KR 93</td><td>0.3976E-13</td><td>0.7644E-12</td><td>0.0</td><td>0.9286E 07</td><td>0.5171E-02</td><td>0.0</td><td>0.7270E-04</td></tr>
  <tr><td>Rb 93</td><td>0.1494E-11</td><td>0.2873E-10</td><td>0.0</td><td>0.1246E 09</td><td>0.4911E-01</td><td>0.0</td><td>0.2062E-07</td></tr>
  <tr><td>SP 93</td><td>0.1281E-09</td><td>0.2464E-08</td><td>0.0</td><td>0.1247E 09</td><td>0.5753E-01</td><td>0.3567E-01</td><td>0.1768E-05</td></tr>
  <tr><td>Y 93</td><td>0.9685E-08</td><td>0.1862E-06</td><td>0.0</td><td>0.1232E 09</td><td>0.2436E-01</td><td>0.4872E-02</td><td>0.8019E-02</td></tr>
  <tr><td>ZR 93</td><td>0.3330E-05</td><td>0.6403E-04</td><td>0.2534E-03</td><td>0.3286E 02</td><td>0.9416E-10</td><td>0.0</td><td>0.6897E-02</td></tr>
  <tr><td>Y 93M</td><td>0.3413E-09</td><td>0.6823E-08</td><td>0.0</td><td>0.1150E 08</td><td>0.3051E-01</td><td>0.0</td><td>0.1150E-03</td></tr>
  <tr><td>NB 93</td><td>0.1963E-04</td><td>0.3785E-03</td><td>0.2306E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.4507E-13</td></tr>
  <tr><td>KR 94</td><td>0.5473E-14</td><td>0.1052E-12</td><td>0.0</td><td>0.1826E 07</td><td>0.7916E-03</td><td>0.0</td><td>0.7060E-05</td></tr>
  <tr><td>PS 94</td><td>0.3063E-12</td><td>0.5901E-11</td><td>0.0</td><td>0.4544E 08</td><td>0.2953E-01</td><td>0.0</td><td>0.4235E-08</td></tr>
  <tr><td>SR 94</td><td>0.1784E-10</td><td>0.3430E-09</td><td>0.0</td><td>0.1068E 09</td><td>0.3444E-01</td><td>0.2169E-01</td><td>0.2462E-06</td></tr>
  <tr><td>Y 94</td><td>0.2781E-09</td><td>0.5365E-08</td><td>0.0</td><td>0.1061E 09</td><td>0.4162E-01</td><td>0.1415E-01</td><td>0.2306E-03</td></tr>
  <tr><td>ZP 94</td><td>0.3257E-05</td><td>0.6283E-04</td><td>0.0</td><td>0.4994E-05</td><td>0.0</td><td>0.0</td><td>0.6742E-06</td></tr>
  <tr><td>Y 95</td><td>0.1281E-09</td><td>0.2464E-08</td><td>0.0</td><td>0.1247E 09</td><td>0.5753E-01</td><td>0.3567E-01</td><td>0.1768E-05</td></tr>
  <tr><td>SR 95</td><td>0.8707E-11</td><td>0.1674E-10</td><td>0.0</td><td>0.3674E 08</td><td>0.3035E-01</td><td>0.0</td><td>0.1201E-06</td></tr>
  <tr><td>Y 95</td><td>0.1613E-09</td><td>0.3101E-08</td><td>0.0</td><td>0.1152E 09</td><td>0.3339E-01</td><td>0.7001E-02</td><td>0.1335E-03</td></tr>
  <tr><td>ZR 95</td><td>0.9429E-06</td><td>0.1813E-04</td><td>0.0</td><td>0.7843E 08</td><td>0.9923E-02</td><td>0.8146E-02</td><td>0.1951E-00</td></tr>
  <tr><td>NB 95M</td><td>0.1167E-12</td><td>0.2237E-11</td><td>0.0</td><td>0.1677E 08</td><td>0.1807E-07</td><td>0.1807E-07</td><td>0.8323E-02</td></tr>
</table>

---

## Page 82

STEADY STATE VALUES FOR THE FISSION PRECURSORS
NUCLIDE CONCENTRATION GM-ATOM/CC MOLE FRACTION ABS/ABS(FUEL) POISONING ACTIVITY CURVES POWER DENSITY GAMMA HEAT PROCESS RATES KW/LITER KW/LITER MOLES/DAY
NB 95 0.57029E-11 0.10965E-09 0.30361E-09 0.48095E 03 0.32673E-06 0.30876E-06 0.40757E 00
MO 95 0.85733E-13 0.16484E-11 0.33119E-10 0.0 0.0 0.0 0.61435E-02
Y 96 0.16464E-10 0.60466E-09 0.0 0.10712E 09 0.77037E-01 0.53926E-01 0.26203E-04
Zr 96 0.27444E-05 0.52806E-04 0.16920E-05 0.0 0.0 0.0 0.56851E-04
NR 96 0.86696E-14 0.16534E-12 0.0 0.48513E 02 0.58013E-07 0.52211E-07 0.61462E-03
MO 96 0.36045E-17 0.62604E-16 0.26159E-15 0.0 0.0 0.0 0.82455E-06
Zr 97 0.12027E-07 0.24715E-06 0.0 0.10036E 09 0.32350E-01 0.0 0.10195E-05
ZR 97 0.13042E-07 0.26153E-06 0.0 0.09852E 08 0.12231E-01 0.99071E-03 0.27065E-02
NR 97M 0.55090E-11 0.86674E-10 0.0 0.35096E 08 0.73949E-02 0.73949E-02 0.14203E-00
NR 97 0.28771E-11 0.55319E-10 0.0 0.31109E 06 0.26147E-02 0.15165E-03 0.37960E-00
MO 97 0.22528E-12 0.43315E-11 0.13557E-10 0.0 0.0 0.0 0.22816E-01
Zr 98 0.12219E-10 0.23493E-09 0.0 0.95126E 08 0.74955E-02 0.0 0.25293E-05
NR 98M 0.74761E-11 0.10508E-09 0.0 0.21316E 03 0.14611E-01 0.0 0.23955E-00
NR 98 0.26415E-11 0.45621E-10 0.0 0.46135E 03 0.38117E-04 0.74600E-04 0.18101E-01
MO 98 0.15484E-11 0.10466E-10 0.25647E-10 0.0 0.0 0.0 0.26625E-00
NB 99 0.55559E-11 0.10692E-09 0.0 0.18022E 08 0.72403E-02 0.0 0.25937E-00
MO 99 0.13369E-11 0.25755E-10 0.0 0.25892E 04 0.17892E-05 0.51886E-06 0.23316E-00
TC 99M 0.16666E-15 0.32097E-14 0.0 0.34085E 01 0.11066E-08 0.0 0.75793E-04
TC 99 0.25241E-15 0.48453E-14 0.0 0.11253E-13 0.17624E-08 0.0 0.11655E-04
TC 99 0.13071E-15 0.25141E-14 0.0 0.15315E-13 0.0 0.0 0.14211E-15
NR 100 0.23246E-11 0.19846E-10 0.0 0.49399E 06 0.15199E-01 0.73585E-02 0.24690E-00
MO100 0.10342E-11 0.19846E-10 0.0 0.15376E-10 0.0 0.0 0.18332E-00
TC100 0.57823E-24 0.11118E-22 0.0 0.15889E-04 0.62173E-13 0.0 0.33295E-12
RU100 0.11784E-23 0.22665E-22 0.14862E-21 0.0 0.0 0.0 0.15777E-11
NB101 0.27344E-13 0.52754E-10 0.0 0.21288E 08 0.49052E-02 0.0 0.56146E-01
MO101 0.15194E-11 0.29211E-10 0.0 0.81012E 06 0.12162E-02 0.97296E-03 0.20096E-00
TC101 0.67227E-15 0.13445E-14 0.0 0.32095E 04 0.46446E-04 0.17484E-04 0.19795E-01
RU101 0.23246E-11 0.19846E-10 0.0 0.49399E 06 0.15199E-01 0.73585E-02 0.24690E-00
MO102 0.31607E-11 0.07771E-10 0.0 0.22370E 07 0.46866E-03 0.0 0.20276E-00
TC102M 0.73543E-13 0.14140E-11 0.0 0.12723E 06 0.35488E-03 0.25551E-02 0.13232E-01
Y102 0.10646E-13 0.20116E-12 0.0 0.97746E 06 0.37469E-03 0.0 0.76657E-03
RU102 0.81960E-13 0.15758E-11 0.0 0.33301E-11 0.0 0.0 0.21290E-01
MC103 0.17140E-13 0.32954E-10 0.0 0.12414E 08 0.44105E-02 0.0 0.54900E-01
RU103 0.35566E-12 0.70112E-10 0.0 0.52866E 07 0.26109E-02 0.0 0.42816E-01
RU103M 0.39332E-17 0.75623E-16 0.0 0.53720E 06 0.58685E-10 0.0 0.39466E-07 0.93348E-01
RH103 0.39356E-19 0.75631E-18 0.0 0.16082E-15 0.0 0.0 0.0 0.54352E-07
MO104 0.99456E-12 0.19128E-10 0.0 0.59577E 07 0.32709E-02 0.31400E-02 0.35991E-01
TC104 0.42827E-12 0.82345E-11 0.0 0.18523E 06 0.64946E-03 0.50008E-03 0.61478E-01
RU104 0.13743E-13 0.26423E-12 0.0 0.21416E-12 0.0 0.0 0.0 0.53232E-02
RH104M 0.16200E-15 0.31162E-14 0.0 0.28612E-08 0.44266E-17 0.0 0.43592E-14
RH104 0.10431E-15 0.20055E-14 0.0 0.41296E-06 0.27212E-14 0.0 0.15265E-16 0.23513E-15
MO105 0.40019E-12 0.76944E-11 0.0 0.46735E 07 0.25861E-02 0.0 0.98512E-02
TC105 0.65027E-13 0.12503E-11 0.0 0.37973E 07 0.15517E-02 0.0 0.22249E-02
RU105 0.28110E-12 0.54047E-11 0.0 0.82151E 04 0.73772E-05 0.47214E-05 0.41139E-01
RH105M 0.34435E-15 0.66202E-14 0.0 0.35742E 04 0.54948E-06 0.0 0.81939E-04
RH105 0.26285E-15 0.50968E-14 0.0 0.15140E-09 0.60112E-09 0.21039E-09 0.15767E-03
TC106 0.71090E-13 0.13777E-11 0.0 0.07511E-16 0.0 0.0 0.0 0.98106E-07
RU106 0.19596E-12 0.37477E-11 0.0 0.24740E 07 0.15230E-02 0.30460E-03 0.45922E-02
RU106M 0.18355E-12 0.35291E-11 0.0 0.11296E-11 0.0 0.0 0.0 0.22594E-01
RH106M 0.72958E-20 0.14028E-18 0.0 0.43691E-03 0.86006E-11 0.78265E-11 0.10014E-07
RH106 0.10065E-18 0.19352E-17 0.0 0.15679E 01 0.29808E-08 0.35769E-09 0.23384E-07
RH106 0.11631E-18 0.22363E-17 0.0 0.19556E-17 0.0 0.0 0.0 0.67850E-07
RU107 0.21991E-12 0.42282E-11 0.0 0.40763E 06 0.23398E-03 0.31353E-04 0.12075E-01

---

## Page 83

STEADY STATE VALUES FOR THE FISSION PRODUCTS
NUCLIDE    CONCENTRATION CM-ATOM/CC    ATOMIC FRACTION    POISONING ABS/ABS(FUEL)    ACTIVITY CURIES    POWER DENSITY KW/LITER    GAMMA HEAT KW/LITER    PROCESS RATES MOLES/DAY

RH107    0.25495E-13    0.56660E-12    0.0    0.0    0.1042E 05    0.7950E-05    0.3100E-05    0.5447E-02
PD107M    0.6005E-16    0.11553E-14    0.0    0.0    0.1275E 04    0.3341E-06    0.3341E-06    0.1505E-04
PD107    0.7136E-15    0.13721E-13    0.1413E-12    0.0    0.0    0.0    0.0    0.3546E-03
PU108    0.10124E-12    0.1946E-11    0.0    0.0    0.1751E 06    0.3413E-04    0.0    0.5647E-02
RH108    0.4276E-14    0.8221E-13    0.0    0.0    0.1175E 06    0.1263E-03    0.2022E-04    0.3442E-03
RH109    0.1816E-15    0.3422E-14    0.0    0.0    0.0    0.0    0.0    0.1711E-03
PH109    0.3235E-13    0.6220E-12    0.0    0.0    0.5037E 06    0.1613E-03    0.9612E-04    0.6833E-03
PD109M    0.1235E-22    0.3746E-21    0.0    0.0    0.2045E-04    0.9736E-14    0.0    0.6695E-11
PD109    0.3734E-13    0.7181E-12    0.0    0.0    0.3597E 03    0.9711E-07    0.0    0.4326E-02
AG109M    0.1430E-16    0.2749E-15    0.0    0.0    0.1672E 03    0.1429E-07    0.0    0.2692E-05
AG109    0.1239E-16    0.2382E-15    0.0    0.0    0.5304E-13    0.0    0.0    0.6019E-05
RH110    0.5621E-14    0.1086E-12    0.0    0.0    0.5251E 06    0.1920E-03    0.4756E-05    0.2447E-04
RH110M    0.3147E-24    0.6015E-23    0.2749E-21    0.0    0.6725E-11    0.9461E-19    0.9073E-19    0.3588E-12
AG110    0.3291E-23    0.4329E-22    0.0    0.0    0.6302E-04    0.2300E-12    0.6211E-14    0.2121E-11
Cd110    0.3351E-16    0.4642E-15    0.2383E-14    0.0    0.0    0.0    0.0    0.6936E-11
PD111M    0.3489E-15    0.6692E-14    0.0    0.0    0.8212E 01    0.1400E-08    0.0    0.2480E-04
PD111    0.3397E-13    0.6531E-12    0.0    0.0    0.1202E 05    0.4499E-05    0.0    0.2298E-02
AG111M    0.6075E-15    0.1166E-13    0.0    0.0    0.3835E 04    0.2074E-06    0.0    0.8680E-04
Cd111M    0.1018E-23    0.1926E-22    0.0    0.0    0.2051E 00    0.1527E-09    0.0    0.1103E-07
Cd111    0.6715E-13    0.1251E-11    0.0    0.0    0.1607E-06    0.0393E-17    0.5660E-17    0.2073E-18
PD112    0.2285E-13    0.4395E-12    0.0    0.0    0.1412E 03    0.5211E-08    0.0    0.1633E-02
AG112    0.1044E-16    0.2003E-15    0.0    0.0    0.4236E 00    0.1124E-09    0.4745E-09    0.2379E-05
Cd112M    0.8730E-15    0.1678E-13    0.2638E-11    0.0    0.0    0.0    0.0    0.1807E-07
Cd112    0.1917E-13    0.3685E-12    0.0    0.0    0.1064E 06    0.4110E-04    0.0    0.7188E-03
Cd113M    0.9351E-16    0.1806E-14    0.0    0.0    0.3463E 04    0.1639E-05    0.0    0.5026E-03
Cd113    0.1050E-16    0.2064E-14    0.0    0.0    0.1176E 03    0.1925E-06    0.1424E-06    0.1091E-02
Cd114M    0.1590E-15    0.2664E-14    0.0    0.0    0.1465E-03    0.4681E-14    0.4681E-17    0.2869E-10
Cd114    0.2553E-10    0.5679E-09    0.6334E-05    0.0    0.0    0.0    0.0    0.6114E-05
IN113    0.3302E-17    0.6350E-16    0.8362E-14    0.0    0.0    0.0    0.0    0.6636E-12
PD114    0.2137E-13    0.4110E-12    0.0    0.0    0.6534E 05    0.3028E-04    0.0    0.9999E-03
AG114    0.6485E-15    0.1247E-13    0.0    0.0    0.6060E 05    0.3305E-04    0.1326E-04    0.3543E-04
Cd115M    0.8731E-19    0.1750E-17    0.0    0.0    0.0416E-05    0.3246E-15    0.7791E-16    0.3807E-15
Cd115    0.2136E-17    0.4108E-16    0.0    0.0    0.1386E-04    0.1576E-14    0.1576E-17    0.4422E-18
SN114    0.3486E-18    0.6704E-17    0.3712E-18    0.0    0.0    0.0    0.0    0.7217E-13
PD115    0.1538E-13    0.3149E-12    0.0    0.0    0.1700E 06    0.8850E-04    0.0    0.4349E-03
AG115M    0.1292E-14    0.2445E-13    0.0    0.0    0.3018E 05    0.1457E-04    0.0    0.6209E-04
AG115    0.8828E-14    0.1697E-12    0.0    0.0    0.3436E 04    0.4709E-05    0.2681E-05    0.1092E-02
Cd115M    0.9370E-14    0.1814E-12    0.0    0.0    0.1178E 04    0.1159E-06    0.1704E-07    0.1956E-05
Cd115    0.3077E-11    0.5916E-10    0.0    0.0    0.8898E 00    0.7139E-09    0.2460E-09    0.1837E-05
IN115M    0.1426E-09    0.2742E-07    0.0    0.0    0.0    0.0    0.0    0.6369E-06
IN115    0.1137E-09    0.2187E-08    0.0    0.0    0.0    0.0    0.0    0.2952E-03
AG116    0.2009E-13    0.3883E-12    0.0    0.0    0.6257E 05    0.5950E-04    0.0    0.9530E-03
Cd116M    0.3939E-09    0.7574E-07    0.0    0.0    0.0    0.0    0.0    0.8154E-03
Cd116    0.1615E-11    0.3147E-10    0.0    0.0    0.2356E 05    0.2951E-05    0.0    0.3311E-07
IN116M    0.1777E-16    0.3414E-15    0.0    0.0    0.0    0.0    0.0    0.0871E-03
IN116    0.7635E-09    0.1448E-07    0.0    0.0    0.0    0.0    0.0    0.1580E-03
AG117    0.1540E-13    0.2961E-12    0.0    0.0    0.1090E 06    0.3945E-04    0.0    0.5112E-03
Cd117M    0.1815E-14    0.3490E-13    0.0    0.0    0.6527E 02    0.1647E-07    0.0    0.3931E-08
Cd117    0.4074E-11    0.7833E-10    0.0    0.0    0.2202E 06    0.5617E-04    0.4044E-04    0.8433E-06
IN117M    0.3275E-10    0.6296E-08    0.0    0.0    0.2201E 06    0.1681E-04    0.4707E-05    0.6779E-06
IN117    0.5847E-12    0.1124E-10    0.0    0.0    0.1035E 06    0.1447E-04    0.8249E-06    0.1210E-06

---

## Page 84

STEADY STATE VALUES FOR THE FISSION PRODUCTS
NUCILE CONCENTRATION GM/ATOMIC
MOLE FRACTION ABS/ABS(FUEL)
ACTIVITY CURIES
POWER DENSITY KW/LITER
GAMMA HEAT KW/LITER
PROCESS RATES MOLES/DAY

SN117M 0.12193E-12 0.23443E-11 0.0 0.47087E 02 0.21394E-08 0.0 0.25235E-07
SN117 0.56272E-06 0.10920E-06 0.0 0.36885E-06 0.0 0.0 0.11649E-02
CD118 0.19977E-11 0.39313E-10 0.0 0.21217E-10 0.0 0.12065E-06 0.0 0.41248E-06
IN118M 0.24441E-18 0.46994E-17 0.0 0.43246E 00 0.20322E-09 0.16460E-09 0.50594E-13
IN118 0.33884E-14 0.65156E-13 0.0 0.31666E 06 0.87078E-04 0.43603E-05 0.70147E-09
SN118 0.41377E-08 0.15646E-05 0.96646E-05 0.0 0.0 0.0 0.16845E-02
CD119M 0.55154E-13 0.10504E-11 0.0 0.15903E 06 0.34175E-04 0.0 0.11417E-07
IN119M 0.29374E-12 0.39274E-11 0.0 0.15903E 06 0.34175E-04 0.0 0.42283E-07
IN119 0.73517E-12 0.10822E-10 0.0 0.18292E-11 0.0 0.10372E-04 0.36133E-06 0.15224E-06
IN119 0.42902E-14 0.62464E-13 0.45670E-13 0.0 0.15901E 06 0.33488E-05 0.18753E-06 0.28787E-09
SN119M 0.13146E-10 0.25272E-09 0.0 0.28426E 03 0.36245E-08 0.0 0.27208E-05
SN119 0.81230E-09 0.15618E-06 0.33953E-06 0.0 0.0 0.0 0.16815E-02
CD120 0.43226E-11 0.83111E-12 0.0 0.33616E 06 0.60316E-04 0.0 0.86554E-08
IN120M 0.11586E-14 0.22118E-13 0.15616E-15 0.0 0.16494E 06 0.61526E-04 0.42450E-05 0.23880E-05
IN120 0.24627E-10 0.48555E-09 0.25105E-07 0.0 0.16840E 06 0.37096E-04 0.58354E-04 0.34327E-08
SN120 0.86572E-08 0.16630E-06 0.25105E-07 0.0 0.0 0.0 0.31618E-02
CD121 0.15275E-12 0.29396E-11 0.0 0.33976E 05 0.96377E-04 0.72283E-04 0.31618E-07
IN121M 0.13529E-12 0.26012E-11 0.0 0.33976E 05 0.74472E-04 0.0 0.28004E-07
IN121 0.33080E-24 0.46360E-23 0.0 0.51505E-05 0.15202E-14 0.68407E-15 0.68475E-19
SN121M 0.10941E-13 0.21036E-12 0.0 0.21310E-02 0.54038E-13 0.0 0.22246E-08
SN121 0.70199E-10 0.13494E-08 0.0 0.33708E 06 0.54046E-05 0.0 0.14519E-04
SN122M 0.64111E-08 0.12568E-06 0.13683E-05 0.0 0.0 0.0 0.17515E-02
SN122 0.42721E-07 0.07814E-06 0.0 0.65046E 03 0.32492E-03 0.16896E-03 0.0 0.20226E-02
SN122M 0.14119E-07 0.27146E-06 0.27059E-07 0.0 0.0 0.0 0.0 0.0 0.0
SB122M 0.39241E-15 0.73575E-14 0.0 0.70885E 03 0.16452E-07 0.0 0.79160E-10
SB122 0.35946E-11 0.64187E-10 0.0 0.65482E 04 0.10651E-05 0.45801E-06 0.74487E-06
TE122M 0.49952E-15 0.96045E-14 0.0 0.15956E-13 0.0 0.0 0.35736E-04
IN123M 0.62612E-13 0.12038E-11 0.0 0.81245E 06 0.37427E-03 0.26445E-03 0.12961E-07
IN123 0.15178E-11 0.28612E-10 0.0 0.85591E 06 0.41075E-04 0.29152E-04 0.36700E-05
SN123M 0.08582E-08 0.16942E-07 0.0 0.81712E 05 0.59099E-05 0.0 0.20226E-03
SN123 0.41738E-11 0.80250E-10 0.0 0.92346E 05 0.79371E-04 0.0 0.66347E-02
SB123 0.21516E-07 0.41348E-06 0.96662E-05 0.0 0.0 0.0 0.0 0.0 0.0
TE123M 0.82963E-24 0.15951E-22 0.0 0.33838E-10 0.10951E-19 0.0 0.18992E-12
IN124 0.16618E-23 0.31951E-22 0.0 0.70774E-20 0.0 0.0 0.38042E-12
SN124M 0.10773E-13 0.20712E-12 0.0 0.12580E 07 0.79444E-03 0.37846E-03 0.22299E-08
SB124M 0.52629E-26 0.10107E-24 0.0 0.48081E-07 0.0 0.0 0.66767E-02
SN124 0.82692E-10 0.15899E-08 0.0 0.45643E-05 0.74541E-04 0.24339E-05 0.19395E-05 0.17117E-04
TE124 0.55676E-15 0.10705E-13 0.0 0.41496E-13 0.0 0.0 0.39830E-04
SN125M 0.71457E-12 0.13739E-10 0.0 0.57351E 06 0.97528E-04 0.29363E-04 0.14761E-06
SN125 0.15171E-08 0.29170E-07 0.0 0.87260E 06 0.12764E-03 0.11615E-04 0.31404E-03
SB125 0.32697E-07 0.62868E-06 0.58973E-06 0.0 0.17926E 06 0.14536E-04 0.79949E-05 0.67684E-02
TE125M 0.91317E-14 0.17973E-12 0.0 0.43352E 06 0.32141E-10 0.0 0.37106E-03
TE125 0.81170E-14 0.15192E-12 0.0 0.82577E-12 0.0 0.0 0.94581E-02
SN126M 0.45691E-07 0.87851E-06 0.15835E-06 0.0 0.17828E 07 0.25039E-04 0.95114E-05 0.90064E-06
SB126M 0.43509E-11 0.83659E-10 0.0 0.16195E 07 0.42924E-03 0.24896E-03 0.77507E-03
SB126 0.37443E-08 0.71992E-07 0.0 0.16195E 07 0.0 0.0 0.86905E-02
TE126M 0.12148E-12 0.23357E-11 0.0 0.36330E-11 0.0 0.0 0.0 0.0 0.0
SN127M 0.95610E-16 0.18464E-14 0.0 0.16462E 03 0.28910E-07 0.12062E-07 0.17721E-10
SN127 0.31710E-09 0.60620E-08 0.0 0.10660E 06 0.14650E-02 0.35711E-02
SB127M 0.74525E-08 0.14299E-06 0.0 0.10370E 06 0.13772E-02 0.09325E-03 0.12109E-01
TE127M 0.16925E-12 0.32544E-11 0.0 0.83958E 01 0.35796E-09 0.0 0.42792E-01
TE127 0.59950E-12 0.11572E-10 0.0 0.82755E 04 0.10417E-05 0.15826E-07 0.42792E-01
T127 0.16842E-09 0.32382E-08 0.75677E-07 0.0 0.0 0.0 0.13945E-03
SN127M 0.14963E-09 0.28770E-08 0.0 0.19744E 06 0.23931E-02 0.15555E-02 0.30974E-04

---

## Page 85

STEADY STATE VALUES FOR THE FISSION PRODUCTS
NUCLIDE CONCENTRATION MOLE FRACTION
GM-ATOM/CC

POISONING ABS/ABS(FUEL)
ACTIVITY CURIES
POWER DENSITY KW/LITER
GAMMA HEAT KW/LITER
PROCESS RATES MOLES/DAY

SR128M 0.27059E-10 0.52027E-09 0.0 0.19151E 08 0.75808E-02 0.45257E-02 0.56013E-05
Sr128 0.17776E-09 0.34179E-08 0.0 0.25629E 07 0.13060E-02 0.11206E-02 0.36776E-04
Te128 0.16110E-11 0.30975E-10 0.39967E-1C 0.0 0.0 0.0 0.0 0.11525E 00
I128 0.57228E-14 0.11003E-12 0.0 0.17821E 04 0.24858E-06 0.42359E-07 0.47385E-08
Xe128 0.12399E-15 0.23820E-14 0.38121E-11 0.0 0.0 0.0 0.0 0.88629E-05
Sn129M 0.27791E-09 0.53435E-08 0.0 0.36062E 08 0.97111E-02 0.56335E-02 0.57528E-05
Sn129 0.11019E-09 0.21490E-07 0.0 0.25015E 07 0.70172E-02 0.50876E-02 0.24409E-03
Te129 0.94132E-12 0.18496E-10 0.0 0.15256E 09 0.23422E-07 0.29104E-08 0.08813E-01
Te129 0.16959E-11 0.32607E-10 0.0 0.19135E 06 0.53019E-04 0.79529E-05 0.11913E 00
I129 0.38559E-08 0.74137E-07 0.15956E-05 0.33575E-02 0.35114E-13 0.0 0.0 0.31926E-02
Xe129M 0.23992E-21 0.46129E-20 0.0 0.19792E-17 0.16214E-06 0.15776E-16 0.0 0.17210E-10
Xe129 0.96495E-15 0.18907E-13 0.20389E-05 0.0 0.0 0.0 0.0 0.67744E-04
Sn130 0.16066E-10 0.30898E-09 0.0 0.48108E 08 0.0 0.0 0.0 0.33256E-04
Sn130M 0.21656E-10 0.41881E-09 0.0 0.24025E 08 0.11440E-01 0.72073E-02 0.66166E-05
Te130 0.35678E-11 0.68161E-10 0.11512E-07 0.0 0.0 0.0 0.0 0.21106E-04
Te130 0.29944E-14 0.51902E-13 0.0 0.22843E 04 0.32726E-07 0.0 0.0 0.22351E-08
I130 0.13662E-11 0.26267E-10 0.26183E-09 0.14296E 05 0.30312E-05 0.23644E-05 0.11312E-05
Xe130 0.10607E-14 0.20354E-13 0.32638E-10 0.0 0.0 0.0 0.0 0.75880E-04
Sn131 0.23855E-10 0.45868E-09 0.0 0.54622E 08 0.15651E-01 0.0 0.0 0.49319E-04
Sn131M 0.13178E-10 0.25317E-09 0.0 0.54615E 08 0.14475E-01 0.73823E-02 0.36319E-04
Te131 0.67462E-12 0.12818E-10 0.0 0.22305E 07 0.19725E-05 0.15875E-05 0.0 0.24377E-01
Te131 0.33656E-11 0.64777E-10 0.0 0.10483E 07 0.53433E-03 0.13356E-03 0.22919E 00
I131 0.39267E-08 0.75492E-07 0.10151E-06 0.26373E 07 0.26221E-03 0.15051E-03 0.32513E-02
Xe131M 0.15436E-14 0.29673E-13 0.0 0.57499E-09 0.70711E 00 0.53162E-10 0.0 0.11040E-03
Xe131 0.82990E-12 0.15949E-10 0.0 0.24161E-05 0.0 0.0 0.0 0.59342E-01
Sn132 0.23347E-10 0.44898E-09 0.0 0.82417E 08 0.23672E-01 0.0 0.0 0.48328E-04
Sn132M 0.22428E-10 0.43440E-09 0.0 0.82616E 08 0.39769E-01 0.0 0.0 0.48300E-03
Te132 0.12878E-11 0.11189E-09 0.0 0.10115E 07 0.07451E-05 0.08444E-06 0.0 0.49638E-00
Te132 0.47418E-10 0.09690E-09 0.0 0.26610E 07 0.10293E-02 0.80288E-03 0.30955E-04
Xe132 0.19781E-12 0.33302E-11 0.14867E-08 0.0 0.0 0.0 0.0 0.14151E-01
Sr133 0.34666E-10 0.66587E-09 0.0 0.64258E 08 0.25408E-01 0.0 0.0 0.71759E-05
Te133M 0.61259E-11 0.11778E-09 0.0 0.95383E 06 0.10101E-02 0.61616E-03 0.42738E 00
Te133 0.12847E-11 0.24701E-10 0.0 0.86014E 06 0.66637E-03 0.54313E-03 0.84708E-01
I133 0.21045E-08 0.40525E-07 0.0 0.15302E 08 0.20077E-02 0.10474E-02 0.11753E-02
Xe133M 0.52005E-12 0.09344E-10 0.0 0.95506E 02 0.22717E-08 0.0 0.0 0.65656E-02
Xe133 0.91809E-12 0.17452E-10 0.14853E-05 0.94189E 03 0.78508E-07 0.0 0.0 0.65665E-01
Sr134 0.54453E-09 0.10470E-07 0.0 0.75528E-06 0.0 0.0 0.0 0.75145E-05
Te134 0.31527E-12 0.06418E-11 0.0 0.98182E 08 0.51763E-01 0.0 0.0 0.65261E-07
Te134 0.71955E-11 0.13816E-09 0.0 0.76508E-11 0.13319E 07 0.16752E-02 0.0 0.49895E-00
I134 0.11459E-09 0.22023E-08 0.0 0.16956E 09 0.79154E-02 0.44431E-02 0.54881E-04
Xe134M 0.15259E-11 0.29331E-10 0.0 0.98143E-08 0.0 0.0 0.0 0.10917E-03
Xe134 0.12148E-09 0.23356E-08 0.0 0.19176E-06 0.87717E 03 0.22243E-06 0.19796E-06 0.16746E-02
Ba134 0.33501E-09 0.64642E-08 0.0 0.35670E-08 0.0 0.0 0.0 0.46231E-03
Te135 0.32586E-11 0.62653E-10 0.0 0.52486E 08 0.31766E-01 0.0 0.0 0.64233E-01
I135 0.43144E-08 0.83030E-07 0.0 0.83634E 08 0.27318E-01 0.22948E-01 0.35756E-02
Xe135M 0.15930E-11 0.30578E-10 0.0 0.11186E-02 0.79366E 06 0.18142E-03 0.18182E-03 0.10520E-00
Xe135 0.52151E-11 0.10021E-09 0.0 0.39090E-02 0.19261E-04 0.88599E-05 0.91770E-02
Xe135M 0.74518E-07 0.14340E-05 0.0 0.20716E-04 0.34800E 01 0.43231E-01 0.10292E-02
Xe135 0.26516E-15 0.51049E-14 0.0 0.12004E 01 0.46089E-10 0.46089E-10 0.36640E-11
Ba135 0.29034E-11 0.58523E-10 0.0 0.15457E-09 0.0 0.0 0.0 0.40066E-07
I136 0.62326E-11 0.12158E-09 0.0 0.35590E 08 0.21670E-01 0.11266E-01 0.52359E-05
Xe136 0.98524E-11 0.18942E-09 0.0 0.28393E-07 0.0 0.0 0.0 0.72108E 00

---

## Page 86

STEADY STATE VALUES FOR THE FISSION PRODUCTS

<table>
  <tr>
    <th>NUCLIDE</th>
    <th>CONCENTRATION GW-ATOM/CC</th>
    <th>MOLE FRACTION</th>
    <th>POISONING ABS/ABS(FUEL)</th>
    <th>ACTIVITY CURIES</th>
    <th>POWER DENSITY KW/LITER</th>
    <th>GAMMA HEAT KW/LITER</th>
    <th>PROCESS RATES MOLES/DAY</th>
  </tr>
  <tr><td>CS136</td><td>0.5164E-08</td><td>0.9923E-07</td><td>0.0</td><td>0.2146E 07</td><td>0.8026E-03</td><td>0.7545E-03</td><td>0.7122E-04</td></tr>
  <tr><td>BA136</td><td>0.8035E-06</td><td>0.1547E-04</td><td>0.2744E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.1108E-01</td></tr>
  <tr><td>1137</td><td>0.5925E-11</td><td>0.1116E-09</td><td>0.0</td><td>0.1203E 09</td><td>0.1034E-02</td><td>0.0</td><td>0.4903E-05</td></tr>
  <tr><td>KR137</td><td>0.1284E-06</td><td>0.2473E-04</td><td>0.3948E-04</td><td>0.0</td><td>0.1087E-01</td><td>0.0</td><td>0.1775E-06</td></tr>
  <tr><td>CS137</td><td>0.1284E-06</td><td>0.2473E-04</td><td>0.3948E-04</td><td>0.0</td><td>0.1087E-01</td><td>0.0</td><td>0.1775E-06</td></tr>
  <tr><td>BA137M</td><td>0.1945E-11</td><td>0.3740E-10</td><td>0.0</td><td>0.5939E 07</td><td>0.5632E-03</td><td>0.5632E-03</td><td>0.2645E-07</td></tr>
  <tr><td>RA177</td><td>0.2351E-05</td><td>0.4522E-04</td><td>0.1385E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.3245E-01</td></tr>
  <tr><td>1138</td><td>0.1419E-11</td><td>0.2386E-10</td><td>0.0</td><td>0.1181E 09</td><td>0.5787E-01</td><td>0.0</td><td>0.1233E-05</td></tr>
  <tr><td>XE138</td><td>0.7509E-06</td><td>0.1443E-04</td><td>0.0</td><td>0.3438E 07</td><td>0.2136E-02</td><td>0.6394E-03</td><td>0.4993E-06</td></tr>
  <tr><td>CS138</td><td>0.4545E-10</td><td>0.3372E-09</td><td>0.0</td><td>0.1052E 08</td><td>0.5640E-02</td><td>0.3767E-02</td><td>0.8009E-06</td></tr>
  <tr><td>BA138</td><td>0.9499E-06</td><td>0.1839E-04</td><td>0.0</td><td>0.4963E 07</td><td>0.2672E-01</td><td>0.0</td><td>0.5776E-01</td></tr>
  <tr><td>1139</td><td>0.4287E-11</td><td>0.2392E-10</td><td>0.0</td><td>0.1002E 09</td><td>0.2672E-01</td><td>0.0</td><td>0.3559E-06</td></tr>
  <tr><td>XE139</td><td>0.3820E-11</td><td>0.7361E-10</td><td>0.0</td><td>0.4156E 08</td><td>0.2132E-01</td><td>0.0</td><td>0.9562E-01</td></tr>
  <tr><td>CS139</td><td>0.1149E-08</td><td>0.2210E-07</td><td>0.0</td><td>0.9422E 08</td><td>0.3226E-01</td><td>0.1709E-01</td><td>0.1586E-05</td></tr>
  <tr><td>BA139</td><td>0.1014E-09</td><td>0.1958E-08</td><td>0.0</td><td>0.9566E 08</td><td>0.1232E-01</td><td>0.8978E-04</td><td>0.1405E-04</td></tr>
  <tr><td>LA140</td><td>0.6121E-06</td><td>0.1177E-04</td><td>0.4863E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.5046E-00</td></tr>
  <tr><td>XE140</td><td>0.3872E-12</td><td>0.7215E-11</td><td>0.0</td><td>0.4354E 08</td><td>0.1349E-01</td><td>0.0</td><td>0.1715E-01</td></tr>
  <tr><td>CS140</td><td>0.1235E-10</td><td>0.2472E-09</td><td>0.0</td><td>0.9135E 08</td><td>0.4569E-01</td><td>0.1021E-01</td><td>0.1715E-06</td></tr>
  <tr><td>BA140</td><td>0.2297E-06</td><td>0.4376E-05</td><td>0.3169E-04</td><td>0.9661E 08</td><td>0.7875E-02</td><td>0.3701E-02</td><td>0.3156E-02</td></tr>
  <tr><td>LA140</td><td>0.3324E-07</td><td>0.6392E-06</td><td>0.2591E-05</td><td>0.1072E 09</td><td>0.4320E-01</td><td>0.3313E-01</td><td>0.2752E-01</td></tr>
  <tr><td>CE140</td><td>0.7072E-06</td><td>0.1359E-04</td><td>0.5315E-05</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.5856E-00</td></tr>
  <tr><td>XE141</td><td>0.1104E-12</td><td>0.2123E-11</td><td>0.0</td><td>0.2580E 08</td><td>0.1042E-01</td><td>0.0</td><td>0.2019E-03</td></tr>
  <tr><td>CS141</td><td>0.4341E-11</td><td>0.8460E-10</td><td>0.0</td><td>0.8460E 08</td><td>0.2673E-01</td><td>0.0</td><td>0.6003E-05</td></tr>
  <tr><td>BA141</td><td>0.2774E-06</td><td>0.5305E-05</td><td>0.0</td><td>0.1195E 09</td><td>0.2555E-01</td><td>0.0</td><td>0.3859E-05</td></tr>
  <tr><td>LA141</td><td>0.3646E-08</td><td>0.7017E-07</td><td>0.0</td><td>0.1210E 09</td><td>0.2555E-01</td><td>0.0</td><td>0.3859E-05</td></tr>
  <tr><td>CF141</td><td>0.3752E-06</td><td>0.7215E-05</td><td>0.1158E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.3107E-02</td></tr>
  <tr><td>PP141</td><td>0.4005E-06</td><td>0.7702E-05</td><td>0.6377E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.3316E-02</td></tr>
  <tr><td>XE142</td><td>0.2294E-12</td><td>0.4414E-11</td><td>0.0</td><td>0.7150E 07</td><td>0.2036E-02</td><td>0.0</td><td>0.3161E-04</td></tr>
  <tr><td>CS142</td><td>0.3610E-12</td><td>0.6892E-11</td><td>0.0</td><td>0.7333E 08</td><td>0.3181E-01</td><td>0.0</td><td>0.4927E-08</td></tr>
  <tr><td>BA142</td><td>0.1008E-06</td><td>0.3217E-05</td><td>0.0</td><td>0.1211E 09</td><td>0.1607E-01</td><td>0.0</td><td>0.2359E-05</td></tr>
  <tr><td>LA142</td><td>0.2921E-08</td><td>0.5842E-07</td><td>0.0</td><td>0.1271E 09</td><td>0.6035E-01</td><td>0.4315E-01</td><td>0.1242E-02</td></tr>
  <tr><td>CE142</td><td>0.8749E-06</td><td>0.1571E-04</td><td>0.1071E-04</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.1648E-00</td></tr>
  <tr><td>PR142</td><td>0.1940E-10</td><td>0.3730E-09</td><td>0.4035E-09</td><td>0.1311E 06</td><td>0.4566E-04</td><td>0.2946E-04</td><td>0.1606E-04</td></tr>
  <tr><td>ND142</td><td>0.8282E-09</td><td>0.1611E-07</td><td>0.1743E-06</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.6941E-03</td></tr>
  <tr><td>XE143</td><td>0.1995E-14</td><td>0.3835E-13</td><td>0.0</td><td>0.9319E 06</td><td>0.4243E-03</td><td>0.0</td><td>0.1847E-05</td></tr>
  <tr><td>CS143</td><td>0.1484E-12</td><td>0.2851E-11</td><td>0.0</td><td>0.3462E 08</td><td>0.1426E-01</td><td>0.1996E-02</td><td>0.2049E-08</td></tr>
  <tr><td>BA143</td><td>0.2251E-10</td><td>0.4410E-09</td><td>0.0</td><td>0.8949E 08</td><td>0.2392E-01</td><td>0.0</td><td>0.3165E-07</td></tr>
  <tr><td>LA143</td><td>0.2071E-08</td><td>0.4142E-07</td><td>0.0</td><td>0.1124E 09</td><td>0.1426E-01</td><td>0.0</td><td>0.1773E-02</td></tr>
  <tr><td>CE143</td><td>0.2750E-07</td><td>0.4277E-06</td><td>0.1908E-05</td><td>0.1061E 09</td><td>0.1147E-01</td><td>0.0</td><td>0.6994E-02</td></tr>
  <tr><td>PR143</td><td>0.1935E-06</td><td>0.3756E-05</td><td>0.2704E-03</td><td>0.7709E 08</td><td>0.0424E-02</td><td>0.0</td><td>0.1617E-00</td></tr>
  <tr><td>ND143</td><td>0.4709E-06</td><td>0.9052E-05</td><td>0.1734E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.3898E-02</td></tr>
  <tr><td>LA144</td><td>0.7567E-12</td><td>0.1451E-10</td><td>0.0</td><td>0.8514E 08</td><td>0.3295E-01</td><td>0.0</td><td>0.6249E-06</td></tr>
  <tr><td>CE144</td><td>0.5034E-06</td><td>0.9605E-05</td><td>0.3947E-05</td><td>0.0581E 07</td><td>0.2032E-03</td><td>0.5487E-04</td><td>0.4169E-00</td></tr>
  <tr><td>PR144</td><td>0.2251E-10</td><td>0.4370E-09</td><td>0.0</td><td>0.1015E 08</td><td>0.1225E-02</td><td>0.4380E-04</td><td>0.1867E-04</td></tr>
  <tr><td>ND144</td><td>0.2251E-10</td><td>0.4370E-09</td><td>0.0</td><td>0.1015E 08</td><td>0.1225E-02</td><td>0.4380E-04</td><td>0.1867E-04</td></tr>
  <tr><td>CE145</td><td>0.2545E-10</td><td>0.4893E-09</td><td>0.0</td><td>0.6504E 08</td><td>0.1012E-01</td><td>0.0</td><td>0.7321E-04</td></tr>
  <tr><td>PR145</td><td>0.3022E-06</td><td>0.5810E-05</td><td>0.0</td><td>0.6557E 08</td><td>0.6857E-02</td><td>0.3429E-03</td><td>0.2502E-02</td></tr>
  <tr><td>ND145</td><td>0.4153E-06</td><td>0.7915E-05</td><td>0.3770E-03</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.3439E-00</td></tr>
  <tr><td>CE146</td><td>0.9014E-10</td><td>0.1733E-08</td><td>0.0</td><td>0.5013E 08</td><td>0.3404E-02</td><td>0.1531E-02</td><td>0.7464E-04</td></tr>
  <tr><td>PR146</td><td>0.1344E-09</td><td>0.2969E-08</td><td>0.0</td><td>0.5010E 08</td><td>0.1945E-01</td><td>0.1205E-01</td><td>0.1279E-03</td></tr>
  <tr><td>ND146</td><td>0.3241E-06</td><td>0.6482E-05</td><td>0.3238E-02</td><td>0.0</td><td>0.0</td><td>0.0</td><td>0.2826E-00</td></tr>
  <tr><td>CE147</td><td>0.5241E-10</td><td>0.1015E-08</td><td>0.0</td><td>0.3780E 08</td><td>0.1083E-01</td><td>0.0</td><td>0.4851E-05</td></tr>
  <tr><td>PR147</td><td>0.5826E-10</td><td>0.1120E-08</td><td>0.0</td><td>0.3780E 08</td><td>0.5740E-02</td><td>0.1205E-02</td><td>0.4824E-04</td></tr>
  <tr><td>ND147</td><td>0.5994E-07</td><td>0.1133E-05</td><td>0.0</td><td>0.2871E 05</td><td>0.1941E-02</td><td>0.8349E-04</td><td>0.4881E-01</td></tr>
  <tr><td>PM147</td><td>0.1573E-06</td><td>0.3025E-05</td><td>0.1558E-02</td><td>0.8897E 06</td><td>0.1108E-04</td><td>0.0</td><td>0.1302E-00</td></tr>
</table>

---

## Page 87

STEADY STATE VALUES FOR THE FISSION PRODUCTS
NUCLIDE  CONCENTRATION  MOLE FRACTION  POISONING  ACTIVITY  POWER CENSITY  GAMMA HEAT  PROCESS RATES
GM-ATOM/CC  ABS/ABS(FUEL)  CURIES  KW/LITER  KW/LITER  MOLES/DAY

SM147  0.5506E-09  0.1056E-06  0.1407E-04  0.0  0.0  0.0  0.4561E-02
CE148  0.2345E-11  0.4548E-10  0.0  0.2570E 08  0.7364E-02  0.0  0.1959E-05
PR144  0.6602E-11  0.1249E-09  0.0  0.2570E 08  0.7658E-02  0.1072E-02  0.5467E-05
ND148  0.1645E-06  0.3144E-05  0.1216E-04  0.0  0.0  0.0  0.1362E-00
PM148  0.1402E-08  0.2697E-07  0.5460E-03  0.1865E 06  0.5541E-04  0.5042E-06  0.1161E-02
PM149  0.1216E-08  0.2339E-07  0.1602E-03  0.1218E 07  0.2408E-03  0.1107E-03  0.1007E-02
SM148  0.9040E-08  0.1735E-06  0.1507E-05  0.0  0.0  0.0  0.7491E-02
PR145  0.4378E-11  0.8409E-10  0.0  0.1480E 08  0.4242E-02  0.0  0.3621E-05
PM149  0.0505E-08  0.0  0.0  0.1479E 08  0.1336E-02  0.0  0.1187E-02
PM149  0.6177E-08  0.1177E-06  0.1117E-03  0.1506E 08  0.9092E-03  0.1819E-04  0.5111E-02
SM149  0.7117E-08  0.1406E-06  0.6628E-02  0.0  0.0  0.0  0.6057E-02
ND150  0.6855E-07  0.1318E-05  0.4397E-05  0.0  0.0  0.0  0.5676E-01
PM150  0.4878E-11  0.9378E-10  0.0  0.2344E 06  0.7623E-04  0.5031E-04  0.4039E-05
SM150  0.9890E-07  0.1711E-05  0.1431E-03  0.0  0.0  0.0  0.7368E-01
ND151  0.9132E-07  0.1826E-05  0.0  0.4775E 07  0.1132E-02  0.0  0.8270E-05
PM151  0.1352E-08  0.2606E-07  0.0  0.6266E 05  0.5513E-03  0.2370E-03  0.1807E-02
SM151  0.2182E-07  0.4197E-06  0.1505E-02  0.3714E 04  0.1544E-06  0.0  0.1807E-01
EU151  0.1051E-10  0.2021E-09  0.9852E-06  0.0  0.0  0.0  0.8706E-05
PM152  0.3270E-11  0.6288E-10  0.0  0.4243E 07  0.1373E-02  0.7556E-03  0.2707E-05
SM152  0.4223E-07  0.8120E-06  0.3867E-03  0.0  0.0  0.0  0.3496E-01
EU152M  0.5173E-13  0.9541E-12  0.0  0.7218E 03  0.1230E-06  0.4291E-07
EU152  0.4397E-13  0.7964E-12  0.0  0.2655E-06  0.1555E-08  0.0  0.4141E-05
PM152  0.3497E-11  0.6369E-10  0.0  0.6746E-08  0.0  0.0  0.2084E-05
PM153  0.1101E-11  0.2094E-10  0.0  0.2138E 07  0.2527E-03  0.0  0.1250E-05
SM153  0.1141E-08  0.2194E-07  0.0  0.3150E 05  0.1683E-03  0.8418E-06  0.9449E-03
EU153  0.1835E-07  0.3529E-06  0.1366E-03  0.0  0.0  0.0  0.1520E-01
GD153  0.7879E-13  0.1514E-11  0.0  0.1760E 01  0.6128E-10  0.0  0.6523E-07
PM154  0.2999E-12  0.5598E-11  0.0  0.9064E-05  0.1311E-03  0.0  0.2610E-06
SM154  0.9001E-12  0.1735E-10  0.0  0.6733E-06  0.0  0.0  0.4888E-05
EU154  0.1464E-08  0.2830E-07  0.0  0.3571E-04  0.3752E-06  0.2614E-06  0.2323E-02
GD154  0.8520E-11  0.1644E-09  0.0  0.1953E-07  0.0  0.0  0.7061E-05
SM155  0.1369E-11  0.2633E-10  0.0  0.4636E-05  0.4517E-04  0.8131E-05  0.1134E-05
EU155  0.1024E-08  0.1971E-07  0.0  0.1660E-03  0.8392E-04  0.1707E-06  0.0  0.8469E-03
GD155  0.6084E-11  0.1170E-09  0.0  0.3556E-05  0.0  0.0  0.5041E-05
SM156  0.1565E-10  0.3015E-09  0.0  0.2165E 06  0.9957E-05  0.4281E-05  0.1297E-04
EU156  0.1210E-08  0.2310E-07  0.0  0.3950E-06  0.1007E-03  0.7655E-04  0.9035E-03
PM156  0.2573E-08  0.4848E-07  0.0  0.5132E-06  0.0  0.0  0.2131E-02
SM157  0.6113E-14  0.1175E-12  0.0  0.9519E-05  0.1256E-04  0.7787E-05  0.5062E-08
EU157  0.1095E-10  0.2156E-09  0.0  0.9348E-05  0.9750E-05  0.4292E-05  0.9067E-05
GD157  0.1614E-10  0.3103E-09  0.0  0.4367E-04  0.0  0.0  0.1336E-04
EU158  0.1897E-12  0.3648E-11  0.0  0.3211E-05  0.9753E-05  0.5462E-05  0.1571E-06
GD158  0.7939E-09  0.1526E-07  0.0  0.9254E-07  0.0  0.0  0.6574E-03
SM159  0.3471E-13  0.6707E-12  0.0  0.0  0.0  0.0  0.2907E-05
GD159  0.3471E-13  0.6707E-12  0.0  0.0  0.0  0.0  0.1943E-05
TB159  0.1057E-09  0.2032E-08  0.0  0.2044E-06  0.0  0.0  0.8751E-04
EU160  0.1514E-14  0.2911E-13  0.0  0.4715E-04  0.1006E-05  0.0  0.1253E-08
GD160  0.3022E-10  0.5810E-09  0.0  0.2574E-05  0.0  0.0  0.2502E-04
TB160  0.1867E-11  0.3518E-10  0.0  0.1396E-03  0.2841E-07  0.2330E-07  0.1542E-05
DY160  0.4576E-12  0.1144E-10  0.0  0.2794E-08  0.0  0.0  0.7101E-06
GD161  0.7036E-15  0.1344E-14  0.0  0.0  0.0  0.0  0.8523E-07
GD161  0.1574E-15  0.3039E-15  0.0  0.0  0.0  0.0  0.1305E-05
DY161  0.6990E-11  0.1344E-09  0.0  0.7151E-07  0.0  0.0  0.5788E-05
GD162  0.4061E-11  0.7809E-10  0.0  0.6012E 02  0.4944E-08  0.0  0.3363E-05
TB162M  0.5791E-16  0.1113E-14  0.0  0.6011E 02  0.9731E-08  0.0  0.4795E-10
DY162  0.1199E-11  0.2305E-10  0.0  0.1119E-07  0.0  0.0  0.9927E-06

---

## Page 88

STEADY STATE VALUES FOR THE FISICAL PRODUCTS
NUCILE CONCENTRATION MOLE FRACTION POTSONING ACTIVITY POWER DENSITY GAMMA HEAT PROCESS RATES
GM-ATM/CC ABS/ABS(FUEL) CURIES KW/LITER KW/LITER MOLES/DAY

TOTAL POWER DENSITY DUE TO RADIOACTIVE DECAY = 0.2332E 01
TOTAL NEUTRON ABSORPTION RATE IS 0.2817E-03
FISSILE NEUTRON ABSORPTION RATE IS 0.1252E-03
BREEDING RATIO IS 0.1052E 01
POWER GENERATED BY FISSION IN MW TS 0.2241E 04
CHEMICAL PROCESSING RATE, EQUIV/SEC = 0.2171E-01
MOLAR DENSITY, MOLES/CC = 0.5201E-01
GAMMA POWER DENSITY, KW/LITER = 0.6292E 00

ELEMENTS AND THEIR REMOVAL RATES FROM REACTOR

SYM MOLE/DAY SYM MOLE/DAY SYM MOLE/DAY SYM MOLE/DAY SYM MOLE/DAY SYM MOLE/DAY SYM MOLE/DAY SYM MOLE/DAY SYM MOLE/DAY
H 4.730E-02 HE 7.533E-01 Li 5.141E 02 Be 1.145E 02 B 3.315E-08 C 1.615E-08 N 9.927E-03 O 5.754E-02
F 1.330E 03 NE 1.775E-01 Na 0.0 Mg 0.0 Al 0.0 Si 0.0 P 0.0 S 0.0
Cl 0.0 AR 0.0 K 0.0 Ca 0.0 Sc 0.0 Ti 0.0 V 0.0 Cr 0.0
MN 0.0 FE 0.0 Co 0.0 Ni 0.0 Cu 0.0 Zn 2.613E-07 Ga 1.787E-07 Ge 6.681E-04
AS 1.738E-02 SE 3.198E-01 BR 3.741E-03 KR 1.906E-02 RE 1.113E-02 Sr 4.623E-01 Y 5.987E-01 Zr 3.167E-00
NR 1.813E-01 MIT 1.221E-00 TC 1.450E-01 RU 2.035E-01 Rh 6.715E-03 Pd 1.615E-02 Ag 4.004E-03 Cd 1.795E-03
EN 1.707E-02 SN 2.222E-02 PB 2.027E-02 Tl 1.005E-01 Pb 1.405E-02 Cu 1.877E-01 BA 1.499E-01
LA 5.388E-01 CE 2.013E-00 PR 4.961E-01 Nd 1.319E-00 Pm 1.005E-01 Sm 5.064E-01 Gd 2.811E-02 Gd 2.847E-03
TA 9.077E-05 DY 6.350E-06 HO 1.422E-07 ER 3.252E-08 TM 0.0 Y 0.0 Lu 0.0 Hf 0.0
TA 0.0 W 0.0 RE 0.0 OS 0.0 IR 0.0 Pt 0.0 Au 0.0 Hg 0.0
YL 3.429E-12 P 5.153E-07 BT 1.862E-10 PO 1.375E-09 AT 0.0 RN 5.153E-07 FR 0.0 RA 1.460E-09
AC 0.0 TH 5.572E-01 PA 4.672E-00 U 8.375E-01 NP 7.443E-03 PO 8.994E-03 AM 6.161E-03 CM 5.856E-04

---

## Page 89

Table B-4. Summary of Nuclear and Chemical Properties of the Most Important Isotopes in the Fuel Salt of a Typical 2250-Mw (thermal) Single-Fluid MSBR

<table>
  <tr>
    <th>F. P. POISONING ABS/(FISSILE ABS)</th>
    <th>F. P. TOTAL HEAT (KW/LITER)</th>
    <th>F. P. GAMMA HEAT (KW/LITER)</th>
    <th>F. P. CONCENTRATION (GM/CC)</th>
    <th>F. P. MOLE FRACTION</th>
  </tr>
  <tr><td>621490</td><td>6.62E-03</td><td>390960</td><td>7.74E-02</td><td>350940</td><td>5.36E-02</td><td>380900</td><td>3.26E-05</td><td>380900</td><td>6.282E-04</td></tr>
  <tr><td>541350</td><td>3.90E-03</td><td>350870</td><td>6.78E-02</td><td>350870</td><td>4.58E-02</td><td>551370</td><td>1.28E-05</td><td>551370</td><td>2.474E-04</td></tr>
  <tr><td>601430</td><td>1.73E-03</td><td>571420</td><td>0.25E-02</td><td>571420</td><td>4.31E-02</td><td>561380</td><td>1.42E-06</td><td>561380</td><td>7.964E-05</td></tr>
  <tr><td>611670</td><td>1.55E-03</td><td>370900</td><td>5.42E-02</td><td>370900</td><td>4.10E-02</td><td>409300</td><td>3.33E-06</td><td>409300</td><td>6.43E-05</td></tr>
  <tr><td>621510</td><td>1.501E-03</td><td>531380</td><td>5.78E-02</td><td>380930</td><td>3.56E-02</td><td>409400</td><td>3.25E-06</td><td>409400</td><td>6.263E-05</td></tr>
  <tr><td>541351</td><td>1.119E-03</td><td>350890</td><td>5.77E-02</td><td>571400</td><td>3.31E-02</td><td>409020</td><td>3.20E-06</td><td>409020</td><td>6.167E-05</td></tr>
  <tr><td>611491</td><td>5.46E-04</td><td>380930</td><td>5.78E-02</td><td>360900</td><td>2.64E-02</td><td>409600</td><td>2.74E-06</td><td>409600</td><td>5.281E-05</td></tr>
  <tr><td>380900</td><td>4.83E-04</td><td>370920</td><td>5.52E-02</td><td>531350</td><td>2.25E-02</td><td>561370</td><td>2.35E-06</td><td>561370</td><td>4.522E-05</td></tr>
  <tr><td>621510</td><td>1.84E-04</td><td>511340</td><td>5.76E-02</td><td>380940</td><td>2.17E-02</td><td>409100</td><td>1.39E-06</td><td>409100</td><td>2.673E-05</td></tr>
  <tr><td>601430</td><td>1.71E-04</td><td>370930</td><td>5.42E-02</td><td>380920</td><td>1.60E-02</td><td>409120</td><td>9.47E-07</td><td>409120</td><td>1.675E-05</td></tr>
  <tr><td>591430</td><td>2.70E-04</td><td>370930</td><td>5.42E-02</td><td>380920</td><td>1.60E-02</td><td>409120</td><td>8.17E-07</td><td>409120</td><td>1.572E-05</td></tr>
  <tr><td>409930</td><td>2.53E-04</td><td>551340</td><td>4.57E-02</td><td>551390</td><td>1.71E-02</td><td>561360</td><td>8.03E-07</td><td>561360</td><td>1.545E-05</td></tr>
  <tr><td>631550</td><td>1.66E-04</td><td>571400</td><td>4.36E-02</td><td>380910</td><td>1.63E-02</td><td>370870</td><td>7.32E-07</td><td>370870</td><td>1.409E-05</td></tr>
  <tr><td>611480</td><td>1.60E-04</td><td>390940</td><td>4.16E-02</td><td>390940</td><td>1.41E-02</td><td>581400</td><td>7.03E-07</td><td>581400</td><td>1.360E-05</td></tr>
  <tr><td>561500</td><td>1.43E-04</td><td>370910</td><td>4.12E-02</td><td>370910</td><td>1.35E-02</td><td>571390</td><td>6.12E-07</td><td>571390</td><td>1.177E-05</td></tr>
  <tr><td>561770</td><td>1.38E-04</td><td>511320</td><td>3.97E-02</td><td>370910</td><td>1.25E-02</td><td>581440</td><td>5.03E-07</td><td>581440</td><td>9.681E-06</td></tr>
  <tr><td>561530</td><td>1.34E-04</td><td>360900</td><td>3.92E-02</td><td>551460</td><td>1.20E-02</td><td>601430</td><td>4.70E-07</td><td>601430</td><td>9.051E-06</td></tr>
  <tr><td>591430</td><td>1.11E-04</td><td>390940</td><td>3.34E-02</td><td>409950</td><td>8.14E-03</td><td>601450</td><td>4.15E-07</td><td>601450</td><td>7.986E-06</td></tr>
  <tr><td>611490</td><td>1.11E-04</td><td>390950</td><td>3.34E-02</td><td>409950</td><td>8.14E-03</td><td>601450</td><td>4.15E-07</td><td>601450</td><td>7.986E-06</td></tr>
  <tr><td>571390</td><td>6.89E-05</td><td>571400</td><td>2.66E-02</td><td>410971</td><td>7.35E-03</td><td>380890</td><td>4.138E-07</td><td>380890</td><td>7.957E-06</td></tr>
  <tr><td>591410</td><td>5.37E-05</td><td>390970</td><td>2.35E-02</td><td>511310</td><td>7.38E-03</td><td>409090</td><td>4.100E-07</td><td>409090</td><td>7.882E-06</td></tr>
  <tr><td>601460</td><td>5.33E-05</td><td>551390</td><td>2.26E-02</td><td>360940</td><td>7.38E-03</td><td>591410</td><td>4.006E-07</td><td>591410</td><td>7.702E-06</td></tr>
  <tr><td>409910</td><td>5.14E-05</td><td>390920</td><td>1.88E-02</td><td>511310</td><td>7.26E-03</td><td>380880</td><td>4.004E-07</td><td>380880</td><td>7.699E-06</td></tr>
  <tr><td>601570</td><td>4.36E-05</td><td>521350</td><td>1.77E-02</td><td>511300</td><td>7.26E-03</td><td>591410</td><td>3.753E-07</td><td>591410</td><td>7.216E-06</td></tr>
  <tr><td>561400</td><td>3.41E-05</td><td>551420</td><td>1.52E-02</td><td>390930</td><td>7.00E-03</td><td>601460</td><td>3.296E-07</td><td>601460</td><td>6.299E-06</td></tr>
</table>

STREAM COMPOSITIONS FOR MSBR AT STEADY STATE

<table>
  <tr>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
    <th>NUCLEI GM/DAY</th>
  </tr>
  <tr>
    <th>NOBLE GASES</th>
    <th>NOBLE METALS</th>
    <th>SEMI-NOBLE METALS</th>
    <th>NUCLEI</th>
    <th>NUCLEI</th>
    <th>NUCLEI</th>
    <th>NUCLEI</th>
    <th>HALOGENS</th>
    <th>ACTIVE METALS</th>
  </tr>
  <tr>
    <td>461340 5.807E 01</td>
    <td>521340 4.586E 01</td>
    <td>409530 6.411E 01</td>
    <td>511430 6.412E 01</td>
    <td>531350 4.827E 01</td>
    <td>380950 4.056E 01</td>
    <td>521310 4.255E 01</td>
    <td>551370 2.432E 01</td>
    <td>561380 7.888E 00</td>
  </tr>
  <tr>
    <td>541340 6.59E 01</td>
    <td>521370 5.787E 01</td>
    <td>409540 6.338E 01</td>
    <td>511400 6.199E 01</td>
    <td>531310 4.115E 01</td>
    <td>551370 4.115E 01</td>
    <td>531300 2.365E 01</td>
    <td>561370 4.447E 00</td>
    <td>561360 1.508E 00</td>
  </tr>
  <tr>
    <td>541370 6.112E 01</td>
    <td>521331 5.486E 01</td>
    <td>409520 6.108E 01</td>
    <td>511340 6.003E 01</td>
    <td>531330 2.323E 01</td>
    <td>561360 1.508E 00</td>
    <td>531270 1.771E-02</td>
    <td>370870 8.798E-01</td>
    <td>380890 5.083E-01</td>
  </tr>
  <tr>
    <td>541350 5.090E 01</td>
    <td>409550 3.876E 01</td>
    <td>409540 4.845E 01</td>
    <td>511430 5.574E 01</td>
    <td>531340 1.271E-02</td>
    <td>380890 5.083E-01</td>
    <td>350830 8.602E-03</td>
    <td>380880 4.863E-01</td>
    <td>350830 5.155E-03</td>
    <td>561400 4.419E-01</td>
  </tr>
  <tr>
    <td>408880 4.337E 01</td>
    <td>409700 3.682E 01</td>
    <td>409100 2.61F 01</td>
    <td>511430 5.574E 01</td>
    <td>531340 1.271E-02</td>
    <td>380890 5.083E-01</td>
    <td>350830 5.155E-03</td>
    <td>561400 4.419E-01</td>
    <td>350830 5.155E-03</td>
    <td>561350 1.535E-01</td>
  </tr>
  <tr>
    <td>360970 3.604E 01</td>
    <td>521300 3.319E 01</td>
    <td>409590 1.854E 01</td>
    <td>601450 4.987E 01</td>
    <td>531360 1.712E-04</td>
    <td>551360 9.687E-03</td>
    <td>350870 7.116E-04</td>
    <td>380920 2.928E-03</td>
    <td>380890 2.621E-03</td>
    <td>561390 1.954E-03</td>
  </tr>
  <tr>
    <td>360890 2.780E 01</td>
    <td>521310 3.002E 01</td>
    <td>409500 7.637E 00</td>
    <td>591410 4.677E 01</td>
    <td>531370 6.722E-04</td>
    <td>380890 2.621E-03</td>
    <td>350860 4.984E-04</td>
    <td>561390 1.954E-03</td>
    <td>350860 3.723E-04</td>
    <td>551320 9.356E-04</td>
  </tr>
  <tr>
    <td>360860 2.764E 01</td>
    <td>411000 2.659E 01</td>
    <td>501260 1.192E 00</td>
    <td>581410 4.381E 01</td>
    <td>531320 3.723E-04</td>
    <td>551320 9.356E-04</td>
    <td>350860 3.723E-04</td>
    <td>551320 9.356E-04</td>
    <td>350860 3.723E-04</td>
    <td>551320 9.356E-04</td>
  </tr>
  <tr>
    <td>360951 1.614E 01</td>
    <td>410950 2.607E 01</td>
    <td>511250 8.460E-01</td>
    <td>601460 3.936E 01</td>
    <td>531320 3.723E-04</td>
    <td>551320 9.356E-04</td>
    <td>350860 3.723E-04</td>
    <td>551320 9.356E-04</td>
    <td>350860 3.723E-04</td>
    <td>551320 9.356E-04</td>
  </tr>
  <tr>
    <td>411340 1.613E 01</td>
    <td>410950 2.597E 01</td>
    <td>501240 8.275E-01</td>
    <td>390910 3.205E 01</td>
    <td>350700 3.723E-03</td>
    <td>370870 6.292E-02</td>
    <td>350860 3.723E-04</td>
    <td>380910 9.479E-03</td>
    <td>380910 9.479E-03</td>
    <td>551340 2.466E-04</td>
  </tr>
  <tr>
    <td>541390 1.370E 01</td>
    <td>409890 2.708E 01</td>
    <td>511220 3.546E-01</td>
    <td>190890 2.032E 01</td>
    <td>350850 8.794E-04</td>
    <td>380910 9.479E-03</td>
    <td>350850 8.794E-04</td>
    <td>380910 9.479E-03</td>
    <td>380910 9.479E-03</td>
    <td>551340 2.466E-04</td>
  </tr>
  <tr>
    <td>541320 8.774E 00</td>
    <td>421020 2.068E 01</td>
    <td>409700 2.627E-01</td>
    <td>611470 1.915E 01</td>
    <td>350870 7.116E-04</td>
    <td>380920 2.928E-03</td>
    <td>350870 7.116E-04</td>
    <td>380920 2.928E-03</td>
    <td>380920 2.928E-03</td>
    <td>551390 2.064E-04</td>
  </tr>
  <tr>
    <td>360900 7.284E 00</td>
    <td>421000 1.988E 01</td>
    <td>511210 2.119E 00</td>
    <td>612500 1.105E 01</td>
    <td>350860 4.984E-04</td>
    <td>561390 1.954E-03</td>
    <td>350860 4.984E-04</td>
    <td>561390 1.954E-03</td>
    <td>561390 1.954E-03</td>
    <td>551320 9.356E-04</td>
  </tr>
  <tr>
    <td>360840 6.935E 00</td>
    <td>521290 1.537E 01</td>
    <td>501190 2.001E 01</td>
    <td>601440 1.054E 01</td>
    <td>350860 4.984E-04</td>
    <td>561390 1.954E-03</td>
    <td>350860 4.984E-04</td>
    <td>561390 1.954E-03</td>
    <td>561390 1.954E-03</td>
    <td>551320 9.356E-04</td>
  </tr>
  <tr>
    <td>360840 6.935E 00</td>
    <td>521290 1.537E 01</td>
    <td>501190 2.001E 01</td>
    <td>601440 1.054E 01</td>
    <td>350860 4.984E-04</td>
    <td>561390 1.954E-03</td>
    <td>350860 4.984E-04</td>
    <td>561390 1.954E-03</td>
    <td>561390 1.954E-03</td>
    <td>551320 9.356E-04</td>
  </tr>
  <tr>
    <td>541320 1.868E 00</td>
    <td>441030 9.615E 00</td>
    <td>481140 1.050E 01</td>
    <td>571400 3.854E 00</td>
    <td>350860 7.475E-05</td>
    <td>551340 2.466E-04</td>
    <td>350860 7.475E-05</td>
    <td>551340 2.466E-04</td>
    <td>551340 2.466E-04</td>
    <td>551340 2.466E-04</td>
  </tr>
  <tr>
    <td>360850 1.099E 01</td>
    <td>340940 9.017E 00</td>
    <td>511260 9.765E-02</td>
    <td>581430 3.256E 00</td>
    <td>350860 7.475E-05</td>
    <td>551340 2.466E-04</td>
    <td>350860 7.475E-05</td>
    <td>551340 2.466E-04</td>
    <td>551340 2.466E-04</td>
    <td>551340 2.466E-04</td>
  </tr>
  <tr>
    <td>360910 7.904E 01</td>
    <td>521291 8.977E 00</td>
    <td>481160 9.495E-02</td>
    <td>621510 2.729E 00</td>
    <td>350860 7.475E-05</td>
    <td>551340 2.466E-04</td>
    <td>350860 7.475E-05</td>
    <td>551340 2.466E-04</td>
    <td>551340 2.466E-04</td>
    <td>551340 2.466E-04</td>
  </tr>
  <tr>
    <td>441331 2.207E 01</td>
    <td>411010 8.701E 00</td>
    <td>512500 3.926E-02</td>
    <td>613530 2.326E 00</td>
    <td>350860 7.464E-05</td>
    <td>551340 2.465E-04</td>
    <td>350860 7.464E-05</td>
    <td>551340 2.465E-04</td>
    <td>551340 2.465E-04</td>
    <td>551340 2.465E-04</td>
  </tr>
  <tr>
    <td>360920 5.723E 02</td>
    <td>521350 8.671E 00</td>
    <td>320760 3.719E-02</td>
    <td>621480 1.109E 00</td>
    <td>350860 1.938E-05</td>
    <td>370890 9.618E-05</td>
    <td>370890 9.618E-

---

## Page 90

STRFAM HEAT RATES FOR MSBR AT STEADY STATE

<table>
  <tr>
    <th>NUCLEIDE</th>
    <th>NOBLE GASES (MW)</th>
    <th>NOBLE METALS (MW)</th>
    <th>SEMI-NOBLE METALS (MW)</th>
    <th>RARE EARTHS (MW)</th>
    <th>HALOGENS (MW)</th>
    <th>ACTIVE METALS (MW)</th>
  </tr>
  <tr>
    <td>541380</td>
    <td>2.414E-00</td>
    <td>571340 3.383E-00</td>
    <td>40050 3.700E-01</td>
    <td>581440 6.534E-01</td>
    <td>531350 1.200E-02</td>
    <td>380900 4.360E-01</td>
  </tr>
  <tr>
    <td>360880</td>
    <td>2.634E-00</td>
    <td>521331 1.856E-00</td>
    <td>400930 2.310E-02</td>
    <td>390910 2.526E-01</td>
    <td>531310 2.525E-03</td>
    <td>551370 1.228E-01</td>
  </tr>
  <tr>
    <td>360890</td>
    <td>2.291E-00</td>
    <td>521320 1.435E-00</td>
    <td>501260 2.035E-02</td>
    <td>581410 1.152E-01</td>
    <td>531330 2.512E-03</td>
    <td>561400 1.188E-02</td>
  </tr>
  <tr>
    <td>361370</td>
    <td>1.126E-01</td>
    <td>410120 6.016E-01</td>
    <td>40050 8.265E-03</td>
    <td>471400 8.610E-02</td>
    <td>531340 3.465E-04</td>
    <td>280890 3.872E-02</td>
  </tr>
  <tr>
    <td>361370</td>
    <td>1.126E-01</td>
    <td>421020 6.016E-01</td>
    <td>511250 2.055E-02</td>
    <td>581410 1.152E-01</td>
    <td>531320 1.178E-04</td>
    <td>380910 3.282E-02</td>
  </tr>
  <tr>
    <td>360900</td>
    <td>7.061E-01</td>
    <td>421010 6.441E-01</td>
    <td>511270 2.055E-02</td>
    <td>401470 3.048E-02</td>
    <td>531320 1.178E-04</td>
    <td>551310 3.777E-04</td>
  </tr>
  <tr>
    <td>541390</td>
    <td>5.864E-01</td>
    <td>410950 5.900E-01</td>
    <td>511260 1.602E-03</td>
    <td>581430 2.380E-02</td>
    <td>350870 7.383E-05</td>
    <td>380920 1.152E-04</td>
  </tr>
  <tr>
    <td>541350</td>
    <td>2.388E-01</td>
    <td>410981 5.459E-01</td>
    <td>501250 5.766E-04</td>
    <td>411470 1.266E-02</td>
    <td>350830 4.966E-05</td>
    <td>561390 1.470E-05</td>
  </tr>
  <tr>
    <td>541400</td>
    <td>1.438E-01</td>
    <td>340840 4.976E-01</td>
    <td>511290 5.555E-04</td>
    <td>390930 1.236E-02</td>
    <td>350880 2.767E-05</td>
    <td>561410 1.159E-05</td>
  </tr>
  <tr>
    <td>541351</td>
    <td>1.286E-01</td>
    <td>410970 4.919E-01</td>
    <td>501291 2.534E-04</td>
    <td>390900 7.039E-03</td>
    <td>531360 2.486E-05</td>
    <td>561420 1.117E-05</td>
  </tr>
  <tr>
    <td>360881</td>
    <td>9.392E-02</td>
    <td>521310 4.724E-01</td>
    <td>511310 1.541E-04</td>
    <td>390920 6.599E-03</td>
    <td>350860 2.051E-05</td>
    <td>380930 9.089E-06</td>
  </tr>
  <tr>
    <td>360810</td>
    <td>1.013E-01</td>
    <td>521350 4.043E-01</td>
    <td>511291 1.462E-04</td>
    <td>571420 4.605E-03</td>
    <td>350850 1.756E-05</td>
    <td>551390 5.895E-06</td>
  </tr>
  <tr>
    <td>361330</td>
    <td>1.355E-01</td>
    <td>410950 5.687E-01</td>
    <td>511291 1.541E-04</td>
    <td>571420 4.605E-03</td>
    <td>350850 1.756E-05</td>
    <td>571430 1.315E-05</td>
  </tr>
  <tr>
    <td>360920</td>
    <td>6.240E-03</td>
    <td>410950 5.687E-01</td>
    <td>501280 1.257E-04</td>
    <td>611410 2.904E-03</td>
    <td>531370 1.226E-05</td>
    <td>551340 3.315E-06</td>
  </tr>
  <tr>
    <td>360850</td>
    <td>3.913E-03</td>
    <td>431040 3.164E-02</td>
    <td>511270 1.205E-04</td>
    <td>611490 2.404E-03</td>
    <td>531380 1.167E-05</td>
    <td>551380 2.430E-06</td>
  </tr>
  <tr>
    <td>541410</td>
    <td>1.675E-02</td>
    <td>521330 3.035E-01</td>
    <td>511300 7.826E-05</td>
    <td>631540 2.172E-03</td>
    <td>350890 9.013E-06</td>
    <td>370900 2.382E-06</td>
  </tr>
  <tr>
    <td>360831</td>
    <td>1.575E-03</td>
    <td>410971 3.026E-01</td>
    <td>511330 5.176E-05</td>
    <td>591450 2.040E-03</td>
    <td>531390 2.908E-06</td>
    <td>380940 1.367E-06</td>
  </tr>
  <tr>
    <td>360930</td>
    <td>9.059E-04</td>
    <td>421040 2.547E-01</td>
    <td>501320 4.475E-05</td>
    <td>631560 1.804E-03</td>
    <td>531300 1.870E-06</td>
    <td>551400 1.365E-06</td>
  </tr>
  <tr>
    <td>541330</td>
    <td>1.691E-02</td>
    <td>420990 2.298E-01</td>
    <td>511240 4.360E-05</td>
    <td>611480 1.553E-03</td>
    <td>350841 1.775E-05</td>
    <td>370910 1.312E-05</td>
  </tr>
  <tr>
    <td>360940</td>
    <td>9.104E-04</td>
    <td>421030 1.751E-01</td>
    <td>511300 3.240E-05</td>
    <td>631510 1.656E-03</td>
    <td>350860 2.064E-05</td>
    <td>560950 8.345E-07</td>
  </tr>
  <tr>
    <td>541430</td>
    <td>2.172E-05</td>
    <td>521311 1.233E-01</td>
    <td>511281 1.725E-05</td>
    <td>390950 5.465E-04</td>
    <td>150800 1.241E-08</td>
    <td>571410 1.541E-07</td>
  </tr>
  <tr>
    <td>541311</td>
    <td>2.022E-05</td>
    <td>340830 1.170E-01</td>
    <td>511301 1.660E-05</td>
    <td>571430 5.033E-04</td>
    <td>531280 5.076E-09</td>
    <td>370930 1.693E-07</td>
  </tr>
  <tr>
    <td>10030</td>
    <td>7.573E-06</td>
    <td>571290 8.144E-02</td>
    <td>501300 1.233E-05</td>
    <td>350911 4.409E-04</td>
    <td>531301 3.945E-09</td>
    <td>561430 1.613E-07</td>
  </tr>
  <tr>
    <td>541291</td>
    <td>4.537E-12</td>
    <td>431030 7.896E-02</td>
    <td>320770 8.081E-06</td>
    <td>621530 3.937E-04</td>
    <td>0 0.0</td>
    <td>370920 1.295E-07</td>
  </tr>
</table>

---

## Page 91

Table B-5. Flow Rates and Heat-Generation Rates of the Fission-Product Streams in a Typical 2250-Mw (thermal) Single-Fluid MSBR

<table>
  <tr>
    <th rowspan="2">Stream</th>
    <th colspan="2">Flow Rates</th>
    <th rowspan="2">Total Power (Mw)</th>
    <th rowspan="2">Gamma Power (Mw)</th>
    <th rowspan="2">Poison Fraction</th>
  </tr>
  <tr>
    <th>g/day</th>
    <th>moles/day</th>
  </tr>
  <tr>
    <td>1</td>
    <td>500</td>
    <td>4.388</td>
    <td>11.68</td>
    <td>5.75</td>
    <td>5.02 x 10<sup>-3</sup></td>
  </tr>
  <tr>
    <td>2</td>
    <td>682.8</td>
    <td>6.149</td>
    <td>15.96</td>
    <td>7.50</td>
    <td>6.37 x 10<sup>-10</sup></td>
  </tr>
  <tr>
    <td>3</td>
    <td>299.2</td>
    <td>3.190</td>
    <td>0.43</td>
    <td>0.34</td>
    <td>3.53 x 10<sup>-4</sup></td>
  </tr>
  <tr>
    <td>4</td>
    <td>717.7</td>
    <td>5.242</td>
    <td>1.29</td>
    <td>0.13</td>
    <td>1.52 x 10<sup>-2</sup></td>
  </tr>
  <tr>
    <td>5</td>
    <td>1.884</td>
    <td>0.016</td>
    <td>0.018</td>
    <td>0.012</td>
    <td>2.52 x 10<sup>-6</sup></td>
  </tr>
  <tr>
    <td>6</td>
    <td>80.81</td>
    <td>0.751</td>
    <td>0.62</td>
    <td>0.13</td>
    <td>7.50 x 10<sup>-4</sup></td>
  </tr>
  <tr>
    <th>Totals</th>
    <th>2282</th>
    <th>19.74</th>
    <th>30.00</th>
    <th>13.87</th>
    <th>2.13 x 10<sup>-2</sup></th>
  </tr>
</table>

---

## Page 92

Table B-6. Material Balance for Thorium Consumption in a Typical 2250-Mw (thermal) Single-Fluid MSBR

<table>
  <tr>
    <th> </th>
    <th> </th>
  </tr>
  <tr>
    <td>Processing rate of fission products</td>
    <td>2282.37 g/day</td>
  </tr>
  <tr>
    <td>Processing rate of actinides</td>
    <td>201.20 g/day</td>
  </tr>
  <tr>
    <td>Deposition rate in graphite</td>
    <td>35.65 g/day</td>
  </tr>
  <tr>
    <td>Fission rate of miscellaneous actinides</td>
    <td>6.01 g/day</td>
  </tr>
  <tr>
    <td>Total fission products and actinides removed</td>
    <td>2525.23 g/day</td>
  </tr>
  <tr>
    <td>Burnup rate of thorium</td>
    <td>2529.06 g/day</td>
  </tr>
</table>

---

## Page 93

INTERNAL DISTRIBUTION

1. C. F. Baes
2. H. F. Baumann
3. S. E. Beall
4. M. J. Bell
5. R. E. Blanco
6. F. F. Blankenship
7. G. E. Boyd
8. R. B. Briggs
9. R. E. Brooksbank
10. K. B. Brown
11. W. L. Carter
12. H. D. Cochran, Jr.
13. F. L. Culler
14. J. R. Distefano
15. W. P. Eatherly
16. D. E. Ferguson
17. L. M. Ferris
18. J. H. Frye
19. W. R. Grimes
20. A. G. Grindell
21. P. A. Haas
22. B. A. Hannaford
23. J. R. Hightower, Jr.
24. C. W. Kee
25. R. B. Lindauer
26. J. C. Mailen
27. H. E. McCoy
28. L. E. McNeese
29. D. M. Moulton
30. J. P. Nichols
31. E. L. Nicholson
32. J. H. Pashley (K-25)
33. A. M. Perry
34-35. M. W. Rosenthal
36. J. Roth
37. A. D. Ryon
38. W. F. Schaffer, Jr.
39. Dunlap Scott
40. J. H. Shaffer
41. M. J. Skinner
42. F. J. Smith
43. Martha Stewart
44. R. E. Thoma
45. D. B. Trauger
46. Chia-Pao Tung
47. W. E. Unger
48. C. D. Watson
49. J. S. Watson
50. A. M. Weinberg
51. J. R. Weir
52. M. E. Whatley
53. J. C. White
54. R. G. Wymer
55. E. L. Youngblood
56-57. Central Research Library
58-59. Document Reference Section
60-62. Laboratory Records
63. Laboratory Records, RC
64. Y-12 Document Reference Section
65. ORNL Patent Office

EXTERNAL DISTRIBUTION

66. D. F. Cope, Atomic Energy Commission, RDT Site Office (ORNL)
67. A. R. DeGrazia, USAEC, DRDT, Washington, D.C. 20545
68. D. Elias, RDT, USAEC, Washington, D.C. 20545
69. Norton Haberman, RDT, USAEC, Washington, D.C. 20545
70. Kermit Laughon, Atomic Energy Commission, RDT Site Office (ORNL)
71-72. T. W. McIntosh, Atomic Energy Commission, Washington, D.C. 20545
73. M. Shaw, Atomic Energy Commission, Washington, D.C. 20545
74. Laboratory and University Division, ORO
75-89. Division of Technical Information Extension, OR