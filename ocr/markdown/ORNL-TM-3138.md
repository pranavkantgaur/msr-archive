# ORNL-TM-3138



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION - NUCLEAR DIVISION
for the
U.S. ATOMIC ENERGY COMMISSION

ORNL-TM-3138

ENGINEERING DEVELOPMENT STUDIES FOR MOLTEN-SALT BREEDER REACTOR PROCESSING NO. 3

L. E. McNeese

---

## Page 2

This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Atomic Energy Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

---

## Page 3

ORNL-TM-3138

Contract No. W-7405-eng-26

ENGINEERING DEVELOPMENT STUDIES FOR MOLTEN-SALT BREEDER REACTOR PROCESSING NO. 3

L. E. McNeese

MAY 1971

OAK RIDGE NATIONAL LABORATORY
    Oak Ridge, Tennessee
        operated by
    UNION CARBIDE CORPORATION
        for the
    U.S. ATOMIC ENERGY COMMISSION

---

## Page 4

Reports previously issued in this series are as follows:

    ORNL-4204        Period ending June 1967
    ORNL-4234        Period ending September 1967
    ORNL-4235        Period ending December 1967
    ORNL-4364        Period ending March 1968
    ORNL-4365        Period ending June 1968
    ORNL-4366        Period ending September 1968
    ORNL-TM-3053     Period ending December 1968
    ORNL-TM-3137     Period ending March 1969

---

## Page 5

CONTENTS

SUMMARIES ............................................. 1

1. INTRODUCTION ........................................ 5

2. REMOVAL OF PROTACTINIUM FROM A SINGLE-FLUID MSBR .... 6
    2.1 Steady-State Performance for the Case of an MSBR Fueled with Uranium ................. 8
    2.2 Steady-State Performance for the Case of an MSBR Fueled with Plutonium ............. 11

3. EFFECT OF CHEMICAL PROCESSING ON THE NUCLEAR PERFORMANCE OF AN MSBR ..................... 14
    3.1 Computational Procedure .......................... 16
    3.2 Chemical Behavior of Fission Products and Actinides During Processing ............. 17
    3.3 Calculated Results .............................. 18
    3.4 Discussion of Results ........................... 29

4. REDUCTIVE EXTRACTION EXPERIMENTS IN A MILD-STEEL FLOW-THROUGH FACILITY ................. 30
    4.1 Addition of Thorium, and Subsequent Transfers of Thorium-Bismuth Solution ........ 31
    4.2 Addition of Salt, and Hydrofluorination of Salt and Bismuth ........................ 34
    4.3 Hydrodynamic Experiments: Runs HR-1 and -2 ....... 35
    4.4 Hydrodynamic Run HR-3 ........................... 38

5. DIGITAL SIMULATION OF THE FLOW CONTROL SYSTEMS FOR THE REDUCTIVE EXTRACTION FACILITY .................................................. 39
    5.1 Salt and Metal Feed Systems To Be Studied ........ 41
    5.2 Mathematical Analysis ............................ 41
    5.3 Solution of Equations and Calculated Results ..... 45

6. ELECTROLYTIC CELL DEVELOPMENT ....................... 50
    6.1 Formation of Frozen Salt Layers in Regions of High Heat Generation .................. 50
    6.2 Use of Beryllium Oxide as an Electrical Insulator ..................................... 54

---

## Page 6

CONTENTS (Continued)

7. ANALYSIS OF MASS TRANSFER IN ELECTROLYTIC CELLS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

---

## Page 7

SUMMARIES

REMOVAL OF PROTACTINIUM FROM A SINGLE-FLUID MSBR

System performance for the proposed flowsheet for isolating protactinium from a single-fluid MSBR has been recalculated using current data for reduction potentials and the solubility of thorium in bismuth. The results indicate that protactinium can be isolated satisfactorily from reactors fueled with uranium or plutonium.

EFFECT OF CHEMICAL PROCESSING ON THE NUCLEAR PERFORMANCE OF AN MSBR

A series of calculations has been performed to investigate the effects of individual fission product elements on the neutron poisoning of a molten-salt breeder reactor. The most important elements are Nd, Sm, and Pm.

REDUCTIVE EXTRACTION EXPERIMENTS IN A MILD-STEEL FLOW-THROUGH FACILITY

A bismuth solution containing about \( 10^{-4} \) mole fraction thorium was fed through the reductive extraction facility in order to complete the removal of oxides from surfaces of the system. Analyses of samples of bismuth taken from various vessels showed only small changes in the thorium concentration. This indicates that the earlier hydrogen treatment of the system had been quite effective in removing oxides.

Three experiments were performed in which bismuth and molten salt (72-16-12 mole % LiF-BeF\(_2\)-ThF\(_4\)) were fed to the packed extraction column. In the first two runs, the pressure drop across the column and associated transfer lines was greater than expected due to iron deposits in the bismuth exit line from the column. After the tubing had been replaced, a third run was made at salt and bismuth flow rates of about 75 ml/min.

---

## Page 8

The flow rates were not steady, apparently due to bismuth that was trapped in the salt overflow loop at the top of the column. The loop was modified to correct this condition.

DIGITAL SIMULATION OF THE FLOW CONTROL SYSTEMS
FOR THE REDUCTIVE EXTRACTION FACILITY

A digital simulation of the bismuth and salt flow control systems for the reductive extraction facility was carried out to determine controller constants that would result in satisfactory operation. We found that: (1) the system is stable, (2) proportional control is acceptable, and (3) the system can be brought to a steady-state condition in an acceptably short time.

ELECTROLYTIC CELL DEVELOPMENT

The proposed reductive extraction processes for isolating protactinium and removing rare earths are based on the use of electrolytic cells for reducing lithium and thorium fluorides into a bismuth cathode. These cells will require an electrically insulating material that can withstand the corrosive conditions present at the cell anode. Frozen layers of salt are being considered for this application; experiments have shown that such salt layers can be maintained in a region of high heat generation if sufficient cooling is provided. Beryllium oxide may also be useful in cell construction since it is a good electrical insulator, has a high thermal conductivity, and is relatively insoluble in molten fluoride salts of interest. We are presently assembling the equipment for an experiment in which an anode fabricated from BeO will be used. The portion of the BeO expected to contact molten salt will normally be covered by a layer of frozen salt.

---

## Page 9

ANALYSIS OF MASS TRANSFER IN ELECTROLYTIC CELLS

A study of factors affecting mass transfer in electrolytic cells has been initiated to identify important cell parameters and to aid in understanding and interpreting experimental data.

A general mathematical model describing important changes in potential and concentrations throughout a cell was developed. This model was applied to the cathode region of an electrolytic cell containing an LiF-BeF$_2$-ThF$_4$ mixture of the composition expected in the electrolytic cell for the rare-earth removal system. Calculated results (which are only approximate) indicate that the maximum current density obtainable may be about 0.16 amp/cm$^2$; at this current density, reduction of BeF$_2$ is likely to begin.

AXIAL MIXING IN PACKED COLUMNS WITH HIGH-DENSITY FLUIDS

Axial diffusion may be important in determining the performance of packed-column contactors in flowsheets proposed for MSBR processing. Since relatively few data on axial dispersion are available, we have initiated a study of axial dispersion in packed columns using mercury and water to simulate bismuth and salt. Preliminary data using a steady-state technique indicated that the dispersion coefficient in a 2-in.-diam column packed with 3/8-in. Raschig rings is about 3.6 cm$^2$/sec. No significant dependence of the dispersion coefficient on mercury or water flow rate has been observed thus far.

REMOVAL OF HEAT FROM PACKED-COLUMN CONTACTORS USED FOR ISOLATING PROTACTINIUM

Estimates have been made of heat transfer and temperature distribution within packed columns used for isolating protactinium under various operating conditions. It was concluded that the maximum temperature difference

---

## Page 10

between the center line of the column and the column wall will be less than 150°C if flow of either the salt or the bismuth can be maintained. This value is acceptably low. The temperature difference between the center line of the column and the wall is expected to be substantially lower than 150°C during periods of normal operation.

MSRE DISTILLATION EXPERIMENT

The experiment to demonstrate high-temperature, low-pressure distillation of irradiated MSRE fuel carrier salt was successfully completed in an uneventful 31-hr operation. Approximately 12 liters of salt was distilled, and 11 condensate samples were collected.

Preliminary results indicate that the behavior of the major components (LiF, BeF$_2$, and ZrF$_4$) was as expected. The relative volatility of $^{144}$CeF$_3$ was higher by about two orders of magnitude than the expected value. An explanation of this discrepancy is not available; however, as other data become available, it may be resolved.

---

## Page 11

1. INTRODUCTION

A molten-salt breeder reactor (MSBR) will be fueled with a molten fluoride mixture that will circulate through the blanket and core regions of the reactor and through the primary heat exchanger. We are developing processing methods for use in a close-coupled facility for removing fission products, corrosion products, and fissile materials from the molten fluoride mixture.

Several operations associated with MSBR processing are under study. The remaining parts of this section describe (1) calculated results showing the steady-state performance of a protactinium isolation system for reactors fueled with uranium or plutonium; (2) material-balance calculations showing the effect of fission product removal times on reactor performance for important fission products; (3) experiments on reductive extraction in a mild-steel flow-through facility; (4) a simulation of the flow control system for the semicontinuous reductive extraction system; (5) experiments related to the development of electrolytic cells for use with molten salt and bismuth; (6) an analysis of factors limiting the rate of transfer of materials in electrolytic cells; (7) measurement of axial dispersion in packed columns in which immiscible fluids having large density differences are in countercurrent flow; (8) calculated heat generation rates and temperatures in an extraction column in which protactinium is being extracted from molten salt; and (9) operation of equipment at the Molten Salt Reactor Experiment (MSRE) for demonstration of low-pressure distillation of molten salt using irradiated MSRE fuel carrier salt. This work was carried out in the Chemical Technology Division during the period April through June 1969.

---

## Page 12

2. REMOVAL OF PROTACTINIUM FROM A SINGLE-FLUID MSBR

L. E. McNeese    M. E. Whatley

System performance for the proposed flowsheet for isolating protactinium from a single-fluid MSBR (Fig. 1) has been recalculated using current data for reduction potentials and the solubility of thorium in bismuth. Calculations were made for an MSBR fueled with uranium, as well as for the initial operation of an MSBR fueled with plutonium. According to the flowsheet, fuel salt from the reactor enters the bottom of the extraction column and flows countercurrent to a stream of bismuth containing reduced metals. Ideally, the metal stream entering the top of the column contains sufficient Th and Li to extract only the U and Pu entering the system. The system exploits the fact that Pa is less noble than U and Pu but more noble than Th. Both U and Pu are preferentially extracted in the lower part of the column, while Pa refluxes in the center. High protactinium concentrations are produced in the salt and metal streams. Most of the protactinium in the system can be isolated by diverting the salt stream through a tank of sufficient size (i.e., with a volume of about 200 ft\(^3\)).

In making the calculations, the following values were assumed: fuel salt composition, 71.7-16-12-0.3 mole % LiF-BeF\(_2\)-ThF\(_4\)-UF\(_4\); reactor volume, 1461 ft\(^3\); processing rate, 2.5 gpm (three-day cycle); operating temperature, 600°C; reactor power, 1000 Mw(electrical); and Pa decay tank volume, 200 ft\(^3\). The extraction column consisted of three theoretical stages above the decay tank and four stages below the decay tank. The Th and Li concentrations in the Bi stream being fed to the column were 1.6 x 10\(^{-3}\) and 1.4 x 10\(^{-4}\) mole fraction respectively. In the calculations for an MSBR fueled with plutonium, the salt composition was assumed to be 71.8-16-12-0.2 mole % LiF-BeF\(_2\)-ThF\(_4\)-PuF\(_3\); other values were the same as those given above.

---

## Page 13

ORNL DWG 68-9438

UF_4 IN SALT

SINGLE FLUID REACTOR

ELECTROLYTIC OXIDIZER - REDUCER

COLUMN

COLUMN

Pa DECAY TANK

UF_4 AND PaF_4 IN SALT

U IN Bi

Fig. 1. Scheme for Isolating Protactinium in a Single-Fluid MSBR.

---

## Page 14

2.1 Steady-State Performance for the Case of an MSBR Fueled with Uranium

Typical calculated concentration profiles in the extraction column are shown in Fig. 2. The uranium concentration in the salt increases from the inlet value of 0.003 mole fraction to approximately 0.004 mole fraction in the first stage because of the reduction of U(IV) to U(III). It then decreases steadily to negligible values at the salt outlet. The concentration of protactinium in the salt increases from the inlet value of \(1.39 \times 10^{-5}\) mole fraction to a maximum of 0.0021 mole fraction, then decreases to negligible values near the salt outlet. The concentration of Th in the Bi stream decreases from about 0.00132 mole fraction in the upper part of the column to \(7.9 \times 10^{-8}\) mole fraction near the Bi outlet. The concentration of Li in the Bi decreases from about 0.00124 mole fraction in the upper part of the column to about 0.00011 mole fraction at the bottom of the column.

The concentration of uranium and protactinium in the salt entering the decay tank are \(1.25 \times 10^{-5}\) and \(1.325 \times 10^{-3}\) mole fraction respectively. The concentrations of uranium and protactinium in the decay tank are \(2.63 \times 10^{-5}\) and \(1.312 \times 10^{-3}\) mole fraction respectively. Under ideal steady-state operating conditions, approximately 93% of the protactinium present in the reactor system would be held in the decay tank. However, it is likely that the actual amount of protactinium isolated from the reactor will be somewhat below this value because of an inability to maintain optimum operating conditions.

The variation of the calculated steady-state protactinium concentration in the reactor and in the decay tank with bismuth flow rate is shown in Fig. 3. The minimum protactinium concentration in the reactor is obtained when the bismuth flow rate is just sufficient to extract the uranium entering the system. At slightly higher bismuth flow rates, protactinium will also be extracted since it is the next component in order of decreasing nobility. At bismuth flow rates slightly lower than the optimum rate (about 5.3 gpm), some of the uranium will not be extracted; instead, it will displace protactinium from the decay tank,

---

## Page 15

ORNL-DWG 69-7640

LiF
BeF2
ThF4

U IN SALT
U IN METAL
Li IN METAL
Th IN METAL
Li AND Th IN METAL
Pa IN SALT
Pa IN METAL
U IN SALT
U IN METAL

REACTOR CONCENTRATION

Pa DECAY TANK
INLET CONC    EXIT CONC
Pa = 1.325 x 10^{-3}    1.312 x 10^{-3}
U = 1.249 x 10^{-5}    2.628 x 10^{-5}

