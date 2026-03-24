# ORNL-TM-5050



---

## Page 1

On Nuclear Fuel, Mass Balances, Conversion Ratio, Doubling Time and Uncertainty

D. R. Vondy

OAK RIDGE NATIONAL LABORATORY
CENTRAL RESEARCH LIBRARY
DOCUMENT COLLECTION
LIBRARY LOAN COPY
DO NOT TRANSFER TO ANOTHER PERSON
If you wish someone else to see this document, send in name with document and the library will arrange a loan.

OAK RIDGE NATIONAL LABORATORY
OPERATED BY UNION CARBIDE CORPORATION FOR THE ENERGY RESEARCH AND DEVELOPMENT ADMINISTRATION

---

## Page 2

Printed in the United States of America. Available from
National Technical Information Service
U.S. Department of Commerce
5285 Port Royal Road, Springfield, Virginia 22161
Price: Printed Copy $5.00; Microfiche $2.25

This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the Energy Research and Development Administration/United States Nuclear Regulatory Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

---

## Page 3

ORNL/TM-5050

Contract No. W-7405-eng-26

NEUTRON PHYSICS DIVISION

ON NUCLEAR FUEL, MASS BALANCES, CONVERSION RATIO, DOUBLING TIME AND UNCERTAINTY

D. R. Vondy

Date Published: November 1976

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee 37820
operated by
UNION CARBIDE CORPORATION
for the
ENERGY RESEARCH AND DEVELOPMENT ADMINISTRATION

---

## Page 4



---

## Page 5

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
    <td>Conversion Ratio</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Criticality</td>
    <td>7</td>
  </tr>
  <tr>
    <td>Primitive Economic Analysis</td>
    <td>9</td>
  </tr>
  <tr>
    <td>Stable Breeder-Converter Industry</td>
    <td>13</td>
  </tr>
  <tr>
    <td>Doubling Time</td>
    <td>17</td>
  </tr>
  <tr>
    <td>Breeder Industry Economic Benefit</td>
    <td>29</td>
  </tr>
  <tr>
    <td>Defining Nuclear Fuel</td>
    <td>40</td>
  </tr>
  <tr>
    <td>Standard Definitions, Recommendations</td>
    <td>53</td>
  </tr>
  <tr>
    <td>Uncertainty</td>
    <td>55</td>
  </tr>
  <tr>
    <td>Example Effect of Uncertainty on Breeding Ratio</td>
    <td>60</td>
  </tr>
</table>

---

## Page 6

Abstract

This study addresses certain aspects of analysis of performance of and projections for nuclear reactor power plants.

Introduction

There is considerable interest in the performance characteristics of nuclear power plants. Concern over availability of fuel from ore leads directly to emphasis on the development of plants which breed fuel. This discussion addresses several aspects of performance analysis, some of which have received attention in the literature.1-9

Consider an installed nuclear power capacity of N plants designed for an average power level P each and operating at an effective load factor of u (total power level relative to total design power level). The rate of energy generation is given by

\[
\frac{dE}{dt} = uPN .
\]

Given an effective rate of nuclear fuel consumption per unit energy generation, and the fraction useful energy conversion, \( \eta \), the rate of fuel consumption is known,

---

## Page 7

\[
\frac{dF}{dt} = \frac{dF}{ndE} \frac{dE}{dt} = \frac{u}{\eta} \text{PN} \frac{dF}{dE}.
\]
(2)

Here dF/dE refers to the destruction of nuclear fuel per unit energy generated.

The amount of useful energy produced over a time interval T is given by
\[
E_e(T) = \int_0^T \frac{dE}{dt} \, dt = u \text{PNT}.
\]
(3)

The amount of fuel consumed over this period is given by
\[
F(T) = \int_0^T \left[ \frac{dF}{dt} \right] dt = \int_0^T \frac{u}{\eta} \text{PN} \left[ \frac{dF}{dE} \right] dt
\]
\[
F(T) = \frac{u}{\eta} \text{PNT} \frac{dF}{dE} = \frac{E_e}{\eta} \frac{dF}{dE}.
\]
(4)

Mean values of the variables were assumed to be appropriate.

The conversion ratio C is defined as the rate of fuel generation relative to the rate of fuel consumption. Given a consumption of F(T), the production is CF(T), and the difference between generation and consumption is net production,
\[
\Delta F(T) = (C - 1) \ F(T) = (C - 1) \ \frac{E_e}{\eta} \frac{dF}{dE}.
\]
(5)

---

## Page 8

Thus if C < 1, fuel is used, while for C > 1, fuel is produced or bred.

In common terminology, when C > 1, it is called the breeding ratio.

Given a fuel inventory associated with each plant of I, the committed amount of fuel is IN. The net production of fuel, or consumption of it if negative, relative to the committed inventory, is given by

\[
\frac{\Delta F(T)}{IN} = \frac{PT}{I} \frac{u}{\eta} (C - 1) \frac{dF}{dE} .
\] (6)

For C > 1, when this ratio is unity, the amount of fuel produced equals the inventory, and the required time may be interpreted as a doubling time,

\[
T_{di} = \frac{I}{P} \left[ \frac{\eta}{u} \right] \frac{1}{(C - 1) \frac{dF}{dE}} .
\] (7)

Thus the time required to double the inventory is proportional to the inventory and to the energy conversion efficiency, and inversely proportional to the other contributions considered. Note that the factor (C - 1) dF/dE is of basic interest, relative to the fuel inventory. P/I is the power level per unit fuel inventory. Decreasing the energy conversion efficiency reduces the doubling time (but it also increases the energy throw away and seriously affects exposure and power density). A short doubling time is associated with a high load factor.

---

## Page 9

Demand for expanding capacity (new, replacing old plants, or both) can be satisfied by breeder plants. Consider expansion in generating capacity in the form

\[
\frac{dN(t)}{dt} = bN(t) ;
\] (8)

\[
\frac{N(t + T)}{N(t)} = e^{bT} .
\] (9)

Doubling the capacity requires this ratio to double,

\[
e^{bT_{dc}} = 2 ;
\] (10)

\[
T_{dc} = \frac{\ln 2}{\frac{dN(t)}{N(t) dT}} .
\] (11)

This denominator is simply \( \frac{\Delta F(T)}{TIN} \) or \( \frac{1}{T_{di}} \) ;

\[
T_{dc} = T_{di} \ln 2 .
\] (12)

This study is directed at a better understanding of the requirements for analysis by examining the equations for specific situations.

Although the above equations are rather basic, their use can only be rather casual; application is subject to interpretation. The "associated fuel inventory" is not defined. Can conversion ratio be determined adequately from neutron reaction rates? What is fuel? What are the effects of fueling plants discretely and losing material in processing?

---

## Page 10

Does realistic analysis demand more sophisticated formulas? What are the effects of uncertainties?

Conversion Ratio

A basic, generic formulation for the conversion ratio is

\[
C = \frac{\text{Rate of fuel generation}}{\text{Rate of fuel destruction}},
\]

defined at a point in time. A primitive formulation is

\[
C_p = \frac{R_c}{X_f},
\]

where the numerator is the integrated rate of neutron capture (n, no n) in fertile material,

\[
R_c = \int \int \sum N_n(r) \sigma_{c,n}(E) \phi(r,E) dEdr,
\]

where \( N_n(r) \) is the concentration of fertile nuclide n at location r, and \( \phi(r,E) \) is the local neutron flux at energy E, and

\[
X_f = \int \int \sum N_m(r) \sigma_{a,m}(E) \phi(r,E) dEdr,
\]

where the fuel nuclides are indexed m. Special weighting may be applied, as importance by nuclide or by reaction rate type.

The conversion ratio may be expressed as the ratio of two time derivatives,

---

## Page 11

\[
C = \frac{\frac{dF^+}{dt}}{\frac{dF^-}{dt}} \tag{14}
\]

where the superscripts refer to generation (+) and destruction (-).

The conversion ratio may be related to the mass balances for a period of plant operation (fuel exposure). Let \( F_f \) be the amount of fuel supplied (a batch of fuel assemblies or a representative particle of material), and \( F_d \) be the amount of fuel discharged subject to recovery,

\[
F_d = F_f + \int_0^T \left[ \frac{dF^+}{dt} - \frac{dF^-}{dt} \right] dt \tag{15}
\]

and using mean values,

\[
F_d = F_f + \left[ \frac{dF^-}{dt} \right] \int_0^T \left\{ \left[ \frac{dF^+}{dt} \right] - 1 \right\} dt,
\]

\[
F_d = F_f + T \left[ \frac{dF^-}{dt} \right] (C - 1) .
\]

Considering the relationship between the power level and the energy generated, \( dE = Pdt \), the use of mean values yields the more fundamental formulation

\[
F_d = F_f + \frac{E_e}{\eta} \left[ \frac{dF}{dt} \right] (C - 1) \tag{16}
\]

---

## Page 12

An effective conversion ratio may thus be defined from mass balances as

\[
C_e = 1 + \frac{F_d - F_f}{E_e \frac{dF}{dE}}
\]

If the primary use of the reported values for the conversion ratio is for analysis of fuel utilization, then that estimate which best predicts the fuel discharge by Equation 17 is the preferred one. What material is fuel must be decided, as is discussed later. Further, account should be taken of the difference between fuel discharged and fuel recovered for subsequent use.

**Criticality**

A basic requirement for a nuclear plant is that the system be maintained critical (ignoring very short time behavior): the rate of generation of neutrons must equal the total rate of neutron loss. Fortunately the neutron half-life is sufficiently long that decay loss is negligible, leaving the overall neutron balance

\[
k(t) = \frac{\text{Rate of generation}}{\text{Rate of absorption + leakage}} = \frac{G(t)}{X(t) + L(t)} = 1,
\]

where \( L(t) \) is the surface leakage, small for large, reflected reactor cores,

\[
G(t) = \int_r \int_E \sum_n N_n(r) \nu \sigma_{f,n}(E) \phi(r,E) dEdr, \text{ and}
\]
\[
X(t) = \int_r \int_E \sum_n N_n(r) \sigma_{a,n}(E) \phi(r,E) dEdr.
\]

---

## Page 13

Expanding the contributions to the denominator of Equation 18,

\[
G_f = X_f + R_c + X_{fp} + X_c + X_o,
\]

\[
\frac{R_c + X_{fp} + X_c + X_o}{X_f \left[ \frac{G_f}{X_f} - 1 \right]} = 1,
\]

where

\[
G_f = \text{Rate of neutron production}
\]
\[
X_f = \text{Rate of neutron absorption in fuel}
\]
\[
R_c = \text{Rate of neutron capture in fertile material}
\]
\[
X_{fp} = \text{Rate of neutron absorption in fission products}
\]
\[
X_c = \text{Rate of neutron absorption in control rod}
\]
\[
X_o = \text{All other losses.}
\]

Note that \( G_f / X_f \) is an effective eta for the fuel mixture \( (\nu \sigma_f / \sigma_a ) \). In a reactor, this ratio tends to remain constant unless there is a large change in the neutron energy spectrum, except as shift occurs in the fuel mixture.

The power level is nearly proportional to \( G_f \). If there is net fuel consumption, the neutron flux level must increase to maintain the power level; this increases the terms in the numerator requiring control rod removal to reduce \( X_c \). If there is net fuel generation, control rod insertion may be required. As the fission product poisoning increases, approximately linearly with time, control rod absorptions must be reduced

---

## Page 14

for compensation. One objective in design is to reduce this swing, as by partial refueling or by tailoring the loading to improve the behavior.

Of primary interest in fuel utilization analysis is not the conversion ratio but C - 1. Expressing this in the primitive sense

\[
C - 1 = \frac{R_c}{X_f} = \frac{G_f}{X_f} - 2 - \left[ \frac{X_{pf} + X_c + X_o}{X_f} \right]
\]

Clearly \( G_f / X_f \) must be significantly greater than 2 if \( C - 1 > 0 \) for breeding. Control rod losses, for example, directly reduce \( C - 1 \). Uncertainty in \( C - 1 \) is directly related to reaction rates and is also dependent on the requirement for \( X_c \) to control reactivity swing and associated fuel inventory adjustments and their effects as a function of the multi-refueling history, not simply evaluated.

Results from calculations which ignore the requirements for a critical system and the losses in the neutron balance required for control generally have no more value than those ignoring practical design requirements.

Primitive Economic Analysis

Evaluation of nuclear reactor plants includes economic considerations. The core design which is preferred under a set of economic conditions is that which will produce energy at the lowest cost. (Breeder plants are attractive for the future only because they are expected to produce

---

## Page 15

energy economically in competition with other schemes.) The cost of generating energy involves capital charges and operating costs which may have to be considered. Here the fuel cost component is addressed which could be from fuel ownership or rental.

Consider a reactor plant which achieves a quasi-equilibrium condition quickly so that examination of this situation is representative of the plant history. The life history of a fuel particle or the contents of a batch of fuel assemblies may be followed. There may be fuel make up from one or from another plant, fuel recycled from this reactor, and exposed fuel recovered for recycle or use in another reactor or sold or even thrown away. The history of interest is shown below for the general situation:

Fuel from ore, converted
Fuel from another reactor, converted
Recycle fuel, converted
Fuel preparation, fuel element fabrication
Shipment, accumulation lead
Reactor loading

Energy generation by exposure

Reactor unloading
Storage for cooling
Shipment, scheduling lag
Reprocessing

Energy
Fuel Recovery

Losses of material occur in processing stages and through decay not shown explicitly. Also, complicated fueling schemes may not admit such a simple description.

---

## Page 16

An economic analysis requires that the costs associated with the above steps be determined per unit energy generated. Considering only those costs associated with fuel and not with processes, a simple formulation is as follows:

Let

    W_f be the unit value of fuel supplied,
    W_r be the unit value of fuel recovered,
    E_e be the associated energy generated,
    T_f be the effective lead time,
    T_e be the effective lag in recovery time,
    i be the effective simple interest charge, and
    r be the loss fraction in recovery.

The total cost component of energy generation is given by the sum of direct and indirect (interest) costs\textsuperscript{a},

