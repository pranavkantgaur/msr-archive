# ORNL-TM-0380



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

ORNL - TM - 380
COPY NO. - 124
DATE - October 13, 1962

PREDICTION OF EFFECTIVE YIELDS OF DELAYED NEUTRONS IN MSRE

P. N. Haubenreich

ABSTRACT

Equations were developed and calculations were made to determine the effective contributions of delayed neutrons in the MSRE during steady power operation. Nonleakage probabilities were used as the measure of relative importance of prompt and delayed neutrons, and the spatial and energy distributions of the prompt and delayed neutron sources were included in the calculation of these probabilities.

Data which indicate a total yield of 0.0064 delayed neutron per neutron were used to compute total effective yields of 0.0067 and 0.0036 for the MSRE under static and circulating conditions respectively.

The effective fractions for the individual groups of delayed neutrons will be used in future digital calculations of MSRE kinetic behavior.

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

CONTENTS

<table>
  <tr>
    <th> </th>
    <th>Page</th>
  </tr>
  <tr>
    <td>INTRODUCTION</td>
    <td>3</td>
  </tr>
  <tr>
    <td>APPROACH TO THE PROBLEM</td>
    <td>3</td>
  </tr>
  <tr>
    <td>DERIVATION OF EQUATIONS</td>
    <td>7</td>
  </tr>
  <tr>
    <td>Steady-State Concentrations of Precursors</td>
    <td>7</td>
  </tr>
  <tr>
    <td>Normalized Source Distributions</td>
    <td>9</td>
  </tr>
  <tr>
    <td>Expansion of Sources in Series Form</td>
    <td>10</td>
  </tr>
  <tr>
    <td>Fraction Emitted in the Core</td>
    <td>11</td>
  </tr>
  <tr>
    <td>Effective Fraction in Noncirculating System</td>
    <td>12</td>
  </tr>
  <tr>
    <td>RESULTS OF MSRE CALCULATIONS</td>
    <td>13</td>
  </tr>
  <tr>
    <td>APPENDIX</td>
    <td>18</td>
  </tr>
  <tr>
    <td>Expressions for Nonleakage Probabilities</td>
    <td>18</td>
  </tr>
  <tr>
    <td>Data for MSRE Calculations</td>
    <td>21</td>
  </tr>
  <tr>
    <td>MSRE Dimensions</td>
    <td>21</td>
  </tr>
  <tr>
    <td>Precursor Yields and Half-Lives</td>
    <td>21</td>
  </tr>
  <tr>
    <td>Neutron Energies and Ages</td>
    <td>23</td>
  </tr>
  <tr>
    <td>Neutron Diffusion Length</td>
    <td>24</td>
  </tr>
  <tr>
    <td>Nomenclature</td>
    <td>24</td>
  </tr>
</table>

---

## Page 4

INTRODUCTION

The kinetics of the fission chain reaction in a circulating-fuel reactor are influenced by the transport of the delayed neutron precursors. This fact makes a rigorous treatment quite complicated.1,2 The approach generally followed is to drop the transport term from the precursor equation (making the kinetics equations identical with those for stationary reactors) and make an approximate allowance for the precursor transport by replacing the delayed neutron fractions, \( \beta_1 \), with "effective" values, \( \beta_1^* \). This approximation is used in ZORCH, the computer program recently developed for analysis of the kinetics of the MSRE.3

The purpose of the work reported here is to obtain values for \( \beta_1^* \) to be used in the MSRE analyses.

APPROACH TO THE PROBLEM

The importance of delayed neutrons is enhanced in fixed-fuel reactors because the energy spectra of the delayed neutrons lie at much lower energies than that of the prompt neutrons. The differences in energy spectra make the delayed neutrons more valuable because they are less likely to escape from the reactor in the course of slowing down to thermal energies. This effect is, of course, also present in circulating-fuel reactors. Of greater importance, however, in these reactors is the spatial distribution of the delayed neutron sources. Many of the delayed neutrons are emitted outside the core and contribute nothing to the chain reaction. Furthermore, those delayed neutrons which are emitted in the core are, on the average, produced nearer to the edges of the core than are the prompt neutrons, which tends to further reduce the contribution of a particular group of delayed neutrons.

1 J. A. Fleck, Jr., Kinetics of Circulating Reactors at Low Power, Nucleonics 12, No. 10, 52-55 (1954).

2 B. Wolfe, Reactivity Effects Produced by Fluid Motion in a Reactor Core, Nuclear Sci. and Eng. 13, 80-90 (1962).

3 C. W. Nestor, Jr., ZORCH, an IBM-7090 Program for Analysis of Simulated MSRE Power Transients With a Simplified Space-Dependent Kinetics Model, ORNL TM -345 (Sept. 18, 1962).

---

## Page 5

The contribution of delayed neutrons during a power transient in a circulating-fuel reactor is affected by the continual change in the shape of the spatial source distribution. Thus the use of an "effective" fraction for a delay group in analyzing such transients is, in itself, an approximation. If this approximation is made, and a single set of "effective" fractions is to be used in the analysis of a variety of transients, it would seem that the values should be the fractional contributions of the various groups to the chain reaction under steady-state conditions. The problem at hand is to calculate these contributions.

It has been the practice in the analyses of circulating-fuel reactors to take \( \beta_1^* / \beta_1 \) to be just the fraction of the ith group which is emitted inside the core. This implies that the importance of the delayed neutrons is equal to that of the prompt neutrons; which would be true if the increase in importance due to lower source energies exactly offset the decrease due to the distortion of the spatial distribution in the core. The further approximation is usually made in computing the fraction emitted in the core that the precursor production is uniform over the core volume. We shall seek to improve the evaluation of \( \beta_1^* \) by calculating more accurately the spatial distribution of precursors and by taking into account more explicitly the effect of the spatial and energy distributions on the importance of the delayed neutrons.

