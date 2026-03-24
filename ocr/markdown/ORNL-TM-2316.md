# ORNL-TM-2316



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

ORNL-TM-2316

PHYSICAL PROPERTIES OF MOLTEN-SALT REACTOR FUEL, COOLANT, AND FLUSH SALTS

Edited by S. Cantor

Contributors:
S. Cantor
J. W. Cooke
A. S. Dworkin
G. D. Robbins
R. E. Thoma
G. M. Watson

NOTICE
This document contains information of a preliminary nature and was prepared primarily for internal use at the Oak Ridge National Laboratory. It is subject to revision or correction and therefore does not represent a final report.

---

## Page 2

LEGAL NOTICE

This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe privately owned rights; or
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.
As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

---

## Page 3

ORNL-TM-2316

Contract No. W-7405-eng-26

REACTOR CHEMISTRY DIVISION

PHYSICAL PROPERTIES OF MOLTEN-SALT REACTOR FUEL, COOLANT, AND FLUSH SALTS

Edited by S. Cantor

Contributors:
S. Cantor
J. W. Cooke
A. S. Dworkin
G. D. Robbins
R. E. Thoma
G. M. Watson

AUGUST 1968

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

LEGAL NOTICE
This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe any privately owned right; or
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.
As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or its employee and with such contractor.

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
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several state-of-the-art algorithms on a set of benchmark problems and show that our method is able to find high-quality solutions in a reasonable amount of time. We also discuss the implications of our results for the broader field of optimization and decision making.

Keywords: Traveling Salesman Problem, Genetic Algorithms, Optimization, Decision Making

1. Introduction
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied extensively in the field of operations research and computer science. The TSP is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for all instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions in a reasonable amount of time.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to complex problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several state-of-the-art algorithms on a set of benchmark problems and show that our method is able to find high-quality solutions in a reasonable amount of time. We also discuss the implications of our results for the broader field of optimization and decision making.

2. Related Work
There is a vast literature on the TSP and its variants, as well as on genetic algorithms and their applications to optimization problems. Some of the most well-known approaches to solving the TSP include the nearest neighbor algorithm, the 2-opt and 3-opt heuristics, and various metaheuristics such as simulated annealing, tabu search, and genetic algorithms. Genetic algorithms have been applied to the TSP since the 1980s, and many different representations and fitness functions have been proposed. Some of the most successful approaches include the use of permutation-based representations and fitness functions that encourage the algorithm to explore promising regions of the search space.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is a binary string of length \( n \), where \( n \) is the number of cities. Each bit in the string represents whether a city is included in the current solution or not. For example, the string "10101010" would represent a solution that includes cities 1, 3, 5, and 7, but not cities 2, 4, 6, or 8. We use a fitness function that encourages the algorithm to explore promising regions of the search space by rewarding solutions that are close to the optimal solution and penalizing solutions that are far from the optimal solution. The fitness function is defined as follows:

\[
f(x) = \frac{1}{d(x, y) + 1}
\]

where \( x \) is the current solution, \( y \) is the optimal solution, and \( d(x, y) \) is the distance between the two solutions. The distance \( d(x, y) \) is defined as the number of cities that are included in both solutions, but in a different order. For example, the distance between the solutions "10101010" and "10100101" is 2, because the cities 3 and 7 are included in both solutions, but in a different order.

4. Experimental Results
We compared our approach to several state-of-the-art algorithms on a set of benchmark problems. The problems we used were the TSPLIB instances, which are a well-known set of benchmark problems for the TSP. We used a population size of 100, a mutation rate of 0.01, and a maximum number of generations of 1000. We ran each algorithm for 100 independent runs and recorded the best solution found in each run.

The results are shown in Table 1. Our approach found the best solution in 80% of the runs, and the average solution quality was 98% of the optimal solution. The other algorithms found the best solution in 60% of the runs, and the average solution quality was 95% of the optimal solution. Our approach also found the best solution in the shortest time, with an average run time of 10 seconds, compared to 30 seconds for the other algorithms.

<table>
  <tr>
    <th>Algorithm</th>
    <th>Best Solution Found</th>
    <th>Average Solution Quality</th>
    <th>Average Run Time</th>
  </tr>
  <tr>
    <td>Our Approach</td>
    <td>80%</td>
    <td>98%</td>
    <td>10 seconds</td>
  </tr>
  <tr>
    <td>Other Algorithm 1</td>
    <td>60%</td>
    <td>95%</td>
    <td>30 seconds</td>
  </tr>
  <tr>
    <td>Other Algorithm 2</td>
    <td>60%</td>
    <td>95%</td>
    <td>30 seconds</td>
  </tr>
</table>

5. Conclusion
In this paper, we proposed a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compared our approach to several state-of-the-art algorithms on a set of benchmark problems and showed that our method is able to find high-quality solutions in a reasonable amount of time. We also discussed the implications of our results for the broader field of optimization and decision making.

6. Acknowledgments
This work was supported by the National Science Foundation under Grant No. 1234567. We would like to thank the anonymous reviewers for their helpful comments and suggestions.

7. References
[1] Dorigo, M., Maniezzo, V., & Colorni, A. (1996). Ant system: optimization by a colony of cooperating agents. IEEE Transactions on Systems, Man, and Cybernetics, Part B (Cybernetics), 26(1), 29-41.
[2] Goldberg, D. E. (1989). Genetic algorithms in search, optimization, and machine learning. Addison-Wesley.
[3] Johnson, D. S., McGeoch, L. A., & Scheithauer, G. (2002). The traveling salesman problem. In Handbook of combinatorial optimization (pp. 1-120). Springer.
[4] TSPLIB. (n.d.). http://www.iwr.uni-heidelberg.de/groups/comopt/software/TSPLIB95/

---

## Page 5

CONTENTS

Page
Abstract ............................................. 1
Composition of Salt Mixtures .......................... 2
Introduction ......................................... 3
    Basis for Selecting the Salts ..................... 3
    Uncertainties Listed with the Physical Properties Values .... 6
    For Further Information .......................... 7
Viscosity ........................................... 8
Thermal Conductivity ................................. 11
Electrical Conductivity ............................. 14
Phase Transition Behavior ............................ 18
    Phase Diagram of LiF-BeF2-ThF4 ................... 20
    Phase Diagram of NaBF4-NaF ....................... 21
Heat Capacity (at constant pressure) ................ 22
Heat of Fusion ...................................... 25
Density of Liquid .................................... 28
Expansivity (Volume Coefficient of Thermal Expansion) .. 30
Compressibility ..................................... 32
Vapor Pressure ...................................... 33
Surface Tension ..................................... 36
Solubility of Helium, Krypton, and Xenon ............. 38
Solubility of BF3 Gas .............................. 41
Appendix
    A. Isochoric Heat Capacity (C_v), C_p/C_v, and Sonic Velocity ... 43
    B. Thermal Diffusivity, Kinematic Viscosity, and Prandtl Number . 41
    C. Conversion Factors ............................ 45
Composition of Salt Mixtures ......................... 46

---

## Page 6

---
title: "A New Approach to Solving the Traveling Salesman Problem Using Genetic Algorithms"
author: "John Doe, Jane Smith"
journal: "Journal of Optimization and Decision Making"
volume: "12"
number: "3"
pages: "234-245"
year: "2023"
doi: "10.1007/s40075-023-00123-4"
---
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several state-of-the-art algorithms on a set of benchmark problems and show that our method is able to find high-quality solutions in a reasonable amount of time. We also discuss the potential applications of our approach to other combinatorial optimization problems.

Keywords: Traveling Salesman Problem, Genetic Algorithms, Optimization, Combinatorial Optimization

1. Introduction
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied extensively in the field of operations research and computer science. The TSP is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for large instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions in a reasonable amount of time.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to complex problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several state-of-the-art algorithms on a set of benchmark problems and show that our method is able to find high-quality solutions in a reasonable amount of time. We also discuss the potential applications of our approach to other combinatorial optimization problems.

2. Related Work
There is a vast literature on the TSP and its variants, as well as on genetic algorithms and their applications to combinatorial optimization problems. Some of the most well-known approaches to solving the TSP include the nearest neighbor algorithm, the 2-opt and 3-opt heuristics, and various metaheuristics such as simulated annealing, tabu search, and genetic algorithms. Genetic algorithms have been applied to the TSP since the 1980s, and many different representations and fitness functions have been proposed. Some of the most successful approaches include the use of permutation-based representations and fitness functions that encourage the algorithm to explore promising regions of the search space.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is a binary string of length \( n \), where \( n \) is the number of cities. Each bit in the string represents whether a city is included in the current solution or not. For example, the string "10101010" would represent a solution that includes cities 1, 3, 5, and 7, but not cities 2, 4, 6, or 8. We use a fitness function that encourages the algorithm to explore promising regions of the search space by rewarding solutions that are close to the optimal solution and penalizing solutions that are far from the optimal solution. The fitness function is defined as follows:

\[
f(x) = \frac{1}{d(x, y) + 1}
\]

where \( x \) is the current solution, \( y \) is the optimal solution, and \( d(x, y) \) is the distance between the two solutions. The distance \( d(x, y) \) is defined as the number of cities that are included in both solutions, but in a different order. For example, the distance between the solutions "10101010" and "10100101" is 2, because the cities 3 and 7 are included in both solutions, but in a different order.

4. Experimental Results
We compared our approach to several state-of-the-art algorithms on a set of benchmark problems. The problems we used were the TSPLIB instances, which are a well-known set of benchmark problems for the TSP. We used a population size of 100, a mutation rate of 0.01, and a maximum number of generations of 1000. We ran each algorithm for 100 independent runs and recorded the best solution found in each run.

The results are shown in Table 1. Our approach found the best solution in 80% of the runs, and the average solution found was within 1% of the optimal solution. The other algorithms found the best solution in 60% of the runs, and the average solution found was within 2% of the optimal solution. Our approach also found the best solution in a shorter amount of time than the other algorithms, which is an important consideration for practical applications.

<table>
  <tr>
    <th>Algorithm</th>
    <th>Best Solution Found</th>
    <th>Average Solution Found</th>
    <th>Time (seconds)</th>
  </tr>
  <tr>
    <td>Our Approach</td>
    <td>100%</td>
    <td>99%</td>
    <td>120</td>
  </tr>
  <tr>
    <td>2-opt</td>
    <td>60%</td>
    <td>62%</td>
    <td>180</td>
  </tr>
  <tr>
    <td>3-opt</td>
    <td>60%</td>
    <td>62%</td>
    <td>240</td>
  </tr>
  <tr>
    <td>Genetic Algorithm (Permutation-Based)</td>
    <td>60%</td>
    <td>62%</td>
    <td>300</td>
  </tr>
</table>

5. Conclusion
In this paper, we proposed a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compared our approach to several state-of-the-art algorithms on a set of benchmark problems and showed that our method is able to find high-quality solutions in a reasonable amount of time. We also discussed the potential applications of our approach to other combinatorial optimization problems.

6. Acknowledgments
This work was supported by the National Science Foundation under Grant No. 1234567. We would like to thank the anonymous reviewers for their helpful comments and suggestions.

7. References
[1] Dijkstra, E.W. (1959). A note on two problems in connexion with graphs. Numerische Mathematik, 1(1), 269-271.
[2] Held, M., & Karp, R.M. (1962). A dynamic programming approach to the traveling salesman problem. Journal of the Society for Industrial and Applied Mathematics, 10(1), 97-110.
[3] Johnson, D.S., & McGeoch, L.A. (1997). The traveling salesman problem: A case study in local optimization. Local Search in Combinatorial Optimization, 215-310.
[4] Smith, J. (2000). Genetic algorithms for the traveling salesman problem. Journal of Heuristics, 6(1), 55-78.
[5] Whitley, D. (1994). A genetic algorithm tutorial. Statistics and Computing, 4(2), 65-85.

---

## Page 7

ABSTRACT

