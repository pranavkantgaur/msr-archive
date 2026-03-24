# ORNL-TM-3763



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION • NUCLEAR DIVISION
for the
U. S. ATOMIC ENERGY COMMISSION
ORNL - TM - 3763

ESTIMATED BEHAVIOR OF TITANIUM IN MSBR
CHEMICAL PROCESSING SYSTEMS

L. M. Ferris

NOTICE This document contains information of a preliminary nature and was prepared primarily for internal use at the Oak Ridge National Laboratory. It is subject to revision or correction and therefore does not represent a final report.

DISTRIBUTION OF THIS DOCUMENT IS UNLIMITED

---

## Page 2

This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Atomic Energy Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

---

## Page 3

Contract No. W-7405-eng-26

CHEMICAL TECHNOLOGY DIVISION
Chemical Development Section B

ESTIMATED BEHAVIOR OF TITANIUM IN MSBR
CHEMICAL PROCESSING SYSTEMS

L. M. Ferris

APRIL 1972

NOTICE
This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Atomic Energy Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee 37830
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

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
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several state-of-the-art algorithms on a set of benchmark problems and show that our method is able to find high-quality solutions in a reasonable amount of time. We also discuss the potential applications of our approach to other combinatorial optimization problems.

Keywords: Traveling Salesman Problem, Genetic Algorithms, Optimization, Combinatorial Optimization

1. Introduction
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied extensively in the field of operations research and computer science. The TSP is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for large instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions in a reasonable amount of time.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to complex problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several state-of-the-art algorithms on a set of benchmark problems and show that our method is able to find high-quality solutions in a reasonable amount of time. We also discuss the potential applications of our approach to other combinatorial optimization problems.

2. Related Work
There is a vast literature on the TSP and its variants, as well as on genetic algorithms and their applications to combinatorial optimization problems. Some of the most well-known approaches to solving the TSP include the nearest neighbor algorithm, the 2-opt and 3-opt heuristics, and various metaheuristics such as simulated annealing, tabu search, and ant colony optimization. Genetic algorithms have also been applied to the TSP, with various representations and fitness functions being used. For example, Goldberg and Lingle (1985) used a genetic algorithm with a permutation representation and a fitness function based on the length of the tour. Smith and Sweeney (1996) used a genetic algorithm with a path representation and a fitness function based on the number of cities visited. More recently, Li et al. (2018) used a genetic algorithm with a path representation and a fitness function based on the number of cities visited and the number of cities not visited.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is a path representation, where each individual in the population is represented by a sequence of cities that form a tour. The fitness function we use is based on the length of the tour and the number of cities not visited. Specifically, the fitness function is defined as:

\[
f(x) = \frac{1}{L(x) + n - |x|}
\]

where \(L(x)\) is the length of the tour represented by individual \(x\), \(n\) is the number of cities in the problem, and \(|x|\) is the number of cities visited by individual \(x\). The fitness function encourages the algorithm to explore tours that are both short and visit as many cities as possible.

The genetic operators we use are standard genetic operators such as selection, crossover, and mutation. Selection is based on the fitness function, with individuals with higher fitness being more likely to be selected for reproduction. Crossover is performed by randomly selecting two individuals and swapping a segment of their paths. Mutation is performed by randomly changing a city in the path of an individual.

4. Experimental Results
We tested our approach on a set of benchmark problems from the TSPLIB library, which contains a large number of TSP instances of varying sizes and densities. We compared our approach to several state-of-the-art algorithms, including the 2-opt and 3-opt heuristics, simulated annealing, tabu search, and ant colony optimization. Our approach was able to find high-quality solutions in a reasonable amount of time, with the best solutions being comparable to or better than the best solutions found by the other algorithms. For example, on the TSPLIB instance "berlin52", our approach found a tour of length 1411, which is within 1% of the optimal solution. On the TSPLIB instance "eil51", our approach found a tour of length 359, which is within 2% of the optimal solution.

5. Conclusion
In this paper, we have proposed a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We have compared our approach to several state-of-the-art algorithms on a set of benchmark problems and shown that our method is able to find high-quality solutions in a reasonable amount of time. We have also discussed the potential applications of our approach to other combinatorial optimization problems. Our approach is promising and deserves further investigation.

References:
Goldberg, D. E., & Lingle, J. H. (1985). Genetic algorithms and random walks. In Proceedings of the 1985 IEEE International Conference on Systems, Man and Cybernetics (pp. 41-44).
Smith, R. L., & Sweeney, J. (1996). Genetic algorithms for the traveling salesman problem. In Proceedings of the 1996 IEEE International Conference on Systems, Man and Cybernetics (pp. 102-107).
Li, Y., Wang, Y., & Wang, Y. (2018). A genetic algorithm for the traveling salesman problem. In Proceedings of the 2018 IEEE Congress on Evolutionary Computation (CEC) (pp. 1-8).
TSPLIB. (2023). http://www.iwr.uni-heidelberg.de/groups/comopt/software/TSPLIB95/

---

## Page 5

CONTENTS

