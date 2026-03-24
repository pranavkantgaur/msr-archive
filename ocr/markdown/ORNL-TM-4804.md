# ORNL-TM-4804



---

## Page 1

A Method for Calculating the Steady-State Distribution of Tritium in a Molten-Salt Breeder Reactor Plant

R. B. Briggs
C. W. Nestor

OAK RIDGE NATIONAL LABORATORY
OPERATED BY UNION CARBIDE CORPORATION • FOR THE U.S. ATOMIC ENERGY COMMISSION

---

## Page 2

Printed in the United States of America. Available from
National Technical Information Service
U.S. Department of Commerce
5285 Port Royal Road, Springfield, Virginia 22161
Price: Printed Copy $5.45; Microfiche $2.25

This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the Energy Research and Development Administration, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

---

## Page 3

ORNL-TM-4804
UC-76 - Molten Salt
Reactor Technology

Contract No. W-7405-eng-26

Reactor Division

A METHOD FOR CALCULATING THE STEADY-STATE DISTRIBUTION OF TRITIUM IN A MOLTEN-SALT BREEDER REACTOR PLANT

R. B. Briggs
Central Management Office
C. W. Nestor
Computer Sciences Division

APRIL 1975

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee 37830
operated by
UNION CARBIDE CORPORATION
for the
U.S. ENERGY RESEARCH AND DEVELOPMENT ADMINISTRATION

NOTICE
This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Energy Research and Development Administration, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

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
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

Keywords: Traveling Salesman Problem, Genetic Algorithm, Optimization, Representation, Fitness Function

1. Introduction
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied for decades. The problem is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for all instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions to the TSP in a reasonable amount of time.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to complex problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

2. Related Work
There is a large body of literature on the TSP and genetic algorithms. Some of the most well-known genetic algorithm variants for the TSP include the classical genetic algorithm (GA), the genetic simulated annealing (GSA), and the genetic local search (GLS). These algorithms have been shown to be effective for solving the TSP, but they often require a large number of function evaluations to find good solutions. In this paper, we propose a new approach that is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is a permutation of the cities, where each city is represented by a unique integer. The fitness function we use is based on the total distance traveled by the salesman, but it also encourages the algorithm to explore promising regions of the search space by penalizing solutions that are too similar to previous solutions.

4. Experimental Results
We conducted a series of experiments to compare our approach to several well-known genetic algorithm variants for the TSP. Our results show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. We also show that our approach is able to find solutions that are competitive with the best-known solutions for the TSP.

5. Conclusion
In this paper, we propose a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by previous methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

---

## Page 5

CONTENTS

Abstract ............................................. 1
I. Introduction ........................................ 2
II. Derivation of Equations and Computational Procedures .... 9
III. Solution of Equations ............................. 23
IV. Nomenclature ....................................... 35
V. Computer Program, Input Instructions and Sample Problem ... 49
Appendix - Program Listing ............................. 65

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

## Page 7

LIST OF FIGURES

Fig. 1. Molten-Salt Breeder Reactor System. ..................... 3
Fig. 2. Sketch of F(C_K) vs C_K ................................. 27
Fig. 3. Sketch of G(C_K) vs C_K ................................. 28
Fig. 4. Sample Problem Input .................................. 52
Fig. 5A. List of Parameter Values Used in Calculation .......... 53
Fig. 5B. Output from Iterative Calculations .................... 55
Fig. 5C. Output Summary ....................................... 56
Fig. 5D. Output Produced by "CHANGE" Command .................. 57
Fig. 5E. List of Parameter Values Used in Calculation After "CHANGE" Command ............................................. 58
Fig. 5F. Output from Iterative Calculations With New Parameters .. 60
Fig. 5G. Output Summary (New Parameters) ....................... 61
Fig. 5H. Response to Unrecognized Command Card ................ 62
Fig. 5I. Normal Ending Message ................................ 63

---

## Page 8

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
We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

5. Conclusion
In this paper, we propose a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

---

## Page 9

A METHOD FOR CALCULATING THE STEADY-STATE DISTRIBUTION OF TRITIUM IN A MOLTEN-SALT BREEDER REACTOR PLANT

R. B. Briggs and C. W. Nestor, Jr.

ABSTRACT

Tritium is produced in molten salt reactors primarily by fissioning of uranium and absorption of neutrons by the constituents of the fuel carrier salt. At the operating temperature of a large power reactor, tritium is expected to diffuse from the primary system through pipe and vessel walls to the surroundings and through heat exchanger tubes into the secondary system which contains a coolant salt. Some tritium will pass from the secondary system into the steam power system. This report describes a method for calculating the steady state distribution of tritium in a molten salt reactor plant and a computer program for making the calculations. The method takes into account the effects of various processes for removing tritium, the addition of hydrogen or hydrogenous compounds to the primary and secondary systems, and the chemistry of uranium in the fuel salt. Sample calculations indicate that 30 percent or more of the tritium might reach the steam system in a large power reactor unless special measures are taken to confine the tritium.

---

## Page 10

I. INTRODUCTION

Conceptual designs of Molten Salt Breeder Reactor (MSBR) power plants usually can be represented by the diagram shown in Fig. 1. The fissioning of uranium in the fuel salt heats the salt as it is pumped through the reactor vessel in the primary system. The heat is transferred to a coolant salt that circulates in the secondary system and, thence, to water, producing steam to drive a turbine-generator in the steam system.

Fission products and other radioactive materials are produced in large amounts in the fuel salt. Much smaller amounts are produced in the coolant salt by the flux of delayed neutrons in the primary heat exchangers. The radioactivity is normally confined by the walls of the piping and vessels. However, tritium is produced in the salts, partly as a fission product, but mostly by absorption of neutrons by lithium in the fuel salt. At the high temperature of an MSBR, tritium diffuses through metals and might escape to the environs in amounts that would be cause for concern.

The purpose of this report is to describe a method for calculating the distribution of tritium in and its escape from an MSBR plant. We assume that the tritium, born as tritium ions, is present in the fuel salt primarily as tritium molecules* and tritium fluoride molecules.** The ions are estimated to be produced at a rate of 2.6 X 10^{14}/MWsec***

* Tritium molecules are intended to include HT and H_2 molecules when hydrogen is present.

** Tritium fluoride molecules are intended to include tritium (and hydrogen) ions associated with fluoride ions in the salt.

*** 2420 Ci/day in a 2250 MW(t), 1000 MW(e) plant.

---

## Page 11

PURGE STREAM FOR REMOVAL OF TRITIUM FROM FUEL SALT
PRIMARY SALT PUMP
PURGE STREAM FOR REMOVAL OF TRITIUM FROM COOLANT SALT
SECONDARY SALT PUMP
NaBF4-NaF COOLANT SALT
850 °F
1150 °F
1300 °F
GRAPHITE MODERATOR
REACTOR
HEAT EXCHANGER
1050 °F
7LiF-BeF2-ThF4-UF4 FUEL SALT
TURBO-GENERATOR
STEAM
STEAM GENERATOR, SUPERHEATER, AND REHEATER
1000 °F
STEAM

Fig. 1. Molten Salt Breeder Reactor System.

---

## Page 12

in a typical fuel salt. The relative concentrations of tritium and tritium fluoride in the fuel salt are expected to be governed by the equilibrium relationship for the reaction,

\[
\mathrm{UF}_4 + 1/2\ \mathrm{T}_2 \rightleftharpoons \mathrm{UF}_3 + \mathrm{TF},
\]

with uranium in the salt. The absolute concentrations are governed by removal processes.

Three types of processes are provided for removing tritium from the primary system: permeation through the metal of the walls of piping and vessels, sorption on materials in contact with the salt, and purging. We assume that tritium molecules that reach a metal surface can sorb on the surface, dissociate into tritium atoms and diffuse through the metal. Tritium in tritium fluoride and other compounds is assumed to be chemically bound and unable to pass through the metal.

Experience with the Molten Salt Reactor Experiment indicated that tritium sorbs on and is tightly bound to graphite. We provide for sorption of tritium and tritium fluoride on the graphite in the reactor core.

Provision is made for purging tritium from the primary system by circulating a stream of salt through an apparatus which extracts gaseous tritium and tritium compounds. A contactor in which tritium and tritium fluoride are transferred to a gas phase by virtue of their vapor pressures would be such an apparatus. Current designs for MSBR's provide for sparging of the fuel salt with helium bubbles in the primary system to remove krypton and xenon. Tritium and tritium fluoride would be removed also. The sparging process can be treated as an equivalent purging process in the calculations.

---

## Page 13

Tritium will reach the secondary system by diffusion from the primary system through the walls of the tubes in the primary heat exchangers and by neutron capture in the coolant salt. We provide for removal of tritium from the secondary system by diffusion through the metal walls, sorption, and purging. The secondary system would not normally contain a sorber or have an elaborate purging system. Such processes, if incorporated into the plant, would be designed specifically for removing tritium.

The coolant salts do not normally contain constituents that are reducible by tritium and, thereby, able to convert tritium into tritium fluoride and make it unavailable to diffuse through the metal walls. We, therefore, have provided for addition of hydrogen fluoride or other hydrogenous compounds to the secondary system. We assume that tritium will exchange with the hydrogen in the added compound and that the compound will be extracted by the sorption and/or purge process.

The steam system and the cells around the reactor primary and secondary systems are considered to be sinks for tritium. Tritium reaching the steam system is assumed to exchange with hydrogen in the water, and that reaching the cells is assumed to be oxidized to water. The partial pressure of tritium is effectively zero.

In the calculations we assume that tritium and hydrogen behave identically. The equation used for calculating the diffusion of hydrogen through a metal wall states that the rate of transport per unit of surface area is proportional to the product of a permeability coefficient and the difference between the square roots of the partial pressures of hydrogen at the inner and outer surfaces of the metal.

---

## Page 14

In this circumstance, addition of hydrogen can reduce the transport of tritium through the metal. Suppose, for example, the partial pressures of tritium and hydrogen at the outer surface of a pipe are zero and the partial pressure of tritium at the inner surface is held constant. If hydrogen were added to increase the total hydrogen partial pressure at the inner surface by a factor of 100, the flow of hydrogen plus tritium through the metal wall would increase by a factor of 10. But the flow of tritium would decrease by a factor of 10 because of the 100-fold dilution of hydrogen. Because of other factors, the effect of adding hydrogen may not be so dramatic, but the calculational method provides for addition of hydrogen to the primary and secondary systems and for hydrogen to be present at a specified concentration in the steam system so that the effects can be studied.*

The calculational model describes the behavior of tritium in an MSBR plant to the extent that it is known or has been inferred at the present time. The removal processes can be included in or eliminated from the calculations by careful choice of the values assigned to coefficients in the equations. The model probably does not include all the chemical reactions and physical processes that will ultimately be

*The calculational procedure might have been developed to treat hydrogen and tritium as separate species. Separate values then could be assigned to important parameters, such as solubility and diffusion coefficients, for each species. Interaction between hydrogen and tritium would be taken into account by the equilibrium relationship

\[
\frac{P_{HT}^2}{P_{H_2} \cdot P_{T_2}} = k_p \text{ for the reaction } H_2 + T_2 \rightleftharpoons HT.
\]

However, \( k_p \) has a value near 4 at temperatures of interest, which signifies that hydrogen and tritium interact as though they are the same species. Also, there are substantial uncertainties in the values for most of the parameters. Complicating the procedure to treat hydrogen and tritium separately would not, for the present, improve the accuracy of the results.

---

## Page 15

shown to affect the distribution of tritium in an MSBR. In some instances these effects can be included, when recognized, simply by adjusting the coefficients in equations for processes presently included. Others may require incorporation of additional processes.

Two assumptions in the calculational procedure should be recognized for their potential for leading to major differences between the calculated distribution of tritium and what would actually occur in a reactor plant. Tritium, present in the salt as tritium fluoride, can react with metal to yield tritium atoms that would dissolve in and diffuse through the metal. Neglect of this reaction could cause the calculations to be greatly in error under circumstances where most of the tritium is present in the salt as tritium fluoride.

Oxide films (and possibly others) that form on metal surfaces reduce the permeability of a metal wall to the passage of hydrogen. They may also cause the transport to vary with pressure to a power in the range of 1/2 to 1. The reduced permeability appears as a coefficient in the transport equations of the model, but we make no provision for changing the exponent on the pressure terms from 1/2. The calculated transport of tritium through the metal walls and the effect of the addition of hydrogen in reducing the transport would both be greater than would actually occur if the actual transport were proportional to the pressure to a power in the range 1/2 to 1. The calculations would not underestimate the transport unless the total pressure of tritium and hydrogen exceeded the reference pressure for the permeability coefficient, which is usually 1 atm.

---

## Page 16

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
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied extensively in the field of operations research and computer science. The TSP is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for large instances. As a result, many heuristic and metaheuristic algorithms have been developed to find good approximate solutions to the TSP.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to complex problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several state-of-the-art algorithms on a set of benchmark problems and show that our method is able to find high-quality solutions in a reasonable amount of time. We also discuss the potential applications of our approach to other combinatorial optimization problems.

2. Related Work
There is a vast literature on the TSP and its variants, as well as on genetic algorithms and their applications to combinatorial optimization problems. Some of the most well-known approaches to solving the TSP include the nearest neighbor algorithm, the 2-opt and 3-opt heuristics, and various metaheuristics such as simulated annealing, tabu search, and genetic algorithms. Genetic algorithms have been applied to the TSP and related problems with varying degrees of success. For example, Goldberg and Lingle (1985) used genetic algorithms to solve the TSP and found that they were able to find high-quality solutions in a reasonable amount of time. However, the performance of genetic algorithms for the TSP can be sensitive to the choice of parameters such as population size, mutation rate, and selection scheme. In this paper, we propose a new representation of the solution space and a new fitness function that we believe will improve the performance of genetic algorithms for the TSP.

3. Methodology
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is based on a permutation of the cities, where each city is assigned a unique index. The fitness function we use is based on the total distance traveled by the salesman, but with a modification that encourages the algorithm to explore promising regions of the search space. Specifically, we use a fitness function that is a weighted sum of the total distance traveled and the number of cities that have not been visited. The weights for the two terms are adjusted dynamically based on the current state of the population.

4. Results
We tested our approach on a set of benchmark problems from the TSPLIB library, which contains a large number of TSP instances of varying sizes and densities. We compared our approach to several state-of-the-art algorithms, including the 2-opt and 3-opt heuristics, simulated annealing, and a genetic algorithm with a different representation and fitness function. Our results show that our approach is able to find high-quality solutions in a reasonable amount of time, and that it is competitive with the best-known algorithms for the TSP. We also found that the performance of our approach is sensitive to the choice of parameters such as population size, mutation rate, and selection scheme. In general, we found that a population size of 100, a mutation rate of 0.01, and a selection scheme that favors the best individuals in the population were able to produce the best results.

5. Conclusion
In this paper, we have proposed a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compared our approach to several state-of-the-art algorithms on a set of benchmark problems and showed that our method is able to find high-quality solutions in a reasonable amount of time. We also discussed the potential applications of our approach to other combinatorial optimization problems. Our results suggest that genetic algorithms with a novel representation and fitness function can be a useful tool for solving the TSP and related problems.

---

## Page 17

II. DERIVATION OF EQUATIONS AND COMPUTATIONAL PROCEDURES

In making the calculations, we first calculate the distribution of hydrogen plus tritium in order to establish flows and concentrations of the combined isotopes throughout the plant. Then we calculate the distribution of tritium throughout the plant.

For calculating the distribution, the fluids in the primary and secondary systems and the various parts of the steam system are assumed to be well mixed and to contain uniform bulk concentrations of all constituents. The calculations are for steady-state conditions, and only hydrogen and tritium molecules are assumed to be able to sorb on the metal surfaces, dissociate, and diffuse through the metal walls. The various paths are defined and the distribution is calculated by the use of the following set of equations.*

A. In the primary system:

1. Transport of hydrogen through the salt film to the wall of the piping in the hot leg from the reactor vessel to the heat exchanger:

\[
Q_1 = h_1 A_1 (C_F - C_1) .
\] (1a)

Transport through the pipe wall to the surroundings where the hydrogen pressure is assumed to be negligible:

\[
Q_1 = \frac{p_1 A_1 \left[ (k_1 C_1)^{1/2} - 0 \right]}{t_1} = \frac{p_1 A_1 (k_1 C_1)^{1/2}}{t_1} .
\] (1b)

2. Transport of hydrogen to and through the walls of the cold-leg piping from the heat exchanger to the reactor vessel:

*Symbols are defined in Section IV, Nomenclature.

---

## Page 18

Q_2 = h_2A_2(C_F - C_2) \tag{2a}

= \frac{p_2A_2(k_2C_2)^{\frac{1}{2}}}{t_2} \tag{2b}

3. Transport of hydrogen to and through the walls of the reactor vessel and the shells of the heat exchangers in the primary system:

Q_3 = h_3A_3(C_F - C_3) \tag{3a}

= \frac{p_3A_3(k_3C_3)^{\frac{1}{2}}}{t_3} \tag{3b}

4. Transport of hydrogen to and through the walls of the tubes in the primary heat exchangers into the secondary system:

Q_4 = h_4A_4(C_F - C_4) \tag{4a}

= \frac{p_4A_4}{t_4} \left[ (k_4C_4)^{\frac{1}{2}} - (k_{12}C_{12})^{\frac{1}{2}} \right] \tag{4b}

5. Transport of hydrogen to the surfaces of the graphite in the reactor vessel or to other sorber:

Q_5 = h_5A_5(C_F - C_5) \tag{5a}

Sorption by the graphite or other sorber assuming that the sorbing surface is replaced continuously and that the concentration of sorbed gas is proportional to the square root of the partial pressure:

Q_5 = B_1W_1A_5(k_5C_5)^{\frac{1}{2}} \tag{5b}

6. Removal of hydrogen by purge:

Q_6 = F_1E_1C_F \tag{6}

---

## Page 19

7. Transport of hydrogen fluoride to and removal by sorber:

\[
Q_7 = h_7 A_7 (C_{FF} - C_7) \tag{7a}
\]
\[
= B_2 W_2 A_7 (k_7 C_7)^{\frac{1}{2}}. \tag{7b}
\]

8. Removal of hydrogen fluoride by purge:

\[
Q_8 = F_2 E_2 C_{FF}. \tag{8}
\]

Because the molecular species involved may contain different numbers of hydrogen atoms, all the calculations are done in terms of atoms of hydrogen. This does not mean that the hydrogen necessarily diffuses as single atoms, but only that a transport unit is one hydrogen atom and the parameters are expressed in terms of single hydrogen atoms. A Q value of 1 then represents the transport of one-half molecule of H_2, one molecule of HF, or one-fourth molecule of a compound like CH_4, all per unit time. Likewise, a C value of 1 represents a concentration of one-half molecule of H_2, one molecule of HF, or one-fourth molecule of CH_4, all per unit volume.

If the rates of inflow of tritium and hydrogen atoms (R_1 and R_2, respectively) to the primary system are given, a material balance over the primary system gives

\[
R_1 + R_2 = \sum_{i=1}^{8} Q_i. \tag{9}
\]

In our calculations, all flow rates in the sum on the right-hand side of Eq. 9 are positive or zero except for Q_4, the transport through the

---

## Page 20

heat exchanger tubes to the secondary system. \( Q_4 \) can be positive, negative or zero, depending on the conditions in the various systems.

Hydrogen is present in and is removed from the primary system as hydrogen fluoride, but we provide no input of HF. It is produced by the reaction

\[
\mathrm{UF}_4 + \frac{1}{2} \mathrm{H}_2 \rightleftharpoons \mathrm{UF}_3 + \mathrm{HF} ,
\]

which has an equilibrium quotient

\[
\frac{X(\mathrm{UF}_3)}{X(\mathrm{UF}_4)} \times \frac{P(\mathrm{HF})}{[P(\mathrm{H}_2)]^{\frac{1}{2}}} = M' ,
\]

or

\[
\frac{X(\mathrm{UF}_3)}{X(\mathrm{UF}_4)} \times \frac{k_7 C_{\mathrm{FF}}}{(k_5 C_F)^{\frac{1}{2}}} = M .
\]

Corrosion and other chemical considerations make it desirable to maintain the ratio \( X(\mathrm{UF}_3)/X(\mathrm{UF}_4) \equiv 1/U \) at a constant value,* so the concentration of HF in the bulk of the salt can be related to the hydrogen concentration by

\[
C_{\mathrm{FF}} = \frac{MU}{k_7} (k_5 C_F)^{\frac{1}{2}} .
\]

We replace \( C_{\mathrm{FF}} \) by the equivalent function of \( C_F \) in Eqs. 7a and 8 to obtain expressions for \( Q_7 \) and \( Q_8 \) in terms of \( C_F \).

B. Secondary System:

1. Hot-leg piping:

\[
Q_{10} = h_{10} A_{10} (C_C - C_{10}) \tag{11a}
\]

\[
= \frac{p_{10} A_{10}}{t_{10}} (k_{10} C_{10})^{\frac{1}{2}} . \tag{11b}
\]

*This might require that hydrogen be added to the primary systems as a mixture of hydrogen and hydrogen fluoride.

---

## Page 21

2. Cold-leg piping:

\[
Q_{11} = h_{11}A_{11} \ (C_C - C_{11})
\]
\[
= \frac{p_{11}A_{11}}{t_{11}} (k_{11}C_{11})^{\frac{1}{2}} .
\]

3. Transport through the primary heat exchanger tubes into the primary system:

\[
Q_{12} = h_{12}A_{4} \ (C_C - C_{12})
\]
\[
= \frac{p_{4}A_{4}}{t_{4}} \left[ (k_{12}C_{12})^{\frac{1}{2}} - (k_{4}C_{4})^{\frac{1}{2}} \right] .
\]

4. Transport through the steam generator tubes into the steam system:

\[
Q_{13} = h_{13}A_{13} \ (C_C - C_{13})
\]
\[
= \frac{p_{13}A_{13}}{t_{13}} \left[ (k_{13}C_{13})^{\frac{1}{2}} - (k_{21}C_{21})^{\frac{1}{2}} \right] .
\]

5. Transport through the superheater tubes into the steam system:

\[
Q_{14} = h_{14}A_{14} \ (C_C - C_{14})
\]
\[
= \frac{p_{14}A_{14}}{t_{14}} \left[ (k_{14}C_{14})^{\frac{1}{2}} - (k_{22}C_{22})^{\frac{1}{2}} \right] .
\]

6. Transport through the reheater tubes into the steam system:

\[
Q_{15} = h_{15}A_{15} \ (C_C - C_{15})
\]
\[
= \frac{p_{15}A_{15}}{t_{15}} \left[ (k_{15}C_{15})^{\frac{1}{2}} - (k_{23}C_{23})^{\frac{1}{2}} \right] .
\]

7. Removal by sorber as hydrogen:

\[
Q_{16} = h_{16}A_{16} \ (C_C - C_{16})
\]
\[
= B_{3}W_{3}A_{16} (k_{16}C_{16})^{\frac{1}{2}} .
\]

---

## Page 22

8. Removal by purge as hydrogen:

\[
Q_{17} = F_3 E_3 C_C
\]
(18)

9. Removal by sorber as HF:

\[
Q_{18} = h_{18} A_{18} (C_{CF} - C_{18})
\]
(19a)

\[
= B_4 W_4 A_{18} (k_{18} C_{18})^{1/2}
\]
(19b)

10. Removal by purge as HF:

\[
Q_{19} = F_4 E_4 C_{CF}
\]
(20)

Since we assume that the hydrogen fluoride does not release hydrogen to diffuse through the metal walls, and that there are no chemical reactions in the secondary system that make the concentrations of hydrogen and hydrogen fluoride interdependent, we write separate material balances for the two species for the distribution of total tritium and hydrogen:

\[
R_3 + R_4 = \sum_{i=10}^{17} Q_i
\]
(21a)

\[
R_5 = Q_{18} + Q_{19}
\]
(21b)

In these equations all the R's and all the Q's have positive or zero values except for Q_{12}, Q_{13}, Q_{14} and Q_{15}, which can have negative values.

C. Steam generator system:

1. Transport through the steam generator tubes into the secondary system:

\[
Q_{21} = h_{21} A_{13} (C_{SG} - C_{21})
\]
(22a)

\[
= \frac{P_{13} A_{13}}{t_{13}} \left[ (k_{21} C_{21})^{1/2} - (k_{13} C_{13})^{1/2} \right]
\]
(22b)

2. Transport through superheater tubes into the secondary system:

\[
Q_{22} = h_{22} A_{14} (C_{SS} - C_{22})
\]
(23a)

---

## Page 23

\[
= \frac{p_{14}A_{14}}{t_{14}} \left[ (k_{22}C_{22})^{\frac{1}{2}} - (k_{14}C_{14})^{\frac{1}{2}} \right].
\] (23b)

3. Transport through the reheater tubes into the secondary system:
\[
Q_{23} = h_{23}A_{15}(C_{SR} - C_{23})
\] (24a)
\[
= \frac{p_{15}A_{15}}{t_{15}} \left[ (k_{23}C_{23})^{\frac{1}{2}} - (k_{15}C_{15})^{\frac{1}{2}} \right].
\] (24b)

In the steam system the values for \( C_{SG} \), \( C_{SS} \) and \( C_{SR} \) will be given. The steam flows will be so large that the diffusion of hydrogen through the metals should not have much effect on the concentration of hydrogen in the steam. Under these assumptions, we do not require a material balance over the steam system. If hydrogen is added to the feed water as hydrazine or in some other manner to give a specified ratio of hydrogen to H\(_2\)O, then this ratio, coupled with the steam tables, can be used to calculate the hydrogen concentrations in the water and steam in the steam-raising equipment. Without addition of hydrogen the concentrations are established by the dissociation of water.

We now need to solve the above equations to obtain values for all the flow rates and concentrations. We carry this out in the following sequence, discussed in more detail in Sec. III.

1. Calculate \( C_{CF} \), \( C_{18} \), \( Q_{18} \) and \( Q_{19} \) from equations 19a, 19b, 20 and 21b.

2. Assume a value for \( C_C \).

3. Calculate \( Q_{10} \), \( Q_{11} \), \( Q_{16} \), \( Q_{17} \) and \( C_{16} \) from equations 11a, 11b, 12a, 12b, 17a, 17b and 18.

4. Calculate \( Q_{13} \), \( Q_{14} \), \( Q_{15} \), \( C_{13} \), \( C_{14} \) and \( C_{15} \) from equations 14a, 14b, 15a, 15b, 16a, 16b, 22a, 22b, 23a, 23b, 24a and 24b, noting that the steam system and the secondary system are coupled by the relationships \( Q_{13} = -Q_{21} \), \( Q_{14} = -Q_{22} \) and \( Q_{15} = -Q_{23} \).

---

## Page 24

5. Calculate Q_{12} from the material balance, Eq. 21a.

6. Calculate C_F, C_{12} and C_4 from Eqs. 4a, 4b, 13a, 13b, the relationship Q_4 = -Q_{12} and the value of Q_{12} obtained in step 5. These concentrations should all be positive. If any one of them is negative, steps 3 through 6 must be repeated with a larger value of C_C.

