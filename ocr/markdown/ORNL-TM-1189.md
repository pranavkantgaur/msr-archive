# ORNL-TM-1189



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

A TECHNIQUE FOR CALCULATING FREQUENCY RESPONSE AND ITS SENSITIVITY TO PARAMETER CHANGES FOR MULTI-VARIABLE SYSTEMS

T. W. Kerlin and J. L. Lucius*

ABSTRACT

A general method for calculating the frequency response of a dynamic system and the sensitivity of this frequency response to changes in system parameters is described. The development is carried out using the matrix differential equation (or state variable) approach. SFR-1, a computer code prepared to carry out the computations, is described. Two sample problems serve to illustrate the method and the use of the code.

*Oak Ridge Gaseous Diffusion Plant.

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

Contents

<table>
  <tr>
    <th> </th>
    <th>Page</th>
  </tr>
  <tr>
    <td>Introduction</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Frequency Response</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Frequency Response Sensitivity</td>
    <td>9</td>
  </tr>
  <tr>
    <td>The Computer Program</td>
    <td>12</td>
  </tr>
  <tr>
    <td>Input</td>
    <td>13</td>
  </tr>
  <tr>
    <td>Output</td>
    <td>17</td>
  </tr>
  <tr>
    <td>Sample Problems</td>
    <td>18</td>
  </tr>
  <tr>
    <td>Problem 1</td>
    <td>18</td>
  </tr>
  <tr>
    <td>Problem 2</td>
    <td>19</td>
  </tr>
  <tr>
    <td>Conclusions</td>
    <td>23</td>
  </tr>
  <tr>
    <td>References</td>
    <td>30</td>
  </tr>
</table>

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

Introduction: The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied for decades. The problem is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for all instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions to the TSP in a reasonable amount of time.

One of the most popular heuristic approaches to solving the TSP is the genetic algorithm (GA). GAs are a type of evolutionary algorithm that use principles of natural selection and genetic recombination to search for optimal solutions to optimization problems. In a GA, the solution space is represented as a population of candidate solutions, each of which is evaluated using a fitness function. The fitness function determines the quality of each solution, and the GA uses this information to guide the search process.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

Representation: In our approach, we represent each candidate solution as a permutation of the cities. This representation is similar to the representation used in many other genetic algorithm variants for the TSP, but we introduce a new way of encoding the permutation. Instead of using a simple integer representation, we use a binary representation that encodes the permutation as a sequence of bits. This representation allows us to use genetic operators such as crossover and mutation in a more efficient and effective way.

Fitness Function: The fitness function is a crucial component of any genetic algorithm, as it determines the quality of each solution and guides the search process. In our approach, we use a new fitness function that is based on the concept of "local optima". A local optimum is a solution that is better than all of its neighbors in the solution space. Our fitness function encourages the algorithm to explore regions of the search space that contain local optima, as these regions are likely to contain high-quality solutions to the TSP.

Search Process: The search process in our genetic algorithm consists of several steps. First, we initialize a population of candidate solutions using a random or heuristic method. Then, we evaluate the fitness of each solution in the population using our new fitness function. Next, we use genetic operators such as crossover and mutation to create new candidate solutions. Finally, we select the best solutions from the population for the next generation, based on their fitness values.

Results: We compare our genetic algorithm approach to several well-known genetic algorithm variants for the TSP, including the classical GA, the elitist GA, and the steady-state GA. We use a set of benchmark instances from the TSPLIB library to evaluate the performance of our approach. Our results show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. For example, on the TSPLIB instance "kroA100", our approach finds a solution with a cost of 10,122, which is within 1% of the optimal solution. In contrast, the classical GA finds a solution with a cost of 10,123, which is within 0.01% of the optimal solution.

Conclusion: In this paper, we have proposed a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We have compared our approach to several well-known genetic algorithm variants and shown that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

---

## Page 5

Introduction

Techniques for determining the frequency response of multi-variable dynamic systems are well known; and several computer codes have been prepared which are useful for calculating nuclear power reactor frequency response.1,2 The frequency response is usually determined for the system at the design condition and at several off-design conditions to determine the sensitivity of the results to changes in system parameters. This sensitivity information can be useful in re-design of dynamically unsatisfactory systems and in determination of necessary tolerances in design specifications to insure suitable dynamic behavior at lowest cost. Sensitivity information can also provide a deeper understanding of system dynamic characteristics to the system analyst and can help in matching experimental and theoretical results.

This report presents a technique for determining the frequency response of multi-variable systems. In addition, the sensitivities to system parameters can be determined directly. A computer code for carrying out the calculation is described and numerical results are shown for sample problems.

Frequency Response

The system equation for a linear, autonomous, lumped parameter system may be written:

\[
\frac{d\mathbf{z}}{dt} = A\mathbf{z} + \mathbf{f} \tag{1}
\]

where

z = the response vector,

t = time,

A = the system matrix (the elements are the usual coefficients in the differential equations),

f = the disturbance vector.

Eq. (1) is usually called the state variable representation of the system. In Eq. (1), it is assumed that the dependent variables are written as perturbations around an equilibrium point. This implies that all the

---

## Page 6

initial conditions are zero when the equation is Laplace transformed.
The Laplace transform of (1) is then given by the following equation:

\[
[A - sI] \overline{z} = -\overline{f} ,
\]

where
I = unit diagonal matrix,
s = Laplace transform parameter,
\(\overline{z}\) = Laplace transform of \(z\),
\(\overline{f}\) = Laplace transform of \(f\).

Cramer's rule can be used to write the formal solution of (2):

\[
\overline{z}_i = \frac{B_i}{|A - sI|}
\]

where
\(\overline{z}_i\) = i\textsuperscript{th} component of \(\overline{z}\),
\(B_i\) = determinant of \([A - sI]\) with the i\textsuperscript{th} column replaced by \(-\overline{f}\).