\[
\text{Partial Energy Cost} = \frac{1}{E_e} \left[ W_f F_f (1 + i T_f) - W_r F_r (1 - i T_e) \right]
\]

Note that the indirect costs are a direct consequence of displacement in time between the generation of energy (sale of it) and the purchase and sale of fuel (or its rental).

As shown in Equation 21, the basic data are fuel mass balances. For the more general economic analysis of a plant history, the basic data are still the mass balances.\textsuperscript{1,2}

\textsuperscript{a}Of course the powers that be could decide that sale of produced fuel is profitable and income taxable which would have to be accounted for, but this is deemed to be unreasonable for power reactors; fuel rental is another possibility not addressed.

---

## Page 17

A source of uncertainty in the economic analysis is the unit value of fuel. When one considers sale or purchase of fuel produced by a reactor plant, its value is not simply predicted. Generally a multi-plant economy would have to be considered and appropriate plant performances determined given the necessary coupling of the fuel cycles. A specific situation must be assessed. A special set of conditions is of considerable interest because of simplicity and applicability: The quasi-equilibrium cycle for a plant involving a set feed composition (from ore, from another reactor discharge, and/or recycle from this plant) and recovered fuel used in this plant or in others of the same type. The fuel cycle may involve full recycle or throw-away in part, or it may be for a breeder supplying fuel to inventory others of the same kind in an industry of expanding capacity. At some time in the future, a system consisting of two types of plants may be of primary interest with bred fuel used as make up for plants which do not breed. These situations avoid the uncertainty associated with assigning a unit value to recovered fuel; direct economic analysis is possible. Indeed the unneeded unit value of the fuel may be established, although it depends on the assumptions (formulation used and the economic parameters), and hence would be expected to have a relatively large uncertainty.

Recasting Equation 21 in terms of conversion ratio,

Partial Energy Cost = \( \frac{F_f}{E_e} \left[ W_f (1 + i T_f) - W_r (1 - r) (1 - i T_e) \right] \)

\[
- W_r (1 - r) (1 - i T_e) \left( \frac{1}{n} \right) \left[ \frac{dF}{dE} \right] (C - 1),
\] (22)

---

## Page 18

useful for casual analysis. For \( i T_e < 1 \), the last term increases the energy cost for \( C < 1 \) and decreases it for \( C > 1 \); low fuel cost for a breeder plant is anticipated due to the magnitude of this last term.

In projections for the future there has often been a disregard of the fact that increasing the conversion ratio (breeding ratio) in a reactor concept generally increases some of the components of the cost of power production. Under reasonable ground rules there is some optimum which must lie below the highest possible conversion ratio of minimum possible doubling time.

Stable Breeder-Converter Industry

It is of interest to examine a possible future situation. Consider part of a nuclear power plant industry consisting of two reactor types. A fixed total power level is assumed, a fixed rate of energy generation. The first plant type produces excess fuel while the second type uses this excess as make-up. Parameters for the analysis are given below.

---

## Page 19

<table>
  <tr>
    <th>Reactor Plant Type</th>
    <th>1</th>
    <th>2</th>
  </tr>
  <tr>
    <td>Conversion ratio</td>
    <td>\( C_1 > 1 \)</td>
    <td>\( C_2 < 1 \)</td>
  </tr>
  <tr>
    <td>Fraction of reactor refueled</td>
    <td>\( f_1 \)</td>
    <td>\( f_2 \)</td>
  </tr>
  <tr>
    <td>Average relative plant power level</td>
    <td>\( g_1 \)</td>
    <td>\( g_2 \)</td>
  </tr>
  <tr>
    <td>Average fuel batch exposure time</td>
    <td colspan="2"></td>
  </tr>
  <tr>
    <td>Reference</td>
    <td>\( t_1 \)</td>
    <td>\( t_2 \)</td>
  </tr>
  <tr>
    <td>At power level</td>
    <td>\( t_1 / g_1 \)</td>
    <td>\( t_2 / g_2 \)</td>
  </tr>
  <tr>
    <td>Actual period between fuelings</td>
    <td>\( q_1 = f_1 t_1 / g_1 \)</td>
    <td>\( q_2 = f_2 t_2 / g_2 \)</td>
  </tr>
  <tr>
    <td>Fuel per plant per fueling</td>
    <td colspan="2"></td>
  </tr>
  <tr>
    <td>From ore</td>
    <td>\( F_{a1} \)</td>
    <td>\( F_{a2} \)</td>
  </tr>
  <tr>
    <td>Recycle (from same type)</td>
    <td>\( F_{x1} \)</td>
    <td>\( F_{x2} \)</td>
  </tr>
  <tr>
    <td>Make-up (from other type)</td>
    <td>–</td>
    <td>\( F_{m2} \)</td>
  </tr>
  <tr>
    <td>Recovered excess generation</td>
    <td>\( F_{e1} \)</td>
    <td>–</td>
  </tr>
  <tr>
    <td>Number of plants operating</td>
    <td>\( N_1 \)</td>
    <td>\( N_2 \)</td>
  </tr>
  <tr>
    <td>Annual refuelings</td>
    <td>\( N_1 g_1 / f_1 t_1 \)</td>
    <td>\( N_2 g_2 / f_2 t_2 \)</td>
  </tr>
  <tr>
    <td>Reference plant power level</td>
    <td>\( P_1 \)</td>
    <td>\( P_2 \)</td>
  </tr>
  <tr>
    <td>Plant power level</td>
    <td>\( g_1 P_1 \)</td>
    <td>\( g_2 P_2 \)</td>
  </tr>
  <tr>
    <td>Total power level</td>
    <td>\( N_1 g_1 P_1 \)</td>
    <td>\( N_2 g_2 P_2 \)</td>
  </tr>
  <tr>
    <td>Total Energy generation in time T</td>
    <td>\( Q_1 = N_1 g_1 P_1 T \)</td>
    <td>\( Q_2 = N_2 g_2 P_2 T \)</td>
  </tr>
</table>

---

## Page 20

A mass balance on the fuel exchanged between the two types of plants gives

\[
\frac{F_{e1} N_1}{q_1} = \frac{F_{m2} N_2}{q_2}
\]

\[
\frac{N_2}{N_1} = \frac{F_{e1}}{F_{m2}} \left( \frac{q_2}{q_1} \right)
\]

\[
\frac{Q_2}{Q_1} = \frac{F_{e1}}{F_{m2}} \left( \frac{P_2 f_2 t_2}{P_1 f_1 t_1} \right)
\]

Basing fuel mass balances on conversion ratios,

\[
F_{e1} = \left\{ F_{a1} + (C_1 - 1) \frac{E_1}{\eta_1} \left| \frac{dF^-}{dE} \right|_1 \right\} (1 - r) - r F_{x1}
\]

\[
F_{m2} = (1 - C_2) \frac{E_2}{\eta_2} \left| \frac{dF^-}{dE} \right|_2 - F_{a2} + \frac{r}{1-r} F_{x2}
\]

\[
\frac{N_2}{N_1} = \frac{F_{a1} + (C_1-1) \frac{E_1}{\eta_1} \left| \frac{dF^-}{dE} \right|_1 (1-r)-r F_{x1}}{(1-C_2) \frac{E_2}{\eta_2} \left| \frac{dF^-}{dE} \right|_2 - F_{a2} + \frac{r}{1-r} F_{x2}} \left( \frac{q_2}{q_1} \right)
\]

Considering the special situation where \( F_{a1} = F_{a2} = 0 \), and setting

\( r = 0, \quad E_1 = f_1 t_1 p_1, \quad \text{and} \quad E_2 = f_2 t_2 p_2 \),

---

## Page 21

\[
\frac{N_2}{N_1} \approx \frac{(C_1-1)}{(1-C_2)} \frac{n_2}{n_1} \left[ \frac{dF^-}{dE} \Bigg|_1 \frac{g_{1P_1}}{g_{2P_2}} \frac{dF^-}{dE} \Bigg|_2 \right];
\]

\[
\frac{Q_2}{Q_1} \approx \frac{(C_1-1)}{(1-C_2)} \frac{n_2}{n_1} \left[ \frac{dF^-}{dE} \Bigg|_1 \frac{dF^-}{dE} \Bigg|_2 \right].
\]

The ratio of the number of plants depends directly on the ratio of the rates of net fuel production and consumption and on the power levels at which the plants are operated. The electrical energy generation rates are in the ratio of the rates of fuel production and consumption. Primary contributions come from the energy conversion efficiencies and the amount of fuel consumed per unit product energy.

Consider the situation where type 2 plants are less expensive to build than type 1. The results indicate that given the flexibility, type 1 plants should be operated at the highest power level. Increasing the conversion ratios of both plant types may be desirable to increase the number of type 2 plants, but subject to detailed economic justification. There would be a playoff for increasing the efficiency of the type 1 plants at an associated increase in cost. These clues come from the formulation using conversion ratios; they must be representative for the situation to produce reasonable predictions from such casual analysis. Such casual conclusions are subject to more thorough analysis with consideration of all aspects. Required inventories, detailed scheduling and interruptions for refueling can be assessed given mass

---

## Page 22

balances for the fuel. These mass balances may be required under several operating conditions (different fractions of plant refueled, for example), for which the assumption that a value for the conversion ratio is representative may not hold. Loss in recovery should not be ignored.

For such analysis it is important that the fuel generated and the fuel used be the same thing. If consistent depletion calculations are made, there is no problem with mass balances for the heavy metals. But when casual analysis is done with conversion ratios, they should be on a common basis. If fuel is defined as the fissile nuclides (considering these as the primary thermal reactor fuel), then any attempt at optimization or choice between alternatives may produce a distorted result. Thus consideration should be given to the likely use of data such as conversion ratio in defining how it is to be calculated.

Doubling Time

The doubling time of a specific breeder reactor type and design is used in the sense of supplying the inventory for two reactor plants from the fuel recovered from one under appropriate ground rules.2 The rate of growth of that segment of a power industry consisting of breeder plants is directly related to the doubling time. Only if the doubling time of breeder plants is appreciably shorter than the doubling time of the power industry can the fraction of plants which are breeders grow to dominate the industry in a reasonable time given limited fuel for inventory.

---

## Page 23

Consider a young and fractured nuclear breeder power industry in which the feed for a plant must come from its own discharge, from an external source, or from excess production. Given fuel balance data for a plant on the basis of the batch of material involved each refueling, with allowance for all losses, account can be made of the capability to inventory plants.

The following terminology is used:

\[
F_f = \text{total fuel feed}
\]
\[
F_x = \text{recycle feed}
\]
\[
F_a = \text{feed from an external source}
\]
\[
F_r = \text{recovered fuel}
\]
\[
F_e = \text{excess recovered fuel (after recycle to the plant)}
\]
\[
t_r = \text{period of time between fuelings,}
\]
\[
t_o = \text{exposure period for a batch,}
\]
\[
t_p = \text{lag time between removal and availability for subsequent use (after cooling, shipping, processing, refabrication, and accumulation)}
\]
\[
t_i = \text{additional lag time associated with bringing a new plant on line at full load,}
\]
\[
f = \text{fraction of the reactor fueled each time.}
\]
\[
N_n = \text{number of plants fueled and in operation during period n.}
\]

These definitions lead to the following relationships:

\[
F_f = F_x + F_a,
\]
\[
F_r = F_x + F_e,
\]
\[
t_r = f t_o.
\]

---

## Page 24

A simple estimate of doubling time is available. An operating plant producing \( F_e \) excess fuel in period \( t_r \) will supply the material \( F_x/f \) to fuel a second plant after a time, which may be called a primitive doubling time, of

\[
t_d = t_r \left[ \frac{F_x}{fF_e} \right] = t_o \left[ \frac{F_x}{F_e} \right].
\]

This estimate of doubling time can have but small utility as an index of performance, yet its simplicity makes use attractive.

A first plant requires a fuel inventory of \( (F_x + F_a)/f \) from an external source. Recovered material is available as recycle feed only after a period of time of \( t_r + t_p \). If the fuel is managed in a simple way to move directly to an equilibrium, refueling on a regular period with no complications in the fuel management, and it may be assumed that the rate of fuel generation is linear, then the amount of fuel recovered from the first batch is

\[
F_1 = F_x + \frac{t_r}{t_o} F_e = F_x + fF_e,
\]
and
\[
F_2 = F_x + 2fF_e,
\]
\[
F_3 = F_x + 3fF_e,
\]
up to the time when
\[
F_x + nfF_e = F_x + F_e;
\]
\[
nf = 1.
\]

---

## Page 25

If the excess fuel is accumulated, a second plant can be fueled when

\[
\frac{F_x}{f} = F_e \left[ \sum_{n=1}^{1/f} nf + m \right]
\]

that is, after \( \frac{1}{f} + m \) periods of operation,

\[
\frac{1}{f} + m = \frac{1}{f} + \frac{F_x}{f F_e} - \sum_{n=1}^{1/f} nf = \frac{1}{f} \left[ 1 + \frac{F_x}{F_e} \right] - \left[ \frac{1+f}{2f} \right]
\]

and the time period which must elapse before the capacity can be doubled is

\[
t_d = t_o + t_i + t_o \left[ 1 + \frac{F_x}{F_e} - f \left( \frac{1+F}{2f} \right) \right]
\]

where the inner bracketed term must be decreased to the next smaller integer. The delay in recycle of feed is for a period of \( t_r + t_p \); material from an external source had to be supplied for the initial inventory, plus that for \( [t_p/t_r] \) refuelings, \( F_x \left\{ 1/f + [t_p/t_r] \right\} \) where the bracketed term is truncated.

Special note should be taken of the difference between the delay time associated with refueling an operating plant and the delay time associated with adding capacity with recovered fuel. It is reasonable to expect that there will generally be extra delays associated with bringing new plants on line and achieving full load capacity. Here the approach taken is to assume that fuel for an operating plant must be recovered from its discharge (when available). A key variable is the delay time between

---

## Page 26

the time of removal of fuel from a plant and the time when the excess fuel produced becomes useful in a new plant.