In a discussion of fixed-fuel reactors, Krasik quotes Hurwitz as defining \( \beta_1^* / \beta_1 \) as "essentially the probability that a delayed neutron of the ith kind will produce a fission divided by the probability that a prompt neutron will produce a fission," and adds that "for a simple reactor this probability is given by the ratio of the nonleakage probabilities of the respective types of neutrons."4 Let us adopt the definition of \( \beta_1^* / \beta_1 \) as the ratio of the nonleakage probabilities. Suppose that the nonleakage probability for prompt neutrons is \( P_{pr} \) and for the delayed neutrons which are actually emitted in the core it is \( P_i \). Of a particular group, only the fraction \( \theta_i \) is emitted in the core so the nonleakage probability for all neutrons of the ith group is \( \theta_i P_i \). Therefore

4 S. Krasik, "Physics of Control," p 8-10 in Nuclear Engineering Handbook, ed. by H. Etherington, McGraw-Hill, New York, 1958.

---

## Page 6

\[
\beta_i^* = \frac{\beta_i \theta_i p_i}{p_{pr}}
\]
(1)

The nonleakage probabilities can be expressed in a simple form if the reactor is treated as a bare, homogeneous reactor. The source of prompt neutrons in the reactor is proportional to the fission rate, which follows closely the shape of the fundamental mode of the thermal neutron flux. In a homogeneous, cylindrical, bare reactor this is:

\[
\phi(r,z) = \phi_0 J_0(2.4\ r/R) \sin(\pi z/H)
\]
(2)

For the prompt neutrons, with this spatial source distribution

\[
p_{pr} = \frac{e^{-B^2 \tau}}{1 + L^2 B^2}
\]
(3)

where

\[
B^2 = \left( \frac{2.405}{R} \right)^2 + \left( \frac{\pi}{H} \right)^2
\]
(4)

The spatial distributions of the delayed neutron sources are not the same as that of the prompt neutrons because of the transport of the precursors in the circulating fuel. The source distributions can be calculated from power distribution, fuel velocities, system volumes, etc. (This is done for a simple cylindrical reactor in the next section.) It is convenient, for the purpose of calculating leakage probabilities, to expand each source function in an infinite series:

\[
s_1(r,z) = \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} A_{1mn} J_0(j_m r/R) \sin(n \pi z/H)
\]
(5)

where \( j_m \) is a root of \( J_0(x) = 0 \). (See Appendix for derivation of nonleakage probabilities.) For neutrons with a source distribution

\[
s_{mn} = A_{mn} J_0(j_m r/R) \sin(n \pi z/H)
\]
(6)

the nonleakage probability is

---

## Page 7

\[
P_{mn} = \frac{e^{-B_{mn}^2 \tau}}{1 + L^2 B_{mn}^2}
\]
(7)

where
\[
B_{mn}^2 = \left( \frac{j_m}{R} \right)^2 + \left( \frac{n \pi}{H} \right)^2
\]
(8)

For the ith group of delayed neutrons, then\(^5\)
\[
P_i = \frac{\sum_m \sum_n A_{imn} f \int_0^R \int_0^H J_0 \left( \frac{j_m r}{R} \right) \sin \left( \frac{n \pi z}{H} \right) \frac{e^{-B_{mn}^2 \tau_i}}{1 + L^2 B_{mn}^2} 2 \pi r \, dr \, dz}{f \int_0^R \int_0^H S_i(r,z) 2 \pi r \, dr \, dz}
\]
(9)

Note that the age, \( \tau_i \), is the appropriate value for neutrons with the source energy distribution of group i.) If \( S_i(r,z) \) is normalized to one fission neutron, then the denominator in (9) is \( \beta_i \theta_i \). Thus, from (1), the numerator in (9) is just \( \beta_i^* P_{i pr} \). The numerator can be integrated to give
\[
\beta_i^* P_{i pr} = 4HR^2 f \sum_{m=1} \sum_{n=1,3..} A_{imn} \frac{J_1(j_m)}{n j_m} \frac{e^{-B_{mn}^2 \tau_i}}{1 + L^2 B_{mn}^2}
\]
(10)

(Only odd values of n remain in the summation because the contribution of all even values of n to the integral is zero.)

The approach we shall follow in calculating effective delayed neutron fractions is then as follows: calculate the steady-state source distributions, \( S_i(r,z) \), in a bare, homogenized approximation of the MSRE core; evaluate the coefficients, \( A_{imn} \); compute \( \beta_i^* \) from (10). By "bare, homogenized approximation" we mean a reactor in which the flux is assumed to vanish at the physical boundary and in which the composition is uniform

\footnotetext{5It is assumed here that the fuel volume fraction, f, is not a function of r. This is also implied in (2) and (3).}

---

## Page 8

so that (2) applies.6 We shall also assume that the fuel velocity is uniform over the entire core.

DERIVATION OF EQUATIONS

Steady-State Concentrations of Precursors

Let us derive the formula for the steady-state concentration of the precursor of a group of delayed neutrons as a function of position in the core.

Begin by considering an elemental volume of fuel as it moves up through a channel in the core. The precursor concentration in the fuel as it moves along is governed by

\[
\frac{dc}{dt} = \beta v \Sigma_p \phi(r,z) - \lambda c
\] (11)

The fuel rises through the channel with a constant velocity v so

\[
\frac{dc}{dz} = \frac{dc}{dt} / \frac{dz}{dt} = \frac{1}{v} \frac{dc}{dt}
\] (12)

With the substitution of (2) and (12), equation (11) becomes

\[
\frac{dc}{dz} = \frac{\beta v \Sigma_p \phi_o}{v} J_0 \left( \frac{2.4r}{R} \right) \sin \frac{\pi z}{H} - \frac{\lambda}{v} c
\] (13)