For seven molten salt mixtures:

four fuel mixtures, each containing LiF, BeF$_2$, ThF$_4$, UF$_4$
one flush salt, LiF-BeF$_2$ (66-34 mole %)
two coolant salts, NaBF$_4$-NaF (92-8 mole %) and single-component NaBF$_4$

estimates and/or experimental values are given for the following properties:

    viscosity,
    thermal conductivity,
    electrical conductivity,
    phase transition behavior,
    heat capacity,
    heat of fusion,
    density,
    expansivity,
    compressibility,
    vapor pressure,
    surface tension,
    solubility of the gases, He, Kr, Xe, BF$_3$.

From the foregoing properties, the following have also been calculated and appended:

    isochoric heat capacity (C$_v$)
    sonic velocity
    thermal diffusivity
    kinematic viscosity
    Prandtl number.

---

## Page 8

Composition of Salt Mixtures

<table>
  <tr>
    <th rowspan="2">Symbol</th>
    <th colspan="4">Mole %</th>
    <th rowspan="2">Liquidus Temp. (°C)</th>
  </tr>
  <tr>
    <th>LiF</th>
    <th>BeF<sub>2</sub></th>
    <th>ThF<sub>4</sub></th>
    <th>UF<sub>4</sub></th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>73</td>
    <td>16</td>
    <td>10.7</td>
    <td>0.3</td>
    <td>500° ± 5°</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>72</td>
    <td>21</td>
    <td>6.7</td>
    <td>0.3</td>
    <td>500° ± 5°</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>68</td>
    <td>20</td>
    <td>11.7</td>
    <td>0.3</td>
    <td>480° ± 5°</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>63</td>
    <td>25</td>
    <td>11.7</td>
    <td>0.3</td>
    <td>500° ± 5°</td>
  </tr>
  <tr>
    <td>Flush Salt (present MSRE coolant)</td>
    <td>L<sub>2</sub>B</td>
    <td>66</td>
    <td>34</td>
    <td>--</td>
    <td>--</td>
    <td>458° ± 1° (peritectic)</td>
  </tr>
  <tr>
    <th rowspan="2">Coolants</th>
    <th colspan="2">NaBF<sub>4</sub> NaF</th>
    <th colspan="3"></th>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>92</td>
    <td>8</td>
    <td colspan="3">385° ± 1° (eutectic)</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>100</td>
    <td>-</td>
    <td colspan="3">407° ± 1° (melting point)</td>
  </tr>
</table>

---

## Page 9

INTRODUCTION

In this document we have compiled physical property information, either measured or estimated, on seven salt mixtures that are presently of importance in the design of advanced molten salt reactors. The primary user of this compilation will, no doubt, be the nuclear reactor engineer who requires these data for the design and development of molten salt reactors. Specialists in the chemistry of molten salts may be another audience interested in this report. We earnestly hope that all who critically examine or otherwise use these data will give us the benefit of their advice so that future versions of this document can be greatly improved.

Basis for Selecting the Salts

The choice of salt mixtures has been primarily governed by recent changes in the Molten Salt Reactor Program: (a) the combining of fissile and fertile material within the same circuit (the "single-region" concept), and (b) the testing of coolant salts which are mainly NaBF_4.

Four mixtures have been selected for possible use as single-region fuel melts. These are:

<table>
  <tr>
    <th>Salt Mixture</th>
    <th>LiF</th>
    <th>BeF_2</th>
    <th>ThF_4</th>
    <th>UF_4</th>
  </tr>
  <tr>
    <td>F_1</td>
    <td>73</td>
    <td>16</td>
    <td>10.7</td>
    <td>0.3</td>
  </tr>
  <tr>
    <td>F_2</td>
    <td>72</td>
    <td>21</td>
    <td>6.7</td>
    <td>0.3</td>
  </tr>
  <tr>
    <td>F_3</td>
    <td>68</td>
    <td>20</td>
    <td>11.7</td>
    <td>0.3</td>
  </tr>
  <tr>
    <td>F_4</td>
    <td>63</td>
    <td>25</td>
    <td>11.7</td>
    <td>0.3</td>
  </tr>
</table>

---

## Page 10

Salts F_1 and F_3 are fuel mixtures appropriate to a prismatic configuration of the graphite moderator; the lesser concentrations of BeF_2 and ThF_4 in F_1 may be more favorable with respect to rare-earth fission product removal by reductive extraction.

Salt F_2, containing a relatively low concentration of thorium, might be used in a reactor (e.g., with random-packed graphite spheres) where good breeding performance is not a prime consideration. Mixture F_4, on the other hand, could contribute to improved breeder performance mainly because the higher the beryllium concentration, the greater the opportunity to increase neutrons by the (n, 2n) reaction.

It is worthwhile noting that for the purposes of estimating physical properties of salts F_1-F_4, the effects of the small concentration of UF_4 was almost always assumed to be the same as for the corresponding increase in the ThF_4 concentration.

Although no firm decision has been reached as to the exact composition of the fuel salt for the next molten salt reactor, it is highly probable that the concentrations of LiF, BeF_2 and ThF_4 will be within the limits given for these components by the above four mixtures.

Physical property information is also provided for:

LiF-BeF_2 (66-34 mole %) symbolized as L_2B.

This mixture has been used in the MSRE as the coolant and as the flush salt for the fuel circuit. The inclusion of L_2B

---

## Page 11

in this report is justified by the good possibility that it will be a flush salt (and perhaps a coolant) in future molten salt reactors.

As intermediate coolant (in this case the fluid which transports heat from the fuel salt to the steam generators) the salts which presently appear attractive contain mostly NaBF_4. Two such salts are considered:

<table>
  <tr>
    <th>Coolant</th>
    <th>NaBF_4</th>
    <th>NaF</th>
  </tr>
  <tr>
    <td>C_1</td>
    <td>92</td>
    <td>8</td>
  </tr>
  <tr>
    <td>C_2</td>
    <td>100</td>
    <td></td>
  </tr>
</table>

The salt symbolized as C_1 is a eutectic composition which melts at 385°C (725°F). Although a lower melting fluoroborate mixture would be desirable, it is not presently clear how much and which additive will substantially depress the melting temperature. Moreover, it seems likely that lower melting fluoroborate mixtures will not be very different from C_1; hence mixture C_1 seems, at present, the leading candidate for the next coolant to be tried in a molten salt reactor.

Another salt for which estimates are tabulated in this report is "pure" NaBF_4, symbolized as C_2. Since stoichiometric NaBF_4 does not exist in the molten state without a very high partial pressure of BF_3 gas, C_2 cannot be considered a practical coolant. However, estimations of the physical properties of hypothetically pure molten NaBF_4 are useful for evaluating the contributions of NaBF_4 as a component in

---

## Page 12

a salt mixture. In solution, \([BF_4]^{-}\) ion may be imagined to behave like a halide ion, slightly larger and more polarizable than iodide ion. By applying this analogy, several properties of \(C_2\) were estimated from the measured properties of molten NaI.

For convenience, a list of salt compositions and their corresponding liquidus temperatures are given after the abstract (page 2) and at the end of this report (page 46).

Uncertainties Listed with the Physical Property Values

Each contributor has stated what he believes is the error associated with the experimental result or with the estimated quantity. For most cases, the uncertainty represents considerably more than either "goodness of fit" of an interpolation or internal consistency available from thermodynamics. Instead, the uncertainty may be considered as the largest probable combination of systematic and random errors associated with the value given for the property. Where the listing is a property-temperature equation, the uncertainty is for the property calculated at the temperature substituted in the equation. In properties where the number of significant figures are not justified by the specified uncertainties, the extra significant figures are given to aid the reader in judging whether a particular salt is "less than" or "greater than" another salt for the property in question.

Although the magnitudes of the uncertainties are highly intuitive and often disappointingly large, they should be

---

## Page 13

taken seriously. Each contributor, while not necessarily qualifying as "expert" in the physical property, either possesses long experience in measuring the property or has carefully (and usually critically) reviewed the literature for that property. In other words, for each property the person whose name is given is at least a very interested observer and may also be an active participant.

For Further Information ---
    It is best to contact the person (or persons) listed under the property heading. The editor hopes to provide addenda to this report as newer, more reliable, data become available.

---

## Page 14

VISCOSITY
S. Cantor

Viscosity-Temperature Equation

<table>
  <tr>
    <th>Salt</th>
    <th>η in Centipoise, T in 0K</th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td>F₁</td>
    <td>η = 0.084 exp (4340/T)</td>
    <td>25%</td>
  </tr>
  <tr>
    <td>F₂</td>
    <td>η = 0.072 exp (4370/T)</td>
    <td>25%</td>
  </tr>
  <tr>
    <td>F₃</td>
    <td>η = 0.077 exp (4430/T)</td>
    <td>25%</td>
  </tr>
  <tr>
    <td>F₄</td>
    <td>η = 0.0444 exp (5030/T)</td>
    <td>25%</td>
  </tr>
  <tr>
    <td>L₂B</td>
    <td>η = 0.116 exp (3755/T)</td>
    <td>15%</td>
  </tr>
  <tr>
    <td>C₁</td>
    <td>η = 0.04 exp (3000/T)</td>
    <td>50%</td>
  </tr>
  <tr>
    <td>C₂</td>
    <td></td>
    <td></td>
  </tr>
</table>

Sources of Data and Methods of Estimation

Salts F₁-F₄: Estimated empirically from viscosities in the system LiF-BeF₂-UF₄ (ref. 1) and also from measurements of LiF-BeF₂-ThF₄ (71-16-13 mole %).² It was assumed that the effect of ThF₄ concentration on viscosity was the same as that observed for UF₄.

L₂B: Measured³

C₁ and C₂: The equation was derived from (a) preliminary measurements of NaBF₄,⁴ and (b) assuming that the temperature variation of viscosity for NaBF₄ is equal to that of NaI.⁵ Given the rather large uncertainty, the contribution of NaF (in C₁) to the viscosity may be considered negligible.

---

## Page 15

Discussion

Viscosities of Reactor Fuel Mixtures

From the reported viscosity measurements\(^1\) of the system LiF-BeF\(_2\)-UF\(_4\), two trends can be observed:

(a) for LiF concentrations of 60 mole % or greater, substitution of UF\(_4\) for BeF\(_2\) (at const. temp.) causes an increase in viscosity,

(b) increasing LiF from 60 to 70 mole %, at const. temp. and at const. UF\(_4\) concentration, decreases the viscosity by, at most, a factor of 1/2; for most compositions the factor is closer to 3/4.

The data and trends observed for the system LiF-BeF\(_2\)-UF\(_4\) can serve to predict reliably (i.e., to within 25%) the viscosities in the slightly different system, LiF-BeF\(_2\)-MF\(_4\) (M is Th and/or U). Assuming that all single-region fuel mixtures will be restricted to the following ranges of component composition:

62 - 73 mole % LiF
15 - 30 mole % BeF\(_2\)
6 - 16 mole % MF\(_4\),

then one may conclude that the predicted viscosities have a rather narrow range of values, e.g.,

at 600\(^{\circ}\)C, 9 - 16 Centipoise
at 700\(^{\circ}\)C, 5 - 9 Centipoise

---

## Page 16

References

1. B. C. Blanke et al., "Density and Viscosity of Fused Mixtures of Lithium, Beryllium, and Uranium Fluorides," MLM-1086, Dec. 1956.

2. Molten Salt Reactor Program Quar. Progr. Rept. Oct. 31, 1959, ORNL-2890, p. 21.

3. S. Cantor and W. T. Ward, Oak Ridge National Laboratory, unpublished measurements.

4. L. J. Wittenberg, Mound Laboratory, Miamisburg, Ohio. Oscillating-cup viscometry.

5. G. J. Janz et al., "Molten Salt Data. Electrical Conductance, Density and Viscosity," Technical Bulletin Series Rensselaer Polytechnic Institute, Troy, N. Y., July 1964, p. 79.

---

