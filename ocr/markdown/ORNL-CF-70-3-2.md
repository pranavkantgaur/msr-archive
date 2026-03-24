# ORNL-CF-70-3-2



---

## Page 1

DATE: March 2, 1970

SUBJECT: Calculation of Stresses During a Thermal Transient in a MSBR Outlet Nozzle

TO: Distribution

FROM: J. L. Spoomaker*

ABSTRACT

Information is given about the thermal stresses developed in the outlet nozzles of a reactor vessel for a 1000 Mw(e) Molten-Salt Breeder Reactor for several step changes in the salt temperature. Calculation of the temperature distributions, as well as of the stresses, was carried out by finite element computer programs. Step temperature changes of 1300 to 1400°F, 1300 to 1600°F, 1300 to 1800°F, 1300 to 1200°F, and 1300 to 1100°F were considered. For each step change the number of cycles to failure was estimated and an estimation of whether or not gross cyclic yielding would occur was made.

*On assignment to ORNL from Delft Technological University, The Netherlands, under a fellowship program sponsored by the Dutch Government.

NOTICE This document contains information of a preliminary nature and was prepared primarily for internal use at the Oak Ridge National Laboratory. It is subject to revision or correction and therefore does not represent a final report. The information is only for official use and no release to the public shall be made without the approval of the Legal and Information Control Department of Union Carbide Corporation, Nuclear Division.

---

## Page 2

CONTENTS

ABSTRACT ................................................................. 1
LIST OF FIGURES .......................................................... 5
NOMENCLATURE ............................................................. 9
1. INTRODUCTION .......................................................... 11
2. DESCRIPTION OF CONFIGURATION AND FINITE ELEMENT IDEALIZATION ......................... 12
    2.1. Configuration .................................................. 12
    2.2. Finite Element Mesh ............................................. 12
3. TEMPERATURE DISTRIBUTION CALCULATIONS .................................. 13
4. STRESS ANALYSIS ..................................................... 14
    4.1. General Remarks ................................................ 14
    4.2. Evaluation of Stresses ......................................... 14
5. RESULTS OF STRESS COMPUTATIONS ....................................... 17
    5.1. Steady-State Condition ......................................... 17
    5.2. Step Change 1300 - 1400°F ..................................... 17
    5.3. Step Change 1300 - 1600°F ..................................... 18
    5.4. Step Change 1300 - 1800°F ..................................... 18
    5.5. Step Change 1300 - 1200°F ..................................... 19
    5.6. Step Change 1300 - 1100°F ..................................... 20
6. CONCLUSIONS .......................................................... 20
7. REFERENCES ........................................................... 21
8. ACKNOWLEDGEMENTS .................................................... 22
9. FIGURES .............................................................. 23

---

## Page 3

LIST OF FIGURES

Fig. 1. MSBR Reactor Vessel Flow Schematic.
Fig. 2. MSBR Reactor Vessel Simplified Outlet Configuration.
Fig. 3. MSBR Reactor Vessel Simplified Outlet Nozzle Detail.
Fig. 4. Plot of the Outline of the Configuration.
Fig. 5. Subplot of the Element Idealization (Pipe Region).
Fig. 6. Subplot of the Element Idealization (Intersection Region).
Fig. 7. Subplot of the Element Idealization (Nozzle Wall Region).
Fig. 8. Subplot of the Element Idealization (Flat Plate).
Fig. 9. Design Fatigue Strength, S_a, for Ni-Mo-Cr Alloy.
Fig. 10. Various Criteria for the Determination of the Design Stresses for INOR-8.
Fig. 11. Temperature Distribution Across Section A-A in the Steady-State Condition.
Fig. 12. Temperature Distribution Across Section B-B in the Steady-State Condition.
Fig. 13. Temperature Distribution Across Section C-C in the Steady-State Condition.
Fig. 14. Temperature Distribution Across Section D-D in the Steady-State Condition.
Fig. 15. Temperature Distribution Across Section E-E in the Steady-State Condition.
Fig. 16. Temperature Distribution Across Section F-F in the Steady-State Condition.
Fig. 17. Stress Distribution Across Section A-A in the Steady-State Condition.
Fig. 18. Stress Distribution Across Section B-B in the Steady-State Condition.
Fig. 19. Stress Distribution Across Section C-C in the Steady-State Condition.
Fig. 20. Stress Distribution Across Section D-D in the Steady-State Condition.
Fig. 21. Stress Distribution Across Section E-E in the Steady-State Condition.
Fig. 22. Temperature Distribution Across Section A-A After the Step Change 1300 - 1400°F.
Fig. 23. Temperature Distribution Across Section B-B After the Step Change 1300 - 1400°F.
Fig. 24. Temperature Distribution Across Section C-C After the Step Change 1300 - 1400°F.

---

## Page 4