Along any channel r is constant and at steady state when \( \phi_o \) is not changing, (13) can be integrated to give

\[
c(r,z) = \frac{\beta v \Sigma_p \phi_o J_0 \left( \frac{2.4r}{R} \right)}{\lambda^2 + \left( \frac{\pi v}{H} \right)^2} \left[ \sin \frac{\pi z}{H} - \frac{\pi v}{\lambda H} \left( \cos \frac{\pi z}{H} - e^{-\lambda z/v} \right) \right] + c_o e^{-\lambda z/v}
\] (14)

where \( c_o \) is the concentration in fuel entering the core at \( z = 0 \).

The concentration at the outlet of a channel is given by (14) with \( z = H \).

6 In the actual MSRE core, the flux deviates from (2) because of the depression around the rod thimbles and because the flux does not vanish at the physical edge of the core.

---

## Page 9

\[
c(r, H) = \frac{\beta \nu \Sigma_p \phi_o (1 + e^{-\lambda H/\nu}) J_0 \left( \frac{2.4r}{R} \right)}{\left[ 1 + \left( \frac{\lambda H}{\pi \nu} \right)^2 \right] \frac{\pi \nu}{H}} + c_o e^{-\lambda H/\nu}
\] (15)

The concentration of precursors in the fuel leaving the core is the mixed mean of the streams from all of the channels.

\[
c_1 = \frac{\int_0^R c(r, H) v(r) f(r) 2 \pi r \, dr}{\int_0^R v(r) f(r) 2 \pi r \, dr}
\] (16)

We have assumed that f and v are constant across the core. With this assumption, substitute (15) in (16) and integrate to obtain

\[
c_1 = c_o e^{-\lambda t_c} + \frac{2 \beta \nu \Sigma_p \phi_o t_c (1 + e^{-\lambda t_c}) J_1 (2.405)}{2.405 \pi \left[ 1 + \left( \frac{\lambda t_c}{\pi} \right)^2 \right]}
\] (17)

where \( t_c \) has been substituted for \( H/\nu \). The precursors decay during the time \( t_x \) required for the fuel to pass through the external loop. Thus

\[
c_o = c_1 e^{-\lambda t_x}
\] (18)

Equations (17) and (18) can be solved for \( c_o \).

\[
c_o = \frac{2 \beta \nu \Sigma_p \phi_o t_c (1 + e^{-\lambda t_c}) e^{-\lambda t_x} J_1 (2.405)}{2.405 \pi \left[ 1 + \left( \frac{\lambda t_c}{\pi} \right)^2 \right] \left[ 1 - e^{-\lambda (t_c + t_x)} \right]}
\] (19)

When this is substituted into (14) the desired expression for \( c(r, z) \) is obtained.

---

## Page 10

Normalized Source Distributions

As explained on page 6 it is desirable to normalize the delayed neutron source to one fission neutron so that the integral over the core volume will equal \( \beta \theta \). The rate of neutron production is

\[
N = \int_{V_{fc}} v \Sigma_{f} \phi dV_{fc} = v \Sigma_{f} \phi_{o} \int_{0}^{R} \int_{0}^{H} J_{0} \left( \frac{2.4r}{R} \right) \sin \left( \frac{\pi z}{H} \right) f 2 \pi r dr dz
\] (20)

Assuming, as before, that the fuel volume fraction is not a function of \( r \), integration gives

\[
N = 4HR^{2}f v \Sigma_{f} \phi_{o} J_{1}(2.405)/2.405
\] (21)

for the total rate of neutron production. The normalized source distribution is

\[
S_{i}(r,z) = \lambda_{i} c_{i}(r,z)/N
\] (22)

Substitution of (14), (19) and (21) into (22) gives for each group

\[
s(r,z) = s_{o} e^{-\lambda t_{c} z/H} + \left[ s_{1} \sin \frac{\pi z}{H} - s_{2} \cos \frac{\pi z}{H} + s_{2} e^{-\lambda t_{c} z/H} \right] J_{0} \left( \frac{2.405 r}{R} \right)
\] (23)

where

\[
s_{o} = \beta \frac{(1 + e^{-\lambda t_{c}}) e^{-\lambda t_{x}} (\lambda t_{c}/\pi)}{2 HR^{2}f \left[ 1 + \left( \frac{\lambda t_{c}}{\pi} \right)^{2} \right] \left[ 1 - e^{-\lambda (t_{c} + t_{x})} \right]}
\] (24)

\[
s_{1} = \beta \frac{2.405 (\lambda t_{c}/\pi)^{2}}{4 HR^{2}f \left[ 1 + \left( \frac{\lambda t_{c}}{\pi} \right)^{2} \right] J_{1}(2.405)}
\] (25)

---

## Page 11

\[
s_2 = \beta \frac{2.405 \left( \lambda t_c / \pi \right)}{4 HR^2 f \left[ 1 + \left( \frac{\lambda t_c}{\pi} \right)^2 \right] J_1 (2.405)}
\] (26)

Expansion of Sources in Series Form

For the purpose of calculating the nonleakage probability let us represent \( S(r, z) \) by an infinite series which vanishes at \( z = 0, z = H \) and \( r = R \).

\[
S(r, z) = \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} A_{mn} J_0 (\alpha_m r) \sin (\gamma_n z)
\] (27)

The condition that \( S(r, z) \) vanish at \( r = R \) is satisfied if \( \alpha_m = j_m / R \) where \( j_m \) is the mth root of \( J_0(x) = 0 \). The boundary conditions at the ends are satisfied by \( \gamma_n = n \pi / L \).

Expansion of the functions in (23) gives\footnote{For a discussion of expansion in series of Bessel functions and half-range sine series expansions see, for instance, C. R. Wylie, Jr., *Advanced Engineering Mathematics*, 2d ed., p 432-37 and 253-57, McGraw-Hill, New York, 1960.}