In general, a transfer function expresses the relationship between an independent variable and some dependent variable. The independent variable appears as a factor in the disturbance vector, \(f\), on the right hand side of the system equation. Thus, \(\overline{f}\) may be written as follows:

\[
\overline{f} = \overline{\rho} g
\]

where
\(\overline{\rho}\) = Laplace transform of the selected independent variable - a scalar,
\(g\) = a vector of coefficients.

Use Eq. (4) with (3) to give

\[
G = \frac{\overline{z}_i}{\overline{\rho}} = \frac{C_i}{|A - sI|}
\]

where
\(G\) = transfer function between the independent variable, \(\rho\), and the dependent variable, \(z_i\),
\(C_i\) = determinant of \([A - sI]\) with the i\textsuperscript{th} column replaced by \(-g\).

---

## Page 7

For nuclear reactor applications, the selected independent variable is most often reactivity, and the selected dependent variable is most often the neutron flux or a temperature at some point in the system.

The transfer function in Eq. (5) may be used to give the frequency response. For this, the Laplace transform variable, s, is replaced by \( j\omega \), where \( j = \sqrt{-1} \) and \( \omega \) = the frequency of the perturbation. Thus, the transfer function becomes a complex quantity:

\[
G = \alpha + j\beta .
\]

The appearance of G in the complex plane is shown in Fig. 1. It is common to characterize G by a magnitude, M, and a phase angle, \( \theta \). These are given by:

\[
M = \sqrt{\alpha^2 + \beta^2} ,
\]

\[
\theta = \tan^{-1} \frac{\beta}{\alpha} .
\]

The variation of M and \( \theta \) as a function of the frequency, \( \omega \), is called the frequency response of the system.

A number of approaches are possible for solving Eq. (5). The most obvious is to form the numerator and denominator determinants and to numerically evaluate these determinants in complex arithmetic. Another approach is to transform the determinants into polynomials in s.\(^{1,2}\) This has the advantage that evaluation for numerous frequencies (\( \omega = - js \)) does not require re-evaluation of the determinants. The choice, then, is whether to perform the bulk of the computation in finding the polynomial or in evaluating the determinants. The preference seems to have been for the polynomial method in most previous calculations. This was done because the polynomial methods were sufficiently faster than direct determinant solutions to offset two difficulties characteristic of polynomial methods: the accurate calculation of the coefficients of the polynomial is a difficult numerical problem, and the complex relation between the basic system parameters and the coefficients of the polynomials complicates calculation of the effect of changes in the parameters.

---

## Page 8

ORNL DWG. 65-7607

Im(G)

Re(G)

|G|

θ

α

β

Fig. 1. Appearance of G in the Complex Plane

---

## Page 9

In this study the desire to determine the effect of changes in system parameters on the frequency response dictated the use of direct calculation of the determinants. In contrast to the polynomial methods, it is easy to keep track of the system parameters and to determine their effect on the frequency response. It was also found that direct calculation of the determinants for calculating the frequency response alone is inexpensive on large digital computers unless the matrix is quite large. The running time for a FORTRAN IV Gaussian elimination scheme\(^3\) on the IBM 7090 has been found to be given by:

\[
T = 0.028\ n^{1.9},
\]

where

T = running time (seconds/frequency calculated),
n = order of the matrix.

If it is assumed that about 25 points are needed to define the frequency response, then the running time is given approximately in Table 1.

Table 1. Approximate IBM 7090 Running Time for Direct Frequency Response Calculation

<table>
  <tr>
    <th>Order of Matrix</th>
    <th>Running Time (min)</th>
  </tr>
  <tr>
    <td>10</td>
    <td>1</td>
  </tr>
  <tr>
    <td>20</td>
    <td>3.4</td>
  </tr>
  <tr>
    <td>30</td>
    <td>7.3</td>
  </tr>
  <tr>
    <td>40</td>
    <td>12.5</td>
  </tr>
  <tr>
    <td>50</td>
    <td>19.5</td>
  </tr>
  <tr>
    <td>60</td>
    <td>27.9</td>
  </tr>
</table>

Frequency Response Sensitivity

It is frequently valuable to know what changes in the frequency response will occur if certain of the system parameters should change. It would be desirable to get this information without recalculating the

---

## Page 10

whole frequency response repeatedly. A technique for accomplishing this is given in this section.

First, rewrite Eq. (5) as shown below:

\[
G = \frac{N}{|A - sI|} = \frac{N}{D}.
\]

Now differentiate Eq. (9) with respect to an element, \( a_{ij} \), of the system matrix, A,

\[
\frac{\partial G}{\partial a_{ij}} = \frac{1}{D} \left( \frac{\partial N}{\partial a_{ij}} - \frac{N}{D} \frac{\partial D}{\partial a_{ij}} \right).
\]

Equation (10) gives the sensitivity of the frequency response to changes in the elements of the system matrix. The derivatives on the right side of Eq. (10) are easily calculated. It can be shown\(^4\) that the derivative of a determinant of a matrix with respect to one of its elements is the cofactor of that element in the matrix. Thus we get:

\[
\frac{\partial G}{\partial a_{ij}} = \frac{1}{D} [\eta_{ij} - G \gamma_{ij}],
\]

where

\[
\eta_{ij} = \text{cofactor of } a_{ij} \text{ in the numerator matrix, } N,
\]
\[
\gamma_{ij} = \text{cofactor of } a_{ij} \text{ in the denominator matrix, } D.
\]

It is also necessary to convert the G sensitivity into magnitude sensitivity and phase sensitivity. First, since \( a_{ij} \) is real, we can write:

\[
\frac{\partial G}{\partial a_{ij}} = \frac{\partial \alpha}{\partial a_{ij}} + j \frac{\partial \beta}{\partial a_{ij}}.
\]

Thus the real and imaginary parts of the solution given by Eq. (11) are actually \( \partial \alpha / \partial a_{ij} \) and \( \partial \beta / \partial a_{ij} \). From the definitions of M and \( \theta \), it is clear that the following relations exist:

\[
\frac{\partial M}{\partial a_{ij}} = \frac{\alpha \frac{\partial \alpha}{\partial a_{ij}} + \beta \frac{\partial \beta}{\partial a_{ij}}}{\sqrt{\alpha^2 + \beta^2}}.
\]

---

## Page 11

\[
\frac{\partial \theta}{\partial a_{ij}} = \frac{\alpha \frac{\partial \beta}{\partial a_{ij}} - \beta \frac{\partial \alpha}{\partial a_{ij}}}{\alpha^2 + \beta^2} .
\]
(14)

Equations (11) through (14) are adequate for finding the sensitivities to matrix element changes. However, these matrix elements are made up of algebraic combinations of basic system parameters. The same system parameters frequently occur in several matrix elements. It is desirable to find the sensitivities to system parameter changes as well as the sensitivities to matrix element changes. This can easily be done using Eqs. (15) and (16):

\[
\frac{\partial M}{\partial x_\ell} = \sum_{ij} \frac{\partial M}{\partial a_{ij}} \frac{\partial a_{ij}}{\partial x_\ell}
\]
(15)

\[
\frac{\partial \theta}{\partial x_\ell} = \sum_{ij} \frac{\partial \theta}{\partial a_{ij}} \frac{\partial a_{ij}}{\partial x_\ell} ,
\]
(16)

where

\( x_\ell = \) the \( \ell \)th system parameter.

The quantities \( \partial a_{ij}/\partial x_\ell \) are known since the algebraic relations between matrix elements and system parameters must be known from the analytical description of the system.

A special feature of the numerator determinant, N, should be noted. The column whose elements consist of the disturbance vector, g, clearly do not depend on the matrix elements, \( a_{ij} \). Thus \( \partial N/\partial a_{ij} \) does not contain a contribution from the column replaced by g. However, g can depend on the system parameters. Thus \( \partial N/\partial x_\ell \) may have a non-zero contribution from the column of the matrix whose components are the components of g. Thus the complete equations are:

\[
\frac{\partial M}{\partial x_\ell} = \sum_{ij} \frac{\partial M}{\partial a_{ij}} \frac{\partial a_{ij}}{\partial x_\ell} + \sum_k \frac{\partial M}{\partial g_k} \frac{\partial g_k}{\partial x_\ell}
\]
(17)

---

## Page 12

\[
\frac{\partial \theta}{\partial x_l} = \sum_{i,j} \frac{\partial \theta}{\partial a_{i,j}} \frac{\partial a_{i,j}}{\partial x_l} + \sum_k \frac{\partial \theta}{\partial g_k} \frac{\partial g_k}{\partial x_l}
\] (18)

The procedures for finding \( \partial M / \partial g_k \) and \( \partial \theta / \partial g_k \) are similar to those for finding \( \partial M / \partial a_{i,j} \) and \( \partial \theta / \partial a_{i,j} \). Since \( g_k \) appears only in \( N \),

\[
\frac{\partial G}{\partial g_k} = \frac{1}{D} \frac{\partial N}{\partial g_k},
\] (19)

where

\[
\frac{\partial N}{\partial g_k} = \text{negative of the cofactor of the element in } N \text{ containing } g_k.
\]

From the definitions of \( M \) and \( \theta \), it is clear that

\[
\frac{\partial M}{\partial g_k} = \frac{\alpha \frac{\partial \alpha}{\partial g_k} + \beta \frac{\partial \beta}{\partial g_k}}{\sqrt{\alpha^2 + \beta^2}}
\] (20)

\[
\frac{\partial \theta}{\partial g_k} = \frac{\alpha \frac{\partial \beta}{\partial g_k} - \beta \frac{\partial \alpha}{\partial g_k}}{\sqrt{\alpha^2 + \beta^2}}
\] (21)

where

\[
\frac{\partial \alpha}{\partial g_k} = \text{real part of } \frac{\partial G}{\partial g_k},
\]

\[
\frac{\partial \beta}{\partial g_k} = \text{imaginary part of } \frac{\partial G}{\partial g_k}.
\]

The Computer Program

A computer program called SFR-1 (Sensitivity of the Frequency Response) was prepared for the IBM 7090. The computer code is provided with the system matrix, \( A \) (59 x 59 or smaller), and the disturbance vector, \( g \). For specified values of \( \omega \), the code calculates the frequency response using Eq. (5) and \( s = j \omega \). Equations (7) and (8) are used to

---

## Page 13

give the magnitude and phase. The determinants in Eq. (5) are calculated in complex arithmetic using a Gaussian elimination scheme with partial pivoting\(^3\) (obtained from R. E. Funderlic of Oak Ridge Gaseous Diffusion Plant). The code also can calculate the sensitivities to matrix element changes using Eqs. (11), (13), and (14). The sensitivities to the system parameters are calculated using Eqs. (17) and (18). The method for providing the algebraic relationships between the matrix elements and the system parameters are given below in the section on input.

Input

The input to SFR-1 is short and simple. The only section requiring extensive explanation is the algebra table. The algebra table serves to establish the relationship between matrix elements and system parameters and the relationship between elements of the disturbance vector and system parameters. In general, each matrix element or disturbance vector element is made up of a sum of terms, each of which is an algebraic combination of various system parameters:

\[
a_{ij} = Z_1^{p_1} x_1^{p_2} x_2^{p_3} \ldots x_n^{p_n} + Z_2^{q_1} x_1^{q_2} x_2^{q_3} \ldots x_n^{q_n} + \ldots
\]

or.

\[
a_{ij} = \sum_{m=1}^M Z_m \prod_{q=1}^I x_q^{p_{qm}},
\]

where