STAGE NUMBER

Fig. 2. Calculated Concentration Profiles in Protactinium Isolation Column for Reactor Fueled with Uranium.

---

## Page 16

ORNL-DWG 69-7641

CONDITIONS
REACTOR VOLUME: 1461 ft^3
DECAY TANK VOLUME: 200 ft^3
SALT FLOW RATE: 2.5 gpm
TOWER ABOVE TANK: 3 STAGES
TOWER BELOW TANK: 4 STAGES

Fig. 3. Variation of Calculated Steady-State Protactinium Concentration in the Reactor and in the Decay Tank with Bismuth Flow Rate for an MSBR Fueled with Uranium.

---

## Page 17

forcing the latter to flow out the top of the column if the flow rate is not corrected. In either case, some protactinium would be allowed to return to the reactor, and the effectiveness of the system would be diminished.

The flowsheet has several very desirable characteristics, including (1) a negligible holdup of fissile \(^{233}\)U in the isolation system, (2) an almost immediate return of newly produced \(^{233}\)U to the reactor system, and (3) a closed system that precludes loss of protactinium, \(^{233}\)U, or other components of the fuel salt. Since the performance of the system is sensitive to variations in operating conditions, attention has been given to methods for controlling the system and for making the performance less dependent on operating conditions. The removal of uranium from the center of the column makes the system less sensitive to minor changes in operating conditions (see Fig. 4). For example, removal of 2% of the uranium in the salt entering the decay tank by fluorination results in complete stabilization of the system with respect to bismuth flow rate variations (below the optimum flow rate) as large as 1.03% of the optimum. The uranium concentration in the salt, which is very sensitive to small changes in operating conditions near optimum conditions, increases by a factor of 5000 for a decrease in bismuth flow rate of only 0.037%.

2.2 Steady-State Performance for the Case of an MSBR Fueled with Plutonium

An MSBR may be fueled initially with plutonium, which would remain in the reactor system during the time required for the \(^{233}\)Pa and \(^{233}\)U inventories to build up. Since the value for the Pu-Pa separation factor is only about one-half that for the U-Pa separation factor, we would expect the isolation of Pa from a Pu-fueled system to be more difficult than from a U-fueled system. Typical calculated concentration profiles in the extraction column for a Pu-fueled system are shown in Fig. 5. It was assumed that the Pa inventory in the salt was the steady-

---

## Page 18

Fig. 4. Effects of the Uranium Removal and the Bismuth Flow Rate on the Protactinium Concentration in the Reactor and on the Uranium Concentration in the Salt Entering the Decay Tank.

---

## Page 19

ORNL-DWG 69-7638

o LiF
o BeF_2
o ThF_4

Li IN METAL
Pa IN METAL
Th IN METAL
Pa IN SALT
Pu IN METAL
Pu IN SALT

mole fraction

REACTOR CONCENTRATION

Pa DECAY TANK
INLET CONC    EXIT CONC
Pu = 2.22 \times 10^{-4}    2.22 \times 10^{-4}
Pa = 1.244 \times 10^{-3}    1.231 \times 10^{-3}
U = 0    1.3 \times 10^{-5}

STAGE NUMBER

Fig. 5. Calculated Concentration Profiles in the Protactinium Isolation Column for a Reactor Fueled with Plutonium.

---

## Page 20

state value and that a negligible quantity of U was present; although this condition will not actually exist, the results for such a case should indicate the relative ease or difficulty to be encountered in isolating Pa from a system fueled with Pu. The plutonium concentration in the salt decreases steadily from the inlet value of 0.0002 mole fraction to negligible values at the salt outlet. The concentration of protactinium in the salt increases from the inlet value of 2.5 x 10^{-5} mole fraction to a maximum of 1.244 x 10^{-3} mole fraction, then decreases to negligible values. The concentration of Th in the Bi stream decreases from 1.26 x 10^{-3} mole fraction in the upper part of the column to 5.6 x 10^{-6} mole fraction at the Bi outlet. The concentration of lithium in the bismuth decreases from about 1.23 x 10^{-3} mole fraction in the upper part of the column to about 3.2 x 10^{-4} mole fraction at the column exit.

The concentrations of plutonium and protactinium in the salt entering the decay tank are 2.22 x 10^{-4} and 1.244 x 10^{-3} mole fraction respectively. The concentration of protactinium in the decay tank is 1.231 x 10^{-3} mole fraction. Under ideal steady-state operating conditions, approximately 87% of the protactinium present in the reactor system would be held in the decay tank.

The variation of the protactinium concentration in the reactor and in the decay tank with bismuth flow rate is shown in Fig. 6. The results indicate that the isolation of protactinium in a reactor fueled with plutonium would be feasible.

3. EFFECT OF CHEMICAL PROCESSING ON THE NUCLEAR PERFORMANCE OF AN MSBR

M. J. Bell    L. E. McNeese

A series of calculations has been performed to investigate the importance of individual fission product elements on the neutron poisoning

---

## Page 21

ORNL-DWG 69-7642

CONDITIONS
REACTOR VOLUME: 1461 ft^3
DECAY TANK VOLUME: 200 ft^3
SALT FLOW RATE: 2.5 gpm
TOWER ABOVE TANK: 3 STAGES
TOWER BELOW TANK: 4 STAGES

DECAY TANK
REACTOR

Fig. 6. Variation of Calculated Steady-State Protactinium Concentration in the Decay Tank and in the Reactor with Bismuth Flow Rate for an MSBR Fueled with Plutonium.

---

## Page 22

of a molten salt reactor. These calculations were made with a computer code, MODROD, which is a combination of the ROD reactor optimization and design code and the MATADOR steady-state material balance code. \(^{1,2}\) MODROD allows an accurate computation of the neutron production and loss in the reactor core and of the material balances for 461 fission product isotopes. The calculations were performed for a 2250-Mw(thermal) single-fluid MSBR fueled with 1680 ft\(^3\) of fuel salt of nominal composition 71.7-16.0-12.0-0.3 mole % LiF-BeF\(_2\)-ThF\(_4\)-UF\(_4\). Further details of the reactor concept are given in ref.

3.1 Computational Procedure

The MODROD computer code employs ROD as a main program to perform reactor physics calculations that are used to provide neutron absorption rates for MATADOR, which is used as a subroutine. ROD performs a nine-energy-group diffusion calculation in the radial and axial directions and a two-dimensional flux synthesis. It also performs a steady-state material balance calculation for a number of important neutron absorbers in the fuel salt, moderator, and reactor vessel. These calculations are performed for a fixed reactor configuration (variable specified option) for an assumed "lumped" fission product concentration in order to obtain a set of concentrations and neutron absorption rates for the fuel material. These data, along with the ratio of the resonance flux per unit lethargy to the thermal flux and the spectrum-averaged neutron cross section for a reference nuclide, are then used by the MATADOR subroutine. The reference nuclide has a cross section of 1.0 barn for 2200-m/sec neutrons, and this cross section varies with neutron energy, E, as \( \frac{1}{\sqrt{E}} \). MATADOR uses the absorption rate, concentration, and average cross section of the reference absorber to compute a mean thermal flux, assuming a value of 200 Mev for the average thermal energy released in fission. This flux is equal to the quantity f\(\phi_2\), which has been defined by Alexander \emph{et al.}\(^4\) and is equivalent to the thermal flux of Wescott.\(^5\) It is used by MATADOR to compute neutron absorption rates for the fission products and those materials not treated explicitly in ROD:

---

## Page 23

\[
\overline{\sigma \phi} = f_{\phi_2} \left[ \sigma_a^{2200} + \text{RIFAC} * \text{RI} \right],
\]
(1)

where

\[
\overline{\sigma \phi} = \text{spectrum-averaged neutron absorption rate in given isotope},
\]
\[
f_{\phi_2} = \text{thermal flux},
\]
\[
\sigma_a^{2200} = \text{cross section for 2200-m/sec neutrons},
\]
\[
\text{RIFAC} = \text{resonance integral factor},
\]
\[
\text{RI} = \text{resonance integral for given isotope}.
\]

For the isotopes \(^{232}\mathrm{Th},\ ^{233}\mathrm{Pa},\ ^{233}\mathrm{U},\ ^{234}\mathrm{U},\ ^{235}\mathrm{U},\ ^{236}\mathrm{U},\ \text{and}\ ^{237}\mathrm{Np}\), which are treated separately in ROD, MATADOR uses the absorption rates calculated by ROD directly. Using these neutron absorption rates, the MATADOR subroutine computes steady-state inventories for all of the materials in the fuel salt, as described in ref. 2, taking into account diffusion of the noble gases into the graphite and mass transfer of the noble gases and metals to the circulating helium bubbles. The steady-state concentrations as determined by MATADOR are then used to compute a new lumped fission product poisoning, which is used as input for ROD to repeat the diffusion and neutron balance calculations. This cycle is repeated until the change in the ratio of the lumped fission product concentrations for two successive iterations is less than 1%.

3.2 Chemical Behavior of Fission Products and Actinides During Processing

In the calculations that were performed, the effect of chemical processing on the neutron poisoning by individual fission product elements was investigated by varying the efficiency with which these elements were removed from the fuel salt about a reference value. The reference case assumed that halogens and rare earths were removed on a 50-day cycle, zirconium and seminoble metals on a 200-day cycle, protactinium on a five-day cycle, and that salt was discarded on a 3000-day cycle to remove

---

## Page 24

the active metals and neptunium. In addition, the noble gases and the noble metals were assumed to have a 50-sec residence time in the fuel salt and a 110-sec residence time in the helium bubbles. The mass transfer coefficient for migration of the noble gases to the graphite was selected to give a poisoning of 0.5% for \(^{135}\)Xe. The removal efficiencies for the individual elements were varied from \(2^2\) to \(2^{-6}\) for all elements from Zn to Ho, except Kr and Xe. The removal efficiencies for krypton and xenon were kept constant.

The base case used for these calculations differs slightly from that used by Baumann to optimize the reactor design.\(^3\) Baumann assumed that Pa was removed on a 3-day cycle; Eu was removed on a 500-day cycle; Zr, the noble metals, and the noble gases were removed on a 20-sec cycle; and the salt was discarded on a 5-year cycle. The effect of the different assumptions on the reactor performance is illustrated in Table 1, which compares the neutron balance for Baumann's system with the neutron balance for the system described in this report. The removal times used in our work give a lower breeding ratio than that for Baumann's Case CC-58 (1.0611 vs 1.0645). The corresponding fuel yield is decreased from 3.338% per annum to 3.214% per annum.

3.3 Calculated Results

The effect of chemical processing on the performance of the reference MSBR is illustrated in Figs. 7-15. The quantities plotted are the change in fuel yield and the change in fuel cycle cost as a function of removal time. The change in fuel cycle cost includes only the inventory charges for the excess fissile material that would be required if an element were removed less efficiently than in the base case for a fixed processing scheme. The elements whose poisoning is most significantly affected by chemical processing are the rare earths, especially Nd, Sm, and Pm. Other elements which are important are Zr, Ba, and Sr. A number of elements, primarily noble metals and seminoble metals, are not included in the figures. No significant variation in the reactor performance was observed for these materials over the range of processing efficiencies investigated.

---

## Page 25

Table 1. Comparison of Neutron Balances in Reference MSBR Design with Those Calculated for Assumed Processing Conditions

<table>
  <tr>
    <th rowspan="2"></th>
    <th colspan="3">Baumann Case CC-58<sup>a</sup></th>
    <th colspan="3">This Report</th>
  </tr>
  <tr>
    <th>Absorption</th>
    <th>Capture</th>
    <th>Fission</th>
    <th>Absorption</th>
    <th>Capture</th>
    <th>Fission</th>
  </tr>
  <tr>
    <td>232Th</td>
    <td>0.9889</td>
    <td>0.9858</td>
    <td>0.0031</td>
    <td>0.9847</td>
    <td>0.9816</td>
    <td>0.0031</td>
  </tr>
  <tr>
    <td>233Pa</td>
    <td>0.0017</td>
    <td>0.0017</td>
    <td>0.0000</td>
    <td>0.0026</td>
    <td>0.0026</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>233U</td>
    <td>0.9248</td>
    <td>0.1001</td>
    <td>0.8247</td>
    <td>0.9230</td>
    <td>0.0999</td>
    <td>0.8230</td>
  </tr>
  <tr>
    <td>234U</td>
    <td>0.0809</td>
    <td>0.0805</td>
    <td>0.0004</td>
    <td>0.0826</td>
    <td>0.0822</td>
    <td>0.0004</td>
  </tr>
  <tr>
    <td>235U</td>
    <td>0.0752</td>
    <td>0.0140</td>
    <td>0.0612</td>
    <td>0.0770</td>
    <td>0.0143</td>
    <td>0.0627</td>
  </tr>
  <tr>
    <td>236U</td>
    <td>0.0085</td>
    <td>0.0085</td>
    <td>0.0000</td>
    <td>0.0089</td>
    <td>0.0089</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>237Np</td>
    <td>0.0059</td>
    <td>0.0059</td>
    <td>0.0000</td>
    <td>0.0070</td>
    <td>0.0070</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>9Be</td>
    <td>0.0055</td>
    <td>0.0009</td>
    <td>0.0046</td>
    <td>0.0055</td>
    <td>0.0009</td>
    <td>0.0046</td>
  </tr>
  <tr>
    <td>9Be (n,α)</td>
    <td>0.0016</td>
    <td>0.0016</td>
    <td>0.0</td>
    <td>0.0016</td>
    <td>0.0016</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>7Li</td>
    <td>0.0160</td>
    <td>0.0160</td>
    <td>0.0</td>
    <td>0.0159</td>
    <td>0.0159</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>F</td>
    <td>0.0206</td>
    <td>0.0206</td>
    <td>0.0</td>
    <td>0.0205</td>
    <td>0.0205</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>6Li</td>
    <td>0.0023</td>
    <td>0.0023</td>
    <td>0.0000</td>
    <td>0.0021</td>
    <td>0.0021</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>Graphite</td>
    <td>0.0522</td>
    <td>0.0522</td>
    <td>0.0</td>
    <td>0.0520</td>
    <td>0.0520</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>Fission product reference element</td>
    <td>0.0000</td>
    <td>0.0000</td>
    <td>0.0</td>
    <td>0.0000</td>
    <td>0.0000</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>Leakage</td>
    <td>0.0018</td>
    <td>0.0018</td>
    <td>0.0</td>
    <td>0.0019</td>
    <td>0.0019</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>Delayed neutrons</td>
    <td>0.0032</td>
    <td>0.0032</td>
    <td>0.0</td>
    <td>0.0032</td>
    <td>0.0032</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>Fixed poison fraction</td>
    <td>0.0050</td>
    <td>0.0050</td>
    <td>0.0000</td>
    <td>0.0050</td>
    <td>0.0050</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>"Lumped" fission products</td>
    <td>0.0146</td>
    <td>0.0146</td>
    <td>0.0</td>
    <td>0.0147</td>
    <td>0.0147</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>Chromium</td>
    <td>0.0014</td>
    <td>0.0014</td>
    <td>0.0000</td>
    <td>0.0014</td>
    <td>0.0014</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>Iron</td>
    <td>0.0007</td>
    <td>0.0007</td>
    <td>0.0000</td>
    <td>0.0007</td>
    <td>0.0007</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>Nickel</td>
    <td>0.0183</td>
    <td>0.0183</td>
    <td>0.0000</td>
    <td>0.0183</td>
    <td>0.0183</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>Molybdenum</td>
    <td>0.0023</td>
    <td>0.0023</td>
    <td>0.0000</td>
    <td>0.0023</td>
    <td>0.0023</td>
    <td>0.0000</td>
  </tr>
  <tr>
    <td>ne</td>
    <td>2.2316</td>
    <td></td>
    <td></td>
    <td>2.2310</td>
    <td></td>
    <td></td>
  </tr>
