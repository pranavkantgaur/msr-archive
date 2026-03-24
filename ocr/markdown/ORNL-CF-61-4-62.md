# ORNL-CF-61-4-62



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
Operated by
UNION CARBIDE NUCLEAR COMPANY
Division of Union Carbide Corporation
Post Office Box X
Oak Ridge, Tennessee

DATE:        April 19, 1961
SUBJECT:     MSRE Preliminary Physics Report
TO:          Distribution
FROM:        C. W. Nestor, Jr.

Summary

This report is a compilation of the results of reactor physics calculations to date for the currently proposed MSRE core design. The core was assumed to consist of a homogeneous mixture of fuel salt and graphite, with 22.5 per cent of the core volume occupied by fuel; the salt composition was the currently proposed mixture of 70 mole per cent LiF, 23 mole per cent BeF2, 5 mole per cent ZrF4, 1 mole per cent ThF4, and UF4 as required for criticality. The calculated critical mole per cent, assuming 93.5 per cent U-235, is 0.2 mole per cent UF4; the associated inventory of U-235 in the circulating system is 49 kilograms. Mean core thermal flux is estimated to be 2.9 x 10^13 n/cm^2 sec with an associated mean power density of 3.9 watts/cm^3 for 10 megawatts total reactor power.

NOTICE

This document contains information of a preliminary nature and was prepared primarily for internal use at the Oak Ridge National Laboratory. It is subject to revision or correction and therefore does not represent a final report. The information is not to be abstracted, reprinted or otherwise given public dissemination without the approval of the ORNL patent branch, Legal and Information Control Department.

---

## Page 2

LEGAL NOTICE

This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe privately owned rights; or
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.
As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

---

## Page 3

MSRE PRELIMINARY PHYSICS REPORT

C. W. Nestor, Jr.

Introduction

The purposes of this report are to assemble the results of the reactor physics calculations which have been done concerning the currently proposed MSRE core design, and to point out the areas in which further work needs to be done. Estimates have been made of the reactor characteristics using the core model and calculation methods discussed in Reactor Model and Calculation Methods; these results are presented in Table 1 and discussed in Results. Consideration is given to the problems of fission product buildup, fuel salt and Xe-135 retention by the core graphite, and distortion of the core graphite under irradiation in Long-term Reactor Behavior. It should be emphasized that in some cases these results depend upon very scanty experimental data buttressed by many assumptions and that much more work remains to be done in this particular area.

Reactor Model and Calculation Methods

For the criticality calculations the reactor was assumed to be a bare right circular cylinder 27.7 inches in radius and 63 inches high; a radial extrapolation distance of 1 inch was added to simulate the effect of the fuel annulus and INOR-8 vessel, and an axial extrapolation distance of 3.5 inches was added to both ends to simulate the fuel salt contained in upper and lower heads of the vessel. The IBM-704 multigroup one-dimensional diffusion theory program GNU-II(1) was used for the calculations with the 34-group cross section library prepared for use in the thorium reactor evaluation program.2 The core was assumed to be a homogeneous mixture of 77.5 volume per cent graphite (density 1.90 gm/cm^3) and 22.5 volume per cent fuel salt, using the currently proposed mixture3 of 70 mole per cent LiF (99.997% Li7), 23 mole per cent BeF2, 5 mole per cent ZrF4, 1 mole per cent ThF4 and ~1 mole per cent UF4 (as required for criticality). The external circulating system volume was assumed to be 40 ft^3, which gave a ratio of total circulating system fuel volume to core fuel volume of 3.0. The temperature and concentration coefficients of reactivity were estimated from the output of the criticality search section of the GNU program, as previously described.4

Two-dimensional two-group flux calculations were done using the IBM-7090 program Equipoise-II(5) to obtain estimates of the power generated in the upper and lower heads of the vessel and in the fuel annulus surrounding the core. This program was also used in the estimation of the effects of graphite distortion on reactivity (see Long-term Reactor Behavior). Two-group constants were obtained from the output of the GNU program.

Results

The principal results are tabulated in Table 1.

---

## Page 4

Table 1. Reactor Physics Data for the MSRE