Fig. 25. Temperature Distribution Across Section D-D After the Step Change 1300 – 1400°F.
Fig. 26. Temperature Distribution Across Section E-E After the Step Change 1300 – 1400°F
Fig. 27. Stress Distribution Across Section A-A After the Step Change 1300 – 1400°F.
Fig. 28. Stress Distribution Across Section B-B After the Step Change 1300 – 1400°F.
Fig. 29. Stress Distribution Across Section C-C After the Step Change 1300 – 1400°F.
Fig. 30. Stress Distribution Across Section D-D After the Step Change 1300 – 1400°F.
Fig. 31. Stress Distribution Across Section E-E After the Step Change 1300 – 1400°F.
Fig. 32. Temperature Distribution Across Section A-A After the Step Change 1300 – 1600°F.
Fig. 33. Temperature Distribution Across Section B-B After the Step Change 1300 – 1600°F.
Fig. 34. Temperature Distribution Across Section C-C After the Step Change 1300 – 1600°F.
Fig. 35. Temperature Distribution Across Section D-D After the Step Change 1300 – 1600°F.
Fig. 36. Temperature Distribution Across Section E-E After the Step Change 1300 – 1600°F.
Fig. 37. Stress Distribution Across Section A-A After the Step Change 1300 – 1600°F.
Fig. 38. Stress Distribution Across Section B-B After the Step Change 1300 – 1600°F.
Fig. 39. Stress Distribution Across Section C-C After the Step Change 1300 – 1600°F.
Fig. 40. Stress Distribution Across Section D-D After the Step Change 1300 – 1600°F.
Fig. 41. Stress Distribution Across Section E-E After the Step Change 1300 – 1600°F.
Fig. 42. Temperature Distribution Across Section A-A After the Step Change 1300 – 1800°F.
Fig. 43. Temperature Distribution Across Section B-B After the Step Change 1300 – 1800°F.
Fig. 44. Temperature Distribution Across Section C-C After the Step Change 1300 – 1800°F.
Fig. 45. Temperature Distribution Across Section D-D After the Step Change 1300 – 1800°F.

---

## Page 5

Fig. 46. Temperature Distribution Across Section E-E After the Step Change 1300 - 1800°F.
Fig. 47. Stress Distribution Across Section A-A After the Step Change 1300 - 1800°F.
Fig. 48. Stress Distribution Across Section B-B After the Step Change 1300 - 1800°F.
Fig. 49. Stress Distribution Across Section C-C After the Step Change 1300 - 1800°F.
Fig. 50. Stress Distribution Across Section D-D After the Step Change 1300 - 1800°F.
Fig. 51. Stress Distribution Across Section E-E After the Step Change 1300 - 1800°F.
Fig. 52. Temperature Distribution Across Section A-A After the Step Change 1300 - 1200°F.
Fig. 53. Temperature Distribution Across Section B-B After the Step Change 1300 - 1200°F.
Fig. 54. Temperature Distribution Across Section C-C After the Step Change 1300 - 1200°F.
Fig. 55. Temperature Distribution Across Section D-D After the Step Change 1300 - 1200°F.
Fig. 56. Temperature Distribution Across Section E-E After the Step Change 1300 - 1200°F.
Fig. 57. Stress Distribution Across Section A-A After the Step Change 1300 - 1200°F.
Fig. 58. Stress Distribution Across Section B-B After the Step Change 1300 - 1200°F.
Fig. 59. Stress Distribution Across Section C-C After the Step Change 1300 - 1200°F.
Fig. 60. Stress Distribution Across Section D-D After the Step Change 1300 - 1200°F.
Fig. 61. Stress Distribution Across Section E-E After the Step Change 1300 - 1200°F.
Fig. 62. Temperature Distribution Across Section A-A After the Step Change 1300 - 1100°F.
Fig. 63. Temperature Distribution Across Section B-B After the Step Change 1300 - 1100°F.
Fig. 64. Temperature Distribution Across Section C-C After the Step Change 1300 - 1100°F.
Fig. 65. Temperature Distribution Across Section D-D After the Step Change 1300 - 1100°F.
Fig. 66. Temperature Distribution Across Section E-E After the Step Change 1300 - 1100°F.

---

## Page 6

Fig. 67.  Stress Distribution Across Section A-A After the Step Change 1300 - 1100°F.
Fig. 68.  Stress Distribution Across Section B-B After the Step Change 1300 - 1100°F.
Fig. 69.  Stress Distribution Across Section C-C After the Step Change 1300 - 1100°F.
Fig. 70.  Stress Distribution Across Section D-D After the Step Change 1300 - 1100°F.
Fig. 71.  Stress Distribution Across Section E-E After the Step Change 1300 - 1100°F.

---

## Page 7

NOMENCLATURE

E      Modulus of elasticity
B      Biot's number
S_a    Allowable elastically calculated stress amplitude
S_alt  Amplitude of stress fluctuation
S_y    Uniaxial yield strength
α      Coefficient of thermal expansion
θ      Temperature
Δθ     Temperature difference
ν      Poisson's ratio
σ_r    Radial stress
σ_θ    Circumferential stress
σ_z    Axial stress
σ_rz   Shear stress
σ_min  Minimum stress in meridional plane
σ_max  Maximum stress in meridional plane
σ_s    Surface stress

---

## Page 8

1. INTRODUCTION

In a MSBR of 1000 Mw(e) the salt enters at a temperature of 1050°F and will rise about 250°F as it passes the core. Under normal conditions it is assumed that the salt temperature in and around the outlet nozzle will be at 1300°F.

There are, however, circumstances in which the salt from the core changes rapidly in temperature. Shortly after such a change, high temperature gradients, and hence high thermal stresses, will occur near the inner surface of the outlet nozzle and the connected pipe. Because the heat dissipates through the structure, discontinuity stresses are also produced at the intersection of the pipe and the nozzle since the nozzle is relatively thick in comparison with the pipe.