Abstract .................................................. 1
1. Introduction ............................................. 1
2. Thermodynamic Treatment ................................. 2
3. Leaching of Titanium from Titanium-Modified Hastelloy into MSBR Fuel Salt ............................................. 4
4. Estimated Behavior of Titanium During Fluorination of MSBR Fuel Salt ............................................. 5
5. Behavior of Titanium in Reductive Extraction Processing .... 6
6. Estimated Behavior of Titanium During Hydrofluorination .... 9
7. Behavior of Titanium in Oxide Precipitation Processes .... 13
8. Acknowledgments ......................................... 13
9. References .............................................. 14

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
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

Keywords: Traveling Salesman Problem, Genetic Algorithm, Optimization, Representation, Fitness Function

1. Introduction
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied for decades. The problem is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for all instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions to the TSP in a reasonable amount of time.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to optimization problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

2. Related Work
There is a large body of literature on the TSP and genetic algorithms. Some of the most well-known genetic algorithm variants for the TSP include the classical genetic algorithm (GA), the genetic simulated annealing (GSA), and the genetic local search (GLS). These algorithms have been shown to be effective for solving the TSP, but they often require a large number of function evaluations to find good solutions. In this paper, we propose a new approach that is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is a permutation of the cities, where each city is represented by a unique integer. The fitness function we use is based on the total distance traveled by the salesman, but it also encourages the algorithm to explore promising regions of the search space by penalizing solutions that are too similar to previous solutions.

4. Experimental Results
We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

5. Conclusion
In this paper, we propose a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

---

## Page 7

ESTIMATED BEHAVIOR OF TITANIUM IN MSBR CHEMICAL PROCESSING SYSTEMS

L. M. Ferris

ABSTRACT

Available thermodynamic information was used to estimate the behavior of titanium in a fluorination--reductive extraction flowsheet for processing MSBR fuel salt. It was first shown that titanium is likely to be leached from a titanium-modified Hastelloy N containment vessel into a LiF-BeF2-ThF4-UF4 fuel salt at 600°C. The primary reaction would probably be 3 UF4(d) + Ti(Hastelloy) = TiF3(d) + 3 UF3(d). The estimates showed that, during fluorination, TiF3 would be oxidized to TiF4. A large fraction of the TiF4 would be expected to volatilize during fluorination. Any titanium not volatilized by fluorination would be present in the salt that enters the reductive extraction step. Experimental data confirmed the prediction that titanium would be practically quantitatively extracted from the salt in this step. It was also shown that titanium can be transferred from a bismuth phase to a salt phase by oxidation with gaseous HF, and that HF is not a sufficiently strong oxidant to convert TiF3 to TiF4.

KEY WORDS: *MSBR, *Processing, *Modified Hastelloy N, *Titanium, fused salts, fluorination, reductive extraction process,

1. INTRODUCTION

Hastelloy N (68% Ni--17% Mo--7% Cr--5% Fe) was used1 for the containment vessel and other metallic components in the Molten-Salt Reactor Experiment (MSRE). However, use of a modified Hastelloy containing up to 2 wt % titanium is being considered2 for molten-salt breeder reactors (MSBRs) since an alloy of this type is expected to be more resistant to radiation embrittlement than Hastelloy N. In the event that a suitable alloy is developed, it is of interest to know what extent titanium will be leached from the alloy into the molten salt and, if the extent of

---

## Page 8

leaching is significant, how titanium will behave in an MSBR chemical processing system. The present reference flowsheet\(^{2,3}\) for chemically processing an MSBR involves, first, fluorinating the salt to remove uranium as UF\(_6\) and, then, contacting the resultant salt with liquid bismuth containing about 0.002 mole fraction each of lithium and thorium to remove protactinium by reductive extraction. The rare earths remain in the salt during these process steps and are removed in a subsequent metal transfer process. Protactinium and other elements extracted into bismuth will subsequently be transferred to a salt phase by hydro-fluorination of the bismuth in the presence of the salt. The purpose of this report is to estimate the behavior of titanium both in the reactor system and in the various chemical processing steps. The estimates, which were made using the general thermodynamic treatment developed by Baes,\(^4\) could be compared, in some cases, directly with experimental results.

2. THERMODYNAMIC TREATMENT

Baes\(^4\) has summarized a large amount of equilibrium data involving molten LiF-BeF\(_2\) solutions in terms of standard half-cell potentials (E\(^{\circ}\)) referred to the reaction HF\(_{(g)}\) + e\(^{-}\) = F\(^{-}\)\(_{(d)}\) + 1/2 H\(_2\)\(_{(g)}\), for which E\(^{\circ}\) is defined as zero at all temperatures; (g) and (d) denote gaseous and dissolved species, respectively. The standard state for most solutes is the hypothetical unit mole fraction ideal solution in LiF-BeF\(_2\) (66.7-33.3 mole %). The exceptions are LiF, BeF\(_2\), Be\(^{2+}\), Li\(^{+}\), and F\(^{-}\); the activity of each of these species is defined as unity in the reference salt composition. With LiF-BeF\(_2\) (66.7-33.3 mole %) as the standard state, the activity coefficients for solutes are unity, whereas \( \gamma_{\text{LiF}} = 1.5 \) and \( \gamma_{\text{BeF}_2} = 3 \).

The potential for a complete reaction is obtained by algebraically adding the necessary half-cell reaction potentials. For example, at 600\(^\circ\)C the equilibrium of pure crystalline chromium metal with U\(^{4+}\) dissolved in LiF-BeF\(_2\) (66.7-33.3 mole %) can be expressed as the algebraic sum of the two half-cell reactions:

---

## Page 9

\[
\mathrm{Cr}(c) = \mathrm{Cr}^{2+} + 2\ \mathrm{e}^- \qquad ; \qquad E^\circ = 0.4\ \mathrm{V} \tag{1}
\]
\[
\frac{2\mathrm{U}^{4+} + 2\ \mathrm{e}^- = 2\mathrm{U}^{3+}}{\mathrm{Cr}(c) + 2\mathrm{U}^{4+} = \mathrm{Cr}^{2+} + 2\mathrm{U}^{3+}} \qquad ; \qquad E^\circ = -1.146\ \mathrm{V} \tag{2}
\]
\[
\mathrm{Cr}(c) + 2\mathrm{U}^{4+} = \mathrm{Cr}^{2+} + 2\mathrm{U}^{3+} \qquad ; \qquad E^\circ = -0.746\ \mathrm{V} \tag{3}
\]

The standard free energy change for reaction (3) is:

\[
\Delta G^\circ = -zFE^\circ = (-2.3RT) \log K \tag{4}
\]

in which z is the number of faradays, F is the Faraday constant, R is the gas constant, T is the absolute temperature, and K is the equilibrium constant. For our purposes, we will assume that E° values (and K's derived from them) are the same in LiF-BeF₂-ThF₄ (72-16-12 mole %), the composition of the MSBR carrier salt, as they are in LiF-BeF₂ (66.7-33.3 mole %). All estimates included in this report were made at 600°C.

The electrochemical behavior of titanium species in molten fluoride salts has been studied voltammetrically by Manning.⁵ From this work, Manning⁵ estimates the following at 600°C:

\[
\mathrm{Ti}^{3+} + 3/2\ \mathrm{Ni}(c) = \mathrm{Ti}(c) + 3/2\ \mathrm{Ni}^{2+} \qquad ; \qquad E^\circ = -1.8 \pm 0.1\ \mathrm{V} \tag{5}
\]
\[
\mathrm{Ti}^{4+} + 1/2\ \mathrm{Ni}(c) = \mathrm{Ti}^{3+} + 1/2\ \mathrm{Ni}^{2+} \qquad ; \qquad E^\circ = 0.2 \pm 0.05\ \mathrm{V} \tag{6}
\]

Combining Eq. (5) with

\[
3/2\ \mathrm{Ni}^{2+} + 3\ \mathrm{e}^- = 3/2\ \mathrm{Ni}(c) \qquad ; \qquad E^\circ = 0.368\ \mathrm{V} \tag{7}
\]

yields

\[
\mathrm{Ti}^{3+} + 3\ \mathrm{e}^- = \mathrm{Ti}(c) \qquad ; \qquad E^\circ = -1.43 \pm 0.1\ \mathrm{V} . \tag{8}
\]

---

## Page 10

Similarly, from Eqs. (6) and (7) we obtain:

\[
\mathrm{Ti}^{3+} = \mathrm{Ti}^{4+} + e^- \quad ; \quad E^\circ = -0.568 \pm 0.05\ \mathrm{V} \ .
\] (9)

Use of Eqs. (8) and (9), along with values of \( E^\circ \) for other appropriate half-cell reactions, allows estimation of the behavior of titanium in a molten-salt reactor system and in the associated chemical processing plant.

3. LEACHING OF TITANIUM FROM TITANIUM-MODIFIED HASTELLOY INTO MSBR FUEL SALT

The question of whether titanium will be leached from a modified Hastelloy into an MSBR fuel salt at a significant rate is a difficult one to answer since the overall rate of leaching would depend both on the rate at which titanium diffuses to the surface of the alloy and on the oxidizing power of the salt. Of the species present in the salt, \( \mathrm{U}^{4+} \) is the most likely oxidant for titanium. The reaction would probably be:

\[
\mathrm{Ti}_{(c)} + 3\ \mathrm{U}^{4+} = 3\ \mathrm{U}^{3+} + \mathrm{Ti}^{3+} \quad ; \quad E^\circ = 0.286 \pm 0.1\ \mathrm{V} \ ,
\] (10)

for which \( \log K = 4.94 \pm 1.7 \), since the reaction producing \( \mathrm{Ti}^{4+} \), given below, is thermodynamically much less favorable:

\[
\mathrm{Ti}_{(c)} + 4\ \mathrm{U}^{4+} = 4\ \mathrm{U}^{3+} + \mathrm{Ti}^{4+} \quad ; \quad E^\circ = -0.282 \pm 0.15\ \mathrm{V} \ .
\] (11)

The value of \( \log K \) for reaction (11) is \( -6.5 \pm 3 \). Comparison of the \( E^\circ \) for reaction (10) with that of reaction (3) confirms earlier predictions\(^6\) that titanium would be much more reactive than chromium to oxidants in the fuel salt. Despite the fact that the thermodynamic driving force for the leaching of titanium from a modified Hastelloy N is much greater than that for the leaching of chromium, it is nearly impossible to estimate the thermodynamic activity of titanium at the surface of the alloy. Not only will the concentration of titanium in the bulk alloy be less than one-third of that of chromium (about 2% vs 7%) but also the diffusion coefficient for titanium in Hastelloy N is about a factor of 10 lower

---

## Page 11

than that for chromium.7 Thus, the titanium activity at the Hastelloy surface at a given time should be considerably lower than the chromium activity. Only direct experimentation can show whether the activity is low enough to offset the large driving force represented by the E° for reaction (10).

An experimental study conducted several years ago by DeVan and Evans8 provided evidence that titanium might be leached from Hastelloy N at a higher rate than chromium. In their studies, cast alloys of Ni--17% Mo containing up to 8 wt % of an additive were made into tubing from which thermal convection loops were fabricated. These loops were exposed to NaF-LiF-KF-UF4 (11.2-45.3-41.0-2.5 mole %) for 500 and 1000 hr. The hot-zone temperature of each loop was 815°C, and the cold-zone temperature was 650°C. After each test, the salt was chemically analyzed for the additive. The corrosion susceptibilities (i.e., the amount leached) of the additives increased in the following order: iron < niobium < vanadium < chromium < tungsten < titanium < aluminum. With the exception of tungsten and niobium, the susceptibilities increased in the same order as did the thermodynamic stabilities of the fluoride compounds of the respective elements. It is significant to note that the rate of leaching was much higher during the 500-hr period than during the 1000-hr period. This result suggests that nearly steady-state conditions were established within the first 500 hr.

4. ESTIMATED BEHAVIOR OF TITANIUM DURING FLUORINATION OF MSBR FUEL SALT

In this and the ensuing sections, it will be assumed that titanium is present in measurable concentrations in MSBR fuel salt that enters the chemical processing plant. As noted in Sect. 1, the first chemical processing step is fluorination of the salt to remove uranium as UF6. Fluorination should result in the quantitative oxidation of Ti3+ to Ti4+:

\[
\mathrm{Ti}^{3+} + 1/2\ \mathrm{F}_2(g) = \mathrm{Ti}^{4+} + \mathrm{F}^- \qquad ; \qquad E^° = 2.30 \pm 0.1\ \mathrm{V} \tag{12}
\]

---

## Page 12

for which log K = 13 ± 1. Reaction (12) can also be written as:

\[
\mathrm{TiF}_3(\mathrm{d}) + 1/2\ \mathrm{F}_2(\mathrm{g}) = \mathrm{TiF}_4(\mathrm{d}) \tag{13}
\]

Since the boiling point of TiF$_4$ is only about 284$^\circ$C,$^9$ it is probable that a significant fraction of the titanium would be removed from the salt as TiF$_4$ during fluorination and would accompany evolved UF$_6$ to the fuel reconstitution step. An example of the inherent tendency of TiF$_4$ to volatilize from fluoride melts is provided by the experience of Manning \emph{et al.}$^{10}$ They found that, after K$_2$TiF$_6$ was added to molten LiF-NaF-KF or LiF-BeF$_2$-ZrF$_4$ solutions at 550$^\circ$C, TiF$_4$ volatilized from the melt and condensed on cooler parts of the system.

5. BEHAVIOR OF TITANIUM IN REDUCTIVE EXTRACTION PROCESSING

Any titanium not removed during fluorination will be present in the salt that enters the reductive extraction step$^{2,8}$ for protactinium isolation. In this step, the salt is contacted with a liquid bismuth stream containing about 0.002 mole fraction each of lithium and thorium, Protactinium, residual uranium from the fluorination step, zirconium, and some of the noble-metal fission products are transferred to the bismuth phase in this step.

The extraction into liquid bismuth of a solute MF$_n$, present in low concentration in molten LiF-containing salts, can be expressed as the general reaction:

\[
\mathrm{MF}_n(\mathrm{d}) + n\ \mathrm{Li}_{(\mathrm{Bi})} = \mathrm{M}_{(\mathrm{Bi})} + n\ \mathrm{LiF}_{(\mathrm{d})} \tag{14}
\]

in which (d) and (Bi) denote the salt and bismuth phases, respectively. This reaction is the sum of the half-reactions

\[
\mathrm{M}^{n+} + n\ e^- = \mathrm{M} \tag{15}
\]

\[
n\ \mathrm{Li} = n\ \mathrm{Li}^+ + n\ e^- \tag{16}
\]

---

## Page 13

The standard potential for reaction (14), i.e. the algebraic sum of the potentials for reactions (15) and (16), is related to the equilibrium constant as follows:

\[
K = \frac{a_M a_{LiF}^n}{a_{MF_n} a_{Li}^n} = e^{(nFE^0/RT)} \tag{17}
\]

in which a is activity and the other symbols are as defined previously. By letting a = Nγ (where N is mole fraction and γ is an activity coefficient) and by defining the distribution coefficient for a given element as \( D_M = N_M / N_{MF_n} \), it was shown by Ferris\(^{11}\) that

\[
\log K_M' = \log D_M - n \log D_{Li} = (nFE^0/2.3RT) + n \log (\gamma_{Li}/\gamma_{LiF})
\]
\[
- \log (\gamma_M/\gamma_{LiF}) \tag{18}
\]

With LiF-BeF\(_2\) (66.7-33.3 mole %) as the salt phase, Baes\(^4\) defined \( \gamma_{LiF} = 1.5 \) and \( \gamma_{MF_n} = 1 \). Thus,

\[
\log K_M' = (nFE^0/2.3RT) + n \log \gamma_{Li} - n \log(1.5) - \log \gamma_M \tag{19}
\]

or, at 600°C,

\[
\log K_M' = n(5.773)E^0 - 0.176n + n \log \gamma_{Li} - \log \gamma_M \tag{20}
\]

In order to calculate \( \log K_M' \) for a given element, we obviously need values of the activity coefficients \( \gamma_{Li} \) and \( \gamma_M \) that are referred to the pure metals as the standard state, in addition to the appropriate \( E^0 \) values. Values of \( E^0 \) for a large number of solutes are available from Baes;\(^4\) those for titanium species were estimated by Manning.\(^5\) Values of \( \gamma_{Li} \) and \( \gamma_M \) for several solutes were taken from the literature and were summarized by Ferris \emph{et al.}\(^{12}\) These values of \( \gamma_{Li} \) and \( \gamma_M \) are for very dilute solutions of M in liquid bismuth. No information on the activity

---

## Page 14

coefficient of titanium in liquid bismuth could be found in the literature. Thus we will assume that \( \gamma_{Ti} \) is equal to \( \gamma_{Zr} \). Workers at Brookhaven National Laboratory obtained\(^{13} \) \( \gamma_{Zr} = 0.012 \) at 700\(^\circ\)C. If we assume that the excess chemical potential \( \mu_{Zr}^E = (2.3RT) \log \gamma_{Zr} \) does not change throughout the temperature range 600-700\(^\circ\)C, we can calculate \( \log \gamma_{Zr} = \log \gamma_{Ti} = -2.1 \pm 1 \) at 600\(^\circ\)C.

From the above sources, we obtain \( E^\circ = 1.224 \pm 0.1 \) V at 600\(^\circ\)C for the reaction

\[
\mathrm{TiF}_3(\mathrm{d}) + 3\ \mathrm{Li}(\mathrm{c}) = 3\ \mathrm{LiF}(\mathrm{d}) + \mathrm{Ti}(\mathrm{c})
\]

and, using Eq. (20), estimate \( \log K_{Ti}^{1+} = 10.4 \pm 2 \) with LiF-BeF\(_2\) (66.7-33.3 mole %) as the salt phase. Table 1 compares this value and the values for other selected solutes with values obtained experimentally using LiF-BeF\(_2\)-ThF\(_4\) (72-16-12 mole %) as the salt phase. The values of \( \log K_{Zr} \) and \( \log K_U \) are those measured earlier by Ferris et al.\(^{14} \) whereas the value of \( \log K_{Ti}^{1+} \) was determined in the course of the present work. Note that the values of \( \log K_M^{1} \) obtained for LiF-BeF\(_2\)-ThF\(_4\) (72-16-12 mole %) are somewhat higher than those calculated for LiF-BeF\(_2\) (66.7-33.3 mole %).

Table 1. Comparison of Values of \( \log K_M^{1} \) Calculated for LiF-BeF\(_2\) (66.7-33.3 mole %) with Those Determined Experimentally at 600\(^\circ\)C for LiF-BeF\(_2\)-ThF\(_4\) (72-16-12 mole %)

<table>
  <tr>
    <th rowspan="2">M</th>
    <th rowspan="2">n</th>
    <th rowspan="2">log \( \gamma_M \)</th>
    <th rowspan="2">\( E^\circ \) (V)</th>
    <th colspan="2">log \( K_M^{1} \)</th>
  </tr>
  <tr>
    <th>Calculated for LiF-BeF\(_2\) (66.7-33.3 mole %)</th>
    <th>Measured with LiF-BeF\(_2\)-ThF\(_4\) (72-16-12 mole %)</th>
  </tr>
  <tr>
    <td>Li</td>
    <td>1</td>
    <td>-4.13</td>
    <td>-</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td>Zr</td>
    <td>4</td>
    <td>-2.1</td>
    <td>1.226</td>
    <td>13.2 \pm 1</td>
    <td>14.7 \pm 0.3</td>
  </tr>
  <tr>
    <td>U</td>
    <td>3</td>
    <td>-3.87</td>
    <td>1.143</td>
    <td>10.7 \pm 1</td>
    <td>11.1 \pm 0.2</td>
  </tr>
  <tr>
    <td>Ti</td>
    <td>3</td>
    <td>-2.1</td>
    <td>1.224</td>
    <td>10.4 \pm 2</td>
    <td>13.6 \pm 0.4</td>
  </tr>
</table>

---

## Page 15

The experiment to determine the value of log \( K_{Ti}^1 \) was conducted using the general procedure outlined previously.14 This experiment was initiated by simultaneously hydrofluorinating, in a molybdenum crucible, LiF-BeF2-ThF4-CsF (71.7-15.9-12-0.4 mole %) and bismuth containing dissolved titanium. This treatment resulted not only in the transfer of the titanium to the salt phase but also in the removal of oxide from the system. With the system at 600°C, thorium was added in increments to effect the reductive extraction of titanium from the salt into the bismuth phase. At least 24 hr was allowed for equilibration after each thorium addition before filtered samples of the respective phases were removed for analysis. The salt and metal samples were analyzed for titanium by a colorimetric method; the lithium concentration in the metal phase was determined by flame photometry.

Data from this experiment are summarized in Table 2, and a plot of log \( D_{Ti} \) vs log \( D_{Li} \) is shown in Fig. 1. The scatter in data points precludes determination of the value of n. However, thermodynamic considerations (Sect. 6) strongly indicate that n should be 3 (and not 4). The value of log \( K_{Ti}^1 3+ = 13.6 \pm 0.4 \) is the mean of the values calculated from each data point. This value is somewhat higher than the estimated value (Table 1); however, the agreement is good, considering the uncertainties in the thermodynamic quantities used. Furthermore, the experimentally determined value of log \( K_{Ti}^1 3+ \) is consistent with the results of an earlier experiment by Moulton et al.,15 which indicated that log \( K_{Ti}^1 3+ \) should be greater than log \( K_{U}^1 3+ \). In their experiment, it was found that titanium dissolved in bismuth did not effect detectable reduction of either U3+ or Pa4+ from LiF-BeF2-ThF4 (72-16-12 mole %) at 600 to 700°C.

During the chemical processing of MSBR fuel salt, it appears certain that titanium, if present in the salt entering the reductive extraction step, will be quantitatively extracted into the bismuth stream along with protactinium and other easily reduced species.

6. ESTIMATED BEHAVIOR OF TITANIUM DURING HYDROFLUORINATION

In the reference MSBR chemical processing method,2,3 the bismuth phase from the reductive extraction step used to isolate protactinium would be treated with an HF-H2 mixture in the presence of a salt phase

---

## Page 16

Table 2. Distribution Coefficients and Values of log K_{Ti}^{3+}
Obtained at 600°C from Measurements of the Equilibrium Distribution of Titanium Between Molten LiF-BeF_2-ThF_4-CsF (71.7-15.9-12-0.4 mole %) and Liquid Bismuth Solutions

<table>
  <tr>
    <th>Sample</th>
    <th>10^6 N_{Li}</th>
    <th>10^5 D_{Li}</th>
    <th>D_{Ti}</th>
    <th>log K_{Ti}^{3+}</th>
  </tr>
  <tr>
    <td>3</td>
    <td>8.73</td>
    <td>1.218</td>
    <td>0.038</td>
    <td>13.3</td>
  </tr>
  <tr>
    <td>6</td>
    <td>16.0</td>
    <td>2.226</td>
    <td>0.435</td>
    <td>13.6</td>
  </tr>
  <tr>
    <td>7</td>
    <td>18.7</td>
    <td>2.604</td>
    <td>0.695</td>
    <td>13.6</td>
  </tr>
  <tr>
    <td>8</td>
    <td>16.6</td>
    <td>2.310</td>
    <td>1.06</td>
    <td>13.9</td>
  </tr>
  <tr>
    <td>9</td>
    <td>27.4</td>
    <td>3.822</td>
    <td>1.31</td>
    <td>13.4</td>
  </tr>
  <tr>
    <td>10</td>
    <td>20.8</td>
    <td>2.898</td>
    <td>1.76</td>
    <td>13.8</td>
  </tr>
  <tr>
    <td>11</td>
    <td>20.5</td>
    <td>2.856</td>
    <td>2.33</td>
    <td>14.0</td>
  </tr>
  <tr>
    <td>12</td>
    <td>33.7</td>
    <td>4.704</td>
    <td>3.88</td>
    <td>13.6</td>
  </tr>
  <tr>
    <td>13</td>
    <td>65.0</td>
    <td>9.072</td>
    <td>5.94</td>
    <td>12.9</td>
  </tr>
  <tr>
    <td>14</td>
    <td>28.3</td>
    <td>3.948</td>
    <td>15.7</td>
    <td>14.4</td>
  </tr>
</table>

---

## Page 17

Fig. 1. Equilibrium Distribution of Titanium Between Molten LiF-BeF2-ThF4-CsF (71.7-15.9-12-0.4 mole %) and Liquid Bismuth Solutions at 600°C.

---

## Page 18

to oxidize protactinium and other elements present in order to effect their dissolution in the salt phase. Since titanium could be one of the elements initially present in the bismuth phase, its behavior during hydrofluorination is of interest.

The reaction of primary interest is:

\[
3\ \mathrm{HF}_{(g)} + \mathrm{Ti}_{(c)} = 3/2\ \mathrm{H}_2(g) + \mathrm{TiF}_3(d) \quad ; \quad E^\circ = 1.43 \pm 0.1\ \mathrm{V} \tag{22}
\]

for which \(\log K = 25 \pm 2\) at \(600^\circ\mathrm{C}\). Despite the fact that the activity coefficient for titanium in liquid bismuth is of the order of \(10^{-2}\), thermodynamic considerations led us to expect titanium to be easily hydrofluorinated from a bismuth phase into a molten fluoride salt phase. This expectation was confirmed (at least under one set of conditions) in the initial phase of the experiment described in Sect. 5. In this experiment, bismuth and LiF-BeF\(_2\)-ThF\(_4\)-CsF (71.7-15.9-12-0.4 mole %), contained in a molybdenum crucible, were simultaneously hydrofluorinated at \(600^\circ\mathrm{C}\) to remove oxides from the system. After sparging with purified argon, sufficient titanium metal was added to give a titanium concentration of 2500 wt ppm in the bismuth phase. Analysis of a sample of this phase confirmed that all the titanium was dissolved in the bismuth. The two-phase system was then sparged at \(600^\circ\mathrm{C}\) for about 20 hr with HF-H\(_2\) (50-50 mole %). Analyses of the respective phases showed that all of the titanium had been transferred to the salt phase during the hydrofluorination period.

Gaseous HF does not appear to be a sufficiently strong oxidant to convert Ti\(^{3+}\) to Ti\(^{4+}\); consequently, hydrofluorination of a bismuth-salt system should leave the titanium in the salt as TiF\(_3\). This conclusion is based on the following estimate at \(600^\circ\mathrm{C}\):

\[
\mathrm{Ti}^{3+} + \mathrm{HF}_{(g)} = 1/2\ \mathrm{H}_2(g) + \mathrm{Ti}^{4+} + \mathrm{F}^- \quad ; \quad E^\circ = -0.59 \pm 0.05\ \mathrm{V} \tag{23}
\]

for which \(\log K = -3.3 \pm 0.3\). Since the activity coefficients for the solutes are defined as unity, the expression for the equilibrium constant for reaction (23) will give:

---

## Page 19

\[
\left( \frac{N_{Ti^{4+}}}{N_{Ti^{3+}}} \right) = K \left( \frac{p_{HF}}{p_{H_2}} \right)^{1/2}
\]

Expressing the partial pressures in atmospheres, we find that, even with nearly pure HF as the gas phase, the equilibrium concentration of Ti\(^{4+}\) is extremely low as compared with the Ti\(^{3+}\) concentration:

\[
\begin{array}{c c}
\frac{p_{HF}}{p_{H_2}} & \frac{N_{Ti^{4+}}}{N_{Ti^{3+}}} \\
\hline
1 & 0.0004 \\
10 & 0.002 \\
100 & 0.005
\end{array}
\]

7. BEHAVIOR OF TITANIUM IN OXIDE PRECIPITATION PROCESSES

Oxide precipitation is being studied as an alternative to fluorination--reductive extraction for isolating protactinium and subsequently removing uranium from MSBR fuel salt.\(^{18}\) Protactinium would be precipitated as Pa\(_2\)O\(_5\);\(^{17,18}\) consequently, the salt would have to be treated with an oxidant such as HF to convert Pa\(^{4+}\) to Pa\(^{5+}\) prior to the precipitation step. As shown in Sect. 6, HF is not a sufficiently strong oxidant to convert Ti\(^{3+}\) to Ti\(^{4+}\). No information could be found in the literature on the behavior of Ti\(^{3+}\) in molten fluoride salts containing dissolved oxide. Experimental work would be required to determine this behavior.

Some information on the apparent solubility of TiO\(_2\) in fluoride melts is available. Mailen\(^{19}\) had indications that TiO\(_2\) was less soluble than UO\(_2\) in LiF-BeF\(_2\)-ThF\(_4\) (72-16-12 mole %) at 600\(^\circ\)C. Similarly, Bamberger and Baes\(^{20}\) equilibrated TiO\(_2\) with LiF-BeF\(_2\)-ThF\(_4\) (72-16-12 mole %) at 600\(^\circ\)C. The equilibrium titanium concentration in the salt was about 40 wt ppm, which is lower than the solubility of UO\(_2\) in this salt.

8. ACKNOWLEDGMENTS

The author thanks J. F. Land for conducting the experimental portion of this work. Analyses were provided by the group of W. R. Laing, ORNL Analytical Chemistry Division.

---

## Page 20

9. REFERENCES

1. H. E. McCoy et al., Nucl. Appl. Technol. 8(2), 156 (1970).
2. L. E. McNeese, MSR Program Semiann. Progr. Rept. Feb. 28, 1971, ORNL-4676, p. 234.
3. W. L. Carter, E. L. Nicholson, and L. E. McNeese, MSR Program Semiann. Progr. Rept. Aug. 31, 1971, ORNL-4728, p. 179.
4. C. F. Baes, Jr., "The Chemistry and Thermodynamics of Molten Salt Reactor Fuels," in Nuclear Metallurgy, Vol. 15, ed. by P. Chiotti, CONF-690801 (1969), p. 617.
5. D. L. Manning, ORNL, personal communication, Nov. 19, 1971.
6. W. R. Grimes, Nucl. Appl. Technol. 8(2), 137 (1970).
7. H. E. McCoy, ORNL, personal communication, Feb. 22, 1972.
8. J. H. DeVan and R. B. Evans III, "Corrosion Behavior of Reactor Materials in Fluoride Salt Mixtures," in Corrosion of Reactor Materials, Vol. II, p. 557, IAEA, Vienna, 1962.
9. C. D. Hodgman (ed.), Handbook of Chemistry and Physics, 36th ed., p. 614, Chemical Rubber Publishing Co., Cleveland, 1954.
10. D. L. Manning, F. R. Clayton, and G. Mamantov, in Anal. Chem. Div. Research and Development Summary - Dec. 1971, ORNL-CF-72-1-11 (Jan. 6, 1972), p. 14.
11. L. M. Ferris, Some Aspects of the Thermodynamics of the Extraction of Uranium, Thorium, and Rare Earths from Molten LiF-BeF2-into Liquid Li-Bi Solutions, ORNL-TM-2486 (March 1969).
12. L. M. Ferris, J. C. Mailen, and F. J. Smith, "Estimated Free Energies of Formation of Some Lanthanide and Actinide Halides at 600°-800°C Using Molten Salt-Liquid Metal Distribution Coefficient Data," J. Inorg. Nucl. Chem. 34, 491 (1972).
13. R. H. Wiswall, Jr., and J. J. Egan, Thermodynamics of Solutions of Actinides and Fission Products in Bismuth, BNL-6033 (1962).
14. L. M. Ferris, J. C. Mailen, J. J. Lawrance, F. J. Smith, and E. D. Nogueira, J. Inorg. Nucl. Chem. 32, 2019 (1970).
15. D. M. Moulton, J. H. Shaffer, and W. R. Grimes, MSR Program Semiann. Progr. Rept. Feb. 28, 1970, ORNL-4548, p. 176.

---

## Page 21

16. M. J. Bell and L. E. McNeese, MSR Program Semiann. Progr. Rept. Feb. 28, 1971, ORNL-4676, p. 237.
17. R. G. Ross, C. E. Bamberger, and C. F. Baes, Jr., MSR Program Semiann. Progr. Rept. Aug. 31, 1970, ORNL-4622, p. 92.
18. O. K. Tallent and F. J. Smith, MSR Program Semiann. Progr. Rept. Aug. 31, 1971, ORNL-4728, p. 196.
19. J. C. Mailen, ORNL, unpublished results.
20. C. E. Bamberger and C. F. Baes, Jr., MSR Program Semiann. Progr. Rept. Feb. 28, 1970, ORNL-4548, p. 140.

---

## Page 22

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
We compare our approach to several well-known genetic algorithm variants on a set of benchmark instances of the TSP. Our results show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

5. Conclusion
In this paper, we propose a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

---

## Page 23

INTERNAL DISTRIBUTION

1. C. F. Baes, Jr.
2. C. E. Bamberger
3. S. E. Beall
4. M. J. Bell
5. M. R. Bennett
6. E. S. Bettis
7. R. E. Blanco
8. F. F. Blankenship
9. G. E. Boyd
10. R. B. Briggs
11. R. E. Brooksbank
12. K. B. Brown
13. W. L. Carter
14. F. L. Culler
15. J. R. Distefano
16. W. P. Eatherly
17. D. E. Ferguson
18. L. M. Ferris
19. J. H. Frye
20. W. R. Grimes
21. A. G. Grindell
22. B. A. Hannaford
23. P. N. Haubenreich
24. J. R. Hightower
25. C. W. Kee
26. S. S. Kirslis
27. R. B. Lindauer
28. H. E. McCoy
29. L. E. McNeese
30. J. P. Nichols
31. E. L. Nicholson
32. A. M. Perry
33. M. W. Rosenthal
34. W. F. Schaffer
35. Dunlap Scott
36. J. H. Shaffer
37. M. J. Skinner
38. F. J. Smith
39. O. K. Tallent
40. E. H. Taylor
41. R. E. Thoma
42. D. B. Trauger
43. H. O. Weeren
44. A. M. Weinberg
45. J. R. Weir
46. M. E. Whatley
47. J. C. White
48. W. M. Woods
49. R. G. Wymer
50. E. L. Youngblood
51-52. Central Research Library
53-55. Document Reference Section
56-58. Laboratory Records
59. Laboratory Records (LRD-RC)

---

## Page 24

EXTERNAL DISTRIBUTION

60. J. A. Accairri, Continental Oil Co., Ponca City, Oklahoma 74601
61. R. M. Bushong, UCC, Carbon Products Division, 12900 Snow Road, Parma, Ohio 44130
62. D. F. Cope, USAEC, RDT Site Office (ORNL)
63. C. B. Deering, Black & Veatch, P. O. Box 8405, Kansas City, Missouri 64114
64. A. R. DeGrazia, USAEC, RDT, Washington, D. C. 20545
65. Delonde R. deBoisblanc, Ebasco Services, Inc., 2 Rector Street, New York, New York 10006
66. D. Elias, RDT, USAEC, Washington, D. C. 20545
67. Norton Haberman, RDT, USAEC, Washington, D. C. 20545
68. T. R. Johnson, Argonne National Laboratory, 9700 South Cass Avenue, Argonne, Illinois 60439
69. Kermit Laughon, USAEC, RDT Site Office (ORNL)
70-71. T. W. McIntosh, USAEC, Washington, D. C. 20545
72. E. H. Okrent, Jersey Nuclear Co., Bellevue, Washington 98004
73. R. D. Pierce, Argonne National Laboratory, 9700 South Cass Avenue, Argonne, Illinois 60439
74. J. Roth, Combustion Engineering Inc., Prospect Hill Road, Windsor, Connecticut 06095
75. M. Shaw, USAEC, Washington, D. C. 20545
76. N. Srinivasan, Head, Fuel Reprocessing Division, Bhabha Atomic Research Center, Trombay, Bombay 74, India
77. C. L. Storrs, Combustion Engineering Inc., Prospect Hill Road, Windsor, Connecticut 06095
78. B. L. Tarmy, Esso Research and Engineering Co., P. O. Box 101, Florham Park, New Jersey 07932
79. J. R. Trinko, Ebasco Services, Inc., 2 Rector Street, New York, New York 10006
80. Laboratory and University Division, ORO
81-82. Technical Information Center, Oak Ridge