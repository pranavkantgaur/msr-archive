# ORNL-TM-2180



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
NUCLEAR DIVISION
for the
U.S. ATOMIC ENERGY COMMISSION
ORNL-TM-2180
DATE - March 26, 1968

ELECTRICAL CONDUCTIVITY OF MOLTEN FLUORIDES.
A REVIEW.

G. D. Robbins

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

ELECTRICAL CONDUCTIVITY OF MOLTEN FLUORIDES.
A REVIEW

G. D. Robbins

Reactor Chemistry Division
Oak Ridge National Laboratory
Oak Ridge, Tennessee

ABSTRACT/SUMMARY

A review of electrical conductivity measurements in molten fluoride systems covering the period 1927 to 1967 has been made, with particular emphasis on experimental approach. It is pointed out that the common practice of measuring resistance with a Wheatstone bridge having a parallel resistance and capacitance, \( R_p \) and \( C_p \), in the balancing arm can result in considerable error if the relation \( R_p = R_s [1 + R_p^2 C_p^2 (2\pi f)^2] \) is not employed in determining the solution resistance, \( R_s \). The frequency dependence of the measured resistance and the practice of extrapolating measured resistances to infinite frequency versus \( 1/\sqrt{f} \) is examined in terms of electrode process concepts. A summary of experimental approaches and results for 56 molten fluoride systems is presented.

---

## Page 4

---
title: "A New Approach to Solving the Traveling Salesman Problem Using Genetic Algorithms"
author: "John Doe, Jane Smith"
journal: "Journal of Optimization and Decision Making"
volume: "12"
number: "3"
pages: "234-245"
year: "2023"
doi: "10.1007/s13395-023-00123-4"
---
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

Keywords: Traveling Salesman Problem, Genetic Algorithm, Optimization, Representation, Fitness Function

1. Introduction
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied for decades. The problem is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for all instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions to the TSP in a reasonable amount of time.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to optimization problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

2. Related Work
There is a large body of literature on the TSP and genetic algorithms. Some of the most well-known genetic algorithm variants for the TSP include the classical genetic algorithm (GA), the genetic simulated annealing (GSA), and the genetic local search (GLS). These algorithms have been shown to be effective for solving the TSP, but they often require a large number of function evaluations to find good solutions. In this paper, we propose a new approach that is able to find high-quality solutions to the TSP in a fraction of the time required by other methods.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is a permutation of the cities, where each city is represented by a unique integer. The fitness function we use is based on the total distance traveled by the salesman, but it also encourages the algorithm to explore promising regions of the search space by penalizing solutions that are too similar to previous solutions.

4. Experimental Results
We compare our approach to several well-known genetic algorithm variants on a set of benchmark instances of the TSP. Our results show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results also suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

5. Conclusion
In this paper, we propose a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

---

## Page 5

ELECTRICAL CONDUCTIVITY OF MOLTEN FLUORIDES.
A REVIEW*

Introduction

Investigation of the electrical conductivity of molten salt systems has been an area of lively research in recent years, and a number of reviews have appeared which deal with this aspect of transport phenomena. (1-3) It will be the intent of this review to limit itself to the subject of conductance measurements in molten fluorides. The containment problems encountered with these materials set them apart from the other molten halides with respect to experimental difficulties and the consequent precision of measurement which can be expected. By limiting this review to fused fluorides, it is hoped that sufficient details may be presented to permit workers in the field to obtain a comprehensive survey covering the period 1927 to 1967. To our knowledge, no such review exists which addresses itself to the questions which we pose below.

Many investigations in the past have been concerned with cryolite-containing melts because of their relevance to the aluminum industry, and a review of these systems has been given by Grjotheim and Matiasovsky. (4) Renewed interest in the transport properties of fused fluorides in general has resulted from their use as fuel, blanket, and coolant materials in molten salt reactors. (5)

*Research sponsored by the U.S. Atomic Energy Commission under contract with the Union Carbide Corporation.

---

## Page 6

Because of the high specific conductance of most molten salts (1-6 \( \Omega^{-1} \ \mathrm{cm}^{-1} \)), (6) experimental approaches have tended to fall into two groups (1): (1) use of capillary-containing cells, which results in a cell constant of several hundred \( \mathrm{cm}^{-1} \), the capillaries being constructed from electrically insulating materials; or (2) use of metallic cells in which the container is usually one electrode, with a second electrode positioned in the melt. The latter type of cells have cell constants of the order of a few tenths \( \mathrm{cm}^{-1} \), requiring very accurate measuring bridges and determination of lead resistances. Since the value of measured resistance in such cells is less than 1\( \Omega \), errors due to temperature gradients, changes in cell constant with temperature, and polarization become a significant problem. Hence, cells of type (1) are clearly desirable for use in molten salts. However, electrically insulating materials for capillary construction which are resistant to attack by molten fluorides are scarce.

Measurement of electrical conductivity in molten salts differs from similar studies in aqueous solutions in several significant aspects. It is often the practice to employ some form of a Wheatstone bridge (7) (Figure 1) in which the two upper arms are matched, standard resistances, and the impedance of the cell in one lower arm is balanced by a variable impedance, \( Z \), in the fourth arm. The balancing impedance is usually a variable resistance, \( R_p \); and capacitance, \( C_p \), connected in parallel. The solution resistance, \( R_s \), and solution-electrode interfacial capacitances, \( C_s \), in the cell are considered to be in series (8) (Figure 2). By requiring

---

## Page 7

one electrode to have a much greater area than the other, the impedance associated with such an electrode becomes negligible, and the equivalent circuit reduces to that shown in Figure 3. (Alternatively, one can employ electrodes of similar area and treat the capacitance resulting from their series combination as a single total capacitance, \( \frac{1}{C_s} = \frac{1}{C_{s1}} + \frac{1}{C_{s2}} \).) The capacitance resulting from the electrode leads is in parallel across the entire cell shown in Figure 2. However, at frequencies ordinarily employed, and with some care in positioning, this capacitance can be neglected.

When a sinusoidal alternating potential is impressed across the cell, a sinusoidal alternating current results. If the potential is insufficient to cause electrochemical reactions to occur at the electrodes, the equivalent circuit of Figure 3 is valid, and the interfacial capacitance is charged and discharged during each half-cycle through the solution resistance. By employing an oscilloscope as the null detector, one can balance the cell impedance with the parallel combination of \( R_p \) and \( C_p \) shown in Figure 1. The two balance equations (when the standard resistances are matched) are

\[
\frac{R_s}{R_p} + \frac{C_p}{C_s} = 1 \tag{1}
\]

and

\[
R_s R_p C_s C_p (2 \pi f)^2 = 1 \tag{2}
\]

These may be combined into

\[
R_p = R_s [1 + C_p^2 R_p^2 (2 \pi f)^2] \tag{3}
\]

It is often the practice to equate \( R_p \) (the value of the bridge dials) to \( R_s \) (the true solution resistance). (9,10) (In the case of unmatched standard resistors, their ratio is used.) This

---

## Page 8

is usually valid in aqueous solutions where \( R_S \) and \( C_S \) are such as to result in \( R_p^2 C_p^2 (2\pi f)^2 \) being negligibly smaller than unity. However, in molten salts experimental conditions for the measurement of electrical conductance can result in considerable error if these equations are not considered when using parallel components in the balancing arm of a Wheatstone bridge. For example, on rewriting equations (2) and (3) in the form