The analysis of a breeder reactor economy presents a basic difficulty. With expansion, a relatively large fraction of the installed plants may represent newly added capacity for which an equilibrium condition has not established. It will now be assumed that refueling and addition of capacity occur at the same time for all plants, periodically. It will also be assumed that a fraction of each plant is discharged at the end of each operating period, and that the excess fuel production is proportioned to exposure time.

The amount of capacity added at the start of period n is \( N_n - N_{n-1} \), and the amount of fuel required is \( \frac{F_x}{r} [N_n - N_{n-1}] \). It will be assumed that this increased capacity yields fuel in the amount

\[
[N_n - N_{n-1}] \left[ F_x + fF_e \right] \text{ after period n,}
\]
\[
[N_n - N_{n-1}] \left[ F_x + 2fF_e \right] \text{ after period n + 1, or}
\]
\[
[N_n - N_{n-1}] \left[ F_x + mfF_e \right] \text{ at the start of period n + m, } mf < 1,
\]
\[
[N_n - N_{n-1}] \left[ F_x + F_e \right], \text{ mf } \geq 1.
\]

It should be noted that this analysis does not address the situation where recovery of fuel is delayed, as due to shuffling and deferred removal of blankets, although it could be treated. Such delay in making recovered fuel can significantly increase the doubling time. Full treatment of a specific situation is possible, but attempts to generalize the treatment were not fruitful.

---

## Page 27

The total amount of fuel removed at the end of period \( j = 1/f \) is

\[
\sum_{n=1}^{j} [N_n - N_{n-1}] \ [F_x + (j - n+1)fF_e] + 
\]
\[
\sum_{n=-k}^{0} [N_n - N_{n-1}] \ [F_x + F_e] \ , \ k \to \infty \ .
\]

This fuel is assumed to be available at the start of period \( j + m \) for refueling and \( j + l \) for inventory of new plants. A fuel mass balance yields

\[
\sum_{n=1}^{j} [N_n - N_{n-1}] \ [F_x + (j-n+1)\frac{1}{j}F_e] + \sum_{n=-k}^{0} [N_n - N_{n-1}] \ [F_x + F_e]
\]
\[
= F_x N_{j+m} + jF_x (N_{j+l+1} - N_{j+l}) \ ,
\]
(28)

a recursion form which requires

\[
\frac{N_{n+1}}{N_n} = A = \text{constant};
\]
\[
1 + \frac{F_e}{jF_x} \sum_{n=1}^{j} A^{n-j} = A^m + j \ (A-1)A^l \ ,
\]
(29)

and

\[
t_d = \frac{ft_o \ln 2}{\ln A} \ .
\]

---

## Page 28

A piece of interesting information which comes out of this formulation is the fraction of fuel feed which is used to inventory new plants,

\[
\frac{j}{j + \frac{A^{m-l}}{(A-1)}}
\]

Equation 29 appears very useful for analysis although it must be solved by trial and error (iteratively). Given mass balance data, namely the ratio of recovered excess feed to original feed, explicit account is taken of expanding capacity considering delays and no external fuel source. It may be practical to tailor the early fueling history to improve performance not accounted for here; however, any delay in recovery of produced fuel can be expected to increase the doubling time, requiring careful assessment. Of course decreasing the fraction of a plant fueled would usually increase down time for fueling decreasing the plant factor, reducing availability. Decreasing exposure would decrease the plant factor and would increase the losses associated with recovery, processing. These factors must be considered.

In applying Equation 29, it should be kept in mind that m and l are integers, multiples of the generation period. They can be used as non-integers, as to produce continuous results over a range of values of the parameters, but the physical situation represented thereby is less tangible.

---

## Page 29

Considering a simple situation, let \( l = m, f = 1, j = 1, t_r = t_o \),

\[
A^{m+1} = \frac{F_e + F_x}{F_x}
\]

\[
t_d = \frac{(m+1) \ t_o \ \ln 2}{\ln \left[ \frac{F_e + F_x}{F_x} \right]}
\]

Further, considering that m is \( t_p / t_o \) (for \( f = 1 \)) raised to the next larger integer, the approximation that m is just \( t_p / t_o \) assumes earlier use. Allowing for some effect of \( t_i \), new plant start-up delay,

\[
t_d = (t_o + t_p + \frac{t_i}{4}) \ \frac{\ln 2}{\ln \left[ \frac{F_e + F_x}{F_x} \right]}
\] (30)

Note that losses in processing increase \( F_x \) and reduce \( F_e \), both increasing \( t_d \). Uncertainty in \( t_d \) associated with such losses may be assessed directly; for a recovery loss fraction of r, replace

\[
\frac{F_e + F_x}{F_x} \text{ with } \frac{(1-r)F_d}{F_x}
\]

Results from the equations may be compared. To judge the effect of varying one factor, the others must be fixed. Thus fixing the delay in availability, m and l in Equation 29 depend on j. Typical results are shown in Table 1 for \( t_d / t_o \).

---

## Page 30

Table 1. Doubling Time Results.

Values are the ratio of doubling time to batch exposure time, \( t_d / t_o \).

<table>
  <tr>
    <th rowspan="2">\( \frac{F_e}{F_x} \)</th>
    <th rowspan="2">f</th>
    <th rowspan="2">\( \frac{t_p}{t_o} \)</th>
    <th rowspan="2">\( \frac{t_i}{t_o} \)</th>
    <th colspan="4">Equation</th>
  </tr>
  <tr>
    <th>26</th>
    <th>27</th>
    <th>29</th>
    <th>30</th>
  </tr>
  <tr>
    <td>1</td>
    <td>1/10</td>
    <td>1</td>
    <td>0</td>
    <td>2.5</td>
    <td>2.08</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>1</td>
    <td>1/3</td>
    <td>1</td>
    <td>0</td>
    <td>2.33</td>
    <td>2.06</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>1</td>
    <td>1/2</td>
    <td>1</td>
    <td>0</td>
    <td>2.5</td>
    <td>2.04</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>1</td>
    <td>1</td>
    <td>1</td>
    <td>0</td>
    <td>2.0</td>
    <td>2.0</td>
    <td>2.0</td>
    <td></td>
  </tr>
  <tr>
    <td>1/2</td>
    <td>1/2</td>
    <td>1</td>
    <td>0</td>
    <td>3.5</td>
    <td>3.48</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>1/2</td>
    <td>1</td>
    <td>1</td>
    <td>0</td>
    <td>3.0</td>
    <td>3.42</td>
    <td>3.42</td>
    <td></td>
  </tr>
  <tr>
    <td>1/4</td>
    <td>1/2</td>
    <td>1</td>
    <td>0</td>
    <td>5.5</td>
    <td>6.31</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>1/4</td>
    <td>1</td>
    <td>1</td>
    <td>0</td>
    <td>5.0</td>
    <td>6.21</td>
    <td>6.21</td>
    <td></td>
  </tr>
  <tr>
    <td>1/2</td>
    <td>1/2</td>
    <td>1/2</td>
    <td>0</td>
    <td>3.0</td>
    <td>2.60</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>1/2</td>
    <td>1/2</td>
    <td>1/2</td>
    <td>1/2</td>
    <td>3.5</td>
    <td>2.79</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>1</td>
    <td>1</td>
    <td>1</td>
    <td>1</td>
    <td>3.0</td>
    <td>2.29</td>
    <td>2.25</td>
    <td></td>
  </tr>
  <tr>
    <td>1/2</td>
    <td>1</td>
    <td>1</td>
    <td>1</td>
    <td>4.0</td>
    <td>3.73</td>
    <td>3.85</td>
    <td></td>
  </tr>
  <tr>
    <td>1/4</td>
    <td>1</td>
    <td>1</td>
    <td>1</td>
    <td>6.0</td>
    <td>6.54</td>
    <td>6.99</td>
    <td></td>
  </tr>
  <tr>
    <td>1</td>
    <td>1</td>
    <td>0</td>
    <td>0</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>1/2</td>
    <td>1</td>
    <td>0</td>
    <td>0</td>
    <td>2.0</td>
    <td>2.0</td>
    <td>1.71</td>
    <td>1.71</td>
  </tr>
  <tr>
    <td>1/4</td>
    <td>1</td>
    <td>0</td>
    <td>0</td>
    <td>4.0</td>
    <td>4.0</td>
    <td>3.11</td>
    <td>3.11</td>
  </tr>
</table>

---

## Page 31

Study of these results shows that delay in availability is indeed significant. The delay time in fueling a second plant is dependent on how well the fueling schedule fits lag times; it can be longer or shorter than the doubling time of a developed industry. Perhaps some weighting over the first several generations would be most representative in a young industry. The doubling time for a second plant is representative of that obtained for the developed industry, in this example.

An attempt made to produce useful results considering explicit delays for an industry expanding exponentially was not fruitful.

Increase in capacity in increments is not the same as an exponential increase. If it is assumed that an equivalent of an exponential increase in capacity is desired,

\[
N(t) = N(o) e^{bt},
\]

and doubling time is given by

\[
t_d = \frac{1}{b} \ln 2;
\]
\[
N(t) = N(o) \left[ 2^{\frac{t}{t_d}} \right].
\]

The quantity of energy generated over time \( t_r \) is given by

\[
Q(T) = \int_0^{t_r} PN(t) dt = \frac{t_d^2 N(o)}{\ln 2} \left[ \frac{t_r}{t_d} - 1 \right],
\]

---

## Page 32

where P is the power level of each plant. With incremental increases in capacity periodically, the average energy generation between the midpoints of consecutive periods is

\[
Q(T) = \left( \frac{N_n + N_{n+1}}{2} \right) P t_r
\]

Equating energy generation, an effective capacity doubling time is given by

\[
\frac{t_d}{t_r} \left[ 2^{\frac{t_r}{t_d}} - 1 \right] = \left[ 1 + \frac{N_{n+1}}{N_n} \right]^{\frac{\ln 2}{2}},
\]

which may be solved by careful iteration. This result can be approximated by basing doubling time directly on capacity,

\[
\left[ \frac{N_{n+1}}{N_n} \right]^{\frac{t_d}{t_r}} = 2,
\]

\[
\frac{t_d}{t_r} = \frac{\ln 2}{\ln \left[ \frac{N_{n+1}}{N_n} \right]}
\]

---

## Page 33

Typical values from these equations are shown below:

\[
\begin{array}{c|c|c}
\frac{N_{n+1}}{N_n} & \frac{t_d}{t_r} \\
\hline
\text{Equation 31} & \text{Equation 32} \\
\hline
1 & \infty & \infty \\
21/20 & 14.09 & 14.21 \\
11/10 & 7.161 & 7.273 \\
6/5 & 3.692 & 3.802 \\
4/3 & 2.305 & 2.409 \\
3/2 & 1.609 & 1.710 \\
2 & 0.909 & 1.000 \\
\end{array}
\]

It is interesting that the results from the two equations differ by 0.1.

It is of interest to recast Equation 30 in terms of conversion ratio.

From Equation 16,

\[
\frac{F_e + F_x}{F_x} = (1 - r) \frac{F_d}{F_f} = (1 - r) \left[ 1 + (C - 1) \frac{E_e}{F_f^n} \frac{dF}{dE} \right],
\]

where r is the fraction loss,

\[
t_d \cong \left( t_o + t_p + \frac{t_i}{4} \right) \frac{\ln 2}{\ln \left\{ (1-r) \left[ 1 + (C-1) \frac{E_e}{F_f^n} \frac{dF}{dE} \right] \right\}}.
\] (33)

Equating this with the result for an expanding industry, Equations 7 and 12, yields the effective inventory,

\[
\frac{I}{P} \cong \frac{\left( t_o + t_p + \frac{t_i}{4} \right) (u) (C-1) \frac{dF}{dE}}{\ln \left\{ (1-r) \left[ 1 + (C-1) \frac{E_e}{F_f^n} \frac{dF}{dE} \right] \right\}}.
\] (34)

---

## Page 34

With fractional fueling, the situation is more involved and the result from Equation 26 would be used. Recovery, processing losses should be accounted for explicitly (by obtaining C from mass balance data). However, the mass balances are considered basic data, more tangible than other measures of conversion.

Breeder Industry Economic Benefit

Consider a power industry of nuclear breeder reactor plants, the capacity expanding. A casual look is taken here at an economic benefit analysis required for a selection between possible alternatives, and at the parameters which play a major role in such evaluation.

For simplification, the continuous capacity expansion form will be used,

\[
\frac{dP(t)}{dt} = bP(t),
\]

where parameter b is related to the effective doubling time by

\[
P(t + t_d) = 2P(t),
\]

\[
P(t + t_d) = P(t)e^{b t_d},
\]

\[
b = \frac{1}{t_d} \ln 2.
\]

The ability to expand capacity depends on the availability of bred fuel for inventory. Given only one plant at the start, a second plant could be fueled only after a full inventory had been accumulated. Given several plants at the start, the capacity would double on the period of

---

## Page 35

the doubling time. Starting in 1990 with an effective doubling time of 10 years, the capacity could increase by a factor of 16 after 40 years, in year 2030; with a doubling time of 15 years, this could occur in 2050, and for 25, in 2090, well into the future.

The amount of product from the plants (electrical energy) can be assumed to be proportional to the capacity (fixed plant load factor, etc.).

The total of this product for a time period T is

\[
V(T) \propto \int_0^T P(t) dt = \frac{1}{b}(e^{bT} - 1),
\]

increasing rapidly as T increases, and significantly dependent on the doubling time, increasing as b increases. The shorter the doubling time, the more the useful product. For T = 40 years, the product with a doubling time of 10 years would be 38% more than for a doubling time of 12 years.

It is noted that if a substantial fraction of the total demand is to be satisfied well into the future with such plants, then the rate of capacity expansion should be no less than the rate of increase of demand, preferably somewhat more to make an ingress.

It is now assumed that a given amount of reactor fuel is available at the start. Each unit of product is considered to have a value and cost of its production fixed for a specific reactor plant design. The future will be considered out to time T after the start and the situation (contributions) ignored at and beyond that time. The time variation in benefit will be removed by the technique of continuous discounting to

---

## Page 36

a present value using an effective discount factor i,

\[
B(T) = \int_0^T V(t) e^{-it} \, dt,
\]