Information about the structural damage produced by rapid changes in salt temperature is needed for the design of a MSBR. Consequently, the thermal stresses were computed after five different step changes in salt temperature. The step changes were:

<table>
  <tr>
    <th>Downward</th>
    <th>Upward</th>
  </tr>
  <tr>
    <td>1300 - 1200°F</td>
    <td>1300 - 1400°F</td>
  </tr>
  <tr>
    <td>1300 - 1100°F</td>
    <td>1300 - 1600°F</td>
  </tr>
  <tr>
    <td></td>
    <td>1300 - 1800°F</td>
  </tr>
</table>

It was assumed that these transients would not last longer than 10 seconds, since measures could be taken in that amount of time to bring the salt temperature back to normal. The time at which the highest surface and discontinuity stresses would occur was determined by a number of stress computations at different time points for the step change 1300 - 1600°F. From the results of these computations at 1, 3, 5, 7, and 9 seconds, it was learned that the highest surface stresses in the pipe occur at about 1 second, and in the nozzle wall they occur at about 9 seconds. The highest discontinuity stresses occur at about 9 seconds.

Since the temperature distributions were similar for all step changes, and since the differences between the stresses produced at 1 and 3 seconds and at 7 and 9 seconds were not large, computations were carried out only at 1 and 9 seconds for the remaining step changes.

---

## Page 9

With the results obtained from the stress computations, estimates were made of the number of cycles to failure for each condition. A judgement was also made regarding the likelihood of gross cyclic yielding at the intersection between the pipe and the nozzle.

2. DESCRIPTION OF CONFIGURATION AND FINITE ELEMENT IDEALIZATION

2.1. Configuration

The outlet nozzles are attached to a cylindrical vessel about 22 ft in diameter. The diameter of the outlet nozzles at the connection is 23 in. (Fig. 1). Most of the salt flows directly from the inlet through the core to the outlet nozzles, but some salt from the inlet flows through the gap between the cylindrical wall and the reflector (see Fig. 2).

Since the highest stresses expected are due to thermal loading, the nozzles were considered to be attached to a flat plate rather than to a cylindrical shell. With this simplification it was possible to consider an axisymmetric problem for the thermal loading. Since the vessel diameter to nozzle diameter ratio is about 12:1, the results were expected to be reasonably accurate.

The configuration, as shown in Fig. 3, was extended as far as possible in order to approximate the real situation. The flat plate was taken sufficiently large for the degree of restraint against thermal expansion to closely approximate that of the cylindrical wall. The criterion for the length of the connected pipe was that the discontinuity stresses should be damped out to 10% at the end of the pipe.

2.2. Finite Element Mesh

The configuration shown in Fig. 3 was divided into a number of triangular ring elements. A fine mesh was taken in regions where high stresses were expected. Although for the calculation of the temperature distribution the mesh in some regions was finer than necessary, the same mesh was used as for the stress analysis.

Plots and subplots of the mesh are given in Figs. 4 through 8.

---

## Page 10

3. TEMPERATURE DISTRIBUTION CALCULATIONS

The determination of the temperature distribution was carried out by a finite element computer program.1 The program calculates the temperature of the nodal points situated at the vertices of the elements into which the body has been divided. The temperature of the centroid of an element is obtained by taking the average of the temperatures of the nodal points. The difference of the centroid temperature and a reference temperature is multiplied by the coefficient of thermal expansion, and the resulting numbers are the input data for the SAFE-PCRS stress analysis program.2,3

The following simplifications were made for these calculations:
1. The problem is axisymmetric.
2. Under normal conditions, the salt temperature is at 1300°F.
3. The temperature of the salt in the gap between the wall and the reflector does not change.
4. Except along boundaries where the configuration is in contact with the salt, it was assumed to be insulated.
5. The material properties are temperature independent.

The material properties used are:
    Conductivity coefficient:    12.7 Btu/hr-ft-F
    Heat capacity:                75.8 Btu-ft^3-F

The film coefficients are:
    In the nozzle:                1600 Btu/hr-ft^2-F
    In the gap:                   150 Btu/hr-ft^2-F

The heat source strengths due to gamma radiation are:
    Perpendicular to nozzle wall: 27.4 exp (-0.818x) Btu/hr-in.^3
    Perpendicular to vessel wall: 30.2 exp (-0.818x) Btu/hr-in.^3,
where x is the distance, in inches, from the wall. Although the intensity of the gamma radiation changes during a transient, this effect was not taken into account, since the time considered was relatively short.

The steady-state temperature distribution was first calculated because it was not uniform due to the internal heat generation.

---

## Page 11

4. STRESS ANALYSIS

4.1. General Remarks

The stress computations were carried out by a stress analysis finite element computer program which determines the elastic stresses in an axisymmetric body. Where the value of the "stress" exceeds the yield strength, the results from these computations must be interpreted as strain times Young's modulus. Further discussion will be in terms of stress, since the fatigue curves and Section III of the ASME Boiler and Pressure Vessel Code are based on these elastically calculated stresses.

As already mentioned, in the first 10 seconds after the step change in the salt temperature, high local surface stresses and high bending stresses will occur. The surface stresses are high in the pipe and the nozzle wall, while the bending stresses are dominant in the intersection between the pipe and the nozzle. The stresses in these regions develop as follows:

1. The Pipe. This rather thin and flexible part of the structure changes rapidly in temperature. The highest surface stresses occur here in the first seconds after the step change. These stresses quickly decrease because of the dissipation of heat.