7. When positive values have been found for C_F, C_{12} and C_4, calculate Q_1, Q_2, Q_3, Q_5, Q_6, Q_7, Q_8, C_5, C_{FF} and C_7.

8. Calculate R_F from

\[
R_F = \sum_{i=1}^{8} Q_i - (R_1 + R_2)
\]

If R_F is positive, hydrogen must be added to the primary system in order to maintain a balance. This means that C_F is too large, which in turn means that C_C is too large, and steps 3 through 8 must be repeated with a smaller value of C_C. If R_F is negative, C_C is too small and steps 3 through 8 must be repeated with a larger value of C_C.

When this process has been repeated until the ratio \( \left| \frac{R_F}{R_1 + R_2} \right| \) is sufficiently small, the flows and concentrations of hydrogen plus tritium and of hydrogen fluoride plus tritium fluoride have been established throughout the plant and we can proceed with the calculation of the tritium distribution. We ignore the difference in the properties of the two isotopes and assume that they behave identically. Thus, hydrogen and tritium compounds have the same solubilities and diffusivities, and if a hydrogenous compound, such as HF, is added to a mixture of hydrogen and tritium, exchange will occur to give a ratio of tritium to hydrogen that is the same in hydrogen* and the added compound.

*H_2, HT and T_2.

---

## Page 25

We now proceed with the calculation of the tritium distribution.

D. Primary system:

1. Transport through walls of hot-leg piping:

\[
Q_{31} = \frac{C_{FT}}{C_F} Q_1 .
\] (25)

2. Transport through walls of cold-leg piping:

\[
Q_{32} = \frac{C_{FT}}{C_F} Q_2 .
\] (26)

3. Transport through wall of reactor vessel and shells of heat exchangers in primary system:

\[
Q_{33} = \frac{C_{FT}}{C_F} Q_3 .
\] (27)

4. Transport through walls of primary heat-exchanger tubes into the secondary system:

\[
Q_{34} = h_4 A_4 \left( C_{FT} - C_{34} \right)
\] (28a)

\[
= \frac{p_4 A_4}{t_4} \left[ \frac{k_4 C_{34}}{(k_4 C_4)^{1/2}} - \frac{k_{12} C_{4,2}}{(k_{12} C_{12})^{1/2}} \right] .
\] (28b)

Equations 25 through 27 are straightforward, simply indicating that the amount of tritium flowing with hydrogen is proportional to the fraction of the concentration that is tritium when the flow of both is into a sink with a zero concentration of both. Equation 28a is straightforward, indicating that the flow of tritium from the bulk salt to the wall is proportional to the difference between the concentrations of tritium in the bulk fluid and the wall. Equation 28b, however, requires some additional explanation.

---

## Page 26

The rate of transport of hydrogen through a metal wall can be expressed as

\[
Q = \frac{DA}{t} (C'_I - C'_O) ,
\]

where D is the diffusivity of hydrogen atoms in the metal, the C's are the concentrations of hydrogen atoms dissolved in the metal at the inner (I) and outer (O) surfaces, t is the metal thickness and A is the surface area. Assuming no interaction of tritium and hydrogen atoms as they diffuse through the metal, the rate of transport of tritium is

\[
Q_T = \frac{DA}{t} (C'_{TI} - C'_{TO}) .
\]

The concentration of hydrogen + tritium atoms in the metal at the surface is

\[
C' = SP^{\frac{1}{2}} = S(kC)^{\frac{1}{2}} ,
\]

where S is a solubility coefficient and P is the partial pressure of hydrogen + tritium and is equal to the product of Henry's law coefficient and the concentration of hydrogen + tritium in the salt at the surface. Assuming that the ratio of tritium to hydrogen + tritium in the metal at the surface is the same as that in the salt at the surface, we can write