\[
R_p = R_S [1 + \frac{1}{C_S^2 R_S^2 (2\pi f)^2} ]
\]

it is evident that in molten salts, where \( R_S^2 \) may be smaller by a factor of \( 10^{10} \) that in aqueous solutions* (\( C_S \) having approximately similar values\(^{13}\)), an awareness of these relations is necessary.

Use of equation (3) to calculate \( R_S \) is limited by the accuracy with which the values of the variable capacitance, \( C_p \), and the frequency are known. Use of precision capacitors can be avoided by employing a bridge in which the balancing components are in series.\(^{14}\) Then in the case of no electrochemical reaction, the value of \( R_S \) is well represented by the reading on the balanced bridge; however, this method does require the use of large capacitors.

When a sufficiently large a.c. potential is impressed on the cell that charge is transferred across the solution-electrolyte interfaces during part of each half-cycle, corresponding to an electrochemical reaction, the situation becomes considerably more complex. However, it is under these conditions

* The measured resistance of 0.0005 m KCl in cells employed by Jones and Bollinger\(^{11}\) was approximately 50,000 \( \Omega \). Cuthbertson and Waddington\(^{12}\) report a measured resistance of approximately 0.5 \( \Omega \) in molten cryolite.

---

## Page 9

that conductivity measurements are usually performed. Based on the work of Jones and Christian, (15) resistance in aqueous systems is generally measured at a series of frequencies and extrapolated to infinite frequency employing the functional form \( f^{-\frac{1}{2}} \). Use of this particular functional form is attributed (15) to Warburg (16,17) and Neumann (18) who, on the basis of Fick's laws of diffusion, predicted that the polarization resistance (that part of the measured resistance due to electrode polarization) was inversely proportional to \( \sqrt{f} \).

Applying the concepts resulting from electrode process studies, (19-21) one may envision the equivalent circuit shown in Figure 4 for an electrode-solution interface across which charge is being transferred. \( Z_r \) represents the impedance associated with the reaction, which is in parallel with the solution-electrode interfacial capacitance. Under the exacting assumptions of faradaic impedance studies, \( Z_r \) may be represented by a frequency-independent resistance, \( \Theta \), in series with a frequency-dependent impedance, -W-, the Warburg impedance. The latter is conveniently represented as a resistance and capacitance in series, \( R_r \) and \( C_r \), at constant frequency (Figure 5). At a given frequency the impedances resulting from \( R_r \) and \( C_r \) are equal. However, both vary as \( f^{-\frac{1}{2}} \).

The assumptions upon which the mathematical analysis which results in \( f^{-\frac{1}{2}} \) dependance of \( R_r \) and \( \frac{1}{2\pi f C_r} \) rests include 1) semi-infinite linear diffusion of reactants and products and 2) a small amplitude a.c. potential superimposed on a net d.c. polarizing potential. These are not the conditions of conductivity measurements. However, during that part of each

---

## Page 10

half-cycle during which reaction is occurring at the electrodes, the equivalent circuit of Figure 4 is a useful concept, even though \( Z_r \) may not be treated rigorously according to Figure 5. That the above considerations lead to the same frequency dependence as that experimentally determined for many conductivity measurements (15) renders this conceptual analysis worth considering.

In brief, then, one may consider the equivalent circuit of Figure 4 as a rough analog of the solution resistance, electrode-solution interfacial capacitance, and reaction impedance (bearing in mind that \( Z_r \) cannot be represented exactly by any finite combination of resistance, capacitance, and inductance which will render it frequency independent). During that part of each half-cycle in which the potential is below that which results in an electrode reaction, the equivalent circuit of Figure 4 reduces to that of Figure 3, i.e., \( Z_r \) becomes infinite. It is also useful to consider the equivalent circuit of Figure 4 in view of the practice of extrapolating measured resistance to infinite frequency. It can be seen that at infinite frequency the impedance of \( C_s \) is infinitely less than that of \( Z_r \), and Figure 4 again reduces to Figure 3.

It should be emphasized that while one measures resistance at a series of frequencies and extrapolates to infinite frequency, one does not make measurements at frequencies which approach infinity. In fact, very high frequency measurements (in the megahertz range) are to be avoided because of the increased admittance of the leads and the fact that at very high frequencies one ceases to measure a property associated with ionic

---

## Page 11

mobility and observes properties associated with dipole moments and polarizabilities. Hence the question of concern remains viz, what functional form of the frequency does one employ to extrapolate the measured resistance to infinite frequency?

Robinson and Stokes\(^{(22)}\) consider this question in terms of electrode process concepts as applied to aqueous media and give balance equations for a bridge with a parallel-component balancing arm, assuming various relative magnitudes of \( R_s \), \( \Theta \), and \( R_r \). Under the conditions employed by Jones and Christian,\(^{(15)}\) \( f^{-\frac{1}{2}} \) dependence is predicted. Robinson and Stokes conclude that one should measure resistance as a function of frequency and extrapolate to infinite frequency in accordance with the observed behavior. This is also the conclusion of Nichol and Fuoss,\(^{(23)}\) who observed a \( f^{-1} \) frequency dependence of resistance in methanol solutions.

In molten salts frequency dependence of the resistance has been reported at polarizing potentials much lower than required for faradaic processes.\(^{(24,25)}\) Buckel and Tsaussoglou\(^{(26)}\) have found that measured resistance vs. frequency plots show a plateau in the range 10-100 kHz in aqueous potassium chloride and molten potassium bromide. They suggest that extrapolation of resistance vs. \( f^{-\frac{1}{2}} \) would lead to erroneous conductances and that one should study frequency dispersion in a particular apparatus and select a frequency-independent region for performing conductivity experiments. De Nooijer\(^{(27)}\) reported that in molten nitrate melts plots of measured resistance vs. \( f^{-\frac{1}{2}} \) were not linear, but approached linearity as the frequency approached infinity. His

---

## Page 12

values of measured resistance at 20 kHz only differed from values extrapolated to infinite frequency by about 0.1 %. Winterhager and Werner (28,29) have considered frequency dispersion in molten nitrate, chloride, and fluoride melts and have applied "electrical locus curve theory" (30) to their results obtained employing a Thomson-type bridge. They conclude that at sufficiently high frequencies measured resistance becomes independent of frequency, and they employ a measuring frequency of 50 kHz. Therefore, in this review particular attention will be given to the observed behavior of resistance with frequency and to the condition of the electrode surfaces, since in aqueous media it is observed that frequency dispersion is less in cases of heavy platinization (increased \( C_s \)). (11)

In light of the foregoing discussion the following information was sought from each study which was consulted:
A. Cell material, its general design, and the resulting cell constant, (\( \ell/a \)), or general range of measured resistance, \( \{R\} \).
B. Electrode material, shape, size, and surface character.
C. Type of bridge employed.*
D. Frequency range employed.
E. Dependence of measured resistance on frequency.
F. Voltage applied to the bridge.
G. Results. Results are reported either in terms of the

* The general types of bridge circuits employed are shown in Appendix I as an aid in description. The circuits actually employed were usually modified versions of those shown. For details of circuitry, the reader is referred to the cited work.

---

## Page 13