2. The Nozzle Wall. This is a relatively thick and stiff part of the structure and thus does not change as rapidly in temperature as does the pipe. At 9 seconds after the step change, a region only 0.5 in. deep is at a significantly different temperature from that in the steady-state condition. The highest surface stresses occur at this time.

3. The Intersection. Due to the difference in thermal expansion between the pipe and the nozzle wall, high bending stresses occur here. These stresses are classified as discontinuity stresses and can cause cyclic yielding. The stresses produced by the pressure loading are also of interest here.

4.2. Evaluation of Stresses

The stresses obtained by the finite element calculations were \( \sigma_r, \sigma_z, \sigma_\theta, \sigma_{rz}, \sigma_{\min}, \) and \( \sigma_{\max} \) in each element. These stresses are assumed

---

## Page 12

to be constant within each element. Especially where steep thermal gradients occur, the actual stresses vary significantly across an element and the type of element (constant stress) which was used will not give very accurate results unless a very fine mesh is employed. Higher order elements or a finer mesh near the inside surface of the nozzle would improve the results. For practical reasons these solutions were not applied. According to Zienkiewicz (page 35, Ref. 4) the calculated stresses should be assigned to the centroids of the elements.

For a section consisting of a row of elements, it is then possible to plot the stress components at the centroids against the radius of these centroids. The curve through these plotted points then gives a reasonable approximation of the stress distribution through the wall in that section.

An approximation expression given by Manson\(^5\) enables us to check the highest surface stress in the pipe and the nozzle wall. This expression, which takes the Biot number into account, has the form

\[
\sigma_s = \frac{E \Delta \theta}{1 - \nu} \left[ \frac{1}{1.35 + \frac{3.25}{B} - 0.5 \, e^{-16/B}} \right],
\]

and gives the maximum surface stress due to a step change in fluid temperature on one side of a thin restrained flat plate. This case is essentially the same as a thin, infinitely long, cylindrical shell. Generally, there was good agreement when the stresses in the steady-state condition at the surface were taken into account.

For the evaluation of the stresses it was necessary to use a strength theory since a triaxial stress condition existed. Because of its accepted use in Section III of the ASME Code, the maximum shear theory was used. The stress intensity was thus determined by taking the largest algebraic difference between any of the two principal stresses at a point. Since the thickness of the pipe and the nozzle wall was small in comparison with the diameter of the nozzle, \( \sigma_r \) was expected to be small. From the results of the stress computations it was found that \( \sigma_r \) was small throughout the wall. Since \( \sigma_r \) is equal to zero at the surface, it was set equal to zero everywhere. With this simplification the stress intensity was just the highest stress component in absolute value.

---

## Page 13

The high local surface stresses were considered to be peak stresses which could damage the surface by fatigue cracking. For the evaluation of these stresses the amplitude of the stress fluctuation must be determined. This amplitude was found by taking the algebraic difference between the highest occurring surface stress in the structure and the surface stress in the steady-state condition for the same spot. The amplitude of the stress fluctuation was then half the difference of the stresses. The mean stress and hold-time effects were not taken into account because they were of no significance for the cases considered. The number of cycles to failure for each step change was determined from the fatigue curves in Fig. 9.

The evaluation of the bending stresses in the intersection between the pipe and the nozzle was more complicated. In addition to the thermal loading, the pressure loading should be taken into account. The internal pressure in the nozzle was, however, low (14 psig), and hence the effect of this loading was not expected to be significant. In order to determine the order of magnitude of the stresses produced by the pressure loading, a simplified calculation was carried out. For this calculation it was assumed that the pressure in the pipe was 30 psig and that the radial stress at the edge of the plate was equal to the circumferential stress in the vessel wall for the same internal pressure. A higher pressure than 14 psig was taken since no end plate (causing an axial membrane stress in the nozzle) was added to the configuration. The end plate was neglected since the relatively thin flat plate behaves differently from a cylindrical shell. It was found, from this calculation, that the stress intensity in nearly the entire intersection was lower than 1 ksi. The error in the determination of the thermal stresses was several times larger than this, and hence the stresses produced by the pressure loading were neglected.

In order to estimate whether or not serious cyclic yielding would occur in the intersection, it was determined over what percentage of the section a higher stress intensity than \(2S_y\) occurs, where \(S_y\) is the yield strength and is given in Fig. 10 as a function of temperature.

---

## Page 14

5. RESULTS OF STRESS COMPUTATIONS

In this chapter the results of the stress computations for different conditions are presented. From these results estimates of the number of cycles to failure have been made, and also it has been determined, for each condition, whether or not gross cyclic yielding might occur.

The temperature distributions presented have been obtained by plotting the nodal point values against the distance from the centerline. The procedure by which the stress distributions were obtained was described in Chapter 4. The stress component presented for each section is the highest component occurring there, and since \( \sigma_r \) has been set equal to zero this stress component is also the stress intensity.

5.1. Steady-State Condition

The temperature distributions through the wall at sections A-A, B-B, C-C, D-D, E-E, and F-F are presented in Figs. 11 through 16, respectively. The stress distributions through the wall in the first five sections are shown in Figs. 17 through 21.

These stress distributions are necessary to determine the amplitude of the stress fluctuation for the other conditions.

5.2. Step Change 1300 - 1400°F

The temperature distributions through the wall at sections A-A, B-B, C-C, D-D, and E-E are presented in Figs. 22 through 26, respectively. The stress distributions in the same sections are shown in Figs. 27 through 31.

