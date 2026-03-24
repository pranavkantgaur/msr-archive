# ORNL-TM-2405



---

## Page 1

ORNL-TM-2405

Contract No. W-7405-eng-26

INSTRUMENTATION AND CONTROLS DIVISION

DYNAMIC ANALYSIS OF A SALT

SUPERCRITICAL WATER HEAT EXCHANGER

AND THROTTLE USED WITH MSBR

Francis H. Clark    O. W. Burke

LEGAL NOTICE
This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of such information, apparatus, method, or process disclosed in this report may not infringe privately owned rights.
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.

As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

JANUARY 1969

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

---

## Page 2

C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C
C

---

## Page 3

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
    <td>Steam Generator Design and Model</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Partial Differential Equations of the System</td>
    <td>4</td>
  </tr>
  <tr>
    <td>Reduction to Ordinary Differential Equations and Linearization</td>
    <td>7</td>
  </tr>
  <tr>
    <td>Parameters of the Problem</td>
    <td>12</td>
  </tr>
  <tr>
    <td>A Positive Feedback Problem</td>
    <td>16</td>
  </tr>
  <tr>
    <td>Limitations of the Model</td>
    <td>18</td>
  </tr>
  <tr>
    <td>Boundaries and Controls</td>
    <td>22</td>
  </tr>
  <tr>
    <td>Results of Simulation</td>
    <td>23</td>
  </tr>
</table>

---

## Page 4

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

## Page 5

DYNAMIC ANALYSIS OF A SALT-SUPERCRITICAL WATER HEAT EXCHANGER AND THROTTLE USED WITH MSBR
Francis H. Clark    O. W. Burke

ABSTRACT

A linearized, coarse space mesh model of a salt-supercritical water heat exchanger and the downstream throttle was simulated on analog computers. The effects on certain output quantities of changes in certain input quantities were noted. The output quantities were heat-exchanger water outlet temperature and pressure, salt outlet temperature, and enthalpy output. The input quantities were heat-exchanger water inlet temperature and pressure, salt inlet temperature, salt velocity, and throttle setting. Changes were studied only around design steady state.

Sufficient input-output data were acquired to permit a greatly simplified representation of these components for further system studies in the neighborhood of design steady state. A tentative scheme of heat exchanger-throttle control was devised to hold water outlet temperature within a 1°F range, and water outlet pressure within a few pounds of design while enthalpy output follows demand.

INTRODUCTION

To design a control system suitable for an electrical power generation system with a Molten-Salt Breeder Reactor as a thermal source or simply to determine the control requirements of the reactor alone in such a system, it is essential to understand the dynamic responses of the major system components. It is economical and therefore customary to maintain a constant inlet temperature and pressure to the high pressure turbine and to vary mass flow with load. The turbine inlet temperature and pressure and the heat rate are, in fact, the variables in the power generation section which are most closely controlled: the temperature and pressure

---

## Page 6

to be near constant, and the heat rate to follow the load. The steam generator* and turbine are the components at which these variables are sensed and where the control loops make their action felt. The dynamic behavior of the steam generator-throttle complex is therefore crucial to determining control requirements in more remote parts of the system. We have, consequently, simulated and studied these components. The study was carried out on the Oak Ridge National Laboratory analog computing equipment, consisting of one EAI 221R and two EAI 16-31R computers.

STEAM GENERATOR DESIGN AND MODEL

The steam generator design which was studied may be described roughly as1 follows. It is a vertical U-shaped heat exchanger, total length about 70 feet. It is a one shell pass (salt) and one tube pass (water) unit. There are 349 parallel water tubes. The tubes are of Hastelloy N, OD 0.50 in., thickness 0.077 in. The shell ID is 18.25 in. The mass flow rate of water is \( 6.33 \times 10^5 \) lb/hr, and of salt is \( 3.66 \times 10^6 \) lb/hr. The entrance and exit temperatures of the salt were, respectively, 1125°F and 850°F, and of the water, 700°F and 1000°F. The inlet and outlet

*Although this is a supercritical system which, strictly, does not have a liquid, a boiling, and a steam section, we shall nonetheless use such terminology to describe the high density, the rapidly changing density, and the low density regions and shall refer to the component as a steam generator.

---

## Page 7

water pressures used were 3800 psi and 3600 psi respectively.* Further details related to the design of this component are given in ref 1, p. 46 ff, case A.

The system modeled has been vastly simplified from the design system. It is believed, however, that the properties essential to the study of steady state control have been preserved.

The model is a single, water tubular channel surrounded by a salt annular channel. The cross-sectional area of each channel is taken equal to the total cross-sectional areas of flow of water and salt, respectively, in the design system. Heat transfer coefficients were computed to be consistent with the steady state, local heat transfer and temperature profiles. The water-film heat transfer coefficient was taken to vary as the 0.6 power of the water velocity, and the corresponding salt-film coefficient as the 0.8 power of the salt velocity.

Compressibility effects in the water were dealt with explicitly. The salt was treated as an incompressible fluid.

*The reference design gives 3766 psi as the inlet water pressure, and 3600 psi as the outlet. The static design, however, neglected important compressibility effects and failed to achieve a system enthalpy balance. Both these effects, which are, in fact, probably not separate, are allowed for if one increases the inlet pressure to 3800 psi.

---

## Page 8

Figure 1 is a schematic representation of the modeled system.