</table>

<sup>a</sup> MSR Program Semiann. Progr. Rept., Feb. 28, 1969, ORNL-4396, pp. 77-79.

---

## Page 26

Fig. 7. Effect of Neodymium Removal Time on MSBR Performance.

---

## Page 27

Fig. 10. Effect of Zirconium Removal Time on MSBR Performance.

---

## Page 28

Fig. 9. Effect of Protactinium Removal Time on MSBR Performance.

---

## Page 29

Fig. 8. Effect of Samarium Removal Time on MSBR Performance.

---

## Page 30

Fig. 11. Effect of Europium Removal Time on MSBR Performance.

---

## Page 31

Fig. 12. Effect of Praseodymium Removal Time on MSBR Performance.

---

## Page 32

Fig. 13. Effect of Lanthanum Removal Time on MSBR Performance.

---

## Page 33

Fig. 14. Effect of Barium Removal Time on MSBR Performance.

---

## Page 34

Fig. 15. Effect of Strontium Removal Time on MSBR Performance.

---

## Page 35

3.4 Discussion of Results

We have investigated the effect of the removal efficiencies for fission product elements on the performance of an MSBR. Experimental data available for a number of elements indicate that the removal times of these elements will differ significantly from the times set for the reference case.6 The present results allow estimates to be made of the magnitude of the change in fuel yield and fuel cycle cost as a result of such differences. The data are also useful for estimating the change in power cost due to fissile inventory charges and changes in breeding ratio for alternative processing schemes.

The present investigation shows no effect of processing of the noble metals (Nb through Ag, Se, and Te) on the performance of the reactor. This results from the assumed removal of these elements on a short (50-sec) cycle as a smoke or mist. This treatment is consistent with reported noble-metal behavior in the MSRE.7 However, if conditions in an MSBR are sufficiently different from those in the MSRE (thereby resulting in longer removal times), the chemical processing of these elements will have an important effect.

A simplification made in this study was the treatment of the cross sections of the isotopes of samarium in the same manner as those of the other fission products. However, in a typical ROD calculation, the isotopes \(^{149}\)Sm and \(^{151}\)Sm are considered sufficiently important as neutron absorbers to be included explicitly in the nuclear calculations. Several calculations were performed using a more precise treatment of samarium in order to determine the magnitude of the error introduced in the present study. For samarium removal times of less than 100 days, the agreement between the two treatments is quite satisfactory (i.e., \( \pm 2\% \) in the predicted changes). At longer times, the two-group treatment of the cross section used here overestimates the samarium poisoning. The poisoning is overestimated by 20% at 800 days, the longest removal time for which the comparison was made. However, the operating conditions for the

---

## Page 36

MSBR anticipate that samarium will be removed efficiently at times less than 800 days; the results are applicable in the expected range of operating conditions. A few of the data points were also checked for neodymium and promethium, using the complete ROD treatment of the fission products. For these elements, the values for poisoning computed by both ROD and MODROD showed excellent agreement over the entire range of removal times.

4. REDUCTIVE EXTRACTION EXPERIMENTS IN A MILD-STEEL FLOW-THROUGH FACILITY

B. A. Hannaford    H. D. Cochran
L. E. McNeese      C. W. Kee

Equipment\(^8\) for the study of reductive extraction in a mild-steel, flow-through facility has been installed. Preliminary testing of this equipment and the addition and purification of a bismuth charge (184 kg) have been described.\(^9\) Following purification of the bismuth, sufficient metallic thorium was added to the system to produce a thorium concentration of \(10^{-4}\) mole fraction.

The bismuth-thorium solution was fed through the system in order to remove residual oxides from the surfaces of the system. The small changes in the thorium concentration in the solution indicated that the earlier hydrogen treatment of the system had thoroughly reduced oxides present on the steel surfaces. A 52.8-kg charge of salt (72-16-12 mole % LiF-BeF\(_2\)-ThF\(_4\)) was then transferred to the treatment vessel containing the bismuth charge for a 30-hr treatment with HF-H\(_2\) to remove trace quantities of oxygen and to oxidize the thorium metal to ThF\(_4\).

Three experiments were performed in which bismuth and salt were fed to the column. In the first two runs, the pressure drop across the column and associated transfer lines was greater than expected; it prevented the flow of bismuth from the column in the second run. The bismuth drain line was found to be blocked by iron crystals, which resulted from the

---

## Page 37

mass transport of iron from the hotter regions of the system. After the blocked tubing had been replaced, a third run was made at flow rates of about 75 ml/min for each phase. However, flow rates were not steady, apparently due to bismuth that was trapped in the salt overflow loop at the top of the column. The loop was modified to allow bismuth to drain from the loop to the line carrying bismuth from the bottom of the column. This work is described in greater detail in the sections that follow. A digital simulation of the automatic flow control systems for the salt and bismuth was carried out to determine whether the control system was stable or whether it might introduce oscillations into the flow rates; this work is discussed in Sect. 5,

4.1 Addition of Thorium, and Subsequent Transfers of Thorium-Bismuth Solution

A total of 201.5 g of thorium metal in the form of irregularly shaped slugs was added to the bismuth in the treatment vessel (Fig. 16) in order to remove the oxide impurities that remained after hydrogen treatment. Samples of bismuth were taken for thorium analysis by withdrawing the metal into a sample capsule through a porous metal filter. The thorium contents of these samples, shown in Fig. 17, are indicative of the rate of dissolution of the thorium in bismuth. The dissolution rate, which was lower than expected, was probably limited by the rate at which the dissolved material diffused away from the surface of the remaining thorium metal.

The bismuth-thorium solution, prepared as described above, was transferred through a fritted-metal filter to the metal feed tank by pressurizing the treatment vessel. The metal solution was then routed through the column and the flowing-stream bismuth samplers to the bismuth catch tank by pressurizing the metal feed tank; this operation served to remove residual oxide from the metal surfaces by reduction with thorium. The pressure required to pass argon through the salt feed line to the column indicated that about 12 in. of bismuth remained

---

## Page 38

Fig. 16. Simplified Salt and Metal Flowsheet.

---

## Page 39

Fig. 17. Dissolution of Thorium in Bismuth as a Function of Time. Thorium metal (301.5 g) added to 200 kg of bismuth at 600°C; stirring by argon sparge ~ 0.3 scfh.

---

## Page 40

in the column, while the lack of a static pressure required to pass argon through the salt return line from the column indicated that this line was free of bismuth. The remaining bismuth was transferred from the column, the salt feed line, and the bismuth return line into the bismuth catch tank by pressurizing the salt feed tank and the column. The effluent bismuth was then transferred from the bismuth catch tank to the treatment vessel.

Samples of bismuth were taken from the bismuth feed tank, the bismuth flowing-stream sampler, the bismuth catch tank, and the treatment vessel. Analyses of these samples showed no appreciable change in thorium content and indicated that most of the oxides that had formed on the piping had been removed from these surfaces by hydrogen treatment prior to the transfer of the bismuth-thorium solution through the system.

4.2 Addition of Salt, and Hydrofluorination of Salt and Bismuth

Sixteen liters of salt (72-16-12 mole % LiF-BeF$_2$-ThF$_4$) was transferred from a salt shipping vessel to the treatment vessel via a temporary heated line. The weight of the salt added to the treatment vessel (52.8 kg) was determined from the decrease in weight of the shipping vessel.

The bismuth and salt in the treatment vessel were then sparged with a H$_2$-HF mixture in order to remove oxides from the salt and dissolved solutes (Th, Li, and Fe) from the bismuth. In order to prevent excessive attack on the containers and piping, the HF concentration was kept below 30 mole %, although an attempt was made to keep the concentration as near 30% as possible in order to obtain the maximum oxide removal rate. The nominal total flow rate was 33 scfh. The HF flow was set by controlling the pressure drop across a capillary; the H$_2$ flow was set by use of a rotameter and was checked by a wet-test meter.

---

## Page 41

From the treatment vessel the H_2-HF stream passed successively through a NaF bed (to remove HF) and then through a wet-test meter (to measure the total H_2 flow). Accumulation of HF in the NaF bed was followed by measuring the temperature along the length of the bed. The weight of unreacted HF leaving the treatment vessel was determined by changes in the weight of the bed.

The total weight of HF fed to the system was determined by weighing the HF supply tank. The system also contained an aqueous scrubber and a smaller (0.05 ft^3/rev) wet-test meter in parallel with the NaF trap for sampling the gas fed to the treatment vessel or leaving the vessel. The concentration of HF in the gas stream was determined by passing the gas through 250 ml of a 0.4 N NaOH solution in the scrubber. When 0.05 ft^3 of H_2 had passed through the wet-test meter, the gas flow was stopped and the solution was removed for analysis. The HF concentration in the gas was determined by titrating small samples of the scrubbing solution with 0.1 N HCl. Both the feed and the discharge streams were monitored in this manner. Utilization of the HF was calculated from the feed and discharge concentrations. A plot of the results (see Fig. 18) showed that the HF utilization quickly decreased from an initial value of about 80% to about 15%, where it remained for a significant period of time.

4.3 Hydrodynamic Experiments: Runs HR-1 and -2

In run HR-1, bismuth and molten salt were fed countercurrently through a packed column at a low flow rate (0.05 liter/min for each phase). The purpose of this run was to demonstrate satisfactory operation of the system in general and of the flow control system in particular.

Run HR-1 was started by filling the column with molten salt. However, when the bismuth flow to the column was initiated, salt was forced out of the column toward the salt feed tank and resulted in a

---

## Page 42

Fig. 18. Utilization of HF as a Function of Time. Hydrofluorination of 20 liters of bismuth and 16 liters of LiF-BeF2-ThF4 (72-16-12 mole %) with HF-H2 at approximately 600°C.

---

## Page 43

negative salt feed rate. During the remainder of the run, a kind of quasi-countercurrent operation was maintained for only 30 min. In this 30-min period, the salt flow reversed direction three times, corresponding to small surges in the bismuth flow rate. Approximately 1.5 of the 3 liters of bismuth fed to the column overflowed to the salt catch tank. Subsequent runs provided the explanation for this behavior, namely, that the salt overflow loop was partially filled with bismuth and the bismuth exit line at the base of the column was partially plugged with iron deposits and/or frozen salt. It was concluded that the flow metering system operated satisfactorily; molten salt was metered to the column at a uniform rate for about 90 min, while bismuth was metered for a shorter time.

Run HR-2 was made to determine the cause of the low bismuth throughput during the first run. In this run, the column was filled with salt, and the salt overflow line from the column was sealed by freezing salt in the exit freeze valve. When bismuth was then fed to the column, much of the salt was displaced and forced back into the salt feed tank. During the period in which bismuth was fed to the column at the rate of about 50 ml/min, bismuth flowed through the column, out the salt inlet line, and into the salt feed catch tank. Very little bismuth flowed through the bismuth outlet line to the bismuth catch tank. Finally, the bismuth flow was stopped, and the column was pressurized from the salt feed tank. Under a pressure of about 20 psi, only about 500 ml of bismuth flowed through the bismuth outlet line in an hour; this made it obvious that an obstruction existed in the line between the column and the bismuth catch tank.

The portion of the bismuth line between the column and the flowing-stream sampler was removed and cut into approximately 6-in.-long sections, which were suspended in an argon atmosphere at about 600°C prior to examination. The bulk of the bismuth and salt in the line drained from the sections, leaving four partial obstructions at likely cold spots. These deposits consisted of clusters of whisker-like crystals that were

---

## Page 44

shown to be primarily iron by spectrographic analysis. The line between the flowing-stream sampler and the bismuth receiver contained a single deposit that completely filled the cross section of the 0.26-in.-ID tubing at the location of a probable cold spot. Elsewhere along the line, the steel tubing was heavily air-oxidized, confirming that these portions of the line had been exposed to temperatures considerably in excess of the 600–650°C range indicated by a few thermocouples. At one point, the wall thickness had decreased from its initial value of 0.058 in. to 0.042 in.

The portion of the line that was replaced was painted with an oxidation-retarding paint, and the number of thermocouples on the line was increased in order to prevent localized overheating. More importantly, the temperature of the bismuth feed tank was reduced from 600°C to 540°C in order to reduce the solubility of dissolved iron from about 70 ppm to about 25 ppm. Calculations indicated that the temperature of the bismuth could be increased to 600°C during its passage through about 5 ft of heated line between the feed tank and the column.

4.4 Hydrodynamic Run HR-3

Run HR-3 was the third attempt to achieve countercurrent contact of salt and bismuth in a packed column. During a period of about 2-1/2 hr, there was no evidence of incipient plugging in any of the lines; however, the salt and bismuth flow rates were not constant. Although these flow rates were programmed to be 90 ml/min and 75 ml/min, respectively, flow was intermittent throughout most of the run. It appeared that the salt overflow loop at the top of the column contained some bismuth — either from the initial transfer of bismuth through the system or from entrainment or flooding at the top of the column. Subsequently, the salt level in the column periodically increased sufficiently to overcome the bismuth seal; this resulted in a sudden flow of salt from the top of the column and, perhaps, replenishment of bismuth, which may have been carried out of the loop.

---

## Page 45