where \( V(t) \) is the net benefit at future time \( t \) and \( B \) is present value of future benefit as expressed. A choice of parameters is made to explore primary aspects in the form:

\[
V(0) = -C_o Q,
\]

\[
V(t) = \left[ \left\{ z - \frac{C_p}{u} - \left( \frac{1-\eta}{\eta} \right) C_e \left\{ \frac{u n G}{I} - C_f \right\} \right\} Q e^{b t} \right];
\]

\[
B(T) = Q \left\{ -C_o + \left[ \left\{ z - \frac{C_p}{u} - \left( \frac{1-\eta}{\eta} \right) C_e \left\{ \frac{u n G}{I} - C_f \right\} \right\} \left[ \frac{e^{(b-i)T} - 1}{b - i} \right] \right] \right\},
\]

where

Q - the amount of fuel available initially,
G - the rate of energy production,
I - the associated fuel inventory,
u - the average plant load factor,
\( \eta \) - the efficiency of energy conversion,
\( C_o \) - the unit cost of fuel (initial),
\( C_p \) - the charge for the plants and their operation,
\( C_e \) - a cost penalty for the whole operation, as waste and perhaps assessed damage and even technological uncertainty,
\( C_f \) - the fuel cost (without any credit), and
z - unit value of the product,

consistent units required. Granted that this simple formulation leaves much to be desired; usual data must be interpreted carefully and more

---

## Page 37

complicated relationships would be typical, as of \( C_p \) on \( \eta \), and the dependence of b on \( \eta \) and u is not shown. Still, fundamental aspects can be addressed.

Increased benefit is associated directly with independent differences in the parameters, assuming it is positive:

shorter doubling time (larger b),
smaller inventory,
lower unit costs,
lower cost penalty,
higher plant load factor (which would also reduce the doubling time),
higher efficiency with the same doubling time,
higher product worth,
increase in size (increase in the amount of fuel at the start),
lower assigned value of the discount factor, and
larger value of T (the further the projection into the future).

By the approach taken, the product must be assigned a value, as from some other source than that under analysis as a competitive reference.
[The present worth of the benefit could be set zero to determine an unknown product value (break-even considering all costs including indirect, usually for a single plant instead of an expanding industry), and considering any contributions at the end of the projection time.
The best economic choice between alternatives is that for which the product value based on costs is lowest, here in simplicity

\[
z = \text{minimum} \left[ \frac{IC_f}{u \eta G} + \frac{(1-\eta)}{\eta} C_e + \frac{1}{u} C_p \right],
\]

---

## Page 38

assuming adequate account of all contributions (fuel cost and credit).

A significant contribution from the fuel inventory is indicated unless \( C_f \) is small. Clearly \( z \) must exceed this value to show benefit.]

A comparison is now made between two situations for which only the inventory and doubling time parameters differ. The difference in benefit reduces to a comparison of the differences between the results in the form

\[
B(T) = \left( \frac{a_1}{1} - a_2 \right) \left[ \frac{e^{(b-i)T} - 1}{b - 1} \right].
\]

Results are shown below for a selected set of parameters for two situations using \( i = 0.04, a_1 = 1.0, \) and \( a_2 = 0.1 \):

<table>
  <tr>
    <th>Case</th>
    <th>1</th>
    <th>2</th>
  </tr>
  <tr>
    <td>Relative Fuel Inventory</td>
    <td>1.0</td>
    <td>1.5</td>
  </tr>
  <tr>
    <td>Doubling Time</td>
    <td>12.0</td>
    <td>8.0</td>
  </tr>
  <tr>
    <td>\( \left| \frac{dB}{dT} \right|_{T=0} \)</td>
    <td>0.9</td>
    <td>0.57</td>
  </tr>
  <tr>
    <td>\( B(T=10) \)</td>
    <td>9.85</td>
    <td>7.22</td>
  </tr>
  <tr>
    <td>\( B(T=20) \)</td>
    <td>21.6</td>
    <td>18.73</td>
  </tr>
  <tr>
    <td>\( B(T=28) \)</td>
    <td>32.6</td>
    <td>32.7</td>
  </tr>
  <tr>
    <td>\( B(T=30) \)</td>
    <td>35.7</td>
    <td>37.1</td>
  </tr>
  <tr>
    <td>\( B(T=50) \)</td>
    <td>72.5</td>
    <td>113.0</td>
  </tr>
  <tr>
    <td>\( B(T=100) \)</td>
    <td>249.0</td>
    <td>1277.0</td>
  </tr>
</table>

---

## Page 39

The results show that the benefit curves cross over as the projection time increases. Case 1 is best for T < 28 years, Case 2 for T > 28 years. Unless this cross over occurs at a relatively short time, the choice between the alternatives in such a situation may be difficult to make, and it may well depend on considerations not addressed here. But given T large enough, the system with the shortest doubling time shows the most economic benefit even if a larger fuel inventory is associated with it, other factors the same.

The economic benefit expected from the differences between two sets of parameters may be estimated directly. The amount is directly dependent on the number of reactor plants considered at some reference time, that is, on the amount of nuclear fuel considered initially. The relative economic benefit is now approximated with the simplified equation

\[
\frac{\text{un}}{I} \frac{e^{(b-i)T} - 1}{b-i}
\]

where I is relative plant fuel inventory. The parameter b is allowed to be negative (negative doubling time) to admit converter reactors such as currently being installed. Setting i=0.04 and T=50, the following results are obtained:

---

## Page 40

<table>
  <tr>
    <th>Doubling Time</th>
    <th colspan="3">Relative (Plant Factor x Efficiency ÷ Fuel Inventory)</th>
  </tr>
  <tr>
    <th></th>
    <th>0.5</th>
    <th>1.0</th>
    <th>1.5</th>
  </tr>
  <tr>
    <td>6</td>
    <td>282</td>
    <td>565</td>
    <td>847</td>
  </tr>
  <tr>
    <td>8</td>
    <td>100</td>
    <td>199</td>
    <td>299</td>
  </tr>
  <tr>
    <td>10</td>
    <td>57</td>
    <td>114</td>
    <td>171</td>
  </tr>
  <tr>
    <td>15</td>
    <td>29</td>
    <td>59</td>
    <td>88</td>
  </tr>
  <tr>
    <td>17.3</td>
    <td>25</td>
    <td>50</td>
    <td>75</td>
  </tr>
  <tr>
    <td>20</td>
    <td>22</td>
    <td>44</td>
    <td>66</td>
  </tr>
  <tr>
    <td>30</td>
    <td>17</td>
    <td>34</td>
    <td>51</td>
  </tr>
  <tr>
    <td>∞</td>
    <td>11</td>
    <td>22</td>
    <td>33</td>
  </tr>
  <tr>
    <td>-30</td>
    <td>7.6</td>
    <td>15</td>
    <td>23</td>
  </tr>
  <tr>
    <td>-20</td>
    <td>6.5</td>
    <td>13</td>
    <td>20</td>
  </tr>
  <tr>
    <td>-15</td>
    <td>5.7</td>
    <td>11</td>
    <td>17</td>
  </tr>
  <tr>
    <td>-10</td>
    <td>4.6</td>
    <td>9.1</td>
    <td>14</td>
  </tr>
  <tr>
    <td>-5</td>
    <td>2.8</td>
    <td>5.6</td>
    <td>8.4</td>
  </tr>
  <tr>
    <td>-2.5</td>
    <td>1.6</td>
    <td>3.2</td>
    <td>4.8</td>
  </tr>
</table>

Note that a 50% increase in efficiency would be expected to increase the doubling time by 50%; the data above indicates that this may or may not increase the benefit, although consideration of all factors could well show a gain, but basic cost differences would make a primary consideration which would have to be included.

Consider a present generation water moderated thermal neutron water reactor. Assuming effective values for the conversion ratio of 0.6, a fissile inventory (feed) of 3.0 Kgm/MWe, and a rate of fuel consumption

---

## Page 41

of 1.7Kgm/MWe-yr, at a load factor of 0.8, the effective doubling time is about

\[
3.0 \ln 2 / (-0.6 \times .8 \times 1.7) = -2.5.
\]

The table above indicates the economic incentive and therefore justification for investment in development of a design which conserves fuel, up to the break even "breeder" having an infinite doubling time. Moving toward the right in the table is also important, increasing efficiency and reducing the fuel inventory. But truly significant economic benefit is shown toward the top of the table with a breeder design having a short doubling time.

There is a crucial value of the doubling time, perhaps considered critical in some circles. When b=i the result is proportional to T. For b<i, the result for all future time is proportional to the reciprocal of (i-b), independent of T for T large. Assuming the model is realistic and that a limited amount of fuel is available for commitment (probably only a small fraction of total capacity for power generation would be committed to breeders), with only a reservation regarding the possibility that the electric demand would be exceeded by the model, the crucial value of the doubling time is

\[
t_d = \frac{1}{i} \ln 2,
\]

where i is the economic discount factor. For i=0.04, this value of the doubling time is 17.3 years. The economic benefit over the future would be smaller with a longer doubling time than this, relative to that for a shorter one. If i=0.02, the value is 34 and for i=0.06,

---

## Page 42

the value is 11.6. What value of the discount factor is appropriate to analysis of the future utility industry in the United States?

A different model could lead to different conclusions. An attractive alternative would be starting with a fixed initial capacity, or fixed initial investment in plants (the investment which could include fuel inventory cost, or be just the construction labor cost). Such would be a direct assessment of economic benefit from investment. The higher the plant fuel inventory, the more fuel required, and the benefit would contain a negative contributing term proportional to the inventory (no inverse dependence); multiply the results by relative inventory to assess this situation. The benefit would still depend directly on the same function of the doubling time, only with a different leading coefficient. For the first example above, the cross over time would be much shorter.

The projector resorts to philosophical arguments to justify assumptions (to select formulations and parameters). In the extreme, these arguments might include, "Real benefit to the individual in our society is measured by his happiness and requires an increasing level of gross national product driven directly by an increasing supply of electricity, although the rate of increase is dependent on the economic climate in which conditions are expected to decrease this rate of change; an appropriate discount factor may be a direct consequence, not primarily influenced by bank interest rates. Decrease with time of the value of money (capital) is the result of maximizing this benefit. Varying interest rates, due to artificial forcing, produce pathetic consequences and chaos in projections.

---

## Page 43

Past history is but a clue to the future because it was forced by greed and exploitation (will the future be?). Etc." So how do we make reliable projections into the future? We tend to use a large value of the discount factor to cause an estimate of the incremental benefit to be conservative. Perhaps the discount factor should be increased with the projection time, a dependence of i on t in eq. 36, to disadvantage the predicted benefit due to increasing uncertainty, but then an argument can be made to decrease it.

Extending the above development to treat two reactor types, let the first have the shortest doubling time, the fuel production rate being

\[
\frac{dQ_1(t)}{dt} = b_1 Q_1(t).
\]

Using some of this to fuel the second reactor type,

\[
\frac{dQ_2(t)}{dt} = b_2 Q_2(t) + b_3 Q_1(t).
\]

Carrying out the integrals, the economic benefit equation obtained is

\[
B(T) = - [Q_1(0) c_{01} + Q_2(0) c_{02}] 
\]
\[
+ \left\{ \left[ \left( z - \frac{c_{p1}}{u_1} \right) \eta_1 - (1 - \eta_1) c_{e1} \right] \frac{u_1 G_1}{I_1} + c_{f1} \right\} Q_1(0) \left\{ \frac{e^{(b_1 - b_3 - i)T}}{(b_1 - b_3 - i)} - 1 \right\}
\]
\[
+ \left\{ \left[ \left( z - \frac{c_{p2}}{u_2} \right) \eta_2 - (1 - \eta_2) c_{e2} \right] \frac{u_2 G_2}{I_2} + c_{f2} \right\}
\]
\[
\left\{ Q_2(0) \left[ \frac{e^{(b_2 - i)T}}{(b_2 - i)} - 1 \right] + \left[ \frac{b_3}{b_1 - b_2 - b_3} \right] Q_1(0) \left[ \left( \frac{e^{(b_1 - b_3 - i)T}}{b_1 - b_3 - i} - 1 \right) - \left( \frac{e^{(b_2 - i)T}}{b_2 - i} - 1 \right) \right] \right\}
\]

(39)

---

## Page 44

If we consider primary aspects and a long time, a minimum value of the parameter \( b_1 \) required to realize much future benefit over long time is

\[
b_1 > i + b_3 ;
\]

a crucial value of the doubling time is associated with the first plant type of

\[
t_d = \frac{\ln 2}{i + b_3} .
\] (40)

It should be possible to determine an optimum ratio of the capacities of the two types of plants directly from economic considerations. Then for T large and \( b_1 > b_2 + b_3 \),

\[
\frac{Q_1}{Q_2} = \frac{b_1 - b_2 - b_3}{b_3} ,
\]

\[
b_3 = \frac{\left( \frac{1}{t_{d1}} - \frac{1}{t_{d2}} \right) \ln 2}{\left( 1 + \frac{P_1 I_1 G_2 \eta_2}{P_2 I_2 G_1 \eta_1} \right)} ;
\] (41)

or in terms of conversion (breeding) ratios,

\[
b_3 = \frac{P_1 u_1 (C_1 - 1)}{I_1 n_1 G_1} - \frac{P_2 u_2 (C_2 - 1)}{I_2 n_2 G_2}
\]
\[
\frac{1}{1 + \frac{P_1 I_1 G_2 \eta_2}{P_2 I_2 G_1 \eta_1}} .
\] (42)

Naturally \( b_3 \) increases as the conversion ratio of the second type plant increases. (Note that \( C_2 \) may be <1.) Dedication of fuel to the second type plant increases the doubling time of the first type from \( t_d \) to

---

## Page 45

\[
\frac{1}{1/t_d - b_3/\ln 2}.
\]

Thus, \( b_3/b_1 \) is the fraction of the fuel produced by the first type plant supplied to the second type. The economic driving force is toward a second type plant which produces energy at a lower cost than the first type hence increasing the amount of energy generated by the second type: increasing its efficiency and reducing its inventory relative to the first type and increasing the conversion ratio of the first type plant.