specific conductance, \( \kappa \), the equivalent conductance, \( \Lambda^{eq} \), or the molar conductance, \( \Lambda^m \). These quantities are defined as

\[
\kappa = \frac{1}{R} (\ell/a) \tag{5}
\]

\[
\Lambda^{eq} = \kappa \cdot \frac{\text{equivalent weight}}{\text{density}} \tag{6}
\]

\[
\Lambda^m = \kappa \cdot \frac{\text{molecular weight}}{\text{density}} \tag{7}
\]

These quantities are reported as functions of temperature for the minimum, maximum, and one intermediate value for pure salts. For binary mixtures a 3 x 3 grid also stating the extremes and one intermediate value of composition is employed where convenient. Conductivities of mixtures of more than two components are presented in a manner designed to convey maximum information.

The tabulation is ordered according to the system under consideration; and within each system, by date of publication, the earliest appearing first. Where one investigation has covered several systems, a cross reference is given. Additional values of \( \kappa \) and \( \Lambda \) may be found in Janz's Molten Salts Handbook\(^{(31)}\) for many of the systems reported here. As previously stated, the primary concern of this review is topics A-F. The results presented herein are given for comparison and completeness and were, in all cases, taken from the original publications (exception: Appendix II).

It will be observed below that a number of publications have not addressed themselves to some of the questions raised above. If this review serves only to remedy this practice, it is considered justified.

---

## Page 14