Shape                Right circular cylinder
Core size            Radius 27.7 inches, height 63 inches, volume 88 ft^3
Fuel volume fraction  .225
External fuel volume  40 ft^3
Total fuel volume/core fuel volume  3.02
Temperature          1200°F
Power                10 megawatts
Graphite density     1.90 gm/cm^3
Fuel salt composition:
<table>
  <tr>
    <th>component</th>
    <th>component</th>
    <th>mole percent</th>
  </tr>
  <tr>
    <td>LiF</td>
    <td></td>
    <td>70.6</td>
  </tr>
  <tr>
    <td>BeF_2</td>
    <td></td>
    <td>23.2</td>
  </tr>
  <tr>
    <td>ZrF_4</td>
    <td></td>
    <td>5.0</td>
  </tr>
  <tr>
    <td>ThF_4</td>
    <td></td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>(Clean critical) UF_4</td>
    <td></td>
    <td>0.21 (93.5% U^{235})</td>
  </tr>
</table>
Circulating system U^{235} inventory*  45 kg
Mean core thermal flux  2.9 \times 10^{13} n/cm^2 sec
Peak core thermal flux  7.4 \times 10^{13} n/cm^2 sec
Mean core power density  3.9 watts/cm^3
Peak core power density  10 watts/cm^3
Specific power  40 kw/kg of U + Th
Temperature coefficients of reactivity:
<table>
  <tr>
    <th>fuel salt</th>
    <th>graphite</th>
    <th></th>
  </tr>
  <tr>
    <td></td>
    <td></td>
    <td>- 3 \times 10^{-5}/°F</td>
  </tr>
  <tr>
    <td></td>
    <td></td>
    <td>- 6 \times 10^{-5}/°F</td>
  </tr>
</table>
U^{235} concentration coefficient, \( \frac{\delta k/k}{\delta C_{25}/C_{25}} \)  0.25
Equilibrium Xe^{135} \( \delta k/k \) (see Long-term Reactor Behavior)  1.3%
Equilibrium Sm \( \delta k/k \)  0.7%
Neutron lifetime  3 \times 10^{-4} sec
Per cent of fissions due to thermal neutrons  87
Fraction of power generated in core  0.96

* Addition of 2% poison raises critical mass by about 8%.

---

## Page 5

Long-Term Reactor Behavior

In the currently proposed MSRE core the fuel salt is in contact with the graphite moderator and some penetration of the graphite by gaseous fission products and by fuel salt will certainly occur. It is, however, extremely unclear at this time what the amounts of these penetrations will be, since there is no experimental data concerning the behavior of fuel salt, and fission products in contact with the proposed MSRE graphite. In addition, gaseous fission products will be stripped from the salt in the pump bowl by a helium sparge when the reactor is operating at power. Any calculation dealing with the effects of fuel and fission product retention is therefore based on assumptions of unknown reliability and should be regarded only as an estimate of possible behavior. Using a particular set of assumptions concerning fuel salt and fission product behavior, efficiency of stripping in the pump bowl and graphite properties, Spievak6 has calculated an equilibrium Xe-135 poison fraction (ratio of Xe-135 atoms destroyed by neutron absorption to fissions) of .0184; this represents a reactivity change (\( \delta k / k \)) of 1.3% and this value is quoted in Table 1. If all the fuel and Xe-135 were fixed in the core, the associated reactivity would be 4%; there is a relatively wide range of values which may result from apparently equally reasonable assumptions.

Under long-term irradiation it is known that graphite will change its dimensions. Since no irradiation experiments have been done with the proposed MSRE graphite, the situation with regard to long-term reactivity changes is unclear. Using the results of calculations of graphite distortion by Kinyon, it is estimated that the combined effects of graphite distortion and fission product buildup will amount to a reactivity decrease of 3.8% in one full power year's operation. These calculations were based on a single short-term experiment on a similar grade of graphite, not exposed to fuel salt; this result should therefore be regarded as only an estimate of possible behavior.

REFERENCES

1. C. L. Davis, J. M. Bookston, and B. E. Smith, GNU-II - A Multigroup One-Dimensional Diffusion Program for the IBM-704, General Motors Report GMR 101 (1957).