Defining Nuclear Fuel

For evaluation of fission reactor power plants, it is often necessary to define just what is nuclear fuel. By assigning weights to the individual actinide nuclides, the projected performance of two or more different designs may be compared. The effects of differences in operation and fuel management may be evaluated and the future examined considering the many possibilities. Of special interest are fuel utilization and optimum performance. The objective must be satisfying the requirements for reliable analysis. It does appear that a definition of fuel adequate for one purpose is quite inadequate for another. Note that even in a thermal reactor the fissile nuclides U^{233}, U^{235}, Pu^{239}, and Pu^{241} do not have equal weights when performance and fuel utilization are assessed, and relative worths have a dependence on reactor type.

For consistency, it is desirable to satisfy the reciprocal doubling time expression,

\[
\frac{PT}{T} \left( \frac{dF}{dE} \right) (C - 1) = \frac{(\text{power})(\text{time})}{\text{intentory}} \left( \frac{\text{consumption rate}}{\text{energy generation rate}} \right)
\]
\[
\times \left( \frac{\text{generation rate} - \text{consumption rate}}{\text{consumption rate}} \right)
\]
\[
= \frac{\text{energy}}{\text{inventory}} \left( \frac{\text{net production rate}}{\text{energy generation rate}} \right),
\]

---

## Page 46

by satisfying the individual components, I, dF/dE, and C. Assigning weight \( W_n \) to nuclide n, the form of weighting chosen here is

\[
C = \frac{\sum_n W_n R_n}{\sum_n W_n X_n}
\]

\[
\frac{dF}{dE} = \frac{\sum_n W_n X_n}{\sum_n H_n X_n}
\]

\[
I = \sum_n W_n M_n
\]

where \( X_n \) is the absorption rate, \( R_n \) is the generation rate, \( H_n \) is the energy generation per absorption, and \( M_n \) an assigned amount of nuclide n. As shown, the conversion (breeding) ratio is independent of the normalization of the weights, but the other quantities are not, and the values of these will be meaningful only if care is taken in the normalization.

Consider the total neutron absorption by a nuclide over some interval of time T in the sense

\[
X_n^T = \phi V T N_n \sigma_{a,n} = \int_t \int_r \int_E N_n(r,t) \sigma_{a,n}(E) \phi(r,E,t) \, dE \, dr \, dt ,
\]

where a simple parametric form is used to characterize the behavior: effective values for \( \phi \) the flux, V the volume, \( N_n \) the concentration, and \( \sigma_{a,n} \) the absorption cross section. (Difficulties with separability in certain situations must be avoided, as by using reaction rate integrals, perhaps for individual regions of the reactor.)

A steady-state neutron balance over this period is expressed as

---

## Page 47

\[
\sum_n N_n (\nu \sigma_{f,n} - \sigma_{a,n}) - \frac{\text{other losses}}{\phi V T} = 0 \tag{43}
\]

("Other losses" should be proportional to \(\phi T\).) Importance in the neutron balance sense may be considered directly. If a small amount of one nuclide were substituted for another, neutron conservation is obtained for small T (or a point in time) by neglecting secondary effects:

\[
dN_n (\nu \sigma_{f,n} - \sigma_{a,n}) + dN_m (\nu \sigma_{f,m} - \sigma_{a,n}) = 0 ,
\]

\[
\frac{W_m}{W_n} = - \frac{dN_n}{dN_m} = \frac{\nu \sigma_{f,m} - \sigma_{a,m}}{\nu \sigma_{f,n} - \sigma_{a,n}} ,
\]

or if used in a relative sense, simply

\[
W_n = \nu \sigma_{f,n} - \sigma_{a,n} \tag{44}
\]

Consider that an increase in the amount of fuel loaded into a fuel pin requires a decrease in the amount of primary fertile material which can be loaded. With this physical constraint applied,

\[
dN_n (\nu \sigma_{f,n} - \sigma_{a,n}) + dN_m (\nu \sigma_{f,m} - \sigma_{a,m}) + dN_\ell (\nu \sigma_{f,\ell} - \sigma_{a,\ell}) = 0 .
\]

With \(dN_\ell = -(dN_n + dN_m)\),

\[
\frac{W_m}{W_n} = - \frac{dN_n}{dN_m} = \frac{\nu \sigma_{f,n} - \sigma_{a,m} - (\nu \sigma_{f,\ell} - \sigma_{a,\ell})}{\nu \sigma_{f,n} - \sigma_{a,n} - (\nu \sigma_{f,\ell} - \sigma_{a,\ell})} ;
\]

\[
W_n = \nu \sigma_{f,n} - \sigma_{a,n} - (\nu \sigma_{f,\ell} - \sigma_{a,\ell}) \tag{45}
\]

where \(\ell\) refers to the primary fertile material, usually U\(^{238}\) (or Th\(^{232}\)). The constraint on feed material is generally recognized. Baker and Ross

---

## Page 48

showed that Eq. 45 is appropriate in certain fast breeder studies.4
Note that the reference fertile material has a zero worth assigned.

A worth may be assigned to the neutrons generated. Given use of \( \sigma_{a,n} \) neutrons for absorption, \( \nu \sigma_{f,n} \) neutrons are produced. Assigning worth \( W_n \) to the nuclide and \( W_b \) to the neutrons generated,

\[
W_n \sigma_{a,n} = W_b \nu \sigma_{f,n}
\]

or in a relative sense, the return relative to the investment is

\[
W_n = \frac{\nu \sigma_{f,n}}{\sigma_{a,n}} = \text{eta} \tag{46}
\]

No attempt has been made to satisfy neutron balance requirements. Net worth is associated with the net generation of neutrons, since only these are available for producing fuel by capture in fertile material,

\[
W_n \sigma_{a,n} = W_b (\nu \sigma_{f,n} - \sigma_{a,n})
\]

or in the relative sense

\[
W_n = \frac{\nu \sigma_{f,n}}{\sigma_{a,n}} - 1 = \text{eta} - 1 \tag{47}
\]

Selection of weights which do not account for the worth of capture products is inadequate for much evaluation. There is a penalty associated with such nuclides as Pu\(^{236}\) and Pu\(^{242}\) which are produced from capture by high eta fissile nuclides which should be accounted for with appropriate weights.

Equating the worth of loss of a nuclide with the value of the excess neutrons generated, plus value of the capture product, gives

---

## Page 49

\[
W_n \sigma_{a,n} = W_b \left( \nu \sigma_{f,n} - \sigma_{a,n} \right) + W_m \sigma_{n \rightarrow m}.
\]

In a relative sense, \( W_b \) may be set to unity, leaving

\[
W_n = \frac{\nu \sigma_{f,n}}{\sigma_{a,n}} - 1 + W_m \frac{\sigma_{n \rightarrow m}}{\sigma_{a,n}}.
\] (48)

Of course this weighting ignores many aspects including design constraints, and neutron balance requirements were not addressed.

It is of interest to consider that worth of a nuclide in a reactor may be associated with its ability to produce useful energy. Thus an importance may be defined as the thermal energy generated per atom destroyed,

\[
W_n = H_n \frac{\sigma_{f,n}}{\sigma_{a,n}},
\] (49)

where \( H_n \) is the energy generated per fission. Worth of the capture product may also be considered,

\[
W_n = H_n \frac{\sigma_{f,n}}{\sigma_{a,n}} + W_m \frac{\sigma_{n \rightarrow m}}{\sigma_{a,n}}.
\] (50)

This weighting cannot generally be very useful because of the high importance assigned to fertile material. Probably better is an average from Eqs. 47 and 48, or in the relative sense, essentially

\[
\bar{W}_n = \frac{1}{\sigma_{a,n}} \left( \nu \sigma_{f,n} - \sigma_{a,n} + \sigma_{f,n} + W_m \sigma_{n \rightarrow m} \right).
\] (51)

The worth of a nuclide supplied as feed can be expressed in terms of its worth in the specific reactor and the worths and amounts of other nuclides

---

## Page 50

produced by exposure. Such analysis is especially complicated by the need to account for worth of a nuclide as and where generated and also its worth as recovered for recycle feed. If the excess feed is for a second type of plant, performance of this plant must be considered. To be reliable, such analysis must consider not only the effects of exposure (the length of the exposure), but also satisfy basic design objectives. The fact that the use of one fuel nuclide as feed instead of another one decreases the doubling time of a breeder reactor or increases the conversion ratio of a converter reactor, indicates it has higher worth. Its relative worth must somehow be related to be real improvement realized from its use in an assessment which considers all aspects.

Results for the above equations are shown in Table 2 for the more interesting nuclides under selected thermal reactor conditions using effective cross sections ignoring high energy effects.

This array of results should indicate that while some weighting of the nuclides may be adequate for a specific purpose, it won't be for another. Importance in one reactor design won't be the same as in another. The subjects of fuel utilization and comparative reactor evaluation present challenges.

A simple approximation of the mass balance of nuclide n in a reactor plant operation is

\[
F_n(T) = T(X_n - R_n) + Z_n(T) ,
\]

where for interval in time T the feed is F, the discharge Z, and X is the destruction rate and R the generation rate. Using effective cross sections and nuclide concentrations, and considering only primary aspects, the expression becomes

\[
F_n(T) = V\phi T(N_n^{\sigma_{a,n}} - N_m^{\sigma_{m\rightarrow n}}) + Z_n(T) .
\]

---

## Page 51

Table 2. Relative Nuclide Worths

Relative Nuclide Worth

<table>
  <tr>
    <th rowspan="2">Nuclide</th>
    <th colspan="3">Data</th>
    <th colspan="8">Equation</th>
  </tr>
  <tr>
    <th>\( \sigma_a \)</th>
    <th>\( \sigma_f \)</th>
    <th>eta = \( \frac{\nu \sigma_f}{\sigma_a} \)</th>
    <th>44</th>
    <th>45</th>
    <th>46</th>
    <th>47</th>
    <th>48</th>
    <th>49</th>
    <th>50</th>
    <th>51</th>
  </tr>
  <tr>
    <td>U<sup>235</sup></td>
    <td>348</td>
    <td>297</td>
    <td>2.08</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>U<sup>236</sup></td>
    <td>12</td>
    <td>0</td>
    <td>0</td>
    <td>-0.03</td>
    <td>-0.08</td>
    <td>0</td>
    <td>-0.93</td>
    <td>-1.07</td>
    <td>0</td>
    <td>0</td>
    <td>-0.56</td>
  </tr>
  <tr>
    <td>U<sup>238</sup></td>
    <td>20</td>
    <td>0</td>
    <td>0</td>
    <td>-0.05</td>
    <td>0</td>
    <td>0</td>
    <td>-0.93</td>
    <td>-0.11</td>
    <td>0</td>
    <td>1.01</td>
    <td>0.41</td>
  </tr>
  <tr>
    <td>Pu<sup>239</sup></td>
    <td>1200</td>
    <td>780</td>
    <td>1.88</td>
    <td>2.81</td>
    <td>2.66</td>
    <td>0.90</td>
    <td>0.81</td>
    <td>0.91</td>
    <td>0.76</td>
    <td>1.01</td>
    <td>0.97</td>
  </tr>
  <tr>
    <td>Pu<sup>240</sup></td>
    <td>500</td>
    <td>0</td>
    <td>0</td>
    <td>-1.33</td>
    <td>-1.26</td>
    <td>0</td>
    <td>-0.93</td>
    <td>-0.10</td>
    <td>0</td>
    <td>0.71</td>
    <td>0.31</td>
  </tr>
  <tr>
    <td>Pu<sup>241</sup></td>
    <td>1060</td>
    <td>750</td>
    <td>2.14</td>
    <td>3.22</td>
    <td>3.05</td>
    <td>1.03</td>
    <td>1.06</td>
    <td>0.91</td>
    <td>0.71</td>
    <td>0.71</td>
    <td>0.87</td>
  </tr>
  <tr>
    <td>Pu<sup>242</sup></td>
    <td>40</td>
    <td>0</td>
    <td>0</td>
    <td>-0.11</td>
    <td>-0.10</td>
    <td>0</td>
    <td>-0.93</td>
    <td>-1.07</td>
    <td>0</td>
    <td>0</td>
    <td>-0.56</td>
  </tr>
</table>

---

## Page 52

For some situations it is appropriate to define a doubling time as that required to produce an excess of fuel equal in amount to the reactor contents. This is done here with weights assigned to the nuclides as

\[
\sum_n W_n [Z_n(T) - F_n(T)] = V \sum_n W_n N_n ;
\]

\[
T_d = \frac{\sum_n N_n W_n}{\phi \sum_n N_n (W_{m \rightarrow n}^{\sigma} - W_{n a, n}^{\sigma})}.
\] (52)

If we define a breeding ratio as

\[
C = \frac{\sum_n W_n N_n \sigma_{n \rightarrow m}}{\sum_n W_n N_n \sigma_{n a, n}}
\]

\[
T_d = \frac{1}{(C - 1)\phi \left( \frac{\sum_n N_n W_n \sigma_{n a, n}}{\sum_n N_n W_n} \right)}.
\] (53)

Note that the doubling time so expressed is inversely proportional to the flux level (i.e., to the power level), and independent of the normalization of the weights assigned to the nuclides.

Alternative definitions of the doubling time may be of interest. Consider that over period \( T_d \) the total feed to the reactor includes some initial loading so that the total feed is

\[
\sum_n W_n [F_n(0) + F_n(T_d)] .
\]

---

## Page 53

The discharge may include some quantity at the end of a discrete period, total

\[
\sum_n W_n Z_n(T_d)
\]

The amount of fuel required to inventory a second plant is \( \sum_n W_n F_n(0) \). Doubling occurs when

\[
\sum_n W_n [Z_n(T_d) - F_n(T_d)] = \sum_n W_n F_n(0)
\]

\[
(T_d) = \frac{1}{(C - 1)V\phi} \left[ \frac{\sum_n W_n \sigma_{a,n}}{\sum_n F_n(0) W_n} \right]
\]

In a situation where quasi-equilibrium with recycle is considered, a fraction of the discharge material is used as feed,