![Schematic diagram of a heat exchanger with labeled stations and flow paths](https://i.imgur.com/3Q5z5QG.png)

Fig. 1. Model of Heat Exchanger.

Station 0 is the water inlet (salt outlet) end of the steam generator. Station M is the water outlet, salt inlet end. Station N is the throttle. MN is the pipe section connecting the steam generator to throttle.

PARTIAL DIFFERENTIAL EQUATIONS OF THE SYSTEM

The following set of partial differential equations was taken to describe the system:

\[
\frac{\partial \rho}{\partial t} + \frac{\partial R}{\partial X} = 0 \tag{1}
\]

\[
\frac{\partial R}{\partial t} + \frac{\partial RV}{\partial X} = -\frac{K \partial P}{\partial X} - CV^2 \tag{2}
\]

\[
\frac{\partial S}{\partial t} + \frac{\partial SV}{\partial X} = (\alpha - T) \frac{\partial (HA)_{12}}{\partial v} \tag{3}
\]

\[
\rho_m C_{pm} \frac{\partial \alpha}{\partial t} = (T - \alpha) \frac{\partial (HA)_{12}}{\partial v} + (\theta - \alpha) \frac{\partial (HA)_{23}}{\partial v} \tag{4}
\]

\[
\rho_s C_{ps} \frac{\partial \theta}{\partial t} = (\alpha - \theta) \frac{\partial (HA)_{23}}{\partial v} + \rho_s C_{ps} \frac{W \partial \theta}{\partial X} \tag{5}
\]

---

## Page 9

R = \( \rho V \)  (6)

S = \( \rho h \)  (7)

P = \( P(\rho, h) \)  (8)

T = \( T(\rho, h) \)  (9)

where

\( \rho \) = water density (lb/ft\(^3\)),

V = water velocity (ft/sec), positive for motion from low to high X,

P = water pressure (psi),

K = unit conversion factor (slugs per lb) \( \times \) (sq in. per sq ft),

C = friction coefficient in water tube,

\( \alpha \) = temperature in Hastelloy N wall (\(^\circ\)F),

T = temperature in water (\(^\circ\)F),

\( \theta \) = temperature in salt (\(^\circ\)F),

(HA) = heat transfer coefficient (BTU/sec-\(^\circ\)F), taken as

12 for metal to water and 23 for salt to metal,

dv = differential volume in system,

\( \rho_m \) = metal density (lb/ft\(^3\)),

\( \rho_s \) = salt density (lb/ft\(^3\)),

\( C_{pm} \) = specific heat at constant pressure for metal,

\( C_{ps} \) = specific heat at constant pressure for salt,

W = salt velocity (ft/sec), positive for motion from high to low X.

Equations (1), (2), and (3) are the conservation equations in water for mass, momentum, and energy, respectively. Equations (4) and (5) are energy

---

## Page 10

conservation equations in the metal and the salt; (6) and (7) are definitions of R and S; (8) and (9) are two different aspects of the equation of state.

At the throttle, which terminates the system at the downstream end, we write\textsuperscript{1}

\[
R = \frac{m \left( \frac{A_T}{A} \right) P}{1 + b T'},
\]

where

\[
\frac{A_T}{A} = \text{throttle flow area as fraction of steady state},
\]

T' = number of degrees above some reference temperature (reference about 750°F),

m, b = empirical coefficients.

Equation (10) is, of course, a boundary condition.

Representation of the friction term in (2) as CV\textsuperscript{2} is a simplification. The kinetic energy and the potential energy, both of which are small compared with the enthalpy, have been omitted from the X derivative operand in Eq. (5). In Eq. (5) the kinetic and potential energy terms are again omitted from the space derivative. The space derivative of the kinetic energy term in (5) is zero by reason of the assumption that the salt is incompressible. Neglect of the potential energy terms is equivalent to an assumption that the system is horizontal. Both terms are small in any event.

---

## Page 11

All variables are known at all values of X at t = 0. Further, at all values of t, P(0), T(0), θ(M) are arbitrary functions of time (0 represents water inlet location and M represents water outlet or salt inlet as in Fig. 1).

REDUCTION TO ORDINARY DIFFERENTIAL EQUATIONS AND LINEARIZATION

The analog computer can deal continuously with only one independent variable. Hence, to solve partial differential equations, we must apply a mesh or differencing scheme to all but one of the independent variables-- in our case, to the X variable.

After differencing, the equations are

\[
\frac{\partial \rho_n}{\partial t} = \frac{1}{L_{n-1,n}} (\overline{R}_{n-1} - \overline{R}_n)
\] (1a)

\[
\frac{\partial \overline{R}_{n-1}}{\partial t} = \frac{1}{L_{n-1,n}} \left\{ \overline{R}_{n-1} \overline{V}_{n-1} - \overline{R}_n \overline{V}_n + K (\overline{P}_{n-1} - \overline{P}_n) \right\} - C_n \overline{V}_{n-1}^2
\] (2a)

\[
\frac{\partial \overline{S}_n}{\partial t} = \frac{1}{L_{n-1,n}} \left\{ \overline{S}_{n-1} \overline{V}_{n-1} - \overline{S}_n \overline{V}_n \right\} + \frac{(\overline{HA})_{k,12}}{v_k} (\overline{\alpha}_k - \overline{T}_k)
\] (3a)

\[
\frac{\partial \overline{\alpha}_k}{\partial t} = \frac{(\overline{HA})_{k,12}}{M_{mk} C_{pm}} (\overline{T}_k - \overline{\alpha}_k) + \frac{(\overline{HA})_{k,23}}{M_{mk} C_{pm}} (\overline{\theta}_k - \overline{\alpha}_k)
\] (4a)

\[
\frac{\partial \overline{\theta}_{n-1}}{\partial t} = \frac{(\overline{HA})_{k,23}}{M_{sn} C_{ps}} (\overline{\alpha}_k - \overline{\theta}_k) + \frac{\overline{W}}{M_{sn}} (\overline{\theta}_n - \overline{\theta}_{n-1})
\] (5a)

where

\( M_{sn} = \) salt mass between n and n-1,

---

## Page 12

\[
M_{mk} = \text{total mass between } k \text{ and } k-1,
\]
\[
\overline{R}_n = \overline{\rho}_n \overline{V}_n \tag{6a}
\]
\[
\overline{S}_n = \overline{\rho}_n \overline{h}_n \tag{7a}
\]
\[
\overline{P}_n = \overline{F}(\overline{\rho}_n, \overline{h}_n) \tag{8a}
\]
\[
\overline{T}_n = \overline{T}(\overline{\rho}_n, \overline{h}_n) \tag{9a}
\]
\[
\overline{R}_N = \frac{\left( \frac{m}{a} \right) \overline{P}_n}{1 + b \overline{T}_n'}
\]
\[
k = n \quad \text{if } n \text{ odd and } n-1 \text{ if } n \text{ is even.}
\]
Each time-dependent variable has the symbol " - " above it.
\[
\overline{f}_n = f_{n,0} + f_n \tag{11}
\]
where
\[
\overline{f}_n(t) = \text{the variable at time } t
\]
\[
f_{n,0} = \text{the variable at time } t = 0
\]
\[
f_n(t) = \text{increment in the variable since } t = 0
\]
We shall neglect all terms involving products of increments. Our set of linearized equations thus becomes

---

## Page 13

\[
\frac{\partial p_n}{\partial t} = \frac{i}{L_{n-1,n}} (R_{n-1} - R_n) \tag{1b}
\]

\[
\frac{\partial R_{n-1}}{\partial t} = \frac{1}{L_{n-1,n}} \left\{ R_{n-1,0} V_{n-1} + V_{n-1,0} R_{n-1} - R_{n,0} V_n - V_{n,0} R_n \right. 
\]
\[
\left. + K (p_{n-1} - p_n) \right\} - 2C_n V_{n-1,0} V_{n-1} \tag{2b}
\]

\[
\frac{\partial S_n}{\partial t} = \frac{1}{L_{n-1,n}} \left\{ S_{n-1,0} V_{n-1} + V_{n-1,0} S_{n-1} - S_{n,0} V_n - V_{n,0} S_n \right\}
\]
\[
+ \frac{(HA)_{k,12,0}}{v_k} (\alpha_k - T_k) + \frac{(\alpha_{k,0} - T_{k,0})}{v_k} \frac{\partial (HA)_{k,12}}{\partial V} V_k \tag{3b}
\]

\[
\frac{\partial \alpha_k}{\partial t} = \frac{(HA)_{k,12,0}}{M_{mk} C_{pm}} (T_k - \alpha_k) + \frac{(HA)_{k,23,0}}{M_{mk} C_{pm}} (\theta_k - \alpha_k)
\]
\[
+ \frac{(T_{k,0} - \alpha_{k,0})}{M_{mk} C_{pm}} \frac{\partial (HA)_{k,12}}{\partial V} V_k + \frac{(\theta_{k,0} - \alpha_{k,0})}{M_{mk} C_{pm}} \frac{\partial (HA)_{k,23}}{\partial W} W \tag{4b}
\]

\[
\frac{\partial \theta_{n-1}}{\partial t} = \frac{(HA)_{k,23,0}}{M_{sk} C_{ps}} (\alpha_k - \theta_k) + \frac{(\alpha_{k,0} - \theta_{k,0})}{M_{sk} C_{ps}} \frac{\partial (HA)_{k,23}}{\partial W} W
\]
\[
+ \frac{W_0}{M_{sk}} (\theta_n - \theta_{n-1}) + \frac{(\theta_{n,0} - \theta_{n-1,0})}{M_{sk}} W \tag{5b}
\]

---

## Page 14

\[
R_n = \rho_{n,0} V_n + V_{n,0} \rho_n
\] (6b)

\[
S_n = \rho_{n,0} h_n + h_{n,0} \rho_n
\] (7b)

\[
P_n = \left( \frac{dP}{dp} \right)_{h,n} \rho_n + \left( \frac{dP}{dh} \right)_{\rho,n} h_n
\] (8b)

\[
T_n = \left( \frac{dT}{dp} \right)_{h,n} \rho_n + \left( \frac{dT}{dh} \right)_{\rho,n} h_n
\] (9b)

\[
R_N = R_{N,0} \left\{ \frac{P_N}{P_{N,0}} \left[ \frac{A_T/A}{(A_T/A)_0} - b T_N \right] \right\}
\] (10b)

Additionally, we compute a fractional change in the flow of enthalpy from a region bounded by nodes r and s as

\[
\left( \frac{\Delta H}{H} \right)_{r,s} = \frac{\overline{S}_s \overline{V}_s - S_{s,0} V_{s,0} - \overline{S}_r \overline{V}_r + S_{r,0} V_{r,0}}{S_{s,0} V_{s,0} - S_{r,0} V_{r,0}}
\] (12)

Linearized, this equation becomes

\[
\left( \frac{\Delta H}{H} \right)_{r,s} = \frac{S_{s,0} V_s + V_{s,0} S_s - S_{r,0} V_r - V_{r,0} S_r}{S_{s,0} V_{s,0} - S_{r,0} V_{r,0}}
\] (12b)

Figure 2 is an analog computer diagram of the system described by Eqs. (1b) through (10b) and (12b). The subscripts r and s in (12b) are, respectively, 3 and 7 in Fig. 2. The subscript n runs through the values

\[
n = 3, 4 \ldots N
\]
\[
N = 8 \text{ (throttle)}.
\]

---

## Page 15

Fig. 2. Analog Circuit Diagram.

---

## Page 16

There are a few optional connections in Fig. 2 beyond those indicated by the above equations. These optional connections are feedback control loops which were developed in the study and which will be dealt with in the section entitled Boundaries and Controls, p. 22.

PARAMETERS OF THE PROBLEM

Initially, the system was cut into eight spatial nodes whose location in the laboratory reference frame was held fixed. With so few nodes it would have been better to permit at least some of them, those associated with the "boiling" region, to float. The problem was already of such complexity, however, that we could not possibly meet the equipment demands of such an approach, and the nodes were assigned fixed coordinates.

Steady state design values of the system variables are given in Table 1. Table 2 gives the derived parameters and constants at various nodes. Table 3 gives the sets of parameters used to represent the equation of state of water. Other parameters used in the study include

Cross-sectional area of water flow = 0.2277 ft^2

Cross-sectional area of salt flow = 1.34 ft^2

b = 0.00065 ("F^{-1})^3

1 + bT_0' \approx 1

\[
\frac{m \left( \frac{aT}{a} \right)_0 p_0}{1 + bT_0'} = 772.22
\]

w_0 = 6.1 ft/sec.

---

## Page 17

Table 1. Steady State Design Value of Variables

<table>
  <tr>
    <th>Node</th>
    <th>Water Pressure (psi)</th>
    <th>Water Temperature (°F)</th>
    <th>Water Density (lb/ft<sup>3</sup>)</th>
    <th>Water Enthalpy (Btu/lb)</th>
    <th>Water Velocity (ft/sec)</th>
    <th>Salt Temperature (°F)</th>
    <th>Mean Metal Temperature (°F)</th>
    <th>Heat Transfer per Node (Btu/sec)</th>
  </tr>
  <tr>
    <td>1</td>
    <td>3800</td>
    <td>700</td>
    <td>34.13</td>
    <td>769.2</td>
    <td>22.63</td>
    <td>850</td>
    <td>775</td>
    <td>-</td>
  </tr>
  <tr>
    <td>2</td>
    <td>3797</td>
    <td>708.9</td>
    <td>32.16</td>
    <td>797.7</td>
    <td>24.01</td>
    <td>862</td>
    <td>782</td>
    <td>5012.5</td>
  </tr>
  <tr>
    <td>3</td>
    <td>3794</td>
    <td>717.8</td>
    <td>29.58</td>
    <td>826.2</td>
    <td>26.11</td>
    <td>874</td>
    <td>791</td>
    <td>5012.5</td>
  </tr>
  <tr>
    <td>4</td>
    <td>3771</td>
    <td>737</td>
    <td>16.00</td>
    <td>988.35</td>
    <td>48.26</td>
    <td>942.5</td>
    <td>826</td>
    <td>28517.5</td>
  </tr>
  <tr>
    <td>5</td>
    <td>3740</td>
    <td>773.7</td>
    <td>9.54</td>
    <td>1150.5</td>
    <td>80.95</td>
    <td>1011</td>
    <td>883</td>
    <td>28517.5</td>
  </tr>
  <tr>
    <td>6</td>
    <td>3688</td>
    <td>887.9</td>
    <td>7.33</td>
    <td>1285.75</td>
    <td>105.35</td>
    <td>1068</td>
    <td>974</td>
    <td>23786.4</td>
  </tr>
  <tr>
    <td>7</td>
    <td>3600</td>
    <td>1000</td>
    <td>5.03</td>
    <td>1421</td>
    <td>153.52</td>
    <td>1125</td>
    <td>1062.5</td>
    <td>23786.4</td>
  </tr>
  <tr>
    <td>8</td>
    <td>3525</td>
    <td>997</td>
    <td>4.91</td>
    <td>1416</td>
    <td>160.48</td>
    <td>-</td>
    <td>-</td>
    <td>-</td>
  </tr>
</table>

---

## Page 18

Table 2. Nodal Constants and Derived Parameters

<table>
  <tr>
    <th rowspan="2">Node</th>
    <th rowspan="2">Node Length (ft)</th>
    <th rowspan="2">Friction Coefficient (lb/ft<sup>4</sup>)</th>
    <th colspan="2">Nodal Heat Transfer Coefficient</th>
    <th colspan="2">Metal</th>
    <th colspan="2">Salt</th>
  </tr>
  <tr>
    <th>Metal to Water (Btu/°F-sec)</th>
    <th>Salt to Metal (Btu/°F-sec)</th>
    <th>Specific Heat (Btu/°F-lb)</th>
    <th>Density (lb/ft<sup>3</sup>)</th>
    <th>Specific Heat (Btu/°F-lb)</th>
    <th>Density (lb/ft<sup>3</sup>)</th>
  </tr>
  <tr>
    <td>1</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>2</td>
    <td>2.90</td>
    <td>8.64</td>
    <td>34.29</td>
    <td>31.33</td>
    <td>0.112</td>
    <td>548</td>
    <td>0.36</td>
    <td>124</td>
  </tr>
  <tr>
    <td>3</td>
    <td>2.90</td>
    <td>7.37</td>
    <td>34.29</td>
    <td>31.33</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>4</td>
    <td>14.50</td>
    <td>9.05</td>
    <td>160.2</td>
    <td>122.4</td>
    <td>0.113</td>
    <td>548</td>
    <td>0.36</td>
    <td>124</td>
  </tr>
  <tr>
    <td>5</td>
    <td>14.50</td>
    <td>3.59</td>
    <td>160.2</td>
    <td>122.4</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>6</td>
    <td>14.50</td>
    <td>2.36</td>
    <td>138.1</td>
    <td>126.5</td>
    <td>0.115</td>
    <td>548</td>
    <td>0.36</td>
    <td>124</td>
  </tr>
  <tr>
    <td>7</td>
    <td>14.50</td>
    <td>2.31</td>
    <td>138.1</td>
    <td>126.5</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>8</td>
    <td>150</td>
    <td>0.049</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

---

## Page 19

Table 3. Parameters Representing Equation of State by Nodes

<table>
  <tr>
    <th>Node</th>
    <th>\( \left( \frac{dP}{dh} \right)_p \)</th>
    <th>\( \left( \frac{dP}{dh} \right)_h \)</th>
    <th>\( \left( \frac{dT}{dh} \right)_p \)</th>
    <th>\( \left( \frac{dT}{dh} \right)_h \)</th>
    <th>\( \left( \frac{dp}{dT} \right)_p \)</th>
    <th>\( \left( \frac{dp}{dT} \right)_T \)</th>
    <th>\( \left( \frac{dh}{dT} \right)_p \)</th>
    <th>\( \left( \frac{dh}{dT} \right)_T \)</th>
  </tr>
  <tr>
    <td>3</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td>0.0046</td>
    <td>-0.218</td>
    <td>-0.032</td>
    <td>2.63</td>
  </tr>
  <tr>
    <td>4</td>
    <td>1.309</td>
    <td>223</td>
    <td>0.1386</td>
    <td>8.824</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>5</td>
    <td>8.333</td>
    <td>526.3</td>
    <td>1.25</td>
    <td>29.41</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>6</td>
    <td>8.333</td>
    <td>526.3</td>
    <td>1.25</td>
    <td>29.41</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>7</td>
    <td>8.333</td>
    <td>526.3</td>
    <td>1.25</td>
    <td>29.41</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>8</td>
    <td>8.333</td>
    <td>526.3</td>
    <td>1.25</td>
    <td>29.41</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

---

## Page 20

A POSITIVE FEEDBACK PROBLEM

Consider the equation

\[
\frac{df(X_f, t)}{dt} = g(t)
\] (13)

If \( f(X_f, t) \) represents a quantity having a net motion in the space coordinate frame, then

\[
\frac{df(X_f, t)}{dt} = \frac{\partial f(X_f, t)}{\partial t} + \frac{dX_f}{dt} \frac{\partial f(X_f, t)}{\partial X_f},
\] (13a)

where

\( X_f = X \) coordinate of \( f \). Then, writing
\[
V = \frac{dX_f}{dt},
\] (14)

we have

\[
\frac{\partial f(X_f, t)}{\partial t} + V \frac{\partial f(X_f, t)}{\partial X_f} = g(t).
\] (13b)

For the purposes of a numerical integration in \( X \), we shall define

\[
h_n^* = a h_{n-1} + b h_n,
\] (15)

and

\[
h_{n-1} = h(X_{n-1}) \\
h_n = h(X_n) \\
h_n^* = \text{mean value of } h \text{ on the interval } (X_{n-1}, X_n).
\]

---

## Page 21

We will assume both a positive and b non-negative (as they are in any reasonable rule that occurs to us). Further, for definiteness, let us assume that

\( X_n > X_{n-1} \) and that \( V > 0 \); that is, that motion is from low to high values of \( X \).

Let us also assume that the boundary condition on \( f \) is applied at high values of \( X \), so that in a marching numerical integration, the value at \( X_n \) will be known and the value at \( X_{n-1} \) will be solved for. Let us now integrate Eq. (13b) over \( X \) to yield

\[
(X_n - X_{n-1}) \frac{\partial f^*(t)}{\partial t} = (X_n - X_{n-1}) g_n^*(t) - V (f_n(t) - f_{n-1}(t))
\] (16)

\[
(X_n - X_{n-1}) a \frac{\partial f_{n-1}}{\partial t} = V f_{n-1}(t) + \left\{ (X_n - X_{n-1}) g_n^*(t) \right. \]
\[
\left. - V f_n(t) - (X_n - X_{n-1}) b \frac{\partial f_n}{\partial t} \right\}
\] (16a)

We have, for simplicity, assumed that \( V \) is not a function of \( X \). Note that the terms in the brackets in (16a) are all known at the time one is solving for \( f_{n-1} \).

Hence, the equation is of the form

\[
\frac{dF(t)}{dt} = \lambda F(t) + G(t)
\] (17)

\[
\lambda > 0
\] (18)

Condition (18) is the condition of positive feedback, which implies instability of \( F \) unless \( G \) satisfies some rigorous condition. For example, if

\[
\lambda F(t) + G(t) < \frac{M}{t^{1+\alpha}}
\] (19a)

\[
\alpha > 0
\]

---

## Page 22

as \( t \to \infty \), \( M \) a constant, then \( F(t) \) approaches a limit. Or if

\[
\frac{\lambda F(t) + G(t)}{F(t)} \leq 0 \tag{19b}
\]

for \( F(t) \neq 0 \) as \( t \to \infty \); then \( F(t) \) is bounded and approaching zero or is constant.

If either (19a) or (19b) is satisfied, it implies, of course, that \( G(t) \) contains implicitly some negative feedback that compensates for the explicit positive feedback \( \lambda F(t) \) in (17) and (18).

Note that the positive feedback in (17) and (18) was due entirely to two circumstances:

1. That \( a \) in (15) was taken positive.

2. That the direction of integration was upstream; that is, that the boundary condition was applied at the high-value end of \( X \), while the velocity \( V \) was positive.

It is clear that when these two conditions for positive feedback are met, and if there is an overall implicit negative feedback contained in \( G \) by reason of the satisfaction of (19a) or (19b), one must be careful in what one does with \( G \) not to destroy the sometimes delicate balance. This problem and these considerations will be found to be very relevant to the problem at hand.

LIMITATIONS OF THE MODEL

In checking out the problem on the analog computer it was found that there were instabilities generated in the first two nodes. We have not made a complete analysis of these instabilities, but we did arrive at a partial understanding of them, at least.

---

## Page 23

First, we note that the explicit positive feedback of (17) and (18) is present. [Boundary condition (10b) is applied at high X, and V is positive; hence, both conditions for this kind of feedback are met.] There is a negative feedback due to friction which, in all nodes except one and two, overcomes the positive feedback. Other terms which contribute to the implicit negative feedback are less tightly coupled to the flow integrators. It is believed that the spatial nodes form such a coarse mesh that this implicit feedback does not arrive with the gain and phase necessary to insure stability.

The first two nodes, as can be seen in Tables 1 and 2, comprise about 10% of the length and heat transfer capability of the system. They further are confined to the "water" section, that is, the region where the water density is high and is changing reasonably slowly. The "boiling" region lies beyond them.

In order to rid the system of the instability, the first two nodes were arbitrarily excluded and the water entrance boundary was placed at node three. Such drastic action was taken only with great reluctance. In extenuation it is argued

1. that only about 10% of the system is excluded;
2. that from the viewpoint of dynamics the water region, which was excluded, has the least changeable characteristic on account of its near incompressibility;
3. that the instability excluded was almost surely introduced by the numerical scheme employed and would not therefore be a physical instability;
4. that correction of the instability would probably require numerical methods which imply far more computing equipment than the amount available.

---

## Page 24

In any event, the first important limitation of the model is the truncation of the water section.

As indicated in earlier sections, the actual system is a bundle of 349 parallel water tubes. The system as modeled is a single water tube. Parallel channel systems, by reason of interactions and oscillations possible between channels, are almost always subject to certain kinds of instabilities which simply do not exist in a one-channel system. The restriction to one channel was dictated by the limited amount of computing machinery available. The second important limitation is, therefore, the single water channel.

Reference to Table 1 will show that from node 3 to node 7 the water density changed by a factor of about 6. Clearly, that indicates too broad a range of physical variation to be treated at all adequately with only five nodes. Again equipment limitations dictated the restriction. A faithful spatial representation would have demanded many additional nodes. The third important limitation is the coarseness of the spatial mesh.

We have already described the procedures by which the problem was linearized and higher order terms neglected. In view of the linearization, one should place no faith in the validity of the description of any system disturbance which leads to a change of more than 10% in any system variable. Small changes about design point are sufficient to permit studies related to design of a steady state control system. In this the linearized model is sufficient. It is insufficient, however, to study an automatic control system as it makes large changes in load demand, for

---

## Page 25

example. Essentially all instabilities which will be of interest in a real system are non-linear. So are all accident events. The linearized model is of little help in the study of such non-linear events.

It would have been possible with available equipment to have simulated some of the non-linear aspects of the system. This was not done for the following reasons:

1. It was believed, and subsequent experience showed it to be so, that the problem would place very severe demands upon machine performance. Linear components are generally less troublesome in operation than non-linear. Hence, linearization increases the success probability of the problem.

2. The very coarse space mesh demanded that dynamic changes be restricted to fairly small changes from steady state. For any large amplitude, spatial effects would be badly distorted on the coarse space mesh. This amplitude limitation, in effect, confines the problem to the region of linearity in time.

3. Not all non-linear effects could be handled with the equipment available.

The fourth major limitation of the model is, therefore, the neglect of non-linear effects.

It is evident in each of these important restrictions on the model that the limited amount of computing equipment available causes the restriction on the model. This ought not to be surprising. The dynamic behavior of a once-through boiler is known to be tremendously complicated.

Such systems have been successfully studied on hybrid computers, but not on machines of lesser capability, digital or analog. Hence, to attempt the study

---

## Page 26

on an analog machine, or on anything less than a hybrid, was to insure that something less then a full study be made.

As has been previously indicated this abbreviated model should answer some important questions about control in the neighborhood of design steady state. It should not be adequate to handle questions of control following large load changes, of non-linear stability, or of accidents.

BOUNDARIES AND CONTROLS

We have already indicated that the specification of the water pressure and temperature at boundary 0, in Fig. 1, and the salt temperature at boundary M are left available to the user as boundary conditions. We have noted that R, P, and T are connected by Equation (10b) at the eighth node, and this relation serves as a boundary condition on R. In this relation \(\left( \frac{A_T}{A} \right)\), the throttle setting, can be varied as an additional control at the disposal of the user. The final available control is "W", the change in the salt velocity.

All of the above controls can, at the user's option, be set to a value selected by the user. (With a linearized model, of course, change of any system variable by more than 10% from design steady state would probably be unjustified.) Provision has also been made to operate some of these controls, at the user's option, with a feedback error signal. After some experimentation with the system it was determined that the following feedback signals should be optionally incorporated for investigation.

---

## Page 27

Feedback Signal                Variable Changed
Heat Output                     Throttle Setting
Outlet Water Temperature        Salt Velocity
Salt Velocity                   Inlet Salt Temperature
Outlet Water Pressure           Inlet Water Pressure

Table 4 identifies the amplifier symbol in Fig. 2 corresponding to each of the above variables.

Table 4. Variable Coding on Circuit Diagram

<table>
  <tr>
    <th>Variable</th>
    <th>Amplifier Code No.</th>
  </tr>
  <tr>
    <td>Heat Output</td>
    <td>48<sub>2</sub></td>
  </tr>
  <tr>
    <td>Outlet Water Temperature</td>
    <td>18<sub>2</sub></td>
  </tr>
  <tr>
    <td>Salt Velocity</td>
    <td>00<sub>3</sub></td>
  </tr>
  <tr>
    <td>Outlet Water Pressure</td>
    <td>40<sub>2</sub></td>
  </tr>
  <tr>
    <td>Throttle Setting</td>
    <td>19<sub>2</sub></td>
  </tr>
  <tr>
    <td>Inlet Salt Temperature</td>
    <td>20<sub>3</sub></td>
  </tr>
  <tr>
    <td>Inlet Water Pressure</td>
    <td>51<sub>3</sub></td>
  </tr>
  <tr>
    <td>Inlet Water Temperature</td>
    <td>06<sub>3</sub></td>
  </tr>
  <tr>
    <td>Water Mass Flow Rate</td>
    <td>7<sub>2</sub></td>
  </tr>
</table>

RESULTS OF SIMULATION

Five variables have been reserved to be driven by feedback signals if desired.

They are inlet water temperature \( T_3 \) (06<sub>3</sub>), inlet water pressure \( P_3 \) (51<sub>3</sub>), inlet

---

## Page 28

salt temperature \( \theta_7 \) (20\(_3\)), salt velocity \( W \) (00\(_3\)), and fractional throttle setting \( A_T/A \) (19\(_2\)). It can be seen in Fig. 2 that each of the above variables is an integrator output. Each of these integrators is provided with first-order lag circuitry. All of them except (06\(_2\)), the inlet water temperature, are provided with an option to switch them out of the first-order-lag arbitrary input circuitry into an error-signal-feedback circuitry. These feedbacks will be dealt with shortly. Not shown in Fig. 2 but available with minor patching changes is the capability of changing each of these variables by an arbitrary amount in step fashion.

The variables which we wish to observe most carefully with a view to their control are outlet water temperature \( T_7 \) (18\(_2\)), outlet water pressure \( P_7 \) (40\(_2\)), heat output \( \Delta H/H \) (48\(_2\)), salt velocity \( W \) (00\(_3\)), and water mass flow rate (\( \dot{7}_2 \)).

A set of eight diagnostic runs was performed. Each run started from design steady state, and in each run a single variable was changed in a first-order lag or a step. Table 5 summarizes what was done in each of these runs. Figures 3 through 10 are time traces of these runs showing the effects on important variables. From these results, rough gain-lag information can be estimated by examining steady states before and after excitation. This information is summarized in Table 6. Use of such information will permit a much abbreviated description of the steam generator for incorporation in a system analysis.

Attention is next fixed on feedback control schemes. No attempt was made to find anything like optimum control. There would be no point to such an attempt at this stage of design. Accordingly, only simple integrating feedbacks were used.

---

## Page 29

Table 5. Summary of Diagnostic Runs

<table>
  <tr>
    <th>Run No.</th>
    <th>Variable Changed</th>
    <th>Nature of Change</th>
    <th>Fig. No.</th>
  </tr>
  <tr>
    <td>27</td>
    <td>Throttle (A<sub>T/A</sub>)</td>
    <td>Increased Setting 5% on 1 sec first-order lag</td>
    <td>3</td>
  </tr>
  <tr>
    <td>28</td>
    <td>Inlet Water Pressure, P<sub>3</sub></td>
    <td>Increased 5 psi on 1-sec first-order lag</td>
    <td>4</td>
  </tr>
  <tr>
    <td>29</td>
    <td>Inlet Water Pressure, P<sub>3</sub></td>
    <td>Increased 5 psi in step</td>
    <td>5</td>
  </tr>
  <tr>
    <td>30</td>
    <td>Inlet Water Temperature, T<sub>3</sub></td>
    <td>Increased 5°F on 1-sec first-order lag</td>
    <td>6</td>
  </tr>
  <tr>
    <td>31</td>
    <td>Inlet Water Temperature, T<sub>3</sub></td>
    <td>Decreased 5°F in step</td>
    <td>7</td>
  </tr>
  <tr>
    <td>32</td>
    <td>Inlet Salt Temperature, θ<sub>7</sub></td>
    <td>Increased 5°F in step</td>
    <td>8</td>
  </tr>
  <tr>
    <td>33</td>
    <td>Inlet Salt Temperature, θ<sub>7</sub></td>
    <td>Increased 5°F on 1-sec first-order lag</td>
    <td>9</td>
  </tr>
  <tr>
    <td>34</td>
    <td>Salt Velocity, W</td>
    <td>Increased 10% (0.61 ft/sec) on 1-sec first-order lag</td>
    <td>10</td>
  </tr>
</table>

---

## Page 30

Table 6. Gains and Lags from Diagnostic Runs

<table>
  <tr>
    <th rowspan="2">Inlet Quantity</th>
    <th rowspan="2">Run</th>
    <th colspan="2">Water Outlet Temperature, T<sub>7</sub></th>
    <th colspan="2">Salt Outlet Temperature, θ<sub>3</sub></th>
    <th colspan="2">Change in Heat Rate, ΔH/H</th>
    <th colspan="2">Water Outlet Pressure, P<sub>7</sub></th>
    <th colspan="2">Water Outlet Mass Flow Rate, R<sub>7</sub></th>
  </tr>
  <tr>
    <th>Gain</th>
    <th>Lag (sec)</th>
    <th>Gain</th>
    <th>Lag (sec)</th>
    <th>Gain</th>
    <th>Lag (sec)</th>
    <th>Gain</th>
    <th>Lag (sec)</th>
    <th>Gain</th>
    <th>Lag (sec)</th>
  </tr>
  <tr>
    <td>Inlet Water Pressure, P<sub>3</sub></td>
    <td>29</td>
    <td>0.1°F/psi</td>
    <td>&lt;0.1</td>
    <td>-0.6°F/psi</td>
    <td>8</td>
    <td>+0.26%/psi</td>
    <td>&lt;0.1</td>
    <td>1 psi/psi</td>
    <td>&lt;0.1</td>
    <td>0.04%/psi</td>
    <td>&lt;0.1</td>
  </tr>
  <tr>
    <td>Throttle AT/A</td>
    <td>27</td>
    <td>3.4°F/%</td>
    <td>4</td>
    <td>-1.2°F/%</td>
    <td>1</td>
    <td>0.52%/%</td>
    <td>1</td>
    <td>-1.4 psi/%</td>
    <td>10</td>
    <td>1.1%/%</td>
    <td>&lt;0.1</td>
  </tr>
  <tr>
    <td>Inlet Water Temperature, T<sub>3</sub></td>
    <td>30</td>
    <td>1.6°F/°F</td>
    <td>4</td>
    <td>0.92°F/°F</td>
    <td>10.5</td>
    <td>-0.24%/°F</td>
    <td>2</td>
    <td>-1.4 psi/°F</td>
    <td>6</td>
    <td>-0.16%/°F</td>
    <td>1</td>
  </tr>
  <tr>
    <td>Inlet Salt Temperature, θ<sub>7</sub></td>
    <td>33</td>
    <td>1.2°F/°F</td>
    <td>6</td>
    <td>0.6°F/°F</td>
    <td>12</td>
    <td>0.08%/°F</td>
    <td>8</td>
    <td>-0.4 psi/°F</td>
    <td>12</td>
    <td>-0.2%/°F</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Salt Velocity, W</td>
    <td>34</td>
    <td>1.4°F/%</td>
    <td>6</td>
    <td>0.75°F/%</td>
    <td>12</td>
    <td>0.1%/%</td>
    <td>8</td>
    <td>-0.7 psi/%</td>
    <td>10</td>
    <td>-0.12%/%</td>
    <td>1.5</td>
  </tr>
</table>

---

## Page 31

Fig. 3.  First-Order Change in Throttle.

Fig. 4.  First-Order Increase in Inlet Water Pressure.

---

## Page 32

Fig. 5. Step Increase in Inlet Water Pressure.

Fig. 6. First-Order Increase in Inlet Water Temperature.

---

## Page 33

Fig. 7.  Step Decrease in Inlet Water Temperature.

Fig. 8.  Step Increase in Inlet Salt Temperature.

---

## Page 34

Fig. 9.  First-Order Increase in Inlet Salt Temperature.

Fig. 10.  First-Order Increase in Salt Velocity.

---

## Page 35

The question to which an answer was sought was whether a scheme of control could be found which would

1. be generally consistent with the expected dynamic response of the reactor-heat exchanger;

2. provide a heat rate which closely followed load demand;

3. hold water outlet temperature within a 1°F band of variation;

4. hold water outlet pressure within a small (but unspecified) band of variation.

To regulate outlet water pressure, a feedback connection from outlet water pressure to inlet water pressure was constructed as shown in Fig. 11. Run 35 was made with the connections and gains as shown in Fig. 11. The system was excited by a 10% increase in salt velocity on a 1-sec first-order lag. Figure 12 shows the results of this run. With other variables ignored the outlet pressure is very satisfactorily held within a range of 2 lb of steady state, and these small fluctuations damped out within 12 sec.

Figure 13 shows the circuitry for sending a feedback signal from the heat rate amplifier (482) to the throttle integrator (192). Also shown on that figure is the circuitry for inserting heat demand by way of integrator (52).

Runs 36, 37A, 37B, and 37C were conducted to find an appropriate feedback from heat rate to throttle in order to hold the heat rate stably on a selected value. [The value selected is determined by the output of (52). This output was held at

---

## Page 36

ORNL DWG. 68-13415

Fig. 11. Pressure Feedback Circuitry.

Fig. 12. Salt Velocity Change with Pressure Feedback (Run 35).

ORNL DWG. 68-13416

Fig. 13. Circuitry for Heat Rate, Heat Demand, and Throttle Feedback.

---

## Page 37

zero with FS3 open during these runs.] In these runs the gain in the feedback lags was varied as follows:

<table>
  <tr>
    <th>Run No.</th>
    <th>Setting-Pot 35<sub>2</sub></th>
    <th>Gain Pot 35<sub>2</sub> to (19<sub>2</sub>)</th>
  </tr>
  <tr>
    <td>36</td>
    <td>0.05</td>
    <td>10</td>
  </tr>
  <tr>
    <td>37A</td>
    <td>0.2</td>
    <td>1</td>
  </tr>
  <tr>
    <td>37B</td>
    <td>0.05</td>
    <td>1</td>
  </tr>
  <tr>
    <td>37C</td>
    <td>0.1</td>
    <td>1</td>
  </tr>
</table>

In each of these runs the system was excited when in steady state by increasing salt velocity by 10% on a 1-sec first-order lag. Figures 14, 15, 16, and 17 are the time tracer of Runs 36, 37A, 37B, and 37C respectively. Figure 14 shows a classical divergent oscillation caused by too much gain. Figures 15, 16, 17 are all fairly comparable showing reasonable stability over a broad range of gain. The pressure controller (Fig. 11) is still in the system, but there is a more lively variation in outlet pressure with the throttle control also present. Configuration 37C (Fig. 16) was chosen as a satisfactory compromise between heat rate and pressure control.

With pressure and heat-rate controls in, attention was turned to water outlet temperature. Figure 18 shows a feedback path connecting water outlet temperature T<sub>7</sub> (18<sub>2</sub>) to salt inlet temperature θ<sub>7</sub> (20<sub>3</sub>). Runs 38A and 38B were conducted with the following values set on the components in Fig. 18:

<table>
  <tr>
    <th>Run</th>
    <th>P29</th>
    <th>P13</th>
    <th>K</th>
    <th>Gain P29 to (20<sub>3</sub>)</th>
  </tr>
  <tr>
    <td>38A</td>
    <td>0.1</td>
    <td>0.0099</td>
    <td>10</td>
    <td>1</td>
  </tr>
  <tr>
    <td>38B</td>
    <td>0.1</td>
    <td>0.0990</td>
    <td>1</td>
    <td>1</td>
  </tr>
</table>

---

## Page 38

Fig. 14. Salt Velocity Change with Pressure and Throttle Feedback (Run 36).

Fig. 15. Salt Velocity Change with Pressure and Throttle Feedback (Run 37A).

---

## Page 39

Fig. 16. Salt Velocity Change with Pressure and Throttle Feedback (Run 37B).

Fig. 17. Salt Velocity Change with Pressure and Throttle Feedback (Run 37C).

---

## Page 40

ORNL DWG. 68-13417

![Block diagram showing circuitry for feedback from water outlet temperature to salt inlet temperature](https://i.imgur.com/3Q5z5QG.png)

Fig. 18. Circuitry for Feedback from Water Outlet Temperature to Salt Inlet Temperature.

The system was excited from design steady state in each of these runs with a 5% increase in heat demand (see Fig. 13) inserted at a ramp rate of 5%/min.

Figures 19 and 20 are the time traces of Runs 38A and 38B respectively.

Figure 19 shows an 8°F variation in water outlet temperature, completely unacceptable. Figure 20 shows a variation a shade over 1°F. This would be very nearly acceptable. However, the feedback circuitry does not reflect the very considerable time delay to the salt inlet temperature \( \theta_7 \) that would be caused by the presence of the reactor and the primary heat exchanger. (The pressure and throttle controls were present in these runs.)

Run 39A was like 38B except that the inlet salt temperature \( \theta_7 \) was inserted through a 10-sec first-order lag. Figure 21, which is the time trace, is oscillatory and diverging. Run 39B is like 39A but with feedback gain reduced to 1/10 its value in 39A. Further, the excitation was limited to a 3% heat demand increase.

Figure 22 shows the system now convergent but with an unacceptable oscillation.

In order to avoid the oscillation introduced by the time lag on \( \theta_7 \), it was determined to control the water outlet temperature by varying salt velocity. This makes possible a much quicker response. The salt velocity could then be returned to

---

## Page 41

Fig. 19.  Heat Demand Change with Water Outlet Temperature to Salt Inlet Temperature Feedback (Run 38A).

---

## Page 42

Fig. 20.  Heat Demand Change with Water Outlet Temperature to Salt Inlet Temperature Feedback (Run 38B).

Fig. 21.  Heat Demand Change with Water Outlet Temperature to Salt Inlet Temperature Lagged Feedback (Run 39A).

---

## Page 43

its normal value by the slower responding salt inlet temperature. Figure 23 shows the feedback circuitry used. In Run 40 this circuitry, along with the pressure and throttle controls of Figs. 11 and 13, was employed. Figure 24 is a trace of the run.

REFERENCES

1. ORNL General Engineering and Construction Division, Design Study of a Heat Exchange System for One MSBR Concept, ORNL-TM-1545 (Sept. 1967).

2. J. Kenneth Salisbury, Steam Turbines and their Cycles, Wiley, New York, 1950.

3. Steam, Its Generation and Use, 37th ed., Babcock and Wilcox Co., New York, 1955.

---

## Page 44

Fig. 22.  Heat Demand Change with Water Outlet Temperature to Salt Inlet Temperature Lagged Feedback (Run 39B).

Fig. 23.  Two-Stage Water Outlet Temperature Control Circuitry.

Fig. 24.  Heat Demand Change with Two-Stage Water Outlet Temperature and Control.

---

## Page 45

INTERNAL DISTRIBUTION

1. J. L. Anderson
2. S. J. Ball
3. H. F. Bauman
4. S. E. Beall
5. M. Bender
6. C. E. Bettis
7. E. S. Bettis
8. D. S. Billington
9. E. G. Bohlmann
10. C. J. Borkowski
11. G. E. Boyd
12. R. B. Briggs
13-17. O. W. Burke
18. N. E. Clapp
19-33. F. H. Clark
34. F. L. Culler, Jr.
35. S. J. Ditto
36. W. P. Eatherly
37. J. R. Engel
38. D. E. Ferguson
39. J. H. Frye, Jr.
40. W. R. Grimes
41. A. G. Grindell
42. P. H. Haubenreich
43. R. E. Helms
44. W. H. Jordan
45. P. R. Kasten
46. M. T. Kelley
47. T. W. Kerlin
48. H. T. Kerr
49. H. G. MacPherson
50. R. E. MacPherson
51. H. E. McCoy
52. H. F. Mc Duffie
53. J. R. McWherter
54. R. L. Moore
55. E. L. Nicholson
56. L. C. Oakes
57. R. W. Peelle
58. A. M. Perry
59. B. E. Prince
60-62. M. W. Rosenthal
63. Dunlap Scott
64. W. H. Sides
65. Moshe Siman-Tov
66. R. C. Steffy
67. R. S. Stone
68. J. R. Tallackson
69. R. E. Thoma
70. D. B. Trauger
71. A. M. Weinberg
72. J. R. Weir
73. M. E. Whatley
74. J. C. White
75. Gale Young
76-77. Central Research Library
78. Document Reference Section
79-81. Laboratory Records Department
82. Laboratory Records, ORNL R. C.
83. ORNL Patent Office
84-98. Division of Technical Information Extension
99. Laboratory and University Division, ORO

EXTERNAL DISTRIBUTION

100. T. W. Pickel, P.O. Box 2384, Station A, Champaign, Ill. 61820
101. C. K. Sanathanan, U. of Ill., Dept. Information Eng., Chicago, Ill. 60680

---

## Page 46

102. R. Vichnevetsky, Electronic Associates, Inc., P. O. Box 582, Princeton, N. J. 08541
103. Paul Wade, TVA, Bull Run Steam Plant, P. O. Box 2000, Clinton, Tenn. 37716