\[
S_0 e^{-\lambda t_c z / L} = \frac{4 S_0}{\pi} \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} \frac{n}{j_m J_1 (j_m)} \left[ \frac{1 + (-1)^{n+1} e^{-\lambda t_c}}{n^2 + \left( \frac{\lambda t_c}{\pi} \right)^2} \right] J_0 \left( \frac{J_m r}{R} \right) \sin \left( \frac{n \pi z}{H} \right)
\] (28)

\[
-S_2 J_0 \left( \frac{2.405 r}{R} \right) \cos \frac{n \pi}{H} = -\frac{2 S_2}{\pi} J_0 \left( \frac{2.405 r}{R} \right) \sum_{n=2}^{\infty} \left[ \frac{1 + (-1)^n}{n^2 - 1} \right] n \sin \frac{n \pi z}{H}
\] (29)

\[
S_2 J_0 \left( \frac{2.405 r}{R} \right) e^{-\lambda t_c z / H} = \frac{2 S_2}{\pi} J_0 \left( \frac{2.405 r}{R} \right) \sum_{n=1}^{\infty} \left[ \frac{1 + (-1)^{n+1} e^{-\lambda t_c}}{n^2 + \left( \frac{\lambda t_c}{\pi} \right)^2} \right] n \sin \frac{n \pi z}{H}
\] (30)

---

## Page 12

Thus for m = 1 and n = 1

\[
A_{11} = \frac{2}{\pi} \left[ S_2 + \frac{2 S_0}{2.405 J_1(2.405)} \right] \frac{1 + e^{-\lambda t_c}}{1 + \left( \frac{\lambda t_c}{\pi} \right)} + S_1
\] (31)

For m = 1 and all n > 1

\[
A_{1n} = \frac{2n}{\pi} \left\{ \left[ S_2 + \frac{2 S_0}{2.405 J_1(2.405)} \right] \frac{1 + (-1)^{n+1} e^{-\lambda t_c}}{n^2 + \left( \frac{\lambda t_c}{\pi} \right)^2} - S_2 \left[ \frac{1 + (-1)^n}{n^2 - 1} \right] \right\}
\] (32)

For m > 1 and all n

\[
A_{mn} = \frac{4 S_0 n}{\pi J_m J_1(J_m)} \left[ \frac{1 + (-1)^{n+1} e^{-\lambda t_c}}{n^2 + \left( \frac{\lambda t_c}{\pi} \right)^2} \right]
\] (33)

Fraction Emitted in the Core

The equations derived in the foregoing sections permit the evaluation of \( \beta_i^* \) without the explicit calculation of \( \theta_i \). Further insight may be obtained by calculating \( \theta_i \), and this can be done most easily by using the relation

\[
\theta = 1 - \frac{Q(c_1 - c_0)}{\beta N}
\] (34)

where Q is the volumetric circulation rate of the fuel. This is given by

\[
Q = \pi R^2 f v
\] (35)

When (35), (21), (19), and (18) are substituted in (34), the result simplifies to

\[
\theta_i = 1 - \frac{1}{2} \left[ \frac{1}{1 + \left( \frac{\lambda_i t_c}{\pi} \right)^2} \right] \left[ \frac{(1 + e^{-\lambda_i t_c})(1 - e^{-\lambda_i t_x})}{1 - e^{-\lambda_i (t_c + t_x)}} \right]
\] (36)

---

## Page 13

It is of interest to compare this relation, which takes into account the spatial distribution of the precursor production, with the relation obtained when the precursor production is assumed to be flat over the core volume. The latter relation is

\[
\zeta_i = 1 - \frac{1}{\lambda_i t_c} \left[ \frac{(1 - e^{-\lambda_i t_c})(1 - e^{-\lambda_i t_x})}{1 - e^{-\lambda_i (t_c + t_x)}} \right]
\] (37)

The digital programs for MSRE kinetics calculations (MURGATROYD and ZORCH) have as an integral part the computation of delayed neutron fractions from precursor yields and decay constants and the reactor residence times, all of which are input numbers. The fraction computed and used for each group is \( \beta_i \zeta_i \) where \( \zeta_i \) is given by equation (37). Therefore, in order to have the kinetics calculations done with \( \beta_i^* \) for the fractions, it is necessary to put in a fictitious value of \( \beta_i \), equal to \( \beta_i^*/\zeta_i \).

Effective Fraction in Noncirculating System

The change in the effective delayed neutron fraction between non-circulating and circulating conditions is a factor in determining control rod requirements.

In the noncirculating core, the source of delayed neutrons has the same shape as the source of prompt neutrons and

\[
\beta_{is}^* = \beta_i \frac{e^{-B_{11}^2 \tau_i}}{e^{-B_{11}^2 \tau_{pr}}}
\] (38)

8P. R. Kasten, Dynamics of the Homogeneous Reactor Test, ORNL-2072 (June 7, 1956).

9C. W. Nestor, Jr., MURGATROYD, An IBM-7090 Program for the Analysis of the Kinetics of the MSRE, ORNL-TM-203 (Apr. 6, 1962).

10C. W. Nestor, Jr., ZORCH, an IBM-7090 Program for Analysis of Simulated MSRE Power Transients with a Simplified Space-Dependent Kinetics Model, ORNL-TM-345 (Sept. 18, 1962).

---

## Page 14

It may also be of interest to compare the magnitudes of the delayed neutron source distributions under static and circulating systems. In the static system

\[
S_{is}(r,z) = \frac{\beta_1 \nu \Sigma_r \phi J_0 \left( \frac{2.4\ r}{R} \right) \sin \left( \frac{\pi z}{H} \right)}{N}
\]

(39)

N is given by (21), and (39) reduces to