\[
F_n(T) = f_n Z_n(T) + S_n(T)
\]

where a nuclide dependence is shown as \( f_n \) (chemical separation presumed but not isotopic, and make-up \( S_n \) allowed, as of fertile material) giving excess production of

\[
(1 - f_n) Z_n(T) - S_n(T) = T(R_n - X_n)
\]

leading to the same expression for the doubling time as above relative to the inventory, but

---

## Page 54

\[
(T_d) = \frac{1}{(C - 1) V \phi \left\{ \frac{\sum_n N_n W_n \sigma_{a,n}}{W_n [S_n(T) + F_n(0)]} \right\}}.
\]

Special external feed complicates the situation, as does partial discharge and refueling of less than the whole plant each time. In its absence, or ignoring any contribution from external feed, the discharge and feed compositions are identical for quasi-equilibrium (equal \( f_n \) for isotopes), so

\[
T_d = \frac{1}{(C - 1) \phi \sigma_{a,n}} = \frac{1}{\phi \left[ \left( \frac{N_m}{N_n} \right) \sigma_{m \rightarrow n} - \sigma_{a,n} \right]} \tag{54},
\]

regardless of which nuclide is referenced. The results are independent of any assigned weights, but not when different recycle fractions are involved as make-up.

An idealized situation will be considered involving a fertile nuclide number 1 and a fissile nuclide number 2. Fission by the fertile nuclide will be ignored. The following quantities will be fixed:

\[
N_2 (\nu \sigma_{f,2} - \sigma_{a,2}) - N_1 \sigma_{a,1}, \quad \text{neutron balance},
\]

\[
N_2 \sigma_{f,2} \phi, \quad \text{power level},
\]

\[
N_1 + N_2, \quad \text{fuel pin loading}.
\]

The conversion (breeding) ratio is calculated as

\[
C = \left( \frac{N_1}{N_2} \right) \frac{\sigma_{a,1}}{\sigma_{a,2}}.
\]

---

## Page 55

The doubling time is calculated as

\[
T_d = \frac{1}{\phi \left( \frac{N_1}{N_2} \sigma_{a,1} - \sigma_{a,2} \right)}.
\]

Note that there are severe constraints. Certainly

\[
N_2 (\nu \sigma_{f,2} - \sigma_{a,2}) > N_1 \sigma_{a,1}.
\]

For \( C > 1 \),

\[
\sigma_{a,2} > \frac{N_1}{N_2} \sigma_{a,1}.
\]

Perturbations about a reference case will be examined. For the reference, selected values are \( \sigma_{a,1} = 5 \) for the fertile material and for the fuel, \( \sigma_{a,2} = 20, \sigma_{f,2} = 15, \nu \sigma_{f,2} = 55 \), rather favorable. At the reference conditions of \( N_1/N_2 = 6 \) and \( \phi = 0.01 \) n/bn-yr (or \( 3.171 \times 10^{14} \) n/cm\(^2\)-sec), the conversion ratio is 1.5 and the doubling time is 10 years. Data for other cases considering different nuclear properties and results are shown in Table 3.

Note from these results that a 20 percent reduction in the fertile nuclide cross section reduced the breeding ratio; however, compensation by adjusting the nuclide densities resulted in a gain from reducing the fissile inventory and a decrease in the doubling time. A 10 percent increase in the fuel nuclide absorption cross section resulted in a serious decrease in the breeding ratio and a large increase in the doubling time. These results are of interest when the effects of cross section uncertainties are considered: a difference in the fertile nuclide absorption cross section can be compensated for with much smaller effect on performance than difference in the fissile nuclide absorption cross section.

---

## Page 56

Table 3. Results of Perturbing a Simple Situation

<table>
  <tr>
    <th>Case</th>
    <th>a</th>
    <th>b</th>
    <th>c</th>
    <th>d</th>
    <th>e</th>
    <th>f</th>
    <th>g</th>
  </tr>
  <tr>
    <td>Fertile</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>\( \sigma_a \)</td>
    <td>5.</td>
    <td>4.</td>
    <td>5.</td>
    <td>4.</td>
    <td>5.</td>
    <td>5.</td>
    <td>5.</td>
  </tr>
  <tr>
    <td>Fissile</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>\( \sigma_a \)</td>
    <td>20.</td>
    <td>20.</td>
    <td>15.</td>
    <td>16.</td>
    <td>22.</td>
    <td>20.</td>
    <td>20.</td>
  </tr>
  <tr>
    <td>\( \sigma_f \)</td>
    <td>15.</td>
    <td>15.</td>
    <td>12.</td>
    <td>12.</td>
    <td>15.</td>
    <td>17.</td>
    <td>15.</td>
  </tr>
  <tr>
    <td>\( \nu \sigma_f \)</td>
    <td>55.</td>
    <td>55.</td>
    <td>44.</td>
    <td>44.</td>
    <td>55.</td>
    <td>55.</td>
    <td>50.</td>
  </tr>
  <tr>
    <td>eta</td>
    <td>2.75</td>
    <td>2.75</td>
    <td>2.75</td>
    <td>2.75</td>
    <td>2.5</td>
    <td>2.75</td>
    <td>2.5</td>
  </tr>
  <tr>
    <td>eta-1</td>
    <td>1.75</td>
    <td>1.75</td>
    <td>1.75</td>
    <td>1.75</td>
    <td>1.5</td>
    <td>1.75</td>
    <td>1.5</td>
  </tr>
  <tr>
    <td>\( \nu \sigma_f - \sigma_a \)</td>
    <td>35.</td>
    <td>35.</td>
    <td>29.</td>
    <td>28.</td>
    <td>33.</td>
    <td>35.</td>
    <td>30.</td>
  </tr>
  <tr>
    <td>Fissile \( \nu \sigma_f - \sigma_a \) plus fertile</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>\( \sigma_a \)</td>
    <td>40.</td>
    <td>39.</td>
    <td>34.</td>
    <td>32.</td>
    <td>38.</td>
    <td>40.</td>
    <td>35.</td>
  </tr>
  <tr>
    <td>Last row \( \times \frac{\sigma_f}{\sigma_a} \)</td>
    <td>30.</td>
    <td>29.25</td>
    <td>27.2</td>
    <td>24.</td>
    <td>25.91</td>
    <td>34.</td>
    <td>26.26</td>
  </tr>
  <tr>
    <td>Relative flux level</td>
    <td>1.0</td>
    <td>1.182</td>
    <td>1.062</td>
    <td>1.061</td>
    <td>0.950</td>
    <td>0.882</td>
    <td>0.875</td>
  </tr>
  <tr>
    <td>Relative fissile inventory</td>
    <td>1.0</td>
    <td>0.846</td>
    <td>1.176</td>
    <td>1.179</td>
    <td>1.053</td>
    <td>1.0</td>
    <td>1.143</td>
  </tr>
  <tr>
    <td>\( N_1 / N_2 \)</td>
    <td>6.</td>
    <td>7.273</td>
    <td>4.952</td>
    <td>4.935</td>
    <td>5.650</td>
    <td>6.</td>
    <td>5.125</td>
  </tr>
  <tr>
    <td>Conversion ration, C</td>
    <td>1.5</td>
    <td>1.455</td>
    <td>1.651</td>
    <td>1.234</td>
    <td>1.284</td>
    <td>1.5</td>
    <td>1.281</td>
  </tr>
  <tr>
    <td>Relative inventory \( \div (C - 1) \)</td>
    <td>2.0</td>
    <td>1.86</td>
    <td>1.81</td>
    <td>5.04</td>
    <td>3.70</td>
    <td>2.0</td>
    <td>4.06</td>
  </tr>
  <tr>
    <td>Doubling time</td>
    <td>10.</td>
    <td>9.31</td>
    <td>9.65</td>
    <td>25.1</td>
    <td>16.8</td>
    <td>11.3</td>
    <td>20.3</td>
  </tr>
</table>

---

## Page 57

Considering the above cases apply to different fertile, fissile nuclide pairs, it is noted that any simple measure of fuel worth may be inadequate to reflect performance. Keep in mind that a special situation was treated and several contributions have been ignored, including capture products, intermediate nuclides, fission of the fertile material, space, time effects, and so on.

The effects of mixtures of these sets of nuclides can be considered in the uncoupled sense, and possible weightings assessed. Quite generally a fertile nuclide which has a large capture cross section plays a major role in fuel production while a fuel nuclide having a large absorption cross section is consumed preferentially.

The worth of a nuclide as it exists while being consumed and produced in a reactor may be quite different than its worth as loaded. It is essential in a reactor having a high breeding ratio, for example, to produce some fuel in the blanket where the reactivity importance is low; maximum fuel generation cannot be achieved if a reactivity increase associated with increase in the fuel inventory must be compensated with control rod absorptions. Certainly weighting reaction rates with the adjoint flux solution to the neutron balance equation will not satisfy needs for estimating nuclide worths.

Special significance is attached to the worth of material loaded as fuel, and only careful assessment will produce this information. Some criteria is needed on which to base worths in the sense of fueling substitution. Quite generally, such substitution will cause a difference in performance. The doubling time for a breeder would be altered. It is likely necessary to perform a detailed economic analysis for a postulated future industry satisfying some specified demand load to adequately associate worth values to individual nuclides. In such assessment, it appears necessary to consider that the expanding capability will level out, and that more than one reactor concept will be involved, especially breeders fueling converters.

---

## Page 58

Standard Definitions, Recommendations

The objectives of specifying reference or standard definitions are to promote uniformity, ease understanding and facilitate comparisons of results. Thus reference prescriptions could be offered for calculating doubling time, conversion ratio, fuel consumption, and fuel nuclide weighting. Considering that different objectives seem to require somewhat different prescriptions, suitable reference prescriptions are not found. Rather the following recommendations are made:

I. Carefully document in detail the formulations used in generating results reported.

II. Report consistent and complete information for assessment of fuel utilization (typically fuel mass balance, conversion ratio, energy per unit fuel destruction, doubling time).

III. Qualify the importance of reported results regarding their merit considering the quality of the analysis; for example, extrapolation of information obtained at a newly fueled state to predict performance history, or analysis which ignores realistic requirements for heat removal and structural integrity (design constraints) is of limited utility.

IV. When detailed analyses are done, generate and report adequate information to support extended analysis:

1. Detailed mass balances for the actinides including make-up and recycle feed, recoverable discharge, and internal and external inventories.
2. Neutron balances showing primary neutron reaction rates in the actinides.
3. Fuel utilization information including an assessment of worth of those fuels which may reasonably be expected to be available for feed including that produced and recoverable for recycle.

V. Certain information is of special interest when breeder reactors are studied, and should be reported:

---

## Page 59

1. Inventory doubling time using external feed.
2. Inventory doubling time with recycle (quasi-equilibrium).
3. An early industry doubling time.
4. Worth of excess product in a second reactor type (usually a converter).

For an early industry doubling time, it is recommended that starting with a new plant, a second, third, and fourth plant be fueled using only produced, recovered fuel after refueling requirements have been satisfied with reasonable delay in availability for refueling. Half of the time from when the first plant must be fueled to the time the fourth plant can carry full load is a measure of doubling capability in an early industry, of considerable interest along with the amount of fuel which is required as external feed.

An industry composed of a mixture of breeder reactors and converters is distinct possibility for the future. Thus it is of interest to assess the worth of recovered fuel in excess of refueling requirements as converter reactor feed. Other reasonable possibilities should also be examined. For example, one type of design may be proposed to produce much fuel to inventory a second type; not only is the early history of plants coming on line of interest, but also a future time when there could be three different types of plants involved, one a converter (or perhaps the first type would phase out).

A complete analysis includes an assessment of reliability and uncertainty in reported results. The assessment should cover the data and the methods employed and the specific formulations applied. Lacking other techniques, the effects on the results may be displayed for perturbations.

---

## Page 60

Uncertainty

The uncertainty in a reported value for a quantity which can not be uniquely defined independent of the situation may naturally be assumed to be large and the quantity probably unreliable for general use. Such is the case regarding conversion ratio. Mass balances for the nuclides of interest are judged here to be basic data and uncertainty in reported values is of considerable interest. Given uncertainty information for the reference data (nuclide concentrations and broad-energy-group microscopic cross sections), hopefully uncertainty in the calculated mass balances can be established.

To study the uncertainty associated with a quantity which depends on reaction rates, Equation 13 for the conversion ratio will be addressed. An alternative formulation would not significantly alter the aspects addressed here.

The change in conversion ratio from any cause is given directly in the limit of zero change by

\[
\frac{\partial C}{C \partial x} = \frac{\partial R_c}{R_c \partial x} - \frac{\partial X_f}{X_f \partial x}
\]

where x refers to most any variable. The collective effect of a number of changes is given, to first order, by

\[
\frac{\delta C}{C} \cong \sum_i \frac{1}{R_c} \delta X_i \frac{\partial R_c}{\partial X_i} - \frac{1}{X_f} \delta X_i \frac{\partial X_f}{\partial X_i}
\]

(55)

---

## Page 61

where \( \delta \) refers to a change in the quantity following it (as of a nuclide concentration or of a microscopic cross section).

Let us consider an appropriate, specific neutron balance for a reactor at some point in time:

<table>
  <tr>
    <th></th>
    <th></th>
  </tr>
  <tr>
    <td>Capture rate in fertile material</td>
    <td>0.48</td>
  </tr>
  <tr>
    <td>Absorption rate in fissile material</td>
    <td>0.40</td>
  </tr>
  <tr>
    <td>All other neutron losses</td>
    <td>0.12</td>
  </tr>
  <tr>
    <td>Total</td>
    <td>1.00</td>
  </tr>
</table>

This data yields a value of the conversion ratio,

\[
C = \frac{0.48}{0.40} = 1.20,
\]

a breeding condition of course.

Consider that there are uncertainties associated with the reaction rates. If there is a 95 percent confidence level of \( \pm 5 \) percent in each (normal distribution) an approximate 95 percent confidence level of uncertainty in C is given from the skewed probable distribution by

\[
C = \frac{0.48 \pm 0.024}{0.40 \pm 0.020} \approx 1.20 \pm 0.082 \approx 1.20 \left[ 1 \pm 0.068 \right]
\]