2. C. W. Nestor, Jr., Multigroup Neutron Cross Sections, ORNL CF-60-3-35 (March 15, 1960).

3. W. R. Grimes, Recommended Fuel for MSRE, letter of August 23, 1960.

4. C. W. Nestor, Jr., A Computational Survey of Some Graphite-Moderated Molten Salt Reactors, ORNL CF-61-3-98 (March 15, 1961).

5. T. B. Fowler and Melvin Tobias, Equipoise-2: A Two-Dimensional, Two-Group, Neutron-Diffusion Code for the IBM-7090 Computer, ORNL CF-60-11-67 (Nov. 21, 1960).

6. I. Spievak, Xenon Transport in MSRE Graphite, letter of Nov. 2, 1960, document MSR-60-28 (1960).

7. B. W. Kinyon, Effects of Graphite Shrinkage in MSRE Core, ORNL CF-60-9-10 (Sept. 2, 1960).

---

## Page 6

<table>
  <tr>
    <th colspan="3">Distribution</th>
  </tr>
  <tr>
    <td>1. MSRP Director's Office, 9204-1, Rm. 253</td>
    <td>50. R. J. Kedl</td>
    <td>101. D. C. Watkin</td>
  </tr>
  <tr>
    <td>2. G. M. Adamson</td>
    <td>51. G. W. Keilholtz</td>
    <td>102. A. M. Weinberg</td>
  </tr>
  <tr>
    <td>3. L. G. Alexander</td>
    <td>52. B. W. Kinyon</td>
    <td>103. J. H. Westsik</td>
  </tr>
  <tr>
    <td>4. S. E. Beall</td>
    <td>53. R. W. Knight</td>
    <td>104. L. V. Wilson</td>
  </tr>
  <tr>
    <td>5. L. L. Bennett</td>
    <td>54. M. I. Lundin</td>
    <td>105. C. E. Winters</td>
  </tr>
  <tr>
    <td>6. C. E. Bettis</td>
    <td>55. H. G. MacPherson</td>
    <td>106. C. H. Wodtke</td>
  </tr>
  <tr>
    <td>7. E. S. Bettis</td>
    <td>56. W. D. Manly</td>
    <td>107-108. Library, 9204-1</td>
  </tr>
  <tr>
    <td>8. D. S. Billington</td>
    <td>57. E. R. Mann</td>
    <td>109-110. Central Research Library</td>
  </tr>
  <tr>
    <td>9. F. F. Blankenship</td>
    <td>58. W. B. McDonald</td>
    <td>111-112. Document Reference Library</td>
  </tr>
  <tr>
    <td>10. A. L. Boch</td>
    <td>59. C. K. McGlothlan</td>
    <td>113-115. Laboratory Records</td>
  </tr>
  <tr>
    <td>11. S. E. Bolt</td>
    <td>60. E. C. Miller</td>
    <td>116. ORNL-RC</td>
  </tr>
  <tr>
    <td>12. C. J. Borkowski</td>
    <td>61. J. W. Miller</td>
    <td></td>
  </tr>
  <tr>
    <td>13. W. L. Breazeale</td>
    <td>62. R. L. Moore</td>
    <td></td>
  </tr>
  <tr>
    <td>14. E. J. Breeding</td>
    <td>63. J. C. Moyers</td>
    <td></td>
  </tr>
  <tr>
    <td>15. F. R. Bruce</td>
    <td>64. E. A. Nephew</td>
    <td></td>
  </tr>
  <tr>
    <td>16. O. W. Burke</td>
    <td>65-66. C. W. Nestor</td>
    <td>EXTERNAL</td>
  </tr>
  <tr>
    <td>17. D. O. Campbell</td>
    <td>67. T. E. Northup</td>
    <td>117. D. H. Groelsema, AEC, Washington</td>
  </tr>
  <tr>
    <td>18. R. S. Carlsmit</td>
    <td>68. W. R. Osborn</td>
    <td>118. F. P. Self, AEC, ORO</td>
  </tr>
  <tr>
    <td>19. W. L. Carter</td>
    <td>69. L. F. Parsly</td>
    <td>119-133. TISE-AEC</td>
  </tr>
  <tr>
    <td>20. R. A. Charpie</td>
    <td>70. P. Patriarca</td>
    <td></td>
  </tr>
  <tr>
    <td>21. R. D. Cheverton</td>
    <td>71. H. R. Payne</td>
    <td></td>
  </tr>
  <tr>
    <td>22. H. C. Cladborne</td>
    <td>72. A. M. Perry</td>
    <td></td>
  </tr>
  <tr>
    <td>23. W. G. Cobb</td>
    <td>73. W. B. Pike</td>
    <td></td>
  </tr>
  <tr>
    <td>24. J. A. Conlin</td>
    <td>74. P. H. Pitkanen</td>
    <td></td>
  </tr>
  <tr>
    <td>25. W. H. Cook</td>
    <td>75. C. A. Preskitt</td>
    <td></td>
  </tr>
  <tr>
    <td>26. G. A. Cristy</td>
    <td>76. B. E. Prince</td>
    <td></td>
  </tr>
  <tr>
    <td>27. J. L. Crowley</td>
    <td>77. R. E. Ramsey</td>
    <td></td>
  </tr>
  <tr>
    <td>28. F. L. Culler</td>
    <td>78. M. Richardson</td>
    <td></td>
  </tr>
  <tr>
    <td>29. J. G. Delene</td>
    <td>79. R. C. Robertson</td>
    <td></td>
  </tr>
  <tr>
    <td>30. D. A. Douglas</td>
    <td>80. T. K. Roche</td>
    <td></td>
  </tr>
  <tr>
    <td>31. E. P. Epler</td>
    <td>81. T. H. Row</td>
    <td></td>
  </tr>
  <tr>
    <td>32. W. K. Ergen</td>
    <td>82. H. W. Savage</td>
    <td></td>
  </tr>
  <tr>
    <td>33. W. H. Ford</td>
    <td>83. D. Scott</td>
    <td></td>
  </tr>
  <tr>
    <td>34. T. B. Fowler</td>
    <td>84. W. L. Scott</td>
    <td></td>
  </tr>
  <tr>
    <td>35. A. P. Fraas</td>
    <td>85. O. Sisman</td>
    <td></td>
  </tr>
  <tr>
    <td>36. J. H. Frye</td>
    <td>86. G. M. Slaughter</td>
    <td></td>
  </tr>
  <tr>
    <td>37. C. H. Gebbard</td>
    <td>87. A. N. Smith</td>
    <td></td>
  </tr>
  <tr>
    <td>38. W. R. Gall</td>
    <td>88. P. G. Smith</td>
    <td></td>
  </tr>
  <tr>
    <td>39. R. B. Gallaher</td>
    <td>89. I. Spiewak</td>
    <td></td>
  </tr>
  <tr>
    <td>40. D. R. Gilfillan</td>
    <td>90. J. A. Swartout</td>
    <td></td>
  </tr>
  <tr>
    <td>41. W. R. Grimes</td>
    <td>91. R. W. Swindeman</td>
    <td></td>
  </tr>
  <tr>
    <td>42. A. G. Grindell</td>
    <td>92. A. Taboada</td>
    <td></td>
  </tr>
  <tr>
    <td>43. C. S. Harrill</td>
    <td>93. J. R. Tallackson</td>
    <td></td>
  </tr>
  <tr>
    <td>44. E. C. Hise</td>
    <td>94. M. L. Tobias</td>
    <td></td>
  </tr>
  <tr>
    <td>45. H. W. Hoffman</td>
    <td>95. D. B. Treuger</td>
    <td></td>
  </tr>
  <tr>
    <td>46. P. P. Holz</td>
    <td>96. Marina Teagaris</td>
    <td></td>
  </tr>
  <tr>
    <td>47. L. N. Howell</td>
    <td>97. W. C. Ulrich</td>
    <td></td>
  </tr>
  <tr>
    <td>48. W. H. Jorden</td>
    <td>98. R. Van Winkle</td>
    <td></td>
  </tr>
  <tr>
    <td>49. P. R. Kasten</td>
    <td>99. D. R. Vondy</td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>100. D. W. Vroom</td>
    <td></td>
  </tr>
</table>