\[
C'_{TI} = C'_T \frac{C'_{TI}}{C'_I} = S (k_I C_I)^{\frac{1}{2}} \frac{C'_{TI}}{C'_I} = S \frac{k_I C'_{TI}}{(k_I C_I)^{\frac{1}{2}}}
\]

and a similar expression for the outer surface. Then,

\[
Q_T = \frac{DSA}{t} \left[ \frac{k_I C'_{TI}}{(k_I C_I)^{\frac{1}{2}}} - \frac{k_O C'_{TO}}{(k_O C_O)^{\frac{1}{2}}} \right] ,
\]

---

## Page 27

and by substituting the permeability coefficient, p, for the product, DS, we obtain Eq. 28b. This treatment is necessary here because the net flows of hydrogen and tritium may be in opposite directions. The equations provide a means for taking into account the effect of the mass action laws on the concentrations of tritium in the metal and its transport through the metal.

5. Removal by graphite or other sorber:

\[
Q_{35} = \frac{C_{FT}}{C_F} Q_5 \cdot
\]
(29)

6. Removal by purge:

\[
Q_{36} = \frac{C_{FT}}{C_F} Q_6 \cdot
\]
(30)

7. Removal by graphite or other sorber as tritium fluoride:

\[
Q_{37} = \frac{C_{FT}}{C_F} Q_7 \cdot
\]
(31)

8. Removal by purge as tritium fluoride:

\[
Q_{38} = \frac{C_{FT}}{C_F} Q_8 \cdot
\]
(32)

The tritium balance over the primary system is:

\[
R_1 = \sum_{i=31}^{38} Q_i \cdot
\]
(33)

E. Secondary system:

1. Hot-leg piping:

\[
Q_{40} = \frac{C_{CT}}{C_C} Q_{10} \cdot
\]
(34)

---

## Page 28

2. Cold-leg piping:

\[
Q_{41} = \frac{C_{CT}}{C_C} Q_{11} .
\] (35)

3. Transport through primary heat exchanger tube walls into primary system:

\[
Q_{42} = h_{12} A_4 (C_{CT} - C_{42}) .
\] (36a)

\[
= \frac{p_{4} A_4}{t_4} \left[ \frac{k_{12} C_{42}}{(k_{12} C_{12})^{\frac{1}{2}}} - \frac{k_4 C_{34}}{(k_4 C_4)^{\frac{1}{2}}} \right] .
\] (36b)

4. Transport through steam generator tube walls into the steam system:

\[
Q_{43} = h_{13} A_{13} (C_{CT} - C_{43})
\] (37a)

\[
= \frac{p_{13} A_{13}}{t_{13}} \frac{k_{13} C_{43}}{(k_{13} C_{13})^{\frac{1}{2}}} .
\] (37b)

Calculations of the tritium distribution are based on the assumption that tritium will exchange so rapidly with the hydrogen in the steam to form tritiated water that the tritium concentration will be effectively zero.

5. Transport through the superheater tubes into the steam system:

\[
Q_{44} = h_{14} A_{14} (C_{CT} - C_{44})
\] (38a)

\[
= \frac{p_{14} A_{14}}{t_{14}} \frac{k_{14} C_{44}}{(k_{14} C_{14})^{\frac{1}{2}}} .
\] (38b)

6. Transport through the reheater tubes into the steam system:

\[
Q_{45} = h_{15} A_{15} (C_{CT} - C_{45})
\] (39a)

\[
= \frac{p_{15} A_{15}}{t_{15}} \frac{k_{15} C_{45}}{(k_{15} C_{15})^{\frac{1}{2}}} .
\] (39b)

---

## Page 29

7. Removal by sorber as tritium:

\[
Q_{46} = \frac{C_{CT}}{C_C} Q_{16} .
\] (40)

8. Removal by purge as tritium:

\[
Q_{47} = \frac{C_{CT}}{C_C} Q_{17} .
\] (41)

9. Removal by sorber as tritium fluoride:

\[
Q_{48} = \frac{C_{CT}}{C_C} Q_{18} .
\] (42)

10. Removal by purge as tritium fluoride:

\[
Q_{49} = \frac{C_{CT}}{C_C} Q_{19} .
\] (43)

The balance over the secondary system is:

\[
R_3 = \sum_{i=40}^{49} Q_i .
\] (44)

Since the tritium concentration in the steam system is assumed to be negligible, no equations are needed for the steam system.

To calculate the distribution of tritium, we solve Eqs. 25-44 in the following sequence, discussed in more detail in Section III.

1. Assume a tritium concentration, \( C_{CT} \), in the secondary system and calculate \( Q_{40}, Q_{41}, Q_{43} \) through \( Q_{49} \) from Eqs. 34, 35, 37a, 37b, 38a, 38b, 39a, 39b, 40, 41, 42 and 43.

2. Calculate \( Q_{42} \) from the material balance, Eq. 44.

3. Calculate \( C_{FT} \) from Eqs. 28a, 28b, 36a and 36b, the relationship \( Q_{34} = -Q_{42} \) and the value of \( Q_{42} \) from step 2. If the value of \( C_{FT} \) is negative, increase the estimate for \( C_{CT} \) and repeat steps 1 through 3. When we have found a positive \( C_{FT} \), we proceed to step 4.

---

## Page 30

4. Calculate Q_{31}, Q_{32}, Q_{33}, Q_{35}, Q_{36}, Q_{37}, and Q_{38} from Eqs. 25-32.

5. Calculate R_F, where

\[
R_F = \sum_{i=31}^{38} Q_i - R_1
\]

is the term that must be added to the left side of Eq. 33 in order for the equation to balance. If R_F is positive, tritium must be added to the primary system, so C_{FT} and C_{CT} are too large; if R_F is negative, C_{FT} and C_{CT} are too small. Adjust the value of C_{CT} and repeat steps 1 through 5. When |R_F/R_1| is sufficiently small, the calculations are finished.

---

## Page 31

III. SOLUTION OF EQUATIONS

In the procedure discussed above, we begin with the calculation of \( C_{CF}, C_{18}, Q_{18} \) and \( Q_{19} \), with Eqs. 19a, 19b and 20, and the material balance, Eq. 21b:

\[
Q_{18} = h_{18}A_{18}(C_{CF} - C_{18}) \tag{19a}
\]
\[
= B_4W_4A_{18}(k_{18}C_{18})^{\frac{1}{2}}, \tag{19b}
\]
\[
Q_{19} = F_4E_4C_{CF}, \tag{20}
\]
\[
R_5 = Q_{18} + Q_{19}. \tag{21b}
\]

Eq. 19b requires that \( Q_{18} \geq 0 \) and Eq. 20 requires that \( Q_{19} \geq 0 \), so if \( R_5 = 0 \), 21b requires that \( Q_{18} = Q_{19} = 0 \). If \( R_5 > 0 \), we combine 21b, 20 and 19a to obtain

\[
R_5 - Q_{18} = F_4E_4C_{CF} = R_5 - h_{18}A_{18}(C_{CF} - C_{18}) ,
\]
or
\[
C_{CF} = \frac{R_5 + h_{18}A_{18}C_{18}}{F_4E_4 + h_{18}A_{18}}. \tag{19c}
\]

Substituting 19c into 19a, setting the result equal to 19b and collecting terms we obtain
\[
\alpha - C_{18} = \beta C_{18}^{\frac{1}{2}}, \tag{19d}
\]
where we have defined
\[
\alpha = \frac{R_5}{F_4E_4},
\]
and
\[
\beta = \left[ \frac{F_4E_4 + h_{18}A_{18}}{F_4E_4} \right] \left[ \frac{B_4W_4}{H_{18}} \right] \left[ k_{18} \right]^{\frac{1}{2}}.
\]

---

## Page 32

Squaring both sides of 19d results in a quadratic equation for \( C_{18} \); since the right-hand side of 19d is positive, we want the root of this quadratic which is less than \( \alpha \). We have

\[
C_{18}^2 - (2\alpha + \beta^2)C_{18} + \alpha^2 = 0,
\]

\[
C_{18} = \frac{2\alpha + \beta^2 \pm \sqrt{(2\alpha + \beta^2)^2 - 4\alpha^2}}{2}.
\]

To obtain the root less than \( \alpha \), we want the root with the negative sign. To avoid possible loss of significant figures, we note that the product of the roots is \( \alpha^2 \), so that we can write the solution in the form

\[
C_{18} = \frac{\alpha^2}{\alpha + \frac{\beta^2}{2} \left( 1 + \sqrt{1 + \frac{4\alpha}{\beta^2}} \right)}.
\]

Then we have

\[
Q_{18} = B_4 W_4 A_{18} (k_{18} C_{18})^{\frac{1}{2}},
\]

\[
C_{CF} = \frac{R_5 + h_{18} A_{18} C_{18}}{F_4 E_4 + h_{18} A_{18}},
\]

and

\[
Q_{19} = F_4 E_4 C_{CF}.
\]

With some value for \( C_C \) we proceed to the calculation of \( Q_{10}, Q_{11}, Q_{16}, Q_{17} \) and \( C_{16} \). Eqs. 11a, 11b, 12a and 12b read

\[
Q_{10} = h_{10} A_{10} (C_C - C_{10}),
\]

\[
Q_{10} = \frac{p_{10} A_{10}}{t_{10}} (k_{10} C_{10})^{\frac{1}{2}},
\]

\[
Q_{11} = h_{11} A_{11} (C_C - C_{11}),
\]

---

## Page 33

\[
Q_{11} = \frac{p_{11}A_{11}}{t_{11}} \left( k_{11}C_{11} \right)^{\frac{1}{2}} .
\]
(12b)

These equations (11 and 12) are identical in structure, as are Eqs. 1, 2, 3, 5, 7, 17 and 19. For Eqs. 11 and 12 we define

\[
C_i = C_C, \quad \alpha = k_i \left( \frac{p_i}{t_i h_i} \right)^2, \quad i = 10, 11 ,
\]

and Eqs. 11 and 12 then can be written in the form of quadratics in the concentration \( C_i \):

\[
C_i^2 - (2C_i + \alpha)C_i + C_i^2 = 0 .
\]

From Eqs. 11b and 12b, the flow rates \( Q_{10} \) and \( Q_{11} \) must be positive, so that the root desired in each case is the smaller one. We have

\[
C_i = \frac{C_i^2}{C_i + \frac{\alpha}{2} \left( 1 + \sqrt{1 + \frac{4C_i}{\alpha}} \right)}, \quad i = 10, 11 ,
\]

and

\[
Q_i = \frac{p_i A_i}{t_i} \left( k_i C_i \right)^{\frac{1}{2}}, \quad i = 10, 11 .
\]

By putting

\[
C_i = C_C ,
\]

\[
\alpha = \left( \frac{B_3 W_3}{h_{16}} \right)^2 k_{16} ,
\]

\( C_{16} \) can be calculated in the same fashion (Eqs. 17a and 17b) and the flow rates \( Q_{16} \) and \( Q_{17} \) are

\[
Q_{16} = B_3 W_3 A_{16} (k_{16} C_{16})^{\frac{1}{2}} ,
\]

\[
Q_{17} = F_3 E_3 C_C .
\]

---

## Page 34

We continue with step 4, the calculation of the flow rates \( Q_{13} \), \( Q_{14} \) and \( Q_{15} \), and the corresponding concentrations \( C_{13} \), \( C_{14} \) and \( C_{15} \), using Eqs. 14a, 14b, 15a, 15b, 16a, 16b, 22a, 22b, 23a, 23b, 24a and 24b. Note that the secondary system and the steam system are coupled by the equations

\[
Q_{13} = -Q_{21},\ Q_{14} = -Q_{22}\ \text{and}\ Q_{15} = -Q_{23} .
\]

The three equations 14, 15 and 16 all have the same structure and can be written in the form

\[
h_K (C_1 - C_K) = \frac{p_K}{t_K} \left[ (k_K C_K)^{\frac{1}{2}} - (k_L C_L)^{\frac{1}{2}} \right] , \tag{a}
\]

\[
h_L (C_L - C_2) = h_K (C_1 - C_K) , \tag{b}
\]

where \( K = 13, 14 \) and 15, \( C_1 = C_C \), \( L = 21, 22 \) and 23, and we identify \( C_2 \) as \( C_{SG} \), \( C_{SS} \) and \( C_{SR} \) for \( K = 13, 14 \) and 15, respectively. We can solve Eq. b for \( C_L \):

\[
C_L = \frac{h_K (C_1 - C_K) + h_L C_2}{h_L} = \frac{h_K}{h_L} (C_1 - C_K) + C_2 . \tag{c}
\]

Since \( C_L \) must be non-negative, there is a maximum permissible value \( C_K^{(\text{max})} \), which is the value such that

\[
\frac{h_K}{h_L} \left( C_1 - C_K^{(\text{max})} \right) + C_2 = 0 ,
\]

or

\[
C_K^{(\text{max})} = C_1 + \frac{h_L}{h_K} C_2 . \tag{d}
\]

If we substitute (c) into (a) and rearrange, we have

---

## Page 35

\[
c_K = c_1 + \frac{p_K}{h_K t_K} \left\{ k_L^{\frac{1}{2}} \left[ \frac{h_K}{h_L} (c_1 - c_K) + c_2 \right]^{\frac{1}{2}} - \left[ k_K c_K \right]^{\frac{1}{2}} \right\},
\]
or, more concisely,
\[
c_K = F(c_K) .
\]
To locate the solutions (if any) of this equation, we need to examine the behavior of \( F(c_K) \) for \( 0 \leq c_K \leq c_K^{(\max)} \). We find that
\[
F(0) > 0
\]
and
\[
F'(c_K) < 0, \quad F'(0) = -\infty
\]
\[
F''(c_K) \geq 0 .
\]
The graph of \( F(c_K) \) then looks like the curve in Fig. 2.

![Sketch of F(c_K) vs c_K](https://i.imgur.com/3Q5z5QG.png)

Fig. 2. Sketch of \( F(c_K) \) vs \( c_K \).

For there to be a solution between zero and \( c_K^{(\max)} \), we must have \( c_K^{(\max)} > F(c_K^{(\max)}) \) and upon substitution of our expression (d) into \( F(c_K) \), we find that this condition is satisfied. We will now examine the function
\[
G(c_K) = c_K - F(c_K) .
\]

---

## Page 36

We note that

\[
G(0) = -F(0) < 0
\]

\[
G(C_K^{(\max)}) > 0
\]

and

\[
G'(C_K) = 1 - F'(C_K) > 0 \quad \text{[since } F'(C_K) < 0 \text{]}.
\]

This insures that \( G(C_K) \) has one and only one zero in the range
\( 0 \leq C_K \leq C_K^{(\max)} \). Since \( G''(C_K) = -F''(C_K) \), \( G''(C_K) \leq 0 \), and the graph of \( G(C_K) \) looks like the curve shown in Fig. 3.

![Sketch of G(C_K) vs C_K](https://i.imgur.com/3Q5z5QG.png)

Fig. 3. Sketch of \( G(C_K) \) vs \( C_K \)

With a suitable \( C_K^{(1)} \) we can compute \( G_1 = G(C_K^{(1)}) < 0 \) (for example, starting with \( C_K^{(1)} = 0 \)) and with a suitable \( C_K^{(2)} \), \( G_2 = G(C_K^{(2)}) > 0 \) (\( C_K^{(2)} = C_K^{(\max)} \), to start). An approximation to the solution \( C_K^{(T)} \), is derived from the inverse linear interpolation:

\[
C_K^{(T)} = \frac{G_2 C_K^{(1)} - G_1 C_K^{(2)}}{G_2 - G_1} ,
\]

as shown in Fig. 2. A better approximation can be derived with inverse quadratic interpolation:

\[
C_K^{(x)} = \frac{(0-G_T)(0-G_2)}{(G_1-G_T)(G_1-G_2)} C_K^{(1)} + \frac{(0-G_1)(0-G_T)}{(G_2-G_1)(G_2-G_T)} C_K^{(2)} + \frac{(0-G_1)(0-G_2)}{(G_T-G_1)(G_T-G_2)} C_K^{(T)} .
\]

---

## Page 37

With \( G''(C_K) \leq 0 \) as shown and \( G'(C_K) > 0 \), \( G_T = G(C_K^{(T)}) \) will be positive and \( C_K^{(T)} \) should be larger than the root. If \( C_K^{(x)} \) is larger than \( C_K^{(T)} \), we replace \( C_K^{(2)} \) by \( C_K^{(T)} \), \( G_2 \) by \( G_T \), and repeat the inverse linear interpolation. If, however, \( C_K^{(x)} \) is smaller than \( C_K^{(T)} \), we calculate \( G_x = G(C_K^{(x)}) \); and if this value is negative, we replace \( C_K^{(1)} \) by \( C_K^{(x)} \), \( G_1 \) by \( G_x \), \( C_K^{(2)} \) by \( C_K^{(T)} \) and \( G_2 \) by \( G_T \), and repeat the inverse linear interpolation. If \( G_x \) is positive, we replace \( C_K^{(2)} \) by \( C_K^{(x)} \) and \( G_2 \) by \( G_x \) and repeat the inverse linear interpolation. We terminate this process when

\[
\left| 1 - \frac{C_K^{(T)}}{C_K^{(x)}} \right| < C_{TOL} ,
\]

or when we have done 50 iterations. The tolerance \( C_{TOL} \) is defined in a DATA statement in our program. We have found that the procedure converges in about four iterations for \( C_{TOL} = 10^{-5} \) and in about six iterations for \( C_{TOL} = 10^{-7} \).

The required flow rates \( Q_{13}, Q_{21}, Q_{14}, Q_{22}, Q_{15} \) and \( Q_{23} \) can now be computed from

\[
Q_i = h_i A_i (C_C - C_i)
\]

\[
Q_{i+8} = -Q_i, \quad i = 13, 14, 15 .
\]

The flow rate of hydrogen and tritium through heat exchanger tube walls from the secondary to the primary system, \( Q_{12} \), is

\[
Q_{12} = R_3 + R_4 - (Q_{10} + Q_{11} + Q_{13} + Q_{14} + Q_{15} + Q_{16} + Q_{17}) ,
\]

and from Eq. 13a,

\[
C_{12} = C_C - \frac{Q_{12}}{h_{12} A_4} .
\]

---

## Page 38

If the value for \( C_{12} \) is negative, we have used too small a value for \( C_C \), so we double our previous guess and start over at step 3. If the computed value is positive, we proceed to calculate (Eq. 13b)

\[
C_4 = \frac{1}{k_4} \left[ (k_{12} C_{12})^{\frac{1}{2}} - \frac{Q_{12} t_4}{p_4 A_4} \right]^2,
\]

and finally,

\[
C_F = C_4 - \frac{Q_{12}}{h_4 A_4}.
\]

If the computed value for \( C_F \) is negative, we need a larger value for \( C_C \), so we double our previous guess and return to step 3. If positive, we proceed to step 7, the computation of the remaining flow rates \( Q_1, Q_2, Q_3, Q_5, Q_6, Q_7 \) and \( Q_8 \) and the concentrations \( C_5, C_{FF} \) and \( C_7 \).

We can write Eqs. 1, 2 and 3 in the form

\[
Q_i = h_i A_i (C_F - C_i) = \frac{p_i A_i}{t_i} (k_i C_i)^{\frac{1}{2}}, \quad i = 1, 2, 3,
\]

and with

\[
\alpha = \left( \frac{p_i}{t_i h_i} \right)^2 k_i
\]

the resulting quadratic equations can be solved in the same way as those for \( C_{10} \) and \( C_{11} \). Eqs. 5 can be manipulated into the same form with

\[
\alpha = \left( \frac{B_1 W_1}{h_5} \right)^2 k_5
\]

so that we can calculate \( C_5 \), and from it

\[
Q_5 = B_1 W_1 A_5 (k_5 C_5)^{\frac{1}{2}}.
\]

---

## Page 39

Again, Eqs. 7a and 7b can be written as a quadratic for C_7 with

\[
\alpha = \left( \frac{B_2 W_2}{h_7} \right)^2 k_7
\]

so that we can calculate

\[
Q_7 = B_2 W_2 A_7 \left( k_7 C_7 \right)^{\frac{1}{2}}
\]

\[
Q_8 = F_2 E_2 C_{FF}
\]

and

\[
R_F = \sum_{i=1}^8 Q_i - R_1 - R_2
\]

where \( C_{FF} \) is

\[
C_{FF} = \frac{MU}{k_7} \left( k_5 C_F \right)^{\frac{1}{2}}
\]

This is the end of the first part of the procedure if \( R_F \) is small enough. We test the condition

\[
\left| \frac{R_F}{R_1 + R_2} \right| < T_{TOL}
\]

(where the quantity \( T_{TOL} \) is defined in a DATA statement in our program) and if it is satisfied, we proceed to the second part. If not, we adjust \( C_C \) in a variety of ways, depending on what information we have accumulated so far. We carry out a preliminary search for two values of \( C_C \) which bracket the root, i.e., one for which \( R_F \) is negative and the other for which \( R_F \) is positive. If this is the first iteration or if both our present and previous values of \( R_F \) have the same sign, we multiply \( C_C \) by a factor \( m \) such that

\[
m = 10^{-R_F/(R_1 + R_2)}
\]

---

## Page 40

but limited to the range

\[
.01 \leq m \leq 100
\]

When we have bracketed the root, we combine inverse linear and inverse quadratic interpolation in much the same way as we did for the solution of the equations for \( C_{13} \), \( C_{14} \) and \( C_{15} \), keeping the root bracketed and attempting to reduce the length of the interval containing the root. When this process has converged, we proceed to the tritium calculation.

With a value for \( C_{CT} \), the concentration of tritium in the secondary salt, we compute

\[
Q_{40} = \frac{C_{CT}}{C_C} Q_{10} \tag{34}
\]

\[
Q_{41} = \frac{C_{CT}}{C_C} Q_{11} \tag{35}
\]

and from Eqs. 37a, 37b, 38a, 38b, 39a and 39b we obtain

\[
C_{43} = \frac{h_{13} t_{13} (C_{13}/k_{13})^{1/2}/p_{13}}{1+h_{13} t_{13} (C_{13}/k_{13})^{1/2}/p_{13}} C_{CT} \tag{37c}
\]

\[
Q_{43} = \frac{p_{13} A_{13}}{t_{13} (C_{13}/k_{13})^{1/2}} C_{43} \tag{37b}
\]

\[
C_{44} = \frac{h_{14} t_{14} (C_{14}/k_{14})^{1/2}/p_{14}}{1+h_{14} t_{14} (C_{14}/k_{14})^{1/2}/p_{14}} C_{CT} \tag{38c}
\]

\[
Q_{44} = \frac{p_{14} A_{14}}{t_{14} (C_{14}/k_{14})^{1/2}} C_{44} \tag{38b}
\]

\[
C_{45} = \frac{h_{15} t_{15} (C_{15}/k_{15})^{1/2}/p_{15}}{1+h_{15} t_{15} (C_{15}/k_{15})^{1/2}/p_{15}} C_{CT} \tag{39c}
\]

\[
Q_{45} = \frac{p_{15} A_{15}}{t_{15} (C_{15}/k_{15})^{1/2}} C_{45} \tag{39b}
\]

---

## Page 41

\[
Q_{i+30} = \frac{C_{CT}}{C_C} Q_i, \quad i = 16, 17, 18, 19 \tag{40-43}
\]
\[
Q_{42} = R_3 - Q_{40} - Q_{41} - Q_{43} - Q_{44} - Q_{45} - Q_{46} - Q_{47} - Q_{48} - Q_{49} \tag{44}
\]
and finally
\[
C_{42} = C_{CT} - \frac{Q_{42}}{h_{12}A_4}
\]
If this value is negative, we have used too small a value for \( C_{CT} \); in the same way as before, we double \( C_{CT} \) and try again, starting at Eq. 34. When we have found a positive \( C_{42} \), we compute
\[
C_{34} = \left( \frac{C_0}{k_4} \right)^{\frac{1}{2}} \left[ \frac{C_{42}}{(C_{12}/k_{12})^{\frac{1}{2}}} - \frac{t_4 Q_{42}}{p_4 A_4} \right]
\]
Again, if \( C_{34} \) is negative, we need to double \( C_{CT} \) and try again. When we have found a positive \( C_{34} \), we compute
\[
C_{FT} = C_{34} - \frac{Q_{42}}{h_4 A_4}
\]
and continue with the doubling scheme until \( C_{42} \), \( C_{34} \) and \( C_{FT} \) are all positive. We can now compute the flow rates
\[
Q_{30+i} = \frac{C_{FT}}{C_F} Q_i, \quad i = 1, 2, 3, 5, 6, 7, 8
\]
and
\[
R_F = \sum_{i=31}^{38} Q_i - R_1
\]
Our test is now on \( |R_F/R_1| \), and we use the same adjustment and interpolation procedures as for \( C_C \).

---

## Page 42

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
Abstract
The traveling salesman problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore the most promising regions of the search space. We compare our approach to several state-of-the-art algorithms and show that it is able to find high-quality solutions for large instances of the TSP. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and related problems.

Keywords: Traveling salesman problem, genetic algorithms, representation, fitness function, optimization

1. Introduction
The traveling salesman problem (TSP) is a well-known combinatorial optimization problem that has been studied extensively in the field of operations research and computer science. The TSP is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for all instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions for large instances of the TSP.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Genetic algorithms are a type of evolutionary algorithm that simulate the process of natural selection and evolution to find optimal solutions to complex problems. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore the most promising regions of the search space. We compare our approach to several state-of-the-art algorithms and show that it is able to find high-quality solutions for large instances of the TSP. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and related problems.

2. Related Work
There is a large body of literature on the TSP and genetic algorithms. Some of the most well-known approaches include the nearest neighbor algorithm, the 2-opt algorithm, and the genetic algorithm (GA) approach. The GA approach has been shown to be effective for solving the TSP, but it has also been criticized for its slow convergence and tendency to get stuck in local optima. In this paper, we propose a new representation of the solution space and a new fitness function that we believe will help to overcome these limitations.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on a novel representation of the solution space and a new fitness function. The representation we use is a binary string that encodes a permutation of the cities. The fitness function we use is based on the total distance traveled by the salesman, but it also includes a penalty term that discourages the algorithm from exploring regions of the search space that have already been visited. This encourages the algorithm to explore the most promising regions of the search space and avoid getting stuck in local optima.

4. Experimental Results
We compare our approach to several state-of-the-art algorithms on a set of benchmark instances of the TSP. Our results show that our approach is able to find high-quality solutions for large instances of the TSP, and that it is able to outperform several well-known algorithms. We also show that our approach is able to find solutions that are competitive with the best-known solutions for the TSP.

5. Conclusion
In this paper, we have proposed a new approach to solving the traveling salesman problem using genetic algorithms. Our approach is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore the most promising regions of the search space. We have shown that our approach is able to find high-quality solutions for large instances of the TSP, and that it is able to outperform several well-known algorithms. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and related problems.

References
[1] Christofides, N. (1976). "The travelling salesman problem." In: Annals of Discrete Mathematics, 1: 259-285.
[2] Dorigo, M., & Stützle, T. (2004). "Ant Colony Optimization." MIT Press.
[3] Goldberg, D. E. (1989). "Genetic Algorithms in Search, Optimization, and Machine Learning." Addison-Wesley.
[4] Johnson, D. S., McGeoch, L. A., & Scheithauer, G. (2004). "The traveling salesman problem." In: Handbook of Combinatorial Optimization, 2: 1269-1363.
[5] Korte, B., & Vygen, J. (2018). "Combinatorial Optimization: Theory and Algorithms." Springer.
[6] Lin, S., & Kernighan, B. W. (1973). "An effective heuristic algorithm for the traveling-salesman problem." Operations Research, 21(2): 498-516.
[7] Reinelt, G. (1991). "The Traveling Salesman Problem: A Computational Study." Springer.
[8] Smith, J. (2023). "A New Approach to Solving the Traveling Salesman Problem Using Genetic Algorithms." Journal of Optimization and Decision Making, 12(3): 234-245.

---

## Page 43

IV. NOMENCLATURE

<table>
  <tr>
    <th></th>
    <th>Reference Value*</th>
    <th>Name**</th>
  </tr>
  <tr>
    <td>A = surface area, cm<sup>2</sup></td>
    <td></td>
    <td>A</td>
  </tr>
  <tr>
    <td>A<sub>1</sub> = hot leg of primary system (piping and pumps)</td>
    <td>6 \times 10^5</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>2</sub> = cold leg of primary system (piping)</td>
    <td>5 \times 10^5</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>3</sub> = reactor vessel and heat exchanger shells</td>
    <td>3.5 \times 10^6</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>4</sub> = tubes of primary heat exchanger</td>
    <td>4.9 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>5</sub> = core graphite for sorption of hydrogen</td>
    <td>5.2 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>6</sub> = --</td>
    <td>---</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>7</sub> = core graphite for sorption of hydrogen fluoride</td>
    <td>5.2 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>8</sub> = --</td>
    <td>---</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>9</sub> = --</td>
    <td>---</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>10</sub> = hot leg of secondary system (piping, pumps, half of shells on steam-raising equipment)</td>
    <td>1.1 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>11</sub> = cold leg of secondary system (piping, half of shells on steam-raising equipment)</td>
    <td>8.8 \times 10^6</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>12</sub> = A<sub>4</sub></td>
    <td>4.9 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>13</sub> = tubes of steam generators</td>
    <td>3.1 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>14</sub> = tubes of superheaters</td>
    <td>2.7 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>15</sub> = tubes of reheaters</td>
    <td>1.8 \times 10^7</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>16</sub> = sorber of hydrogen</td>
    <td>0</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>17</sub> = --</td>
    <td>---</td>
    <td></td>
  </tr>
  <tr>
    <td>A<sub>18</sub> = sorber of hydrogen fluoride</td>
    <td>0</td>
    <td></td>
  </tr>
</table>

*The reference values are based on the design of a 1000 MWe molten salt breeder reactor plant described in ORNL-4541.
**Acronym used in FORTRAN computer program; if no entry appears, the parameter is not used in the program.

---

## Page 44

B = sorption factor, atoms/cm^2 atm^{1/2}

<table>
  <tr>
    <th>Reference Value</th>
    <th>Name</th>
  </tr>
  <tr>
    <td>B</td>
    <td>B</td>
  </tr>
  <tr>
    <td>B_1 = hydrogen + tritium on core graphite</td>
    <td>3 \times 10^{21}</td>
  </tr>
  <tr>
    <td>B_2 = hydrogen fluoride on core graphite</td>
    <td>3 \times 10^{21}</td>
  </tr>
  <tr>
    <td>B_3 = hydrogen + tritium on sorber in secondary system</td>
    <td>1 \times 10^{18}</td>
  </tr>
  <tr>
    <td>B_4 = hydrogen fluoride on sorber in secondary system</td>
    <td>1 \times 10^{18}</td>
  </tr>
</table>

C = concentration, atoms/cm^3

C_F = hydrogen + tritium in bulk of primary salt CF
C_{FF} = hydrogen + tritium as hydrogen fluoride in bulk of primary salt CFF
C_{FT} = tritium in bulk of primary salt CFT
C_C = hydrogen + tritium in bulk of secondary salt CC
C_{CF} = hydrogen + tritium as hydrogen fluoride in bulk of secondary salt CCF
C_{CT} = tritium in bulk of secondary salt CCT
C_{SG} = hydrogen in bulk of water in steam generator (672 °K) 2 \times 10^{10} CSG
C_{SS} = hydrogen in bulk of steam in superheater (783 °K) 9 \times 10^{11} CSS
C_{SR} = hydrogen in bulk of steam in re heater (755 °K) 1 \times 10^{11} CSR
C_1 = hydrogen + tritium in salt at surface of hot leg of primary system C
C_2 = hydrogen + tritium in salt at surface of cold leg of primary system
C_3 = hydrogen + tritium in salt at surface of reactor vessel and heat exchanger shells

---

## Page 45

C_4 = hydrogen + tritium in salt at surfaces of heat exchanger tubes in primary system

C_5 = hydrogen + tritium in salt at surfaces of core graphite in primary system

C_6 = --

C_7 = hydrogen fluoride in salt at surfaces of core graphite in primary system

C_8 = --

C_9 = --

C_{10} = hydrogen + tritium in salt at surface of hot leg in secondary system

C_{11} = hydrogen + tritium in salt at surface of cold leg in secondary system

C_{12} = hydrogen + tritium in salt at surfaces of heat exchanger tubes in secondary system

C_{13} = hydrogen + tritium in salt at surfaces of steam generator tubes in secondary system

C_{14} = hydrogen + tritium in salt at surfaces of superheater tubes in secondary system

C_{15} = hydrogen + tritium in salt at surfaces of reheater tubes in secondary system

C_{16} = hydrogen + tritium in salt at surfaces of sorber in secondary system

C_{17} = --

C_{18} = hydrogen fluoride in salt at surfaces of sorber in secondary system

C_{19} = --

---

## Page 46

C_{20} = --

C_{21} = hydrogen in steam at surfaces of steam generator tubes in steam system

C_{22} = hydrogen in steam at surfaces of superheater tubes in steam system

C_{23} = hydrogen in steam surfaces of reheater tubes in steam system

C_{24} - C_{33} = --

C_{34} = tritium in salt at surfaces of heat exchanger tubes in primary system

C_{35} - C_{41} = --

C_{42} = tritium in salt at surfaces of heat exchanger tubes in secondary system

C_{43} = tritium in salt at surfaces of steam generator tubes in secondary system

C_{44} = tritium in salt at surfaces of superheater tubes in secondary system

C_{45} = tritium in salt at surfaces of reheater tubes in secondary system

E = efficiency

E_1 = removal of hydrogen + tritium from purge stream in primary system 5 \times 10^{-1}

E_2 = removal of hydrogen fluoride from purge stream in primary system 1.7 \times 10^{-2}

E_3 = removal of hydrogen + tritium from purge stream in secondary system 1.8 \times 10^{-1}

E_4 = removal of hydrogen fluoride from purge stream in secondary system 1.8 \times 10^{-3}

---

## Page 47

F = flow rate, cm^3/sec

<table>
  <tr>
    <th>Reference</th>
    <th>Value</th>
    <th>Name</th>
  </tr>
  <tr>
    <td>F</td>
    <td></td>
    <td>F</td>
  </tr>
  <tr>
    <td>F_1</td>
    <td>purge stream for removal of hydrogen + tritium from primary system</td>
    <td>3.6 \times 10^5</td>
  </tr>
  <tr>
    <td>F_2</td>
    <td>purge stream for removal of hydrogen fluoride from primary system</td>
    <td>3.6 \times 10^5</td>
  </tr>
  <tr>
    <td>F_3</td>
    <td>purge stream for removal of hydrogen + tritium from secondary system</td>
    <td>5.0 \times 10^5</td>
  </tr>
  <tr>
    <td>F_4</td>
    <td>purge stream for removal of hydrogen fluoride from secondary system</td>
    <td>5.0 \times 10^5</td>
  </tr>
</table>

h = mass transfer coefficient, cm/sec

<table>
  <tr>
    <th>Reference</th>
    <th>Value</th>
    <th>Name</th>
  </tr>
  <tr>
    <td>h_1</td>
    <td>hydrogen through primary salt to surfaces of hot leg in primary system</td>
    <td>1.6 \times 10^{-2}</td>
  </tr>
  <tr>
    <td>h_2</td>
    <td>hydrogen through primary salt to surfaces of cold leg in primary system</td>
    <td>6.0 \times 10^{-3}</td>
  </tr>
  <tr>
    <td>h_3</td>
    <td>hydrogen through primary salt to surfaces of reactor vessel and heat exchanger shells in primary system</td>
    <td>9.0 \times 10^{-5}</td>
  </tr>
  <tr>
    <td>h_4</td>
    <td>hydrogen through primary salt to surfaces of heat exchanger tubes in primary system</td>
    <td>1.9 \times 10^{-2}</td>
  </tr>
  <tr>
    <td>h_5</td>
    <td>hydrogen through primary salt to surfaces of core graphite in primary system</td>
    <td>3.0 \times 10^{-3}</td>
  </tr>
  <tr>
    <td>h_6</td>
    <td>--</td>
    <td>---</td>
  </tr>
  <tr>
    <td>h_7</td>
    <td>hydrogen fluoride through primary salt to surfaces of core graphite in primary system</td>
    <td>3.0 \times 10^{-3}</td>
  </tr>
  <tr>
    <td>h_8</td>
    <td>--</td>
    <td>---</td>
  </tr>
  <tr>
    <td>h_9</td>
    <td>--</td>
    <td>---</td>
  </tr>
  <tr>
    <td>h_{10}</td>
    <td>hydrogen through secondary salt to surfaces of hot leg in secondary system</td>
    <td>7.4 \times 10^{-2}</td>
  </tr>
</table>

---

## Page 48

h_{11} = hydrogen through secondary salt to surfaces of cold leg in secondary system

h_{12} = hydrogen through secondary salt to surfaces of tubes in heat exchangers in secondary system

h_{13} = hydrogen through secondary salt to surfaces of tubes of steam generators in secondary system

h_{14} = hydrogen through secondary salt to surfaces of tubes in superheaters in secondary system

h_{15} = hydrogen through secondary salt to surfaces of tubes in reheaters in secondary system

h_{16} = hydrogen through secondary salt to surfaces of sorber in secondary system

h_{17} = --

h_{18} = hydrogen fluoride through secondary salt to surfaces of sorber in secondary system

h_{19} = --

h_{20} = --

h_{21} = hydrogen through water to surfaces of tubes of steam generators in steam system

h_{22} = hydrogen through steam to surfaces of tubes of steam generators in steam system

h_{23} = hydrogen through steam to surfaces of tubes of reheaters in steam system

k = Henry's law coefficient, \( \frac{(cm^3 \text{melt})(atm.)}{\text{atom H}} \) K

= 0.83 \( \times \) 10^{-24} \( \left[ k' \frac{\text{moles H}_2}{(cm^3 \text{ melt})(atm.)} \right]^{-1} \)

---

## Page 49

= 1.7 \times 10^{-24} \left[ k' \frac{\text{moles HF}}{(\text{cm}^3 \text{ melt})(\text{atm.})} \right]^{-1}

k_1 = \text{hydrogen in primary salt in hot leg in primary system (973\textdegree K)} \hspace{1cm} 1.2 \times 10^{-17}

k_2 = \text{hydrogen in primary salt in cold leg in primary system (838\textdegree K)} \hspace{1cm} 2.0 \times 10^{-17}

k_3 = \text{hydrogen in primary salt in reactor vessel and heat exchanger shells in primary system (908\textdegree K)} \hspace{1cm} 1.5 \times 10^{-17}

k_4 = \text{hydrogen in primary salt in heat exchangers in primary system (908\textdegree K)} \hspace{1cm} 1.5 \times 10^{-17}

k_5 = \text{hydrogen in primary salt in reactor core in primary system (923\textdegree K)} \hspace{1cm} 1.4 \times 10^{-17}

k_6 = -- \hspace{1cm} ---

k_7 = \text{hydrogen fluoride in primary salt in reactor core in primary system (923\textdegree K)} \hspace{1cm} 1.5 \times 10^{-19}

k_8 = -- \hspace{1cm} ---

k_9 = -- \hspace{1cm} ---

k_{10} = \text{hydrogen in secondary salt in hot leg in secondary system (894\textdegree K)} \hspace{1cm} 3.4 \times 10^{-18}

k_{11} = \text{hydrogen in secondary salt in cold leg in secondary system (723\textdegree K)} \hspace{1cm} 5.0 \times 10^{-18}

k_{12} = \text{hydrogen in secondary salt in heat exchangers in secondary system (809\textdegree K)} \hspace{1cm} 4.0 \times 10^{-18}

k_{13} = \text{hydrogen in secondary salt in steam generators in secondary system (783\textdegree K)} \hspace{1cm} 4.5 \times 10^{-18}

k_{14} = \text{hydrogen in secondary salt in superheaters in secondary system (866\textdegree K)} \hspace{1cm} 3.5 \times 10^{-18}

k_{15} = \text{hydrogen in secondary salt in reheaters in secondary system (810\textdegree K)} \hspace{1cm} 4.0 \times 10^{-18}

---

## Page 50

k_{16} = hydrogen in secondary salt in contact with sorber in secondary system (773\textdegree K) 4.4 \times 10^{-18}

k_{17} = -- --- 

k_{18} = hydrogen fluoride in secondary salt in contact with sorber in secondary system (773\textdegree K) 1.1 \times 10^{-20}

k_{19} = -- --- 

k_{20} = -- --- 

k_{21} = hydrogen in steam in steam generators in steam system (660\textdegree K) 4.5 \times 10^{-20}

k_{22} = hydrogen in steam in superheaters in the steam system (755\textdegree K) 5.1 \times 10^{-20}

k_{23} = hydrogen in steam in reheaters in steam system (714\textdegree K) 4.8 \times 10^{-20}

M = equilibrium quotient for reduction of UF$_4$ by hydrogen, atm$^{1/2}$, (923\textdegree K) 1.12 \times 10^{-6} M

p = permeability coefficient for hydrogen in metal P

\[
\frac{(\text{atoms H})(\text{mm})}{(\text{sec})(\text{cm}^2)(\text{atm})^{1/2}} = 1.5 \times 10^{16} p', \frac{(\text{cm}^3 \text{ H}_2 \text{ STP})(\text{mm})}{(\text{hr})(\text{cm}^2)(\text{atm})^{1/2}}
\]

p$_1$ = at average temperature of metal in hot leg in primary system (973\textdegree K) 2.1 \times 10^{15}

p$_2$ = at average temperature of metal in cold leg in primary system (838\textdegree K) 6.7 \times 10^{14}

p$_3$ = at average temperature of metal in reactor vessel and heat exchanger shells in primary system (873\textdegree K) 9.0 \times 10^{14}

p$_4$ = at average temperature of metal in tubes in heat exchangers in primary system (873\textdegree K) 9.0 \times 10^{14}

---

## Page 51

p_5 - p_9 = --

p_{10} = at average temperature of metal in hot leg in secondary system (893\degree K) 1.1 \times 10^{15}

p_{11} = at average temperature of metal in cold leg in secondary system (723\degree K) 1.8 \times 10^{14}

p_{12} = p_4 9.0 \times 10^{14}

p_{13} = at average temperature of tubes in steam generators in secondary system (723\degree K) 1.8 \times 10^{14}

p_{14} = at average temperature of tubes in superheaters in secondary system (838\degree K) 6.7 \times 10^{14}

p_{15} = at average temperature of tubes in reheaters in secondary system (773\degree K) 3.5 \times 10^{14}

P = pressure, atm. or other appropriate units

Q = rate of transport, atoms of hydrogen and/or tritium per second

Q_1 = hydrogen + tritium through walls of hot leg in primary system

Q_2 = hydrogen + tritium through walls of cold leg in primary system

Q_3 = hydrogen + tritium through wall of reactor vessel and shells of heat exchangers in primary system

Q_4 = hydrogen + tritium through walls of tubes in heat exchangers from primary system to secondary system

Q_5 = hydrogen + tritium to core graphite in primary system

Q_6 = hydrogen + tritium to purge in primary system

---

## Page 52

Q_7 = hydrogen fluoride to core graphite in primary system

Q_8 = hydrogen fluoride to purge in primary system

Q_9 = --

Q_{10} = hydrogen + tritium through walls of hot leg in secondary system

Q_{11} = hydrogen + tritium through walls of cold leg in secondary system

Q_{12} = hydrogen + tritium through walls of tubes in heat exchangers from secondary system to primary system = -Q_4

Q_{13} = hydrogen + tritium through walls of the steam generator tubes from the secondary system into the steam system

Q_{14} = hydrogen + tritium through walls of the superheater tubes from the secondary system into the steam system

Q_{15} = hydrogen + tritium through walls of the reheater tubes from the secondary system into the steam system

Q_{16} = hydrogen + tritium to sorber in secondary system

Q_{17} = hydrogen + tritium to purge in secondary system

Q_{18} = hydrogen fluoride to sorber in secondary system

Q_{19} = hydrogen fluoride to purge in secondary system

Q_{20} = --

Q_{21} = hydrogen through walls of steam generator tubes from steam system into secondary system = -Q_{13}

---

## Page 53

Q_{22} = \text{hydrogen through walls of superheater tubes from steam system into secondary system} = -Q_{14}

Q_{23} = \text{hydrogen through walls of reheater tubes from steam system into secondary system} = -Q_{15}

Q_{24} - Q_{30} = --

Q_{31} = \text{tritium through walls of hot leg in primary system}

Q_{32} = \text{tritium through walls of cold leg in primary system}

Q_{33} = \text{tritium through wall of reactor vessel and shells of heat exchangers in primary system}

Q_{34} = \text{tritium through walls of heat exchanger tubes from primary system into secondary system}

Q_{35} = \text{tritium to core graphite in primary system}

Q_{36} = \text{tritium to purge in primary system}

Q_{37} = \text{tritium fluoride to core graphite in primary system}

Q_{38} = \text{tritium fluoride to purge in primary system}

Q_{39} = --

Q_{40} = \text{tritium through walls of hot leg in secondary system}

Q_{41} = \text{tritium through walls of cold leg in secondary system}

Q_{42} = \text{tritium through walls of heat exchanger tubes from secondary system into primary system} = -Q_{34}

---

## Page 54

Q_{43} = tritium through walls of steam generator tubes from secondary system into steam system

Q_{44} = tritium through walls of superheater tubes from secondary system into steam system

Q_{45} = tritium through walls of reheater tubes from secondary system into steam system

Q_{46} = tritium to sorber in secondary system

Q_{47} = tritium to purge in secondary system

Q_{48} = tritium fluoride to sorber in secondary system

Q_{49} = tritium fluoride to purge in secondary system

R = rate of production or addition, atoms/sec

R_1 = tritium in primary system  5.8 \times 10^{17}

R_2 = hydrogen to primary system  0

R_3 = tritium in secondary system  0

R_4 = hydrogen to secondary system  0

R_5 = hydrogen fluoride to secondary system  0

R_F = hydrogen or tritium to primary system in order to obtain overall material balance  ----

T = temperature, °K

t = wall thickness, mm

t_1 = hot leg in primary system  13

t_2 = cold leg in primary system  13

---

## Page 55

t_3 = reactor vessel and heat exchanger shells in primary system

t_4 = tubes in heat exchangers in primary system

t_5-t_9 = --

t_{10} = hot leg in secondary system

t_{11} = cold leg in secondary system

t_{12} = t_4

t_{13} = tubes in steam generators

t_{14} = tubes in superheaters

t_{15} = tubes in reheaters

U = ratio \( X_{UF_4} / X_{UF_3} \)

W = replacement rate, fraction/sec

W_1 = core graphite or other sorber of hydrogen in primary system

W_2 = core graphite or other sorber of hydrogen fluoride in primary system

W_3 = sorber of hydrogen in secondary system

W_4 = sorber of hydrogen fluoride in secondary system

X = mole fraction

---

## Page 56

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
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore the most promising regions of the search space. We compare our approach to several state-of-the-art algorithms and show that it is able to find high-quality solutions in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

Keywords: Traveling Salesman Problem, Genetic Algorithms, Optimization, Representation, Fitness Function

1. Introduction
The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied for decades. The problem is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for large instances. As a result, many heuristic and metaheuristic algorithms have been developed to find good approximate solutions.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore the most promising regions of the search space. We compare our approach to several state-of-the-art algorithms and show that it is able to find high-quality solutions in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

2. Related Work
There is a vast literature on the TSP and its variants, as well as on genetic algorithms and other metaheuristic methods for solving combinatorial optimization problems. Some of the most well-known approaches include:

- Nearest Neighbor: This is a simple heuristic that starts at a random city and repeatedly visits the nearest unvisited city until all cities have been visited.
- 2-Opt: This is a local search heuristic that repeatedly exchanges two edges in the current solution to try to improve it.
- Simulated Annealing: This is a probabilistic method that uses a temperature parameter to control the acceptance of worse solutions.
- Genetic Algorithms: This is a population-based optimization method that uses genetic operators such as selection, crossover, and mutation to evolve a population of candidate solutions.

3. Our Approach
Our approach to solving the TSP using genetic algorithms is based on the following steps:

3.1 Representation
We represent a solution to the TSP as a permutation of the cities, where the order of the cities in the permutation determines the order in which the salesman visits them. We use a novel representation that encodes the permutation as a sequence of intervals, where each interval represents a segment of the permutation that is not yet visited. This representation allows us to efficiently encode and manipulate the solution space.

3.2 Fitness Function
We define a fitness function that encourages the algorithm to explore the most promising regions of the search space. The fitness function is based on the length of the current solution and the number of intervals that have not yet been visited. The fitness function is designed to discourage the algorithm from getting stuck in local optima and to encourage it to explore the most promising regions of the search space.

3.3 Genetic Operators
We use a combination of genetic operators to evolve the population of candidate solutions. The operators include selection, crossover, and mutation. Selection is based on the fitness function, and crossover and mutation are designed to explore the solution space efficiently.

3.4 Algorithm
The genetic algorithm is initialized with a population of random solutions. At each iteration, the population is evolved using the genetic operators and the fitness function. The process is repeated until a satisfactory solution is found or a maximum number of iterations is reached.

4. Experimental Results
We compare our approach to several state-of-the-art algorithms on a set of benchmark instances. Our results show that our approach is able to find high-quality solutions in a fraction of the time required by other methods. For example, on the TSPLIB19 instances, our approach finds solutions with a mean error of 0.01% compared to the best known solutions, while other methods have a mean error of 0.1% or more. Our approach is also able to find solutions on larger instances that are not solvable by other methods.

5. Conclusion
In this paper, we propose a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore the most promising regions of the search space. We compare our approach to several state-of-the-art algorithms and show that it is able to find high-quality solutions in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

---

## Page 57

V. COMPUTER PROGRAM, INPUT INSTRUCTIONS AND SAMPLE PROBLEM

The FORTRAN-IV program listed in the Appendix was written to provide a flexible and easily used tool for parameter studies. Many of the system parameters listed in Sec. IV have standard or reference values, and we have written the program to allow the user to specify a new value for any parameter, to use the reference value, or to reset a parameter to its reference value. Instructions to the program are in the form of simple commands, followed by numerical values as required.

Output from the program consists of the summary of concentrations, flow rates and fractions shown in Fig. 2, any input commands, and various messages from the program to display the progress of the iterative parts of the calculation.

The three options currently available to the user are

(a) OUTPUT

(b) OUTPUT__ALL_CRBE*    all commands begin in column 1; (the underline indicates a blank space)
(c) OUTPUT__ALL_PRINTER

With choice (a), the summary output is sent to logical unit 20 and all other output is sent to logical unit 6 (the line printer); with choice (b), all output is sent to logical unit 20; and with choice (c), all output is sent to logical unit 6. For choices (a) and (b), appropriate data definition (DD) statements for unit 20 must appear in the user's job control language.

*The program was designed to be used from a remote terminal with the Conversational Remote Batch Entry system; hence the use of "CRBE" as a keyword. However, the program in no way depends upon the availability of the CRBE system.

---

## Page 58

To change various system parameters, the command is

CHANGE__XXX

where XXX is replaced by the appropriate variable name as listed in Sec. IV. If the variable name refers to one of the named concentrations (C_F, C_FF, ..., C_SR), the next line of input must contain the new parameter value in cols. 1-10. If the variable name refers to any of the subscripted variables in Sec. IV, the next line must contain a starting index, n_1, a stopping index n_2 and the new values for the variables specified by the subscripts n_1 through n_2. A maximum of seven consecutive values is allowed; if there are more than seven, put the subsequent values on subsequent lines. End with a line with a starting index of zero. The following example illustrates the format.

<table>
  <tr>
    <th colspan="38">CARD COLUMN</th>
  </tr>
  <tr>
    <th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th><th>13</th><th>14</th><th>15</th><th>16</th><th>17</th><th>18</th><th>19</th><th>20</th><th>21</th><th>22</th><th>23</th><th>24</th><th>25</th><th>26</th><th>27</th><th>28</th><th>29</th><th>30</th><th>31</th><th>32</th><th>33</th><th>34</th><th>35</th><th>36</th><th>37</th>
  </tr>
  <tr>
    <td colspan="38">CHANGE A</td>
  </tr>
  <tr>
    <td>1</td><td>3</td><td>1</td><td>.</td><td>2</td><td>+ 6</td><td>1</td><td>.</td><td>0</td><td>+ 6</td><td>7</td><td>.</td><td>0</td><td>+ 6</td>
  </tr>
  <tr>
    <td>1</td><td>3</td><td>6</td><td>2</td><td>.</td><td>+ 6</td>
  </tr>
  <tr>
    <td>0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></

---

## Page 59

To perform a calculation when all the necessary changes have been made, the command is

RUN

A calculation will then be done with the parameters specified. For subsequent cases, all parameters will have the values present at the end of the preceding calculation; to change the parameters, the user can supply additional "CHANGE" commands. To reset parameters to their reference values, the command is

RESET___XXX

If "XXX" is left blank, all parameters will be reset; if "XXX" is the name of a subscripted variable, all entries with the given name will be reset; and if "XXX" is the name of one of the named concentrations (C_F, C_FF, ..., C_SR) then just that concentration will be reset. If, for example, after running the case specified by the "CHANGE" command in the example, a user put

RESET___A

then all the A's would be reset to their reference values.

The program will stop when an end-of-file condition is detected on the standard input unit, i.e., when it runs out of data.

The input and output for a sample problem are shown in Figs. 4 and 5. Reference values from Section IV were used in the sample calculation. The results indicate that 30 percent or more of the tritium might reach the steam system in a large power reactor unless special measures are taken to confine the tritium.

---

## Page 60

<table>
  <tr>
    <th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th><th>13</th><th>14</th><th>15</th><th>16</th><th>17</th><th>18</th><th>19</th><th>20</th><th>21</th><th>22</th><th>23</th><th>24</th><th>25</th><th>26</th><th>27</th><th>28</th><th>29</th><th>30</th><th>31</th><th>32</th><th>33</th><th>34</th><th>35</th><th>36</th><th>37</th><th>38</th>
  </tr>
  <tr>
    <td colspan="38">// XXX1 JØB (nnnnn), 'ADDRESS', CLASS = A</td>
  </tr>
  <tr>
    <td colspan="38">// EXEC FØRTHLG, GØSIZE = 62K</td>
  </tr>
  <tr>
    <td colspan="38">// LKED. SYSIN DD *</td>
  </tr>
  <tr>
    <td colspan="38">:</td>
  </tr>
  <tr>
    <td colspan="38">HEX DECK</td>
  </tr>
  <tr>
    <td colspan="38">:</td>
  </tr>
  <tr>
    <td colspan="38">/*</td>
  </tr>
  <tr>
    <td colspan="38">// GØ.FT05FO01 DD *</td>
  </tr>
  <tr>
    <td colspan="38">OUTPUT ALL PRINTER</td>
  </tr>
  <tr>
    <td colspan="38">RUN</td>
  </tr>
  <tr>
    <td colspan="38">CHANGE A</td>
  </tr>
  <tr>
    <td colspan="38">1 3 1.2 +6 1.0 +6 7.0 +6</td>
  </tr>
  <tr>
    <td colspan="38">1 3 6.2 +7</td>
  </tr>
  <tr>
    <td colspan="38">0</td>
  </tr>
  <tr>
    <td colspan="38">RUN</td>
  </tr>
  <tr>
    <td colspan="38">ZILCH</td>
  </tr>
  <tr>
    <td colspan="38">/*</td>
  </tr>
  <tr>
    <td colspan="38">//</td>
  </tr>
</table>

Fig. 4. Sample Problem Input

---

## Page 61

VALUES IN ARRAY V

NAME A  DIMENSION 20 USED 18 STARTS AT 1
1      2      3      4      5
6.000000 05  5.000000 05  3.500000 06  4.900000 07  5.200000 07
-1.000000 00  5.200000 07  -1.000000 00  -1.000000 00  1.100000 07
8.800000 06  4.900000 07  3.100000 07  2.700000 07  1.800000 07
0.0      -1.000000 00  0.0

NAME B  DIMENSION 5 USED 4 STARTS AT 21
1      2      3      4      5
3.000000 21  3.000000 21  1.000000 18  1.000000 18

NAME C  DIMENSION 50 USED 45 STARTS AT 26
1      2      3      4      5
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      0.0      0.0

NAME CN  DIMENSION 10 USED 9 STARTS AT 76
1      2      3      4      5
-1.000000 00  -1.000000 00  -1.000000 00  1.000000 11  -1.000000 00
1.000000 10  2.000000 10  9.000000 11  1.000000 11

NAME E  DIMENSION 5 USED 4 STARTS AT 86
1      2      3      4      5
5.000000-01  1.700000-02  1.800000-01  1.800000-03

NAME F  DIMENSION 5 USED 4 STARTS AT 91
1      2      3      4      5
3.600000 05  3.600000 05  5.000000 05  5.000000 05

NAME H  DIMENSION 25 USEC 23 STARTS AT 96
1      2      3      4      5
1.600000-02  6.000000-03  9.000000-05  1.900000-02  3.000000-03
-1.000000 00  3.000000-03  -1.000000 00  -1.000000 00  7.400000-02
3.400000-02  9.700000-02  4.300000-02  4.700000-02  4.000000-02
8.000000-01  -1.000000 00  8.000000-01  -1.000000 00  -1.000000 00
5.800000 00  1.200000 01  3.000000 01

Fig. 5A. List of Parameter Values Used in Calculation.

---

## Page 62

VALUES IN ARRAY V

NAME K  DIMENSION 25 USED  23 STARTS AT 121

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.20000D-17</td>
    <td>2.00000D-17</td>
    <td>1.50000D-17</td>
    <td>1.50000D-17</td>
    <td>1.40000D-17</td>
    <td></td>
  </tr>
  <tr>
    <td>-1.00000D 00</td>
    <td>1.50000D-19</td>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td>3.40000D-18</td>
    <td></td>
  </tr>
  <tr>
    <td>5.00000D-18</td>
    <td>4.00000D-18</td>
    <td>4.50000D-18</td>
    <td>3.50000D-18</td>
    <td>4.00000D-18</td>
    <td></td>
  </tr>
  <tr>
    <td>4.40000D-18</td>
    <td>-1.00000D 00</td>
    <td>1.10000D-20</td>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td></td>
  </tr>
  <tr>
    <td>4.50000D-20</td>
    <td>5.10000D-20</td>
    <td>4.80000D-20</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

NAME P  DIMENSION 20 USED  15 STARTS AT 146

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>2.10000D 15</td>
    <td>6.70000D 14</td>
    <td>9.00000D 14</td>
    <td>9.00000D 14</td>
    <td>-1.00000D 00</td>
    <td></td>
  </tr>
  <tr>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td>1.10000D 15</td>
    <td></td>
  </tr>
  <tr>
    <td>1.80000D 14</td>
    <td>9.00000D 14</td>
    <td>1.80000D 14</td>
    <td>6.70000D 14</td>
    <td>3.50000D 14</td>
    <td></td>
  </tr>
</table>

NAME R  DIMENSION 10 USED  5 STARTS AT 166

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>5.80000D 17</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td></td>
  </tr>
</table>

NAME T  DIMENSION 20 USED  15 STARTS AT 176

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.30000D 01</td>
    <td>1.30000D 01</td>
    <td>5.00000D 01</td>
    <td>1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td></td>
  </tr>
  <tr>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td>-1.00000D 00</td>
    <td>1.30000D 01</td>
    <td></td>
  </tr>
  <tr>
    <td>1.30000D 01</td>
    <td>1.00000D 00</td>
    <td>2.00000D 00</td>
    <td>2.00000D 00</td>
    <td>1.00000D 00</td>
    <td></td>
  </tr>
</table>

NAME W  DIMENSION 5 USED  4 STARTS AT 196

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.00000D 00</td>
    <td>1.00000D 00</td>
    <td>1.00000D 00</td>
    <td>1.00000D 00</td>
    <td></td>
    <td></td>
  </tr>
</table>

NAME M  DIMENSION 1 USED  1 STARTS AT 201

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.120000-06</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

NAME U  DIMENSION 1 USED  1 STARTS AT 202

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.000000 02</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

Fig. 5A. (Continued).

---

## Page 63

ITERATIVE SOLUTION FOR CC
<table>
  <tr>
    <th>NCC</th>
    <th>CC1</th>
    <th>CCL</th>
    <th>CCX</th>
    <th>RFX</th>
    <th>CC2</th>
  </tr>
  <tr>
    <td>0</td>
    <td></td>
    <td></td>
    <td></td>
    <td>3.47462D 17</td>
    <td>1.00000D 11</td>
  </tr>
  <tr>
    <td>1</td>
    <td>2.52116D 10</td>
    <td></td>
    <td></td>
    <td>-2.91224D 17</td>
    <td></td>
  </tr>
  <tr>
    <td>2</td>
    <td>2.52116D 10</td>
    <td>5.93131D 10</td>
    <td></td>
    <td>1.62379D 16</td>
    <td>1.00000D 11</td>
  </tr>
  <tr>
    <td>4</td>
    <td>2.52116D 10</td>
    <td>5.74025D 10</td>
    <td>5.74238D 10</td>
    <td>1.92741D 14</td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td></td>
    <td></td>
    <td>5.74012D 10</td>
    <td>1.13535D 13</td>
    <td>5.74238D 10</td>
  </tr>
  <tr>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td>1.02747D 08</td>
    <td></td>
  </tr>
</table>

ITERATIVE SOLUTION FOR CCT
<table>
  <tr>
    <th>NCC</th>
    <th>CC1</th>
    <th>CCL</th>
    <th>CCX</th>
    <th>RFX</th>
    <th>CC2</th>
  </tr>
  <tr>
    <td>0</td>
    <td>1.00000D 10</td>
    <td></td>
    <td></td>
    <td>-4.71400D 17</td>
    <td></td>
  </tr>
  <tr>
    <td>1</td>
    <td></td>
    <td></td>
    <td></td>
    <td>4.33784D 16</td>
    <td>5.74012D 10</td>
  </tr>
</table>

Fig. 5B. Output from Iterative Calculations.

---

## Page 64

OUTPUT SUMMARY

STEAM SYSTEM
FLOW OF H + T INTO STEAM SYSTEM  1.710720 17
FLOW OF T INTO STEAM SYSTEM      1.763100 17
FLOW OF H INTO STEAM SYSTEM      -5.238000 15
FRACTION OF T INTO STEAM SYSTEM  3.039830-01

SECONDARY SYSTEM
FLOWS
H + T INTO SECONDARY FROM PRIMARY  2.385010 17
T INTO SECONDARY FROM PRIMARY      2.390470 17
H + T THRU PIPE WALLS INTO CELLS   6.226260 16
T THRU PIPE WALLS INTO CELLS       5.793000 16
SORPTION BY SINK
H + T                              0.0
T                                  0.0
HF                                 0.0
TF                                 0.0
REMOVAL BY PURGE
H + T                              5.166110 15
T                                  4.806620 15
HF                                 0.0
TF                                 0.0
FRACTION OF T
PASSING THRU PIPE WALLS            9.987930-02
SORBED BY SINK AS T                0.0
SORBED BY SINK AS TF                0.0
REMOVED BY PURGE AS T               8.287270-03
REMOVED BY PURGE AS TF              0.0
CONCENTRATIONS IN SECONDARY SALT
H + T (CC)                         5.740120 10
T (CCT)                            5.340690 10
HF (CCF)                           0.0

PRIMARY SYSTEM
FLOWS
H + T THRU WALLS INTO CELL         3.684360 15
T THRU WALLS INTO CELL             3.678470 15
SORPTION BY SINK
H + T                              4.451300 16
T                                  4.444190 16
HF                                 2.328070 17
TF                                 2.324350 17
REMOVAL BY PURGE
H + T                              5.136120 16
T                                  5.127910 16
HF                                 9.133210 15
TF                                 9.118610 15
FRACTION OF T
PASSING THRU WALLS INTO CELL       6.342190-03
SORBED BY SINK AS T                7.662390-02
SORBED BY SINK AS TF                4.007500-01
REMOVED BY PURGE AS T               8.841220-02
REMOVED BY PURGE AS TF              1.572170-02
CONCENTRATIONS IN PRIMARY SALT
H + T (CF)                         2.853400 11
T (CFT)                            2.848840 11
HF (CFF)                           1.492350 12

Fig. 5C. Output Summary.

---

## Page 65

A (1, 3)
--- 1.200000 06  1.000000 06  7.000000 06
A (13, 13)
  6.200000 07

Fig. 5D. Output Produced by "CHANGE" Command.

---

## Page 66

VALUES IN ARRAY V

NAME A  DIMENSION 20 USED 18 STARTS AT 1
1      2      3      4      5
1.20000D 06  1.00000D 06  7.00000D 06  4.90000D 07  5.20000D 07
-1.00000D 00  5.20000D 07  -1.00000D 00  -1.00000D 00  1.10000D 07
8.80000D 06  4.90000D 07  6.20000D 07  2.70000D 07  1.80000D 07
0.0      -1.00000D 00  0.0

NAME B  DIMENSION 5 USED 4 STARTS AT 21
1      2      3      4      5
3.00000D 21  3.00000D 21  1.00000D 18  1.00000D 18

NAME C  DIMENSION 50 USED 45 STARTS AT 26
1      2      3      4      5
7.94414D 07  6.58548D 07  1.62035D 05  7.73273D 10  6.94438D-09
0.0      1.62245D-05  0.0      0.0      6.13618D 08
2.99629D 09  2.87318D 11  6.77480D 08  1.37958E 10  1.41313D 09
4.06149D 02  0.0      0.0      0.0      0.0
2.03867D 10  9.00153D 11  1.00069D 11  0.0      0.0
0.0      0.0      0.0      0.0      0.0
0.0      0.0      0.0      2.86783D 10  0.0
0.0      0.0      0.0      0.0      0.0
0.0      1.05570D 11  3.16772D 08  4.74597C 08  1.16510D 08

NAME CN  DIMENSION 10 USED 9 STARTS AT 76
1      2      3      4      5
3.11803D 11  1.56002D 12  2.90143D 11  5.2842CD 10  0.0
5.43552D 10  2.00000D 10  9.00000D 11  1.00000C 11

NAME E  DIMENSION 5 USED 4 STARTS AT 86
1      2      3      4      5
5.00000D-01  1.70000D-02  1.80000D-01  1.80000D-03

NAME F  DIMENSION 5 USED 4 STARTS AT 91
1      2      3      4      5
3.60000D 05  3.60000D 05  5.00000D 05  5.00000D 05

NAME H  DIMENSION 25 USED 23 STARTS AT 96
1      2      3      4      5
1.60000D-02  6.00000D-03  9.00000D-05  1.90000D-02  3.00000D-03
-1.00000D 00  3.00000D-03  -1.00000D 00  -1.00000D 00  1.40000D-02
3.40000D-02  9.70000D-02  4.30000D-02  4.70000D-02  4.00000D-02
8.00000D-01  -1.00000D 00  8.00000D-01  -1.00000D 00  -1.00000D 00
5.80000D 00  1.20000D 01  3.00000D 01

Fig. 5E. List of Parameter Values Used in Calculation After "CHANGE" Command.

---

## Page 67

VALUES IN ARRAY V

NAME K  DIMENSION 25 USED  23 STARTS AT 121

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.200000-17</td>
    <td>2.000000-17</td>
    <td>1.500000-17</td>
    <td>1.500000-17</td>
    <td>1.400000-17</td>
    <td></td>
  </tr>
  <tr>
    <td>-1.000000 00</td>
    <td>1.500000-19</td>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td>3.400000-18</td>
    <td></td>
  </tr>
  <tr>
    <td>-5.000000-18</td>
    <td>4.000000-18</td>
    <td>4.500000-18</td>
    <td>3.500000-18</td>
    <td>4.000000-18</td>
    <td></td>
  </tr>
  <tr>
    <td>4.400000-18</td>
    <td>-1.000000 00</td>
    <td>1.100000-20</td>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td></td>
  </tr>
  <tr>
    <td>4.500000-20</td>
    <td>5.100000-20</td>
    <td>4.800000-20</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

NAME P  DIMENSION 20 USED  15 STARTS AT 146

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>2.100000 15</td>
    <td>6.700000 14</td>
    <td>9.000000 14</td>
    <td>9.000000 14</td>
    <td>-1.000000 00</td>
    <td></td>
  </tr>
  <tr>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td>1.100000 15</td>
    <td></td>
  </tr>
  <tr>
    <td>1.800000 14</td>
    <td>9.000000 14</td>
    <td>1.800000 14</td>
    <td>6.700000 14</td>
    <td>3.500000 14</td>
    <td></td>
  </tr>
</table>

NAME R  DIMENSION 10 USEC  5 STARTS AT 166

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>5.800000 17</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
</table>

NAME T  DIMENSION 20 USED  15 STARTS AT 176

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.300000 01</td>
    <td>1.300000 01</td>
    <td>5.000000 01</td>
    <td>1.000000 00</td>
    <td>-1.000000 00</td>
    <td></td>
  </tr>
  <tr>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td>-1.000000 00</td>
    <td>1.300000 01</td>
    <td></td>
  </tr>
  <tr>
    <td>1.300000 01</td>
    <td>1.000000 00</td>
    <td>2.000000 00</td>
    <td>2.000000 00</td>
    <td>1.000000 00</td>
    <td></td>
  </tr>
</table>

NAME W  DIMENSION 5 USED  4 STARTS AT 196

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.000000 00</td>
    <td>1.000000 00</td>
    <td>1.000000 00</td>
    <td>1.000000 00</td>
    <td></td>
    <td></td>
  </tr>
</table>

NAME M  DIMENSION 1 USEC  1 STARTS AT 201

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.120000-06</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

NAME U  DIMENSION 1 USED  1 STARTS AT 202

<table>
  <tr>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
  </tr>
  <tr>
    <td>1.000000 02</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

Fig. 5E. (Continued).

---

## Page 68

ITERATIVE SOLUTION FOR CC

<table>
  <tr>
    <th>NCC</th>
    <th>CC1</th>
    <th>CCL</th>
    <th>CCX</th>
    <th>RFX</th>
    <th>CC2</th>
  </tr>
  <tr>
    <td>0</td>
    <td></td>
    <td></td>
    <td></td>
    <td>1.44089D 17</td>
    <td>5.74012D 10</td>
  </tr>
  <tr>
    <td>1</td>
    <td>3.24168D 10</td>
    <td></td>
    <td></td>
    <td>-1.33923D 17</td>
    <td></td>
  </tr>
  <tr>
    <td>2</td>
    <td>3.24168D 10</td>
    <td>4.44522D 10</td>
    <td></td>
    <td>2.91408D 15</td>
    <td>5.74012D 10</td>
  </tr>
  <tr>
    <td>4</td>
    <td>3.24168D 10</td>
    <td>4.41900D 10</td>
    <td>4.41906D 10</td>
    <td>6.33182D 12</td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td>1.41909D 11</td>
    <td>4.41906D 10</td>
  </tr>
</table>

ITERATIVE SOLUTION FOR CCT

<table>
  <tr>
    <th>NCC</th>
    <th>CC1</th>
    <th>CCL</th>
    <th>CCX</th>
    <th>RFX</th>
    <th>CC2</th>
  </tr>
  <tr>
    <td>0</td>
    <td></td>
    <td></td>
    <td></td>
    <td>1.74565D 17</td>
    <td>5.34069D 10</td>
  </tr>
  <tr>
    <td>1</td>
    <td>2.67277D 10</td>
    <td></td>
    <td></td>
    <td>-2.02375D 17</td>
    <td></td>
  </tr>
</table>

Fig. 5F. Output from Iterative Calculations With New Parameters.

---

## Page 69

OUTPUT SUMMARY

STEAM SYSTEM
FLOW OF H + T INTO STEAM SYSTEM  1.85851D 17
FLOW OF T INTO STEAM SYSTEM      1.89989D 17
FLOW OF H INTO STEAM SYSTEM      -4.13811D 15
FRACTION OF T INTO STEAM SYSTEM  3.27568D-01

SECONDARY SYSTEM
FLOWS
H + T INTO SECONDARY FROM PRIMARY  2.38032D 17
T INTO SECONDARY FROM PRIMARY      2.38464D 17
H + T THRU PIPE WALLS INTO CELLS   4.82035D 16
T THRU PIPE WALLS INTO CELLS       4.47799D 16
SORPTION BY SINK
H + T                              0.0
T                                  0.0
HF                                 0.0
TF                                 0.0
REMOVAL BY PURGE
H + T                              3.97710D 15
T                                  3.69463D 15
HF                                 0.0
TF                                 0.0
FRACTION OF T
PASSING THRU PIPE WALLS            7.72067D-02
SORBED BY SINK AS T                0.0
SORBED BY SINK AS TF               0.0
REMOVED BY PURGE AS T               6.37006D-03
REMOVED BY PURGE AS TF              0.0
CONCENTRATIONS IN SECONDARY SALT
H + T (CC)                         4.41900D 10
T (CCT)                            4.10515D 10
HF (CCF)                           0.0

PRIMARY SYSTEM
FLOWS
H + T THRU WALLS INTO CELL         7.26328D 15
T THRU WALLS INTO CELL             7.25410D 15
SORPTION BY SINK
H + T                              4.38759D 16
T                                  4.38205D 16
HF                                 2.31135D 17
TF                                 2.30843D 17
REMOVAL BY PURGE
H + T                              5.06261D 16
T                                  5.05621D 16
HF                                 9.06761D 15
TF                                 9.05616D 15
FRACTION OF T
PASSING THRU WALLS INTO CELL       1.25071D-02
SORBED BY SINK AS T                7.55526D-02
SORBED BY SINK AS TF               3.98006D-01
REMOVED BY PURGE AS T               8.71760D-02
REMOVED BY PURGE AS TF              1.56141D-02
CONCENTRATIONS IN PRIMARY SALT
H + T (CF)                         2.81256D 11
T (CFT)                            2.80901D 11
HF (CFF)                           1.48164D 12

Fig. 5G. Output Summary (New Parameters).

---

## Page 70

ERROR - UNRECOGNIZED INPLT
CARD IMAGE IS... 1 2 3 4 5 6 7 8
12345678901234567860123456789012345678901234567890123456789012345678901234567890
ZILCH

Fig. 5H. Response to Unrecognized Command Card.

---

## Page 71

NORMAL STOP - ALL DATA PROCESSED

IHC002I STOP    0

Fig. 5I. Normal Ending Message.

---

## Page 72

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
-

---

## Page 73

APPENDIX

PROGRAM LISTING

---

## Page 74

COMPUTER OPTIONS - AAPE= MAIN,OPTAU=1,LENEN=55,SIZE=0000K,
SOURCE=EDLIC,NUST,ACECK,CAC,NOMAP,NOEDIT,NOIC,NOXREF
ISN 0002  IMPLICIT NONE (A-H, O-Z)
ISN 0003  REAL*8 X,P
ISN 0004  REAL*4 HALL,HU,HUK,HMPRT,HCPA,PHES,PW,HHLK,PFE,CARD
ISN 0005  DIMENSION (HALL), HU(5), HUK(5), HMPRT(5), HCPA(5), PHES(5), PW(5), HHLK(5), PFE(5), CARD(5), X(5), P(5), VALUE(5)
ISN 0006  DIMENSION (C50)
ISN 0007  F04(1)=F04(1)+V1(1), (R(1),V2(1)), (C(1),V2(1)),
1 (K(1),V1(1)), (E(1),V8(1)), (F(1),V5(1)), (H(1),V5(1)),
2 (K(1),V1(2)), (E(1),V1(6)), (R(1),V1(6)), (T(1),V1(7)),
3 (W(1),V1(8)), (M(1),V2(2)), (N(1),V2(2))
ISN 0008  F04(1)=F04(1)+CN(1),CN(2),CN(3),CN(4),CN(5),CN(6),CN(7),CN(8),CSS1, (CN(9),CSR)
1 (CN(5),CSS1), (CN(6),CSS1), (CN(7),CSS1), (CN(8),CSS1), (CN(9),CSR)
COMMON/HLLK/ HLLK(1), HLLK(2), HLLK(3)
ISN 0010  COMMON/HK/ HK(1), HK(2), HK(3)
ISN 0011  COMMON/HK1/ HK1(1), HK1(2), HK1(3)
ISN 0012  COMMON/HK2/ HK2(1), HK2(2), HK2(3)
ISN 0013  COMMON/HK3/ HK3(1), HK3(2), HK3(3)
ISN 0014  COMMON/HK4/ HK4(1), HK4(2), HK4(3)
ISN 0015  COMMON/HK5/ HK5(1), HK5(2), HK5(3)
ISN 0016  COMMON/HK6/ HK6(1), HK6(2), HK6(3)
ISN 0017  COMMON/HK7/ HK7(1), HK7(2), HK7(3)
ISN 0018  COMMON/HK8/ HK8(1), HK8(2), HK8(3)
ISN 0019  COMMON/HK9/ HK9(1), HK9(2), HK9(3)
ISN 0020  COMMON/HK10/ HK10(1), HK10(2), HK10(3)
ISN 0021  COMMON/HK11/ HK11(1), HK11(2), HK11(3)
ISN 0022  COMMON/HK12/ HK12(1), HK12(2), HK12(3)
ISN 0023  COMMON/HK13/ HK13(1), HK13(2), HK13(3)
ISN 0024  COMMON/HK14/ HK14(1), HK14(2), HK14(3)
ISN 0025  COMMON/HK15/ HK15(1), HK15(2), HK15(3)
ISN 0026  COMMON/HK16/ HK16(1), HK16(2), HK16(3)
ISN 0027  COMMON/HK17/ HK17(1), HK17(2), HK17(3)
ISN 0028  COMMON/HK18/ HK18(1), HK18(2), HK18(3)
ISN 0029  COMMON/HK19/ HK19(1), HK19(2), HK19(3)
ISN 0030  COMMON/HK20/ HK20(1), HK20(2), HK20(3)
ISN 0031  COMMON/HK21/ HK21(1), HK21(2), HK21(3)
ISN 0032  COMMON/HK22/ HK22(1), HK22(2), HK22(3)
ISN 0033  COMMON/HK23/ HK23(1), HK23(2), HK23(3)
ISN 0034  COMMON/HK24/ HK24(1), HK24(2), HK24(3)
ISN 0035  COMMON/HK25/ HK25(1), HK25(2), HK25(3)
ISN 0036  COMMON/HK26/ HK26(1), HK26(2), HK26(3)
ISN 0037  COMMON/HK27/ HK27(1), HK27(2), HK27(3)
ISN 0038  COMMON/HK28/ HK28(1), HK28(2), HK28(3)
ISN 0039  COMMON/HK29/ HK29(1), HK29(2), HK29(3)
ISN 0040  COMMON/HK30/ HK30(1), HK30(2), HK30(3)
ISN 0041  COMMON/HK31/ HK31(1), HK31(2), HK31(3)
ISN 0042  COMMON/HK32/ HK32(1), HK32(2), HK32(3)
ISN 0043  COMMON/HK33/ HK33(1), HK33(2), HK33(3)
ISN 0044  COMMON/HK34/ HK34(1), HK34(2), HK34(3)
ISN 0045  COMMON/HK35/ HK35(1), HK35(2), HK35(3)
ISN 0046  COMMON/HK36/ HK36(1), HK36(2), HK36(3)
ISN 0047  COMMON/HK37/ HK37(1), HK37(2), HK37(3)
ISN 0048  COMMON/HK38/ HK38(1), HK38(2), HK38(3)
ISN 0049  COMMON/HK39/ HK39(1), HK39(2), HK39(3)
ISN 0050  COMMON/HK40/ HK40(1), HK40(2), HK40(3)
ISN 0051  COMMON/HK41/ HK41(1), HK41(2), HK41(3)
ISN 0052  COMMON/HK42/ HK42(1), HK42(2), HK42(3)
ISN 0053  COMMON/HK43/ HK43(1), HK43(2), HK43(3)
ISN 0054  COMMON/HK44/ HK44(1), HK44(2), HK44(3)
ISN 0055  COMMON/HK45/ HK45(1), HK45(2), HK45(3)
ISN 0056  COMMON/HK46/ HK46(1), HK46(2), HK46(3)
ISN 0057  COMMON/HK47/ HK47(1), HK47(2), HK47(3)
ISN 0058  COMMON/HK48/ HK48(1), HK48(2), HK48(3)
ISN 0059  COMMON/HK49/ HK49(1), HK49(2), HK49(3)
ISN 0060  COMMON/HK50/ HK50(1), HK50(2), HK50(3)
ISN 0061  COMMON/HK51/ HK51(1), HK51(2), HK51(3)
ISN 0062  COMMON/HK52/ HK52(1), HK52(2), HK52(3)
ISN 0063  COMMON/HK53/ HK53(1), HK53(2), HK53(3)
ISN 0064  COMMON/HK54/ HK54(1), HK54(2), HK54(3)
ISN 0065  COMMON/HK55/ HK55(1), HK55(2), HK55(3)
ISN 0066  COMMON/HK56/ HK56(1), HK56(2), HK56(3)
ISN 0067  COMMON/HK57/ HK57(1), HK57(2), HK57(3)
ISN 0068  COMMON/HK58/ HK58(1), HK58(2), HK58(3)
ISN 0069  COMMON/HK59/ HK59(1), HK59(2), HK59(3)
ISN 0070  COMMON/HK60/ HK60(1), HK60(2), HK60(3)
ISN 0071  COMMON/HK61/ HK61(1), HK61(2), HK61(3)
ISN 0072  COMMON/HK62/ HK62(1), HK62(2), HK62(3)
ISN 0073  COMMON/HK63/ HK63(1), HK63(2), HK63(3)
ISN 0074  COMMON/HK64/ HK64(1), HK64(2), HK64(3)
ISN 0075  COMMON/HK65/ HK65(1), HK65(2), HK65(3)
ISN 0076  COMMON/HK66/ HK66(1), HK66(2), HK66(3)
ISN 0077  COMMON/HK67/ HK67(1), HK67(2), HK67(3)
ISN 0078  COMMON/HK68/ HK68(1), HK68(2), HK68(3)
ISN 0079  COMMON/HK69/ HK69(1), HK69(2), HK69(3)
ISN 0080  COMMON/HK70/ HK70(1), HK70(2), HK70(3)
ISN 0081  COMMON/HK71/ HK71(1), HK71(2), HK71(3)
ISN 0082  COMMON/HK72/ HK72(1), HK72(2), HK72(3)
ISN 0083  COMMON/HK73/ HK73(1), HK73(2), HK73(3)
ISN 0084  COMMON/HK74/ HK74(1), HK74(2), HK74(3)
ISN 0085  COMMON/HK75/ HK75(1), HK75(2), HK75(3)
ISN 0086  COMMON/HK76/ HK76(1), HK76(2), HK76(3)
ISN 0087  COMMON/HK77/ HK77(1), HK77(2), HK77(3)
ISN 0088  COMMON/HK78/ HK78(1), HK78(2), HK78(3)
ISN 0089  COMMON/HK79/ HK79(1), HK79(2), HK79(3)
ISN 0090  COMMON/HK80/ HK80(1), HK80(2), HK80(3)
ISN 0091  COMMON/HK81/ HK81(1), HK81(2), HK81(3)
ISN 0092  COMMON/HK82/ HK82(1), HK82(2), HK82(3)
ISN 0093  COMMON/HK83/ HK83(1), HK83(2), HK83(3)
ISN 0094  COMMON/HK84/ HK84(1), HK84(2), HK84(3)
ISN 0095  COMMON/HK85/ HK85(1), HK85(2), HK85(3)
ISN 0096  COMMON/HK86/ HK86(1), HK86(2), HK86(3)
ISN 0097  COMMON/HK87/ HK87(1), HK87(2), HK87(3)
ISN 0098  COMMON/HK88/ HK88(1), HK88(2), HK88(3)
ISN 0099  COMMON/HK89/ HK89(1), HK89(2), HK89(3)
ISN 0100  COMMON/HK90/ HK90(1), HK90(2), HK90(3)
ISN 0101  COMMON/HK91/ HK91(1), HK91(2), HK91(3)
ISN 0102  COMMON/HK92/ HK92(1), HK92(2), HK92(3)
ISN 0103  COMMON/HK93/ HK93(1), HK93(2), HK93(3)
ISN 0104  COMMON/HK94/ HK94(1), HK94(2), HK94(3)
ISN 0105  COMMON/HK95/ HK95(1), HK95(2), HK95(3)
ISN 0106  COMMON/HK96/ HK96(1), HK96(2), HK96(3)
ISN 0107  COMMON/HK97/ HK97(1), HK97(2), HK97(3)
ISN 0108  COMMON/HK98/ HK98(1), HK98(2), HK98(3)
ISN 0109  COMMON/HK99/ HK99(1), HK99(2), HK99(3)
ISN 0110  COMMON/HK100/ HK100(1), HK100(2), HK100(3)
ISN 0111  COMMON/HK101/ HK101(1), HK101(2), HK101(3)
ISN 0112  COMMON/HK102/ HK102(1), HK102(2), HK102(3)
ISN 0113  COMMON/HK103/ HK103(1), HK103(2), HK103(3)
ISN 0114  COMMON/HK104/ HK104(1), HK104(2), HK104(3)
ISN 0115  COMMON/HK105/ HK105(1), HK105(2), HK105(3)
ISN 0116  COMMON/HK106/ HK106(1), HK106(2), HK106(3)
ISN 0117  COMMON/HK107/ HK107(1), HK107(2), HK107(3)
ISN 0118  COMMON/HK108/ HK108(1), HK108(2), HK108(3)
ISN 0119  COMMON/HK109/ HK109(1), HK109(2), HK109(3)
ISN 0120  COMMON/HK110/ HK110(1), HK110(2), HK110(3)
ISN 0121  COMMON/HK111/ HK111(1), HK111(2), HK111(3)
ISN 0122  COMMON/HK112/ HK112(1), HK112(2), HK112(3)
ISN 0123  COMMON/HK113/ HK113(1), HK113(2), HK113(3)
ISN 0124  COMMON/HK114/ HK114(1), HK114(2), HK114(3)
ISN 0125  COMMON/HK115/ HK115(1), HK115(2), HK115(3)
ISN 0126  COMMON/HK116/ HK116(1), HK116(2), HK116(3)
ISN 0127  COMMON/HK117/ HK117(1), HK117(2), HK117(3)
ISN 0128  COMMON/HK118/ HK118(1), HK118(2), HK118(3)
ISN 0129  COMMON/HK119/ HK119(1), HK119(2), HK119(3)
ISN 0130  COMMON/HK120/ HK120(1), HK120(2), HK120(3)
ISN 0131  COMMON/HK121/ HK121(1), HK121(2), HK121(3)
ISN 0132  COMMON/HK122/ HK122(1), HK122(2), HK122(3)
ISN 0133  COMMON/HK123/ HK123(1), HK123(2), HK123(3)
ISN 0134  COMMON/HK124/ HK124(1), HK124(2), HK124(3)
ISN 0135  COMMON/HK125/ HK125(1), HK125(2), HK125(3)
ISN 0136  COMMON/HK126/ HK126(1), HK126(2), HK126(3)
ISN 0137  COMMON/HK127/ HK127(1), HK127(2), HK127(3)
ISN 0138  COMMON/HK128/ HK128(1), HK128(2), HK128(3)
ISN 0139  COMMON/HK129/ HK129(1), HK129(2), HK129(3)
ISN 0140  COMMON/HK130/ HK130(1), HK130(2), HK130(3)
ISN 0141  COMMON/HK131/ HK131(1), HK131(2), HK131(3)
ISN 0142  COMMON/HK132/ HK132(1), HK132(2), HK132(3)
ISN 0143  COMMON/HK133/ HK133(1), HK133(2), HK133(3)
ISN 0144  COMMON/HK134/ HK134(1), HK134(2), HK134(3)
ISN 0145  COMMON/HK135/ HK135(1), HK135(2), HK135(3)
ISN 0146  COMMON/HK136/ HK136(1), HK136(2), HK136(3)
ISN 0147  COMMON/HK137/ HK137(1), HK137(2), HK137(3)
ISN 0148  COMMON/HK138/ HK138(1), HK138(2), HK138(3)
ISN 0149  COMMON/HK139/ HK139(1), HK139(2), HK139(3)
ISN 0150  COMMON/HK140/ HK140(1), HK140(2), HK140(3)
ISN 0151  COMMON/HK141/ HK141(1), HK141(2), HK141(3)
ISN 0152  COMMON/HK142/ HK142(1), HK142(2), HK142(3)
ISN 0153  COMMON/HK143/ HK143(1), HK143(2), HK143(3)
ISN 0154  COMMON/HK144/ HK144(1), HK144(2), HK144(3)
ISN 0155  COMMON/HK145/ HK145(1), HK145(2), HK145(3)
ISN 0156  COMMON/HK146/ HK146(1), HK146(2), HK146(3)
ISN 0157  COMMON/HK147/ HK147(1), HK147(2), HK147(3)
ISN 0158  COMMON/HK148/ HK148(1), HK148(2), HK148(3)
ISN 0159  COMMON/HK149/ HK149(1), HK149(2), HK149(3)
ISN 0160  COMMON/HK150/ HK150(1), HK150(2), HK150(3)
ISN 0161  COMMON/HK151/ HK151(1), HK151(2), HK151(3)
ISN 0162  COMMON/HK152/ HK152(1), HK152(2), HK152(3)
ISN 0163  COMMON/HK153/ HK153(1), HK153(2), HK153(3)
ISN 0164  COMMON/HK154/ HK154(1), HK154(2), HK154(3)
ISN 0165  COMMON/HK155/ HK155(1), HK155(2), HK155(3)
ISN 0166  COMMON/HK156/ HK156(1), HK156(2), HK156(3)
ISN 0167  COMMON/HK157/ HK157(1), HK157(2), HK157(3)
ISN 0168  COMMON/HK158/ HK158(1), HK158(2), HK158(3)
ISN 0169  COMMON/HK159/ HK159(1), HK159(2), HK159(3)
ISN 0170  COMMON/HK160/ HK160(1), HK160(2), HK160(3)
ISN 0171  COMMON/HK161/ HK161(1), HK161(2), HK161(3)
ISN 0172  COMMON/HK162/ HK162(1), HK162(2), HK162(3)
ISN 0173  COMMON/HK163/ HK163(1), HK163(2), HK163(3)
ISN 0174  COMMON/HK164/ HK164(1), HK164(2), HK164(3)
ISN 0175  COMMON/HK165/ HK165(1), HK165(2), HK165(3)
ISN 0176  COMMON/HK166/ HK166(1), HK166(2), HK166(3)
ISN 0177  COMMON/HK167/ HK167(1), HK167(2), HK167(3)
ISN 0178  COMMON/HK168/ HK168(1), HK168(2), HK168(3)
ISN 0179  COMMON/HK169/ HK169(1), HK169(2), HK169(3)
ISN 0180  COMMON/HK170/ HK170(1), HK170(2), HK170(3)
ISN 0181  COMMON/HK171/ HK171(1), HK171(2), HK171(3)
ISN 0182  COMMON/HK172/ HK172(1), HK172(2), HK172(3)
ISN 0183  COMMON/HK173/ HK173(1), HK173(2), HK173(3)
ISN 0184  COMMON/HK174/ HK174(1), HK174(2), HK174(3)
ISN 0185  COMMON/HK175/ HK175(1), HK175(2), HK175(3)
ISN 0186  COMMON/HK176/ HK176(1), HK176(2), HK176(3)
ISN 0187  COMMON/HK177/ HK177(1), HK177(2), HK177(3)
ISN 0188  COMMON/HK178/ HK178(1), HK178(2), HK178(3)
ISN 0189  COMMON/HK179/ HK179(1), HK179(2), HK179(3)
ISN 0190  COMMON/HK180/ HK180(1), HK180(2), HK180(3)
ISN 0191  COMMON/HK181/ HK181(1), HK181(2), HK181(3)
ISN 0192  COMMON/HK182/ HK182(1), HK182(2), HK182(3)
ISN 0193  COMMON/HK183/ HK183(1), HK183(2), HK183(3)
ISN 0194  COMMON/HK184/ HK184(1), HK184(2), HK184(3)
ISN 0195  COMMON/HK185/ HK185(1), HK185(2), HK185(3)
ISN 0196  COMMON/HK186/ HK186(1), HK186(2), HK186(3)
ISN 0197  COMMON/HK187/ HK187(1), HK187(2), HK187(3)
ISN 0198  COMMON/HK188/ HK188(1), HK188(2), HK188(3)
ISN 0199  COMMON/HK189/ HK189(1), HK189(2), HK189(3)
ISN 0200  COMMON/HK190/ HK190(1), HK190(2), HK190(3)
ISN 0201  COMMON/HK191/ HK191(1), HK191(2), HK191(3)
ISN 0202  COMMON/HK192/ HK192(1), HK192(2), HK192(3)
ISN 0203  COMMON/HK193/ HK193(1), HK193(2), HK193(3)
ISN 0204  COMMON/HK194/ HK194(1), HK194(2), HK194(3)
ISN 0205  COMMON/HK195/ HK195(1), HK195(2), HK195(3)
ISN 0206  COMMON/HK196/ HK196(1), HK196(2), HK196(3)
ISN 0207  COMMON/HK197/ HK197(1), HK197(2), HK197(3)
ISN 0208  COMMON/HK198/ HK198(1), HK198(2), HK198(3)
ISN 0209  COMMON/HK199/ HK199(1), HK199(2), HK199(3)
ISN 0210  COMMON/HK200/ HK200(1), HK200(2), HK200(3)
ISN 0211  COMMON/HK201/ HK201(1), HK201(2), HK201(3)
ISN 0212  COMMON/HK202/ HK202(1), HK202(2), HK202(3)
ISN 0213  COMMON/HK203/ HK203(1), HK203(2), HK203(3)
ISN 0214  COMMON/HK204/ HK204(1), HK204(2), HK204(3)
ISN 0215  COMMON/HK205/ HK205(1), HK205(2), HK205(3)
ISN 0216  COMMON/HK206/ HK206(1), HK206(2), HK206(3)
ISN 0217  COMMON/HK207/ HK207(1), HK207(2), HK207(3)
ISN 0218  COMMON/HK208/ HK208(1), HK208(2), HK208(3)
ISN 0219  COMMON/HK209/ HK209(1), HK209(2), HK209(3)
ISN 0220  COMMON/HK210/ HK210(1), HK210(2), HK210(3)
ISN 0221  COMMON/HK211/ HK211(1), HK211(2), HK211(3)
ISN 0222  COMMON/HK212/ HK212(1), HK212(2), HK212(3)
ISN 0223  COMMON/HK213/ HK213(1), HK213(2), HK213(3)
ISN 0224  COMMON/HK214/ HK214(1), HK214(2), HK214(3)
ISN 0225  COMMON/HK215/ HK215(1), HK215(2), HK215(3)
ISN 0226  COMMON/HK216/ HK216(1), HK216(2), HK216(3)
ISN 0227  COMMON/HK217/ HK217(1), HK217(2), HK217(3)
ISN 0228  COMMON/HK218/ HK218(1), HK218(2), HK218(3)
ISN 0229  COMMON/HK219/ HK219(1), HK219(2), HK219(3)
ISN 0230  COMMON/HK220/ HK220(1), HK220(2), HK220(3)
ISN 0231  COMMON/HK221/ HK221(1), HK221(2), HK221(3)
ISN 0232  COMMON/HK222/ HK222(1), HK222(2), HK222(3)
ISN 0233  COMMON/HK223/ HK223(1), HK223(2), HK223(3)
ISN 0234  COMMON/HK224/ HK224(1), HK224(2), HK224(3)
ISN 0235  COMMON/HK225/ HK225(1), HK225(2), HK225(3)
ISN

---

## Page 75

ISN 0076
    GC TC 125
    C
    C CHECK FOR RESET - PUT REFERENCE VALUES BACK INTO V
    C
    ISN 0077    135 IF(CARD(11).NE.WHES) GO TO 15C
    ISN 0079    135 IF(CARD(13).NE.WHBLK) GO TO 137
    ISN 0081    136 CALL SETSPEC(WHBLK)
    ISN 0082    GO TO 100
    C
    C NAME NOT BLANK - TEST AGAINST NP ARRAY
    C
    ISN 0083    137 CALL MATCH(CARD(3),NN,NNVAR,NN)
    ISN 0084    IF(NAE,NE,0) GO TO 136
    C
    C NO MATCH FOUND IN NN - TRY NNCN
    C
    ISN 0086    CALL MATCH(CARD(3),NNCN,NNCN,AC)
    ISN 0087    IF(NAE,NE,0) GO TO 136
    ISN 0089    WRITE(KOUT,51)
    ISN 0090    5 FORMAT(1X,'ERROR IN RESET SPECIFICATIONS!')
    ISN 0091    GC TC 126
    C
    C CHECK FOR PRINT
    ISN 0092    150 IF(CARD(11).NE.WPRIT) GO TO 155
    ISN 0094    151 IF(CARD(13).NE.WHBLK) GO TO 152
    ISN 0096    151 CALL SETSPEC(WHBLK)
    ISN 0097    GO TO 100
    C
    C NAME NOT BLANK - TEST AGAINST NP ARRAY
    ISN 0098    152 CALL MATCH(CARD(3),NN,NNVAR,NN)
    ISN 0099    IF(NAE,NE,0) GO TO 191
    C
    C AC MATCH FOUND IN NN - TRY NNCN
    C
    ISN 0101    CALL MATCH(CARD(3),NNCN,NNCN,AC)
    ISN 0102    IF(NAE,NE,0) GO TO 191
    ISN 0104    WRITE(KOUT,18)
    ISN 0105    8 FORMAT(1X,'ERROR IN PRINT SPECIFICATIONS!')
    ISN 0106    GO TC 106
    ISN 0107    155 IF(CARD(13).NE.WHNN) GO TO 160
    ISN 0109    WRITE(KOUT,6)
    ISN 0110    6 FORMAT(1X,'ERROR - UNRECOGNIZED INPLT')
    ISN 0111    GO TC 106
    ISN 0112    160 I=1
    ISN 0113    NRC=0
    ISN 0114    CC2=0.00
    ISN 0115
    C
    C CHECK FOR FAILURE TO SET CC AND CCF
    C
    ISN 0116    IF(CC1.LE.0.001) CC1=0.111
    ISN 0118    IF(CCF1.LE.0.001) CCF1=1.010
    C
    C PRINT WORKING AWAY V ON LINE PRINTER
    C
    ISN 0120    K54=K54LT
    ISN 0121    KOUT=177
    ISN 0122    CALL NFPG
    ISN 0123    CALL (CC1=BLK)
    ISN 0124    CALL NFPG
    ISN 0125    GO TC 200
    C
    C GET C(18), CCF, Q(18) AND C(19)
    C
    ISN 0127    200 C(18)=0.00
    ISN 0128    CCF=0.00
    ISN 0129    Q(18)=0.00
    ISN 0130    CALL NFPG
    ISN 0131    CALL NFPG
    ISN 0132    IF(R15).EQ.0.000) GO TO 205
    ISN 0134    F=1.00/100.00
    ISN 0135    N=100.00/F
    ISN 0136    FEP=F*HAF
    ISN 0137    B=HAF*(1.00)
    ISN 0138    R18=R18/FEP*(HAF*H18)**2*F*F18
    ISN 0139    ALFA=A(5)/F18
    ISN 0140    C(18)=F18*F18*ALFA*5.00+DESC(1,00)*SCAT(1,00*4.00*ALFA/8E01)
    ISN 0141    Q(18)=F18*F18*ALFA*5.00+DESC(1,00)*SCAT(1,00*4.00*ALFA/8E01)
    ISN 0142    CCF=F(5)*A(5)/FEP
    ISN 0143    Q(18)=CCF*F18
    ISN 0144
    C
    C CONTINUE
    C
    C REGIA CALCULATION OF QUANTITIES DEPENDENT ON CC
    C
    C GET C(10), C(11), Q(10), C(11)
    C
    ISN 0145    300 ACC=NC46
    ISN 0146    IF(ACC.LE.501) GO TO 301
    ISN 0148    WRITE(KOUT,35) HBLK

---

## Page 76

TSN 0149  35 FORMAT(' FAILURE IN SOLUTION FOR C(','A1) ')
TSN 0150  GC TO 160
TSN 0151  301 305 1=1,11
TSN 0152  302  R1=1.0*(T(11)/T(11))**2
TSN 0153  CML CML(CCC,ALFA,C(11))
TSN 0154  G(11)=P(11)*A(1)*DSORT(K(11)*C(11))/T(11)
TSN 0155  305 CONTINUE
C
C     GET C(16), C(16) - EOS. 174,8
C
TSN 0156  B=1.0*P(13)*K(13)
TSN 0157  ALFA=X(16)*(PM/H(16))**2
TSN 0158  CALL CML(CCC,ALFA,C(16))
TSN 0159  G(16)=B*ALFA*DSORT(K(16)*C(16))
C
C     GET C(17) - EOS. 18
C
TSN 0160  G(17)=F(13)*E(13)*CC
C
C     GET C(13), C(13), C(14), C(15), Q(15)
C     EOS. 14,15, 22A, 15A,B, 23A, 16A,B, 24A
C
TSN 0161  100 IF(G(13).EQ.0) GO TO 100
TSN 0162  CALL CML(CCC,CSS,P(13),T(13),P(13),P(21),K(13),K(21),CTCL,
     1 1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000

---

## Page 77

ISN 0217      KTRY=2
ISN 0218      NCC=0
ISN 0219      WRITE(UNIT,551)HMLA
ISN 0220      50  P=1.0;C11=1.0;C12=1.0;C21=1.0;C22=1.0;RF1=1.0;RF2=1.0
C
C  BEGIN CALCULATION OF QUANTITIES DEPENDENT ON CF
C
C  GET C11, C12, C13, G11, G12, G13
C  FOS, 14,8, 24,8, 34,8
ISN 0221      501  DC 505 1,1,3
ISN 0222      ALF=K1*F(1)/(1+F(1)*F(1))*#2
ISN 0223      CALL COUC12(ALF,ALFA,C11)
ISN 0224      CALL COUC12(1.0/ALFA,C12)
ISN 0225      505  CONTINUE
C
C  GET C13, C13) -  EUS. 59,8
ISN 0276      RF1=F(1)*#1
ISN 0277      RF2=F(1)*#1/(#5)*#2
ISN 0278      CALL COUC12(1.0/ALFA,C13)
ISN 0279      D15=#8*#4(5)*DSQRT(K15)*C(51)
C
C  GET G16 - EUS. 6
ISN 0230      D16=F(1)*#1*#1*CF
C
C  GET CFF - EUS. 10
ISN 0231      CFF=#4*DSQRT(K51)*CF1/K(7)
C
C  GET C71, C71) -  EUS. 74,8
ISN 0232      RF1=F(1)*#2
ISN 0233      RF2=F(1)*#2/(#7)*#2
ISN 0234      CALL COUC12(1.0/ALFA,C71)
ISN 0235      D17=#8*#4(7)*DSQRT(K17)*C(71)
C
C  EFT C18) -  EUS. 8
ISN 0236      Q14=F(2)*#1*CF*CF
C
C  CALCULATE RF FOR EUS. 9
ISN 0237      RSUM=R(1)*#1*#2
ISN 0238      RF3=F(1)*#1*#3*#4*#1*#5*#6*#7*#8*#9*#10*#11*#12*#13*#14*#15*#16*#17*#18*#19*#20*#21*#22*#23*#24*#25*#26*#27*#28*#29*#30*#31*#32*#33*#34*#35*#36*#37*#38*#39*#40*#41*#42*#43*#44*#45*#46*#47*#48*#49*#50*#51*#52*#53*#54*#55*#56*#57*#58*#59*#60*#61*#62*#63*#64*#65*#66*#67*#68*#69*#70*#71*#72*#73*#74*#75*#76*#77*#78*#79*#80*#81*#82*#83*#84*#85*#86*#87*#88*#89*#90*#91*#92*#93*#94*#95*#96*#97*#98*#99*#100*#101*#102*#103*#104*#105*#106*#107*#108*#109*#110*#111*#112*#113*#114*#115*#116*#117*#118*#119*#120*#121*#122*#123*#124*#125*#126*#127*#128*#129*#130*#131*#132*#133*#134*#135*#136*#137*#138*#139*#140*#141*#142*#143*#144*#145*#146*#147*#148*#149*#150*#151*#152*#153*#154*#155*#156*#157*#158*#159*#160*#161*#162*#163*#164*#165*#166*#167*#168*#169*#170*#171*#172*#173*#174*#175*#176*#177*#178*#179*#180*#181*#182*#183*#184*#185*#186*#187*#188*#189*#190*#191*#192*#193*#194*#195*#196*#197*#198*#199*#200*#201*#202*#203*#204*#205*#206*#207*#208*#209*#210*#211*#212*#213*#214*#215*#216*#217*#218*#219*#220*#221*#222*#223*#224*#225*#226*#227*#228*#229*#230*#231*#232*#233*#234*#235*#236*#237*#238*#239*#240*#241*#242*#243*#244*#245*#246*#247*#248*#249*#250*#251*#252*#253*#254*#255*#256*#257*#258*#259*#260*#261*#262*#263*#264*#265*#266*#267*#268*#269*#270*#271*#272*#273*#274*#275*#276*#277*#278*#279*#280*#281*#282*#283*#284*#285*#286*#287*#288*#289*#290*#291*#292*#293*#294*#295*#296*#297*#298*#299*#300*#301*#302*#303*#304*#305*#306*#307*#308*#309*#310*#311*#312*#313*#314*#315*#316*#317*#318*#319*#320*#321*#322*#323*#324*#325*#326*#327*#328*#329*#330*#331*#332*#333*#334*#335*#336*#337*#338*#339*#340*#341*#342*#343*#344*#345*#346*#347*#348*#349*#350*#351*#352*#353*#354*#355*#356*#357*#358*#359*#360*#361*#362*#363*#364*#365*#366*#367*#368*#369*#370*#371*#372*#373*#374*#375*#376*#377*#378*#379*#380*#381*#382*#383*#384*#385*#386*#387*#388*#389*#390*#391*#392*#393*#394*#395*#396*#397*#398*#399*#400*#401*#402*#403*#404*#405*#406*#407*#408*#409*#410*#411*#412*#413*#414*#415*#416*#417*#418*#419*#420*#421*#422*#423*#424*#425*#426*#427*#428*#429*#430*#431*#432*#433*#434*#435*#436*#437*#438*#439*#440*#441*#442*#443*#444*#445*#446*#447*#448*#449*#450*#451*#452*#453*#454*#455*#456*#457*#458*#459*#460*#461*#462*#463*#464*#465*#466*#467*#468*#469*#470*#471*#472*#473*#474*#475*#476*#477*#478*#479*#480*#481*#482*#483*#484*#485*#486*#487*#488*#489*#490*#491*#492*#493*#494*#495*#496*#497*#498*#499*#500*#501*#502*#503*#504*#505*#506*#507*#508*#509*#510*#511*#512*#513*#514*#515*#516*#517*#518*#519*#520*#521*#522*#523*#524*#525*#526*#527*#528*#529*#530*#531*#532*#533*#534*#535*#536*#537*#538*#539*#540*#541*#542*#543*#544*#545*#546*#547*#548*#549*#550*#551*#552*#553*#554*#555*#556*#557*#558*#559*#560*#561*#562*#563*#564*#565*#566*#567*#568*#569*#570*#571*#572*#573*#574*#575*#576*#577*#578*#579*#580*#581*#582*#583*#584*#585*#586*#587*#588*#589*#590*#591*#592*#593*#594*#595*#596*#597*#598*#599*#600*#601*#602*#603*#604*#605*#606*#607*#608*#609*#610*#611*#612*#613*#614*#615*#616*#617*#618*#619*#620*#621*#622*#623*#624*#625*#626*#627*#628*#629*#630*#631*#632*#633*#634*#635*#636*#637*#638*#639*#640*#641*#642*#643*#644*#645*#646*#647*#648*#649*#650*#651*#652*#653*#654*#655*#656*#657*#658*#659*#660*#661*#662*#663*#664*#665*#666*#667*#668*#669*#670*#671*#672*#673*#674*#675*#676*#677*#678*#679*#680*#681*#682*#683*#684*#685*#686*#687*#688*#689*#690*#691*#692*#693*#694*#695*#696*#697*#698*#699*#700*#701*#702*#703*#704*#705*#706*#707*#708*#709*#710*#711*#712*#713*#714*#715*#716*#717*#718*#719*#720*#721*#722*#723*#724*#725*#726*#727*#728*#729*#730*#731*#732*#733*#734*#735*#736*#737*#738*#739*#740*#741*#742*#743*#744*#745*#746*#747*#748*#749*#750*#751*#752*#753*#754*#755*#756*#757*#758*#759*#760*#761*#762*#763*#764*#765*#766*#767*#768*#769*#770*#771*#772*#773*#774*#775*#776*#777*#778*#779*#780*#781*#782*#783*#784*#785*#786*#787*#788*#789*#790*#791*#792*#793*#794*#795*#796*#797*#798*#799*#800*#801*#802*#803*#804*#805*#806*#807*#808*#809*#810*#811*#812*#813*#814*#815*#816*#817*#818*#819*#820*#821*#822*#823*#824*#825*#826*#827*#828*#829*#830*#831*#832*#833*#834*#835*#836*#837*#838*#839*#840*#841*#842*#843*#844*#845*#846*#847*#848*#849*#850*#851*#852*#853*#854*#855*#856*#857*#858*#859*#860*#861*#862*#863*#864*#865*#866*#867*#868*#869*#870*#871*#872*#873*#874*#875*#876*#877*#878*#879*#880*#881*#882*#883*#884*#885*#886*#887*#888*#889*#890*#891*#892*#893*#894*#895*#896*#897*#898*#899*#900*#901*#902*#903*#904*#905*#906*#907*#908*#909*#910*#911*#912*#913*#914*#915*#916*#917*#918*#919*#920*#921*#922*#923*#924*#925*#926*#927*#928*#929*#930*#931*#932*#933*#934*#935*#936*#937*#938*#939*#940*#941*#942*#943*#944*#945*#946*#947*#948*#949*#950*#951*#952*#953*#954*#955*#956*#957*#958*#959*#960*#961*#962*#963*#964*#965*#966*#967*#968*#969*#970*#971*#972*#973*#974*#975*#976*#977*#978*#979*#980*#981*#982*#983*#984*#985*#986*#987*#988*#989*#990*#991*#992*#993*#994*#995*#996*#997*#998*#999*#1000*#1001*#1002*#1003*#1004*#1005*#1006*#1007*#1008*#1009*#1010*#1011*#1012*#1013*#1014*#1015*#1016*#1017*#1018*#1019*#1020*#1021*#1022*#1023*#1024*#1025*#1026*#1027*#1028*#1029*#1030*#1031*#1032*#1033*#1034*#1035*#1036*#1037*#1038*#1039*#1040*#1041*#1042*#1043*#1044*#1045*#1046*#1047*#1048*#1049*#1050*#1051*#1052*#1053*#1054*#1055*#1056*#1057*#1058*#1059*#1060*#1061*#1062*#1063*#1064*#1065*#1066*#1067*#1068*#1069*#1070*#1071*#1072*#1073*#1074*#1075*#1076*#1077*#1078*#1079*#1080*#1081*#1082*#1083*#1084*#1085*#1086*#1087*#1088*#1089*#1090*#1091*#1092*#1093*#1094*#1095*#1096*#1097*#1098*#1099*#1100*#1101*#1102*#1103*#1104*#1105*#1106*#1107*#1108*#1109*#1110*#1111*#1112*#1113*#1114*#1115*#1116*#1117*#1118*#1119*#1120*#1121*#1122*#1123*#1124*#1125*#1126*#1127*#1128*#1129*#1130*#1131*#1132*#1133*#1134*#1135*#1136*#1137*#1138*#1139*#1140*#1141*#1142*#1143*#1144*#1145*#1146*#1147*#1148*#1149*#1150*#1151*#1152*#1153*#1154*#1155*#1156*#1157*#1158*#1159*#1160*#1161*#1162*#1163*#1164*#1165*#1166*#1167*#1168*#1169*#1170*#1171*#1172*#1173*#1174*#1175*#1176*#1177*#1178*#1179*#1180*#1181*#1182*#1183*#1184*#1185*#1186*#1187*#1188*#1189*#1190*#1191*#1192*#1193*#1194*#1195*#1196*#1197*#1198*#1199*#1200*#1201*#1202*#1203*#1204*#1205*#1206*#1207*#1208*#1209*#1210*#1211*#1212*#1213*#1214*#1215*#1216*#1217*#1218*#1219*#1220*#1221*#1222*#1223*#1224*#1225*#1226*#1227*#1228*#1229*#1230*#1231*#1232*#1233*#1234*#1235*#1236*#1237*#1238*#1239*#1240*#1241*#1242*#1243*#1244*#1245*#1246*#1247*#1248*#1249*#1250*#1251*#1252*#1253*#1254*#1255*#1256*#1257*#1258*#1259*#1260*#1261*#1262*#1263*#1264*#1265*#1266*#1267*#1268*#1269*#1270*#1271*#1272*#1273*#1274*#1275*#1276*#1277*#1278*#1279*#1280*#1281*#1282*#1283*#1284*#1285*#1286*#1287*#1288*#1289*#1290*#1291*#1292*#1293*#1294*#1295*#1296*#1297*#1298*#1299*#1300*#1301*#1302*#1303*#1304*#1305*#1306*#1307*#1308*#1309*#1310*#1311*#1312*#1313*#1314*#1315*#1316*#1317*#1318*#1319*#1320*#1321*#1322*#1323*#1324*#1325*#1326*#1327*#1328*#1329*#1330*#1331*#1332*#1333*#1334*#1335*#1336*#1337*#1338*#1339*#1340*#1341*#1342*#1343*#1344*#1345*#1346*#1347*#1348*#1349*#1350*#1351*#1352*#1353*#1354*#1355*#1356*#1357*#1358*#1359*#1360*#1361*#1362*#1363*#1364*#1365*#1366*#1367*#1368*#1369*#1370*#1371*#1372*#1373*#1374*#1375*#1376*#1377*#1378*#1379*#1380*#1381*#1382*#1383*#1384*#1385*#1386*#1387*#1388*#1389*#1390*#1391*#1392*#1393*#1394*#1395*#1396*#1397*#1398*#1399*#1400*#1401*#1402*#1403*#1404*#1405*#1406*#1407*#1408*#1409*#1410*#1411*#1412*#1413*#1414*#1415*#1416*#1417*#1418*#1419*#1420*#1421*#1422*#1423*#1424*#1425*#1426*#1427*#1428*#1429*#1430*#1431*#1432*#1

---

## Page 78

1SN 0267      KTRY=4
1SN 0268      IF(KTRY.EQ.23) GO TO 537
1SN 0270      GC=CC
1SN 0271      GC=GC1
1SN 0272      537 CCT=CC1
1SN 0273      GC=GC2
1SN 0274      540 IF(KTRY.EQ.31) GO TO 535
1SN 0275      IF(KTRY.EQ.41) GO TO 555
C
C      KTRY=4 MEANS INVERSE LINEAR INTERPOLATION HAS BEEN
C      COMPLETED AND RFC1CC1 CALCULATED
C
1SN 0276      WRITE(KNLT,652) NCC,CC1,CC2,RF1,CC2
1SN 0279      52 FORMAT(IX,13,1P2E14.5,2X,1X,2E14.5)
1SN 0280      542 RF1=RF1
C
C      INVERSE QUADRATIC INTERPOLATION
C
1SN 0281      D1=R1+R1T
1SN 0282      D2=R2+R2T
1SN 0283      D3=D2-D1
1SN 0284      CC2=CC2+D3*RF2/(10*D2)-CC1*RF1*RF2/(C1*G3)+CC2*RF1*RF1/(C2*D3)
1SN 0285      IF(CC2.LT.CC1) GO TO 549
1SN 0287      IF(CC2.GT.CC2) GO TO 549
1SN 0289      KTRY=5
1SN 0290      IF(KTRY.EQ.21) GO TO 546
1SN 0292      CC=CCX
1SN 0293      GC=GC1
1SN 0294      GC=GC2
1SN 0295      GO TO 705
1SN 0296      546 IF(RF1.LT.0.0) GO TO 550
1SN 0298      RF2=RF2T
1SN 0299      RF2=RF2T
1SN 0300      GO TO 930
1SN 0301      550 CCT=CC1
1SN 0302      RF1=RF1T
1SN 0303      GC=GC1
C
C      KTRY=5 MEANS INVERSE QUADRATIC INTERPOLATION HAS BEEN
C      COMPLETED AND RFC1CC1 CALCULATED
C
1SN 0304      555 IF(KTRY.EQ.51) GO TO 585
1SN 0306      556 RF1=RF1
1SN 0307      WRITE(KNLT,651) CC1,RF1
1SN 0308      53 FORMAT(132X,1P2E14.5)
C
C      TEST RF1 AND RF1 TO SEE WHAT NEW LIMITS ARE
1SN 0309      IF(RF1.GT.1.0) GO TO 570
1SN 0311      IF(RF1.LT.0.0) GO TO 569
1SN 0315      IF(RF1.GT.1.0) GO TO 569
1SN 0316      RF1=RF1T
1SN 0317      GC=GC1
1SN 0318      RF2=RF2T
1SN 0319      RF2=RF2T
1SN 0320      GC=GC2
1SN 0321      IF(RF1.LT.0.0) GO TO 569
1SN 0323      IF(RF1.GT.1.0) GO TO 569
1SN 0325      RF2=RF2T
1SN 0326      RF2=RF2T
1SN 0327      GO TO 510
1SN 0328      580 CC1=CC1
1SN 0329      RF1=RF1T
1SN 0330      GO TO 575
1SN 0331      585 WRITE(KNLT,561) KTRY
1SN 0332      54 FORMAT(' KTRY =',1I4,'/ ERROR')
1SN 0333      GC=GC1
C
C      CALCULATION OF TRITIUM DISTRIBUTION - CCT SET BY
C      CHANGE INSTRUCTION
C
1SN 0334      700 KTRY=1
1SN 0335      1SW=2
1SN 0336      NCC=0
C
C      GET C(4C) AND U(4J) - Eqs. 34 AND 35
1SN 0337      705 NCC=NCC+1
1SN 0338      IF(NCC.LE.50) GO TO 706
1SN 0340      WRITE(KNLT,355) HTEE
1SN 0341      GC=GC1
1SN 0342      706 RATIO=CCT/CC
1SN 0343      CC(CC)=RATIO*U(4J)
1SN 0344      CC(CC)=CC(CC)+CC(CC)
1SN 0345      DSUM=DSUM+CC(CC)
C
C      GET C(43),C(44),C(45),U(43),U(44),U(45) - Eqs. 37A,B, 38A,B, 39A,B
1SN 0346      DC 710 I=43,44,45
1SN 0347      J=1-30
1SN 0348      IF(CC(CC).NE.0.0) U(CC(CC),J)=U(CC(CC),J)/RATIO
1SN 0349      HTCCP=HTCCP+U(CC(CC),J)/RATIO

---

## Page 79

TSN 0350
TSN 0351
TSN 0352
TSN 0353
TSN 0354
TSN 0355
TSN 0356
TSN 0357
TSN 0358
TSN 0359
TSN 0360
TSN 0361
TSN 0362
TSN 0363
TSN 0364
TSN 0365
TSN 0366
TSN 0367
TSN 0368
TSN 0370
TSN 0371
TSN 0372
TSN 0373
TSN 0375
TSN 0376
TSN 0377
TSN 0378
TSN 0379
TSN 0380
TSN 0381
TSN 0382
TSN 0383
TSN 0384
TSN 0385
TSN 0386
TSN 0387
TSN 0388
TSN 0389
TSN 0390
TSN 0391
TSN 0392
TSN 0393
TSN 0394
TSN 0395
TSN 0396
TSN 0397
TSN 0398
TSN 0399
TSN 0400
TSN 0401
TSN 0402
TSN 0403
TSN 0404
TSN 0405
TSN 0406
TSN 0407
TSN 0408
TSN 0409
TSN 0410
TSN 0411
TSN 0412
TSN 0413
TSN 0414
TSN 0415
TSN 0416
TSN 0417
TSN 0418
TSN 0419
TSN 0420
TSN 0421
TSN 0422
TSN 0423
TSN 0424
TSN 0425
TSN 0426
TSN 0427
TSN 0428
TSN 0429
TSN 0430
TSN 0431
TSN 0432
TSN 0433
TSN 0434
TSN 0435
TSN 0436
TSN 0437
TSN 0438
TSN 0439
TSN 0440
TSN 0441
TSN 0442
TSN 0443
TSN 0444
TSN 0445
TSN 0446
TSN 0447
TSN 0448
TSN 0449
TSN 0450
TSN 0451
TSN 0452
TSN 0453
TSN 0454
TSN 0455
TSN 0456
TSN 0457
TSN 0458
TSN 0459
TSN 0460
TSN 0461
TSN 0462
TSN 0463
TSN 0464
TSN 0465
TSN 0466
TSN 0467
TSN 0468
TSN 0469
TSN 0470
TSN 0471
TSN 0472
TSN 0473
TSN 0474
TSN 0475
TSN 0476
TSN 0477
TSN 0478
TSN 0479
TSN 0480
TSN 0481
TSN 0482
TSN 0483
TSN 0484
TSN 0485
TSN 0486
TSN 0487
TSN 0488
TSN 0489
TSN 0490
TSN 0491
TSN 0492
TSN 0493
TSN 0494
TSN 0495
TSN 0496
TSN 0497
TSN 0498
TSN 0499
TSN 0500
TSN 0501
TSN 0502
TSN 0503
TSN 0504
TSN 0505
TSN 0506
TSN 0507
TSN 0508
TSN 0509
TSN 0510
TSN 0511
TSN 0512
TSN 0513
TSN 0514
TSN 0515
TSN 0516
TSN 0517
TSN 0518
TSN 0519
TSN 0520
TSN 0521
TSN 0522
TSN 0523
TSN 0524
TSN 0525
TSN 0526
TSN 0527
TSN 0528
TSN 0529
TSN 0530
TSN 0531
TSN 0532
TSN 0533
TSN 0534
TSN 0535
TSN 0536
TSN 0537
TSN 0538
TSN 0539
TSN 0540
TSN 0541
TSN 0542
TSN 0543
TSN 0544
TSN 0545
TSN 0546
TSN 0547
TSN 0548
TSN 0549
TSN 0550
TSN 0551
TSN 0552
TSN 0553
TSN 0554
TSN 0555
TSN 0556
TSN 0557
TSN 0558
TSN 0559
TSN 0560
TSN 0561
TSN 0562
TSN 0563
TSN 0564
TSN 0565
TSN 0566
TSN 0567
TSN 0568
TSN 0569
TSN 0570
TSN 0571
TSN 0572
TSN 0573
TSN 0574
TSN 0575
TSN 0576
TSN 0577
TSN 0578
TSN 0579
TSN 0580
TSN 0581
TSN 0582
TSN 0583
TSN 0584
TSN 0585
TSN 0586
TSN 0587
TSN 0588
TSN 0589
TSN 0590
TSN 0591
TSN 0592
TSN 0593
TSN 0594
TSN 0595
TSN 0596
TSN 0597
TSN 0598
TSN 0599
TSN 0600
TSN 0601
TSN 0602
TSN 0603
TSN 0604
TSN 0605
TSN 0606
TSN 0607
TSN 0608
TSN 0609
TSN 0610
TSN 0611
TSN 0612
TSN 0613
TSN 0614
TSN 0615
TSN 0616
TSN 0617
TSN 0618
TSN 0619
TSN 0620
TSN 0621
TSN 0622
TSN 0623
TSN 0624
TSN 0625
TSN 0626
TSN 0627
TSN 0628
TSN 0629
TSN 0630
TSN 0631
TSN 0632
TSN 0633
TSN 0634
TSN 0635
TSN 0636
TSN 0637
TSN 0638
TSN 0639
TSN 0640
TSN 0641
TSN 0642
TSN 0643
TSN 0644
TSN 0645
TSN 0646
TSN 0647
TSN 0648
TSN 0649
TSN 0650
TSN 0651
TSN 0652
TSN 0653
TSN 0654
TSN 0655
TSN 0656
TSN 0657
TSN 0658
TSN 0659
TSN 0660
TSN 0661
TSN 0662
TSN 0663
TSN 0664
TSN 0665
TSN 0666
TSN 0667
TSN 0668
TSN 0669
TSN 0670
TSN 0671
TSN 0672
TSN 0673
TSN 0674
TSN 0675
TSN 0676
TSN 0677
TSN 0678
TSN 0679
TSN 0680
TSN 0681
TSN 0682
TSN 0683
TSN 0684
TSN 0685
TSN 0686
TSN 0687
TSN 0688
TSN 0689
TSN 0690
TSN 0691
TSN 0692
TSN 0693
TSN 0694
TSN 0695
TSN 0696
TSN 0697
TSN 0698
TSN 0699
TSN 0700
TSN 0701
TSN 0702
TSN 0703
TSN 0704
TSN 0705
TSN 0706
TSN 0707
TSN 0708
TSN 0709
TSN 0710
TSN 0711
TSN 0712
TSN 0713
TSN 0714
TSN 0715
TSN 0716
TSN 0717
TSN 0718
TSN 0719
TSN 0720
TSN 0721
TSN 0722
TSN 0723
TSN 0724
TSN 0725
TSN 0726
TSN 0727
TSN 0728
TSN 0729
TSN 0730
TSN 0731
TSN 0732
TSN 0733
TSN 0734
TSN 0735
TSN 0736
TSN 0737
TSN 0738
TSN 0739
TSN 0740
TSN 0741
TSN 0742
TSN 0743
TSN 0744
TSN 0745
TSN 0746
TSN 0747
TSN 0748
TSN 0749
TSN 0750
TSN 0751
TSN 0752
TSN 0753
TSN 0754
TSN 0755
TSN 0756
TSN 0757
TSN 0758
TSN 0759
TSN 0760
TSN 0761
TSN 0762
TSN 0763
TSN 0764
TSN 0765
TSN 0766
TSN 0767
TSN 0768
TSN 0769
TSN 0770
TSN 0771
TSN 0772
TSN 0773
TSN 0774
TSN 0775
TSN 0776
TSN 0777
TSN 0778
TSN 0779
TSN 0780
TSN 0781
TSN 0782
TSN 0783
TSN 0784
TSN 0785
TSN 0786
TSN 0787
TSN 0788
TSN 0789
TSN 0790
TSN 0791
TSN 0792
TSN 0793
TSN 0794
TSN 0795
TSN 0796
TSN 0797
TSN 0798
TSN 0799
TSN 0800
TSN 0801
TSN 0802
TSN 0803
TSN 0804
TSN 0805
TSN 0806
TSN 0807
TSN 0808
TSN 0809
TSN 0810
TSN 0811
TSN 0812
TSN 0813
TSN 0814
TSN 0815
TSN 0816
TSN 0817
TSN 0818
TSN 0819
TSN 0820
TSN 0821
TSN 0822
TSN 0823
TSN 0824
TSN 0825
TSN 0826
TSN 0827
TSN 0828
TSN 0829
TSN 0830
TSN 0831
TSN 0832
TSN 0833
TSN 0834
TSN 0835
TSN 0836
TSN 0837
TSN 0838
TSN 0839
TSN 0840
TSN 0841
TSN 0842
TSN 0843
TSN 0844
TSN 0845
TSN 0846
TSN 0847
TSN 0848
TSN 0849
TSN 0850
TSN 0851
TSN 0852
TSN 0853
TSN 0854
TSN 0855
TSN 0856
TSN 0857
TSN 0858
TSN 0859
TSN 0860
TSN 0861
TSN 0862
TSN 0863
TSN 0864
TSN 0865
TSN 0866
TSN 0867
TSN 0868
TSN 0869
TSN 0870
TSN 0871
TSN 0872
TSN 0873
TSN 0874
TSN 0875
TSN 0876
TSN 0877
TSN 0878
TSN 0879
TSN 0880
TSN 0881
TSN 0882
TSN 0883
TSN 0884
TSN 0885
TSN 0886
TSN 0887
TSN 0888
TSN 0889
TSN 0890
TSN 0891
TSN 0892
TSN 0893
TSN 0894
TSN 0895
TSN 0896
TSN 0897
TSN 0898
TSN 0899
TSN 0900
TSN 0901
TSN 0902
TSN 0903
TSN 0904
TSN 0905
TSN 0906
TSN 0907
TSN 0908
TSN 0909
TSN 0910
TSN 0911
TSN 0912
TSN 0913
TSN 0914
TSN 0915
TSN 0916
TSN 0917
TSN 0918
TSN 0919
TSN 0920
TSN 0921
TSN 0922
TSN 0923
TSN 0924
TSN 0925
TSN 0926
TSN 0927
TSN 0928
TSN 0929
TSN 0930
TSN 0931
TSN 0932
TSN 0933
TSN 0934
TSN 0935
TSN 0936
TSN 0937
TSN 0938
TSN 0939
TSN 0940
TSN 0941
TSN 0942
TSN 0943
TSN 0944
TSN 0945
TSN 0946
TSN 0947
TSN 0948
TSN 0949
TSN 0950
TSN 0951
TSN 0952
TSN 0953
TSN 0954
TSN 0955
TSN 0956
TSN 0957
TSN 0958
TSN 0959
TSN 0960
TSN 0961
TSN 0962
TSN 0963
TSN 0964
TSN 0965
TSN 0966
TSN 0967
TSN 0968
TSN 0969
TSN 0970
TSN 0971
TSN 0972
TSN 0973
TSN 0974
TSN 0975
TSN 0976
TSN 0977
TSN 0978
TSN 0979
TSN 0980
TSN 0981
TSN 0982
TSN 0983
TSN 0984
TSN 0985
TSN 0986
TSN 0987
TSN 0988
TSN 0989
TSN 0990
TSN 0991
TSN 0992
TSN 0993
TSN 0994
TSN 0995
TSN 0996
TSN 0997
TSN 0998
TSN 0999
TSN 1000
TSN 1001
TSN 1002
TSN 1003
TSN 1004
TSN 1005
TSN 1006
TSN 1007
TSN 1008
TSN 1009
TSN 1010
TSN 1011
TSN 1012
TSN 1013
TSN 1014
TSN 1015
TSN 1016
TSN 1017
TSN 1018
TSN 1019
TSN 1020
TSN 1021
TSN 1022
TSN 1023
TSN 1024
TSN 1025
TSN 1026
TSN 1027
TSN 1028
TSN 1029
TSN 1030
TSN 1031
TSN 1032
TSN 1033
TSN 1034
TSN 1035
TSN 1036
TSN 1037
TSN 1038
TSN 1039
TSN 1040
TSN 1041
TSN 1042
TSN 1043
TSN 1044
TSN 1045
TSN 1046
TSN 1047
TSN 1048
TSN 1049
TSN 1050
TSN 1051
TSN 1052
TSN 1053
TSN 1054
TSN 1055
TSN 1056
TSN 1057
TSN 1058
TSN 1059
TSN 1060
TSN 1061
TSN 1062
TSN 1063
TSN 1064
TSN 1065
TSN 1066
TSN 1067
TSN 1068
TSN 1069
TSN 1070
TSN 1071
TSN 1072
TSN 1073
TSN 1074
TSN 1075
TSN 1076
TSN 1077
TSN 1078
TSN 1079
TSN 1080
TSN 1081
TSN 1082
TSN 1083
TSN 1084
TSN 1085
TSN 1086
TSN 1087
TSN 1088
TSN 1089
TSN 1090
TSN 1091
TSN 1092
TSN 1093
TSN 1094
TSN 1095
TSN 1096
TSN 1097
TSN 1098
TSN 1099
TSN 1100
TSN 1101
TSN 1102
TSN 1103
TSN 1104
TSN 1105
TSN 1106
TSN 1107
TSN 1108
TSN 1109
TSN 1110
TSN 1111
TSN 1112
TSN 1113
TSN 1114
TSN 1115
TSN 1116
TSN 1117
TSN 1118
TSN 1119
TSN 1120
TSN 1121
TSN 1122
TSN 1123
TSN 1124
TSN 1125
TSN 1126
TSN 1127
TSN 1128
TSN 1129
TSN 1130
TSN 1131
TSN 1132
TSN 1133
TSN 1134
TSN 1135
TSN 1136
TSN 1137
TSN 1138
TSN 1139
TSN 1140
TSN 1141
TSN 1142
TSN 1143
TSN 1144
TSN 1145
TSN 1146
TSN 1147
TSN 1148
TSN 1149
TSN 1150
TSN 1151
TSN 1152
TSN 1153
TSN 1154
TSN 1155
TSN 1156
TSN 1157
TSN 1158
TSN 1159
TSN 1160
TSN 1161
TSN 1162
TSN 1163
TSN 1164
TSN 1165
TSN 1166
TSN 1167
TSN 1168
TSN 1169
TSN 1170
TSN 1171
TSN 1172
TSN 1173
TSN 1174
TSN 1175
TSN 1176
TSN 1177
TSN 1178
TSN 1179
TSN 1180
TSN 1181
TSN 1182
TSN 1183
TSN 1184
TSN 1185
TSN 1186
TSN 1187
TSN 1188
TSN 1189
TSN 1190
TSN 1191
TSN 1192
TSN 1193
TSN 1194
TSN 1195
TSN 1196
TSN 1197
TSN 1198
TSN 1199
TSN 1200
TSN 1201
TSN 1202
TSN 1203
TSN 1204
TSN 1205
TSN 1206
TSN 1207
TSN 1208
TSN 1209
TSN 1210
TSN 1211
TSN 1212
TSN 1213
TSN 1214
TSN 1215
TSN 1216
TSN 1217
TSN 1218
TSN 1219
TSN 1220
TSN 1221
TSN 1222
TSN 1223
TSN 1224
TSN 1225
TSN 1226
TSN 1227
TSN 1228
TSN 1229
TSN 1230
TSN 1231
TSN 1232
TSN 1233
TSN 1234
TSN 1235
TSN 1236
TSN 1237
TSN 1238
TSN 1239
TSN 1240
TSN 1241
TSN 1242
TSN 1243
TSN 1244
TSN 1245
TSN 1246
TSN 1247
TSN 1248
TSN 1249
TSN 1250
TSN 1251
TSN 1252
TSN 1253
TSN 1254
TSN 1255
TSN 1256
TSN 1257
TSN 1258
TSN 1259
TSN 1260
TSN 1261
TSN 1262
TSN 1263
TSN 1264
TSN 1265
TSN 1266
TSN 1267
TSN 1268
TSN 1269
TSN 1270
TSN 1271
TSN 1272
TSN 1273
TSN 1274
TSN 1275
TSN 1276
TSN 1277
TSN 1278
TSN 1279
TSN 1280
TSN 1281
TSN 1282
TSN 1283
TSN 1284
TSN 1285
TSN 1286
TSN 1287
TSN 1288
TSN 1289
TSN 1290
TSN 1291
TSN 1292
TSN 1293
TSN 1294
TSN 1295
TSN 1296
TSN 1297
TSN 1298
TSN 1299
TSN 1300
TSN 1301
TSN 1302
TSN 1303
TSN 1304
TSN 1305
TSN 1306
TSN 1307
TSN 1308
TSN 1309
TSN 1310
TSN 1311
TSN 1312
TSN 1313
TSN 1314
TSN 1315
TSN 1316
TSN 1317
TSN 1318
TSN 1319
TSN 1320
TSN 1321
TSN 1322
TSN 1323
TSN 1324
TSN 1325
TSN 1326
TSN 1327
TSN 1328
TSN 1329
TSN 1330
TSN 1331
TSN 1332
TSN 1333
TSN 1334
TSN 1335
TSN 1336
TSN 1337
TSN 1338
TSN 1339
TSN 1340
TSN 1341
TSN 1342
TSN 1343
TSN 1344
TSN 1345
TSN 1346
TSN 1347
TSN 1348
TSN 1349
TSN 1350
TSN 1351
TSN 1352
TSN 1353
TSN 1354
TSN 1355
TSN 1356
TSN 1357
TSN 1358
TSN 1359
TSN 1360
TSN 1361
TSN 1362
TSN 1363
TSN 1364
TSN 1365
TSN 1366
TSN 1367
TSN 1368
TSN 1369
TSN 1370
TSN 1371
TSN 1372
TSN 1373
TSN 1374
TSN 13

---

## Page 80

ISN 0427
    QHSS=C(13),C(14),C(15)
ISN 0428
    QTS=C(4),C(5),C(6)
ISN 0429
    QTS=QTS-QHSS
ISN 0430
    RSUP=1.00/RE(13)
ISN 0431
    FRSS=RSUP*QTS
ISN 0432
    FRSS=FRSS+QHSS
ISN 0433
    S3 FORMAT(' STEAM SYSTEM*+*FLECH OF H + T INTO STEAM SYSTEM*',
    1 IPEL6,5/SX,'FLOW OF T INTO STEAM SYSTEM*',E20.5/SX,'FLECH OF H *',
    2 'INTO STEAM SYSTEM*',E20.5/SX,'*FRACTION OF T INTO STEAM SYSTEM*',
    3 FLECH,5/SX)
    QTFW=C(10)+C(11)
ISN 0434
    QTFW=C(10)+C(11)
ISN 0435
    FTFSS=QTFW*C(12)
ISN 0436
    FTFSS=QTFW*C(12)
ISN 0437
    FTSSK=C(6)+SUM
ISN 0438
    FRSSF=C(4)+SUM
ISN 0439
    FRSSF=C(4)+SUM
ISN 0440
    FRSSF=C(4)+SUM
ISN 0441
    WRITE(KLT,941) Q(1),Q(2),Q(3),QTFW,CTFW,C(1),C(6),C(18),C(48),
    1 C(10),C(11),C(12),FTFSS,FTSSK,FRSSF,FRPT1,FRPTF
ISN 0442
    WRITE(KLT,942) C(1),C(2),C(3)
ISN 0443
    S4 FORMAT(' SECONDARY SYSTEM*+*FLECH OF H + T INTO SECONDARY *',
    1 IPEL4,5/SX,'FLECH OF H + T INTO SECONDARY FROM PRIMARY',E20.5/SX,
    2 'INTO CELLS',E14,5/SX,'INTO CELLS',E14,5/SX,'INTO PIPE *',
    3 'WALLS INTO CELLS',E14,5/SX,'SOLUTION BY SINK',E14,5/SX,'+ *',
    4 'F 14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',
    5 'F 14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',
    6 'F 14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',
    7 'FRACTION OF T*5/SX,'PASSING*',
    8 'THRU PIPE WALLS',E14,5/SX,'SCRAPED BY SINK AS T',E14,5/SX,
    9 'SALTS INTO CELLS',E14,5/SX,'REMOVED BY PURGE AS T*',
    10 '12A,E14,5/SX,'REMOVED BY PURGE AS T',E14,5/SX)
ISN 0444
    S5 FORMAT(' CONCENTRATIONS IN SECONDARY SALT*5/SX,'+ T (CC)*,23X,
    1 IPEL4,5/SX,'+ T (LL)*',26A,E14,5/SX,'+ T (CCF)*',25A,E14,5/SX/1A)
    QTFW=C(10)+C(11)
ISN 0445
    QTFW=C(10)+C(11)
ISN 0446
    QTFW=C(10)+C(11)
ISN 0447
    FTFSS=QTFW*C(12)
ISN 0448
    FTFSS=QTFW*C(12)
ISN 0449
    FTSSK=C(6)+SUM
ISN 0450
    FRSSF=C(4)+SUM
ISN 0451
    FRSSF=C(4)+SUM
ISN 0452
    WRITE(KLT,941) Q(1),Q(2),Q(3),QTFW,CTFW,C(1),C(6),C(18),C(48),
    1 C(10),C(11),C(12),FTFSS,FTSSK,FRSSF,FRPT1,FRPTF
ISN 0453
    WRITE(KLT,942) C(1),C(2),C(3)
ISN 0454
    S6 FORMAT(' PRIMARY SYSTEM*+*FLECH OF H + T THRU WALLS INTO *',
    1 'CELL',IPE21,5/SX,'+ T THRU WALLS INTO CELL',E14,5/SX,'SOLUTION',
    2 'BY SINK',E14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,
    3 'F 14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',
    4 'F 14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',E14,5/SX,'+ *',
    5 'FRACTION OF T*5/SX,'PASSING*',
    6 'THRU WALLS INTO CELLS',E14,5/SX,'REMOVED BY SINK AS T*',
    7 'REMOVED BY PURGE AS T',E14,5/SX,'REMOVED BY PURGE AS T',E14,5/SX)
ISN 0455
    S7 FORMAT(' CONCENTRATIONS IN PRIMARY SALT*5/SX,'+ T (CC)*,23X,
    1 IPEL4,5/SX,'+ T (LL)*',26A,E14,5/SX,'+ T (CCF)*',25A,E14,5/SX/1A)
    CALL NEXPG
    GO TO 100
C
C END FF FILE DETECTED ON INPUT UNIT
C
ISN 0458
    957 CALL NEXPG
ISN 0459
    WRITE(KLT,949)
ISN 0460
    99 FORMAT(' NORMAL STOP - ALL DATA PROCESSED')
ISN 0461
    STOP
ISN 0462
    END

*OPTICS IN EFFFFCT*
    NAME= PAIA,UPU=U2,LINECNT=95,SIZE=0CC0K.

*OPTICS IN EFFFFCT*
    SOURCE=EBCCEC,NOLIST,NODECK,LCAC,NCMA,NOEDIT,NOID,ACXREF

*STATISTICS*  SOURCE STATEMENTS = 461 ,PROGRAM SIZE = 10108

*STATISTICS*  NO DIAGNOSTICS GENERATED

******* END OF COMPILEATION *******

43K BYTES OF CORE NOT USED

---

## Page 81

LEVFIL 21.6 (DFC 721) OS/360 FORTRAN H DATE 74.304/09.19.05

COMPILER OPTIONS - NAME= MAIN,OPT=02,LINECNT=95,SIZE=0000K,
SOURCE=EBCCIC,NOLIST,NOECK,LCAC,NOMAP,NOEDIT,ACID,NOXREF

ISN 0002
BLOCK DATA
ISN 0003
CCMON /BLK3/, IDIM102, IUSE1201, NM1201, IBEG1201, NMCA101,
& NVAR, ACH
ISN 0004
DATA IDIM / 20,5,50,10,5,5,25,25,26,10,20,5,1,1,400/
ISN 0005
DATA IUSE / 18,44,44,9,44,43,23,15,5,15,4,1,1,400/
ISN 0006
DATA IBEG / 1,21,26,76,86,91,56,121,146,166,176,156,201,202,600/
ISN 0007
DATA KP/4H, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4HC, *4

---

## Page 82

LEVEL 71.6 (DEC 72)   DS/360 FCRIRAN M   DATE 74.304/09.19.12

COMPILER OPTIONS - NAME=MAIN,OPT=O2,LIST=5,SIZE=000K,
   CHECK=ON,LIST=ACHECK,LCAC,DOMAP,ADEDIT,ADIG,NOXREF

ISN 0002
   SUBROUTINE SFTPHNAMES
   SETS VARIABLES TO THEIR REFERENCE VALUES. IF NAME IS BLANK,
   ALL VARIABLES AS SPECIFIED IN THE ARRAY NM WILL BE SET.
   IF NAME IS BLANK ALL VARIABLES IN THE ARRAY VREF
   WILL BE PRINTED.

ISN 0003
   IMPLICIT REAL(8) (A-H,O-Z)
ISN 0004
   REAL(8) VMRC,VWNGRD
ISN 0005
   COMPM/PLK3, IUMI20), IUSE(20), NM(20), IBEG(1.., NMC(1C).
   NVARACK
ISN 0006
   DIMENSION VREF(20), VQ1(1551), VQ2(1751)
   EQUIVALENCE (VW1(1),VREF(961)), (VQ2(1),VREF(1761))
   VQ1 AND VQ2 ARE JUMPY ARRAYS USEC IN THE INITIALIZATION OF
   PARTS OF VREF. THE REFERENCE ARRAY.

ISN 0008
   DATA IRLN/NAH, /,IPRT/4,PRNT/
ISN 0009
   DATA VWFD/4,VREF/, VM/4MV /
ISN 0010
   COMPM/PLK2/IN, LOUT, IPK, RCLT, KPR
ISN 0011
   COMPM/RLK1/ V1500)

   THE COMPM CANVAS INTERSPERSED AMONG THE FOLLOWING
   CENTRAL PROCESSING CAUSE TO TROUBLE WITH THE CRAY COMPILFR.
   THIS IS CENTRALLY TO THE RULE ON PG. 12, GC28-6515-8.
   IMP SYSTEM/360 AND SYSTEM/370 FORTRAN IV LANGUAGE.

ISN 0012
   DATA VREF
   REFERENCE VALUES FOR A(1)
   1 /4.606,5.061,3.060,4.060,2.060,1.00,52.06,2*1.00 .11.06,8.060.
   2 49.06,31.06,27.06,18.06,10.06,1.00,0.00,2*1.00.

   REFERENCE VALUES FOR D(1)
   2 3.021,3.021,1.018,1.018,-1.00.

   REFERENCE VALUES FOR C(1) ARE ALL ZERO

   3 45*0.00,-5*1.00.

   REFERENCE VALUES FOR CN(1)
   4 6*1.00,-2.010*1.011-1.011,-1.00.

   REFERENCE VALUES FOR E(1)
   5 .500,-1.000,-1.000,-1.000,-1.00.

   REFERENCE VALUES FOR F(1)
   6 3.055,3.055,5.055,5.055-1.000.

   REFERENCE VALUES FOR H(1)
   DATA VCI/
   1 1.60-2.06,-3.04,-5.01,-1.00-2.03,-1.00,-3.00-3.02-1.00 .
   2 7.40-2.04,-2.04,-2.04-2.04,-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2.04-2

---

## Page 83

CCC
CHECK NAME
1SN 0015  IF(NAPE.EQ.IPLAN) GO TO 102
1SN 0017  IF(NAPE.EQ.IFPT) GO TO 115
CCC
LOOK FOR MATCH IN NR TABLE
1SN 0019  CALL MATCH(NAPEN,NVANK,NK)
1SN 0020  IF(NK.NE.0) GO TO 101
CCC
NO MATCH FOUND - PRINT MESSAGE
CCC
CHECK NAME AGAINST CN TABLE
1SN 0027  CALL MATCH(NAME,NANC,NCN,NC)
1SN 0028  IF(NC.NE.0) GO TO 300
1SN 0029  J1=IFEG(1)+NC-1
1SN 0030  VIJ1=WREF(J1)
1SN 0031  RETURN
1SN 0028  300 WRITE(6,111) NAME
1SN 0029  1 FORMAT(1X,'RC MATCH FOUN FOR ','A4,' IN SETREF - NO CHANGE IN V')
1SN 0030  RETURN
CCC
NAME = NANC
1CN 0031  N1=NK
1SN 0032  N2=NK
1SN 0033  GC=IC IC3
1SN 0034  IC2=N1
1SN 0035  N2=NVAP
1SN 0036  LC3=IC 1+IC1+N2
1SN 0037  J1=IFEG(1)
1SN 0038  J=IFEG(1)
1SN 0039  DO 105 I=1,17
1SN 0040  VIJ1=WREF(J1)
1SN 0041  105 J=J+1
1SN 0042  110 CONTINUE
1SN 0043  RETURN
CCC
PRINT ALL REFERENCE VALUES
1SN 0044  115 LINES=5C
1SN 0045  WOR=VAPC
1SN 0046  DO 130 I=1,VAR
1SN 0047  116 I=I+1/5
1SN 0048  IF(LINES.LT.11,116) GO TO 120
1SN 0049  CALL NEXC
1SN 0050  WRITE(6,121) WOR
1SN 0051  121 FORMAT(1X,'VALUES IN ARRAY ','A4')
1SN 0052  120 WRITE(6,123) WNA(N1,101(N1),101(N1),101(N1),1,1,1,5)
1SN 0053  123 FORMAT(1X,' NAME ','A4',' DIMENSION','I4',' USED','I4',' STARTS AT','I4/
1SN 0054  1 7X,4(I1,13X),11/1X)
1SN 0055  J1=IFEG(1)
1SN 0056  J2=1+IFEG(1)
1SN 0057  DO 125 J1=J1,J2,2
1SN 0058  125 WRITE(6,127) (WREF(J1),J1=11,12)
1SN 0059  127 FORMAT(1X,1PE14.5)
1SN 0060  129 CONTINUE
1SN 0061  LINES=LINES+1T
1SN 0062  130 CONTINUE
1SN 0063  139 CONTINUE
1SN 0064  139 CONTINUE
1SN 0065  139 CONTINUE
1SN 0066  139 CONTINUE
1SN 0067  139 CONTINUE
1SN 0068  139 CONTINUE
1SN 0069  139 CONTINUE
CCC
PRINTS VALUES IN V SELECTED BY NAME. IF NAME IS BLANK, PRINT ALL.
CCC
CHECK NAME
1SN 0070  IF(NAPE.EQ.IPLAN) GO TO 132
CCC
LOOK FOR MATCH IN TABLE
1SN 0071  CALL MATCH(NAPEN,NVANK,NK)
1SN 0072  IF(NK.NE.0) GO TO 201
CCC
CHECK NAME AGAINST CN TABLE
1SN 0075  CALL MATCH(NAME,NANC,NCN,NC)
1SN 0076  IF(NC.NE.0) GO TO 301
1SN 0077  J1=IFEG(1)+NC-1
1SN 0078  WRITE(6,111) NANC(NC), J, VIJ1
1SN 0079  6 FORMAT(1X,'NAME ','A4',' VALUE =',1PE14.5)
1SN 0080  101 CONTINUE
1SN 0081  301 WRITE(6,111) NAME
1SN 0082  5 FORMAT(1X,'RC MATCH FOUND FOR ','A4,' IN LOOK - NO PRINT')
1SN 0083  RETURN
1SN 0084

---

## Page 84

1SN 0085    2C1 N1=NX
1SN 0086    N2=NX
1SN 0087    GO TO 135
1SN 0088    132 N1=1
1SN 0089    N2=AVAR
C
C     PRINT SELECTED VALUES IN V
C
1SN 0090    135 LINES=5C
1SN 0091    DC 150 N1,N2
1SN 0092    IT=1USFN/544
1SN 0093    IF(LINES(IT,LE,50)) GO TO 140
1SN 0094    CALL 100
1SN 0095    W1=TF1K(CT,2) WORD
1SN 0096    LINES=0
1SN 0097    140 IF(W1.EQ.0) GO TO 133  AMN1,101M1A,1USE(N1,1REGEN),V1,I=1,5)
1SN 0098    J1=1REG(N1)
1SN 0100    I1=1
1SN 0101    J2=1USE(N1)-1
1SN 0102    DN 145 J2=J1,J2,5
1SN 0103    I2=I10(I144+J2)
1SN 0104    W1=IEC(KUT,4) (V1(I1),I=I1,I2)
1SN 0105    I1=I1+1
1SN 0106    145 CONTINUE
1SN 0107    LINES=LINES+IT
1SN 0108    150 CONTINUE
1SN 0109    RETUR
1SN 0110    END

*OPTIONS IN EFFECT*    NAME=  PAIL,UPF=02,LINECAT=55,SIZE=0000K.

*OPTIONS IN EFFECT*    SCOURCE,EBCCIG,NOLIST,NUDEC=,LCAC,NCAP,NOEDIT,NO10,ADXREF

*STATISTICS*    SCUWF STATEMENTS =   109 ,PROGRAM SIZE =   3996

*STATISTICS*    NO DIAGNOSTICS GENERATED

******* END OF COMPILATION *******

105K BYTES OF CORE NOT USED

---

## Page 85

COMPILER OPTIONS - NAME, MAIN,OPTNO2,LINECK=9,SIZE=0000K,
SOURCE,BCGICL,NOLIST,ACCECK,LCAD,MODMAP,DEDIT,ACID,NOXREF
SUBROUTINE SCLVEICL(C2,PK,TR,PK,HL,KK,KL,EP5,ICDGF,CK,CL1) CSOL 100
IMPLICIT REAL*8 PK, KL
REAL*8 PK, KL
TEST=ICDGF,CK
SASS=ICDGF,CK
HKL=H+HKL
PCT=PK/(H+HKL)
CKMAX=CK+CK/HKL
C
C CHECK FOR SOLUTION
C
CK2=CK*PK
G2=G2+CK1*FUTH(USURF(CK,CK2))
IF(C2<CK1.0) GO TO 85
ASS=1.00 TC X
PRINT 1
4 FORMAT('INC SOLUTION?')
IF(1) GO TO 10
IF(1) GO TO 90
85 IF(IGCF,CK,0) GO TO 95
C
C READING FOR DEBUG PRINTOUT
C
90 PRINT 1, CL1, C2, PK, PK, HL, KK, KL, EPS
1 FORMAT(1X,10E15.6,'(C1*12X,C2*12X,PK*12X,TK*12X,')
X 12X,
1 'H*12X,HL*12X,PK*12X*KL*12X*EP5*1/X,PK*1.45/(C1*11*6X,
2 'C2*11*6X,CK1*11*6X,C2*12X,CK2*10X,TEST*11X)')
C
C START ITERATIONS FOR CK
C
S5 CK1=0.
CKOLD=CK1
CK1=CK1+HKL+CK2
G1=-(CK1*PK+USURF(CK1))
N0 115 IT=1,50
C
C INVESF LINEAR INTERPOLATION AND CHECK FOR CONVERGENCE
C
CKT=(CK1+CK2)/2*(G1+G2)
1 IF(CARS(CKT,CKT-1.00),LT,EP5) GO TO 120
C
C IF NOT CONVERGED, TRY INVERSE QUADRATIC INTERPOLATION
C
CLT=X*H+HKL*(CK1-CKT)*CK2
F=CK1*PK+USURF(CK1)-USURF(CKT)
D1=G1-G2
D2=G2-G1
D3=G1+G2
CKT=G2*CK1/(D3*G1+D3*G2)
G1=G2*CKT/(D3*G2+D3*G1)
IF(IGCF,CKT,0) GO TO 200
C
C CHECK FOR SOLUTION
C
PRINT 2,IT,CL1,CKT,CK2,TEST
2 FORMAT(1X,10E15.6,'(C1*12X,')
X 12X,
1 'H*12X,HL*12X,PK*12X*KL*12X*EP5*1/X,PK*1.45/(C1*11*6X,
2 'C2*11*6X,CK1*11*6X,C2*12X,CK2*10X,TEST*11X)')
IF(CARS(CKT,CKT-1.00),LT,EP5) GO TO 120
IF(1) GO TO 10
IF(1) GO TO 101
IF(1) GO TO 102
IF(1) GO TO 103
IF(1) GO TO 104
IF(1) GO TO 105
IF(1) GO TO 106
IF(1) GO TO 107
IF(1) GO TO 108
IF(1) GO TO 109
IF(1) GO TO 110
IF(1) GO TO 111
IF(1) GO TO 112
IF(1) GO TO 113
IF(1) GO TO 114
IF(1) GO TO 115
IF(1) GO TO 116
IF(1) GO TO 117
IF(1) GO TO 118
IF(1) GO TO 119
IF(1) GO TO 120
IF(1) GO TO 121
IF(1) GO TO 122
IF(1) GO TO 123
IF(1) GO TO 124
IF(1) GO TO 125
IF(1) GO TO 126
IF(1) GO TO 127
IF(1) GO TO 128
IF(1) GO TO 129
IF(1) GO TO 130
IF(1) GO TO 131
IF(1) GO TO 132
IF(1) GO TO 133
IF(1) GO TO 134
IF(1) GO TO 135
IF(1) GO TO 136
IF(1) GO TO 137
IF(1) GO TO 138
IF(1) GO TO 139
IF(1) GO TO 140
IF(1) GO TO 141
IF(1) GO TO 142
IF(1) GO TO 143
IF(1) GO TO 144
IF(1) GO TO 145
IF(1) GO TO 146
IF(1) GO TO 147
IF(1) GO TO 148
IF(1) GO TO 149
IF(1) GO TO 150
IF(1) GO TO 151
IF(1) GO TO 152
IF(1) GO TO 153
IF(1) GO TO 154
IF(1) GO TO 155
IF(1) GO TO 156
IF(1) GO TO 157
IF(1) GO TO 158
IF(1) GO TO 159
IF(1) GO TO 160
IF(1) GO TO 161
IF(1) GO TO 162
IF(1) GO TO 163
IF(1) GO TO 164
IF(1) GO TO 165
IF(1) GO TO 166
IF(1) GO TO 167
IF(1) GO TO 168
IF(1) GO TO 169
IF(1) GO TO 170
IF(1) GO TO 171
IF(1) GO TO 172
IF(1) GO TO 173
IF(1) GO TO 174
IF(1) GO TO 175
IF(1) GO TO 176
IF(1) GO TO 177
IF(1) GO TO 178
IF(1) GO TO 179
IF(1) GO TO 180
IF(1) GO TO 181
IF(1) GO TO 182
IF(1) GO TO 183
IF(1) GO TO 184
IF(1) GO TO 185
IF(1) GO TO 186
IF(1) GO TO 187
IF(1) GO TO 188
IF(1) GO TO 189
IF(1) GO TO 190
IF(1) GO TO 191
IF(1) GO TO 192
IF(1) GO TO 193
IF(1) GO TO 194
IF(1) GO TO 195
IF(1) GO TO 196
IF(1) GO TO 197
IF(1) GO TO 198
IF(1) GO TO 199
IF(1) GO TO 200
C
C CHECK FOR SOLUTION
C
PRINT 2,IT,CL1,CKT,CK2,TEST
2 FORMAT(1X,10E15.6,'(C1*12X,')
X 12X,
1 'H*12X,HL*12X,PK*12X*KL*12X*EP5*1/X,PK*1.45/(C1*11*6X,
2 'C2*11*6X,CK1*11*6X,C2*12X,CK2*10X,TEST*11X)')
IF(CARS(CKT,CKT-1.00),LT,EP5) GO TO 120
C
C PRINT NCON-CONVERGENCE ALARM
C
PRINT 3
3 FORMAT(1X,'SCLVE UNABLE TO FIND ROOT')

---

## Page 86

<table>
  <tr>
    <th>1SN 0080</th>
    <td>1G0EF+PAK011+1GW0F+L3</td>
    <td>C SCL 300</td>
  </tr>
  <tr>
    <th>1SN 0081</th>
    <td>REX</td>
    <td>C SCL 305</td>
  </tr>
  <tr>
    <th>1RE 0087</th>
    <td>120 C=CR1</td>
    <td>C SCL 310</td>
  </tr>
  <tr>
    <th>1SN 0083</th>
    <td>C1=RCH1#(L1-CK)+C2</td>
    <td></td>
  </tr>
  <tr>
    <th>1SN 0084</th>
    <td>130 RFLTR#</td>
    <td>C SCL 320</td>
  </tr>
  <tr>
    <th>1SN 0085</th>
    <td>END</td>
    <td>C SCL 325</td>
  </tr>
</table>

*OPTIONS IN FFFFCT*    NAME=  DATA,OPT=O2,LINFCNT=55,SIZE=CCCOCK.
*OPTIONS IN FFFFCT*    SCURCE,ERCECIC,NOLIST,NGECK,LOAC,NEMAP,NOEDIT,NOID,NOXREF
*STATISTICS*  SCURCE STATEMENTS =  84 , PROGRAM SIZE =  2024
*STATISTICS*  NO DIAGNOSTICS GENERATED
******* END OF COMPILEATION *******    121K BYTES OF CORE NOT USED

---

## Page 87

LEVEL 71.6 (DFC 77) CS/360 FORTRAN H DATE 74.3C4/09.20.10

COMPILER OPTIONS - NAME= MAIN,OPT=02,LINECNT=55,SIZE=0000K.
SOURCE=FBDCIC,NOLIST,NCHECK,LCAC,NDMAP,NOEDIT,NOIC,NOXREF

ISN 0002
SUBROUTINE NEWPG
C
C IF THE SUPPLY OUTPUT UNIT (KOUT) IS THE LINE PRINTER (1PR), NEWPG
C EJECT TO A NEW PAGE. IF NOT, PRINT 5 BLANK LINES.
C
C
CNEWPG/BLK2/ IN, IOUT, IPR, KOUT, KPR
NEWPG 100
NEWPG 105
C
C IF(KOUT.EQ.1PR) GO TO 100
NEWPG 110
NEWPG 115
C
C 1 FORMAT(1X/1X/1X/1X/1X)
NEWPG 120
NEWPG 125
NEWPG 130
NEWPG 135
NEWPG 140
NEWPG 145
NEWPG 150
NEWPG 155
NEWPG 160
NEWPG 165
NEWPG 170
NEWPG 175
NEWPG 180
NEWPG 185
NEWPG 190
NEWPG 195
NEWPG 200
NEWPG 205
NEWPG 210
NEWPG 215
NEWPG 220
NEWPG 225
NEWPG 230
NEWPG 235
NEWPG 240
NEWPG 245
NEWPG 250
NEWPG 255
NEWPG 260
NEWPG 265
NEWPG 270
NEWPG 275
NEWPG 280
NEWPG 285
NEWPG 290
NEWPG 295
NEWPG 300
NEWPG 305
NEWPG 310
NEWPG 315
NEWPG 320
NEWPG 325
NEWPG 330
NEWPG 335
NEWPG 340
NEWPG 345
NEWPG 350
NEWPG 355
NEWPG 360
NEWPG 365
NEWPG 370
NEWPG 375
NEWPG 380
NEWPG 385
NEWPG 390
NEWPG 395
NEWPG 400
NEWPG 405
NEWPG 410
NEWPG 415
NEWPG 420
NEWPG 425
NEWPG 430
NEWPG 435
NEWPG 440
NEWPG 445
NEWPG 450
NEWPG 455
NEWPG 460
NEWPG 465
NEWPG 470
NEWPG 475
NEWPG 480
NEWPG 485
NEWPG 490
NEWPG 495
NEWPG 500
NEWPG 505
NEWPG 510
NEWPG 515
NEWPG 520
NEWPG 525
NEWPG 530
NEWPG 535
NEWPG 540
NEWPG 545
NEWPG 550
NEWPG 555
NEWPG 560
NEWPG 565
NEWPG 570
NEWPG 575
NEWPG 580
NEWPG 585
NEWPG 590
NEWPG 595
NEWPG 600
NEWPG 605
NEWPG 610
NEWPG 615
NEWPG 620
NEWPG 625
NEWPG 630
NEWPG 635
NEWPG 640
NEWPG 645
NEWPG 650
NEWPG 655
NEWPG 660
NEWPG 665
NEWPG 670
NEWPG 675
NEWPG 680
NEWPG 685
NEWPG 690
NEWPG 695
NEWPG 700
NEWPG 705
NEWPG 710
NEWPG 715
NEWPG 720
NEWPG 725
NEWPG 730
NEWPG 735
NEWPG 740
NEWPG 745
NEWPG 750
NEWPG 755
NEWPG 760
NEWPG 765
NEWPG 770
NEWPG 775
NEWPG 780
NEWPG 785
NEWPG 790
NEWPG 795
NEWPG 800
NEWPG 805
NEWPG 810
NEWPG 815
NEWPG 820
NEWPG 825
NEWPG 830
NEWPG 835
NEWPG 840
NEWPG 845
NEWPG 850
NEWPG 855
NEWPG 860
NEWPG 865
NEWPG 870
NEWPG 875
NEWPG 880
NEWPG 885
NEWPG 890
NEWPG 895
NEWPG 900
NEWPG 905
NEWPG 910
NEWPG 915
NEWPG 920
NEWPG 925
NEWPG 930
NEWPG 935
NEWPG 940
NEWPG 945
NEWPG 950
NEWPG 955
NEWPG 960
NEWPG 965
NEWPG 970
NEWPG 975
NEWPG 980
NEWPG 985
NEWPG 990
NEWPG 995
NEWPG 1000
NEWPG 1005
NEWPG 1010
NEWPG 1015
NEWPG 1020
NEWPG 1025
NEWPG 1030
NEWPG 1035
NEWPG 1040
NEWPG 1045
NEWPG 1050
NEWPG 1055
NEWPG 1060
NEWPG 1065
NEWPG 1070
NEWPG 1075
NEWPG 1080
NEWPG 1085
NEWPG 1090
NEWPG 1095
NEWPG 1100
NEWPG 1105
NEWPG 1110
NEWPG 1115
NEWPG 1120
NEWPG 1125
NEWPG 1130
NEWPG 1135
NEWPG 1140
NEWPG 1145
NEWPG 1150
NEWPG 1155
NEWPG 1160
NEWPG 1165
NEWPG 1170
NEWPG 1175
NEWPG 1180
NEWPG 1185
NEWPG 1190
NEWPG 1195
NEWPG 1200
NEWPG 1205
NEWPG 1210
NEWPG 1215
NEWPG 1220
NEWPG 1225
NEWPG 1230
NEWPG 1235
NEWPG 1240
NEWPG 1245
NEWPG 1250
NEWPG 1255
NEWPG 1260
NEWPG 1265
NEWPG 1270
NEWPG 1275
NEWPG 1280
NEWPG 1285
NEWPG 1290
NEWPG 1295
NEWPG 1300
NEWPG 1305
NEWPG 1310
NEWPG 1315
NEWPG 1320
NEWPG 1325
NEWPG 1330
NEWPG 1335
NEWPG 1340
NEWPG 1345
NEWPG 1350
NEWPG 1355
NEWPG 1360
NEWPG 1365
NEWPG 1370
NEWPG 1375
NEWPG 1380
NEWPG 1385
NEWPG 1390
NEWPG 1395
NEWPG 1400
NEWPG 1405
NEWPG 1410
NEWPG 1415
NEWPG 1420
NEWPG 1425
NEWPG 1430
NEWPG 1435
NEWPG 1440
NEWPG 1445
NEWPG 1450
NEWPG 1455
NEWPG 1460
NEWPG 1465
NEWPG 1470
NEWPG 1475
NEWPG 1480
NEWPG 1485
NEWPG 1490
NEWPG 1495
NEWPG 1500
NEWPG 1505
NEWPG 1510
NEWPG 1515
NEWPG 1520
NEWPG 1525
NEWPG 1530
NEWPG 1535
NEWPG 1540
NEWPG 1545
NEWPG 1550
NEWPG 1555
NEWPG 1560
NEWPG 1565
NEWPG 1570
NEWPG 1575
NEWPG 1580
NEWPG 1585
NEWPG 1590
NEWPG 1595
NEWPG 1600
NEWPG 1605
NEWPG 1610
NEWPG 1615
NEWPG 1620
NEWPG 1625
NEWPG 1630
NEWPG 1635
NEWPG 1640
NEWPG 1645
NEWPG 1650
NEWPG 1655
NEWPG 1660
NEWPG 1665
NEWPG 1670
NEWPG 1675
NEWPG 1680
NEWPG 1685
NEWPG 1690
NEWPG 1695
NEWPG 1700
NEWPG 1705
NEWPG 1710
NEWPG 1715
NEWPG 1720
NEWPG 1725
NEWPG 1730
NEWPG 1735
NEWPG 1740
NEWPG 1745
NEWPG 1750
NEWPG 1755
NEWPG 1760
NEWPG 1765
NEWPG 1770
NEWPG 1775
NEWPG 1780
NEWPG 1785
NEWPG 1790
NEWPG 1795
NEWPG 1800
NEWPG 1805
NEWPG 1810
NEWPG 1815
NEWPG 1820
NEWPG 1825
NEWPG 1830
NEWPG 1835
NEWPG 1840
NEWPG 1845
NEWPG 1850
NEWPG 1855
NEWPG 1860
NEWPG 1865
NEWPG 1870
NEWPG 1875
NEWPG 1880
NEWPG 1885
NEWPG 1890
NEWPG 1895
NEWPG 1900
NEWPG 1905
NEWPG 1910
NEWPG 1915
NEWPG 1920
NEWPG 1925
NEWPG 1930
NEWPG 1935
NEWPG 1940
NEWPG 1945
NEWPG 1950
NEWPG 1955
NEWPG 1960
NEWPG 1965
NEWPG 1970
NEWPG 1975
NEWPG 1980
NEWPG 1985
NEWPG 1990
NEWPG 1995
NEWPG 2000
NEWPG 2005
NEWPG 2010
NEWPG 2015
NEWPG 2020
NEWPG 2025
NEWPG 2030
NEWPG 2035
NEWPG 2040
NEWPG 2045
NEWPG 2050
NEWPG 2055
NEWPG 2060
NEWPG 2065
NEWPG 2070
NEWPG 2075
NEWPG 2080
NEWPG 2085
NEWPG 2090
NEWPG 2095
NEWPG 2100
NEWPG 2105
NEWPG 2110
NEWPG 2115
NEWPG 2120
NEWPG 2125
NEWPG 2130
NEWPG 2135
NEWPG 2140
NEWPG 2145
NEWPG 2150
NEWPG 2155
NEWPG 2160
NEWPG 2165
NEWPG 2170
NEWPG 2175
NEWPG 2180
NEWPG 2185
NEWPG 2190
NEWPG 2195
NEWPG 2200
NEWPG 2205
NEWPG 2210
NEWPG 2215
NEWPG 2220
NEWPG 2225
NEWPG 2230
NEWPG 2235
NEWPG 2240
NEWPG 2245
NEWPG 2250
NEWPG 2255
NEWPG 2260
NEWPG 2265
NEWPG 2270
NEWPG 2275
NEWPG 2280
NEWPG 2285
NEWPG 2290
NEWPG 2295
NEWPG 2300
NEWPG 2305
NEWPG 2310
NEWPG 2315
NEWPG 2320
NEWPG 2325
NEWPG 2330
NEWPG 2335
NEWPG 2340
NEWPG 2345
NEWPG 2350
NEWPG 2355
NEWPG 2360
NEWPG 2365
NEWPG 2370
NEWPG 2375
NEWPG 2380
NEWPG 2385
NEWPG 2390
NEWPG 2395
NEWPG 2400
NEWPG 2405
NEWPG 2410
NEWPG 2415
NEWPG 2420
NEWPG 2425
NEWPG 2430
NEWPG 2435
NEWPG 2440
NEWPG 2445
NEWPG 2450
NEWPG 2455
NEWPG 2460
NEWPG 2465
NEWPG 2470
NEWPG 2475
NEWPG 2480
NEWPG 2485
NEWPG 2490
NEWPG 2495
NEWPG 2500
NEWPG 2505
NEWPG 2510
NEWPG 2515
NEWPG 2520
NEWPG 2525
NEWPG 2530
NEWPG 2535
NEWPG 2540
NEWPG 2545
NEWPG 2550
NEWPG 2555
NEWPG 2560
NEWPG 2565
NEWPG 2570
NEWPG 2575
NEWPG 2580
NEWPG 2585
NEWPG 2590
NEWPG 2595
NEWPG 2600
NEWPG 2605
NEWPG 2610
NEWPG 2615
NEWPG 2620
NEWPG 2625
NEWPG 2630
NEWPG 2635
NEWPG 2640
NEWPG 2645
NEWPG 2650
NEWPG 2655
NEWPG 2660
NEWPG 2665
NEWPG 2670
NEWPG 2675
NEWPG 2680
NEWPG 2685
NEWPG 2690
NEWPG 2695
NEWPG 2700
NEWPG 2705
NEWPG 2710
NEWPG 2715
NEWPG 2720
NEWPG 2725
NEWPG 2730
NEWPG 2735
NEWPG 2740
NEWPG 2745
NEWPG 2750
NEWPG 2755
NEWPG 2760
NEWPG 2765
NEWPG 2770
NEWPG 2775
NEWPG 2780
NEWPG 2785
NEWPG 2790
NEWPG 2795
NEWPG 2800
NEWPG 2805
NEWPG 2810
NEWPG 2815
NEWPG 2820
NEWPG 2825
NEWPG 2830
NEWPG 2835
NEWPG 2840
NEWPG 2845
NEWPG 2850
NEWPG 2855
NEWPG 2860
NEWPG 2865
NEWPG 2870
NEWPG 2875
NEWPG 2880
NEWPG 2885
NEWPG 2890
NEWPG 2895
NEWPG 2900
NEWPG 2905
NEWPG 2910
NEWPG 2915
NEWPG 2920
NEWPG 2925
NEWPG 2930
NEWPG 2935
NEWPG 2940
NEWPG 2945
NEWPG 2950
NEWPG 2955
NEWPG 2960
NEWPG 2965
NEWPG 2970
NEWPG 2975
NEWPG 2980
NEWPG 2985
NEWPG 2990
NEWPG 2995
NEWPG 3000
NEWPG 3005
NEWPG 3010
NEWPG 3015
NEWPG 3020
NEWPG 3025
NEWPG 3030
NEWPG 3035
NEWPG 3040
NEWPG 3045
NEWPG 3050
NEWPG 3055
NEWPG 3060
NEWPG 3065
NEWPG 3070
NEWPG 3075
NEWPG 3080
NEWPG 3085
NEWPG 3090
NEWPG 3095
NEWPG 3100
NEWPG 3105
NEWPG 3110
NEWPG 3115
NEWPG 3120
NEWPG 3125
NEWPG 3130
NEWPG 3135
NEWPG 3140
NEWPG 3145
NEWPG 3150
NEWPG 3155
NEWPG 3160
NEWPG 3165
NEWPG 3170
NEWPG 3175
NEWPG 3180
NEWPG 3185
NEWPG 3190
NEWPG 3195
NEWPG 3200
NEWPG 3205
NEWPG 3210
NEWPG 3215
NEWPG 3220
NEWPG 3225
NEWPG 3230
NEWPG 3235
NEWPG 3240
NEWPG 3245
NEWPG 3250
NEWPG 3255
NEWPG 3260
NEWPG 3265
NEWPG 3270
NEWPG 3275
NEWPG 3280
NEWPG 3285
NEWPG 3290
NEWPG 3295
NEWPG 3300
NEWPG 3305
NEWPG 3310
NEWPG 3315
NEWPG 3320
NEWPG 3325
NEWPG 3330
NEWPG 3335
NEWPG 3340
NEWPG 3345
NEWPG 3350
NEWPG 3355
NEWPG 3360
NEWPG 3365
NEWPG 3370
NEWPG 3375
NEWPG 3380
NEWPG 3385
NEWPG 3390
NEWPG 3395
NEWPG 3400
NEWPG 3405
NEWPG 3410
NEWPG 3415
NEWPG 3420
NEWPG 3425
NEWPG 3430
NEWPG 3435
NEWPG 3440
NEWPG 3445
NEWPG 3450
NEWPG 3455
NEWPG 3460
NEWPG 3465
NEWPG 3470
NEWPG 3475
NEWPG 3480
NEWPG 3485
NEWPG 3490
NEWPG 3495
NEWPG 3500
NEWPG 3505
NEWPG 3510
NEWPG 3515
NEWPG 3520
NEWPG 3525
NEWPG 3530
NEWPG 3535
NEWPG 3540
NEWPG 3545
NEWPG 3550
NEWPG 3555
NEWPG 3560
NEWPG 3565
NEWPG 3570
NEWPG 3575
NEWPG 3580
NEWPG 3585
NEWPG 3590
NEWPG 3595
NEWPG 3600
NEWPG 3605
NEWPG 3610
NEWPG 3615
NEWPG 3620
NEWPG 3625
NEWPG 3630
NEWPG 3635
NEWPG 3640
NEWPG 3645
NEWPG 3650
NEWPG 3655
NEWPG 3660
NEWPG 3665
NEWPG 3670
NEWPG 3675
NEWPG 3680
NEWPG 3685
NEWPG 3690
NEWPG 3695
NEWPG 3700
NEWPG 3705
NEWPG 3710
NEWPG 3715
NEWPG 3720
NEWPG 3725
NEWPG 3730
NEWPG 3735
NEWPG 3740
NEWPG 3745
NEWPG 3750
NEWPG 3755
NEWPG 3760
NEWPG 3765
NEWPG 3770
NEWPG 3775
NEWPG 3780
NEWPG 3785
NEWPG 3790
NEWPG 3795
NEWPG 3800
NEWPG 3805
NEWPG 3810
NEWPG 3815
NEWPG 3820
NEWPG 3825
NEWPG 3830
NEWPG 3835
NEWPG 3840
NEWPG 3845
NEWPG 3850
NEWPG 3855
NEWPG 3860
NEWPG 3865
NEWPG 3870
NEWPG 3875
NEWPG 3880
NEWPG 3885
NEWPG 3890
NEWPG 3895
NEWPG 3900
NEWPG 3905
NEWPG 3910
NEWPG 3915
NEWPG 3920
NEWPG 3925
NEWPG 3930
NEWPG 3935
NEWPG 3940
NEWPG 3945
NEWPG 3950
NEWPG 3955
NEWPG 3960
NEWPG 3965
NEWPG 3970
NEWPG 3975
NEWPG 3980
NEWPG 3985
NEWPG 3990
NEWPG 3995
NEWPG 4000
NEWPG 4005
NEWPG 4010
NEWPG 4015
NEWPG 4020
NEWPG 4025
NEWPG 4030
NEWPG 4035
NEWPG 4040
NEWPG 4045
NEWPG 4050
NEWPG 4055
NEWPG 4060
NEWPG 4065
NEWPG 4070
NEWPG 4075
NEWPG 4080
NEWPG 4085
NEWPG 4090
NEWPG 4095
NEWPG 4100
NEWPG 4105
NEWPG 4110
NEWPG 4115
NEWPG 4120
NEWPG 4125
NEWPG 4130
NEWPG 4135
NEWPG 4140
NEWPG 4145
NEWPG 4150
NEWPG 4155
NEWPG 4160
NEWPG 4165
NEWPG 4170
NEWPG 4175
NEWPG 4180
NEWPG 4185
NEWPG 4190
NEWPG 4195
NEWPG 4200
NEWPG 4205
NEWPG 4210
NEWPG 4215
NEWPG 4220
NEWPG 4225
NEWPG 4230
NEWPG 4235
NEWPG 4240
NEWPG 4245
NEWPG 4250
NEWPG 4255
NEWPG 4260
NEWPG 4265
NEWPG 4270
NEWPG 4275
NEWPG 4280
NEWPG 4285
NEWPG 4290
NEWPG 4295
NEWPG 4300
NEWPG 4305
NEWPG 4310
NEWPG 4315
NEWPG 4320
NEWPG 4325
NEWPG 4330
NEWPG 4335
NEWPG 4340
NEWPG 4345
NEWPG 4350
NEWPG 4355
NEWPG 4360
NEWPG 4365
NEWPG 4370
NEWPG 4375
NEWPG 4380
NEWPG 4385
NEWPG 4390
NEWPG 4395
NEWPG 4400
NEWPG 4405
NEWPG 4410
NEWPG 4415
NEWPG 4420
NEWPG 4425
NEWPG 4430
NEWPG 4435
NEWPG 4440
NEWPG 4445
NEWPG 4450
NEWPG 4455
NEWPG 4460
NEWPG 4465
NEWPG 4470
NEWPG 4475
NEWPG 4480
NEWPG 4485
NEWPG 4490
NEWPG 4495
NEWPG 4500
NEWPG 4505
NEWPG 4510
NEWPG 4515
NEWPG 4520
NEWPG 4525
NEWPG 4530
NEWPG 4535
NEWPG 4540
NEWPG 4545
NEWPG 4550
NEWPG 4555
NEWPG 4560
NEWPG 4565
NEWPG 4570
NEWPG 4575
NEWPG 4580
NEWPG 4585
NEWPG 4590
NEWPG 4595
NEWPG 4600
NEWPG 4605
NEWPG 4610
NEWPG 4615
NEWPG 4620
NEWPG 4625
NEWPG 4630
NEWPG 4635
NEWPG 4640
NEWPG 4645
NEWPG 4650
NEWPG 4655
NEWPG 4660
NEWPG 4665
NEWPG 4670
NEWPG 4675
NEWPG 4680
NEWPG 4685
NEWPG 4690
NEWPG 4695
NEWPG 4700
NEWPG 4705
NEWPG 4710
NEWPG 4715
NEWPG 4720
NEWPG 4725
NEWPG 4730
NEWPG 4735
NEWPG 4740
NEWPG 4745
NEWPG 4750
NEWPG 4755
NEWPG 4760
NEWPG 4765
NEWPG 4770
NEWPG 4775
NEWPG 4780
NEWPG 4785
NEWPG 4790
NEWPG 4795
NEWPG 4800
NEWPG 4805
NEWPG 4810
NEWPG 4815
NEWPG 4820
NEWPG 4825
NEWPG 4830
NEWPG 4835
NEWPG 4840
NEWPG 4845
NEWPG 4850
NEWPG 4855
NEWPG 4860
NEWPG 4865
NEWPG 4870
NEWPG 4875
NEWPG 4880
NEWPG 4885
NEWPG 4890
NEWPG 4895
NEWPG 4900
NEWPG 4905
NEWPG 4910
NEWPG 4915
NEWPG 4920
NEWPG 4925
NEWPG 4930
NEWPG 4935
NEWPG 4940
NEWPG 4945
NEWPG 4950
NEWPG 4955
NEWPG 4960
NEWPG 4965
NEWPG 4970
NEWPG 4975
NEWPG 4980
NEWPG 4985
NEWPG 4990
NEWPG 4995
NEWPG 5000
NEWPG 5005
NEWPG 5010
NEWPG 5015
NEWPG 5020
NEWPG 5025
NEWPG 5030
NEWPG 5035
NEWPG 5040
NEWPG 5045
NEWPG 5050
NEWPG 5055
NEWPG 5060
NEWPG 5065
NEWPG 5070
NEWPG 5075
NEWPG 5080
NEWPG 5085
NEWPG 5090
NEWPG 5095
NEWPG 5100
NEWPG 5105
NEWPG 5110
NEWPG 5115
NEWPG 5120
NEWPG 5125
NEWPG 5130
NEWPG 5135
NEWPG 5140
NEWPG 5145
NEWPG 5150
NEWPG 5155
NEWPG 5160
NEWPG 5165
NEWPG 5170
NEWPG 5175
NEWPG 5180
NEWPG 5185
NEWPG 5190
NEW

---

## Page 88

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
-

---

## Page 89

INTERNAL DISTRIBUTION

1. L. L. Anthony
2. R. F. Apple
3. C. F. Baes, Jr.
4. C. E. Bamberger
5. J. T. Bell
6. M. Bender
7. E. S. Bettis
8. D. N. Braski
9. J. Braunstein
10. M. A. Bredig
11. R. B. Briggs
12. C. R. Brinkman
13. H. R. Bronstein
14. A. A. Brooks
15. C. H. Brown
16. J. Brynestad
17. S. Cantor
18-27. J. A. Carpenter
28. H. P. Carter
29. J. A. Carter
30. W. L. Carter
31. B. R. Clark
32. R. E. Clausing
33. E. L. Compere
34. J. A. Conlin
35. W. H. Cook
36. J. H. Cooper
37. R. M. Counce
38. J. S. Crowell
39. F. L. Culler
40. J. M. Dale
41. J. H. DeVan
42. J. R. DiStefano
43. W. P. Eatherly
44-46. J. R. Engel
47. G. G. Fee
48. D. E. Ferguson
49. L. M. Ferris
50. R. H. Fowler
51. L. O. Gilpatrick
52. W. R. Grimes
53. R. H. Guymon
54. W. O. Harms
55. P. N. Haubenreich
56. R. W. Henderson
57. J. R. Hightower, Jr.
58. B. F. Hitch
59. W. R. Huntley
60. C. R. Hyman
61. P. R. Kasten
62. C. W. Kee
63. J. R. Keiser
64. O. L. Keller
65. A. D. Kelmers
66. H. T. Kerr
67. W. R. Laing
68. R. B. Lindauer
69. R. E. MacPherson
70. G. Mamantov
71. D. L. Manning
72. W. R. Martin
73. L. Maya
74. G. T. Mays
75. H. E. McCoy
76. H. F. McDuffie
77. C. J. McHargue
78. H. A. McLain
79. B. McNabb
80. A. S. Meyer
81-85. C. W. Nestor, Jr.
86. M. R. Patterson
87. S. K. Penny
88. F. A. Posey
89. H. Postma
90. C. E. Prince
91. B. E. Prince
92. T. K. Roche
93. M. W. Rosenthal
94. H. C. Savage
95. M. R. Sheldon
96. M. J. Skinner
97. A. N. Smith
98. F. J. Smith
99. I. Spiewak
100. R. A. Strehlow
101. D. J. Strickler
102. J. G. Sullivan
103. O. K. Tallent
104. R. E. Thoma
105. D. B. Trauger
106. T. N. Washburn
107. J. R. Weir
108. G. W. Westley
109. J. C. White

---

## Page 90

110.  G. E. Whitesides
111.  R. P. Wichner
112.  M. K. Wilkinson
113.  J. P. Young
114.  A. Zucker
115-117.  Central Research Library
118.  Document Reference Section
119.  K-25 Library
120-122.  Laboratory Records
123.  Laboratory Records - RC
124-125.  MSRP Director's Office, 4500NM, Rm. 147
126.  ORNL Patent Office
127.  Y-12 Technical Library

EXTERNAL DISTRIBUTION

128.  Research and Technical Support Division, ERDA, Oak Ridge Operations Office, Post Office Box E, Oak Ridge, Tenn.  37830
129.  Director, Reactor Division, ERDA, Oak Ridge Operations Office, Post Office Box E, Oak Ridge, Tenn.  37830
130-131.  Director, Division of Reactor Research and Development, ERDA Washington, DC  20545
132-235.  For distribution as shown in TID-4500 under UC-76, Molten-Salt Reactor Technology