The solution to this problem was to install a line to drain bismuth from the low point in the salt exit line. For the purpose of observing bismuth entrainment, a small chamber and a freeze valve were inserted in the drain line (Fig. 19). With the freeze valve open, large quantities of bismuth passing through the chamber would be detected by changes in pressure between a pair of argon bubblers spaced about 3 in. apart (in elevation). By freezing a seal in the drain line, the rate of bismuth accumulation in the chamber could be measured over a period of time and thus provide data on the rate of bismuth entrainment.

These initial experiments showed that it was sometimes necessary to pressurize the salt jackleg (T-6) with argon in order to maintain the salt flow to the column. Manual control of the argon pressurizing valve and bleed valve proved to be difficult; therefore, we installed an automatic control system that maintained a constant level in T-6 by varying the flow of argon as required. After the automatic controller had been added, operation of the jackleg became quite satisfactory.

5. DIGITAL SIMULATION OF THE FLOW CONTROL SYSTEMS FOR THE REDUCTIVE EXTRACTION FACILITY

C. W. Kee    L. E. McNeese

The rates at which the salt and metal flow out of the feed tanks in the semicontinuous reductive extraction facility (see Sect. 4) are set by using a ramp generator to continuously change the set point of a conventional level controller. The fact that flow from the tanks is proportional to the rate of change of the level suggests that optimum controller constants for this application may be quite different from those for simple level control. In addition, the time lag in pressurization or depressurization of the gas volume above the liquid suggests the possibility of an unstable system. A digital simulation was carried out to investigate the stability of the control system over various ranges of controller settings and to determine the most desirable settings.

---

## Page 46

Fig. 19. Extraction Column with Revised Salt Overflow. Vertical dimensions are to indicated scale; horizontal dimensions are not to scale. Packed section of column, 0.824 in. ID x 24 in. long, filled with 1/4-in.-diam right circular cylinders of molybdenum.

---

## Page 47

5.1 Salt and Metal Feed Systems To Be Studied

The system that was investigated is shown schematically in Fig. 16. It consists of a 20-liter tank filled initially with 15 liters of liquid (salt or bismuth). During operation, the liquid flows out of the tank through a dip tube and 10 ft of 3/8-in.-diam tubing to a discharge point about 125 cm above the entrance to the dip tube. The bismuth flows into the top of the column at the off-gas header pressure, while the salt is routed to a tank in which the pressure at the salt inlet point is set by the pressure drop through the column. The pressure drop of the salt through the column is almost entirely dependent on the bismuth holdup in the column and is approximately equal to the static head produced by the bismuth.

The rate at which argon is fed to the vapor space above the liquid in the feed tanks is determined by a level controller. The set point of the level controller is changed linearly with time and is proportional to the output of a ramp generator whose ramp time is adjustable. Ideally, the level controller maintains the level in the tank at a point equal to the set point. In this case, the flow rate out of the feed tanks is constant and proportional to the output from the ramp generator. The proportionality constant between the flow rate and the rate of change of the ramp generator output is then the tank calibration constant.

5.2 Mathematical Analysis

Consider a feed tank of volume \( V_t \), which consists of a gas volume, \( V_g \), and a liquid volume, \( V_s \). The rate of flow of liquid from the tank is then related to the rate of change of the gas volume as follows:

\[
\frac{dV_g}{dt} = F.
\]

If one assumes ideal gas behavior, the following relation is obtained:

\[
P = \frac{nRT}{V_g},
\]

---

## Page 48

where

P = pressure in the gas space of the vessel,
n = number of moles of gas in the vessel,
R = gas constant,
T = absolute temperature.

If it is assumed that the temperature is constant, P is a function of two variables (n and V_g), and one can write

\[
\frac{dP}{dt} = \frac{\partial P}{\partial n} \frac{dn}{dt} + \frac{\partial P}{\partial V_g} \frac{dV_g}{dt}.
\] (4)

Also,

\[
\frac{\partial P}{\partial n} = \frac{RT}{V_g},
\] (5)

\[
\frac{\partial P}{\partial V_g} = -\frac{nRT}{(V_g)^2} = -\frac{P}{V_g},
\] (6)

\[
\frac{dn}{dt} = \frac{GP}{RT},
\] (7)

and

\[
\frac{dV_g}{dt} = -\frac{dV_s}{dt} = r,
\] (8)

where

G = volumetric flow rate of the gas into the vessel.

The rate at which gas is fed to the vessel was assumed to be proportional to the difference between the volume of liquid in the vessel, V_s, and the corresponding controller set point value, V_{s, set}. Thus

\[
G = K_3 (V_{s, set} - V_s),
\] (9)

---

## Page 49

where
    K_3 = controller constant.

As noted earlier, values of V_{s, set} were provided by a ramp generator and result from the relation

\[
V_{s, set} = V_{s, init} - t F_{set}'
\]

where
    V_{s, init} = initial liquid volume,
    F_{set} = set flow rate.

Substituting Eqs. (5)-(8) into Eq. (4) yields

\[
\frac{dP}{dt} = \frac{GP}{V_g} - \frac{FP}{V_g}.
\]

Since V_g = V_t - V_s, one can then write

\[
\frac{dP}{dt} = \frac{P (G - F)}{V_t - V_s}.
\]

The total pressure at the entrance to the dip tube in the feed tank is the sum of the gas pressure above the liquid and the hydrostatic pressure due to the weight of the liquid. Thus the pressure at the entrance to the dip tube is

\[
p_i = p_g + \frac{V_s}{A} \rho g,
\]

where
    p_i = pressure at the entrance to the dip tube,
    A = cross-sectional area of the vessel,
    \rho = density of liquid,
    g = gravitational constant.

---

## Page 50

If a tank calibration constant, \( K_o \), is defined as

\[
K_o = \frac{A}{\rho g},
\]

Eq. (11) becomes

\[
p_i = p_g + \frac{V_s}{K_o}.
\] (14)

The resistance to the flow of liquid through the line is due to three effects: (1) inlet and exit frictional losses, (2) velocity losses caused by bends in the line, and (3) viscous losses in the equivalent length of straight line. For laminar flow, the functional form of all these resistances is the same and is

\[
F = K_2 \sqrt{\Delta P},
\] (15)

where

\( K_2 \) = a constant,
\( \Delta P \) = dynamic pressure drop through the line.

It was assumed that the entrance and exit losses corresponded to 1 velocity head each and that the bends corresponded to 7.5 velocity heads. The viscous losses were found to represent about 0.5 velocity head. Accordingly, the total resistance to flow through the line was taken to be 10 velocity heads, which then sets the value of \( K_2 \). The liquid was assumed to discharge from the line into a volume having an absolute pressure of 1 atm. Hence, the pressure drop across the line, \( \Delta P \), is given by:

\[
p = p_i - p_e - h \rho g,
\] (16)

where

\( p_e \) = discharge pressure (1 atm absolute),
\( h \) = discharge height above the inlet to the dip tube.

---

## Page 51

Hence, Eq. (15) becomes

\[
F = K_2 V_t^r p_t^r - p_e - h \rho g.
\] (17)

The final set of equations that was solved consists of the following:

\[
\frac{dV_s}{dt} = -F
\] (18)

\[
\frac{dP}{dt} = \frac{P(G - F)}{V_t - V_s}
\] (19)

\[
G = K_3 (V_{s, set} - V_s)
\] (20)

\[
V_{s, set} = V_{s, init} - t F_{set}
\] (21)

\[
p_t = p_g + V_s / K_0
\] (22)

\[
F = K_2 / p_t^r - p_e - h \rho g
\] (23)

5.3 Solution of Equations and Calculated Results

The set of equations listed above was solved by numerical integration, using a trapezoidal-rule approximation. Values for the constants and initial conditions are given in Table 2. The values used for \( V_{s, init} \) and \( F_{set} \) are believed to result in the least stable control action, that is, a small gas volume and a high set point for the liquid flow rate. The initial pressure in the vessel (\( p_{init} \)) was varied over the ranges 2.0 to 3.5 psig and 6.0 to 9.0 psig for salt and bismuth flows, respectively. The controller constant (\( K_3 \)) was varied over the ranges 0.04 to 0.2 sec\(^{-1}\) for salt flow and 0.1 to 0.45 sec\(^{-1}\) for bismuth flow.

---

## Page 52

Table 2. Constants and Initial Conditions Used for Simulation of Flow Control Systems

<table>
  <tr>
    <th>Constant</th>
    <th>Value</th>
  </tr>
  <tr>
    <td>V<sub>t</sub></td>
    <td>20 liters</td>
  </tr>
  <tr>
    <td>V<sub>s,init</sub></td>
    <td>15 liters</td>
  </tr>
  <tr>
    <td>F<sub>set</sub></td>
    <td>150 cm<sup>3</sup>/min</td>
  </tr>
  <tr>
    <td>K<sub>o</sub></td>
    <td>90.9 liters/atm for salt, or<br>31.5 liters/atm for bismuth</td>
  </tr>
  <tr>
    <td>K<sub>2</sub></td>
    <td>7.536 liters/min (atm)<sup>1/2</sup></td>
  </tr>
</table>

One of the most difficult control situations is represented by startup conditions in which the initial pressure in the tank is insufficient to overcome the static head of liquid in the exit line from the tank. Since the available volumes of salt and bismuth are limited, we are primarily interested in rapidly achieving steady flow rather than in damping out disturbances after steady flow is achieved. The effect of the controller constant on the approach to steady flow for the salt and bismuth systems is shown in Figs. 20 and 21, respectively. Operation of the salt system was investigated more extensively since disturbances are more likely to occur in it.

As can be seen in Fig. 20, the critical value of the controller constant appears to be about 0.1 sec<sup>-1</sup> for the salt phase. The nature of the response changes rather slowly from an underdamped to a slightly overdamped situation as the controller constant increases from 0.1 to 0.2 sec<sup>-1</sup>. With higher controller constant values, there would be an increased tendency for the flow to be completely stopped. This is undesirable because bismuth could enter the salt feed line and further upset the system. In addition, higher values for the controller constant introduce instability and do not allow the system to be brought to steady-

---

## Page 53

Initial Tank Pressure = 2 psig

Proportional Controller
Constant = \(\frac{\text{Gas Flow Rate}}{\text{Salt Volume Error}}\) sec\(^{-1}\)

Fig. 20. Calculated Salt-Phase Controller Response to a Stepwise Disturbance. Salt flow rate is shown as a function of salt tank depletion.

---

## Page 54

ORNL DWG 71-105