The surface stress that gives the highest amplitude of stress fluctuation occurs in section D-D, and at this spot we have:

The circumferential stress:      -21 ksi
The surface temperature:           1380°F
The circumferential stress in the steady-state condition:  7 ksi
The amplitude of the stress fluctuation: 14 ksi

From the fatigue curves in Fig. 9 we find that fatigue cracking is unlikely for this condition.

---

## Page 15

For section B-B, where the highest discontinuity stresses occur, we have at 9 seconds after the step change:

    The average temperature:        1350°F
    The yield strength at 1350°F:   20 ksi

From the stress distribution in Fig. 28 we find that no yielding will occur.

5.3. Step Change 1300 - 1600°F

The temperature distributions through the wall in sections A-A, B-B, C-C, D-D, and E-E are presented in Figs. 32 through 36, respectively. The stress distributions in the same sections are shown in Figs. 37 through 41.

The surface stress that gives the highest amplitude of the stress fluctuation occurs in section D-D, and at this spot we have:

    The circumferential stress:      -70 ksi
    The surface temperature:          1540°F
    The circumferential stress in the steady-state condition:  7 ksi
    The amplitude of the stress fluctuation:  38.5 ksi

From the fatigue curves in Fig. 9 we find that the number of cycles to failure might be as low as 90.

For section B-B, where the highest discontinuity stresses occur, we have, at 9 seconds after the step change:

    The average temperature:        1450°F
    The yield strength at 1450°F:   20 ksi

From the stress distribution in Fig. 38 we find that the stress intensity is higher than 2S_y in about 30% of this section. It can thus be suspected that gross cyclic yielding might occur in this section.

5.4. Step Change 1300 - 1800°F

The temperature distributions through the wall in sections A-A, B-B, C-C, D-D, and E-E are presented in Figs. 42 through 46, respectively. The stress distributions in the same sections are shown in Figs. 47 through 51.

The surface stress that gives the highest amplitude of the stress fluctuation occurs in section D-D, and at this spot we have:

---

## Page 16

The circumferential stress:      -118 ksi
The surface temperature:           1700°F
The circumferential stress in the steady-state condition:    7 ksi
The amplitude of the stress fluctuation:   62.5 ksi

There are presently no fatigue data available for 1700°F, but since S_{alt} is very high it is estimated that cracking might occur after only one or two cycles.

For section B-B, where the highest discontinuity stresses occur, we have, at 9 seconds after the step change:

    The average temperature:           1550°F
    The yield strength at 1550°F:      20 ksi

From the stress distribution in Fig. 48 we find that the stress intensity is higher than 2S_y in about 55% of this section. It can be concluded that gross cyclic yielding will occur for this condition.

5.5. Step Change 1300 - 1200°F

The temperature distributions through the wall in sections A-A, B-B, C-C, D-D, and E-E are presented in Figs. 52 through 56, respectively. The stress distributions in the same sections are shown in Figs. 57 through 61.

The surface stress that gives the highest amplitude of the stress fluctuation occurs in section D-D, and at this spot we have:

    The circumferential stress:      34 ksi
    The surface temperature:           1225°F
    The circumferential stress in the steady-state condition:    7 ksi
    The amplitude of the stress fluctuation:   13.5 ksi

From the fatigue curves in Fig. 9 we find that fatigue cracking is unlikely for this condition.

For section B-B, where the highest discontinuity stresses occur, we have, at 9 seconds after the step change:

    The average temperature:           1250°F
    The yield strength at 1250°F:      20 ksi

From the stress distribution in Fig. 58 we find that no yielding will occur at the intersection.

---

## Page 17

5.6. Step Change 1300 - 1100°F

The temperature distribution through the wall in sections A-A, B-B, C-C, D-D, and E-E are presented in Figs. 62 through 66, respectively. The stress distributions in the same sections are shown in Figs. 67 through 71.

The surface stress that gives the highest amplitude of the stress fluctuation occurs in section D-D, and at this spot we have:

    The circumferential stress:      58 ksi
    The surface temperature:         1145°F
    The circumferential stress in the steady-state condition: 7 ksi
    The amplitude of the stress fluctuation: 25.5 ksi

From the fatigue curves in Fig. 9 we find that the number of cycles to failure might be as low as \(2 \times 10^5\).

For section B-B, where the highest discontinuity stresses occur, we have, at 9 seconds after the step change:

    The average temperature:         1220°F
    The yield strength at 1220°F:    20 ksi

From the stress distribution in Fig. 68 we find that the stress intensity is higher than \(2S_y\) in about 10% of this section. It can be concluded that no gross cyclic yielding will occur for this condition.

6. CONCLUSIONS

From the results of the stress calculations it was found that:

1. A step change of 100°F in the salt temperature upward or downward will not cause any damage to the configuration.

2. The step change 1300 - 1100°F might possibly cause fatigue cracking after a large number of cycles, but no gross cyclic yielding would occur.

3. A step change from 1300 - 1600°F would cause fatigue cracking after about 90 cycles and gross cyclic yielding might occur in the intersection between the pipe and the nozzle.

4. The step change 1300 - 1800°F is likely to cause cracks after a very few cycles and gross cyclic yielding will occur in the intersection between the nozzle and the pipe.

---

## Page 18

7. REFERENCES