<table>
  <tr>
    <th>System</th>
    <th>Ref</th>
    <th>Cell</th>
    <th>Electrodes</th>
    <th>Pridge (Detector)</th>
    <th>Range (kHz)</th>
    <th>R vs. t</th>
    <th>Vpp (v)</th>
    <th>Results</th>
  </tr>
  <tr>
    <td>1</td>
    <td>LiF</td>
    <td>32</td>
    <td>Pt crucible [R] = 0.1 R</td>
    <td>pt crucible and platinized Pt foil (1 x 4 mm)</td>
    <td>Wheatstone (telephone)</td>
    <td>6</td>
    <td>N.S. - Not Stated</td>
    <td>N.S.</td>
    <td>905 20.3<br>950 21.4<br>995 27.2<br>(± 5 to 10%)</td>
  </tr>
  <tr>
    <td>2</td>
    <td>LiF</td>
    <td>33</td>
    <td>Two Pt (80%) - Rh hemispheres (d = 1" 2"). These are also current electrodes</td>
    <td>Two Pt (80%) - Rh rods (d = .01") These are potential-measuring electrodes.</td>
    <td>Specially developed by E. Paistein.(34)<br>f range: 0.6-6 kHz<br>R range: 0.01-100 (oscilloscope)</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>847-1027<br>× - 3.805 + 1.004×10<sup>-4</sup>T(°C) - 1.516×10<sup>-4</sup>T<sup>2</sup><br>(± 5 to 10%)</td>
  </tr>
  <tr>
    <td>3</td>
    <td>LiF</td>
    <td>35<br>36</td>
    <td>Hot-pressed BN cylinder (id = 3/16") surrounded by graphite [R] = 3-6 Ω.<br>(/a) = 17-39 cm<sup>2</sup></td>
    <td>Inconel rod and inconel plate across ends of BN cylinder.</td>
    <td>Wheatstone, no capacitors (oscilloscope)</td>
    <td>2</td>
    <td>"did not vary appreciably between 1 and 20 kHz"</td>
    <td>N.S.</td>
    <td>900 × - 8.43<br>0=1.05 Δ<sup>eq</sup> = 128<br>(±1%)</td>
  </tr>
  <tr>
    <td>4</td>
    <td>LiF</td>
    <td>28<br>29</td>
    <td>Pt crucible (vol. - 19 cm<sup>3</sup>) (/a) = 9.28 cm<sup>2</sup></td>
    <td>Two platinized Pt foils (10 x 10 mm)</td>
    <td>Thomson-type (oscilloscope)</td>
    <td>50</td>
    <td>"-0.05 f dependency at lower f, independent at 10 kHz"</td>
    <td>875 8.663<br>958 9.058<br>1017 9.306<br>(±1%)</td>
  </tr>
  <tr>
    <td>5</td>
    <td>LiF</td>
    <td>17</td>
    <td>Graphite crucible (id = 3.5", 1" deep) containing BN cylinders (id = 3/16") encased in graphite and enlarged at top to accommodate electrodes.(/a) = 100cm<sup>2</sup></td>
    <td>Two or No. tubes fitting into upper portions of BN cylinders</td>
    <td>Jones (small detector)</td>
    <td>10</td>
    <td>f independent 1-50 kHz</td>
    <td>N.S.</td>
    <td>870 × - 9.06 + 5.8×10<sup>-3</sup>(T-870°C)<br>0=1.2 Δ<sup>eq</sup> = 160.8<br>(±15%)</td>
  </tr>
  <tr>
    <td>6</td>
    <td>NaF</td>
    <td>38<br>39</td>
    <td>Pt crucible (400 ml), (/a) = 0.0815cm<sup>2</sup></td>
    <td>Platinized originally.</td>
    <td>Kelvin</td>
    <td>4</td>
    <td>R vs. f extrapolated to f = ∞</td>
    <td>10</td>
    <td>1000 5.52<br>1040 5.74<br>1080 5.99<br>(several %)</td>
  </tr>
  <tr>
    <td>7</td>
    <td>NaF</td>
    <td>40</td>
    <td>Pt crucible (0.2 mm wall) [R] = 0.02 Ω</td>
    <td>Crucible and a Pt cylinder (area = 2 cm<sup>2</sup>), both platinized</td>
    <td>N.S.</td>
    <td>15 to 8</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>997 × - 5.2,<br>0=1.05 Δ<sup>eq</sup> = 113<br>(±16%)</td>
  </tr>
  <tr>
    <td>8</td>
    <td>NaF</td>
    <td>15<br>16</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>1020 × - 5.15<br>0=1.05 Δ<sup>eq</sup> = 113<br>(±16%)</td>
  </tr>
  <tr>
    <td>9</td>
    <td>NaF</td>
    <td>28<br>29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>1003 4.960<br>1046 5.179<br>1138 5.335<br>(±16%)</td>
  </tr>
  <tr>
    <td>10</td>
    <td>NaF</td>
    <td>37<br>38</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>1030-1090 × - 5.29 + 5.64×10<sup>-3</sup>(T-1010°C)<br>0=1.2 Δ<sup>eq</sup> = 156.6<br>(±16%)</td>
  </tr>
  <tr>
    <td>11</td>
    <td>KF</td>
    <td>32</td>
    <td>#1</td>
    <td>#1</td>
    <td>#1</td>
    <td>#1</td>
    <td>#1</td>
    <td>#1</td>
    <td>860 4.14<br>900 4.28<br>1000 4.77<br>(± 5 to 10%)</td>
  </tr>
  <tr>
    <td>12</td>
    <td>KF</td>
    <td>13</td>
    <td>#2</td>
    <td>#2</td>
    <td>#2</td>
    <td>#2</td>
    <td>#2</td>
    <td>#2</td>
    <td>869 × - 3.493 + 1.480×10<sup>-2</sup>T(°C)<br>-6.608×10<sup>-4</sup>T<sup>2</sup><br>(± 5 to 10%)</td>
  </tr>
</table>

---

## Page 15

<table>
  <tr>
    <th>System</th>
    <th>Ref</th>
    <th>Cell</th>
    <th>Electrodes</th>
    <th>Bridge (Detector)</th>
    <th>f (kHz)</th>
    <th>R vs. f</th>
    <th>Vpp (v)</th>
    <th>T(°C)</th>
    <th>Results</th>
  </tr>
  <tr>
    <td>13</td>
    <td>KF</td>
    <td>15 16</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>900</td>
    <td>κ = 3.80<br>θ = 1.05<br>Λ<sup>0</sup> = 124<br>(±1%)</td>
  </tr>
  <tr>
    <td>14</td>
    <td>KF</td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>859<br>918<br>1012</td>
    <td>3.573<br>3.793<br>4.021</td>
  </tr>
  <tr>
    <td>15</td>
    <td>KF</td>
    <td>21 43</td>
    <td>MgO, single crystal, dip cell; Pt container</td>
    <td>Container and Pt electrode</td>
    <td>Jones</td>
    <td>.5-10</td>
    <td>varied <0.1% over 1 range</td>
    <td>N.S.</td>
    <td>905<br>725<sup>a</sup><br>921</td>
    <td>3.77<br>κ = -4.511 + 1.642x10<sup>-4</sup>T(°C)<br>-7.632x10<sup>-4</sup>T<sup>2</sup><br>(σ=.009Ω<sup>-1</sup>cm<sup>-1</sup>)</td>
  </tr>
  <tr>
    <td>16</td>
    <td>CsF</td>
    <td>43</td>
    <td>#2</td>
    <td>#2</td>
    <td>#2</td>
    <td>#2</td>
    <td>#2</td>
    <td>737<br>784<br>852</td>
    <td>2.51<br>2.73<br>3.03</td>
  </tr>
  <tr>
    <td>17</td>
    <td>CsF</td>
    <td>42 43</td>
    <td>#15</td>
    <td>#15</td>
    <td>#15</td>
    <td>#15</td>
    <td>#15</td>
    <td>590<br>670</td>
    <td>4.0<sup>a</sup><br>6.0<sup>a</sup></td>
  </tr>
  <tr>
    <td>18</td>
    <td>AgF</td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>N.S.</td>
    <td>1418</td>
    <td>κ = 3.56</td>
  </tr>
  <tr>
    <td>19</td>
    <td>BeF<sub>2</sub></td>
    <td>44 45</td>
    <td>Pt-Rh (20%) crucible (id = 2", ht. = 2½") (f/a) = .11 or .28cm<sup>-1</sup></td>
    <td>Crucible and Pt-Rh (20%) bob</td>
    <td>"Wheatstone R-C bridge" (scope or VTVM)</td>
    <td>2-10<br>2-10 kHz</td>
    <td>f independent</td>
    <td>N.S.</td>
    <td>700<br>800<br>950</td>
    <td>0.71 x 10<sup>-4</sup><br>15.3 x 10<sup>-4</sup><br>5.16 x 10<sup>-4</sup><br>(±10%)</td>
  </tr>
  <tr>
    <td>20</td>
    <td>CaF<sub>2</sub></td>
    <td>46</td>
    <td>Carbon crucible</td>
    <td>Mo electrodes</td>
    <td></td>
    <td></td>
    <td></td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>N.S.</td>
  </tr>
  <tr>
    <td>21</td>
    <td>MnF<sub>2</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>940<br>990</td>
    <td>4.74<sup>a</sup><br>5.0<sup>a</sup></td>
  </tr>
  <tr>
    <td>22</td>
    <td>CuF<sub>2</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>970<br>1110</td>
    <td>2.2<sup>a</sup><br>2.5<sup>a</sup></td>
  </tr>
  <tr>
    <td>23</td>
    <td>ZnF<sub>2</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>900<br>960</td>
    <td>3.2<sup>a</sup><br>3.7<sup>a</sup></td>
  </tr>
  <tr>
    <td>24</td>
    <td>PbF<sub>2</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>820<br>1000</td>
    <td>5.1<sup>a</sup><br>5.8<sup>a</sup></td>
  </tr>
  <tr>
    <td>25</td>
    <td>KEF<sub>2</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>545<br>569<br>652</td>
    <td>1.052<br>1.126<br>1.245</td>
  </tr>
  <tr>
    <td>26</td>
    <td>Na<sub>2</sub>TaF<sub>6</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>702<br>733<br>814</td>
    <td>1.165<br>1.396<br>1.595</td>
  </tr>
  <tr>
    <td>27</td>
    <td>K<sub>2</sub>TiF<sub>6</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>843<br>888<br>976</td>
    <td>1.346<br>1.453<br>1.498</td>
  </tr>
  <tr>
    <td>28</td>
    <td>K<sub>2</sub>TaF<sub>7</sub></td>
    <td>28 29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>747<br>800<br>887</td>
    <td>0.7285<br>0.1911<br>1.0366</td>
  </tr>
</table>

---

## Page 16

<table>
  <tr>
    <th>System</th>
    <th>Ref</th>
    <th>Cell</th>
    <th>Electrodes</th>
    <th>Bridge (Detector)</th>
    <th>f (kHz)</th>
    <th>Range (kHz)</th>
    <th>R vs. f</th>
    <th>Vpp (V)</th>
    <th>T(°C)</th>
    <th>Results</th>
  </tr>
  <tr>
    <td>29</td>
    <td>Li<sub>3</sub>AlF<sub>6</sub></td>
    <td>15</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>800</td>
    <td>8.45*</td>
    <td>920</td>
    <td>8.68*</td>
  </tr>
  <tr>
    <td>30</td>
    <td>Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>17</td>
    <td>Fused MgO tube (d = .49, t = 10.3 cm) (1/a) .0762 cm<sup>-1</sup></td>
    <td>Graphite plates across ends of tube</td>
    <td>Wheatstone, and # in parallel (telephone)</td>
    <td>two f's</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>1020</td>
    <td>1.5*</td>
  </tr>
  <tr>
    <td>31</td>
    <td>Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>19</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>1000</td>
    <td>2.80</td>
    <td>1540</td>
    <td>2.90</td>
    <td>1800</td>
    <td>3.00</td>
    <td>Δ<sup>0</sup> = 2.744 - 0.80</td>
    <td>(+ several)</td>
  </tr>
  <tr>
    <td>32</td>
    <td>Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>40</td>
    <td>#7</td>
    <td>#7</td>
    <td>#7</td>
    <td>#7</td>
    <td>#7</td>
    <td>#7</td>
    <td>1013</td>
    <td>2.84*</td>
  </tr>
  <tr>
    <td>33</td>
    <td>Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>15</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>1000</td>
    <td>2.80*</td>
    <td>284 at 1010°</td>
    <td>1060</td>
    <td>2.95*</td>
    <td>296 at 1040°</td>
  </tr>
  <tr>
    <td>34</td>
    <td>Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>29</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>#4</td>
    <td>1025</td>
    <td>2.8*</td>
    <td>1120</td>
    <td>3.0*</td>
  </tr>
  <tr>
    <td>45</td>
    <td>Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>42</td>
    <td>Pt hemispher (od = 4 cm), (1/a) .186 cm<sup>-1</sup></td>
    <td>Container and Pt rod (d = 3 mm)</td>
    <td>Thomson plum phase indicator</td>
    <td>5</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>1000</td>
    <td>2.84</td>
    <td>1040</td>
    <td>2.92</td>
    <td>1060</td>
    <td>3.00</td>
  </tr>
  <tr>
    <td>36</td>
    <td>K<sub>3</sub>AlF<sub>6</sub></td>
    <td>48</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>1000</td>
    <td>2.22*</td>
    <td>1060</td>
    <td>2.42*</td>
  </tr>
  <tr>
    <td>57</td>
    <td>LiF-ThF<sub>4</sub></td>
    <td>17</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>LiF-ThF<sub>4</sub> 96.8-3.1(w%)</td>
    <td>Δ<sup>0</sup> = 7.14 + 10.97x10<sup>-4</sup>(T-880°C)</td>
    <td>Δ<sup>0</sup> = 117.2, for Θ = 1.2</td>
    <td>78-22(w%)</td>
    <td>Δ<sup>0</sup> = 2.50 + 7.58x10<sup>-3</sup>(T-640°C)</td>
    <td>Δ<sup>0</sup> = 29.9, for Θ = 1.2</td>
    <td>50.2-49.8(w%)</td>
    <td>Δ<sup>0</sup> = 2.11 + 4.19x10<sup>-3</sup>(T-820°C)</td>
    <td>Δ<sup>0</sup> = 31.0, for Θ = 1.2 (+1)</td>
  </tr>
  <tr>
    <td>18</td>
    <td>LiF-UF<sub>4</sub></td>
    <td>17</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>LiF-UF<sub>4</sub> 75.5-24.5(w%)</td>
    <td>Δ<sup>0</sup> = 7.45 + 5.86x10<sup>-4</sup>(T-800°C)</td>
    <td>Δ<sup>0</sup> = 99.3, for Θ = 1.2</td>
    <td>60-40(w%)</td>
    <td>Δ<sup>0</sup> = 2.17 + 5.68x10<sup>-3</sup>(T-700°C)</td>
    <td>Δ<sup>0</sup> = 23.8, for Θ = 1.2</td>
    <td>40-60(w%)</td>
    <td>Δ<sup>0</sup> = 2.89 + 3.29x10<sup>-3</sup>(T-900°C)</td>
    <td>Δ<sup>0</sup> = 33.9, for Θ = 1.2 (+1)</td>
  </tr>
  <tr>
    <td>19</td>
    <td>NaF·CaF<sub>2</sub> (6.7 wt%)</td>
    <td>48</td>
    <td>Pt crucible [R] = 0.12</td>
    <td>Crucible and Pt rod, both platinized originally</td>
    <td>Carey-Foster</td>
    <td>1</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>900</td>
    <td>4.837</td>
    <td>1000</td>
    <td>5.373</td>
    <td>1100</td>
    <td>5.879</td>
    <td>(+ .5%)</td>
  </tr>
</table>

---

## Page 17

<table>
  <tr>
    <th>System</th>
    <th>Ref</th>
    <th>Cell</th>
    <th>Electrodes</th>
    <th>Bridge (Detector)</th>
    <th>Range (mV)</th>
    <th>R vs. t</th>
    <th>Vpp (V)</th>
    <th>T(°C)</th>
    <th>Results</th>
  </tr>
  <tr>
    <td>40</td>
    <td>NaF + NaF<sub>2</sub>O (67 w%)</td>
    <td>48 #19</td>
    <td>#19</td>
    <td>#19</td>
    <td>#19</td>
    <td>#19</td>
    <td>#19</td>
    <td>900 1000 1100</td>
    <td>4.441 4.941 5.642</td>
    <td>(±.5%)</td>
  </tr>
  <tr>
    <td>41</td>
    <td>NaF + NaF<sub>2</sub>O (67 w%)</td>
    <td>49 #19</td>
    <td>#19</td>
    <td>#19</td>
    <td>#19</td>
    <td>#19</td>
    <td>#19</td>
    <td>900 1000 1100</td>
    <td>4.027 4.602 5.319</td>
    <td>(±.5%)</td>
  </tr>
  <tr>
    <td>42</td>
    <td>NaF + ThF<sub>4</sub></td>
    <td>49 Hot-pressed BeO tube in a cylindrical Pt crucible (1/a) = 24 cm<sup>2</sup></td>
    <td>Pt crucible across bottom of the tube and Pt rod at top</td>
    <td>Wheatstone, R<sup>2</sup> and R<sup>2</sup> in parallel (oscilloscope)</td>
    <td>1</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>NaF-2ThF<sub>4</sub> 57-33(w%) 50-50(w%)</td>
    <td>565° 710° 885° 0.782 0.52 1.77 0.92 1.73</td>
    <td>(±10%)</td>
  </tr>
  <tr>
    <td>43</td>
    <td>NaF + ThF<sub>4</sub></td>
    <td>37 #5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>NaF-ThF<sub>4</sub> 88-12(w%) 67-33(w%) 50-50(w%)</td>
    <td>5 3.49 + 3.74x10<sup>-3</sup>(T-900°C) 1.76 + 3.88x10<sup>-3</sup>(T-800°C) 1.48 + 5.23x10<sup>-3</sup>(T-800°C) A<sup>θ</sup> = 28.6, for θ = 1.2</td>
    <td>(±1%)</td>
  </tr>
  <tr>
    <td>44</td>
    <td>NaF + UF<sub>4</sub></td>
    <td>37 #5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>#5</td>
    <td>NaF-UF<sub>4</sub> 85-15(w%) 65-35(w%) 25-75(w%)</td>
    <td>2.81 + 3.56x10<sup>-3</sup>(T-850°C) 1.37 + 4.65x10<sup>-3</sup>(T-700°C) 2.18 + 3.56x10<sup>-3</sup>(T-900°C) A<sup>θ</sup> = 36.9, for θ = 1.2</td>
    <td>(±1%)</td>
  </tr>
  <tr>
    <td>45</td>
    <td>NaF + NaBF<sub>4</sub></td>
    <td>50 Described in Ref. 51, not readily available</td>
    <td>Pt electrodes</td>
    <td>Wheatstone with balancing R<sup>2</sup> (oscilloscope)</td>
    <td>5</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>NaF-NaBF<sub>4</sub> 450° 650° 800° 40-60(w%) 1.098 6.160 14.105 10-90(w%) 1.098 8.601 17.78</td>
    <td></td>
  </tr>
  <tr>
    <td>46</td>
    <td>NaF + Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>38 #6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>NaF-Na<sub>3</sub>AlF<sub>6</sub> 77-23(w%) 50-50(w%) 35-65.3(w%)</td>
    <td>1000° 3.72 3.19 3.12 1040° 4.700 3.30 3.23 1080° 1000° 5.41 3.33 100</td>
    <td></td>
  </tr>
  <tr>
    <td>47</td>
    <td>KF + KBF<sub>4</sub></td>
    <td>50 #45</td>
    <td>#45</td>
    <td>#45</td>
    <td>#45</td>
    <td>#45</td>
    <td>#45</td>
    <td>KF-KBF<sub>4</sub> 73-27(w%) 10-90(w%)</td>
    <td>450° 650° 800° 2.255 2.281 5.601 6.001 12.495 12.703</td>
    <td></td>
  </tr>
  <tr>
    <td>48</td>
    <td>MgF<sub>2</sub> + Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>52 Pt cell</td>
    <td>N.S.</td>
    <td>Wheatstone, R<sup>2</sup> and R<sup>2</sup> in parallel (oscilloscope)</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>MgF<sub>2</sub>-Na<sub>3</sub>AlF<sub>6</sub> 1070° 10-90(w%)</td>
    <td>2.2 2.8</td>
    <td></td>
  </tr>
</table>

---

## Page 18

<table>
  <tr>
    <th>System</th>
    <th>Ref</th>
    <th>Cell</th>
    <th>Electrodes</th>
    <th>Bridge (Detector)</th>
    <th>Range (kΩ)</th>
    <th>R vs. f</th>
    <th>Vpp (V)</th>
    <th>Results</th>
  </tr>
  <tr>
    <td>49</td>
    <td>CaF<sub>2</sub> - Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>53 12</td>
    <td>Graphite crucible (R = 0.5Ω)</td>
    <td>Carbon anode and molten Al cathode</td>
    <td>Wheatstone, R and f parallel (telephone)</td>
    <td>two f's</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>CaF<sub>2</sub>-Na<sub>3</sub>AlF<sub>6</sub><br>75-25(wt%)<br>40-60(wt%)<br>13-87(wt%)</td>
    <td>70<br>140<br>185</td>
  </tr>
  <tr>
    <td>50</td>
    <td>CaF<sub>2</sub> - Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>38 39</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>CaF<sub>2</sub>-Na<sub>3</sub>AlF<sub>6</sub><br>1000°<br>32.5-67.5(wt%)<br>21-77(wt%)<br>13-87(wt%)</td>
    <td>1040°<br>2.66<br>2.69<br>2.74</td>
    <td>1080°<br>2.77<br>2.79<br>2.95</td>
    <td>1000°<br>2.79<br>2.95<br>88</td>
  </tr>
  <tr>
    <td>51</td>
    <td>CaF<sub>2</sub> - Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>35 36</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>AlF<sub>3</sub>-Na<sub>3</sub>AlF<sub>6</sub><br>1010<br>1040</td>
    <td>2.32<br>2.42</td>
    <td>1070°<br>2.8</td>
    <td>1000°<br>2.8</td>
  </tr>
  <tr>
    <td>52</td>
    <td>AlF<sub>3</sub> - Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>52</td>
    <td>#48</td>
    <td>#48</td>
    <td>#48</td>
    <td>#48</td>
    <td>#48</td>
    <td>#48</td>
    <td>AlF<sub>3</sub>-Na<sub>3</sub>AlF<sub>6</sub><br>1000°<br>7.5-92.5(wt%)<br>2.5-97.5(wt%)</td>
    <td>1040°<br>2.68<br>2.8</td>
    <td>1080°<br>2.77<br>2.86</td>
    <td>1000°<br>2.86<br>88</td>
  </tr>
  <tr>
    <td>53</td>
    <td>AlF<sub>3</sub> - Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>38 39</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>#6</td>
    <td>AlF<sub>3</sub>-Na<sub>3</sub>AlF<sub>6</sub><br>1000°<br>11.6-88.4(wt%)</td>
    <td>1040°<br>2.68</td>
    <td>1080°<br>2.77</td>
    <td>1000°<br>2.86<br>88</td>
  </tr>
  <tr>
    <td>54</td>
    <td>Li<sub>3</sub>AlF<sub>6</sub> - Na<sub>3</sub>AlF<sub>6</sub></td>
    <td>35 36</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>#3</td>
    <td>Li<sub>3</sub>AlF<sub>6</sub>-Na<sub>3</sub>AlF<sub>6</sub><br>740<br>880</td>
    <td>2.12°<br>2.82°</td>
    <td>1.18°<br>1.80°</td>
    <td>(±10%)</td>
  </tr>
  <tr>
    <td>55</td>
    <td>LiF-NaF-KF(40.5-13-45.5)<br>LiF-NaF-KF(40.5-13-45.5)</td>
    <td>49</td>
    <td>Homispherical Pt crucible (R = 0.16Ω)</td>
    <td>Current electrodes: crucible and Pt sphere; potential electrodes: crucible and surrounding sphere</td>
    <td>No bridge: VVM and ammeter</td>
    <td>.5</td>
    <td>N.S.</td>
    <td>N.S.</td>
    <td>NaF-ZrF<sub>4</sub>-UF<sub>4</sub><br>565°<br>53.5-46.5(wt%)<br>50-40-1(wt%)</td>
    <td>730°<br>0.78<br>0.79</td>
    <td>885°<br>0.88<br>1.08</td>
    <td>(±10%)</td>
  </tr>
  <tr>
    <td>56</td>
    <td>NaF-ZrF<sub>4</sub>-UF<sub>4</sub></td>
    <td>49</td>
    <td>#55</td>
    <td>#55</td>
    <td>#55</td>
    <td>#55</td>
    <td>#55</td>
    <td>#55</td>
    <td>NaF-ZrF<sub>4</sub>-UF<sub>4</sub><br>565°<br>53.5-46.5(wt%)<br>50-40-1(wt%)</td>
    <td>730°<br>0.78<br>0.79</td>
    <td>885°<br>0.88<br>1.08</td>
    <td>(±10%)</td>
  </tr>
</table>

*Interpolated from a linear plot of x vs. T
° = T measured (°K)
T° = T melting (°K)

---

## Page 19

REFERENCES

1. Janz, G. J. and R. D. Reeves, "Molten-Salt Electrolytes - Transport Properties," in Adv. in Electrochem. and Elec. Eng., Vol. 5, C. W. Tobias, Ed., John Wiley and Sons, New York, 1967.

2. Sundheim, B. R., "Transport Properties of Liquid Electrolytes" in Fused Salts, B. R. Sundheim, Ed., McGraw-Hill, New York, 1964.

3. Klemm, A., "Transport Properties of Molten Salts," in Molten Salt Chemistry, M. Blander, Ed., John Wiley and Sons, New York, 1964.

4. Grjotheim, K. and K. Matiasovsky, Tidsskr. Kjemi Bergv. Metallurgi, 26, 226 (1966).

5. Grimes, W. R., "Materials Problems in Molten Salt Reactors," in Materials and Fuels for High Temperature Nuclear Energy Applications by M. T. Simnad and L. R. Zumwalt, the M.I.T. Press, Mass., 1964.

6. Yaffe, I. S. and E. R. Van Artsdalen, J. Phys. Chem., 60, 1125 (1956).

7. Jones, G. and R. C. Josephs, J. Am. Chem. Soc., 50, 1049 (1928).

8. Grahame, D. C., J. Am. Chem. Soc., 63, 1207 (1941).

9. Daniels, F., et al., Experimental Physical Chemistry, 5th ed., McGraw-Hill, New York, 1956, p. 396.

10. Glasstone, S. and D. Lewis, Elements of Physical Chemistry, Van Nostrand, Princeton, New Jersey, 1960, p. 430.

11. Jones, G. and G. M. Bollinger, J. Am. Chem. Soc., 53, 411 (1931).

12. Cuthbertson, J. W. and J. Waddington, Trans Faraday Soc., 32, 745 (1936).

---

## Page 20

13. Liu, C.H., K. E. Johnson, and H. A. Laitinen, in Molten Salt Chemistry, M. Blander, Ed., Interscience Publishers, New York, 1964, p. 715.

14. Robbins, G. D. and J. Braunstein, Reactor Chemistry Division Annual Progress Report for Period Ending December 31, 1967, ORNL-4229, p. 57.

15. Jones, G. and S. M. Christian, J. Am. Chem. Soc., 57, 272 (1935).

16. Warburg, E., Wied. Ann. Physik, 67, 493 (1899).

17. Warburg, E., Drude Ann. Physik, 6, 125 (1901).

18. Neumann, E., Wied. Ann. Physik, 67, 500 (1899).

19. Grahame, D. C., J. Electrochem. Soc., 99, 370C (1952).

20. Grahame, D. C., Ann. Rev. Phys. Chem., 6, (1955), pp. 345-6.

21. Delahay, P., New Instrumental Methods in Electrochemistry, Interscience Publishers, New York, 1954, pp. 146-168.

22. Robinson, R. A. and R. H. Stokes, Electrolyte Solutions, Butterworths, London, 2nd ed.(revised), 1965, pp. 88-95.

23. Nichol, J. C. and R. M. Fuoss, J. Am. Chem. Soc., 77, 198 (1955).

24. Hills, G. J. and K. E. Johnson, J. Electrochem. Soc., 108, 1013 (1961).

25. Hill, D. L., G. J. Hills, L. Young, and J. O'M. Bockris, J. Electroanal. Chem., 1, 79 (1959).

26. Buckle, E. R. and P. E. Tsaoussoglou, J. Chem. Soc., London, 667 (1964).

27. De Nooijer, B., "The Electrical Conductivity of Molten Nitrates and Binary Nitrates," thesis, University of Amsterdam, The Netherlands, 1965.

---

## Page 21

28. Winterhager, H. and L. Werner, Forschungsber. des Wirtschafts-u. Verkehrsministeriums Nordrhein-Westfalen, No. 438, 1957.
29. Ibid., No. 341, 1956.
30. Oberdorfer, G., Lehrbuch der Elektrotechnik, Bd.II, 1944, p. 212.
31. Janz, G. J., Molten Salts Handbook, Academic Press, New York, 1967.
32. Ryschkewitsch, E., Z. Elektrochem., 39, 531 (1933).
33. Yaffe, I. S. and E. R. Van Arsdale, Chemistry Division Semiannual Progress Report for Period Ending June 20, 1956, ORNL-2159, p. 77.
34. Fairstein, E., Instrumentation and Controls Semiannual Progress Report for Period Ending July 31, 1955, ORNL-1997, p. 9.
35. Yim, E. W. and M. Feinleib, J. Electrochem. Soc., 104, 622 (1957).
36. Ibid., 626 (1957).
37. Brown, E. A. and B. Porter, "U.S. Department of Interior, Bureau of Mines," I28.23:6500 (1964).
38. Edwards, J. D., C. S. Taylor, L. A. Cosgrove, and A. S. Russell, J. Electrochem. Soc., 100, 508 (1953).
39. Edwards, J. D., C. S. Taylor, A. S. Russell, and L. F. Maranville, ibid., 99, 527 (1952).
40. Landon, G. J. and A. R. Ubbelohde, Proc. Royal Soc., A240, 160 (1957).
41. Bronstein, H. R. and M. A. Bredig, Chemistry Division Annual Progress Report for Period Ending June 20, 1959, ORNL-2782, p. 59.

---

## Page 22

42. Ibid., J. Am. Chem. Soc., 80, 2077 (1958).
43. Bronstein, H. R., A. S. Dworkin, and M. A. Bredig, Chemistry Division Annual Progress Report for Period Ending June 20, 1960, ORNL-2983, p. 65.
44. Mackenzie, J. D., J. Chem. Phys., 32, 1150 (1960).
45. Ibid., Rev. Sci. Instr., 27, 297 (1956).
46. Baak, T., Acta Chem. Scand., 8, 1727 (1954).
47. Bajcsy, J., M. Malinovsky, and K. Matiasovsky, Electrochim. Acta, 7, 543 (1962).
48. Thompson, M. deK. and A. L. Kaye, Trans. Electrochem. Soc., 67, 169 (1935).
49. Greene, N. D., ORNL-CF-54-8-64 (1954).
50. Selivanov, V. G. and V. V. Stender, Russian J. Inorg. Chem., 4, 934 (1959).
51. Meerson, G. A. and M. P. Smirnov, Khimiva Redkikh Elementov, Akad. Nauk SSSR, 2, 133 (1955).
52. Batslavik, E. and A. I. Belyayev, Russian J. Inorg. Chem. 3, No. 4, 324 (1958).
53. Pearson, T. G. and J. Waddington, Disc. Faraday Soc., 1, 307 (1947).
54. Malmstadt, H. V. and C. G. Enke, Electronics for Scientists, W. A. Benjamin, New York, 1962, p. 273.
55. Dike, P. H., Rev. Sci. Instr., 2, 379 (1931).

---

## Page 23

Figure 1: Wheatstone bridge: parallel-component balancing arm.

Figure 2: Equivalent circuit of cell in absence of reaction.

Figure 3: Equivalent circuit of solution resistance and electrode-solution interfacial capacitance in absence of reaction.

---

## Page 24

ORNL-DWG 68-2218

Z_r

R_s        C_s

Figure 4: Equivalent circuit including reaction.

ORNL-DWG 68-2219

R_s        C_s

θ

R_s        C_s

θ        R_r        C_r

CONSTANT FREQUENCY

Figure 5: Equivalent circuit for faradaic impedance studies.

---

## Page 25

APPENDIX I
IMPEDANCE BRIDGES

A. WHEATSTONE BRIDGE, NO CAPACITORS(34)

B. JONES BRIDGE(7,55)
   B. (WHEATSTONE BRIDGE, R AND C IN PARALLEL)

C. KELVIN BRIDGE(38)

D. THOMSON BRIDGE(47)
   Z = IMPEDANCE OF CONNECTIONS

E. THOMSON "TYPE" BRIDGE(28,29)
   (EMPLOYED BY WINTER-HAGER AND WERNER)
   Z = IMPEDANCE OF CONNECTIONS

F. CAREY-FOSTER BRIDGE(48)
   (CELL AND S ARE INTERCHANGEABLE)

---

## Page 26

APPENDIX II

For the sake of completeness, references to those cryolite systems which could not be consulted in the original are listed in this appendix. An indication of their content, together with the secondary source, is given.

Batashev, K. and A. Zhurin, Metallurg, 10, 67 (1935); C.A., 30, 70189 (1936).

(κ of KF-AlF3 system vs. T)

Batashev, K. P., Legkie Metally, 10, 48 (1936); ref. 4.

(κ of cryolite vs. T)

Batashev, cited by Mashovets in The Electrometallurgy of Aluminum (Russian), 1938; ref. 53.

(Λm of cryolite + NaF and cryolite + AlF6)

Vayna, A., Alluminio, 19, 215 (1950); C. A., 44, 10,549d (1950) and ref. 4.

(κ of cryolite vs. T; κ of cryolite with additions of NaF, CaF2, or AlF3 near 1000°C)

Abramov, G. A., M. M. Vetyukov, I. P. Gupalo, A. A. Kostyukov, and L. N. Lozhkin, "Teoreticheskie osnovy electrometalurgii aluminia," Metallurizdat, Moscow (1953); ref. 4.

(κ of cryolite vs. T)

Ponomarev, V. G., F. M. Kolomilskii, Yu. M. Putilin, Izvest. Vysshikh. Ucheb., Zavedenii, Tsvetnaya Met., 1958, No. 6, 78; C.A., 53, 14,670i (1959).

(κ of K2TiF6 vs. T)

Belyaev, A. I., Tsvetnye Metally, 31, No. 10, 61 (1958); C.A., 53, 6832i (1959).

(κ of cryolite with additions of LiF, NaF, BeF2, MgF2, CaF2, BaF2, or AlF3)

---

## Page 27

Antipin, L. N., S. F. Vazhenin, and V. K. Shcherbakov, Nauch. Doklady Vysshei Shkoly, Met. 1958, 11; C.A., 55, 1241f (1961).

(κ of NaF/AlF₃ ratios of 1.6 to 3.9)

Antipin, L. N. and S. F. Vazhenin, Tsvetnye Metally, 31, No. 12, 56 (1958); C.A., 53, 7824e (1959).

(κ of cryolite with additions of CaF₂ or MgF₂)

Chu, Y. A. and A. I. Belyaev, Izvest. Vysshikh. Ucheb., Zavedeniĭ, Tsvetnaya Met., 2, No. 2, 69 (1959); C.A., 54, 24,025i (1960).

(κ of cryolite and cryolite with additions of LiF or BeF₂)

Belyaev, A. I. and E. A. Zhemchuzhina, Tsvetnye Metally, 33, No. 4, 45 (1960); C.A., 55, 1242a (1961).

(κ of NaF/AlF₃ ratio of 2.2 to 2.78 with additions of MgF₂)

Kuvakin, M. A. and P. S. Kusakin, Trudy Inst. Met., Akad. Nauk. SSSR, Unal. Filial, 5, 145 (1960); C.A., 55, 2255i (1961).

(κ of cryolite)

Belyaev, A. I., "Elektrolit alyuminievykh vann," Metallurgizdat, Moscow, 1961; ref. 4.

(κ of cryolite with BeF₂ additions up to 17 wt. % at 1000°C)

Matiasovsky, K., S. Ordzovensky, and M. Malinovsky, Chem. zvesti, 17, 839 (1963); ref. 4.

(κ of cryolite vs. T)

Vakhobov, A. V. and A. I. Belyaev, "Vliamie razlichnykh solevykh komponentov (dobavok) na elektroprovodnost elktrolita alyuminievykh vann," in "Fizicheskaya khima rasplavlemykh solei," ed. by The Institute of General and Inorganic Chemistry of the Soviet Academy of Science., Metallurgizdat,

---

## Page 28

Moscow, 1965, pp. 99-104; ref. 4.

(κ of cryolite with additions of LiF, MgF₂, CaF₂, BaF₂, or AlF₃ up to 20 wt. % at 1000°C)

---

## Page 29

INTERNAL DISTRIBUTION

1. R. K. Adams
2. G. M. Adamson
3. R. G. Affel
4. L. G. Alexander
5. A. L. Bacarella
6. C. F. Baes
7. S. J. Ball
8. C. E. Bamberger
9. C. J. Barton
10. H. F. Bauman
11. S. E. Beall
12. U. Bertocci
13. C. E. Bettis
14. E. S. Bettis
15. P. B. Bien
16. F. F. Blankenship
17. R. E. Blanco
18. E. G. Bohlmann
19. C. J. Borkowski
20. C. E. Boyd
21. J. Braunstein
22. M. A. Bredig
23. R. B. Briggs
24. H. R. Bronstein
25. G. D. Brunton
26. J. Brynestad
27. S. Cantor
28. W. L. Carter
29. G. I. Cathers
30. E. L. Compere
31. W. H. Cook
32. L. T. Corbin
33. J. L. Crowley
34. F. L. Culler, Jr.
35. J. M. Dale
36. D. G. Davis
37. S. J. Ditto
38. B. C. Duggins
39. L. A. Dunn
40. A. S. Dworkin
41. J. R. Engle
42. E. P. Epler
43. D. E. Ferguson
44. L. M. Ferris
45. H. A. Friedman
46. J. H. Frye, Jr.
47. E. L. Fuller
48. C. H. Gabbard
49. R. B. Gammage
50. L. O. Gilpatrick
51. W. R. Grimes
52. A. G. Grindell
53. R. H. Guymon
54. B. A. Hannaford
55. C. S. Harrill
56. P. N. Haubenreich
57. D. N. Hess
58. J. R. Hightower
59. M. R. Hill
60. B. F. Hitch
61. H. W. Hoffman
62. H. F. Holmes
63. R. W. Horton
64. T. L. Hudson
65. R. F. Hyland
66. H. Inouye
67. H. W. Jenkins
68. G. H. Jenks
69. W. H. Jordan
70. P. R. Kasten
71. M. T. Kelley
72. C. R. Kennedy
73. H. T. Kerr
74. S. S. Kirslis
75. H. W. Kohn
76. J. W. Krewson
77. C. E. Lamb
78. J. A. Lane
79. R. B. Lindauer
80. A. P. Litman
81. M. I. Lundin
82. R. N. Lyon
83. H. G. MacPherson
84. R. E. MacPherson
85. G. Mamantov
86. D. L. Manning
87. W. L. Marshall
88. C. D. Martin
89. H. E. McCoy
90. H. F. McDuffie
91. C. K. McGlothlan
92. C. J. McHargue
93. L. E. McNeese
94. R. E. Mesmer

---

## Page 30

95. A. S. Meyer
96. R. L. Moore
97. D. M. Moulton
98. T. R. Mueller
99. J. P. Nichols
100. E. L. Nicholson
101. L. C. Oakes
102. F. A. Posey
103. J. L. Redford
104. J. D. Redman
105-119. G. D. Robbins
120. R. C. Robertson
121. W. C. Robinson
122. K. A. Romberger
123-124. M. W. Rosenthal
125. R. G. Ross
126. H. C. Savage
127. Dunlap Scott
128. J. H. Shaffer
129. M. J. Skinner
130. G. P. Smith
131. R. W. Stelzner
132. H. H. Stone
133. R. A. Strehlow
134. J. R. Tallackson
135. R. E. Thoma
136. L. M. Toth
137. J. S. Watson
138. C. F. Weaver
139. A. M. Weinberg
140. J. R. Weir
141. M. E. Whatley
142. J. C. White
143. F. L. Whiting
144. J. P. Young
145-146. Central Research Library
147. Document Reference Section
148-150. Laboratory Records Dept.
151. Laboratory Records, ORNL
152. ORNL Patent Office

EXTERNAL DISTRIBUTION

153-154. D. F. Cope, AEC, ORO
155. A. Giambusso, AEC, Washington, D. C.
156. W. J. Larkin, AEC, ORO
157-158. T. W. McIntosh, AEC, Washington, D. C.
159. H. M. Roth, AEC, ORO
160-161. M. Shaw, AEC, Washington, D. C.
162. W. L. Smalley, AEC, ORO
163. R. F. Sweek, AEC, Washington, D. C.
164-178. Division of Technical Information Extension
179-180. Reactor Division, ORO
181. Research and Development Division, ORO