\( Z_m \) = a constant,
\( p_{qm} \) = exponent of the q\(^{th}\) factor in the m\(^{th}\) term,
\( m \) = the number of the term,
\( q \) = index on the system parameter,
\( M \) = the number of terms,
\( I \) = the number of factors in term m.

---

## Page 14

For instance if

\[
a_{8,9} = 2\ x_1^2\ x_3^8\ x_4^{-1} + 4.2\ x_1^{-2}\ x_2^3\ x_4^{1.8}
\]

we could express \( a_{8,9} \) in tabular form as:

<table>
  <tr>
    <th rowspan="2">i</th>
    <th rowspan="2">j</th>
    <th rowspan="2">m</th>
    <th rowspan="2">Z_m</th>
    <th colspan="4">Coefficient of x</th>
  </tr>
  <tr>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
  </tr>
  <tr>
    <td>8</td>
    <td>9</td>
    <td>1</td>
    <td>2.0</td>
    <td>2.0</td>
    <td>0.8</td>
    <td>-1.0</td>
    <td></td>
  </tr>
  <tr>
    <td>8</td>
    <td>9</td>
    <td>2</td>
    <td>4.2</td>
    <td>-2.0</td>
    <td>3.0</td>
    <td>1.8</td>
    <td></td>
  </tr>
</table>

A table of this type appears in the SFR input. The information in this table is also used by SFR-1 to calculate the derivatives shown in Eqs. (15-18). The general rule for differentiating terms of this type leads to

\[
\frac{\partial a_{ij}}{\partial x_l} = \sum_{m=1}^M Z_m P_{lm} \prod_{q=1}^I \left( \frac{x_{qm}}{x_l} \right)^{\delta_l^q}
\]

where
\[
\delta_l^q = 1 \text{ if } x_l \text{ appears in the } m^{\text{th}} \text{ term}
\]
\[
0 \text{ if } x_l \text{ does not appear in the } m^{\text{th}} \text{ term}
\]

The detailed description of the input is given below:
Type 1:
  Title card.
Type 2:

<table>
  <tr>
    <th>Column</th>
    <th>1-5</th>
    <th>6-10</th>
    <th>11-15</th>
    <th>16-20</th>
    <th>21-25</th>
    <th>26-30</th>
  </tr>
  <tr>
    <th>Format</th>
    <td>I5</td>
    <td>I5</td>
    <td>I5</td>
    <td>I5</td>
    <td>I5</td>
    <td>I5</td>
  </tr>
  <tr>
    <th>Input</th>
    <td>N</td>
    <td>NOW</td>
    <td>NCTS</td>
    <td>NOXI</td>
    <td>KIPD</td>
    <td>NOFV</td>
  </tr>
</table>

---

## Page 15

where

N      = order of the system matrix,
NOW   = number of frequencies to be calculated,
NCTS  = number of different columns to be replaced by the disturbance vector,
NOXI  = number of system parameters being considered,
KIPD  = derivative option. If KIPD is positive, SFR calculates the frequency response only. If KIPD is zero or negative, SFR calculates the frequency response and the sensitivities,
NOFV  = row number of the last non-zero entry in the disturbance vector if the disturbance vector is specified in Type 3 input. If the disturbance vector is specified in the algebra table (Type 5 input), NOFV is omitted.

Type 3:

<table>
  <tr>
    <th>Column</th>
    <th>1-10</th>
    <th rowspan="3">Repeat, 7 per card</th>
  </tr>
  <tr>
    <th>Format</th>
    <th>7E10.4</th>
  </tr>
  <tr>
    <th>Input</th>
    <th>C_i</th>
  </tr>
</table>

where

C_i = components of the disturbance vector

Note: Type 3 cards are omitted if all components of the disturbance vector are calculated from the algebra table (Type 5 input).

Type 4:

<table>
  <tr>
    <th>Column</th>
    <th>1-10</th>
    <th rowspan="3">Repeat, 7 per card</th>
  </tr>
  <tr>
    <th>Format</th>
    <th>7E10.4</th>
  </tr>
  <tr>
    <th>Input</th>
    <th>x_{\ell}</th>
  </tr>
</table>

---

## Page 16

where

\( x_j \) = value of the system parameter, values are listed sequentially starting with \( x_1 \).

Note: Omit Type 4 cards if NOXI = 0.

Type 5:

<table>
  <tr>
    <th>Column</th>
    <th>1-2</th>
    <th>3-4</th>
    <th>5-6</th>
    <th>7-16</th>
    <th>17-23</th>
    <th>24-30</th>
    <th>31-37</th>
    <th>38-44</th>
    <th>45-51</th>
    <th>52-58</th>
    <th>59-65</th>
    <th>66-72</th>
  </tr>
  <tr>
    <th>Format</th>
    <td>I2</td>
    <td>I2</td>
    <td>I2</td>
    <td>E10.5</td>
    <td>8F7.2</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <th>Input</th>
    <td>I</td>
    <td>J</td>
    <td>m</td>
    <td>Z</td>
    <td>P</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

where

I = row number of matrix element if \( I \leq 59 \). If \( I = 60 \), a component of the disturbance vector is being specified,
J = column number of matrix element if \( I \leq 59 \). If \( I = 60 \), J is the row of the component of the disturbance vector being specified,
m = number of the term,
Z = constant multiplier of this term,
P = exponent of the system parameter.

Note: End Type 5 cards with a blank card. Omit Type 5 cards if NOXI = 0.
No blank card is used to end Type 5 input if NOXI = 0.

Type 6:

<table>
  <tr>
    <th>Column</th>
    <th>1-2</th>
    <th>Repeat</th>
  </tr>
  <tr>
    <th>Format</th>
    <td>I2</td>
    <td></td>
  </tr>
  <tr>
    <th>Input</th>
    <td>CR</td>
    <td></td>
  </tr>
</table>

where

CR = column number to be replaced by the disturbance vector, NCTS entries should be made.

---

## Page 17

Type 7:

<table>
  <tr>
    <th>Column</th>
    <th>1-5</th>
    <th>6-10</th>
    <th>11-20</th>
    <th rowspan="3">Repeat, three per card</th>
  </tr>
  <tr>
    <th>Format</th>
    <th>I5</th>
    <th>I5</th>
    <th>E10.4</th>
  </tr>
  <tr>
    <th>Input</th>
    <th>I</th>
    <th>J</th>
    <th>a<sub>ij</sub></th>
  </tr>
</table>

where
I = row number,
J = column number
a<sub>ij</sub> = value of element, a<sub>ij</sub>, of the system matrix,

Note: End Type 7 cards with a blank card.
If a matrix element is specified on a Type 7 card and also is calculated from the algebra table, the value from the algebra table will be used.

Type 8:

<table>
  <tr>
    <th>Column</th>
    <th>1-10</th>
    <th rowspan="3">Repeat, seven per card</th>
  </tr>
  <tr>
    <th>Format</th>
    <th>7E10.4</th>
  </tr>
  <tr>
    <th>Input</th>
    <th>ω</th>
  </tr>
</table>

where
ω = frequency for calculation. Specify NOW values.

The FORTRAN listing of the SFR code is available from J. L. Lucius.

Output
The output of SFR is clearly labeled in notation consistent with the notation in previous sections of this report. The first page is a review of input data. It consists of a print-out of the following:
1. Title
2. Input system parameters (x)
3. Algebra table
4. Order of matrix
5. Number of frequencies (ω's)

---

## Page 18

6. Columns to be replaced
7. Frequencies to be calculated
8. System matrix non-zero elements
9. Disturbance vector

The input summary page is followed by the results of the calculation. The results for each specified frequency are shown, one frequency to a page. The print-out is as follows:

1. Frequency
2. Non-zero elements of \( \partial D / \partial a_{ij} \) (see Eq. 10)
3. Magnitude ratio (M) and phase angle (THETA)
4. Column replaced by \( \vec{f} \) vector
5. Values of \( \alpha, \beta, D, \) and \( N \) (see Eqs. 6 and 9)
6. Values of \( \partial N / \partial a_{ij}, \partial D / \partial a_{ij}, \) Re \( \frac{\partial G}{\partial a_{ij}} \), Im \( \frac{\partial G}{\partial a_{ij}} \), \( \frac{\partial M}{\partial a_{ij}} \) and \( \frac{\partial \theta}{\partial a_{ij}} \)
7. Values of \( \partial M / \partial x_{\ell} \) and \( \partial \theta / \partial x_{\ell} \) (see Eqs. 17 and 18).

Sample Problems

Problem 1. The first illustrative problem is a calculation for a second order system.

\[
\frac{dx_1}{dt} = x_2 \tag{24}
\]

\[
\frac{dx_2}{dt} = -x_1 - 0.12x_2 - k \tag{25}
\]

Rewrite these in matrix notation:

\[
\frac{dx}{dt} = Ax + f \tag{26}
\]

\[
x = \begin{bmatrix} x_2 \\ \dot{x}_2 \end{bmatrix} \qquad A = \begin{bmatrix} 0 & 1 \\ -1 & -0.12 \end{bmatrix} \qquad f = \begin{bmatrix} 0 \\ -k \end{bmatrix}
\]

---

## Page 19

The transfer function, \( \overline{x}_1 / \overline{k} \), is given by

\[
\frac{\overline{x}_1}{\overline{k}} = \frac{1}{s^2 + 0.12s + 1}
\]

This is the form of a quadratic lag with a damping ratio of 0.06. This familiar problem was analyzed with SFR-1. The frequency response and the sensitivity of the frequency response to changes in the damping ratio (\( \frac{1}{2} a_{22} \) in the system matrix) were calculated. The sensitivities were used to predict the frequency response when the damping ratio changes from 0.06 to 0.05. Table 2 shows the predicted results and a comparison with exact values. It is clear that the sensitivities provided very reliable information about the effect of changes in the damping ratio in this problem. A copy of the SFR-1 input required for this problem is shown in Table 3.

Problem 2. The second problem is the analysis of a reactor with one group of delayed neutrons and two temperature feedbacks, one prompt and one delayed. The linearized equations are:

\[
\frac{dn'}{dt} = -\frac{\beta}{\ell} n' + \lambda C' + \frac{n_o \alpha_1 T'_1}{\ell} + \frac{n_o \alpha_2 T'_2}{\ell} + \frac{n_o \delta k_{ex}}{\ell}
\] (28)

\[
\frac{dC'}{dt} = \frac{\beta}{\ell} n' - \lambda C' + \frac{n_o \beta \alpha_1 T'_1}{\ell} + \frac{n_o \beta \alpha_2 T'_2}{\ell} + \frac{n_o \beta \delta k_{ex}}{\ell}
\] (29)

\[
\frac{dT'_1}{dt} = \frac{1}{(M C_p)_1} n' - \frac{hA}{(M C_p)_1} T'_1 + \frac{hA}{(M C_p)_1} T'_2
\] (30)

\[
\frac{dT'_2}{dt} = \frac{hA}{(M C_p)_2} T'_1 - \frac{hA}{(M C_p)_2} T'_2
\] (31)

where
n' = deviation in neutron population from the initial condition,
C' = deviation in the precursor concentration from the initial condition,

---

## Page 20

Table 2. Results for Problem 1

<table>
  <tr>
    <th>Frequency (radians/sec)</th>
    <th>Amplitude (damping ratio = 0.06)</th>
    <th>Amplitude Sensitivity</th>
    <th>Predicted Amplitude (damping ratio = 0.05)</th>
    <th>Actual Amplitude (damping ratio = 0.05)</th>
    <th>Percent Error</th>
  </tr>
  <tr><td>0.1</td><td>1.01003</td><td>0.00123646</td><td>1.01005</td><td>1.01005</td><td>0</td></tr>
  <tr><td>0.2</td><td>1.04134</td><td>0.00542026</td><td>1.04145</td><td>1.04144</td><td>0.001</td></tr>
  <tr><td>0.3</td><td>1.09804</td><td>0.0142982</td><td>1.09833</td><td>1.09830</td><td>0.003</td></tr>
  <tr><td>0.4</td><td>1.18854</td><td>0.0322559</td><td>1.18919</td><td>1.18913</td><td>0.005</td></tr>
  <tr><td>0.5</td><td>1.32909</td><td>0.0704339</td><td>1.33050</td><td>1.33038</td><td>0.009</td></tr>
  <tr><td>0.6</td><td>1.55271</td><td>0.161715</td><td>1.55594</td><td>1.55568</td><td>0.017</td></tr>
  <tr><td>0.7</td><td>1.93472</td><td>0.425824</td><td>1.94324</td><td>1.94257</td><td>0.034</td></tr>
  <tr><td>0.8</td><td>2.68339</td><td>1.48192</td><td>2.71310</td><td>2.71163</td><td>0.054</td></tr>
  <tr><td>0.9</td><td>4.57562</td><td>9.31140</td><td>4.76185</td><td>4.75651</td><td>0.112</td></tr>
  <tr><td>0.95</td><td>6.66633</td><td>32.0841</td><td>7.30801</td><td>7.34594</td><td>0.516</td></tr>
  <tr><td>1.0</td><td>8.33333</td><td>69.4444</td><td>9.72219</td><td>10.00000</td><td>2.778</td></tr>
  <tr><td>1.2</td><td>2.15999</td><td>1.71141</td><td>2.19482</td><td>2.19265</td><td>0.099</td></tr>
  <tr><td>1.4</td><td>1.02607</td><td>0.254081</td><td>1.03115</td><td>1.03076</td><td>0.038</td></tr>
  <tr><td>1.6</td><td>0.636225</td><td>0.0791140</td><td>0.637807</td><td>0.637680</td><td>0.020</td></tr>
  <tr><td>1.8</td><td>0.444367</td><td>0.0341156</td><td>0.445049</td><td>0.444994</td><td>0.012</td></tr>
  <tr><td>2.0</td><td>0.332272</td><td>0.0176085</td><td>0.332624</td><td>0.332595</td><td>0.009</td></tr>
  <tr><td>3.0</td><td>0.124874</td><td>0.00210298</td><td>0.124916</td><td>0.124912</td><td>0.003</td></tr>
  <tr><td>5.0</td><td>0.0416537</td><td>0.000216811</td><td>0.0416580</td><td>0.0416576</td><td>0.001</td></tr>
  <tr><td>10.0</td><td>0.0101003</td><td>0.0000123646</td><td>0.010050</td><td>0.010050</td><td>0</td></tr>
</table>

---

## Page 21

TEN COLUMN INPUT

KEYPUNCHING INSTRUCTIONS:
Punch only those cards containing data.

PROBLEM SFR-1 SAMPLE PROBLEM
CODER T. W. Kerlin
DATE 5/6/65
PAGE 1 of 1
REQUEST NO. 2212

<table>
  <tr>
    <th></th>
    <th>10</th>
    <th>20</th>
    <th>30</th>
    <th>40</th>
    <th>50</th>
    <th>60</th>
    <th>70</th>
    <th>80</th>
    <th>REFERENCE</th>
  </tr>
  <tr>
    <td>Type 1<sup>1</sup></td>
    <td>2x2 SAMPLE PROBLEM</td>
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
    <td>Type 2<sup>2</sup></td>
    <td>2</td>
    <td>20</td>
    <td>1</td>
    <td>0</td>
    <td>-1</td>
    <td>2</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Type 3<sup>3</sup></td>
    <td>0.0</td>
    <td>-1.0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Type 4</td>
    <td></td>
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
    <td>Type 5</td>
    <td>0.1</td>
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
    <td>Type 6</td>
    <td></td>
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
    <td>Type 7</td>
    <td>1</td>
    <td>2</td>
    <td>1.0</td>
    <td>2</td>
    <td>2</td>
    <td>-2.0</td>
    <td>2</td>
    <td>2</td>
    <td>-4.22</td>
  </tr>
  <tr>
    <td>BLANK</td>
    <td></td>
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
    <td>Type 8</td>
    <td>.1</td>
    <td>.2</td>
    <td>.3</td>
    <td>.4</td>
    <td>.5</td>
    <td>.6</td>
    <td>.7</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>9</td>
    <td>.8</td>
    <td>.9</td>
    <td>.93</td>
    <td>1</td>
    <td>1.0</td>
    <td>1.2</td>
    <td>1.4</td>
    <td>1.6</td>
    <td></td>
  </tr>
  <tr>
    <td>10</td>
    <td>1.8</td>
    <td>2.0</td>
    <td>3.0</td>
    <td>5.0</td>
    <td>7.0</td>
    <td>10.0</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>11</td>
    <td></td>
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
    <td>12</td>
    <td></td>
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
    <td>13</td>
    <td></td>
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
    <td>14</td>
    <td></td>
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
    <td>15</td>
    <td></td>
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
    <td>16</td>
    <td></td>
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
    <td>17</td>
    <td></td>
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
    <td>18</td>
    <td></td>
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
    <td>19</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

Table 3. Sample Input for Problem 1

---

## Page 22

T_1' = deviation in fuel temperature from the initial condition,
T_2' = deviation in moderator temperature from the initial condition,
β = delayed neutron fraction = 0.0064,
λ = neutron lifetime = 0.5 \times 10^{-4},
λ = precursor decay constant = 0.125,
n_0 = initial neutron population = 10.0,
α_1 = fuel temperature coefficient of reactivity = -0.5 \times 10^{-3},
α_2 = moderator temperature coefficient of reactivity = -0.5 \times 10^{-4},
δk_{ex} = external perturbation in k_{eff}',
(MC_{p})_1 = heat capacity of fuel = 1.5,
(hA) = (heat transfer coefficient) \times (fuel area) = 3.0,
(MC_{p})_2 = heat capacity of moderator = 2.0

The system parameters are identified with specific x_i as shown below for this problem:

x_1 = β = 0.0064
x_2 = λ = 0.00005
x_3 = λ = 0.125
x_4 = n_0 = 10.0
x_5 = α_1 = -0.0005
x_6 = α_2 = -0.00005
x_7 = (MC_{p})_1 = 1.5
x_8 = hA = 3.0
x_9 = (MC_{p})_2 = 2.0

Substitution of these values into Eqs. (28) through (31) yields the following matrix equation:

\[
\frac{dz}{dt} = Az + g\ \delta k_{ex},
\]

where

\[
z = \begin{bmatrix} n' \\ C' \\ T_1' \\ T_2' \end{bmatrix}, \quad A = \begin{bmatrix} -128.0 & 0.125 & -100.0 & -10.0 \\ 128.0 & -0.125 & -0.64 & -0.064 \\ 0.667 & 0 & -2.0 & 2.0 \\ 0 & 0 & 1.5 & -1.5 \end{bmatrix}
\]

---

## Page 23

\[
g = \begin{bmatrix}
2.0 \times 10^5 \\
1.28 \times 10^3 \\
0 \\
0
\end{bmatrix}
\]

The frequency response for problem 2 is shown in Fig. 2. Figure 3 shows the sensitivity of the magnitude of the frequency response to changes in the fuel temperature coefficient of reactivity (\(\alpha_1\)) and the moderator coefficient of reactivity (\(\alpha_2\)). Several observations about the behavior of the system are immediately obtained from the sensitivity plot. At frequencies below 0.1 radians/sec, the effect of changes in the fuel temperature coefficient and the moderator temperature coefficient are the same. However, since the fuel temperature coefficient (\(\alpha_1\)) has a magnitude which is 10 times as large as the magnitude of the moderator coefficient (\(\alpha_2\)), it is clear that the effects of fractional changes in \(\alpha_1\) are 10 times as large as equal fractional changes in \(\alpha_2\). It is also clear that the frequency response is very sensitive to changes in the temperature coefficients in the frequency range, 0.1 to 0.5 radians/sec. Above 0.5 radians/sec the graphite effect is much smaller than the fuel effect until they both diminish to small values at frequencies above 10 radians/sec. These illustrative results are typical of the results obtained in sensitivity analysis of reactor systems. The sensitivity data furnish useful information about the system which can aid in obtaining the essential understanding of the dynamic structure of the system that is needed in analysis, design, and experiment planning.

A copy of the SFR-1 input sheet for this problem is shown in Table 4.

Conclusions

SFR-1 represents a preliminary attempt to obtain frequency response sensitivities along with the usual frequency response data. The use of Cramer's rule was expedient in developing the SFR method and certainly does not represent the most efficient procedure. Nevertheless, the calculations on SFR-1 have proved useful in practical problems\(^5\) and the cost of

---

## Page 24

the calculation has not been excessive. The only numerical difficulty observed has occurred at high frequency where inaccurate sensitivities have been obtained in some problems.

The success with SFR-1 has led to the development of a new computer code which performs the SFR calculation more efficiently. This code has been prepared and is now being tested. The SFR method is also being used to furnish sensitivities to a routine for automatically adjusting the parameters in a theoretical model to fit experimental frequency response data. The method being used is similar to the "learning model" approach used by Margolis and Leondes\(^6\) in adaptive control applications.

---

## Page 25

![Frequency Response for Problem 2 - Magnitude Ratios](https://i.imgur.com/3Q5z5QG.png)

Fig. 2a. Frequency Response for Problem 2 - Magnitude Ratios

---

## Page 26

Phase Shift (degrees)
Frequency (radians/sec)
Fig. 2b. Frequency Response for Problem 2 - Phase Shift

---

## Page 27

\[
\alpha_1 = \text{fuel temperature coefficient of reactivity}
\]
\[
\alpha_2 = \text{moderator temperature coefficient of reactivity}
\]
\[
\frac{\partial M}{\partial \alpha_1}
\]
\[
\frac{\partial M}{\partial \alpha_2}
\]

Fig. 3. Selected Sensitivities from Problem 2 Results.

---

## Page 28

TEN COLUMN INPUT

KEYPUNCHING INSTRUCTIONS:
Punch only those cards containing data.

PROBLEM: SFR-1 SAMPLE PROBLEM
CODER: T. W. Kerlin
DATE: 5/6/65
PAGE: 1 OF 2
REQUEST NO.: 2212

<table>
  <tr>
    <th></th>
    <th>10</th>
    <th>20</th>
    <th>30</th>
    <th>40</th>
    <th>50</th>
    <th>60</th>
    <th>70</th>
    <th>72</th>
    <th>80</th>
    <th>REFERENCE</th>
  </tr>
  <tr>
    <td>Type 1</td>
    <td>4x4 SAMPLE PROBLEM</td>
    <td></td>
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
    <td>Type 2</td>
    <td>4</td>
    <td>19</td>
    <td>1</td>
    <td>9</td>
    <td>-1</td>
    <td>0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Type 4</td>
    <td>0.0664</td>
    <td>0.00005</td>
    <td>0.125</td>
    <td>10.0</td>
    <td>-0.00065</td>
    <td>-0.00025</td>
    <td>1.5</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Type 5</td>
    <td>3.0</td>
    <td>2.0</td>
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
    <td></td>
    <td>0/0/0/1</td>
    <td>-1/0</td>
    <td>1/0</td>
    <td>-1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/0/2/0/1</td>
    <td>1/0</td>
    <td></td>
    <td></td>
    <td>1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/0/3/0/1</td>
    <td>1/0</td>
    <td></td>
    <td>-1/0</td>
    <td>1/0</td>
    <td>1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/0/0/0/1</td>
    <td>1/0</td>
    <td></td>
    <td>-1/0</td>
    <td>1/0</td>
    <td>1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/2/0/2/0/1</td>
    <td>-1/0</td>
    <td></td>
    <td></td>
    <td>1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/2/0/3/0/1</td>
    <td>1/0</td>
    <td></td>
    <td>-1/0</td>
    <td>1/0</td>
    <td>1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/2/0/0/0/1</td>
    <td>1/0</td>
    <td></td>
    <td>-1/0</td>
    <td>1/0</td>
    <td>1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/3/0/1/0/1</td>
    <td>1/0</td>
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
    <td></td>
    <td>0/3/0/3/0/1</td>
    <td>-1/0</td>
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
    <td></td>
    <td>0/3/0/4/0/1</td>
    <td>1/0</td>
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
    <td></td>
    <td>0/4/0/3/0/1</td>
    <td>1/0</td>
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
    <td></td>
    <td>0/4/0/3/0/1</td>
    <td>1/0</td>
    <td></td>
    <td>-1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>0/4/0/4/0/1</td>
    <td>-1/0</td>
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
    <td></td>
    <td>0/4/0/4/0/1</td>
    <td>-1/0</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

Table 4. Sample Input for Problem 2

---

## Page 29

TEN COLUMN INPUT

KEYPUNCHING INSTRUCTIONS:
Punch only those cards containing data.

PROBLEM: SFR-1 SAMPLE PROBLEM
CODER: T.W. Kerlin
DATE: 5/6/65
PAGE: 2 of 2
REQUEST NO.: 2212

<table>
  <tr>
    <th></th>
    <th>10</th>
    <th>20</th>
    <th>30</th>
    <th>40</th>
    <th>50</th>
    <th>60</th>
    <th>70</th>
    <th>80</th>
    <th>REFERENCE</th>
  </tr>
  <tr>
    <td>1</td>
    <td>000101</td>
    <td>1.0</td>
    <td>-1.0</td>
    <td>1.0</td>
    <td>-1.0</td>
    <td>1.0</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>2</td>
    <td>000201</td>
    <td>1.0</td>
    <td>-1.0</td>
    <td>1.0</td>
    <td>-1.0</td>
    <td>1.0</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>3</td>
    <td>Blank Card</td>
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
    <td>Type 6</td>
    <td>01</td>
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
    <td>5</td>
    <td>Blank Card</td>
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
    <td>Type 8</td>
    <td>0001</td>
    <td>0003</td>
    <td>0006</td>
    <td>0.01</td>
    <td>0.03</td>
    <td>0.06</td>
    <td>0.01</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>7</td>
    <td>0.03</td>
    <td>0.06</td>
    <td>1.1</td>
    <td>1.3</td>
    <td>1.6</td>
    <td>1.0</td>
    <td>3.0</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>8</td>
    <td>6.0</td>
    <td>10.0</td>
    <td>30.0</td>
    <td>40.0</td>
    <td>100.0</td>
    <td>100.0</td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>9</td>
    <td></td>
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
    <td>10</td>
    <td></td>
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
    <td>11</td>
    <td></td>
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
    <td>12</td>
    <td></td>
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
    <td>13</td>
    <td></td>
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
    <td>14</td>
    <td></td>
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
    <td>15</td>
    <td></td>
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
    <td>16</td>
    <td></td>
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
    <td>17</td>
    <td></td>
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
    <td>18</td>
    <td></td>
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
    <td>19</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

Table 4. (continued)

---

## Page 30

References

1. S. M. Katz and D. S. St. John, "Lass - An IBM 704 Program for Calculating System Stability," USAEC Report DP-894, Savannah River Laboratory, July, 1964.
2. C. B. Guppy, "Computer Programme for the Derivation of Transfer Functions for Multivariable Systems," United Kingdom Atomic Energy Authority Report AEEW-R189, Winfrith, March 1962.
3. V. N. Faddeeva, Computational Methods of Linear Algebra, Dover Publications, Inc., New York (1959).
4. F. E. Hohn, Elementary Matrix Algebra, The MacMillan Co., New York (1958).
5. S. J. Ball and T. W. Kerlin, "MSRE Stability Analysis," USAEC Report ORNL-TM-1070, Oak Ridge National Laboratory (in preparation).
6. M. Margolis and C. T. Leondes, "On the Theory of Adaptive Control Systems; The Learning Model Approach," pp. 556-563 of Automatic and Remote Control, Proceedings of the First International Congress of the International Federation of Automatic Control, Moscow, 1960, edited by J. F. Coales, J. R. Ragazzini and A. T. Fuller, Butterworths, London (1961).

---

## Page 31

Internal Distribution

1. R. K. Adams
2. C. L. Allen, K-25
3. S. J. Ball
4. S. E. Beall
5. A. A. Brooks, K-25
6. O. W. Burke
7. F. L. Culler
8. A. P. Fraas
9. D. N. Fry
10. S. H. Hanauer
11. P. N. Haubenreich
12-21. T. W. Kerlin
22. B. R. Lawrence
23. J. L. Lucius
24. M. I. Lundin
25. R. N. Lyon
26. H. C. McCurdy
27. A. J. Miller
28. A. M. Perry
29. B. E. Prince
30. C. W. Ricker
31. M. W. Rosenthal
32. D. P. Roux
33. H. W. Savage
34. A. W. Savolainen
35. I. Spiewak
36. R. S. Stone
37. D. B. Trauger
38. G. E. Whitesides, K-25
39. G. D. Whitman
40. ORNL Patent Office
41-42. Central Research Library
43-44. Y-12 Document Reference Section
45-47. Laboratory Records Department
48. Laboratory Records Department, LRD-RC

External Distribution

49-63. Division of Technical Information Extension (DTIE)
64. Research and Development Division, ORO
65-66. Reactor Division, ORO