If these uncertainties were of equal density over fixed bands of \( \pm 5 \) percent, direct calculation gives the extremes of uncertainty in C as

\[
C = 1.20 \pm 0.126
\]

however, the probability density drops off to zero at the extremes.

---

## Page 62

When uncertainties are normally distributed and quantities are additive, the appropriate formulation is

\[
B \pm \sigma_r = \left( \sum_i Y_i \right) \pm \sqrt{ \sum_i \sigma_i^2 } ,
\]

where the quantities Y sum to the result B and may individually be positive or negative. Note that \( \sigma \) here refers to standard deviation (not cross section); it may represent one standard deviation or any multiple of it. A different form is desired for use here, one involving relative uncertainties,

\[
B \pm \sigma_r = B(1 \pm f_b)
\]
\[
f_b = \sqrt{ \sum_i \left[ \frac{f_i Y_i}{B} \right]^2 } ,
\]

since \( \sigma_i = f_i Y_i \) , \( B = \sum_i Y_i \) .

Considering the form of the uncertainty contribution, Equation 26, the appropriate weighting here evidently is

\[
C(1 \pm f_c) \cong \frac{R_c}{X_f} \left[ 1 \pm \sqrt{ f_c^2 + f_a^2 } \right] .
\]

precise only for \( f_a = 0 \),

where typically \( f_c = \frac{1}{R_c} \sum_i \delta X_i \left[ \frac{\partial R_c}{\partial X_i} \right] \) . Using the data above

---

## Page 63

\[
C(1 \pm f_c) \cong \frac{0.48}{0.40} \left\{ 1 \pm \sqrt{(0.05)^2 + (0.05)^2} \right\} = 1.20 \ [1 \pm 0.071].
\]

This result is in substantial agreement with the first result above.

However, one must address the situation carefully and be especially wary of the precision and meaning of uncertainty estimates, especially so when they are large.

Importance weighting may be applied given an appropriate function \( \phi^* \) which satisfies the specific situation within applied constraints.\textsuperscript{a} Typically, the local importance of capture by a fertile nuclide relative to the total importance is given by

\[
\frac{1}{I_c} N_n(r) \sigma_c(n,E) \ \phi \ (r,E) \ \phi^*(r,E) dr dE,
\]

where

\[
I_c = \int \int \sum N_n(r) \sigma_c(n,E) \ \phi \ (r,E) \ \phi^*(r,E) \ dEdr.
\]

A change in \( N \) or \( \sigma \) is expected to have a local relative importance of

\[
\frac{1}{I_c} \delta [N_b(r) \ \sigma_c(n,E)] \ \phi \ (r,E) \ \phi^* \ (r,E) \ dEdr.
\]

And the total of the contributions is the sum. Similarly there is a contribution to the fuel absorption term, and a direct result is obtained from Equation (38).

\textsuperscript{a}A suitable weighting function is not simply defined; refer to the expanding amount of literature on the subject and consider that objectives may not be satisfied by simply improving the conversion ratio.

---

## Page 64

Generally it would be fundamentally incorrect to report an uncertainty in the conversion ratio based on the above or similar analysis. Consider the uncertainty in the microscopic capture cross section of a fertile nuclide. If the cross section was actually higher than the value used, the fertile loading might simply be reduced, thereby effecting about the same reaction rates; the attempt would be made to hold \( N_{\sigma_c} \) constant in some integral sense. Consider that the cross section of structural material was high; a lower value allows decrease in the fissile-to-fertile nuclide ratio to effect a critical system which would be expected to increase the conversion ratio. Yet the above equations do not consider this aspect. More sophistication is deemed necessary. It may generally be necessary to consider any specific situation special to assess the uncertainty because of practical considerations. In analysis of a core which satisfies design, performance requirements, some changes may be admitted, others not. It will be assumed here that the heavy metal content of the fuel pins or plates (the total inventory) can not be adjusted.

A reactor plant is maintained at the state of criticality on the average during its operation. Generally the estimate of fuel conversion is accurate only if the calculation is an accurate approximation to this state; otherwise, there is a direct contribution of uncertainty. When there is a swing in the reactivity (control absorber requirement) then end-of-cycle conditions must be satisfied; these may include a small amount of neutron loss to control rods to allow operation. Those uncertainties which lead

---

## Page 65

to uncertainty regarding the satisfaction of end-of-cycle conditions will make a direct contribution to the uncertainty in the estimate of any neutron reaction rate integral, in conversion ratio and in doubling time of a power industry consisting of breeder plants.

Example Effect of Uncertainty on Breeding Ratio

The situation is considered where it is possible to adjust integrated reaction rates in the heavy metals, as by changing concentrations, the fertile and fissile loadings, or the positioning of specific fuel assemblies to alter importance. The assumption made is that if the absorption rate in fuel is adjusted a given amount, the capture rate in fertile material changes an equal amount of opposite sign. The equations for breeding ratio and the multiplication factor applied are

\[
B = \frac{R}{A}
\]

\[
k = \frac{nA}{A + R + X} = 1 \quad ; \qquad (\eta - 1)A = R + X
\]

where

B = the primitive breeding ratio

R = the neutron capture rate in fertile material

A = the neutron absorption rate in fuel

X = all other neutron losses

\( \eta \) = neutrons generated per neutron absorbed in fuel in the integral sense (\( \eta \sigma_a = v \sigma_f \)).

---

## Page 66

The primary properties of the fuel are considered here to be \( \sigma_a \) and \( \eta \).
(See later discussion.) Consider that R is uncertain by \( \Delta R \). Allow some adjustment within the constraint of \( k = 1 \): \( (\eta - 1)\delta A = \delta R + \Delta R \). As a first-order approximation, assume \( \delta A = -\delta R \) which might be effected by adjusting concentrations,

\[
\frac{\Delta B}{B} \approx \frac{\Delta R + \delta R}{R} - \frac{\delta A}{A} ;
\]

\[
(\eta - 1)\delta A = \delta R + \Delta R = -\delta A + \Delta R ;
\]

\[
\frac{\Delta B}{B} \approx \frac{\Delta R}{R} \left[ 1 - \frac{1}{\eta} - \frac{R}{A\eta} \right] ;
\]

\[
\frac{\Delta B}{B} \left( \frac{R}{\Delta R} \right) \approx \frac{\eta - 1 - B}{\eta} .
\]

Consider \( \eta = 2.5 \) and initial values

<table>
  <tr>
    <th></th>
    <th>Start</th>
    <th>\( \Delta R = -.05 \)</th>
    <th>Adjusted</th>
  </tr>
  <tr>
    <td>A</td>
    <td>.4</td>
    <td>.4</td>
    <td>.38</td>
  </tr>
  <tr>
    <td>R</td>
    <td>.5</td>
    <td>.45</td>
    <td>.47</td>
  </tr>
  <tr>
    <td>X</td>
    <td>.1</td>
    <td>.1</td>
    <td>.1</td>
  </tr>
  <tr>
    <td>SUM</td>
    <td>1.0</td>
    <td>.95</td>
    <td>.95</td>
  </tr>
  <tr>
    <td>\( \eta A \)</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>.95</td>
  </tr>
  <tr>
    <td>B</td>
    <td>1.25</td>
    <td>1.125</td>
    <td>1.237</td>
  </tr>
  <tr>
    <td>\( \Delta B \)</td>
    <td></td>
    <td>-.125</td>
    <td>-.013</td>
  </tr>
  <tr>
    <td>\( \frac{\Delta B}{B} \left( \frac{R}{\Delta R} \right) \)</td>
    <td></td>
    <td>1.0</td>
    <td>0.1</td>
  </tr>
</table>

---

## Page 67

Consider that A is uncertain by \( \Delta A \).

\[
(\eta - 1)(\delta A + \Delta A) = \delta R
\]

Assume \( \delta A = -\delta R \); \quad \( (\eta - 1)(\delta A + \Delta A) = -\delta A \)

\[
(\eta - 1)\Delta A + \eta \delta A = 0 \quad ;
\]

\[
\delta A = -\frac{(\eta - 1)\Delta A}{\eta} \quad ;
\]

\[
\delta R = \frac{(\eta - 1)\Delta A}{\eta} \quad ;
\]

\[
\frac{\Delta B}{B} \approx \frac{\delta R}{R} - \frac{(\delta A + \Delta A)}{A} \quad ;
\]

\[
\frac{\Delta B}{B} = \frac{\Delta A}{A} \frac{\eta - 1 - B}{\eta B} \quad ;
\]

\[
\frac{\Delta B}{B} \frac{A}{\Delta A} \approx \frac{\eta - 1 - B}{\eta B} \quad .
\]

<table>
  <tr>
    <th>Start</th>
    <th>\( \Delta A = +.05 \)</th>
    <th>Adjusted</th>
  </tr>
  <tr>
    <td>A</td>
    <td>.4</td>
    <td>.45</td>
    <td>.42</td>
  </tr>
  <tr>
    <td>R</td>
    <td>.5</td>
    <td>.5</td>
    <td>.53</td>
  </tr>
  <tr>
    <td>X</td>
    <td>.1</td>
    <td>.1</td>
    <td>.1</td>
  </tr>
  <tr>
    <td>SUM</td>
    <td>1.0</td>
    <td>1.05</td>
    <td>1.05</td>
  </tr>
  <tr>
    <td>\( \eta A \)</td>
    <td>1.0</td>
    <td>1.125</td>
    <td>1.05</td>
  </tr>
  <tr>
    <td>B</td>
    <td>1.25</td>
    <td>1.111</td>
    <td>1.262</td>
  </tr>
  <tr>
    <td>\( \Delta B \)</td>
    <td></td>
    <td>-.139</td>
    <td>+0.012</td>
  </tr>
  <tr>
    <td>\( \frac{\Delta B}{B} \left( \frac{A}{\Delta A} \right) \)</td>
    <td></td>
    <td>-.89</td>
    <td>.077</td>
  </tr>
</table>

---

## Page 68

Consider that \( \eta \) is uncertain by \( \Delta \eta \).

\[
A \Delta \eta + (\eta - 1) \delta A = \delta R
\]

Assume \( \delta A = -\delta R \); \quad \( A \Delta \eta + (\eta - 1) \delta A = -\delta A \)

\[
A \Delta \eta + \eta \delta A = 0 \quad ;
\]

\[
\delta A = -\frac{A \Delta \eta}{\eta} \quad ;
\]

\[
\delta R = \frac{A \Delta \eta}{\eta} \quad ;
\]

\[
\frac{\Delta B}{B} \approx \frac{\delta R}{R} - \frac{\delta A}{A} = \frac{A \Delta \eta}{R \eta} + \frac{\Delta \eta}{\eta} \quad ;
\]

\[
\frac{\Delta B}{B} \approx \frac{\Delta \eta}{\eta} \left[ \frac{B + 1}{B} \right] \quad ;
\]

\[
\frac{\Delta B}{B} \frac{\eta}{\Delta \eta} \approx \frac{B + 1}{B} \quad .
\]

<table>
  <tr>
    <th>Start</th>
    <th>\( \Delta \eta = -.05 \)</th>
    <th>Adjusted</th>
  </tr>
  <tr>
    <td>A</td>
    <td>.4</td>
    <td>.4</td>
    <td>.408</td>
  </tr>
  <tr>
    <td>R</td>
    <td>.5</td>
    <td>.5</td>
    <td>.492</td>
  </tr>
  <tr>
    <td>X</td>
    <td>.1</td>
    <td>.1</td>
    <td>.1</td>
  </tr>
  <tr>
    <td>SUM</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.000</td>
  </tr>
  <tr>
    <td>\( \eta A \)</td>
    <td>1.0</td>
    <td>.980</td>
    <td>.9996</td>
  </tr>
  <tr>
    <td>B</td>
    <td>1.25</td>
    <td>1.25</td>
    <td>1.206</td>
  </tr>
  <tr>
    <td>\( \Delta B \)</td>
    <td></td>
    <td></td>
    <td>-.044</td>
  </tr>
  <tr>
    <td>\( \frac{\Delta B}{B} \left( \frac{A}{\Delta A} \right) \)</td>
    <td></td>
    <td></td>
    <td>1.76</td>
  </tr>
</table>

---

## Page 69

Consider that X is uncertain by \( \Delta X \).

\[(\eta-1)\delta A = \delta R + \Delta X\]

Assume \( \delta A = -\delta R \); \quad \( \eta \delta A = \Delta X \);

\[
\delta A = \frac{\Delta X}{\eta} \quad ;
\]
\[
\delta R = \frac{-\Delta X}{\eta} \quad ;
\]
\[
\frac{\Delta B}{B} \approx \frac{-\Delta X}{R \eta} - \frac{\Delta X}{A \eta} = \frac{-\Delta X}{X} \left[ \frac{X}{\eta} \left( \frac{1}{R} + \frac{1}{A} \right) \right];
\]
\[
\frac{\Delta B}{B} \approx \frac{-\Delta X}{X} \left[ \frac{X}{\eta A} \left( \frac{B+1}{B} \right) \right].
\]

<table>
  <tr>
    <th></th>
    <th>Start</th>
    <th>\( \Delta X = .05 \)</th>
    <th>Adjusted</th>
  </tr>
  <tr>
    <td>A</td>
    <td>.4</td>
    <td>.4</td>
    <td>.42</td>
  </tr>
  <tr>
    <td>R</td>
    <td>.5</td>
    <td>.5</td>
    <td>.48</td>
  </tr>
  <tr>
    <td>X</td>
    <td>.1</td>
    <td>.05</td>
    <td>.15</td>
  </tr>
  <tr>
    <td>SUM</td>
    <td>1.0</td>
    <td>.95</td>
    <td>1.05</td>
  </tr>
  <tr>
    <td>\( \eta A \)</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>1.05</td>
  </tr>
  <tr>
    <td>B</td>
    <td>1.25</td>
    <td>1.25</td>
    <td>1.143</td>
  </tr>
  <tr>
    <td>\( \Delta B \)</td>
    <td>0</td>
    <td>-.107</td>
    <td></td>
  </tr>
  <tr>
    <td>\( \frac{\Delta B}{B} \left( \frac{X}{\Delta X} \right) \)</td>
    <td></td>
    <td></td>
    <td>-.171</td>
  </tr>