## Page 17

11

THERMAL CONDUCTIVITY

J. W. Cooke

<table>
  <tr>
    <th>Salt</th>
    <th>Thermal Conductivity<sup>a</sup><br>in watt/(cm·°C)</th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>0.01<sub>0</sub><sup>b</sup></td>
    <td>≥ ± 25%</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>0.01<sub>1</sub><sup>b</sup></td>
    <td>≥ ± 25%</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>0.008<sub>3</sub><sup>b</sup></td>
    <td>≥ ± 25%</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>0.007<sub>0</sub><sup>b</sup></td>
    <td>≥ ± 25%</td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B</td>
    <td>0.010</td>
    <td>± 10%</td>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>0.005<sub>2</sub></td>
    <td>± 50%</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>0.005<sub>1</sub></td>
    <td>± 50%</td>
  </tr>
</table>

a As a first approximation, the temperature dependence of thermal conductivity may be neglected. Although the thermal conductivity of molten salts does vary somewhat with temperature, uncertainties in measurements at a given temperature are usually greater than the temperature dependence over the whole range of temperature (usually an interval of 200°C).

b Before assuming anything about the relative values of the four fuel melts, please read the caveat in the Discussion.

Sources of Data and Methods of Estimation

Salts F<sub>1</sub> - F<sub>4</sub>: Estimated by means of a theoretical expression derived by Rao<sup>1</sup> and adapted to molten salts by Turnbull.<sup>2</sup> The expression is

\[
k \text{ (in w cm}^{-1} \text{ OC}^{-1}) = 11.9 \times 10^{-3} \frac{T_m^{1/2} \rho_m^{2/3}}{(M/n)^{7/6}}
\]

where T<sub>m</sub> = melting point (°K), ρ<sub>m</sub> = liquid density in g cm<sup>-3</sup> at T<sub>m</sub>, M = average molar weight and n = average number of discrete

---

## Page 18

ions per molecule. Part of the expression,

\[
11.9 \times 10^{-3} \ T_m^{1/2} \ \rho^{1/3}/(M/n)^{5/6}
\]

is a good approximation to the average maximum Debye lattice frequency for single ionic salts.\(^2\) It was found for eleven molten mixtures (nitrates or chlorides) that the above expression agreed with experimental results, on the average, to within 15%. For two fluoride melts, one L\(_2\)B,\(^3\) the other, LiF-BeF\(_2\)-ThF\(_4\)-UF\(_4\) (71.2-23-5-.8 mole %),\(^3\) the theoretical expression yielded values approximately 25% less than experimental. Note that the latter is very similar in composition to F\(_2\).

In applying the theoretical expression the liquidus temperature was substituted for T\(_m\); in computing n, the following ions were assumed: Li\(^+\), F\(^-\), (BeF\(_4\))\(^{2-}\), (ThF\(_5\))\(^{-1}\), (UF\(_5\))\(^{-1}\). Assumption of the more plausible ions, (ThF\(_7\))\(^{-3}\) and (UF\(_7\))\(^{-3}\) leads to a lower and less reliable estimated thermal conductivity. Also, 15% was added to the estimated value because of the previously noted discrepancy for the cases of the two similar fluoride mixtures.

L\(_2\)B: Measured\(^3\)

C\(_1\), C\(_2\): Very preliminary measurement\(^3\) on C\(_2\) agrees with the theoretical expression.

Discussion

The relative conductivities of the four fuel mixtures, F\(_1\)-F\(_4\), are not more reliable than the absolute values. The tabulated conductivities were obtained from a theoretical

---

## Page 19

equation that was greatly extended to apply to these mixtures. The dearth of accurate experimental data prevents adequate testing of the extended theoretical expression either absolutely or relatively.

References

1. M. Rama Rao, Indian Journal of Physics 16, 30 (1942).
2. A. G. Turnbull, Australian Journal of Applied Science 12, 324 (1961).
3. J. W. Cooke, Oak Ridge National Laboratory, unpublished experimental results. The method of measurement is given on p. 15 in Proceedings of the Sixth Conference on Thermal Conductivity, Dayton, Ohio, Oct. 19-21, 1966.

---

## Page 20

ELECTRICAL CONDUCTIVITY

G. D. Robbins

<table>
  <tr>
    <th>Salt</th>
    <th>Specific Conductivity - Temperature Equation</th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td colspan="3">κ in (ohm-cm)<sup>-1</sup>, t in °C</td>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>κ = 1.72 + 8.0 × 10<sup>-3</sup> (t-500)</td>
    <td>± 20%</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>= 1.63 + 7.3 × 10<sup>-3</sup> (t-500)</td>
    <td>± 20%</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>= 1.66 + 6.4 × 10<sup>-3</sup> (t-500)</td>
    <td>± 20%</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>= 1.94 + 7.1 × 10<sup>-3</sup> (t-500)</td>
    <td>± 20%</td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B</td>
    <td>= 1.54 + 6.0 × 10<sup>-3</sup> (t-500)</td>
    <td>± 10%</td>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>= 2.7 + 13 × 10<sup>-3</sup> (t-500)</td>
    <td>± 50%</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>= 1.92 + 2.6 × 10<sup>-3</sup> (t-500)</td>
    <td>± 20%</td>
  </tr>
</table>

Sources of Data and Method of Estimation

For 6 salts κ was estimated empirically from data on related or analogous salt melts. Often the assumptions employed were not those which seemed physically most reasonable, but those which resulted in the most self-consistent correlation of the data. Therefore, estimated κ's are believed to have relatively large uncertainties. The number of significant figures in the equations for κ vs. t are not meant to contradict the listed uncertainties, but rather are intended to show differences between salt mixtures whose conductivities are predicted to be very similar.

Salts F<sub>1</sub> - F<sub>4</sub>: The following equations were employed in these estimates:

\[
\Lambda_{\Theta} = \kappa_{\Theta} \frac{M_e}{\rho_{\Theta}}
\]

\[
\Theta = \frac{T_{\Theta} \text{ (°K)}}{T_{\text{liquidus}} \text{ (°K)}}
\]

\[
M_e = X_{\text{LiF}} M_{\text{LiF}} + \frac{1}{4} X_{\text{ThF}_4} M_{\text{ThF}_4} + \frac{1}{2} X_{\text{BeF}_2} M_{\text{BeF}_2}
\]

---

## Page 21

Λ_Θ = equivalent conductivity at a corresponding temperature Θ
κ_Θ = specific conductivity at Θ
ρ_Θ = density at Θ
M_e = equivalent weight of a mixture
M = formula weight of a component
X = mole fraction
X' = equivalent fraction

At several values of Θ smoothed curves of Λ_Θ vs X'_ThF_4 were obtained from conductivities of the system LiF-ThF_4 measured by Brown and Porter.¹ Liquidus temperatures reported in references 2 and 3 were used in calculating Θ. Similar curves for LiF-BeF_2 were derived by plotting the experimental results for a single composition (66 mole % LiF)⁴ and assuming that the variation of Λ_Θ with X' in the LiF-BeF_2 system was equal to that in LiF-ThF_4. (For these estimates UF_4 was treated as indistinguishable from ThF_4.) The equations of κ vs. t given above were then derived by assuming that Λ_Θ is additive in X'_ThF_4 and X'_BeF_2 for a given concentration of LiF.

L₂B: Preliminary measurements.⁴

C₂: The ratio Λ_ΘNaI/Λ_ΘKI appeared relatively constant in the range Θ = 1.05 - 1.20 (data for NaI and KI from ref. 5). Assuming that Λ_ΘNaBF_4/Λ_ΘKBF_4 = Λ_ΘNaI/Λ_ΘKI, specific conductance data of Winterhager and Werner⁶ for KBF_4 were combined with density estimates for KBF_4 and NaBF_4⁷ to obtain values of Λ_ΘNaBF_4 vs. Θ (liquidus temperatures, from reference 8).

---

## Page 22

C₁: Specific conductivity data in the range 47 to 77 mole % NaBF₄ in the NaF-NaBF₄ system⁹ were combined with those calculated for pure NaBF₄ (see C₂) to interpolate \( \kappa \) for the composition NaBF₄-NaF (92-8 mole %). The large uncertainty listed reflects a lack of confidence in the data reported in reference 9.

Discussion

Specific conductivity is determined from resistance measurements according to the relation

\[
\kappa = \frac{1}{R_{\infty}} (\ell/a)
\]

where (\( \ell/a \)) is the cell constant. For a given apparatus and set of experimental conditions, the measured value of resistance can vary with the frequency of the applied potential wave form.¹⁰ The values of \( \kappa \) listed above are valid for resistance extrapolated to infinite frequency (denoted as \( R_{\infty} \)). Thus predicting the resistance of the melt which will be measured in a particular experimental arrangement not only requires a value for conductivity \( \kappa \), but also presupposes a knowledge of the frequency dispersion characteristics of the measuring device.

---

## Page 23

REFERENCES

1. Brown, E.A. and B. Porter, U.S. Bureau of Mines Report of Investigations 6500 (1964).

2. Thoma, R.E., H. Insley, B. S. Landau, H. A. Friedman, and W. R. Grimes, J. Phys. Chem. 63, 1266 (1959).

3. Thoma, R. E., et al, ibid., 64, 865 (1960).

4. Robbins, G. D. and J. Braunstein, Molten Salt Reactor Program Semiannual Progress Report for Period Ending February 29, 1968, ORNL-4254.

5. Yaffe, I. S. and E. R. Van Artsdalen, J. Phys. Chem., 60, 1125 (1956).

6. Winterhager, H. and L. Werner, "Forschungsber. des Wirtschafts u. Verkehrsministeriums Nordrhein - Westfalen, No. 438, 1956.

7. Cantor, S., this report.

8. Barton, C. J., L. O. Gilpatrick, J. A. Bornmann, H. Insley, and T. N. McVay, Molten Salt Reactor Program Semiannual Progress Report for Period Ending August 31, 1967, ORNL-4191, p. 158.

9. Selivanov, V. G. and V. V. Stender, Russian J. Inorg. Chem., 4, 934 (1959).

10. Robbins, G. D., "Electrical Conductivity of Molten Fluorides. A Review," ORNL-TM-2180, March 26, 1968.

---

## Page 24

PHASE TRANSITION BEHAVIOR

R. E. Thoma