![Graph showing Bismuth Flow Rate vs. Bismuth Tank Depletion](https://i.imgur.com/3Q5z5QG.png)

Fig. 21. Calculated Bismuth-Phase Controller Response to a Stepwise Disturbance. Bismuth flow rate is shown as a function of bismuth tank depletion. Controller constants are given in sec\(^{-1}\) units.

---

## Page 55

state operation with significantly less tank depletion. We thus conclude that values above 0.2 are to be avoided. On the other hand, controller constants below 0.1 sec\(^{-1}\) provide slow response; therefore, values below 0.05 sec\(^{-1}\) are also considered undesirable. As shown in Fig. 21, satisfactory operation of the bismuth flow control system can be obtained with a controller constant of about 0.1 sec\(^{-1}\).

After steady-state operation has been achieved, the bismuth flow rate is more likely to be stable than the salt flow rate since bismuth discharges from the transfer line at a constant pressure. The discharge pressure for the salt varies because of bismuth holdup in the column. When bismuth flow is initiated, control of the salt flow rate will be difficult (assuming that a salt flow rate has been established). The associated change in discharge pressure is believed to be less severe than a stepwise change of 30 cm of salt, which is equivalent to suddenly imposing a bismuth holdup of about 30% on the column. The response of the salt flow control system to such a change was investigated by choosing an initial tank pressure of 2 psig (see Fig. 20).

Several other factors associated with the control system were considered briefly. Results using proportional, integral control differed little from those using proportional control alone, except that a slower response was observed. The addition of integral control had only a small effect since the system provides its own integral action; that is, the integral of the flow rate, rather than the flow rate, is controlled.

Continuous removal of the pressurizing gas from the feed tank was also considered. This provision was found to have no appreciable effect on the system response as long as the required gas addition rate was well below the difference between the flow capacity of the control valve and the bleed rate. When the required gas flow approached the capacity of the flow control valve, the use of the gas bleed decreased the rate of response of the control system and hence increased the volume of liquid required to achieve steady-state operation. However, a bleed stream is

---

## Page 56

desirable because it increases the response to a decrease in pressure drop. We concluded that a small bleed stream, or no bleed stream at all, should be used at the higher flow rates, while a progressively larger bleed stream is desirable for the lower flow rates. From the standpoint of practicality, the bleed rate should be such that the control valve operates at about a 30 to 40% open position.

In summary, we conclude that: (1) the system is stable, (2) proportional control is adequate, and (3) the system can be brought to a steady-state condition in an acceptably short time.

6. ELECTROLYTIC CELL DEVELOPMENT

M. S. Lin    J. R. Hightower, Jr.
L. E. McNeese

The proposed reductive extraction processes for protactinium isolation and rare-earth removal require the use of electrolytic cells for reducing lithium and thorium fluorides into a bismuth cathode to prepare the metal streams fed to the extraction columns and for oxidizing extracted components from the metal streams leaving the columns. The cells will require the use of an electrically insulating material that can withstand the corrosive conditions present at the cell anode. In the experiments reported in the remainder of this section, frozen salt was used to provide insulation as well as protection against corrosion. The use of BeO, an insulator, is also under study.

6.1 Formation of Frozen Salt Layers in Regions of High Heat Generation

An experiment for studying the formation of frozen salt in regions of high heat generation was carried out previously in a cell constructed from metal rather than quartz.9 Although viewing ports were provided, it was very difficult to estimate the thickness of the frozen salt layer formed around the anode, especially near the salt-gas interface. In order

---

## Page 57

to study the formation and maintenance of a frozen salt layer in a region of high heat generation under conditions of improved visibility, a quartz cell having a quartz divider was used. A U-shaped, 1/4-in.-diam cooling tube was located about 1/4 in. above the divider, as shown in Fig. 22, in order to form a frozen salt layer along the top of the divider.

In our first attempt to operate this type of cell, the bismuth was hydrogen-treated at 700°C with the cooling tube in place. Subsequently, after addition of the molten salt, nitrogen (coolant) was observed to be leaking into the cell from the underside of the U-tube (Fig. 23). We believe that the mild-steel tube was preferentially attacked by bismuth, causing iron to be dissolved at points where bismuth was held between the tube and the divider during the hydrogen treatment period. The continual splashing of bismuth from the main bismuth pool against the small quantity of bismuth in contact with the tube would have allowed the dissolution of a sufficient quantity of iron to saturate all of the bismuth at the operating temperature of 700°C. In the second trial, the cooling tube was not lowered into position until after hydrogen treatment was complete.

With no current flowing through the cell and with both electrodes being sparged with argon at 0.1 to 0.2 scfh, a frozen salt film was easily formed on the cooling tube; a mixture of N_2 and water was used as the coolant. The temperature of the salt (66-34 mole % LiF-BeF_2) in the cell was about 510°C. As expected, the frozen salt film was thicker at the two 90° bends in the tube than along the straight sections of the tube. It was also thicker at the colder end of the horizontal tube than at the warmer end (5/16 in. vs 3/16 in.).

When ac power was applied to the cell, the salt turned a brownish color initially and then black (within a few minutes), as in previous experiments. With a low power input to the cell (37.5 w), the thickness of the frozen salt was practically unchanged (about 1/4 in.). With the applied voltage maintained at 3 v, the current decreased from 12.5 amp to 11.4 amp in 4 min.

---

## Page 58

Fig. 22. Quartz Electrolytic Cell Vessel (4 in. OD) with 1/4-in.-diam Cooling Tube Along Top of Quartz Electrode Divider.

---

## Page 59

Fig. 23. Results of Bismuth Attack on the Underside of the 1/4-in.-diam Tube Used for Forming Frozen Salt Film on Quartz Electrode Divider.

---

## Page 60

At higher currents, the salt became opaque; consequently, it was not possible to observe the frozen salt layer on the tube above the divider. With 4 v between the electrodes, the current was initially 17.8 amp and decreased to 8.8 amp over a period of 15 min. When the voltage was increased to 6 v, the current increased slightly from about 13.8 amp to 14.2 amp (85 w) over a period of about 3 min even though the flow rate of the cooling water was increased. At this time, both the power to the cell and the coolant were turned off; subsequently, the quartz cell cracked, allowing the salt to drain out of the cell. Later, examination revealed that a rather uniform salt layer (about 1/2 in. thick) remained on the cooling tube (Fig. 24). The observed thickness is believed to be the actual thickness of the frozen salt layer at the time that the power was turned off since the salt drained from the cell in less than 30 sec. It was concluded that a frozen layer of salt can be maintained in a region of high heat generation.

6.2 Use of Beryllium Oxide as an Electrical Insulator

Several of the properties of BeO suggest that this material might be useful in constructing an electrolytic cell. Beryllium oxide is a good electrical insulator, has a high thermal conductivity, and is relatively insoluble in molten fluoride salts of interest. However, since BeO would tend to dissolve slowly as well as to be attacked by the BiF_3 present in the salt, a layer of frozen salt would be used to protect it from contact with the molten salt. In the event that the salt layer melted during an upset in cell operation, a low rate of attack on the BeO would be anticipated; thus sufficient time would be available to form a new frozen salt layer. During this period, the BeO would serve as the electrical insulator in the cell.

We have fabricated an anode in which a BeO cup is used as the electrical insulator and serves to separate the two mild-steel liners of the anode (Fig. 25). The assembled cell is shown in Fig. 26. The top edge

---

## Page 61

Fig. 24.  Frozen Salt Film Remaining on Cooling Tube Above Quartz Electrode Divider After the Cell Vessel Cracked.

---

## Page 62

Fig. 25. Anode Cup Assembly Consisting of Inner and Outer Carbon Steel Cladding Separated by BeO Insulator.

---

## Page 63

PHOTO 96226

Fig. 26. Assembled Electrolytic Cell Incorporating the BeO-Insulated Anode Cup Assembly.

---

## Page 64

of the inner liner is cooled by coolant that enters the annulus of the two concentric tubes (3/4 x 3/8 in.) and exits through the center tube. The BeO cup is attached to the inner cup by means of four pins on the liner and four grooves inside the cup. The outer liner is supported on the BeO cup which prevents the two metal liners from contacting each other. The BeO will contact the bulk of the molten salt only before the frozen salt layer is formed around the cooling tube. The anode will be used to test the stability of a frozen salt layer that is in contact with molten bismuth and that is subjected to localized heating which results from high current densities between the two electrodes. Cups of two different sizes (2-1/2 in. OD and 4 in. OD) have been fabricated. The resulting gross anode areas are 13.8 cm\(^2\) and 49.5 cm\(^2\). The two anodes will be used in 4-in.-OD and 7-in.-ID quartz cells, respectively.

7. ANALYSIS OF MASS TRANSFER IN ELECTROLYTIC CELLS

J. S. Watson    L. E. McNeese

In the proposed reductive extraction processes for removing protactinium and rare earths from molten-salt reactor fuels, an electrolytic cell is required (1) to provide lithium and/or thorium metal reductant for the liquid bismuth entering the extraction column, and (2) to oxidize extracted materials from the bismuth after it leaves the column. A study of factors affecting mass transfer in electrolytic cells has been initiated to identify important cell parameters and to aid in understanding and interpreting experimental data.

In principle, one could use the bismuth stream leaving the bottom of the column as the anode and selectively oxidize uranium and other extracted materials from the metal. The bismuth leaving the anode would be essentially pure bismuth, which could then be used as the cathode from which the metal would flow to the top of the extraction column. The salt stream flowing through the cell would serve as the cell electrolyte. Since molten salts of interest are not good conductors, the anode and cathode would have to be located relatively close to each

---

## Page 65

other in order to limit the rate of heat generation in the electrolyte. If the extracted materials were selectively oxidized from the bismuth stream at the anode, the current density obtainable at the anode surface would be limited by the rate at which the extracted materials were transported to the anode.

Since the extracted materials are present at low concentrations, a low anode current density would be obtained; this would require the use of a large anode area. This problem can be avoided by oxidizing bismuth at the anode and thereby generating BiF\(_3\), which would be soluble in the salt. The BiF\(_3\) could then be used to oxidize extracted materials from the bismuth before it enters the electrolytic cell.

A second constraint on cell operation arises because of the relatively low solubility of thorium in the bismuth. High cathode current densities can cause thorium concentrations at the cathode surface to be higher than the solubility of thorium in bismuth; this would result in the formation of solid thorium metal.

7.1 General Mathematical Model

The geometry chosen for a simplified analysis of a molten-salt electrolytic cell is shown in Fig. 27. In this figure, the bismuth anode is on the left and the bismuth cathode is on the right. The anode and the cathode are separated by a molten-salt mixture containing LiF, BeF\(_2\), BiF\(_3\), and possibly ThF\(_4\). Bismuth is oxidized at the anode and enters the salt phase as BiF\(_3\). At the cathode, Li\(^+\), Th\(^{4+}\), and Bi\(^{3+}\) are reduced to metals and enter the metal phase. Under some (undesirable) conditions, Be\(^{2+}\) can also be reduced at the cathode. Both the salt and the metal forming the electrodes flow through the cell, and all concentration changes are assumed to occur across a liquid film that is present on both sides of the interface. Since the anode is a single component (i.e., bismuth), no concentration gradient is assumed to exist in the anode metal.

---

## Page 66

Bi ANODE
CBIA
CBIB
Cks
ANODE SALT FILM
ΔΦAF
ΔΦA
SALT
CBIB
Cks
CATHODE SALT FILM
ΔΦS
Bi CATHODE
CBIC
Cks1
CKM1
CKM
CATHODE METAL FILM
ΔΦCF
ΔΦC

Fig. 27. Schematic Representation of Model Used for Prediction of Mass Transfer Rates in Electrolytic Cells.

---

## Page 67

Decreases in potential may occur across the anode surface (\( \Delta \phi_A \)), the anode salt film (\( \Delta \phi_{AF} \)), the bulk salt (\( \Delta \phi_S \)), the cathode salt film (\( \Delta \phi_{CF} \)), and the cathode interface (\( \Delta \phi_C \)). A description of each of these regions and of the cathode metal film, along with equations defining potential and concentration changes, is given in the sections that follow. Simplifying assumptions that will allow the problem to be attacked at various levels of difficulty are also presented.

It should be noted that, in the salt regions, an electrical charge must be assumed for each ion or species. Lithium fluoride is probably a strongly ionized salt, yielding only Li\(^+\) and F\(^-\) ions in solution. However, thorium and beryllium appear to form fluoride complexes. The behavior of bismuth fluoride is not well understood; thus the fluoride complex could have a charge between 0 and 3+ in the salt phase. In the following sections, transport in the salt regions will be described assuming that, though LiF is completely ionized, BeF\(_2\) and ThF\(_4\) are complexed and BiF\(_3\) is either ionized or complexed. The proposed models can be applied only if these cations form single fluoride complexes; that is, equilibria between several complexes may not be assumed. For example, one can assume that Be, Th, and Bi are either completely ionized or completely complexed; however, the assumption that these metals are partially complexed to form several species is not possible.

Anode Interface. - Bismuth is oxidized to the trivalent state at the anode interface. If bismuth fluoride is completely ionized, there will be no net flux of fluoride ions across the anode salt film; in this case, the decrease in potential across the interface (\( \Delta \phi_A \)) can be approximated by the potential at equilibrium:

\[
\Delta \phi_A = E_{Bi} + \frac{RT}{v_{Bi}F} \ln \frac{a_{BiA}}{a_{Bi\,sat}}
\]

(24)

---

## Page 68

where

\[
E_{\text{Bi}} = \text{reduction potential of BiF}_3 \text{ (in volts)},
\]
\[
\nu_{\text{Bi}} = \text{valence of bismuth} (= 3),
\]
\[
F = \text{Faraday constant},
\]
\[
R = \text{gas constant},
\]
\[
T = \text{temperature (absolute)},
\]
\[
a_{\text{BiA}} = \text{activity of Bi}^{3+} \text{ at the anode interface},
\]
\[
a_{\text{Bi sat}} = \text{activity of Bi}^{3+} \text{ in salt saturated with BiF}_3.
\]

Replacement of the activity, a, with the product of mole fraction and activity coefficient, \( \gamma C \), in Eq. (24) yields:

\[
\Delta \phi_A = E_{\text{Bi}} + \frac{RT}{\nu_{\text{Bi}} F} \ln \frac{\gamma_{\text{BiA}} C_{\text{BiA}}}{\gamma_{\text{Bi sat}} C_{\text{Bi sat}}}
\]

where

\[
\gamma_{\text{BiA}} = \text{activity coefficient of Bi}^{3+} \text{ at the anode interface},
\]
\[
\gamma_{\text{Bi sat}} = \text{activity coefficient of Bi}^{3+} \text{ in salt saturated with BiF}_3,
\]
\[
C_{\text{BiA}} = \text{mole fraction of Bi}^{3+} \text{ at the anode interface},
\]
\[
C_{\text{Bi sat}} = \text{solubility of BiF}_3 \text{ in salt, mole fraction}.
\]

If we assume that the activity coefficients are constant and note that the solubility of BiF_3 in salt is a constant, we can rearrange this equation as follows:

\[
\Delta \phi_A = E_{\text{Bi}} + \frac{RT}{\nu_{\text{Bi}} F} \ln \frac{\gamma_{\text{BiA}}}{\gamma_{\text{Bi sat}}} \frac{C_{\text{BiA}}}{C_{\text{Bi sat}}} + \frac{RT}{\nu_{\text{Bi}} F} \ln C_{\text{BiA}}.
\]

Combining the first two terms on the right-hand side yields:

\[
\Delta \phi_A = E_{\text{Bi}}'' + \frac{RT}{\nu_{\text{Bi}} F} \ln C_{\text{BiA}},
\]
\[
\tag{25}
\]

---

## Page 69

where
\[
E_{\text{Bi}}'' = \text{constant defined above.}
\]

If BiF$_3$ is not ionized, there will be a net flux of fluoride ions at the anode salt film and the concentration of fluoride ions at the anode surface will be dependent on current density and anode film thickness. In this case, the decrease in potential across the anode can be written approximately as:

\[
\Delta \phi_A = E_{\text{Bi}}'' + \frac{RT}{v_{\text{BiF}}} \ln \frac{C_{\text{BiA}}}{C_{\text{FA}} n},
\]

where $C_{\text{FA}}$ is the fluoride concentration at the anode surface and n is the number of fluorine atoms in the complex.

Anode Salt Film. - If bismuth fluoride is ionized, the only ion transferring across the anode salt film is Bi$^{3+}$. This transfer results from both concentration and potential gradients, as described by the Nernst-Planck equation:

\[
J_k = -D_k \frac{\Delta C_k}{\Delta t} + \frac{v_k C_k F}{RT} \nabla \phi,
\]

where
\[
J_k = \text{flux of ion k across anode salt film,}
\]
\[
D_k = \text{diffusivity of ion k in salt film,}
\]
\[
C_k = \text{concentration of ion k in salt film,}
\]
\[
v_k = \text{valence of ion k in salt film,}
\]
\[
\nabla \phi = \text{gradient of potential in salt film.}
\]

In determining the flux of a given component, one must actually solve simultaneously the set of equations consisting of expressions of the

---

## Page 70

form of Eq. (27) for all ionized species in the salt along with the following relation, which states that at any point in the film the net electric charge is negligible:

\[
\sum \nu_k C_k = 0.
\] (28)

If bismuth fluoride is ionized, the flux of only one species, Bi^{3+}, is nonzero.

Thus,

\[
J_{\text{Bi}} = I / \nu_{\text{Bi}},
\]

where
\[
J_{\text{Bi}} = \text{flux of Bi}^{3+} \text{ across anode salt film},
\]
\[
I = \text{current density in salt film},
\]
\[
\nu_{\text{Bi}} = \text{valence of Bi in salt} (= 3).
\]

If bismuth fluoride is not ionized, the current across the anode salt film is carried by fluoride ions. Thus,

\[
J_F = I,
\]

where
\[
J_F = \text{flux of F}^- \text{ across salt film},
\]
\[
I = \text{current density in salt film, equivalents per unit time per unit area}.
\]

Also, for this case, Eqs. (27) and (28) must be solved simultaneously. However, bismuth fluoride can be treated separately since it is an uncharged component at low concentration. Thus,

\[
J_{\text{Bi}} = I / \nu_{\text{Bi}} = D_{\text{Bi}} \frac{C_{\text{BiA}} - C_{\text{BiB}}}{\zeta_{AF}},
\] (29)

---

## Page 71

where

\[
J_{\text{Bi}} = \text{flux of BiF}_3 \text{ across anode salt film},
\]
\[
I = \text{current density in salt film},
\]
\[
D_{\text{Bi}} = \text{diffusivity of BiF}_3 \text{ in salt film},
\]
\[
C_{\text{BiA}} = \text{concentration of BiF}_3 \text{ in salt at anode interface, mole fraction},
\]
\[
C_{\text{BiB}} = \text{concentration of BiF}_3 \text{ in bulk salt, mole fraction},
\]
\[
r_{\text{AF}} = \text{thickness of anode salt film}.
\]

**Bulk Salt.** — All concentrations within the bulk salt are assumed to be uniform; however, a decrease in a potential will occur. This decrease is assumed to be simply

\[
\Delta \phi_S = I L / R,
\]

where

\[
\Delta \phi_S = \text{decrease in potential across bulk salt},
\]
\[
I = \text{current density in bulk salt},
\]
\[
L = \text{distance between electrodes},
\]
\[
R = \text{resistivity of bulk salt}.
\]

**Cathode Salt Film.** — Transport across the cathode salt film is much like transport across the anode film, except that the current is carried by all reducible ions. If bismuth fluoride is partially ionized, or if thorium and beryllium are complexed, there will be a flux of fluoride ions from the cathode surface as well as a flux of reducible ions toward the cathode. The flux of each ion is defined by Eq. (27). These transport equations must be solved simultaneously with the condition of electrical neutrality [Eq. (28)] and an equation expressing overall conservation of charge,

\[
\sum \nu_k J_k = I,
\]

where

\[
\nu_k = \text{valence of ion k},
\]
\[
J_k = \text{flux of ion k}.
\]

---

## Page 72

Furthermore, conservation of each component requires that each \( J_k \) be constant at all points within the film.

If bismuth fluoride is not ionized, its transport can be described by the relation

\[
J_{Bi} = D_{Bi} \frac{C_{BiB} - C_{BiC}}{\delta_{CF}},
\]

where
\[
J_{Bi} = \text{flux of BiF}_3 \text{ in cathode salt film,}
\]
\[
D_{Bi} = \text{diffusivity of BiF}_3 \text{ in cathode salt film,}
\]
\[
C_{BiB} = \text{concentration of BiF}_3 \text{ in bulk salt,}
\]
\[
C_{BiC} = \text{concentration of BiF}_3 \text{ in salt at cathode interface,}
\]
\[
\delta_{CF} = \text{thickness of cathode salt film.}
\]

If one assumes that the concentration of BiF\(_3\) in the salt at the cathode interface is negligible, the above relation becomes

\[
J_{Bi} = D_{Bi} \frac{C_{BiB}}{\delta_{CF}}.
\]

In most cases, beryllium can be treated as if it were not reduced at the cathode. When the potential drop across the cathode becomes sufficiently large, beryllium will be reduced; however, it will not go into solution in the bismuth. Since this is probably an undesirable situation, beryllium is treated as if it is not reduced. When the decrease in potential at the cathode surface is calculated, one must note whether beryllium would be reduced since we are interested in cell operation without beryllium reduction.

_Cathode Surface._ — A decrease in potential sufficient to reduce lithium and thorium into bismuth will occur at the cathode surface. If the decrease in potential at the cathode is sufficiently large, beryllium

---

## Page 73

will also be reduced to pure metal. The decrease in potential will be a function of the lithium and thorium concentrations on both sides of the salt-metal interface, \( C_{ksi} \) and \( C_{kMi} \). If equilibrium exists at the cathode surface, the decrease in potential will be given by the relation

\[
\Delta \phi_C = \frac{RT}{v_k F} \ln \frac{C_{kMi}}{C_{ksi}} + E_k,
\]

where
\[
\Delta \phi_C = \text{decrease in potential at the cathode surface,}
\]
\[
v_k = \text{valence of ion k,}
\]
\[
C_{kMi} = \text{concentration of component k in the metal at the cathode surface,}
\]
\[
C_{ksi} = \text{concentration of ion k in the salt at the cathode surface,}
\]
\[
E_k = \text{reduction potential for ion k required to transport component k between salt and metal phases having the same concentration of component k.}
\]

This equation, similar to Eq. (25), must be applied to both lithium and thorium if both materials are reduced.

Cathode Metal Film. — A decrease in the concentration of all reducible components occurs across the metal film in the cathode. The diffusion of lithium and thorium across the film is described by the relation

\[
J_k = D_{kM} \frac{C_{kMi} - C_{kM}}{\delta_{CM}}
\]
\[
\approx D_{kM} \frac{C_{kMi}}{\delta_{CM}},
\]

---

## Page 74

where
\[
J_k = \text{flux of component } k \text{ in cathode metal film},
\]
\[
D_{kM} = \text{diffusivity of component } k \text{ in cathode metal film},
\]
\[
C_{kMi} = \text{concentration of component } k \text{ in metal at cathode surface},
\]
\[
C_{kM} = \text{concentration of component } k \text{ in bulk metal in cathode},
\]
\[
\delta_{CM} = \text{thickness of cathode metal film}.
\]

For the present case, we will assume that the concentrations of both lithium and thorium in the bulk metal are negligible. Then the above relation becomes

\[
J_k = D_{kM} \frac{C_{kMi}}{\delta_{CM}}.
\]

(35)

7.2 Assumptions and Simplifications

The model (as stated above) involves the following simplifications:

1. The geometry of the model is less complicated than that of a real system.

2. A rather simple stagnant film theory is used. Actually, flow near the interface causes the "fictive" stagnant film thickness to be a function of the diffusion coefficient or Schmidt number.

3. The activity coefficients in both metal and salt are assumed to be constant. This assumption is most important when the decreases in potential drops across the salt-metal interfaces are calculated.

4. Each important metal is assumed to form only one ion.

5. Changes in potential across interfaces are approximated from equilibrium conditions.

---

## Page 75

These simplifications, as well as many of those listed below, are probably not important when we remember that many of the constants in the model (especially diffusion coefficients) are not known and, therefore, have been estimated. We believe that the model will qualitatively describe the cell behavior and that the particular values assumed for the constants will not affect the general behavior of the system.

In determining the solution to the set of equations developed earlier, several constraints must be taken into account. First, the flux of each component in the various regions and across the boundaries of the regions must be constant. Also, the change in concentration across boundaries must have prescribed values; hence, a trial-and-error approach must be used. Thorium saturation in the metal cathode at the salt-metal interface must be checked. As with beryllium reduction, this will not affect the nature of the calculations, although it does place a limit on the operating conditions if the production of thorium metal is to be avoided.

To make the calculations practical, several additional simplifications will be made to provide models with varying degrees of complexity. In general, we will look at the simplest models first. Then, after comparisons are made with experimental data, the more elaborate models can be developed if required.

7.3 Cathode Current Efficiencies and Maximum Current Densities with LiF-BeF$_2$-BiF$_3$ Mixtures

The cathode region of an electrolytic cell containing a mixture of LiF-BeF$_2$-BiF$_3$ was the first specific region studied. The compositions chosen for the bulk salt were approximately those expected in the electrolytic cell for the rare-earth removal system. Most of the important transport parameters for the system, such as diffusion coefficients and the effective film (boundary layer) thickness, were not known. Nevertheless, some important behavioral aspects of the system can be predicted by using estimates for these parameters.

---

## Page 76

The values for the current efficiency and the maximum allowable cathode current density are of greatest interest. The purpose of the cathode portion of this cell is to reduce lithium into the bismuth metal. Thus, any bismuth fluoride that is reduced at the cathode decreases the current efficiency based on LiF reduction. A maximum allowable current density at the cathode is imposed if one does not allow BeF$_2$ to be reduced. Beryllium metal is insoluble in bismuth, and the introduction of this third phase is considered undesirable. Reduction of beryllium will not occur at low current densities and low bismuth reductant loadings.

A BiF$_3$-LiF-BeF$_2$ salt composition of 20.8-62.5-16.7 mole % was chosen as typical for the rare-earth cell. The diffusion coefficients for lithium and bismuth in the salt were assumed to be 10$^{-5}$ cm$^2$/sec and 10$^{-6}$ cm$^2$/sec, respectively. These values were estimated from measurements made with chloride salts. The molar volume of bismuth fluoride was assumed to be 0.04 liter/g-mole.

The bismuth species which will be present in the salt are not known. Two species were considered: Bi$^{3+}$ and BiF$_5^{2-}$. Equations (20), (21), and (25) were integrated numerically for the four ions involved (Li$^+$, BeF$_4^{2-}$, F$^-$, and either Bi$^{3+}$ or BiF$_5^{2-}$). Calculated current densities were lower when Bi$^{3+}$ rather than BiF$_5^{2-}$ was assumed to be the bismuth species because the electric potential gradient across the cathode salt film hinders the transport of negative ions and enhances the transport of positive ions. The predicted current efficiencies with Bi$^{3+}$ are shown in Fig. 28 for salt and metal film thicknesses of 0.05 cm (stagnant) each. With current densities of 0.1 amp/cm$^2$ or greater, the current efficiency is predicted to be approximately 50% or greater and would become 90% at 0.5 amp/cm$^2$.

The conditions leading to the reduction of BeF$_2$ were also estimated; they are illustrated in Fig. 28. The point at 0.65 amp/cm$^2$ indicates the current density and current efficiency at which the salt at the cathode

---

## Page 77

ORNL - DWG 69-12633

CURRENT EFFICIENCY (%)

\( D_{Li} = 10^{-5} \) cm\(^2\)/sec
\( D_{Bi} = 10^{-6} \) cm\(^2\)/sec
\( v_{Bi} = 0.04 \) liter/mole
\( \delta = 0.05 \) cm

20.8 mole % BiF\(_3\)
62.5 mole % LiF
16.7 mole % BeF\(_2\)

CURRENT DENSITY (amp/cm\(^2\))

Fig. 28. Calculated Current Efficiency with an LiF-BeF\(_2\)-BiF\(_3\) Salt.

---

## Page 78

interface becomes (under the simplifications of these calculations) pure BeF\(_2\). Beryllium will certainly be reduced with current densities higher than this. The point at 0.16 amp/cm\(^2\) represents the current density at which the reduction of beryllium is more likely to begin; this value was estimated by assuming that the salt and metal are in equilibrium at the cathode interface and that the diffusion coefficients and boundary-layer thicknesses are the same in the metal and the salt phases.

Experimental measurements with static electrolytic cells have indicated that considerably higher current densities (5 amp/cm\(^2\)) can be achieved without reduction of beryllium. Some solid material has been observed in the static cells, but this is not believed to have resulted from reduction of beryllium. However, one should keep the limitations of these calculations in mind. Although all of the assumed parameters will affect the results, the most important (and probably the most uncertain) parameter is the film thickness since this value determines the horizontal scale on Fig. 28. Thus, if a smaller film thickness is assumed, a higher allowable current density will be estimated. The general shape of the curve in Fig. 28 is probably more reliable than particular numerical values, especially estimates of current densities. At present, no experimental data on current efficiency are available. When data on current efficiency become available, Fig. 28 may be used to determine how efficiency will vary with current density and when reduction of beryllium is likely to occur.

8. AXIAL MIXING IN PACKED COLUMNS WITH HIGH-DENSITY FLUIDS

J. S. Watson    L. E. McNeese

Axial diffusion may be important in determining the performance of reductive extraction contactors in flowsheets proposed for processing a molten-salt breeder reactor (MSBR). This is especially important in the proposed rare-earth removal system, in which high metal-to-salt vol...

---

## Page 79

umetric flow ratios are required. It is likely that packed-column contactors will be used and that salt will be the continuous phase. Under these conditions, the salt will flow through the column with a low velocity, and axial mixing is likely to severely decrease the performance of the column. Data on axial dispersion are needed in order to estimate the importance of this effect.

Relatively few data on axial dispersion coefficients are available; no data are available for high-density, non-wetting fluids. To supply the needed information, a study of axial diffusion coefficients has been initiated using mercury and water to simulate bismuth and salt.

8.1 Mathematical Model

A steady-state technique was used for the axial diffusivity measurements; its theoretical development is as follows. Consider a column of constant cross section in which a fluid moves with constant superficial velocity, \( v \). If a tracer material is introduced near the column exit, the tracer will tend to diffuse upstream, and a concentration profile will be established. At steady state, the flux of the tracer due to axial diffusion is equal to the convective flux; that is,

\[
-E \frac{dC}{dZ} = vC,
\]

where
\[
E = \text{axial diffusivity},
\]
\[
C = \text{tracer concentration at position } Z,
\]
\[
v = \text{superficial fluid velocity},
\]
\[
Z = \text{position along the column}.
\]

---

## Page 80

Integration of this relation, assuming that the concentration of tracer at point \( Z_1 \) is \( C_1 \), yields the relation

\[
\ln \frac{C}{C_1} = - \frac{\nu}{E} (Z - Z_1),
\]

which indicates that a semilogarithmic plot of \( C/C_1 \) vs \( Z \) should yield a straight line of slope \( -\nu/E \).

8.2 Experimental Equipment

The experimental equipment for the study is shown schematically in Fig. 29. While the packed column is operating with mercury and water in countercurrent flow, a tracer solution of cupric nitrate is introduced near the top of the column at a constant rate. The steady-state concentration profile of tracer is then measured photometrically at several points upstream (i.e., down the column) in the aqueous phase. At each measuring point, a small stream of water (approximately 1 ml/min) is removed from the column by a small centrifugal pump and circulated through a photocell and returned to the column. Only three sample loops are shown in Fig. 29; however, as many as ten loops have been used in the actual system.

A photograph of a photocell is in Fig. 30. The cells are made of Lucite. Light from a small incandescent lamp (shown on the left) passes through the cell to a Clairex Model CL707L photoresistor (shown on the right). No filters are used to restrict the spectrum of light passing through the cell or into the photoresistor; however, the sensitivity of the photoresistors reaches a maximum at a satisfactory wavelength for cupric nitrate.

A typical circulation pump is shown in Fig. 31. This pump is also made of Lucite; however, the inlet and outlet parts are made of stainless

---

## Page 81

ORNL DWG 69-10321

WATER OUT
Hg IN
TRACER IN
PUMP
PHOTOCELL
PUMP
PHOTOCELL
PUMP
PHOTOCELL
WATER IN
Hg OUT

Fig. 29. Schematic of Axial Diffusion Column.

---

## Page 82

Fig. 30. Photocell Used in Measurements of Axial Dispersion in Packed Columns.

---

## Page 83

Fig. 31. Circulation Pump Used for Measurements of Axial Dispersion in Packed Columns.

---

## Page 84

steel for extra strength. The impeller is a Teflon-coated magnetic stirrer driven by a rotating magnet located outside the pump.

The assembled column is shown in Fig. 32. The circulation pumps are mounted on the rack shown on the right. The driving magnets are rotated by a single motor. The column, made of Lucite, has an inside diameter of 2 in. and a height of 4 ft.

8.3 Results

Typical data from the system are shown in Fig. 33, where the logarithm of the tracer concentration is plotted as a function of distance down the column (Z) from the tracer inlet. The resulting curve, obtained by using 3/8-in. Raschig rings, a mercury flow rate of 29.1 ft/hr (superficial velocity), and a water flow rate of 9.1 ft/hr, is essentially linear. This indicates that the axial diffusion is independent of the distance down the column and suggests that the extent of mercury dispersion has reached a steady-state condition in this section of the column. The dispersion coefficient measured in this experiment was 3.4 cm\(^2\)/sec. No significant variation in this coefficient was detected when several other mercury and water flow rates were used; the average value was approximately 3.6 cm\(^2\)/sec. However, these flow rates did not include rates close to flooding, where changes in flow patterns are known to occur.

9. REMOVAL OF HEAT FROM PACKED-COLUMN CONTACTORS USED FOR ISOLATING PROTACTINIUM

J. S. Watson    L. E. McNeese

Packed-column contactors are being considered for use in reductive extraction processing systems. Heat transfer and temperature distribution within these columns are important since significant quantities of

---

## Page 85

Fig. 32. Experimental Equipment Used for Study of Axial Dispersion in Packed Columns.

---

## Page 86

ORNL DWG 69-10320

29.1 ft/hr MERCURY
9.1 ft/hr WATER
E = 3.4 \(\frac{\text{cm}^2}{\text{sec}}\)

![Axial Diffusion Measurements](./images/axial_diffusion_measurements.png)

Fig. 33. Axial Diffusion Measurements Made with 3/8-in. Raschig Rings.

---

## Page 87

heat will be generated as a result of radioactive decay. In the remainder of this section, estimates are made of temperatures in columns used for isolating protactinium under various operating conditions.

The generation of heat in the protactinium isolation system results primarily from the decay of \(^{233}\)Pa, although significant quantities of heat are produced by the decay of fission products. Under normal operating conditions, the concentration of protactinium in the salt reaches a maximum value midway up the column; at this point, the heat resulting from the decay of both fission products and protactinium is generated at the rate of about 37 kw per cubic foot of salt. As the salt flows through the column, the rate at which heat is generated from the decay of fission products in the salt decreases from an inlet value of 16 kw per cubic foot of salt to an exit value of about 4 kw per cubic foot of salt. A significant quantity of salt having a high protactinium concentration will be held up in the protactinium decay tank; the total generation rate in this salt is about 29 kw per cubic foot of salt.

The most difficult heat-transfer situation likely to be encountered is believed to be represented by conditions in which the extraction column contains salt having a heat generation rate equal to that in the decay tank (29 kw/ft\(^3\)). Two simplified heat-transfer situations related to this condition were examined. In the first, it was assumed that no heat was removed through the walls of the column, and the resulting exit salt and metal temperatures were calculated. In the second case, it was assumed that all of the heat was removed through the walls of the column, and the difference between the temperature of the column wall and the temperature of the center line of the column was calculated.

9.1 Maximum Column Temperatures, Assuming Only Convection of Heat

The rate at which salt flows through the column will be \(7.1 \times 10^5\) g-moles/day, or 525 g/sec. The heat capacity of salt is 0.33 cal g\(^{-1}\) \(^\circ\)C\(^{-1}\).10 The metal flow rate is \(1.4 \times 10^6\) g-moles/day, or \(3.39 \times 10^3\)

---

## Page 88

g/sec. The heat capacity of liquid bismuth is 0.035 cal g\(^{-1}\) °C\(^{-1}\). It will be assumed that the extraction column is 8 in. in diameter and 20 ft long. If packed with Raschig rings, it would have a void fraction of approximately 0.75 and the total heat generation rate would be 3.08 x 10\(^4\) cal/sec. If there is no heat loss through the wall and if the salt and metal streams enter the column at the same temperature, the temperature increase during their passage through the columns will be 106°C. If metal alone was flowing through the column, the increase in temperature would amount to 260°C; if salt alone was flowing through the column, the increase would be 178°C.

9.2 Maximum Column Temperatures, Assuming Only Heat Removal Through the Column Wall

Heat can be transferred radially in the column, and hence through the column wall, by the combined effects of conduction and convection. No data were found on effective thermal conductivities in packed beds during two-phase countercurrent flow. In the absence of such data, effective thermal conductivities in packed beds with single-phase flow were used. We feel that this approach probably gives a conservative estimate of the conductivity, that is, a value lower than would actually be observed. Data of Bernard and Wilhelm\(^{11}\) were considered most relevant because these authors studied mass transfer (diffusion) through packed beds, a situation in which no credit could be taken for conduction through the packing. Most data related to conduction through packed beds were obtained by using gases for the fluids; in such cases, the conductivity of the packing may be important. Bernard and Wilhelm reported that

\[
N_{Pe} = D_p U/E \approx 10,
\]

(38)

---

## Page 89

where

\[
N_{Pe} = \text{Peclet number},
\]
\[
D_p = \text{packing diameter},
\]
\[
U = \text{superficial fluid velocity},
\]
\[
E = \text{effective diffusion coefficient (of heat or mass)}.
\]

With 3/8-in. packing and a salt velocity of 62.7 ft/hr, the effective diffusivity given by this relation is 0.20 ft\(^2\)/hr, which yields an effective thermal conductivity value of 7.75 Btu hr\(^{-1}\) ft\(^{-1}\) °F\(^{-1}\). The difference between the temperature of the wall and that of the center line of a cylinder of infinite length having a volumetric heat source of uniform strength is:

\[
T_c - T_{wall} = \frac{\sigma d^2}{16\ k_e}
\]

where
\[
\sigma = \text{volumetric heat generation rate},
\]
\[
d = \text{diameter of the cylinder},
\]
\[
k_e = \text{effective conductivity of the cylinder}.
\]

The calculated difference between the center-line and the wall temperatures is 147°C.

9.3 Conclusion

Since heat will be removed from the column by conduction through the wall, as well as by the materials flowing through the column, the maximum temperature rise in the columns should be less than 150°C if salt from the decay tank fills the reductive extraction column. However, in order to hold the temperature increases to this value, it will be necessary to maintain at least the normal metal flow rate. Actually, the increase in temperature will be tolerable if the normal flow rate of either one of the phases is maintained.

---

## Page 90

10. MSRE DISTILLATION EXPERIMENT

J. R. Hightower, Jr.    L. E. McNeese

Equipment for the MSRE Distillation Experiment and its installation at the MSRE site have been described earlier.9 This section summarizes operation of the equipment, describes the data obtained, and presents the results of some of the performance calculations.

10.1 Summary of Distillation Operation

The experiment to demonstrate the high-temperature, low-pressure distillation of irradiated MSRE fuel carrier salt has been successfully completed. Although the quantity of salt processed was only 12 liters (instead of the anticipated 48 liters), all objectives of the experiment were met in an uneventful 31-hr operation.

On May 1, 1969, we attempted to transfer 48 liters of irradiated MSRE fuel salt (containing no uranium) from the fuel storage tank (FST) to the still feed tank. The transfer was initiated by evacuating the feed tank, which contained about 2 liters of unirradiated salt, to about 1.5 psia. After 12 liters of salt had been transferred from FST, the pressure in the feed tank rose quickly (over a period of 2 min) from about 4 psig to atmospheric pressure, which indicated that gas was flowing from the FST to the feed tank. Although the bubbler in the FST indicated that more salt was present, we made only one additional attempt to transfer salt because of the potential danger of removing the salt from the freeze valve between the two vessels. After it was established that a tight seal could be made in the freeze valve, we decided to proceed with the experiment using the salt already transferred.

At the start of the distillation, 7 liters of salt was transferred from the feed tank to the still pot. The still pot was heated to 900°C, and distillation was initiated by slowly decreasing the condenser pressure

---

## Page 91

to 0.2 mm Hg. The remaining salt in the feed tank was fed to the still pot with the control system maintaining a near-constant salt level in the still pot. During this part of the run, the still-pot temperature was slowly increased since the concentrations of volatile BeF\(_2\) and ZrF\(_4\) were still fairly high; also, it appeared that the capacity of the condenser would be exceeded since the temperature at the end of the condenser was becoming abnormally high. We reduced the distillation rate to a point where the condenser temperature remained at a constant and acceptable level (about 700°C) by increasing the pressure of the condenser to 0.8 mm Hg.

When the remaining salt in the feed tank (7 liters) had been distilled, salt in the feed line to the still pot was frozen; then 4 of the 7 liters of salt in the still pot was distilled by batch distillation. The still-pot temperature during this part of the run was 980°C; the condenser pressure was about 0.1 mm Hg.

During the first part of the experiment, the average distillation rate was 0.71 liter/hr; during the last part, it was about 0.30 liter/hr. Eleven condensate samples were taken at approximately 90-min intervals during the run. When these samples were removed at the end of the experiment, the radiation readings ranged from 4 r/hr at contact for the first sample to 500 mr/hr at contact for the last sample. The predominant activity in all samples was \(^{137}\)Cs.

10.2 Summary of Available Experimental Data

The following quantities were measured during this experiment: the concentration of each component in the feed salt to the still and in the condensate (several times), the volume of liquid fed to the still pot, and the volume of liquid collected in the receiver. All concentrations were calculated as of May 7, 1969. The volumes of salt in the feed tank, still pot, and condensate receiver were determined by measuring the weight of

---

## Page 92

liquid over the end of a bubbler, dividing by a salt density of 2.2 g/cm\(^3\) to obtain the depth of liquid, and multiplying this value by the cross-sectional area of the particular vessel to obtain the volume. We assumed that the mass density of the liquid was independent of composition and that the volume of liquid in the still pot could be calculated by subtracting the volume of condensate collected from the total volume of salt fed to the still from the feed tank. Assuming molar volumes can be added (which is a fairly good assumption for fluoride salts), we calculated densities for liquids in the concentration range seen in this experiment and found only a 5% variation in mass density; hence, our assumption of constant density is acceptable. Table 3 summarizes the data collected during the distillation. Complete analyses for all fission products have not been received; thus analyses are given only for \(^{144}\)Ce and \(^{95}\)Zr.

10.3 Material Balance Calculations

One of the most concise ways to express the separation performance of the distillation equipment is to convert the condensate analyses to effective relative volatilities with respect to LiF. The effective relative volatility of component i with respect to LiF is defined as

\[
\alpha_{i-\mathrm{LiF}} = \frac{y_i / x_i}{y_{\mathrm{LiF}} / x_{\mathrm{LiF}}}
\]

where
\[
\begin{align*}
y &= \text{mole fraction in the condensate}, \\
x &= \text{mole fraction in the still pot}.
\end{align*}
\]

Although the composition of each component in the still pot was not measured directly during the run, the data allow the composition of the still

---

## Page 93

Table 3. Summary of Data from Distillation Experiment

<table>
  <tr>
    <th rowspan="2"> </th>
    <th colspan="2">Volume of Salt Fed from Feed Tank (liters)</th>
    <th colspan="2">Volume of Condensate Collected (liters)</th>
    <th colspan="5">Condensate Analyses (mole fraction)</th>
  </tr>
  <tr>
    <th> </th>
    <th> </th>
    <th> </th>
    <th> </th>
    <th>LiF</th>
    <th>BeF<sub>2</sub></th>
    <th>ZrF<sub>4</sub></th>
    <th><sup>95</sup>Zr</th>
    <th><sup>144</sup>Ce</th>
  </tr>
  <tr>
    <td>Start of run</td>
    <td>7.75</td>
    <td>0</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
    <td>2.03 x 10<sup>-8</sup></td>
    <td>≤ 1.80 x 10<sup>-8</sup></td>
  </tr>
  <tr>
    <td>FDE-1</td>
    <td>7.9</td>
    <td>0.42</td>
    <td>0.284</td>
    <td>0.629</td>
    <td>0.0873</td>
    <td>2.07 x 10<sup>-8</sup></td>
    <td>2.03 x 10<sup>-8</sup></td>
    <td>2.03 x 10<sup>-8</sup></td>
  </tr>
  <tr>
    <td>FDE-2</td>
    <td>10.0</td>
    <td>1.93</td>
    <td>0.385</td>
    <td>0.539</td>
    <td>0.0756</td>
    <td>1.31 x 10<sup>-8</sup></td>
    <td>1.14 x 10<sup>-8</sup></td>
    <td>2.49 x 10<sup>-8</sup></td>
  </tr>
  <tr>
    <td>FDE-3</td>
    <td>11.2</td>
    <td>2.96</td>
    <td>0.439</td>
    <td>0.512</td>
    <td>0.0489</td>
    <td>1.36 x 10<sup>-8</sup></td>
    <td>2.49 x 10<sup>-8</sup></td>
    <td>--</td>
  </tr>
  <tr>
    <td>FDE-4</td>
    <td>12.6</td>
    <td>3.81</td>
    <td>0.466</td>
    <td>0.484</td>
    <td>0.0494</td>
    <td>1.35 x 10<sup>-8</sup></td>
    <td>--</td>
    <td>1.25 x 10<sup>-8</sup></td>
  </tr>
  <tr>
    <td>FDE-5</td>
    <td>13.4</td>
    <td>4.35</td>
    <td>0.489</td>
    <td>0.463</td>
    <td>0.0479</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>FDE-6</td>
    <td>13.6</td>
    <td>4.95</td>
    <td>0.455</td>
    <td>0.494</td>
    <td>0.0515</td>
    <td>1.43 x 10<sup>-8</sup></td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>Start of batch distillation</td>
    <td>13.8</td>
    <td>5.07</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>FDE-7</td>
    <td>13.8</td>
    <td>5.80</td>
    <td>0.497</td>
    <td>0.452</td>
    <td>0.0509</td>
    <td>1.35 x 10<sup>-8</sup></td>
    <td>9.21 x 10<sup>-9</sup></td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>FDE-8</td>
    <td>13.8</td>
    <td>6.34</td>
    <td>0.546</td>
    <td>0.407</td>
    <td>0.0466</td>
    <td>1.33 x 10<sup>-8</sup></td>
    <td>1.41 x 10<sup>-8</sup></td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>FDE-9</td>
    <td>13.8</td>
    <td>6.89</td>
    <td>0.599</td>
    <td>0.361</td>
    <td>0.0405</td>
    <td>1.09 x 10<sup>-8</sup></td>
    <td>2.32 x 10<sup>-8</sup></td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>FDE-10</td>
    <td>13.8</td>
    <td>7.49</td>
    <td>0.740</td>
    <td>0.224</td>
    <td>0.0357</td>
    <td>9.83 x 10<sup>-9</sup></td>
    <td>1.79 x 10<sup>-8</sup></td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>FDE-11</td>
    <td>13.8</td>
    <td>7.85</td>
    <td>0.741</td>
    <td>0.224</td>
    <td>0.0344</td>
    <td>9.47 x 10<sup>-9</sup></td>
    <td>2.51 x 10<sup>-8</sup></td>
    <td>--</td>
    <td>--</td>
  </tr>
  <tr>
    <td>Feed composition</td>
    <td>--</td>
    <td>--</td>
    <td>0.663</td>
    <td>0.273</td>
    <td>0.0637</td>
    <td>1.24 x 10<sup>-8</sup></td>
    <td>1.16 x 10<sup>-6</sup></td>
    <td>--</td>
    <td>--</td>
  </tr>
</table>

---

## Page 94

pot to be estimated from a material balance for each component. In the remainder of this section, we derive the material balance equations and outline the calculational procedure.

For the semicontinuous mode of operation, a differential mole balance for component i gives:

\[
f_i dI - y_i dO = dM_i,
\]

where

I = total moles fed to the still pot,
O = total moles removed from the still pot,
\( M_i \) = moles of component i in the still pot,
\( f_i \) = mole fraction of component i in the feed,
\( y_i \) = mole fraction of component i in the condensate.

Since volume was the measured quantity, we can make the following substitutions:

\[
dI = \frac{dV_{in}}{N} \sum_{j=1}^n f_j v_j,
\]

\[
dO = \frac{dV_{out}}{N} \sum_{j=1}^n y_j v_j
\]

where

\( V_{in} \) = volume of salt fed to the still pot, liters,
\( V_{out} \) = volume of condensate collected, liters,
\( v_j \) = molar volume* of component j, liters/mole.

*Assumed to be independent of liquid concentration.

---

## Page 95

When we substitute the quantities in Eq. (42) into Eq. (41), we obtain

\[
\frac{f_i}{N} \sum_{j=1}^N \frac{f_j v_j}{y_j} \, dV_{in} - \frac{y_i}{N} \sum_{j=1}^N \frac{y_j v_j}{f_j} \, dV_{out} = dM_i.
\] (43)

Integration of Eq. (43) yields

\[
\frac{f_i}{N} \sum_{j=1}^N \frac{f_j v_j}{y_j} \, V_{in} - \frac{y_i}{N} \sum_{j=1}^N \frac{y_j v_j}{f_j} \, V_{out} = M_i,
\] (44)

where the conditions \( V_{in} = V_{out} = M_i = 0 \) at the start of the experiment were used. The composition in the still pot can be determined by solving for \( M_i \) for each component. This equation is valid up to the point where \( V_{out} = 5.07 \) liters (the end of the semicontinuous distillation).

During the batch distillation, if \( M_i \) moles of component i are present in the still pot and \( dM_i \) moles of component i are vaporized, the mole fraction of component i in the vapor is given by

\[
y_i = \frac{dM_i}{N} \sum_{k=1}^N \frac{dM_k}{M_i};
\] (45)

similarly, for component j (\( i \neq j \)),

\[
y_j = \frac{dM_j}{N} \sum_{k=1}^N \frac{dM_k}{M_j}.
\] (46)

---

## Page 96

From Eqs. (45) and (46), we obtain the expression

\[
\frac{dM_i}{y_i} = \frac{dM_j}{y_j},
\]

or

\[
dM_i = \frac{y_j}{y_j} dM_j.
\]

Assuming that the molar volumes \( v_i \) are independent of composition (as we did before), we multiply both sides of Eq. (48) by \( v_i \) and sum both sides over all \( i \) to obtain the following equation:

\[
\sum_{i=1}^N v_i dM_i = dV_{\text{still}} = \sum_{i=1}^N (y_i v_i) \frac{dM_j}{y_j},
\]

where \( V_{\text{still}} \) = volume of salt in the still pot, liters.

Solving Eq. (49) for \( dM_j \) yields:

\[
dM_j = \frac{y_j}{\sum_{i=1}^N y_i v_i} dV_{\text{still}}.
\]

Integrating Eq. (50) yields:

\[
M_j = M_{j0} + \int_{V_o}^{V_{\text{still}}} \frac{y_j}{\sum_{i=1}^N y_i v_i} dV_{\text{still}}'
\]

---

## Page 97

where

\[
M_{jo} = \text{moles of component } j \text{ present in the still pot at the start of the batch distillation},
\]
\[
V_o = \text{volume of salt in still pot at start of batch distillation}.
\]

The quantity \( M_{jo} \) in Eq. (51) is calculated by evaluating Eq. (44) using the values of \( V_{in} \) and \( V_{out} \) corresponding to the end of the semicontinuous distillation. As previously, the composition of the still pot is determined by evaluating Eq. (51) for each component present.

The integrals in Eqs. (44) and (51) were evaluated by plotting \( y_i / \sum_{j=1}^N y_j v_j \) vs the volume of condensate collected in the receiver during the semicontinuous distillation and \( y_i / \sum_{j=1}^N y_j v_j \) vs the still-pot volume (calculated as explained in the previous section) during the batch distillation. The evaluation was made by fitting the data to simple empirical functions of the appropriate values and then integrating these equations. For any component, a fairly wide range of equation parameters fit the scattered data equally well; however, the values of the integrals were not significantly sensitive to these variations in the parameters. The sums \( \sum_{i=1}^N y_i v_i \) and \( \sum_{i=1}^N f_i v_i \) were adequately represented by considering only the major salt components LiF, BeF\(_2\), and ZrF\(_4\) since the mole fractions of the fission products were negligible as compared with the mole fractions of these components.

Using Eqs. (44) and (51), we calculated the number of moles of each component present in the still pot at the time each condensate sample was taken. The mole fraction of each component in the still pot at that time was calculated using the following equation:

\[
x_i = \frac{M_i}{\sum_{j=1}^N M_j} .
\]

---

## Page 98

The calculated \( x_i \) values are summarized in Table 4. The measured values of \( y_i \) from Table 3 and the calculated values of \( x_i \) were used in Eq. (40) to calculate the effective relative volatility of each component, with respect to LiF, for each sample.

10.4 Results

Calculations, as described in the previous section, have been carried out for the major salt components LiF, BeF\(_2\), and ZrF\(_4\), and for the fission products \(^{95}\)Zr and \(^{144}\)Ce. As shown in Fig. 34, the effective relative volatility of BeF\(_2\) remained constant at a value of 5.4 during the semicontinuous distillation, but increased gradually to 8.4 during the batch distillation. The value measured during the semicontinuous portion of the run is near the value (4.7) that was measured in recirculating equilibrium stills in LiF-BeF\(_2\) systems.\(^{12}\) The increase during the batch distillation is in qualitative agreement with measurements\(^{13}\) made in LiF-BeF\(_2\)-ThF\(_4\) systems. These measurements showed that, as the mole fraction of BeF\(_2\) in the liquid became very small, the relative volatility of BeF\(_2\) increased.

The relative volatility of ZrF\(_4\) (both stable zirconium and fission product \(^{95}\)Zr), which was approximately 4 at the start of the experiment, decreased, and then became constant at a value near 2 about halfway through the semicontinuous mode of operation. It then decreased further during the batch distillation to about 1. These values are consistent with values measured under equilibrium conditions.

As shown in Fig. 35, the effective relative volatility of \(^{144}\)CeF\(_3\) had an initial value of about \(3.5 \times 10^{-2}\) and decreased steadily until it reached a value of about \(1 \times 10^{-2}\) at the end of the experiment. These values are about two orders of magnitude higher than the value measured in small recirculating equilibrium stills in LiF-BeF\(_2\) systems. Although an explanation of this discrepancy is not presently available, consistent explanations may emerge as the analyses for the other fission products become available.

---

## Page 99

Table 4. Calculated Still-Pot Compositions for the MSRE Distillation Experiment

<table>
  <tr>
    <th rowspan="2">Sample No. (FDE-)</th>
    <th colspan="5">Concentration (mole fraction)</th>
  </tr>
  <tr>
    <th>LiF</th>
    <th>BeF<sub>2</sub></th>
    <th>ZrF<sub>4</sub></th>
    <th>95<sup>Zr</sup></th>
    <th>144<sup>Ce</sup></th>
  </tr>
  <tr>
    <td>1</td>
    <td>0.684</td>
    <td>0.255</td>
    <td>0.0617</td>
    <td>1.164 \times 10^{-8}</td>
    <td>1.22 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>2</td>
    <td>0.738</td>
    <td>0.202</td>
    <td>0.0593</td>
    <td>1.039 \times 10^{-8}</td>
    <td>1.41 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>3</td>
    <td>0.766</td>
    <td>0.175</td>
    <td>0.0597</td>
    <td>1.002 \times 10^{-8}</td>
    <td>1.54 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>4</td>
    <td>0.788</td>
    <td>0.162</td>
    <td>0.0606</td>
    <td>0.966 \times 10^{-8}</td>
    <td>1.61 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>5</td>
    <td>0.785</td>
    <td>0.154</td>
    <td>0.0612</td>
    <td>0.996 \times 10^{-8}</td>
    <td>1.66 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>6</td>
    <td>0.800</td>
    <td>0.138</td>
    <td>0.0618</td>
    <td>0.974 \times 10^{-8}</td>
    <td>1.76 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>7</td>
    <td>0.828</td>
    <td>0.109</td>
    <td>0.0626</td>
    <td>0.93 \times 10^{-8}</td>
    <td>1.91 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>8</td>
    <td>0.849</td>
    <td>0.0877</td>
    <td>0.0635</td>
    <td>0.904 \times 10^{-8}</td>
    <td>2.07 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>9</td>
    <td>0.868</td>
    <td>0.0667</td>
    <td>0.0650</td>
    <td>0.881 \times 10^{-8}</td>
    <td>2.19 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>10</td>
    <td>0.888</td>
    <td>0.0444</td>
    <td>0.0676</td>
    <td>0.862 \times 10^{-8}</td>
    <td>2.40 \times 10^{-6}</td>
  </tr>
  <tr>
    <td>11</td>
    <td>0.898</td>
    <td>0.0323</td>
    <td>0.0696</td>
    <td>0.855 \times 10^{-8}</td>
    <td>2.55 \times 10^{-6}</td>
  </tr>
</table>

---

## Page 100

Fig. 34. Effective Relative Volatilities of Major Salt Constituents and \(^{95}\mathrm{Zr}\).

---

## Page 101

ORNL DWG 71-107

![Graph showing Effective Relative Volatility of \(^{144}\)Ce versus Liters Condensate Collected](https://i.imgur.com/3Q5z5QG.png)

Fig. 35. Effective Relative Volatility of \(^{144}\)Ce.

---

## Page 102

11. REFERENCES

1. MSR Program Semiann. Progr. Rept. Aug. 31, 1968, ORNL-4344, pp. 68-70.

2. MSR Program Semiann. Progr. Rept. Feb. 28, 1969, ORNL-4396, pp. 275-78.

3. MSR Program Semiann. Progr. Rept. Feb. 28, 1969, ORNL-4396, pp. 77-79.

4. L. G. Alexander et al., Molten Salt Converter Reactor Design Study and Power Cost Estimates for a 1000 MWe Station, ORNL-TM-1060 (September 1965), pp. 209-20.

5. R. W. Stoughton and J. Halperin, Nucl. Sci. Eng. 6, 100-118 (1959).

6. MSR Program Semiann. Progr. Rept. Feb. 28, 1969, ORNL-4396, pp. 284-85.

7. MSR Program Semiann. Progr. Rept. Aug. 31, 1968, ORNL-4344, pp. 115-41.

8. L. E. McNeese, Engineering Development Studies for Molten-Salt Breeder Reactor Processing No. 1, ORNL-TM-3053 (November 1970).

9. L. E. McNeese, Engineering Development Studies for Molten-Salt Breeder Reactor Processing No. 2, ORNL-TM-3137 (February 1971).

10. S. Cantor, Physical Properties of Molten Salt Reactor Fuel, Coolant, and Flush Salts, ORNL-TM-2316 (August 1968).

11. R. A. Bernard and B. H. Wilhelm, Chem. Eng. Progr. 46, 233-44 (1950).

12. J. R. Hightower and L. E. McNeese, Measurement of the Relative Volatilities of Fluorides of Ce, La, Pr, Nd, Sm, Eu, Ba, Sr, Y, and Zr in Mixtures of LiF and BeF$_2$, ORNL-TM-2058 (January 1968).

13. F. J. Smith, L. M. Ferris, and C. T. Thompson, Liquid-Vapor Equilibria in LiF-BeF$_2$-ThF$_4$ Systems, ORNL-4415 (June 1969).

---

## Page 103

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
23. P. N. Haubenreich
24. J. R. Hightower, Jr.
25. C. W. Kee
26. R. B. Lindauer
27. J. C. Mailen
28. H. E. McCoy
29-39. L. E. McNeese
40. D. M. Moulton
41. J. P. Nichols
42. E. L. Nicholson
43. J. H. Pashley (K-25)
44. A. M. Perry
45-46. M. W. Rosenthal
47. J. Roth
48. A. D. Ryon
49. W. F. Schnaffer, Jr.
50. Dunlap-Scott
51. J. H. Shaffer
52. M. J. Skinner
53. F. J. Smith
54. Martha Stewart
55. R. E. Thoma
56. D. B. Trauger
57. Chia-Pao Tung
58. W. E. Unger
59. C. D. Watson
60. J. S. Watson
61. H. O. Weeren
62. A. M. Weinberg
63. J. R. Weir
64. M. E. Whatley
65. J. C. White
66. R. G. Wymer
67. E. L. Youngblood
68-69. Central Research Library
70-71. Document Reference Section
72-74. Laboratory Records
75. Laboratory Records, RC
76. Y-12 Document Reference Section
77. ORNL Patent Office

EXTERNAL DISTRIBUTION

78. D. F. Cope, Atomic Energy Commission, RDT Site Office (ORNL)
79. A. R. DeGrazia, USAEC, DRDT, Washington, D.C. 20545
80. D. Elias, RDT, USAEC, Washington, D.C. 20545
81. Norton Haberman, RDT, USAEC, Washington, D.C. 20545
82. Kermit Laughon, Atomic Energy Commission, RDT Site Office (ORNL)
83-84. T. W. McIntosh, Atomic Energy Commission, Washington, D.C. 20545
85. M. Shaw, Atomic Energy Commission, Washington, D.C. 20545
86. Laboratory and University Division, ORO
87-88. Division of Technical Information Extension, ORO