1. J. L. Spoomaker, "Application of the Finite Element Method to the Computation of Temperature Distributions in Axisymmetric Bodies," USAEC Report ORNL-TM-2894, Oak Ridge National Laboratory (to be published).

2. Y. R. Rashid, "Finite Element Analysis of Axisymmetric Composite Structures," USAEC Report GA-6303, General Atomic, June 4, 1965.

3. D. C. Cornell, "SAFE-PCRS - A Computer Program for the Stress Analysis of Composite Bodies of Revolution, Input Instructions," USAEC Report GA-6588, General Atomic, August 1, 1965.

4. O. C. Zienkiewicz, The Finite Element Method in Structural and Continuum Mechanics, McGraw-Hill, 1967.

5. D. J. Lewis, E. J. Chubb, and H. A. Money, "Factors Affecting Thermal Stress in a Power Plant," International Conference on Thermal Stresses and Thermal Fatigue, Berkeley Nuclear Laboratories, September 23-26, 1969.

---

## Page 19

8. ACKNOWLEDGEMENTS

The author wishes to express his appreciation to R. B. Briggs of the Director's Division for his overall direction and guidance. Members of the Reactor Division Design Department, including J. R. McWherter, C. W. Collins, W. K. Furlong, and H. A. McLain, supplied the necessary MSBR information and made helpful suggestions. Finally, the author acknowledges the help of J. M. Corum of the Reactor Division Applied Mechanics Section in performing the stress analyses and evaluating the results, and of W. G. Dodge of the Applied Mechanics Section in writing the heat conduction computer program.

---

## Page 20

9. FIGURES

---

## Page 21

ORNL-DWG 70-2354

$22 FT DIA.

OUTLET (4)
1300° F

INLET
1050° F.

Fig. 1. MSBR Reactor Vessel Flow Schematic.

---

## Page 22

ORNL-DWG 70-2355

20 IN. DIA.

19 IN. DIA.

1/4 IN. CLEARANCE

Fig. 2. MSBR Reactor Vessel Simplified Outlet Configuration.

---

## Page 23

27

ORNL-DWG 70-2356

2 IN.  5 IN.  1/4 R  2 IN.
1/2 R
19 IN. I. D.
20 IN. O. D.
30°  1/4 R

Fig. 3.  MSBR Reactor Vessel Simplified Outlet Nozzle Detail.

---

## Page 24

MSBR OUTLET NOZZLE (SIMPLIFIED VERSION)

Distance from end of pipe (inches)

Radius (inches)

Fig. 4. Plot of the Outline of the Configuration.

---

## Page 25

MSBR OUTLET NOZZLE (SIMPLIFIED VERSION)

Distance from end of pipe (inches)

Radius (inches)

SECTION A-A

Fig. 5. Subplot of the Element Idealization (Pipe Region).

---

## Page 26

MSBR OUTLET NOZZLE (SIMPLIFIED VERSION)

Distance from end of pipe (inches)
Radius (inches)
SECTION A-A

Fig. 6. Subplot of the Element Idealization (Intersection Region).

---

## Page 27

MSBR OUTLET NOZZLE (SIMPLIFIED VIEW)

Distance from end of pipe (inches)

SECTION D-D

SECTION C-C

Radius (inches)

Fig. 7. Subplot of the Element Idealization (Nozzle Wall Region).

---

## Page 28

MSBR OUTLET NOZZLE (SIMPLIFIED VERSION)

ORNL-DWG 70-2361

SECTION E-E

Distance from end of pipe (inches)

Radius (inches)

Fig. 8. Subplot of the Element Idealization (Flat Plate).

---

## Page 29

Fig. 9.  Design Fatigue Strength, S_a, for Ni-Mo-Cr Alloy.

---

## Page 30

Various Criteria for the Determination of the Design Stresses for INOR-8.

Fig. 10. Various Criteria for the Determination of the Design Stresses for INOR-8.

---

## Page 31

ORNL-DWG 70-2363

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION A-A

TEMPERATURE °F
1330
1300
9.5  10
DISTANCE FROM CENTERLINE, INCHES

Fig. 11. Temperature Distribution Across Section A-A in the Steady-State Condition.

Fig. 12. Temperature Distribution Across Section B-B in the Steady-State Condition.

ORNL-DWG 70-2364

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION B-B

TEMPERATURE °F
1350
1300
9.5  10
DISTANCE FROM CENTERLINE, INCHES

ORNL-DWG 70-2365

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION C-C

TEMPERATURE °F
1350
1300
9.5  10
DISTANCE FROM CENTERLINE

Fig. 13. Temperature Distribution Across Section C-C in the Steady-State Condition.

---

## Page 32

Fig. 14. Temperature Distribution Across Section D-D in the Steady-State Condition.

Fig. 15. Temperature Distribution Across Section E-E in the Steady-State Condition.

Fig. 16. Temperature Distribution Across Section F-F in the Steady-State Condition.

---

## Page 33

Fig. 17. Stress Distribution Across Section A-A in the Steady-State Condition.

Fig. 18. Stress Distribution Across Section B-B in the Steady-State Condition.

---

## Page 34

ORNL-DWG 70-2371

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION C-C

Fig. 19. Stress Distribution Across Section C-C in the Steady-State Condition.

Fig. 20. Stress Distribution Across Section D-D in the Steady-State Condition.

ORNL-DWG 70-2372

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION D-D

ORNL-DWG 70-2373

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION E-E