\[
S_{is}(r,z) = \frac{\beta_1 2.405}{4HR^2 f J_1(2.405)} J_0 \left( \frac{2.4\ r}{R} \right) \sin \left( \frac{\pi z}{H} \right)
\]

(40)

The same result is obtained if one substitutes \( t_c = t_x = \infty \) in equations 23-26.

RESULTS OF MSRE CALCULATIONS

The equations derived in the preceding section were used in calculations for a simplified model of the MSRE core. (See Appendix for data used.) Results are summarized in Table 1. The table shows that the core residence time, in units of precursor half-lives, ranges from 0.2 for the longest-lived group to 41 for the shortest-lived group. Because of this wide range, the shapes of the delayed neutron sources vary widely. Figure 1 shows axial distributions at the radius where \( J_0(2.4\ r/R) \) has its average value, 0.4318. The source densities were normalized to a production of one fission neutron in the reactor. For the longest-lived group, the \( S_0 \) term, which is flat in the radial direction, is by far the largest. This term is relatively insignificant for groups 3-6. For the very short-lived groups, the \( S_1 \) term predominates, i.e., the shape approaches that of the fission distribution.

Figure 2 shows the twofold effect of circulation in reducing the contribution of the largest group of delayed neutrons. The reduction in the number of neutrons emitted in the core is indicated by the difference in the areas under the curves. The higher leakage probability with the fuel circulating is suggested by the shift in the distribution, which reduces the average distance the neutrons would travel in reaching the outside of the core.

---

## Page 15

<table>
  <tr>
    <th>Group</th>
    <th>t_1/2 (Sec.)</th>
  </tr>
  <tr>
    <td>1</td>
    <td>56</td>
  </tr>
  <tr>
    <td>2</td>
    <td>23</td>
  </tr>
  <tr>
    <td>3</td>
    <td>6.2</td>
  </tr>
  <tr>
    <td>4</td>
    <td>2.3</td>
  </tr>
  <tr>
    <td>5</td>
    <td>0.6</td>
  </tr>
  <tr>
    <td>6</td>
    <td>0.2</td>
  </tr>
</table>

Fig. 1 Delayed Neutron Source Distributions in MSRE Core With Fuel Circulating at 1200 GPM.

---

## Page 16

Fig 2. Comparison of Source Distributions for 23-sec. Group in Static and in Circulating MSRE Core.

---

## Page 17

Table 1. Delayed Neutrons in MSRE

<table>
  <tr>
    <th>Group</th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
  </tr>
  <tr>
    <td>t<sub>1/2</sub> (sec)</td>
    <td>55.7</td>
    <td>22.7</td>
    <td>6.22</td>
    <td>2.30</td>
    <td>0.61</td>
    <td>0.23</td>
  </tr>
  <tr>
    <td>t<sub>c</sub>/t<sub>1/2</sub></td>
    <td>0.17</td>
    <td>0.41</td>
    <td>1.51</td>
    <td>4.07</td>
    <td>15</td>
    <td>41</td>
  </tr>
  <tr>
    <td>t<sub>x</sub>/t<sub>1/2</sub></td>
    <td>0.30</td>
    <td>0.72</td>
    <td>2.64</td>
    <td>7.15</td>
    <td>27</td>
    <td>72</td>
  </tr>
  <tr>
    <td>S<sub>0</sub>/S<sub>1</sub></td>
    <td>65.7</td>
    <td>9.24</td>
    <td>0.30</td>
    <td>3.6 \times 10^{-3}</td>
    <td>9 \times 10^{-10}</td>
    <td>2 \times 10^{-23}</td>
  </tr>
  <tr>
    <td>S<sub>2</sub>/S<sub>1</sub></td>
    <td>27.0</td>
    <td>10.99</td>
    <td>3.01</td>
    <td>1.11</td>
    <td>0.29</td>
    <td>0.11</td>
  </tr>
  <tr>
    <td>\theta<sub>1</sub></td>
    <td>0.364</td>
    <td>0.371</td>
    <td>0.458</td>
    <td>0.709</td>
    <td>0.960</td>
    <td>0.994</td>
  </tr>
  <tr>
    <td>P<sub>i</sub>/P<sub>pr</sub></td>
    <td>0.676</td>
    <td>0.718</td>
    <td>0.868</td>
    <td>0.906</td>
    <td>1.010</td>
    <td>1.031</td>
  </tr>
  <tr>
    <td>\beta<sub>i</sub>*/\beta<sub>i</sub></td>
    <td>0.246</td>
    <td>0.266</td>
    <td>0.398</td>
    <td>0.672</td>
    <td>0.970</td>
    <td>1.025</td>
  </tr>
  <tr>
    <td>t<sub>i</sub></td>
    <td>0.364</td>
    <td>0.370</td>
    <td>0.448</td>
    <td>0.669</td>
    <td>0.906</td>
    <td>0.965</td>
  </tr>
  <tr>
    <td>P<sub>is</sub>/P<sub>pr</sub></td>
    <td>1.055</td>
    <td>1.039</td>
    <td>1.043</td>
    <td>0.948</td>
    <td>1.010</td>
    <td>1.031</td>
  </tr>
  <tr>
    <td>10<sup>4</sup> \beta<sub>i</sub></td>
    <td>2.11</td>
    <td>14.02</td>
    <td>12.54</td>
    <td>25.28</td>
    <td>7.40</td>
    <td>2.70</td>
  </tr>
  <tr>
    <td>10<sup>4</sup> \beta<sub>i</sub>*/\beta<sub>i</sub></td>
    <td>0.52</td>
    <td>3.73</td>
    <td>4.99</td>
    <td>16.98</td>
    <td>7.18</td>
    <td>2.77</td>
  </tr>
  <tr>
    <td>10<sup>4</sup> \beta<sub>is</sub>*/\beta<sub>i</sub></td>
    <td>2.23</td>
    <td>14.57</td>
    <td>13.07</td>
    <td>26.28</td>
    <td>7.66</td>
    <td>2.80</td>
  </tr>