</table>

---

## Page 70

The results for the approximation equations are summarized below; they are adequate approximations.

<table>
  <tr>
    <th>Contributor</th>
    <th>Relative Effect</th>
    <th>Equation</th>
    <th>Example</th>
  </tr>
  <tr>
    <td>Fertile Capture</td>
    <td>\( \frac{\Delta B}{B} \left( \frac{R}{\Delta R} \right) \)</td>
    <td> \( \frac{\eta - 1 - B}{\eta} \)</td>
    <td>0.10</td>
  </tr>
  <tr>
    <td>Fuel Absorption</td>
    <td>\( \frac{\Delta B}{B} \left( \frac{A}{\Delta A} \right) \)</td>
    <td> \( \frac{\eta - 1 - B}{\eta B} \)</td>
    <td>0.08</td>
  </tr>
  <tr>
    <td>Fuel \( \eta \)</td>
    <td>\( \frac{\Delta B}{B} \left( \frac{\eta}{\Delta \eta} \right) \)</td>
    <td> \( \frac{B + 1}{B} \)</td>
    <td>1.8</td>
  </tr>
  <tr>
    <td>Other Losses</td>
    <td>\( \frac{\Delta B}{B} \left( \frac{X}{\Delta X} \right) \)</td>
    <td> \( - \frac{X}{\eta A} \left( \frac{B + 1}{B} \right) \)</td>
    <td>-0.18</td>
  </tr>
</table>

Clearly the relative error in \( \eta \) is of primary concern. Some results are sensitive to the specific values of \( \eta \) and \( B \) and therefore quite dependent on the specific situation. Finally, the analysis presupposes that the adjustments can be made—are not only physically possible but reasonable within core design restraints—and that the low order approximation of importance produces reasonable results. It is quite likely that imposing physical and practical constraints causes symmetrical uncertainty data (as of cross sections) to produce unsymmetrical uncertainties in results.

Note that the compensation significantly reduced the effect of uncertainty in reaction rate on breeding ratio for capture in fertile or absorption in fissile material:

---

## Page 71

<table>
  <tr>
    <th>Contributor</th>
    <th colspan="2">Relative Effect</th>
  </tr>
  <tr>
    <th></th>
    <th>Uncompensated</th>
    <th>Compensated</th>
  </tr>
  <tr>
    <td>Fertile Capture</td>
    <td>1.0</td>
    <td>0.10</td>
  </tr>
  <tr>
    <td>Fuel Absorption</td>
    <td>-0.89</td>
    <td>0.08</td>
  </tr>
  <tr>
    <td>Fuel \( \eta \)</td>
    <td>0</td>
    <td>1.8</td>
  </tr>
  <tr>
    <td>Other Losses</td>
    <td>0</td>
    <td>-0.18</td>
  </tr>
</table>

Of course if the "other losses" are uncertain, there will be an effect on the conversion ratio, not reflected by the uncompensated result. So the neutron balance must be considered. If a core design has been optimized with reference cross sections, it may not be possible to achieve the full reduction in uncertainty indicated above from the uncompensated ease to the compensated one.

Uncertainty in the value of \( \eta \) of the fuel is identified as of most importance in the situation considered above.

It is also of interest to consider that more than one fertile nuclide and more than one fissile nuclide are involved. Consider two of each.

Since
\[
\frac{\Delta B}{B} = \left( \frac{\delta R_1 + \delta R_2}{R_1 + R_2} \right) - \left( \frac{\delta A_1 + \delta A_2}{A_1 + A_2} \right),
\]
\[
\frac{\Delta B}{B} = \frac{\delta R_1}{R_1} \left[ \frac{R_1}{R_1 + R_2} \right] + \frac{\delta R_2}{R_2} \left[ \frac{R_2}{R_1 + R_2} \right]
\]
\[
- \frac{\delta A_1}{A_1} \left[ \frac{A_1}{A_1 + A_2} \right] - \frac{\delta A_2}{A_2} \left[ \frac{A_2}{A_1 + A_2} \right].
\]

---

## Page 72

Thus the uncertainty contribution to that in B from a specific nuclide is proportional to its relative contribution to the total reaction rate of the type of interest.

When two fuels are involved, we should consider the effect of uncertainty in \( \eta \) specifically;

\[
A_1(\eta_1-1) + A_2(\eta_2-1) = R + X
\]

consider

\[
A_1 \Delta \eta_1 + \delta A_1(\eta_1-1) + \delta A_2(\eta_2-1) = \delta R
\]

Assume

\[
\delta A_1 + \delta A_2 = -\delta R
\]

and that

\[
\frac{\delta A_1}{A_1} = \frac{\delta A_2}{A_2} \quad \text{or that} \quad \delta A_2 = \delta A_1 \left( \frac{A_2}{A_1} \right)
\]

\[
A_1 \Delta \eta_1 + \delta A_1 \left[ (\eta_1-1) + \frac{A_2}{A_1} (\eta_2-1) \right] = -\delta A_1 \left( \frac{A_1 + A_2}{A_1} \right)
\]

\[
\delta A_1 = -\Delta \eta_1 \left( \frac{A_1^2}{A_1 \eta_1 + A_2 \eta_2} \right)
\]

\[
\delta A_2 = -\Delta \eta_1 \left( \frac{A_2 A_1}{A_1 \eta_1 + A_2 \eta_2} \right)
\]

\[
\delta R = +\Delta \eta_1 \left[ \frac{A_1 (A_1 + A_2)}{A_1 \eta_1 + A_2 \eta_2} \right]
\]

---

## Page 73

\[
\frac{\Delta B}{B} \approx + \Delta \eta_1 \left( \frac{B+1}{B} \right) \left( \frac{A_1}{A_1 \eta_1 + A_2 \eta_2} \right)
\]

\[
\frac{\Delta B}{B} \left( \frac{\eta_1}{\Delta \eta_1} \right) \approx + \left( \frac{B+1}{B} \right) \left( \frac{A_1 \eta_1}{A_1 \eta_1 + A_2 \eta_2} \right)
\]

a weighting on the relative amount of neutron production.

It may be desirable to re-interpret the basic cross section data of the fuel. Let us consider that \( \nu \) is known and that the equations are given by considering the fission rate F and the capture rate U in fuel.

\[
B = \frac{R}{F + U}
\]

\[
k = \frac{\nu F}{F + U + R + X} = 1
\]

without compensation,

\[
\frac{\Delta B}{B} \approx \frac{\delta R}{R} - \frac{\delta F}{F} \left( \frac{F}{F+U} \right) - \frac{\delta U}{U} \left( \frac{U}{F+U} \right)
\]

That is

\[
\frac{\Delta B}{B} \left( \frac{F}{\delta F} \right) = - \frac{F}{F+U} = - \frac{F}{A}
\]

\[
\frac{\Delta B}{B} \left( \frac{U}{\delta U} \right) = - \frac{U}{F+U} = - \frac{U}{A}
\]

Consider compensation in the sense of \( \delta A = -\delta R \), given uncertainty in F or U. Assuming \( -\delta R = \delta A = \delta U + \delta F \) and \( \frac{\delta U}{U} = \frac{\delta F}{F} \), the compensated results obtained are:

---

## Page 74

\[
\frac{\Delta B}{B} \left( \frac{F}{\Delta F} \right) \approx + F \left[ \left( \frac{\nu - 1}{\nu} \right) \left( \frac{B + 1}{B} \right) - \frac{B}{R} \right] ;
\]

\[
\frac{\Delta B}{B} \left( \frac{U}{\Delta U} \right) \approx - \frac{U}{\nu F} \left( \frac{UB^2 + RB + R}{BR} \right)
\]

Consider the example case above and letting U = 0.12,

\[
\frac{\Delta B}{B} \left( \frac{F}{\Delta F} \right) \approx -0.3 ,
\]

\[
\frac{\Delta B}{B} \left( \frac{U}{\Delta U} \right) \approx -0.24 .
\]

Without compensation, these have values of -0.7 and -0.3 respectively. Assuming that such compensation is necessary and can be achieved, the indication is that uncertainty in either the fuel fission cross section or the fuel capture cross section leads to more uncertainty in the breeding ratio (with compensation) than does the uncertainty in the fertile material capture cross section (or than the absorption cross section of the fuel given \(\eta\)), in the relative sense. Reasonable compensation does not as dramatically reduce the associated uncertainty in the breeding ratio as it can in the case of fertile capture.

It is noted that a more sophisticated mathematical analysis of uncertainty is desirable than the rather pedestrian discussion above.\(^{10}\) Still there is considerable utility in applying such analysis to assess the situation in a direct way which is readily understood if the limitation on interpretation and use of such results is recognized.

---

## Page 75

There is difficulty associated with analysis of the effects of uncertainties associated with cross sections. Establishing realistic uncertainty data is quite difficult considering the nature of experimental measurements. Also, data is normalized in some sense to effect agreement with integral measurements in the generation of "evaluated" data which is then used in analysis; this procedure reduces uncertainty of the data, but the remaining uncertainty is not easily established. Quite generally the analyst attempts a reasonable assessment by selection from the possibilities. Often aspects not considered lead to more uncertainty than predicted, while results are reported as if they were absolute.

---

## Page 76

1. M. W. Rosenthal, et al., "A Comparative Evaluation of Advanced Converters," USAEC Report ORNL-3686 (January 1965).

2. H. L. Wyckoff and P. Greebler, "Definitions of Breeding Ratio and Doubling Time," Nuclear Technology 21: 158 (1974).

3. NUS Corporation, "Guide for Economic Evaluation of Nuclear Reactor Plant Designs," USAEC Report NUS-531 (January 1967).

4. P. V. Evans, Ed., "Appendix: Definitions of Fast Reactor Breeding and Inventory," Proc. London Conf. Fast Breeder Reactors, p. 947, Pergamon Press, New York (1967).

5. K. O. Ott, "An Improved Definition of the Breeding Ratio for Fast Reactors," Trans. Amer. Nucl. Soc. 12: 719 (1969).

6. P. Goldschmidt, "Breeding Ratio for Fast Reactors," Nucl. Appl. Technol. 9: 450 (1970).

7. C. R. Adkins, "The Breeding Ratio with Correlation to Doubling Time and Fuel Cycle Reactivity Variation," Nucl. Technol. 13: 114 (1972).

8. R. W. Hardie, R. P. Omberg and R. B. Rothrock, "Implications of Recent Trends on LMFBR Performance Characteristics," ANS Atlanta Topical Meeting (September 1974).

9. Karl O. Ott and Robert C. Borg, "Derivation of Consistent Measures for the Doubling of Fast Breeder Reactor Fuel," Purdue University PNE-76-108 (March 1976).

10. G. P. Cecchini and M. Salvatores, "Advances in Generalized Perturbation Theory," NS & E Technical Note, p. 304 46 (November 1971).

---

## Page 77



---

## Page 78

INTERNAL DISTRIBUTION

1-3.  L. S. Abbott
4.    E. J. Allen
5.    D. E. Bartine
6.    L. L. Bennett
7.    R. H. Chapman
8.    R. L. Childs
9.    C. M. Cox
10.   S. N. Cramer
11.   F. L. Culler
12.   G. W. Cunningham
13.   J. G. Delene
14.   J. D. Drischler
15.   J. R. Engel
16.   W. W. Engle, Jr.
17.   G. F. Flanagan
18.   W. E. Bord
19.   T. B. Fowler
20.   E. H. Gift
21.   H. Goldstein, consultant
22.   N. M. Greene
23.   J. D. Jenkins
24.   H. T. Kerr
25.   R. A. Lillie
26.   F. C. Maienschein
27.   A. J. Miller
28.   F. R. Mynatt
29.   C. W. Nestor
30.   E. M. Oblow
31.   R. W. Peelle
32.   F. G. Perey
33.   A. M. Perry
34.   L. M. Petrie
35.   H. Postma
36.   B. E. Prince
37.   D. L. Reed
38.   W. A. Rhoades
39.   J. C. Robinson
40.   D. L. Selby
41.   D. B. Simpson
42.   T. M. Sims
43.   J. H. Swanks
44.   J. S. Tang
45.   W. E. Thomas
46.   M. L. Tobias
47.   E. T. Tomlinson
48-58. D. R. Vondy
59.    C. R. Weisbin
60.    G. E. Whitesides
61.    A. Zucker
62.    Paul Greebler, consultant
63.    W. W. Havens, consultant
64.    A. F. Henry, consultant
65.    R. E. Uhrig, consultant
66-67. Central Research Library
68.    Y-12 Document Reference Section
69-70. Laboratory Records Department
71.    Laboratory Records, ORNL, RC
72.    ORNL Patent Office
73-85. NPD Reports Office

EXTERNAL DISTRIBUTION

86-87. Energy Research and Development Administration, Division of Reactor Development and Demonstration, Washington, DC 20545: Director

88. Energy Research and Development Administration, Oak Ridge Operations, Research and Technical Support Division, P. O. Box E, Oak Ridge, TN 37830: Director

---

## Page 79

89-115. Technical Information Center (TIC)

116. Paul Dickson, Westinghouse Advanced Reactors Division, P. O. Box 158, Madison, Pennsylvania 15663

117. Dick Doncals, Westinghouse Advanced Reactors Division, P. O. Box 158, Madison, Pennsylvania 15663

118. Ralph Cerbone, Manager, GCFR Nuclear Analysis Branch, General Atomics, Inc., P. O. Box 81608, San Diego, California 92138

119. Wolfgang Barthold, Argonne National Laboratory, 9700 South Cass Avenue, Argonne, Illinois 60439

120. Bob Neuhold, Energy Research and Development Administration, Washington, D. C. 20545

121. John Lewellan, Energy Research and Development Administration, Washington, D. C. 20545

122. Phil Hemmig, Energy Research and Development Administration, Washington, D. C. 20545

123. Sterling Bailey, General Electric Company, Breeder Reactor Department, 310 DeGuigne Drive, Sunnyvale, California 94086