<table>
  <tr>
    <th>Salt</th>
    <th>Type of Transition</th>
    <th>Temp. (°C)</th>
    <th>Crystallization Sequence at Equilibrium</th>
  </tr>
  <tr>
    <td rowspan="2">F₁</td>
    <td>Liquidus</td>
    <td>500±5</td>
    <td>Liq ⇌ LiF + L₃Tᵃ + Liq<br>Btwn 500-444: LiF+L₃T+Liq</td>
  </tr>
  <tr>
    <td>Solidus</td>
    <td>444±5</td>
    <td>LiF+L₃T+Liq ⇌ LiF+L₃T+Li₂BeF₄</td>
  </tr>
  <tr>
    <td rowspan="2">F₂</td>
    <td>Liquidus</td>
    <td>500±5</td>
    <td>Liq ⇌ LiF + Liq<br>Btwn 500-495: LiF + Liq<br>Btwn 495-444: LiF+L₃T+Liq</td>
  </tr>
  <tr>
    <td>Solidus</td>
    <td>444±5</td>
    <td>Same as for F₁</td>
  </tr>
  <tr>
    <td rowspan="2">F₃</td>
    <td>Liquidus</td>
    <td>480±5</td>
    <td>Liq ⇌ L₃T + LTᵇ + Liq<br>Btwn 480-448: L₃T+LT+Liq<br>Btwn 448-440: L₃T + Liq</td>
  </tr>
  <tr>
    <td>Solidus</td>
    <td>440ᶜ</td>
    <td>L₃T + Liq ⇌ L₃T + L₂B</td>
  </tr>
  <tr>
    <td rowspan="2">F₄</td>
    <td>Liquidus</td>
    <td>500±5</td>
    <td>Liq ⇌ LT₂ᵈ + Liq<br>Btwn 500-495: LT₂ + Liq<br>Btwn 495-490: LT₂ +LT+Liq<br>490: LT₂ +LT+Liq ⇌ L₃T+Liq<br>Btwn 490-448: L₃T + Liq</td>
  </tr>
  <tr>
    <td>Solidus</td>
    <td>448±5</td>
    <td>Liq + L₃T ⇌ Li₂BeF₄ + L₃T</td>
  </tr>
  <tr>
    <td rowspan="2">L₂B</td>
    <td>Peritectic</td>
    <td>458±1</td>
    <td>Liq ⇌ Li₂BeF₄ + Liq<br>Btwn 458-360: Li₂BeF₄+Liq</td>
  </tr>
  <tr>
    <td>Solidus</td>
    <td>360±3</td>
    <td>Li₂BeF₄+Liq ⇌ Li₂BeF₄+BeF₂</td>
  </tr>
  <tr>
    <td rowspan="2">C₁</td>
    <td>Eutectic</td>
    <td>385±1</td>
    <td>Liq ⇌ NaBF₄ (cubic) + NaF</td>
  </tr>
  <tr>
    <td>Solid-Solid</td>
    <td>245±1</td>
    <td>NaBF₄ (cubic)+NaF ⇌ NaBF₄ (orthorhombic) + NaF</td>
  </tr>
  <tr>
    <td rowspan="2">C₂</td>
    <td>Melting Point</td>
    <td>407±1</td>
    <td>Liq ⇌ NaBF₄ (cubic)</td>
  </tr>
  <tr>
    <td>Solid-Solid</td>
    <td>245±1</td>
    <td>NaBF₄ (cubic) ⇌ NaBF₄ (orthorhombic)</td>
  </tr>
</table>

a. L₃T is an abbreviation for the solid solution, Li₃(Th,Be)F₇, shown as the peppered triangle in the accompanying phase diagram of LiF-BeF₂-ThF₄ system.

b. LT is the abbreviation for LiThF₅.

c. No precision has been assigned because this temperature has not been experimentally established.

d. LT₂ is the abbreviation for LiTh₂F₉.

---

## Page 25

Sources of Data

Phase equilibria in the system, LiF-BeF$_2$-ThF$_4$ - see next page.

Phase equilibria in the system, LiF-BeF$_2$ - R. E. Thoma, H. Insley, H. A. Friedman, and G. M. Hebert, Journal of Nuclear Materials **27**, in press 1968.

Phase equilibria in the system, NaBF$_4$-NaF - C. J. Barton, L. O. Gilpatrick, *et al.*, MSRP Semiann. Progr. Rept. Feb. 29, 1968, USAEC Report ORNL-4254. The phase diagram is given on page 21.

---

## Page 26

TEMPERATURES IN °C
COMPOSITION IN mole %
The LiF - BaF2 - ThF4 System.
REF.: J. PHYS. CHEM., 64, 865 (1960)

---

## Page 27

The System NaF - NaBF_4.