</table>

---

## Page 18

Totals for all six groups taken from Table 1 are listed in Table 2 for ease of comparison.

Table 2. Total Delayed Neutron Fractions in MSRE

<table>
  <tr>
    <th> </th>
    <th> </th>
  </tr>
  <tr>
    <td>Actual yield, \( \sum \beta_i \)</td>
    <td>0.006405</td>
  </tr>
  <tr>
    <td>Effective fraction in static system, \( \sum \beta_{1s}^* \)</td>
    <td>0.006661</td>
  </tr>
  <tr>
    <td>Fraction emitted in core, circulating, \( \sum \beta_i \theta_i \)</td>
    <td>0.003942</td>
  </tr>
  <tr>
    <td>Effective fraction, circulating, \( \sum \beta_i^* \)</td>
    <td>0.003617</td>
  </tr>
</table>

---

## Page 19

APPENDIX

Expressions for Nonleakage Probabilities

It is desired to calculate the probability that a neutron from a distributed source of specified shape and initial energy will be absorbed as a slow neutron in a cylindrical, bare reactor.

Consider the neutrons to be born at energy \( E_{i0} \) with a spatial distribution \( S_i(r,z) \). Use age treatment to describe slowing down, i.e.,

\[
\nabla^2 q(r,z,\tau) = \frac{\partial q}{\partial \tau}(r,z,\tau) \tag{a1}
\]

\[
q(r,z,\tau_{i0}) = S_i(r,z) \tag{a2}
\]

The steady-state equation for the thermalized neutrons is

\[
D \nabla^2 \phi_i(r,z) - \Sigma_a \phi_i(r,z) + q_i(r,z,\tau_{th}) = 0 \tag{a3}
\]

The probability to be calculated is

\[
p_i = \frac{\int_0^R \int_0^H \Sigma_a \phi_i(r,z) 2\pi r \, dr \, dz}{\int_0^R \int_0^H S_i(r,z) 2\pi r \, dr \, dz} \tag{a4}
\]

If (a1) is solved with the condition that q vanish at the boundaries and be finite everywhere inside the reactor, the solution is

\[
q_i = \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} a_{imn} J_0\left(\frac{J_m r}{R}\right) \sin\left(\frac{n \pi z}{H}\right) e^{-B_{mn}^2 (\tau - \tau_{i0})} \tag{a5}
\]

where

\[
B_{mn}^2 = \left(\frac{J_m}{R}\right)^2 + \left(\frac{n \pi}{H}\right)^2 \tag{a6}
\]

It is possible a priori to represent \( S_i(r,z) \) and \( \phi_i(r,z) \) by series

---

## Page 20

\[
s_i(r,z) = \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} A_{imn} J_0 \left( \frac{J_m r}{R} \right) \sin \left( \frac{n \pi z}{H} \right) \tag{a7}
\]
\[
\phi_i(r,z) = \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} F_{imn} J_0 \left( \frac{J_m r}{R} \right) \sin \left( \frac{n \pi z}{H} \right) \tag{a8}
\]
From (a2), (a5), and (a7) it is evident that
\[
a_{imn} = A_{imn} \tag{a9}
\]
And if \( \phi \) is represented by (a8),
\[
D \nabla^2 \phi = - D \sum_{m=1}^{\infty} \sum_{n=1}^{\infty} B_{mn}^2 F_{imn} J_0 \left( \frac{J_m r}{R} \right) \sin \left( \frac{n \pi z}{H} \right) \tag{a10}
\]
Substitute (a5), (a9) and (a10) into (a3). Because of the orthogonality of the functions, one has for each mn
\[
- D B_{mn}^2 F_{imn} - \sum_a F_{imn} + A_{imn} e^{-B_{mn}^2 \tau_i} = 0 \tag{a11}
\]
where, for convenience, \( \tau_{th} - \tau_{io} \) is represented by \( \tau_i \). From (a11)
\[
F_{imn} = \frac{A_{imn}}{\sum_a} \frac{e^{-B_{mn}^2 \tau_i}}{1 + L^2 B_{mn}^2} \tag{a12}
\]
Now one can write
\[
p_i = \frac{\sum_{m=1}^{\infty} \sum_{n=1}^{\infty} A_{imn} \left( \frac{e^{-B_{mn}^2 \tau_i}}{1 + L^2 B_{mn}^2} \right) \int_0^R \int_0^H J_0 \left( \frac{J_m r}{R} \right) \sin \left( \frac{n \pi z}{H} \right) 2 \pi r \, dr \, dz}{\int_0^R \int_0^H s_i(r,z) 2 \pi r \, dr \, dz} \tag{a13}
\]
This is the expression for the nonleakage probability given in the text as equation (9).

Now consider a special case where the neutron source is proportional to the flux, namely the fission neutrons born at the site of the fission.

---

## Page 21

\[
S_i(r,z) = k \Sigma_a \phi_i(r,z)
\] (a14)

If k is not a function of position, insertion of (a14) into (a4) gives
\[
P_i = \frac{1}{k}
\] (a15)

Let us find an expression for k as follows: Substitute (a7) and (a8) for \( S_i \) and \( \phi_i \) in (a14). This results in the relation
\[
A_{imn} = k \Sigma_a F_{imn}
\] (a16)

Substitute this in (a12)
\[
F_{imn} = F_{imn} \frac{k e_{mn}^{-B^2_{mn} \tau_i}}{1 + L^2 B_{mn}^2}
\] (a17)