Fig. 21. Stress Distribution Across Section E-E in the Steady-State Condition.

---

## Page 35

ORNL-DWG 70-2374

TEMPERATURE DISTRIBUTION
THROUGH WALL IN SECTION A-A

Fig. 22. Temperature Distribution Across Section A-A After the Step Change 1300 - 1400°F.

Fig. 23. Temperature Distribution Across Section B-B After the Step Change 1300 - 1400°F.

ORNL-DWG 70-2375

TEMPERATURE DISTRIBUTION
THROUGH THE WALL IN SECTION B-B

ORNL-DWG 70-2376

TEMPERATURE DISTRIBUTION
THROUGH THE WALL IN SECTION C-C

Fig. 24. Temperature Distribution Across Section C-C After the Step Change 1300 - 1400°F.

---

## Page 36

Fig. 25. Temperature Distribution Across Section D-D After the Step Change 1300 - 1400°F.

Fig. 26. Temperature Distribution Across Section E-E After the Step Change 1300 - 1400°F.

---

## Page 37

ORNL-DWG 70-2379

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION A-A

Fig. 27. Stress Distribution Across Section A-A After the Step Change 1300 - 1400°F.

ORNL-DWG 70-2380

AXIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION B-B

Fig. 28. Stress Distribution Across Section B-B After the Step Change 1300 - 1400°F.

---

## Page 38

ORNL-DWG 70-2381

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION C-C

STRESSES, KSI
DISTANCE FROM CENTERLINE, INCHES

Fig. 29. Stress Distribution Across Section C-C After the Sept Change 1300 - 1400°F.

ORNL-DWG 70-2382

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION D-D

STRESSES, KSI
DISTANCE FROM CENTERLINE, INCHES

Fig. 30. Stress Distribution Across Section D-D After the Step Change 1300 - 1400°F.

---

## Page 39

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION E-E

STRESSES, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 31. Stress Distribution Across Section E-E After the Step Change 1300 - 1400°F.

---

## Page 40

ORNL-DWG 70-2384

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION A-A

TEMPERATURE °F
9s
5s
1s
DISTANCE FROM CENTERLINE, INCHES

Fig. 32. Temperature Distribution Across Section A-A After the Step Change 1300 - 1600°F.

ORNL-DWG 70-2385

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION B-B

TEMPERATURE °F
9s
5s
1s
DISTANCE FROM CENTERLINE

Fig. 33. Temperature Distribution Across Section B-B After the Step Change 1300 - 1600°F.

ORNL-DWG 70-2386

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION C-C

TEMPERATURE °F
9s
5s
1s
DISTANCE FROM CENTERLINE, INCHES

Fig. 34. Temperature Distribution Across Section C-C After the Step Change 1300 - 1600°F.

---

## Page 41

Fig. 35. Temperature Distribution Across Section D-D After the Step Change 1300 - 1600°F.

Fig. 36. Temperature Distribution Across Section E-E After the Step Change 1300 - 1600°F.

---

## Page 42

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION A-A

Fig. 37. Stress Distribution Across Section A-A After the Step Change 1300 - 1600°F.

---

## Page 43

AXIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION B-B

STRESS, K.S.I.
DISTANCE FROM CENTERLINE, INCHES

Fig. 38. Stress Distribution Across Section B-B After the Step Change 1300 - 1600°F.

---

## Page 44

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION C-C

STRESS, KSI
DISTANCE FROM CENTER LINE, INCHES

Fig. 39. Stress Distribution Across Section C-C After the Step Change 1300 - 1600°F.

---

## Page 45

Circumferential Stress Distribution
Through the Wall in Section D-D