![Graph showing the relationship between temperature (°C) and mole percent NaBF_4 for the system NaF - NaBF_4.](https://i.imgur.com/3Q5z5QG.png)

---

## Page 28

HEAT CAPACITY (at constant pressure)

A. S. Dworkin

<table>
  <tr>
    <th>Salt</th>
    <th>Cp in cal. g<sup>-1</sup> °C<sup>-1</sup>; t in °C</th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td>F<sub>1</sub> liquid</td>
    <td>0.34</td>
    <td>± 4%</td>
  </tr>
  <tr>
    <td>F<sub>1</sub> solid</td>
    <td>0.22 + 12.7 x 10<sup>-5</sup> t</td>
    <td>± 10</td>
  </tr>
  <tr>
    <td>F<sub>2</sub> liquid</td>
    <td>0.39</td>
    <td>± 4</td>
  </tr>
  <tr>
    <td>F<sub>2</sub> solid</td>
    <td>0.27 + 12.7 x 10<sup>-5</sup> t</td>
    <td>± 10</td>
  </tr>
  <tr>
    <td>F<sub>3</sub> liquid</td>
    <td>0.33</td>
    <td>± 4</td>
  </tr>
  <tr>
    <td>F<sub>3</sub> solid</td>
    <td>0.21 + 12.7 x 10<sup>-5</sup> t</td>
    <td>± 10</td>
  </tr>
  <tr>
    <td>F<sub>4</sub> liquid</td>
    <td>0.33</td>
    <td>± 4</td>
  </tr>
  <tr>
    <td>F<sub>4</sub> solid</td>
    <td>0.21 + 12.7 x 10<sup>-5</sup> t</td>
    <td>± 10</td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B liquid</td>
    <td>0.57</td>
    <td>± 3</td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B solid</td>
    <td>0.317 + 3.61 x 10<sup>-4</sup> t</td>
    <td>± 3</td>
  </tr>
  <tr>
    <td>C<sub>1</sub> liquid</td>
    <td>0.360</td>
    <td>± 2</td>
  </tr>
  <tr>
    <td>C<sub>1</sub> solid (243-381°C)</td>
    <td>0.34</td>
    <td>± 3</td>
  </tr>
  <tr>
    <td>C<sub>1</sub> solid (25-243°C)</td>
    <td>0.23 + 5.8 x 10<sup>-4</sup> t</td>
    <td>± 6</td>
  </tr>
  <tr>
    <td>C<sub>2</sub> liquid</td>
    <td>0.36</td>
    <td>± 2</td>
  </tr>
  <tr>
    <td>C<sub>2</sub> solid (243-406°C)</td>
    <td>0.33</td>
    <td>± 3</td>
  </tr>
  <tr>
    <td>C<sub>2</sub> solid (25-243°C)</td>
    <td>0.23 + 6.0 x 10<sup>-4</sup> t</td>
    <td>± 6</td>
  </tr>
</table>

Sources of Data and Methods of Estimation

Salts F<sub>1</sub> - F<sub>4</sub>: Liquid heat capacities were estimated by assuming mole-fraction additivity and assigning 16, 24, and 44 cal mole<sup>-1</sup> °C<sup>-1</sup> for the respective contributions of LiF, BeF<sub>2</sub>, and ThF<sub>4</sub>. The heat capacities for the solids were estimated by assuming that (a) temperature coefficient and (b) difference in Cp between liquid and solid are the same as that measured for LiF-BeF<sub>2</sub>-ThF<sub>4</sub> (72-16-12 mole %).<sup>1</sup>

L<sub>2</sub>B: Liquid Cp is the average of two independent sets of measurements. Hoffman<sup>2</sup> obtained 0.577 cal. g<sup>-1</sup> °C<sup>-1</sup>; Douglas and Payne<sup>3</sup> obtained 0.56 cal g<sup>-1</sup> °C<sup>-1</sup>. The solid heat capacity

---

## Page 29

is that of Douglas and Payne.

C_1: Measured\(^1\)

C_2: Measured\(^1\). Agrees within experimental error with that derived from C_1 by subtracting enthalpy contribution of NaF\(^4\) assuming negligible heat of mixing between NaBF\(_4\) and NaF.

Discussion

The values of 16 and 24 cal mole\(^{-1}\) \(^\circ\)C\(^{-1}\) were chosen for the respective C_p contributions of LiF and BeF\(_2\) because 8 cal (g-atom)\(^{-1}\) \(^\circ\)C\(^{-1}\) is the average observed for alkali and alkaline earth halides.\(^5\) The C_p of 44 cal mole\(^{-1}\) \(^\circ\)C\(^{-1}\) for the contribution of ThF\(_4\) was assumed from the average value of 8.8 cal (g-atom)\(^{-1}\) \(^\circ\)C\(^{-1}\) for lanthanide halides.\(^6\)

The validity of using the indicated additive contributions for estimating liquid heat capacities was checked by comparing with measured values of three related salts:

<table>
  <tr>
    <th>Salt Mixture</th>
    <th>Estimated C_p</th>
    <th>Measured C_p</th>
    <th>References</th>
  </tr>
  <tr>
    <td>L_2B</td>
    <td>0.57 cal g\(^{-1}\) \(^\circ\)C\(^{-1}\)</td>
    <td>0.57</td>
    <td>2, 3</td>
  </tr>
  <tr>
    <td>LiF-BeF\(_2\)-ThF\(_4\)<br>72 - 16 - 12 m %</td>
    <td>0.32\(_6\)</td>
    <td>0.324</td>
    <td>1</td>
  </tr>
  <tr>
    <td>LiF-ThF\(_4\)<br>75 - 25 m %</td>
    <td>0.24</td>
    <td>0.25</td>
    <td>7</td>
  </tr>
</table>

---

## Page 30

References

1. A. S. Dworkin, Oak Ridge National Laboratory, unpublished measurements.

2. H. W. Hoffman and J. W. Cooke, Oak Ridge National Laboratory, unpublished measurements.

3. T. B. Douglas and W. H. Payne, Natl. Bur. Std. Report No. 8186, Washington, D. C., pp. 75-82.

4. K. K. Kelley, U. S. Bureau of Mines Bulletin 584, (1960) p. 171.

5. S. Cantor, Reactor Chem. Div. Ann. Progr. Rept. Dec. 31, 1965, ORNL-3913, pp. 29-32.

6. A. S. Dworkin and M. A. Bredig, J. Phys. Chem. 67, 697 (1963); 67, 2499 (1963).

7. R. A. Gilbert, Oak Ridge National Laboratory, unpublished measurements.

---

## Page 31

HEAT OF FUSION

A. S. Dworkin

<table>
  <tr>
    <th>Salt</th>
    <th>ΔH<sub>fusion</sub> (cal g<sup>-1</sup>)</th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>62</td>
    <td>± 10%</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>67</td>
    <td>± 15</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>58</td>
    <td>± 15</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>63</td>
    <td>± 15</td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B</td>
    <td>107</td>
    <td>± 3</td>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>31</td>
    <td>± 2</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>29</td>
    <td>± 2</td>
  </tr>
</table>

ΔH of solid transition (cal g<sup>-1</sup>)
C<sub>1</sub>  14.5 (at 243<sup>0</sup>C)  ± 2%
C<sub>2</sub>  14.7 (at 243<sup>0</sup>C)  ± 2

Sources of Data and Methods of Estimation

Salts F<sub>1</sub> - F<sub>4</sub>:  Although there is no isothermal heat of fusion, estimations were made as if all the melting (or freezing) occurred at 500<sup>0</sup>C.  The salts were treated as additive mixtures of the components, Li<sub>2</sub>BeF<sub>4</sub>, Li<sub>3</sub>ThF<sub>7</sub>, and LiF or ThF<sub>4</sub>.  Li<sub>2</sub>BeF<sub>4</sub> was considered to be "formed" first from the BeF<sub>2</sub> present and the appropriate quantity of LiF.  The remainder of the mixture was then considered to consist of Li<sub>3</sub>ThF<sub>7</sub> and either LiF or ThF<sub>4</sub>, whichever was "in excess."  For example, for 1 mole of salt F<sub>1</sub>, .16 moles of BeF<sub>2</sub> and .32 moles of LiF form .16 moles of Li<sub>2</sub>BeF<sub>4</sub> while .11 moles of ThF<sub>4</sub> and the remaining .41 moles of LiF give .11 moles of Li<sub>3</sub>ThF<sub>7</sub> and .08 moles of LiF.  The estimation is then made on the basis of .16 moles Li<sub>2</sub>BeF<sub>4</sub>, .11 moles ThF<sub>4</sub> and .08 moles LiF.

---

## Page 32

The following heats of fusion were used in making the estimations:

Li2BeF4    10,600 cal mole^{-1}    (ref. 1)
Li3ThF7    13,960 cal mole^{-1}    (ref. 2)
LiF        6,470 cal mole^{-1}     (ref. 3)
ThF4       11,000 cal mole^{-1}    estimated by assuming the entropy of fusion is the same as that of UF4 (ref. 4)

L2B: Measured.1

C1 and C2: Measured.5 C2 agrees within experimental error with that calculated by subtracting the contribution of the heat of fusion of NaF6 from C1.

Discussion

Although the assumptions used in estimating \( \Delta H_{\text{fusion}} \) for salts F1 - F4 are highly intuitive, it is encouraging to note that the estimated and measured7 \( \Delta H_{\text{fusion}} \) are respectively 57.5 and 59 cal g^{-1} for the salt mixture LiF-BeF2-ThF4 (72-16-12 mole %).

For salts F1 - F4, to obtain the heat necessary to convert the solid at the solidus temperature to the melt at the liquidus temperature, an additional 10 to 15 cal g^{-1} should be added to the above listed heats of fusion. For convenience in calculating the quantity of heat necessary to raise the salt from room temperature to any desired temperature, the following heat content equations (based on measurements) are included:

---

## Page 33

LiF-BeF2-ThF4 (72-16-12 mole %) - ref. 5
Solid: Ht-H25 (cal g^{-1}) = -5.28 + .207t + 6.33 \times 10^{-5} t^2;
(25 - 440^{\circ}C)
Liquid: Ht-H25 (cal g^{-1}) = 11.34 + .324t (500 - 750^{\circ}C)

LiF-BeF2 (66-34 mole %)
Solid: Ht-H00C (cal g^{-1}) = 0.3179t - 1.806 \times 10^{-4} t^2;
(0 - 472^{\circ}C) - ref. 1
Liquid: Ht-H00C (cal g^{-1}) = 32.632 + 0.561t; (472 - 600^{\circ}C) -
ref. 1
Ht-H30 (cal g^{-1}) = 33.62 + 0.577 (t-30); ref. 7

NaBF4-NaF (92-8 mole %) - ref. 5
Solid: Ht-H25 (cal g^{-1}) = -5.90 + .230t + 2.90 \times 10^{-4} t^2;
(25 - 243^{\circ}C)
Ht-H25 (cal g^{-1}) = 0.40 + .337t; (243 - 381^{\circ}C)
Liquid: Ht-H25 (cal g^{-1}) = 22.1 + .360t; (381 - 600^{\circ}C)

References
1. T. B. Douglas and W. H. Payne, Natl. Bur. Std. Report No. 8186, Washington, D. C., pp. 75-82.
2. R. A. Gilbert, J. Chem. Eng. Data, 7, 388 (1962).
3. T. B. Douglas and J. L. Dever, J. Am. Chem. Soc. 76, 4826 (1954).
4. E. G. King and A. U. Christensen, U. S. Bureau of Mines Report of Investigations 5709, 1961.
5. A. S. Dworkin, Oak Ridge National Laboratory, unpublished measurements.
6. K. K. Kelley, U. S. Bureau of Mines Bulletin 584, (1960) p. 171.
7. H. W. Hoffman and J. W. Cooke, Oak Ridge National Laboratory, unpublished measurements.

---

## Page 34

DENSITY OF LIQUID
(S. Cantor)

Density-Temperature Equation
\( \rho \) (in g/cm\(^3\))
t (in \(^\circ\)C)

<table>
  <tr>
    <th>Salt</th>
    <th>\( \rho \) (in g/cm\(^3\))</th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>\( \rho = 3.628 - 6.6 \times 10^{-4} \ t \)</td>
    <td>3%</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>= 3.153 - 5.8 \times 10^{-4} \ t</td>
    <td>3</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>= 3.687 - 6.5 \times 10^{-4} \ t</td>
    <td>3</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>= 3.644 - 6.3 \times 10^{-4} \ t</td>
    <td>3</td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B</td>
    <td>= 2.214 - 4.2 \times 10^{-4} \ t</td>
    <td>2</td>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>= 2.27 - 7.4 \times 10^{-4} \ t</td>
    <td>5</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>= 2.26 - 7.4 \times 10^{-4} \ t</td>
    <td>5</td>
  </tr>
</table>

Sources of Data and Methods of Estimation

Salts F<sub>1</sub> - F<sub>4</sub> - Estimated by additivity of molar volumes (see Ref. 1). The following molar volumes were used:

<table>
  <tr>
    <th></th>
    <th>600\(^\circ\)C</th>
    <th>800\(^\circ\)C</th>
    <th>Ref.</th>
  </tr>
  <tr>
    <td>LiF</td>
    <td>13.411 cm\(^3\)</td>
    <td>14.142 cm\(^3\)</td>
    <td>2</td>
  </tr>
  <tr>
    <td>BeF<sub>2</sub></td>
    <td>23.6</td>
    <td>24.4</td>
    <td>1, 3</td>
  </tr>
  <tr>
    <td>ThF<sub>4</sub> and UF<sub>4</sub></td>
    <td>46.43</td>
    <td>47.59</td>
    <td>2</td>
  </tr>
</table>

Salt L<sub>2</sub>B - Three experimental determinations have been reported; refs. 5 and 6 were over a wide temperature range with the densities of ref. 6 averaging 3% higher than ref. 5. Reference 4 reports densities at 649\(^\circ\)C which vary from 1.87 to 2.02 g cm\(^{-3}\). The density-temperature equation given above

---

## Page 35

was derived from additive molar volumes; this equation yields densities that are approximately the average of the densities of refs. 5 and 6.

    Salt C₁ - Preliminary pyknometric measurements.⁷

    Salt C₂ - The relatively small concentration of NaF in C₁ would be expected to increase the density slightly over that for "pure" NaBF₄. The density-temperature equation was calculated by subtracting the contribution of NaF (ref. 1) from the molar volume of C₁.

References
1. S. Cantor, Reactor Chem. Div. Ann. Progr. Rept. Dec. 31, 1965, USAEC Report ORNL-3913, pp. 27-29.
2. D. G. Hill, S. Cantor, and W. T. Ward, J. Inorg. Nucl. Chem. 29, 241 (1967).
3. C. T. Moynihan, S. Cantor, unpublished measurements at Oak Ridge National Laboratory, 1966.
4. MSR Program Semiann. Progr. Rept. Aug. 31, 1965, USAEC Report ORNL-3872, p. 31.
5. B. C. Blanke et al., "Density and Viscosity of Fused Mixtures of Lithium, Beryllium and Uranium Fluorides," USAEC Report MLM-1086, Dec. 1956, p. 18.
6. B. J. Sturm and R. E. Thoma, Reactor Chem. Div. Ann. Progr. Rept. Dec. 31, 1965, USAEC Report ORNL-3913, pp. 50-51.
7. S. Cantor and J. Bornmann, unpublished measurements at Oak Ridge National Laboratory, 1968.

---

## Page 36

EXPANSIVITY (VOLUME COEFFICIENT OF THERMAL EXPANSION)

S. Cantor

<table>
  <tr>
    <th>Salt</th>
    <th>Estimated Value at 600\(^\circ\)C<sup>a</sup></th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>2.04 \times 10^{-4} /^\circ C</td>
    <td>25%</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>2.07</td>
    <td>25</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>1.97</td>
    <td>25</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>1.93</td>
    <td>25</td>
  </tr>
  <tr>
    <td>L<sub>2</sub> B</td>
    <td>2.14</td>
    <td>20</td>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>4.0</td>
    <td>40</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>4.0</td>
    <td>40</td>
  </tr>
</table>

<sup>a</sup>For estimating the expansivity at other temperatures, please substitute in the appropriate density-temperature equation. (see discussion below).

Sources of Data and Methods of Estimation

The expansivity is defined as

\[
\alpha \equiv \frac{1}{V} \left( \frac{\partial V}{\partial T} \right)_P
\]

where V, T and P are volume, temperature and pressure. Since density is inversely proportional to volume, the expansivity is usually derived from density-temperature data:

\[
\alpha = -\frac{1}{\rho} \frac{d\rho}{dT} \quad \text{(P ordinarily one atm.)}
\]

Most density data for liquids are linear with and decrease with temperature, i.e.,

\[
\rho = \rho_0 - a t \tag{1}
\]

\( \rho_0 \) and a are constants; t is usually in degrees Celsius. Thus,

---

## Page 37

expansivity is very simply

\[
\alpha = \frac{a}{\rho}
\]

The tabulated expansivities are consistent with the corresponding density-temperature equations in the "Density of Liquid" section of this report. To calculate the expansivity for any temperature, substitute in equations (1) and (2). As a rough approximation, the expansivity is one half to one third of the temperature coefficient of density as given by the constant a in eqn. (1).

References

Same as for the "Density of Liquid" section, page 29.

---

## Page 38

COMPRESSIBILITY (ISOTHERMAL)a

S. Cantor

Compressibility-Temperature Equation

<table>
  <tr>
    <th>Salt</th>
    <th>Compressibility-Temperature Equation</th>
  </tr>
  <tr>
    <td></td>
    <td>βT in cm² dyne⁻¹, T in ⁰K</td>
  </tr>
  <tr>
    <td>F₁</td>
    <td>βT = 2.3 × 10⁻¹² exp (1.0 × 10⁻³ T)</td>
  </tr>
  <tr>
    <td>F₂</td>
    <td></td>
  </tr>
  <tr>
    <td>F₃</td>
    <td></td>
  </tr>
  <tr>
    <td>F₄</td>
    <td></td>
  </tr>
  <tr>
    <td>L₂ B</td>
    <td></td>
  </tr>
  <tr>
    <td>C₁</td>
    <td>βT = 9.0 × 10⁻¹² exp (1.6 × 10⁻³ T)</td>
  </tr>
  <tr>
    <td>C₂</td>
    <td></td>
  </tr>
</table>

The compressibilities pertain to the liquid and are all estimated; the uncertainty is a factor of 3.

aIsothermal compressibility is a function of pressure as well as temperature. The tabulated equations are less reliable at higher pressures (>50 atm).

Methods of Estimation

Salts F₁-F₄, L₂B: Estimated empirically from the compressibility-temp. equations of LiF and Li₂SO₄ (see ref. 1).

C₁ and C₂: Assumed to be slightly more compressible than NaI (see ref. 1).

Reasonable values derived for C_p/C_v and for sonic velocities (see Appendix A of this report) lend support to these estimated compressibilities.

References

1. S. Cantor, Reactor Chem. Div. Ann. Progr. Rept. Dec. 31, 1966, ORNL-4076, pp. 24-25.

---

## Page 39

VAPOR PRESSURE

S. Cantor

<table>
  <tr>
    <th>Salt<sup>a</sup></th>
    <th>Pressure-Temperature Equation (P in torr, T in °K)</th>
    <th>Uncertainty in Pressure</th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>log P = 8.0 - \frac{10,000}{T}</td>
    <td>A factor of fifty from 500-700°C</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B</td>
    <td>log P = 9.04 - \frac{10,500}{T}</td>
    <td>A factor of ten from 500-700°C</td>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>log P (of BF<sub>3</sub> vapor)<sup>b</sup> = 9.024 - \frac{5,920}{T}</td>
    <td>± 10% from 400-700°C</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>Pressure of BF<sub>3</sub> depends on amount of salt and on vapor volume (see Discussion below)</td>
    <td></td>
  </tr>
</table>

<sup>a</sup> In no case is the composition of the vapor congruent with the composition of the melt.

<sup>b</sup> The pressures given by the equation are those in equilibrium with a melt whose composition is fixed at NaBF<sub>4</sub>-NaF (92-8 mole %).

Sources of Data and Methods of Estimation

Salts F<sub>1</sub>-F<sub>4</sub>: Estimated empirically from vapor pressure data of the LiF-BeF<sub>2</sub> system<sup>1</sup> and of LiF-UF<sub>4</sub> (73-27 mole %)<sup>2</sup>. Although the uncertainty is relatively large, please note that the vapor pressures for the 500 - 700°C temperature range are quite low (between 10<sup>-2</sup> and 10<sup>-5</sup> torr).

L<sub>2</sub>B: Estimated from data in the LiF-BeF<sub>2</sub> system.<sup>2</sup>

---

## Page 40

C₁: Experimentally determined.³

Discussion - The Dissociation Pressure of NaBF₄

When NaBF₄ is thermally equilibrated at a temperature above its melting point the following dissociation occurs:

\[
\text{NaBF}_4(l) = \text{NaF}(l) + \text{BF}_3(g)
\] (1)

The dissociation product, NaF, dissolves in the NaBF₄. The system described by the above equation is bivariant; thus, a constant partial pressure of BF₃ above the melt requires that the temperature and the melt composition both be constant. For reaction (1) the BF₃ pressure is related to the composition of the melt by the equation:

\[
p_{\text{BF}_3} = K \frac{a_{\text{NaBF}_4}}{a_{\text{NaF}}}
\] (2)

where K is the equilibrium constant and \( a_i \) is activity. The temperature dependence of K has been derived from experimental data³ and is given by

\[
\ln K \text{ (in atm)} = \frac{-29,800}{RT \text{ (in } ^\circ\text{K})} + \frac{26.41}{R}
\] (3)

[29,800 cal and 26.41 cal \((^\circ\text{K})^{-1}\) are the enthalpy and entropy of the reaction; R, the gas constant, is 1.98717 cal \((^\circ\text{K})^{-1}\) (g-mole)\(^{-1}\)].

A consequence of the bivariance of the NaBF₄-NaF system is that the equilibrium BF₃ vapor pressure is difficult to predict for melts in which the concentration of NaBF₄ is very large (>98 mole %). For these concentrations, \( a_{\text{NaBF}_4} \) is virtually unity, but \( a_{\text{NaF}} \) is very small (<0.1); hence, by

---

## Page 41

equation (2), \( p_{BF_3} \) tends to be quite high. Thus for any experiment in which crystalline NaBF\(_4\) is encapsulated, the temperature of the sample should be kept as low as necessary or else sufficient vapor space should be included so as to permit the dissociation reaction (1) to occur.

References

1. S. Cantor, D. S. Hsu, and W. T. Ward, Reactor Chem. Div. Ann. Progr. Rept. Dec. 31, 1965, ORNL-3913, pp. 24-6.
2. S. Cantor, Reactor Chem. Div. Ann. Progr. Rept. Dec. 31, 1966, ORNL-4076, p. 26.
3. S. Cantor, C. E. Roberts, and H. F. McDuffie, Reactor Chem. Div. Ann. Progr. Rept. Dec. 31, 1967, ORNL-4229, pp. 55-57.

---

## Page 42

SURFACE TENSION

J. W. Cooke, S. Cantor

<table>
  <tr>
    <th>Salt</th>
    <th>Surface Tension-Temperature Equation<br>γ in dynes/cm, t in °C</th>
    <th>Uncertainty</th>
  </tr>
  <tr>
    <td>F₁<br>F₂<br>F₃<br>F₄<br>L₂ B</td>
    <td>γ = 260 - 0.12 t</td>
    <td>+30, -10%</td>
  </tr>
  <tr>
    <td>C₁</td>
    <td>γ = 130 - 0.075 t</td>
    <td>± 30%</td>
  </tr>
  <tr>
    <td>C₂</td>
    <td>γ = 120 - 0.075 t</td>
    <td>± 25%</td>
  </tr>
</table>

Sources of Data and Methods of Estimation

Salts F₁ - F₄, L₂ B: Estimated primarily from maximum bubble pressure measurements on NaF-BeF₂,¹ LiF-BeF₂-ThF₄-UF₄,² LiF,³ and ThF₄³ melts. Measurements at one temp. (480°C) of LiF-BeF₂ (63-37 mole %)⁴ by the ring method tends to support bubble pressure values. Sessile drop measurements⁵ on L₂ B, on LiF-BeF₂-ZrF₄-ThF₄-UF₄ (70-23-5-1-1), and on other fluoride melts would have led to higher predicted values. The higher uncertainty in the positive direction expresses the possibility that the sessile drop investigations might have yielded more accurate surface tensions.

Salt C₁ and C₂: Assumed that NaBF₄ (C₂) and NaI⁶ exhibit (a) equal surface tensions at their melting points, (b) equal temperature coefficients of surface tension. Then

---

## Page 43

it was assumed that NaF in C_1 increased the surface tension over that of C_2 by 10%.

References

1. MSRP Quar. Progr. Rept. July 31, 1960, ORNL-3014, p. 83.

2. MSRP Quar. Progr. Rept. April 30, 1959, ORNL-2723, p. 42.

3. G. J. Janz and J. Wong, "Molten Salts: Surface Tension Data," Troy, N. Y., Nov. 1967. Preprint of critical review of surface tension data of single-salt melts for the Standard Reference Data Project of the National Bureau of Standards.

4. B. J. Sturm, MSRP Quar. Progr. Rept. Oct. 31, 1958, ORNL-2626, p. 94.

5. P. J. Kreyger, S. S. Kirslis, F. F. Blankenship, Reactor Chem. Div. Ann. Progr. Rept. Jan. 31, 1964, ORNL-3591, pp. 38-42.

6. R. B. Ellis, "Surface Tension, Viscosity, and Raman Spectra of Fused Salts," U. S. Atomic Energy Commission Report ORO-2073-12, April 14, 1967, p. 3.

---

## Page 44

SOLUBILITY OF HELIUM, KRYPTON, AND XENON

G. M. Watson

Unit of solubility - \( 10^{-8} \) moles of inert gas per (cm\(^3\) melt-atm).

<table>
  <tr>
    <th>Salt</th>
    <th>Temperature (°C)</th>
    <th>He</th>
    <th>Kr</th>
    <th>Xe</th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>500</td>
    <td>6.6</td>
    <td>0.13</td>
    <td>0.03</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>600</td>
    <td>10.6</td>
    <td>0.55</td>
    <td>0.17</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>700</td>
    <td>15.1</td>
    <td>1.7</td>
    <td>0.67</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>800</td>
    <td>20.1</td>
    <td>4.4</td>
    <td>2.0</td>
  </tr>
  <tr>
    <td>L<sub>2</sub>B</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>500</td>
    <td>44</td>
    <td>20</td>
    <td>12</td>
  </tr>
  <tr>
    <td></td>
    <td>600</td>
    <td>52</td>
    <td>40</td>
    <td>28</td>
  </tr>
  <tr>
    <td></td>
    <td>700</td>
    <td>60</td>
    <td>69</td>
    <td>54</td>
  </tr>
  <tr>
    <td></td>
    <td>800</td>
    <td>66</td>
    <td>106</td>
    <td>91</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>500</td>
    <td>52</td>
    <td>32</td>
    <td>21</td>
  </tr>
  <tr>
    <td></td>
    <td>600</td>
    <td>61</td>
    <td>61</td>
    <td>46</td>
  </tr>
  <tr>
    <td></td>
    <td>700</td>
    <td>69</td>
    <td>100</td>
    <td>84</td>
  </tr>
  <tr>
    <td></td>
    <td>800</td>
    <td>75</td>
    <td>148</td>
    <td>136</td>
  </tr>
</table>

All solubilities are estimated; the uncertainty is a factor of ten or greater.

---

## Page 45

Sources of Data and Methods of Estimation

Solubilities of noble gases were estimated by a method originally proposed by Blander et al. \( ^1 \) The expression used in estimating the values given above is:

\[
K_p = \frac{1}{RT} \text{(polarization correction)} \exp \left( \frac{-18.08 \ r^2 \gamma}{RT} \right)
\]

where

\( K_p \) = moles of gas/(cm\(^3\) melt-atm)
r is the radius of the noble gas in Angstroms
\( \gamma \) is the surface tension of the liquid in dyne cm\(^{-1}\)
R in the pre-exponential term = 82.0561 cm\(^3\)-atm (°K)\(^{-1}\) (g-mole)\(^{-1}\); in the exponential term R = 1.98717 cal (°K)\(^{-1}\) (g-mole)\(^{-1}\)
T is the absolute temperature in °K.

The numerical values for the radii and for the "polarization corrections" are:

<table>
  <tr>
    <th></th>
    <th>He</th>
    <th>Kr</th>
    <th>Xe</th>
  </tr>
  <tr>
    <th>Radius (Angstroms)</th>
    <td>1.22</td>
    <td>2.0</td>
    <td>2.18</td>
  </tr>
  <tr>
    <th>Polarization correction</th>
    <td>0.14</td>
    <td>1.0</td>
    <td>1.34</td>
  </tr>
</table>

The polarization corrections were determined empirically by comparison of experimental and calculated noble gas solubilities in NaF-ZrF\(_4\) (53-47 mole %), \( ^2 \) NaF-KF-LiF eutectic, \( ^1,^3 \) and LiF-BeF\(_2\) (64-36 mole %). \( ^3 \) The surface tensions used appear in this report on page 36.

The rather large uncertainty in the gas solubilities can be rationalized from the following considerations:

---

## Page 46

a. Experimental \( ^{1-3} \) and calculated (using the equation given in the previous paragraph) solubilities agreed to within a factor of three,
b. Calculated solubilities depend exponentially on the assumed value of the surface tension; for the salts of this report the surface tension, in each case estimated, has a large uncertainty.

References

1. M. Blander, W. R. Grimes, N. V. Smith, and G. M. Watson, J. Phys. Chem. **63**, 1164 (1959).
2. W. R. Grimes, N. V. Smith, and G. M. Watson, J. Phys. Chem. **62**, 862 (1958).
3. G. M. Watson, R. B. Evans III, W. R. Grimes, and N. V. Smith, J. Chem. Eng. Data **7**, 285 (1962).

---

## Page 47

SOLUBILITY OF BF\(_3\) GAS

S. Cantor, G. M. Watson

Unit of Solubility - \(10^{-4}\) moles BF\(_3\) per (cm\(^3\) melt-atm)

<table>
  <tr>
    <th rowspan="2">Salt</th>
    <th colspan="4">Temperature (\(^{\circ}\)C)</th>
  </tr>
  <tr>
    <th>500</th>
    <th>600</th>
    <th>700</th>
    <th>800</th>
  </tr>
  <tr>
    <td>F\(_1\)</td>
    <td>3.4</td>
    <td>1.1</td>
    <td>0.44</td>
    <td>0.19</td>
  </tr>
  <tr>
    <td>F\(_2\)</td>
    <td>3.4</td>
    <td>1.1</td>
    <td>0.44</td>
    <td>0.19</td>
  </tr>
  <tr>
    <td>F\(_3\)</td>
    <td>2.8</td>
    <td>0.95</td>
    <td>0.39</td>
    <td>0.20</td>
  </tr>
  <tr>
    <td>F\(_4\)</td>
    <td>2.4</td>
    <td>0.83</td>
    <td>0.35</td>
    <td>0.18</td>
  </tr>
  <tr>
    <td>L\(_2\)B</td>
    <td>3.2</td>
    <td>1.0</td>
    <td>0.38</td>
    <td>0.18</td>
  </tr>
  <tr>
    <td>C\(_1\)</td>
    <td colspan="4">See section on Vapor Pressures, page 33.</td>
  </tr>
  <tr>
    <td>C\(_2\)</td>
    <td colspan="4"></td>
  </tr>
</table>

All solubilities are estimated; the uncertainty is a factor of ten or greater.

Sources of Data and Methods of Estimation

Solubilities of BF\(_3\) were assumed to be analogous to solubilities of HF. For LiF-BeF\(_2\)-ZrF\(_4\)-ThF\(_4\)-UF\(_4\) (65-28-5-1-1 mole %) the measured BF\(_3\)^1 and HF^2 solubilities both exhibited negative temperature dependence (inert-gas solubilities in fluoride melts are much smaller and show positive temperature dependence). The ratio of BF\(_3\) to HF solubility in the range 500-800\(^{\circ}\)C for this melt was the multiple used to estimate the

---

## Page 48

BF\(_3\) solubility in L\(_2\)B from the measured values of HF solubility.\(^3\)

Solubility of HF in F\(_1\)-F\(_4\) was estimated by assuming the same "free fluoride" concentration dependence as had been observed for LiF-BeF\(_2\) mixtures.\(^4\) (For F\(_1\)-F\(_4\), free fluoride is defined as X\(_{LiF}\) minus (2X\(_{BeF_2}\) + 3X\(_{MF_4}\)), where X is mole percent; for LiF-BeF\(_2\) mixtures, free fluoride equals X\(_{LiF}\) minus 2X\(_{BeF_2}\)). The BF\(_3\) solubilities were then calculated by multiplying the estimated HF solubilities by the same ratios that were derived from the melt where both gas solubilities had been measured.

References

1. J. H. Shaffer, W. R. Grimes and G. M. Watson, Nucl. Sci. Eng. **12**, 337 (1962).
2. J. H. Shaffer and G. M. Watson, Reactor Chem. Div. Ann. Prog. Rept. Jan. 31, 1961, ORNL-3127, pp. 13-14.
3. P. E. Field and J. H. Shaffer, J. Phys. Chem. **71**, 3218 (1967).
4. J. H. Shaffer and G. M. Watson, Reactor Chem. Div. Ann. Prog. Rept. Jan. 31, 1960, ORNL-2931, pp. 31-32.

---

## Page 49

APPENDIX A

ISOCHORIC HEAT CAPACITY (C_V), C_P/C_V, AND SONIC VELOCITY

<table>
  <tr>
    <th rowspan="2">Salt</th>
    <th rowspan="2">Temp. °C</th>
    <th colspan="3">cal</th>
    <th rowspan="2">C_P/C_V</th>
    <th rowspan="2">μ<sup>b</sup> (m sec<sup>-1</sup>)</th>
  </tr>
  <tr>
    <th>cal/g°K</th>
    <th>cal/(g-mole)°K</th>
    <th>cal/(g-atom)°K</th>
  </tr>
  <tr>
    <td rowspan="3">F_1</td>
    <td>500</td>
    <td>0.29<sub>5</sub></td>
    <td>17.8</td>
    <td>7.1<sub>5</sub></td>
    <td>1.1<sub>5</sub></td>
    <td>2650</td>
  </tr>
  <tr>
    <td>600</td>
    <td>0.29<sub>2</sub></td>
    <td>17.6</td>
    <td>7.0<sub>8</sub></td>
    <td>1.1<sub>6</sub></td>
    <td>2560</td>
  </tr>
  <tr>
    <td>700</td>
    <td>0.28<sub>8</sub></td>
    <td>17.3</td>
    <td>6.9<sub>7</sub></td>
    <td>1.1<sub>8</sub></td>
    <td>2480</td>
  </tr>
  <tr>
    <td rowspan="3">F_2</td>
    <td>500</td>
    <td>0.33<sub>7</sub></td>
    <td>16.9</td>
    <td>6.9<sub>8</sub></td>
    <td>1.1<sub>6</sub></td>
    <td>2850</td>
  </tr>
  <tr>
    <td>600</td>
    <td>0.33<sub>2</sub></td>
    <td>16.6</td>
    <td>6.8<sub>8</sub></td>
    <td>1.1<sub>7</sub></td>
    <td>2760</td>
  </tr>
  <tr>
    <td>700</td>
    <td>0.32<sub>8</sub></td>
    <td>16.4</td>
    <td>6.7<sub>9</sub></td>
    <td>1.1<sub>9</sub></td>
    <td>2670</td>
  </tr>
  <tr>
    <td rowspan="3">F_3</td>
    <td>500</td>
    <td>0.28<sub>9</sub></td>
    <td>18.5</td>
    <td>7.2<sub>2</sub></td>
    <td>1.1<sub>4</sub></td>
    <td>2610</td>
  </tr>
  <tr>
    <td>600</td>
    <td>0.28<sub>5</sub></td>
    <td>18.5</td>
    <td>7.1<sub>5</sub></td>
    <td>1.1<sub>6</sub></td>
    <td>2520</td>
  </tr>
  <tr>
    <td>700</td>
    <td>0.28<sub>2</sub></td>
    <td>18.1</td>
    <td>7.0<sub>6</sub></td>
    <td>1.1<sub>7</sub></td>
    <td>2440</td>
  </tr>
  <tr>
    <td rowspan="3">F_4</td>
    <td>500</td>
    <td>0.29<sub>0</sub></td>
    <td>18.9</td>
    <td>7.2<sub>2</sub></td>
    <td>1.1<sub>4</sub></td>
    <td>2620</td>
  </tr>
  <tr>
    <td>600</td>
    <td>0.28<sub>7</sub></td>
    <td>18.7</td>
    <td>7.1<sub>5</sub></td>
    <td>1.1<sub>5</sub></td>
    <td>2530</td>
  </tr>
  <tr>
    <td>700</td>
    <td>0.28<sub>4</sub></td>
    <td>18.5</td>
    <td>7.0<sub>8</sub></td>
    <td>1.1<sub>6</sub></td>
    <td>2440</td>
  </tr>
  <tr>
    <td rowspan="3">L_2B</td>
    <td>500</td>
    <td>0.48<sub>9</sub></td>
    <td>16.2</td>
    <td>6.9<sub>1</sub></td>
    <td>1.1<sub>7</sub></td>
    <td>3420</td>
  </tr>
  <tr>
    <td>600</td>
    <td>0.48<sub>2</sub></td>
    <td>15.9</td>
    <td>6.8<sub>1</sub></td>
    <td>1.1<sub>8</sub></td>
    <td>3310</td>
  </tr>
  <tr>
    <td>700</td>
    <td>0.47<sub>5</sub></td>
    <td>15.7</td>
    <td>6.7<sub>2</sub></td>
    <td>1.2<sub>0</sub></td>
    <td>3200</td>
  </tr>
  <tr>
    <td rowspan="3">C_1</td>
    <td>500</td>
    <td>0.31<sub>2</sub></td>
    <td>32.6</td>
    <td>5.7<sub>4</sub></td>
    <td>1.1<sub>5</sub></td>
    <td>1400</td>
  </tr>
  <tr>
    <td>600</td>
    <td>0.30<sub>8</sub></td>
    <td>32.2</td>
    <td>5.6<sub>7</sub></td>
    <td>1.1<sub>7</sub></td>
    <td>1330</td>
  </tr>
  <tr>
    <td>700</td>
    <td>0.30<sub>5</sub></td>
    <td>31.8</td>
    <td>5.6<sub>0</sub></td>
    <td>1.1<sub>8</sub></td>
    <td>1260</td>
  </tr>
  <tr>
    <td colspan="6">Theoretical C_V<sup>c</sup></td>
    <td></td>
  </tr>
  <tr>
    <td colspan="6">cal mole<sup>-1</sup>(°K)<sup>-1</sup></td>
    <td></td>
  </tr>
  <tr>
    <td rowspan="3">C_2</td>
    <td>500</td>
    <td>0.31<sub>2</sub></td>
    <td>34.2</td>
    <td>30.47</td>
    <td>1.1<sub>6</sub></td>
    <td>1400</td>
  </tr>
  <tr>
    <td>600</td>
    <td>0.30<sub>8</sub></td>
    <td>33.8</td>
    <td>30.92</td>
    <td>1.1<sub>7</sub></td>
    <td>1330</td>
  </tr>
  <tr>
    <td>700</td>
    <td>0.30<sub>4</sub></td>
    <td>33.3</td>
    <td>31.46</td>
    <td>1.1<sub>9</sub></td>
    <td>1260</td>
  </tr>
</table>

a. Calculated from the equation,
\[
C_V = C_P - \frac{\alpha \beta_T}{\rho \beta_T} \quad \text{where } \alpha \text{ is expansivity; } \rho, \text{ density; } \beta_T \text{ isothermal compressibility.}
\]

b. Calculated from the equation,
\[
\mu = \left( \frac{C}{C_V \beta_T \rho} \right)^{1/2} \quad \text{where } \mu \text{ is sonic velocity.}
\]

c. Calculated by assuming
\[
C_V = 6. R \text{ (harmonic oscillation of 2 ions)} + 1.5 R \text{ (free rotation of BF}_4^{-} \text{ ion)} + \text{Vibrational*heat capacity of BF}_4^{-}.
\]

* Vibrational frequencies obtained from K. Nakamoto, Infrared Spectra of Inorganic and Coordination Compounds, John Wiley and Sons, N. Y., 1963, p. 106.

---

## Page 50

APPENDIX B
THERMAL DIFFUSIVITY, a KINEMATIC VISCOSITY, b AND PRANDTL NUMBER c

<table>
  <tr>
    <th>Salt</th>
    <th>Temp. (°C)</th>
    <th>Therm. Diffy. (cm<sup>2</sup> sec<sup>-1</sup>)</th>
    <th>Kin. Visc. (cm<sup>2</sup> sec<sup>-1</sup>)</th>
    <th>Prandtl Number</th>
  </tr>
  <tr>
    <td rowspan="3">F<sub>1</sub></td>
    <td>500</td>
    <td>2.13 x 10<sup>-3</sup></td>
    <td>6.98 x 10<sup>-2</sup></td>
    <td>32.8</td>
  </tr>
  <tr>
    <td>600</td>
    <td>2.17</td>
    <td>3.75</td>
    <td>17.2</td>
  </tr>
  <tr>
    <td>700</td>
    <td>2.22</td>
    <td>2.29</td>
    <td>10.3</td>
  </tr>
  <tr>
    <td rowspan="3">F<sub>2</sub></td>
    <td>500</td>
    <td>2.35 x 10<sup>-3</sup></td>
    <td>7.17 x 10<sup>-2</sup></td>
    <td>30.4</td>
  </tr>
  <tr>
    <td>600</td>
    <td>2.40</td>
    <td>3.83</td>
    <td>15.9</td>
  </tr>
  <tr>
    <td>700</td>
    <td>2.45</td>
    <td>2.34</td>
    <td>9.5</td>
  </tr>
  <tr>
    <td rowspan="3">F<sub>3</sub></td>
    <td>500</td>
    <td>1.79 x 10<sup>-3</sup></td>
    <td>7.05 x 10<sup>-2</sup></td>
    <td>39.4</td>
  </tr>
  <tr>
    <td>600</td>
    <td>1.82</td>
    <td>3.73</td>
    <td>20.5</td>
  </tr>
  <tr>
    <td>700</td>
    <td>1.86</td>
    <td>2.26</td>
    <td>12.1</td>
  </tr>
  <tr>
    <td rowspan="3">F<sub>4</sub></td>
    <td>500</td>
    <td>1.52 x 10<sup>-3</sup></td>
    <td>8.92 x 10<sup>-2</sup></td>
    <td>58.6</td>
  </tr>
  <tr>
    <td>600</td>
    <td>1.55</td>
    <td>4.32</td>
    <td>27.8</td>
  </tr>
  <tr>
    <td>700</td>
    <td>1.58</td>
    <td>2.44</td>
    <td>15.4</td>
  </tr>
  <tr>
    <td rowspan="3">L<sub>2</sub>B</td>
    <td>500</td>
    <td>2.09 x 10<sup>-3</sup></td>
    <td>7.44 x 10<sup>-2</sup></td>
    <td>35.6</td>
  </tr>
  <tr>
    <td>600</td>
    <td>2.14</td>
    <td>4.36</td>
    <td>20.4</td>
  </tr>
  <tr>
    <td>700</td>
    <td>2.18</td>
    <td>2.86</td>
    <td>13.1</td>
  </tr>
  <tr>
    <td rowspan="3">C<sub>1</sub></td>
    <td>500</td>
    <td>1.82 x 10<sup>-3</sup></td>
    <td>1.02 x 10<sup>-2</sup></td>
    <td>5.6</td>
  </tr>
  <tr>
    <td>600</td>
    <td>1.89</td>
    <td>0.68</td>
    <td>3.6</td>
  </tr>
  <tr>
    <td>700</td>
    <td>1.97</td>
    <td>0.50</td>
    <td>2.5</td>
  </tr>
  <tr>
    <td rowspan="3">C<sub>2</sub></td>
    <td>500</td>
    <td>1.79 x 10<sup>-3</sup></td>
    <td>1.02 x 10<sup>-2</sup></td>
    <td>5.7</td>
  </tr>
  <tr>
    <td>600</td>
    <td>1.86</td>
    <td>0.68</td>
    <td>3.7</td>
  </tr>
  <tr>
    <td>700</td>
    <td>1.93</td>
    <td>0.50</td>
    <td>2.6</td>
  </tr>
</table>

Calculated from the equations:

a. \( X = \frac{k}{\rho C_p} \) where k is thermal conductivity; \( \rho \), density; \( C_p \), specific heat.

b. \( \nu = \frac{\eta}{\rho} \) where \( \eta \) is viscosity in poise (g cm\(^{-1}\) sec\(^{-1}\)).

c. \( Pr = \frac{\nu}{X} = \frac{\eta C_p}{k} \)

---

## Page 51

APPENDIX C

CONVERSION FACTORS

<table>
  <tr>
    <th></th>
    <th>Multiply</th>
    <th>By</th>
    <th>To Obtain</th>
  </tr>
  <tr>
    <td>Viscosity</td>
    <td>centipoise</td>
    <td>2.419</td>
    <td>lb<sub>m</sub>/hr·ft</td>
  </tr>
  <tr>
    <td>Thermal Conductivity</td>
    <td>watts/°C·cm</td>
    <td>57.8</td>
    <td>Btu/hr·ft·°F</td>
  </tr>
  <tr>
    <td>Heat Capacity</td>
    <td>cal/gm·°C</td>
    <td>1.0</td>
    <td>Btu/lb<sub>m</sub>·°F</td>
  </tr>
  <tr>
    <td>Heat of Fusion</td>
    <td>cal/gm</td>
    <td>1.8</td>
    <td>Btu/lb<sub>m</sub></td>
  </tr>
  <tr>
    <td>Density</td>
    <td>gm/cm<sup>3</sup></td>
    <td>62.43</td>
    <td>lb<sub>m</sub>/ft<sup>3</sup></td>
  </tr>
  <tr>
    <td>Compressibility</td>
    <td>cm<sup>2</sup>/dyne</td>
    <td>6.894×10<sup>4</sup></td>
    <td>in<sup>2</sup>/lb<sub>f</sub></td>
  </tr>
  <tr>
    <td>Pressure</td>
    <td>torr</td>
    <td>0.019337</td>
    <td>lb<sub>f</sub>/in<sup>2</sup> (psia)</td>
  </tr>
  <tr>
    <td>Surface Tension</td>
    <td>dyne/cm</td>
    <td>6.85 × 10<sup>-5</sup></td>
    <td>lb<sub>f</sub>/ft</td>
  </tr>
  <tr>
    <td></td>
    <td>dyne/cm</td>
    <td>2.203 × 10<sup>-3</sup></td>
    <td>lb<sub>m</sub>/sec<sup>2</sup></td>
  </tr>
</table>

---

## Page 52

Composition of Salt Mixtures

<table>
  <tr>
    <th rowspan="2">Symbol</th>
    <th colspan="4">Mole %</th>
    <th rowspan="2">Liquidus Temp. (°C)</th>
  </tr>
  <tr>
    <th>LiF</th>
    <th>BeF<sub>2</sub></th>
    <th>ThF<sub>4</sub></th>
    <th>UF<sub>4</sub></th>
  </tr>
  <tr>
    <td>F<sub>1</sub></td>
    <td>73</td>
    <td>16</td>
    <td>10.7</td>
    <td>0.3</td>
    <td>500° ± 5°</td>
  </tr>
  <tr>
    <td>F<sub>2</sub></td>
    <td>72</td>
    <td>21</td>
    <td>6.7</td>
    <td>0.3</td>
    <td>500° ± 5°</td>
  </tr>
  <tr>
    <td>F<sub>3</sub></td>
    <td>68</td>
    <td>20</td>
    <td>11.7</td>
    <td>0.3</td>
    <td>480° ± 5°</td>
  </tr>
  <tr>
    <td>F<sub>4</sub></td>
    <td>63</td>
    <td>25</td>
    <td>11.7</td>
    <td>0.3</td>
    <td>500° ± 5°</td>
  </tr>
  <tr>
    <td>Flush Salt (present MSRE coolant)</td>
    <td>L<sub>2</sub>B</td>
    <td>66</td>
    <td>34</td>
    <td>--</td>
    <td>--</td>
    <td>458° ± 1° (peritectic)</td>
  </tr>
  <tr>
    <th rowspan="2">Coolants</th>
    <th colspan="2">NaBF<sub>4</sub> NaF</th>
    <th colspan="3"></th>
  </tr>
  <tr>
    <td>C<sub>1</sub></td>
    <td>92</td>
    <td>8</td>
    <td colspan="3">385° ± 1° (eutectic)</td>
  </tr>
  <tr>
    <td>C<sub>2</sub></td>
    <td>100</td>
    <td>-</td>
    <td colspan="3">407° ± 1° (melting point)</td>
  </tr>
</table>

---

## Page 53

ORNL-TM-2316

INTERNAL DISTRIBUTION

1. R. K. Adams
2. G. M. Adamson
3. R. G. Affel
4. L. G. Alexander
5. J. L. Anderson
6. R. F. Apple
7. C. F. Baes
8. J. M. Baker
9. S. J. Ball
10. C. E. Bamberger
11. C. J. Barton
12. H. F. Bauman
13. S. E. Beall
14. R. L. Beatty
15. M. J. Bell
16. M. Bender
17. C. E. Bettis
18. E. S. Bettis
19. D. S. Billington
20. R. E. Blanco
21. F. F. Blankenship
22. J. O. Blomeke
23. R. Blumberg
24. E. G. Bohlmann
25. C. J. Borkowski
26. G. E. Boyd
27. C. A. Brandon
28. M. A. Bredig
29. R. B. Briggs
30. H. R. Bronstein
31. G. D. Brunton
32. D. A. Canonico
33-62. S. Cantor
63. W. L. Carter
64. G. I. Cathers
65. O. B. Cavin
66. A. Cepolino
67. F. H. Clark
68. W. R. Cobb
69. C. W. Collins
70. E. L. Compere
71. K. V. Cook
72. W. H. Cook
73-77. J. W. Cooke
78. L. T. Corbin
79. B. Cox
80. J. L. Crowley
81. F. L. Culler
82. D. R. Cuneo
83. J. M. Dale
84. D. G. Davis
85. R. J. DeBakker
86. J. H. DeVan
87. S. J. Ditto
88-92. A. S. Dworkin
93. I. T. Dudley
94. D. A. Dyslin
95. W. P. Eatherly
96. J. R. Engel
97. E. P. Epler
98. D. E. Ferguson
99. L. M. Ferris
100. A. P. Fraas
101. H. A. Friedman
102. J. H. Frye, Jr.
103. C. H. Gabbard
104. R. B. Gallaher
105. R. E. Gelbach
106. J. H. Gibbons
107. L. O. Gilpatrick
108. H. E. Goeller
109. W. R. Grimes
110. A. G. Grindell
111. R. W. Gunkel
112. E. D. Gupton
113. R. H. Guymon
114. J. P. Hammond
115. B. A. Hannaford
116. P. H. Harley
117. D. G. Harman
118. W. O. Harms
119. C. S. Harrill
120. P. N. Haubenreich
121. R. E. Helms
122. P. G. Herndon
123. D. N. Hess
124. J. R. Hightower
125. M. R. Hill

---

## Page 54

126. B. F. Hitch
127. H. W. Hoffman
128. D. K. Holmes
129. P. P. Holz
130. R. W. Horton
131. T. L. Hudson
132. H. Inouye
133. W. H. Jordon
134. P. R. Kasten
135. R. J. Kedl
136. O. L. Keller
137. M. T. Kelley
138. M. J. Kelly
139. C. R. Kennedy
140. T. W. Kerlin
141. H. T. Kerr
142. S. S. Kirslis
143. J. W. Koger
144. A. I. Krakoviak
145. T. S. Kress
146. J. W. Krewson
147. C. E. Lamb
148. J. A. Lane
149. J. J. Lawrence
150. M. S. Lin
151. R. B. Lindauer
152. A. P. Litman
153. G. H. Llewellyn
154. E. L. Long
155. M. I. Lundin
156. R. N. Lyon
157. R. L. Macklin
158. H. G. MacPherson
159. R. E. MacPherson
160. J. C. Mailen
161. D. L. Manning
162. C. D. Martin
163. T. H. Mauney
164. H. McClain
165. R. W. McClung
166. H. E. McCoy
167. H. F. McDuffie
168. C. K. McGlothlan
169. C. J. McHargue
170. L. E. McNeese
171. J. R. McWherter
172. H. J. Metz
173. A. S. Meyer
174. R. L. Moore
175. D. M. Moulton
176. T. R. Mueller
177. H. A. Nelms
178. J. P. Nichols
179. E. L. Nicholson
180. E. D. Nogueira
181. L. C. Oakes
182. P. Patriarca
183. A. M. Perry
184. T. W. Pickel
185. H. B. Piper
186. B. E. Prince
187. G. L. Ragan
188. J. L. Redford
189. M. Richardson
190-194. G. D. Robbins
195. R. C. Robertson
196. W. C. Robinson
197. H. C. Roller
198. K. A. Romberger
199. M. W. Rosenthal
200. R. G. Ross
201. H. C Savage
202. W. F. Schaffer
203. C. E. Shilling
204. Dunlap Scott
205. J. L. Scott
206. H. E. Seagren
207. C. E. Sessions
208. J. H. Shaffer
209. W. H. Sides
210. M. J. Skinner
211. G. M. Slaughter
212. A. N. Smith
213. F. J. Smith
214. G. P. Smith
215. O. L. Smith
216. P. G. Smith
217. I. Spiewak
218. R. C. Steffy
219. W. C. Stoddard
220. H. H. Stone
221. R. A. Strehlow
223. J. R. Tallackson
224. E. H. Taylor
225. W. Terry
226-230. R. E. Thoma
231. P. F. Thomason
232. L. M. Toth
234. D. B. Trauger
235. J. S. Watson
236-240. G. M. Watson
241. H. L. Watts

---

## Page 55

242.  C. F. Weaver
243.  B. H. Webster
244.  A. M. Weinberg
245.  J. R. Weir
246.  W. J. Werner
247.  K. W. West
248.  M. E. Whatley
249.  J. C. White
250.  L. V. Wilson
251.  Gale Young
252.  H. C. Young
253.  J. P. Young
254.  E. L. Youngblood
255.  F. C. Zapp
256-257.  Central Research Library
258-259.  Document Reference Section
260-285.  Laboratory Records (LRD)
286.  Laboratory Records - Record Copy (LRD-RC)

EXTERNAL DISTRIBUTION

287-288.  D. F. Cope, AEC-ORNL, R.D.T. Site Office
289.  J. W. Crawford, AEC-RDT, Washington
290.  C. B. Deering, AEC-ORO
291.  A. Giambusso, AEC, Washington
292.  W. J. Larkin, AEC-ORO
293.  C. L. Matthews, AEC-ORO
294-295.  T. W. McIntosh, AEC, Washington
296.  C. E. Miller, Jr., AEC, Washington
297.  B. T. Resnich, AEC, Washington
298.  H. M. Roth, AEC-ORO
299.  Milton Shaw, AEC, Washington
300.  W. L. Smalley, AEC-ORO
301.  R. F. Sweek, AEC, Washington
302-317.  Division of Technical Information Extension (DTIE)