This is satisfied for all mn for which \( F_{imn} = 0 \). If \( F_{imn} \neq 0 \), it must be that
\[
\frac{k e_{mn}^{-B^2_{mn} \tau_i}}{1 + L^2 B_{mn}^2} = 1
\] (a18)

Because \( B_{mn}^2 \) is, in general, different for each mn, (a18) can only be true for one mn and therefore \( F_{imn} \) must be zero for all but that mn. It can be shown by consideration of the time-dependent neutron equations, that in a reactor free of extraneous sources, the steady-state flux corresponds to the fundamental mode, i.e., \( m = n = 1 \). (See Glasstone and Edlund, 12.37 - 12.41.) Therefore
\[
P_i = \frac{1}{k} = \frac{e_{11}^{-B^2_{11} \tau_i}}{1 + L^2 B_{11}^2}
\] (a19)

This is the expression used in the text as the nonleakage probability for the prompt neutrons.

---

## Page 22

Data for MSRE Calculations

This section presents the data which were used in calculations for the MSRE. It includes dimensions and properties of the reactor and data on delayed neutrons.

MSRE Dimensions

Reactor dimensions which are required are H, R, f, v (or t_c) and t_x.

For R let us use 27.75 in., the inside radius of the INOR-8 can around the core.

Assigning values to H and v is not simple, because the fission distribution extends past the limits of the graphite core into the upper and lower heads. The axial distribution of the fission rate closely follows sin(\pi z/H) where H is 77.7 in. The longest graphite stringers are 68.9 in. long, and the channel region is only 62 in. Further complicating the situation is the fact that outside of the channeled region, the fuel velocity is lower than in the channels (because the volume fraction of fuel is much higher in the end regions). There are also radial variations in the fuel volume fraction and channel velocity. (In the central channels the fuel velocity is over three times the 0.60 ft/sec which is found in more than three-fourths of the channels.) Let us use the following simplifications. Consider the "core" to be bounded by the horizontal planes at the extreme top and the extreme bottom of the graphite. This gives H = 68.9 in. Enclosed by these boundaries is a total volume of 96.4 ft^3, of which 25.0 ft^3 is occupied by fuel. Thus f = 0.259. The residence time of fuel in the "core," at a flow rate of 1200 gpm, is 9.37 sec. The velocity, H/t_c, is 0.61 ft/sec. The total volume of circulating fuel is 69.1 ft^3, for a total circuit time of 25.82 sec. Thus t_x = 25.82 - 9.37 = 16.45 sec.

Precursor Yields and Half-Lives

For yields and half-lives of the delayed neutron groups, let us use the data of Keepin, Wimett and Zeigler for fission of U^{235} by thermal neutrons.11 These are given in Table A-1.

11S. Krasik, "Physics of Control," p. 8-4 in Nuclear Engineering Handbook, ed. by H. Etherington, McGraw-Hill, New York, 1958.

---

## Page 23

Table A-1. Precursor Data

<table>
  <tr>
    <th>Group</th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
  </tr>
  <tr>
    <th>Half-life (sec)</th>
    <td>55.7</td>
    <td>22.7</td>
    <td>6.22</td>
    <td>2.30</td>
    <td>0.61</td>
    <td>0.23</td>
  </tr>
  <tr>
    <th>Decay constant, \( \lambda_i \) (sec\(^{-1}\))</th>
    <td>0.0124</td>
    <td>0.0305</td>
    <td>0.1114</td>
    <td>0.3013</td>
    <td>1.140</td>
    <td>3.010</td>
  </tr>
  <tr>
    <th>Fractional yield, \( 10^4 \beta_i \), (n/10\(^4\)n)</th>
    <td>2.11</td>
    <td>14.02</td>
    <td>12.54</td>
    <td>25.28</td>
    <td>7.40</td>
    <td>2.70</td>
  </tr>
</table>

---

## Page 24

Neutron Energies and Ages

The age of neutrons is given by

\[
\tau = \int_{E}^{E_0} \frac{D}{\xi \Sigma_s} \frac{dE}{E}
\] (a20)

The age of prompt neutrons, which have an initial mean energy of about 2 Mev, is about 292 cm\(^2\) in the MSRE core at 1200°F.12 Let us estimate the age to thermal energy of the delayed neutrons as follows.

\[
\tau = \left( \frac{D}{\xi \Sigma_s} \right)_{av} \int_{E_{th}}^{E_0} \frac{dE}{E} = \left( \frac{D}{\xi \Sigma_s} \right)_{av} \ln \frac{E_0}{E_{th}}
\] (a21)

Therefore use the approximation that

\[
\tau_i \approx \frac{\ln (E_i/E_{th})}{\ln (E_{pr}/E_{th})} \tau_{pr}
\] (a22)

The average energy of thermal neutrons at 1200°F is 0.119 ev.

Goldstein13 reviewed the data on delayed neutron energies and recommended values for the first five groups. His values are given in Table A-2, together with values of \(\tau_i\) calculated from (a22). No experimental values for the mean energy of the shortest-lived group are available, so a value of 0.5 Mev was assumed.

Table A-2. Neutron Energies and Ages to Thermal in MSRE Core

<table>
  <tr>
    <th>Group</th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
    <th>Prompt</th>
  </tr>
  <tr>
    <th>Mean Energy (Mev)</th>
    <td>0.25</td>
    <td>0.46</td>
    <td>0.40</td>
    <td>0.45</td>
    <td>0.52</td>
    <td>0.5</td>
    <td>2.0</td>
  </tr>
  <tr>
    <th>Age, \(\tau_i\) (cm\(^2\))</th>
    <td>256</td>
    <td>266</td>
    <td>264</td>
    <td>266</td>
    <td>269</td>
    <td>268</td>
    <td>292</td>
  </tr>
</table>

12 This number is the ratio D/\(\Sigma\) for fast neutrons calculated by MODRIC, a multigroup diffusion calculation.