![Circumferential Stress Distribution Through the Wall in Section D-D](https://i.imgur.com/3Q5z5QG.png)

Fig. 40. Stress Distribution Across Section D-D After the Step Change 1300 - 1600°F.

---

## Page 46

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION E-E

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 41. Stress Distribution Across Section E-E After the Step Change 1300 - 1600°F.

---

## Page 47

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION A-A

TEMPERATURE °F
1800
1700
1500
1400
1300
9.5 10.
DISTANCE FROM CENTERLINE, INCHES
9s
1s

Fig. 42. Temperature Distribution Across Section A-A After the Step Change 1300 - 1800°F.

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION B-B

TEMPERATURE °F
1800
1700
1500
1400
1300
9.5 10.
DISTANCE FROM CENTERLINE, INCHES
9s
1s

Fig. 43. Temperature Distribution Across Section B-B After the Step Change 1300 - 1800°F.

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION C-C

TEMPERATURE °F
1800
1700
1500
1400
1300
9.5 10.
DISTANCE FROM CENTERLINE, INCHES
9s
1s

Fig. 44. Temperature Distribution Across Section C-C After the Step Change 1300 - 1800°F.

---

## Page 48

ORNL-DWG 70-2397

![Temperature Distribution Through the Wall in Section D-D](https://i.imgur.com/3Q5z5QG.png)

Fig. 45. Temperature Distribution Across Section D-D After the Step Change 1300 - 1800°F.

ORNL-DWG 70-2398

![Temperature Distribution Through the Wall in Section E-E](https://i.imgur.com/3Q5z5QG.png)

Fig. 46. Temperature Distribution Across Section E-E After the Step Change 1300 - 1800°F.

---

## Page 49

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION A-A

STRESS, KSI
DISTANCE FROM CENTERLINE, INCHES

Fig. 47. Stress Distribution Across Section A-A After the Step Change 1300 - 1800°F.

---

## Page 50

AXIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION B-B

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 48. Stress Distribution Across Section B-B After the Step Change 1300 - 1800°F.

---

## Page 51

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION C-C

STRESS, KSI
DISTANCE FROM CENTERLINE

Fig. 49. Stress Distribution Across Section C-C After the Step Change 1300 - 1800°F.

---

## Page 52

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION D-D

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 50. Stress Distribution Across Section D-D After the Step Change 1300 - 1800°F.

---

## Page 53

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL AT SECTION E-E

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 51. Stress Distribution Across Section E-E After the Step Change 1300 - 1800°F.

---

## Page 54

ORNL-DWG 70-2404

TEMPERATURE DISTRIBUTION
THROUGH THE WALL IN SECTION A-A

Fig. 52. Temperature Distribution Across Section A-A After the Step Change 1300 - 1200°F.

Fig. 53. Temperature Distribution Across Section B-B After the Step Change 1300 - 1200°F.

ORNL-DWG 70-2405

TEMPERATURE DISTRIBUTION
THROUGH THE WALL IN
SECTION B-B

Fig. 54. Temperature Distribution Across Section C-C After the Step Change 1300 - 1200°F.

---

## Page 55

Fig. 55. Temperature Distribution Across Section D-D After the Step Change 1300 - 1200°F.

Fig. 56. Temperature Distribution Across Section E-E After the Step Change 1300 - 1200°F.

---

## Page 56

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION A-A

STRESS, KSI
DISTANCE FROM CENTERLINE, INCHES

Fig. 57. Stress Distribution Across Section A-A After the Step Change 1300 - 1200°F.

---

## Page 57

AXIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION B-B

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 58. Stress Distribution Across Section B-B After the Step Change 1300 - 1200°F.

---

## Page 58

ORNL-DWG 70-2411

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION C-C

STRESS, KSI
DISTANCE FROM CENTERLINE, INCHES

Fig. 59. Stress Distribution Across Section C-C After the Step Change 1300 - 1200°F.

ORNL-DWG 70-2412

CIRCUMFERENTIAL STRESS DISTRIBUTION THROUGH THE WALL IN SECTION D-D

STRESS, KSI
DISTANCE FROM CENTERLINE, INCHES

Fig. 60. Stress Distribution Across Section D-D After the Step Change 1300 - 1200°F.

---

## Page 59

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION E-E

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 61. Stress Distribution Across Section E-E After the Step Change 1300 - 1200°F.

---

## Page 60

ORNL-DWG 70-2414

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION A-A

TEMPERATURE °F
1300
1100
9.5  10.
DISTANCE FROM CENTERLINE, INCHES

Fig. 62. Temperature Distribution Across Section A-A After the Step Change 1300 - 1100°F.

ORNL-DWG 70-2415

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION B-B

TEMPERATURE °F
1300
1100
9.5  10.
DISTANCE FROM CENTERLINE, INCHES

Fig. 63. Temperature Distribution Across Section B-B After the Step Change 1300 - 1100°F.

ORNL-DWG 70-2416

TEMPERATURE DISTRIBUTION THROUGH THE WALL IN SECTION C-C

TEMPERATURE °F
1300
1100
9.5  10.5
DISTANCE FROM CENTERLINE, INCHES

Fig. 64. Temperature Distribution Across Section C-C After the Step Change 1300 - 1100°F.

---

## Page 61

ORNL-DWG 70-2417

TEMPERATURE DISTRIBUTION
THROUGH THE WALL IN SECTION D-D

TEMPERATURE °F
1300
1100
9.5  10.  11.

Fig. 65. Temperature Distribution Across Section D-D After the Step Change 1300 - 1100°F.

ORNL-DWG 70-2418

TEMPERATURE DISTRIBUTION
THROUGH THE WALL IN SECTION E-E

TEMPERATURE °F
1300
1100
9.5  10  11  12

DISTANCE FROM CENTERLINE, INCHES

Fig. 66. Temperature Distribution Across Section E-E After the Step Change 1300 - 1100°F.

---

## Page 62

CIRCUMFRENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION A-A

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 67. Stress Distribution Across Section A-A After the Step Change 1300 - 1100°F.

---

## Page 63

AXIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION B-B

STRESS, KSI
DISTANCE FROM CENTERLINE, INCHES

Fig. 68. Stress Distribution Across Section B-B After the Step Change 1300 - 1100°F.

---

## Page 64

ORNL-DWG 70-2421

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION C-C

STRESS, KSI

DISTANCE FROM CENTERLINE, INCHES

9s
1s
10.5

Fig. 69. Stress Distribution Across Section C-C After the Step Change 1300 - 1100°F.

---

## Page 65

ORNL-DWG 70-2422

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION D-D

STRESS, PSI

DISTANCE FROM CENTERLINE, INCHES

Fig. 70. Stress Distribution Across Section D-D After the Step Change 1300 - 1100°F.

---

## Page 66

CIRCUMFERENTIAL STRESS DISTRIBUTION
THROUGH THE WALL IN SECTION E-E

STRESS, KSI

DISTANCE FROM CENTER LINE, INCHES

Fig. 71. Stress Distribution Across Section E-E After the Step Change 1300 - 1100°F.