13 H. Goldstein, Fundamental Aspects of Reactor Shielding, p 52, Addison-Wesley, Reading, Mass. (1959).

---

## Page 25

Neutron Diffusion Length

In the main body of the MSRE core the square of the diffusion length for thermal neutrons is 210 cm\(^2\). This is for the core at 1200°F, containing fuel with no thorium and about 0.15 mole percent uranium.

Nomenclature

A\(_{imn}\)    coefficients in series expansion of S\(_i\)
a\(_{imn}\)  coefficients in series expansion of a\(_i\)
B\(^2\)     geometric buckling
c          precursor concentration in fuel
c\(_o\)     c entering core
c\(_l\)     mixed mean c leaving core
D          neutron diffusion coefficient
E          neutron energy
E\(_o\)     mean initial E
E\(_{th}\)  thermal E
F\(_{imn}\) coefficient in series expansion of flux
f          volume fraction of fuel in core
H          height of cylindrical core
J\(_0\), J\(_1\)  Bessel functions of the first kind
j\(_m\)    mth root of J\(_0\)(x) = 0
k          neutron multiplication factor
L          neutron diffusion length
N          total rate of neutron production in reactor
P          nonleakage probability
Q          volumetric circulation rate of fuel through core
q          neutron slowing-down density

---

## Page 26

Nomenclature - cont'd

r    radial distance from core axis
r_a  value of r where J_0(2.4r/R) = 0.432.
R    outside radius of cylindrical core
S    neutron source per unit volume of fuel
t_c  residence time of fuel in core
t_x  residence time of fuel in external loop
t_{1/2}  half-life of precursors
v    fuel velocity in core
z    axial distance from bottom of core
\beta_i  fraction of neutrons which belongs to ith group
\beta_i^*  "effective" fraction
\zeta_i  calculated fraction of neutrons of group i which is emitted in core, assuming flat production of precursors
\theta_i  fraction of neutrons of group i which is emitted in core
\lambda  precursor decay constant
\nu    total neutrons produced per fission
\xi    average decrement in log E per collision
\Sigma_a  neutron absorption cross-section
\tau    neutron age
\phi    neutron flux

Subscripts

i    a group of neutrons
pr  prompt neutrons
s    noncirculating system

---

## Page 27

Distribution

1-2. MSRP Director's Office,
    Rm. 219, Bldg. 9204-1
3. G. M. Adamson
4. L. G. Alexander
5. S. E. Beall
6. M. Bender
7. C. E. Bettis
8. E. S. Bettis
9. D. S. Billington
10. F. F. Blankenship
11. A. L. Boch
12. E. G. Bohlmann
13. S. E. Bolt
14. C. J. Borkowski
15. C. A. Brandon
16. F. R. Bruce
17. O. W. Burke
18. S. Cantor
19. T. E. Cole
20. J. A. Conlin
21. W. H. Cook
22. L. T. Corbin
23. G. A. Cristy
24-25. J. L. Crowley
26. F. L. Culler
27. J. H. DeVan
28. R. G. Donnelly
29. D. A. Douglas
30. N. E. Dunwoody
31. J. R. Engel
32. E. P. Epler
33. W. K. Ergen
34. D. E. Ferguson
35. A. P. Fraas
36. J. H. Frye
37. J. H. Frye
38. C. H. Gabbard
39. R. B. Gallaher
40. B. L. Greenstreet
41. W. R. Grimes
42. A. G. Grindell
43. R. H. Guymon
44. P. H. Harley
45. C. S. Harrill
46. P. N. Haubenreich
47. E. C. Hise
48. H. W. Hoffman
49. P. P. Holz
50. L. N. Howell
51. J. P. Jarvis
52. W. H. Jordan
53. P. R. Kasten
54. R. J. Kedl
55. M. T. Kelley
56. M. J. Kelly
57. S. S. Kirslis
58. J. W. Krewson
59. J. A. Lane
60. W. J. Leonard
61. R. B. Lindauer
62. M. I. Lundin
63. R. N. Lyon
64. H. G. MacPherson
65. F. C. Maienschein
66. W. D. Manly
67. E. R. Mann
68. W. B. McDonald
69. H. F. McDuffie
70. C. K. McGlothlan
71. A. J. Miller
72. E. C. Miller
73. R. L. Moore
74. J. C. Moyers
75. T. E. Northup
76. W. R. Osborn
77. P. Patriarca
78. H. R. Payne
79. A. M. Perry
80. W. B. Pike
81. B. E. Prince
82. J. L. Redford
83. M. Richardson
84. R. C. Robertson
85. T. K. Roche
86. M. W. Rosenthal
87. H. W. Savage
88. A. W. Savolainen
89. J. E. Savolainen
90. D. Scott
91. C. H. Secoy
92. J. H. Shaffer
93. M. J. Skinner
94. G. M. Slaughter
95. A. N. Smith
96. P. G. Smith
97. I. Spiewak
98. J. A. Swartout
99. A. Taboada

---

## Page 28

Distribution - cont'd

100. J. R. Tallackson
101. R. E. Thoma
102. D. B. Trauger
103. W. C. Ulrich
104. B. S. Weaver
105. C. F. Weaver
106. B. H. Webster
107. A. M. Weinberg
108. J. C. White
109. L. V. Wilson
110. C. H. Wodtke
111-112. Reactor Division Library
113-114. Central Research Library
115. Document Reference Section
116-118. Laboratory Records
119. ORNL-RC

External

120-121. D. F. Cope, Reactor Division, AEC, ORO
122. H. M. Roth, Division of Research and Development, AEC, ORO
123. F. P. Self, Reactor Division, AEC, ORO
124-138. Division of Technical Information Extension, AEC, ORO
139. W. L. Smalley, AEC, ORO
140. J. Wett, AEC, Washington