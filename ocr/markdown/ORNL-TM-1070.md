# ORNL-TM-1070



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
for the
U. S. ATOMIC ENERGY COMMISSION
ORNL - TM - 1070

STABILITY ANALYSIS OF THE MOLTEN-SALT
REACTOR EXPERIMENT

S. J. Ball
T. W. Kerlin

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

ORNL-TM-1070

Contract No. W-7405-eng-26

RELEASED FOR ANNOUNCEMENT IN NUCLEAR SCIENCE ABSTRACTS

STABILITY ANALYSIS OF THE MOLTEN-SALT REACTOR EXPERIMENT

S. J. Ball
Instrumentation and Controls Division

T. W. Kerlin
Reactor Division

LEGAL NOTICE
This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe privately owned rights; or
B. Assumes any liability with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.

As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or otherwise has access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

DECEMBER 1965

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

---

## Page 4

[Image of a table with columns labeled: "Time (s)", "Distance (m)", "Speed (m/s)"]

---

## Page 5

CONTENTS

Abstract ......................................................... 1
1. Introduction .................................................. 1
2. Description of the MSRE ................................. 2
3. Review of Studies of MSRE Dynamics ..................... 6
4. Description of Theoretical Models ....................... 7
   Core Fluid Flow and Heat Transfer ..................... 7
   Neutron Kinetics ........................................ 14
   Heat Exchanger and Radiator ............................ 16
   Fluid Transport and Heat Transfer in Connecting Piping .... 16
   Xenon Behavior ........................................... 16
   Delayed Power ............................................ 16
5. Stability Analysis Results ............................... 18
   Transient Response ....................................... 18
   Closed-Loop Frequency Response ......................... 19
   Open-Loop Frequency Response ........................... 23
   Pole Configuration ...................................... 25
6. Interpretation of Results ............................... 27
   Explanation of the Inherent Stability Characteristics .... 27
   Interpretation of Early Results ........................ 31
7. Perturbations in the Model and the Design Parameters ...... 34
   Effects of Model Changes ............................... 34
   Effects of Parameter Changes ........................... 35
   Effects of Design Uncertainties ....................... 40
8. Conclusions ................................................ 42
References .................................................. 45
Appendix A. Model Equations ............................... 49
Appendix B. Coefficients Used in the Model Equations ........ 67
Appendix C. General Description of MSRE Frequency-Response Code .................................................. 71
Appendix D. Stability Extrema Calculation .................. 75

---

## Page 6

---

---

## Page 7

STABILITY ANALYSIS OF THE MOLTEN-SALT REACTOR EXPERIMENT

S. J. Ball    T. W. Kerlin

Abstract

A detailed analysis shows that the Molten-Salt Reactor Experiment is inherently stable. It has sluggish transient response at low power, but this creates no safety or operational problems. The study included analysis of the transient response, frequency response, and pole configuration. The effects of changes in the mathematical model for the system and in the characteristic parameters were studied. A systematic analysis was also made to find the set of parameters, within the estimated uncertainty range of the design values, that gives the least stable condition. The system was found to be inherently stable for this condition, as well as for the design condition.

The system stability was underestimated in earlier studies of MSRE transient behavior. This was partly due to the approximate model previously used. The estimates of the values for the system parameters in the earlier studies also led to less stable predictions than current best values.

The stability increases as the power level increases and is largely determined by the relative reactivity contributions of the prompt feedback and the delayed feedback. The large heat capacities of system components, low heat transfer coefficients, and fuel circulation cause the delayed reactivity feedback.

1. Introduction

Investigations of inherent stability constitute an essential part of a reactor evaluation. This is particularly true for a new type of system, such as the MSRE. The first consideration in such an analysis is to determine whether the system possesses inherent self-destruction tendencies. Other less important but significant considerations are the influence of inherent characteristics on control system requirements and the possibility of conducting experiments that require constant conditions for extended periods.

---

## Page 8

Several approaches may be used for stability analysis. A complete study of power reactor dynamics would take into account the inherent nonlinearity of the reactivity feedback. It is not difficult to calculate the transient response of nonlinear systems with analog or digital computers. On the other hand, it is not currently possible to study the stability of multicomponent nonlinear systems in a general fashion. The usual method is to linearize the feedback terms in the system equations and use the well-developed methods of linear-feedback theory for stability analysis. This leads to the use of the frequency response (Bode plots or Nyquist plots) or root locus for stability analysis. This study included nonlinear transient-response calculations and linearized frequency-response and root-locus calculations.

The stability of a dynamic system can depend on a delicate balance of the effects of many components. This balance may be altered by changes in the mathematical model for the system or by changes in the values of the parameters that characterize the system. Since neither perfect models nor exact parameters can be obtained, the effect of changes in each of these on predicted stability should be determined, as was done in this study.

The transient and frequency responses obtained in a stability analysis are also needed for comparison with results of dynamic tests on the system. The dynamic tests may indicate that modifications in the theoretical model or in the design data are needed. Such modifications can provide a confirmed model that may be used for interpreting any changes possibly observed in the MSRE dynamic behavior in subsequent operation and for predicting, with confidence, the stability of other similar systems.

2. Description of the MSRE

The MSRE is a graphite-moderated, circulating-fuel reactor with fluoride salts of uranium, lithium, beryllium, and zirconium as the fuel.1 The basic flow diagram is shown in Fig. 1. The molten fuel-bearing salt enters the core matrix at the bottom and passes up through the core in channels machined out of 2-in. graphite blocks. The 10 Mw of heat

---

## Page 9

Fig. 1. MSRE Basic Flow Diagram.

---

## Page 10

generated in the fuel and transferred from the graphite raises the fuel temperature from 1175°F at the inlet to 1225°F at the outlet. When the system operates at lower power, the flow rate is the same as at 10 Mw, and the temperature rise through the core decreases. The hot fuel salt travels to the primary heat exchanger, where it transfers heat to a non-fueled secondary salt before reentering the core. The heated secondary salt travels to an air-cooled radiator before returning to the primary heat exchanger.

Dynamically, the two most important characteristics of the MSRE are that the core is heterogeneous and that the fuel circulates. Since this combination of important characteristics is uncommon, a detailed study of stability was required. The fuel circulation acts to reduce the effective delayed-neutron fraction, to reduce the rate of fuel temperature change during a power change, and to introduce delayed fuel-temperature and neutron-production effects. The heterogeneity introduces a delayed feedback effect due to graphite temperature changes.

The MSRE also has a large ratio of heat capacity to power production. This indicates that temperatures will change slowly with power changes. This also suggests that the effects of the negative temperature coefficients will appear slowly, and the system will be sluggish. This type of behavior, which is more pronounced at low power, is evident in the results of this study.

Another factor that contributes to the sluggish time response is the heat sink - the air radiator. An approximate time constant for heating and cooling the entire primary and secondary system was found by considering all the salt, graphite, and metal as one lumped heat capacity that dumps heat through a resistance into the air (sink), as indicated in Fig. 2. For the reactor operating at 10 Mw with a mean reactor temperature of about 1200°F and a sink temperature of about 200°F, the effective resistance must be

\[
\frac{1200^{\circ}F - 200^{\circ}F}{10\ \text{Mw}} = 100^{\circ}F/\text{Mw}
\]

Thus the overall time constant is

---

## Page 11

ORNL-DWG 65-9810

REACTOR
HEAT CAPACITY \( \approx 12 \) Mw·sec/\( ^\circ \)F

RESISTANCE VARIES WITH AIR FLOW RATE

SINK TEMPERATURE
MEAN AIR TEMPERATURE VARIES WITH AIR FLOW RATE

Fig. 2. MSRE Heat Transfer System with Primary and Secondary System Considered as One Lump.

---

## Page 12

12 \(\frac{\text{Mw}\cdot\text{sec}}{\text{°F}} \times 100 \frac{\text{°F}}{\text{Mw}} = 1200 \text{ sec}\)
\[
= 20 \text{ min}.
\]

For the reactor operating at 1 Mw, the sink temperature increases to about 400°F. This is due to a reduction in cooling air flow provided at low power to keep the fuel temperature at 1225°F at the core exit. In this case the resistance is

\[
\frac{1200^{\circ}\text{F} - 400^{\circ}\text{F}}{1 \text{ Mw}} = 800^{\circ}\text{F/Mw},
\]

and the overall time constant becomes

\[
12 \frac{\text{Mw}\cdot\text{sec}}{\text{°F}} \times 800 \frac{\text{°F}}{\text{Mw}} = 9600 \text{ sec}
\]
\[
\approx 3 \text{ hr}.
\]

This very long time-response behavior would not be as pronounced with a heat sink such as a steam generator, where the sink temperatures would be considerably higher.

3. Review of Studies of MSRE Dynamics

Three types of studies of MSRE dynamics were previously made:
(1) transient-behavior analyses of the system during normal operation with an automatic controller, (2) abnormal-transient and accident studies, and (3) transient-behavior analyses of the system without external control. The automatic rod control system operates in either a neutron-flux control mode, for low-power operation, or in a temperature control mode at higher powers.2 The predicted response of the reactor under servo control for large changes in load demand indicated that the system is both stable and controllable. The abnormal-transient and accident studies showed that credible transients are not dangerous.3

The behavior of the reactor without servo control was initially investigated in 1960 and 1961 by Burke.4-7 A subsequent controller study by Ball8 in 1962 indicated that the system had greater inherent stability

---

## Page 13

than predicted by Burke. Figure 3 shows comparable transient responses for the two cases. The differences in predicted response are due to differences both in the model and in the parameters used and will be discussed in detail in Section 6.

There are two important aspects of the MSRE's inherent stability characteristics that were observed in the earlier studies. First, the reactor tends to become less stable at lower powers, and second, the period of oscillation is very long and increases with lower powers. As shown in Fig. 3, the period is about 9 min at 1 Mw, so any tendency of the system to oscillate can be easily controlled. Also, since the system is self-stabilizing at higher powers, it would not tend to run away, or as in this case, creep away. The most objectionable aspect of inherent oscillations would be their interference with tests planned for the reactor without automatic control.

4. Description of Theoretical Models

Several different models have been used in the dynamic studies of the MSRE. Also, because the best estimates of parameter values were modified periodically, each study was based on a different set of parameters. Since the models and parameters are both important factors in the prediction of stability, their influence on predicted behavior was examined in this study. Tables 1, 2, and 3 summarize the various models and parameter sets used. Table 1 lists the parameters for each of the three studies, Table 2 indicates how each part of the reactor was represented in the three different models, and Table 3 indicates which model was used for each study. The three models are referred to subsequently as the "Reduced," "Intermediate," and "Complete" models, as designated in Table 2. The models are described in this section, and the equations used are given in Appendix A. The coefficients for each case are listed in Appendix B.

Core Fluid Flow and Heat Transfer

A typical scheme for representing the thermal dynamics of the MSRE core is shown in Fig. 4. The arrows indicating heat transfer require additional explanation. It was desired to base the calculation of heat

---

## Page 14

Fig. 3. Response of MSRE Without Controller to Decrease in Load Demand.

---

## Page 15

Table 1. Summary of Parameter Values Used in MSRE Kinetics Studies

<table>
  <tr>
    <th>Parameter</th>
    <th>Burke 1961</th>
    <th>Ball 1962</th>
    <th>Present Study</th>
  </tr>
  <tr>
    <td>Fuel reactivity coefficient, °F<sup>-1</sup></td>
    <td>-3.3 \times 10^{-5}</td>
    <td>-2.8 \times 10^{-5}</td>
    <td>-4.84 \times 10^{-5}</td>
  </tr>
  <tr>
    <td>Graphite reactivity coefficient, °F<sup>-1</sup></td>
    <td>-6.0 \times 10^{-5}</td>
    <td>-6.0 \times 10^{-5}</td>
    <td>-3.7 \times 10^{-5}</td>
  </tr>
  <tr>
    <td>Fuel heat capacity, Mw·sec/°F</td>
    <td>4.78</td>
    <td>4.78</td>
    <td>4.19</td>
  </tr>
  <tr>
    <td>Effective core size, ft<sup>3</sup></td>
    <td>20.3</td>
    <td>24.85</td>
    <td>22.5</td>
  </tr>
  <tr>
    <td>Heat transfer coefficient from fuel to graphite, Mw/°F</td>
    <td>0.02</td>
    <td>0.0135</td>
    <td>0.02</td>
  </tr>
  <tr>
    <td>Fraction of power generated in fuel</td>
    <td>0.94</td>
    <td>0.94</td>
    <td>0.934</td>
  </tr>
  <tr>
    <td>Delayed power fraction (gamma heating)</td>
    <td>0.064</td>
    <td>0.064</td>
    <td>0.0564</td>
  </tr>
  <tr>
    <td>Delayed power time constant, sec</td>
    <td>12</td>
    <td>12</td>
    <td>188</td>
  </tr>
  <tr>
    <td>Core transit time, sec</td>
    <td>7.63</td>
    <td>9.342</td>
    <td>8.46</td>
  </tr>
  <tr>
    <td>Graphite heat capacity, Mw·sec/°F</td>
    <td>3.75</td>
    <td>3.528</td>
    <td>3.58</td>
  </tr>
  <tr>
    <td colspan="4">Nuclear data</td>
  </tr>
  <tr>
    <td>Prompt-neutron lifetime (sec)</td>
    <td>0.0003</td>
    <td>0.00038</td>
    <td>0.00024</td>
  </tr>
  <tr>
    <td>Total delayed-neutron fraction</td>
    <td>0.0064</td>
    <td>0.0064</td>
    <td>0.00666</td>
  </tr>
  <tr>
    <td>Effective delayed-neutron fraction for one-group approximation</td>
    <td>0.0036</td>
    <td>0.0041</td>
    <td>(0.0036)<sup>a</sup></td>
  </tr>
  <tr>
    <td>Effective decay constant for one-group approximation, sec<sup>-1</sup></td>
    <td>0.0838</td>
    <td>0.0838</td>
    <td>(0.133)<sup>a</sup></td>
  </tr>
  <tr>
    <td>Fuel transit time in external primary circuit, sec</td>
    <td>14.37</td>
    <td>17.03</td>
    <td>16.73</td>
  </tr>
  <tr>
    <td>Total secondary loop coolant transit time, sec</td>
    <td>24.2</td>
    <td>24.2</td>
    <td>21.48</td>
  </tr>
</table>

<sup>a</sup> Six groups used; see Appendix B for individual delayed-neutron fractions (β) and decay constants (λ).

---

## Page 16

Table 2. Description of Models Used in MSRE Kinetics Studies

<table>
  <tr>
    <th></th>
    <th>Reduced Model</th>
    <th>Intermediate Model</th>
    <th>Complete Model</th>
  </tr>
  <tr>
    <td>Number of core regions</td>
    <td>1</td>
    <td>9</td>
    <td>9</td>
  </tr>
  <tr>
    <td>Number of delayed-neutron groups</td>
    <td>1</td>
    <td>1</td>
    <td>6</td>
  </tr>
  <tr>
    <td>Dynamic circulating precursors<sup>a</sup></td>
    <td>No</td>
    <td>No</td>
    <td>Yes</td>
  </tr>
  <tr>
    <td>Fluid transport lags<sup>b</sup></td>
    <td>First order</td>
    <td>Fourth-order Padé</td>
    <td>Pure delay</td>
  </tr>
  <tr>
    <td>Fluid-to-pipe heat transfer</td>
    <td>No</td>
    <td>Yes</td>
    <td>Yes</td>
  </tr>
  <tr>
    <td>Number of heat exchanger lumps</td>
    <td>1</td>
    <td>1</td>
    <td>10</td>
  </tr>
  <tr>
    <td>Number of radiator lumps</td>
    <td>1</td>
    <td>1</td>
    <td>10</td>
  </tr>
  <tr>
    <td>Xenon reactivity</td>
    <td>No</td>
    <td>No</td>
    <td>Yes</td>
  </tr>
</table>

<sup>a</sup> In the first two models, the reduced effective delayed-neutron fraction due to fuel circulation was assumed equal to the steady-state value. In the third model, the transient equations were treated explicitly (see Appendix A for details).

<sup>b</sup> The Laplace transform of a time lag, \( \tau \), is \( e^{-\tau s} \). The first order approximation is \( 1/(1 + \tau s) \). The fourth order Padé approximation is the ratio of two fourth-order polynomials in \( \tau s \), which gives a better approximation of \( e^{-\tau s} \) (see Appendix A).

Table 3. Models Used in the Various MSRE Kinetics Studies

<table>
  <tr>
    <th>Study</th>
    <th>Model Used</th>
  </tr>
  <tr>
    <td>Burke 1961 analog (refs. 4-7)</td>
    <td>Reduced</td>
  </tr>
  <tr>
    <td>Ball 1962 analog (ref. 8)</td>
    <td>Intermediate</td>
  </tr>
  <tr>
    <td>1965 frequency response</td>
    <td>Complete</td>
  </tr>
  <tr>
    <td>1965 transient response</td>
    <td>Intermediate</td>
  </tr>
  <tr>
    <td>1965 extrema determination<sup>a</sup></td>
    <td>Reduced</td>
  </tr>
  <tr>
    <td>1965 eigenvalue calculations</td>
    <td>Intermediate</td>
  </tr>
  <tr>
    <td>1965 frequency response with extrema data</td>
    <td>Complete</td>
  </tr>
</table>

<sup>a</sup> The worst possible combination of parameters was used as described in Section 7.

---

## Page 17

Fig. 4. Model of Reactor Core Region; Nuclear Power Produced in all Three Subregions.

---

## Page 18

transfer rate between the graphite and the fuel stream on the difference of their average temperatures. The outlet of the first lump or "well-stirred tank" in the fuel stream is taken as the fluid average temperature. Thus a dotted arrow is shown from this point to the graphite to represent the driving force for heat transfer. However, all the mass of the fluid is in the lumps, and the heat transferred is distributed equally between the lumps. Therefore solid arrows are shown from the graphite to each fluid lump to indicate actual transfer of heat.

This model was developed by E. R. Mann* and has distinct advantages over the usual model for representing the fluid by a single lump in which the following algebraic relationship is used to define the mean fuel temperature:

\[
T_{F\ \text{mean}} = \frac{T_{F\ \text{inlet}} + T_{F\ \text{outlet}}}{2}
\]

The outlet temperature of the model is given by

\[
T_{F\ \text{outlet}} = 2T_{F\ \text{mean}} - T_{F\ \text{inlet}}
\]

Since the mean temperature variable represents a substantial heat capacity (in liquid systems), it does not respond instantaneously to changes in inlet temperature. Thus a rapid increase in inlet temperature would cause a decrease in outlet temperature — clearly a nonphysical result. With certain limitations on the length of the flow path,9 Mann's model avoids this difficulty.

The reduced MSRE model used one region to represent the entire core, and the nuclear average temperatures were taken as the average graphite temperature (\( \overline{T}_G \)) and the temperature of the first fuel lump (\( \overline{T}_{F1} \)). The nuclear average temperature is defined as the temperature that will give the reactivity feedback effect when multiplied by the appropriate temperature coefficient of reactivity.

The intermediate and complete models employ the nine-region core model shown schematically in Fig. 5. Each region contains two fuel lumps

*Oak Ridge National Laboratory; now deceased.

---

## Page 19

UNCLASSIFIED
ORNL-DWG 63-7319R

(T_F) OUT

FLOW
(T_F) IN

Fig. 5. Schematic Diagram of Nine-Region Core Model.

---

## Page 20

and one graphite lump, as shown in Fig. 4. This gives a total of 18 lumps (or nodes) to represent the fuel and nine lumps to represent the graphite. The nuclear power distribution and nuclear importances for all 27 lumps were calculated with the digital code EQUIPOISE-3A, which solves steady-state, two-group, neutron-diffusion equations in two dimensions.

Tests were made on the MSRE full-scale core hydraulic mockup\(^{10}\) to check the validity of the theoretical models of core fluid transport. A salt solution was injected suddenly into the 1200-gpm water stream at the reactor vessel inlet of the mockup, and the response at the reactor outlet was measured by a conductivity probe. The frequency response of the system was computed from the time response by Samulon's method\(^{11}\) for a sampling rate of 2.5/sec. The equivalent mixing characteristics of the theoretical models are computed from the transfer function of core outlet-to-inlet temperature by omitting heat transfer to the graphite and adding pure delays for the time for fluid transport from the point of salt injection to the core inlet and from the core outlet to the conductivity probe location. A comparison of the experimental, one-region, and nine-region transfer functions is shown by frequency-response plots in Fig. 6. Both theoretical curves compare favorably with the experimental curve, especially in the range of frequencies important in the stability study (0.01 to 0.1 radians/sec). The relatively large attenuation of the magnitude ratios at frequencies as low as 0.1 to 1.0 radians/sec is due to a considerable amount of axial mixing, which is to be expected at the low Reynolds number of the core fluid flow (\(~1000\)). This test indicates that the models used for core fuel circulation in the stability analyses are adequate.

Neutron Kinetics

The standard one-point, nonlinear, neutron kinetics equations with one average delayed-neutron group were used in all the analog and digital transient response studies. Linearized equations were used for all the other studies. In the studies of a nine-region core model, weighted values of nuclear importance for each of the 27 lumps were used to compute the thermal feedback reactivity. Six delayed-neutron groups and the

---

## Page 21

Fig. 6. Comparison of Frequency Response of Experimental and Theoretical Reactor Mixing Characteristics.

---

## Page 22

dynamic effects of the circulation of the precursors around the primary loop were included in the complete model.

Heat Exchanger and Radiator

The lumping scheme used to represent heat transfer in both the heat exchanger and the radiator is shown in Fig. 7. As with the core model, two lumps are used to represent each fluid flow path. The reduced and intermediate models both used one section as shown. The complete model used ten of these sections connected sequentially.

Fluid Transport and Heat Transfer in Connecting Piping

The reduced model used single well-stirred-tank approximations for fluid transport in the piping from the core to the heat exchanger, from the heat exchanger to the core, from the heat exchanger to the radiator, and from the radiator back to the heat exchanger. Since the flow is highly turbulent (primary system, Re \( \approx 240,000 \); secondary system, Re \( \approx 120,000 \)), there is relatively little axial mixing, and thus a plug flow model is probably superior to the well-stirred-tank model. Fourth-order Padé approximations were used in the intermediate model and pure delays in the complete model (see Appendix A). Heat transfer to the piping and vessels was also included in the complete model.

Xenon Behavior

The transient poisoning effects of xenon in the core were considered only in the complete model. The equations include iodine decay into xenon, xenon decay and burnup, and xenon absorption into the graphite.

Delayed Power

In all three models, the delayed-gamma portion of the nuclear power was approximated by a first-order lag.

---

## Page 23

Fig. 7. Model of Heat Exchanger and Radiator. (See discussion of Fig. 4 for explanation of arrows.)

---

## Page 24

5. Stability Analysis Results

Data were obtained with the best available estimates of the system parameters for analysis by the transient-response, closed-loop frequency-response, open-loop frequency-response, and pole-configuration (root locus) methods. The advantages in using various analytical methods are that (1) comparison of the results provides a means of checking for computational errors; (2) some methods are more useful than others for specific purposes; for example, the pole-configuration analysis gives a clear answer to the question of stability, but frequency-response methods are needed to determine the physical causes of the calculated behavior; and (3) certain methods are more meaningful to a reader than others, depending on his technical background. The differences between the results and earlier results\(^{4-7}\) are discussed in Section 6, and the effects of changes in the mathematical model and the system parameters are examined in Section 7.

The results show that the MSRE has satisfactory inherent stability characteristics. Its inherent response to a perturbation at low power is characterized by a slow return to steady state after a series of low-frequency oscillations. This undesirable but certainly safe behavior at low power can easily be smoothed out by the control system.\(^{2}\)

Transient Response

The time response of a system to a perturbation is a useful and easily interpreted measure of dynamic performance. It is not as useful in showing the reasons behind the observed behavior as some of the other methods discussed below, but it has the advantage of being a physically observable (and therefore familiar) process.

The time response of the reactor power to a step change in \( k_{\text{eff}} \) was calculated. The IBM-7090 code MATEXP\(^{12}\) was used. MATEXP solves general, nonlinear, ordinary differential equations of the form

\[
\frac{dx}{dt} = Ax + \Delta A(x) x + f(t) ,
\]

(1)

---

## Page 25

where
    x = the solution vector,
    A = system matrix (constant square matrix with real coefficients),
    \( \Delta A(x) \) = a matrix whose elements are deviations from the values in A
        [thus \( \Delta A(x) \) x includes all nonlinear effects],
    f(t) = forcing function vector.
The A matrix was developed for the intermediate model and resulted in a 59 x 59 matrix.

The transient response of the neutron level to a step change in \( k_{eff} \) of +0.01% is shown in Fig. 8 for initial power levels of 10 and 1 Mw. The slow response is evident. Figure 8 also clearly shows that the reactor takes longer to return to steady state in a 1-Mw transient than in a 10-Mw transient. It is also clear that the power does not diverge (i.e., the system is stable).

It should be emphasized that this transient analysis included the nonlinearities inherent in the neutron kinetics equations. The fact that the results of the other analyses presented below, which are based on linear models, agree in substance with these results verifies the adequacy of the linear analyses for small perturbations.

Closed-Loop Frequency Response

The closed-loop transfer function is defined as the Laplace transform of a selected output variable divided by the Laplace transform of a selected input variable. If the system is stable, it is possible to replace the Laplace transform variable, s, with \( j\omega \), where \( j = \sqrt{-1} \) and \( \omega \) is the angular frequency of a sinusoidal input. A transfer function, \( G(\omega) \), evaluated at a particular \( \omega \) is a complex quantity. The amplitude of \( G(\omega) \) physically represents the gain, or the ratio of the amplitude of the output sinusoid to the amplitude of the input sinusoid. The phase angle of \( G(\omega) \) represents the phase difference between the input and output sinusoids. A logarithmic plot of amplitude ratio and phase angle as a function of \( \omega \) is called a Bode plot, or frequency-response plot.

The relationship between the frequency response and the time response due to a sinusoidal input is useful conceptually and experimentally. However, it may be shown that the Bode plot for a linear system also provides

---

## Page 26

Fig. 8. MSRE Transient Response to a +0.01% 6k Step Reactivity Input when Operating at 1 and 10 Mw.

---

## Page 27

qualitative stability information that is not restricted to any particular form in input.13 This information is largely contained in the peaks in the amplitude ratio curve. High narrow peaks indicate that the system is less stable than is indicated by lower broader peaks.

The closed-loop frequency response was calculated for N (neutron level fluctuations in megawatts) as a function of \( \delta k \) (change in input \( k_{eff} \)). The MSFR code (a special-purpose code for the MSRE frequency-response calculations; see Appendix C) and the complete model were used for this calculation. The results for several power levels are shown in Fig. 9. Fewer phase-angle curves than magnitude curves are shown in order to avoid cluttering the plot.

Several observations can be based on the information of Fig. 9. First, the peaks of the magnitude curves get taller and sharper with lower power. This indicates that the system is more oscillatory at low power. Also the peaks in the low-power curves rise above the no-feedback curve. This indicates that the feedback is regenerative at these power levels. Also, since the frequency at which the magnitude ratio has a peak approximately corresponds to the frequency at which the system will naturally oscillate in response to a disturbance, the low-power oscillations are much lower in frequency than the 10-Mw oscillations. The periods of oscillation range from 22 min at 0.1 Mw to 1.3 min at 10 Mw.

Figure 9 shows that the peak of the 10-Mw magnitude ratio curve is very broad and indicates that any oscillation would be small and quickly damped out. The dip in this curve at 0.25 radians/sec is due to the 25-sec fuel circulation time in the primary loop [i.e., \((2\pi\) radians/cycle)/(25 sec/cycle) = 0.25 radians/sec]. Here a fuel-temperature perturbation in the core is reinforced by the perturbation generated one cycle earlier that traveled around the loop. Because of the negative fuel-temperature coefficient of reactivity, the power perturbation is attenuated.

The relatively low gains shown at low frequencies can be attributed to the large change in steady-state core temperatures that would result from a relatively small change in nuclear power with the radiator air flow rate remaining constant. This means that only a small change in power is required to bring about cancellation of an input \( \delta k \) perturbation by a change in the nuclear average temperatures.

---

## Page 28

Fig. 9. Complete Model Analysis of MSRE Frequency Response for Several Power Levels.

---

## Page 29

Open-Loop Frequency Response

A simplified block diagram representation of a reactor as a closed-loop feedback system is shown in Fig. 10. The forward loop, G, represents the nuclear kinetics transfer function with no temperature effects, and the feedback loop, H, represents the temperature (and reactivity) changes due to nuclear power changes.

The closed-loop equation is found by solving for N in terms of \( \delta k \):

\[
N = G \delta k_{in} - GHN
\]

or

\[
\frac{N}{\delta k_{in}} = \frac{G}{1 + GH}
\]

The quantity GH is called the open-loop transfer function, and represents the response at point b of Fig. 10 if the loop is broken at point b. Equation (2) shows that the denominator of the closed-loop transfer function vanishes if \( GH = -1 \). Also, according to the Nyquist stability criterion, the system is unstable if the phase of GH is more negative than \(-180^\circ\) when the magnitude ratio is unity. Thus it is clear that the open-loop frequency response contains information about system dynamics that are important in stability analyses.

A useful measure of system stability is the phase margin. It is defined as the difference between \(180^\circ\) and the open-loop phase angle when the gain is 1.0. A discussion of the phase margin and its uses may be found in suitable references on servomechanism theory.13 For this application, it suffices to note that smaller phase margins indicate reduced stability. A general rule of thumb in automatic control practice is that a phase margin of at least \(30^\circ\) is desirable. Phase margins less than \(20^\circ\) indicate lightly damped oscillation and poor control. Zero degrees indicates an oscillating system, and negative phase margins indicate instability.

The phase margin as a function of reactor power level is shown in Fig. 11. The phase margin decreases as the power decreases and goes below \(30^\circ\) at about 0.5 Mw. However, the phase margin is still positive (\(12^\circ\)) at 0.1 Mw. These small phase margins at low power suggest slowly damped

---

## Page 30

Fig. 10. Reactor as a Closed-Loop Feedback System.

Fig. 11. Period of Oscillation and Phase Margin Versus Power Level for MSFR Calculation with Complete Model.

---

## Page 31

oscillations, as has been observed in the transient-response and closed-loop frequency-response results. The period of oscillation as a function of power level is also shown in Fig. 11.

Figure 12 shows Nyquist plots for the open-loop transfer function, GH, at 1.0 Mw and 10.0 Mw. It is clear that the unstable condition of (|GH| = 1 and phase angle -180°) is avoided. In order for the phase margin to be a reliable indication of stability, the Nyquist plot must be "well-mannered" inside the unit circle; that is, it should not approach the critical (-1.0 +j0) point. Although the curves shown in Fig. 12 behave peculiarly in approaching the origin, they do not get close to the critical point.

Pole Configuration

The denominator (1 + GH) of the closed-loop transfer function of a lumped-parameter system is a polynomial in the Laplace transform variable, s. The roots of this polynomial (called the characteristic polynomial) are the poles of the system transfer function. The poles are equal to the eigenvalues of the system matrix A in Eq. (1). A necessary and sufficient condition for linear stability is that the poles all have negative real parts. Thus, it is useful to know the location of the poles in the complex plane and the dependence of their location on power level.

The poles were calculated for the intermediate model of the MSRE (see Section 4). The matrix used was the linearized version of the 59 x 59 matrix used in the transient analysis. The calculations were performed with a modification of the general matrix eigenvalue code QR14 for the IBM-7090. The results are shown in Fig. 13 for several of the major poles. All the other poles lie far to the left of the ones shown. It is clear from Fig. 13 that the system is stable at all power levels. The set of complex poles that goes to zero as the power decreases is the set primarily responsible for the calculated dynamic performance. The imaginary part of this set approximately represents the natural frequency of oscillation of the system following a disturbance. The frequency of oscillation decreases as the power decreases, as observed previously.

---

## Page 32

Fig. 12. Nyquist Diagrams for Complete Model N_0 = 1 and 10 Mw.

Fig. 13. Major Poles for the MSRE.

---

## Page 33

6. Interpretation of Results

Explanation of the Inherent Stability Characteristics

A physical explanation of the predicted stability characteristics is presented in this section, and an attempt is made to explain the reasons for the changes in inherent stability with power level. The reasons for the behavior are not intuitively obvious. Typically a feedback system will become more stable when the open-loop gain is reduced. The MSRE, however, becomes less stable at lower powers. In the discussion of open-loop frequency response (Sect. 5) it was noted that the forward-loop transfer function G represents the nuclear kinetics (N/6k) with no temperature-feedback effects, and from the equations (Appendix A), the gain of G is directly proportional to power level. Thus the MSRE is not "typical" but has the characteristics of what is known as a "conditionally stable" system.15

The MSRE analysis is complicated further by the complexity of the feedback loop H, which represents the reactivity effects due to fuel and graphite temperature changes resulting from changes in nuclear power. A more detailed breakdown of the components of H is given in Fig. 14. This core thermal model has two inputs, the nuclear power N and core inlet temperature T_{ci}, and three outputs, nuclear average fuel and graphite temperatures T^*_{F} and T^*_{G}, and the core outlet temperature T_{co}. The block "External Loops" represents the primary loop external to the core, the heat exchanger, the secondary loop, and the radiator. All the parameters are treated as perturbation quantities or deviations from their steady-state values. Also the radiator air flow rate is adjusted so that with a given steady-state power level, the core outlet temperature is 1225°F. This means that the feedback loop transfer function H also varies with power level.

If we look at the effect of perturbations in power, N, on the core inlet temperature, T_{ci}, we can see that the effects of different air flow rates are only apparent at low frequencies, as in Fig. 15, which shows the Bode plots for T_{ci}/N at N_0 = 1 and 10 MW. It is important to note that at low power and at low frequency, the magnitude of the temperature change is large, and it lags the input N considerably. For example,

---

## Page 34

Fig. 14. MGRE as Closed-Loop Control System.

Fig. 15. Closed-Loop Frequency-Response Diagram of Core Inlet Temperature as a Function of Nuclear Power.

---

## Page 35

at \( N_0 = 1 \) Mw and \( \omega = 0.0005 \) radians/sec, the magnitude ratio is \( 170^\circ F/Mw \) and the phase lag is \( 80^\circ \). The block diagram of Fig. 14 indicates that the nuclear average temperature perturbations in \( T_F^* \) and \( T_G^* \) can be considered to be caused by the two separate inputs \( N \) and \( T_{ci} \). For example, the open-loop transfer function \( T_F^*/N \) (with \( T_{ci} \) constant) is \( 5.0^\circ F/Mw \) at steady state, and there is little attenuation and phase lag up to relatively high frequencies, as in Fig. 16, which shows the open-loop transfer functions of the nuclear average temperatures as functions of \( N \) and \( T_{ci} \). Returning to the example case of \( N_0 = 1 \) Mw and \( \omega = 0.0005 \) radians/sec, we note that the prompt feedback effect of \( 5^\circ F/Mw \) from \( T_F^*/N \) is very small compared with temperature changes of the entire system represented by a \( T_{ci}/N \) of \( 170^\circ F/Mw \) at \( -80^\circ \). (Note that \( T_F^*/T_{ci} = 1.0 \) at \( 0.0005 \) radians/sec.) The important point here is that for low power levels over a wide range of low frequencies, the large gain of the frequency response of overall system temperature relative to power dominates the feedback loop H, and its phase angle approaches \( -90^\circ \).

The no-feedback curve in Fig. 9 shows that at frequencies below about 0.005 radians/sec, the forward-loop transfer function \( N/\delta k \) (open loop) also has a phase approaching \( -90^\circ \) and a gain curve with a \( -1 \) slope (i.e., one-decade attenuation per decade increase in frequency). With both G and H having phase angles approaching \( -90^\circ \), the phase of the product GH will approach \( -180^\circ \). If the magnitude ratio of G were such that \( |GH| = 1.0 \) under these conditions, the system would approach instability. From the Bode plot of Fig. 9, it can be seen that at a power of 0.1 Mw, \( |GH| \approx 1.0 \) at 0.0045 radians/sec (22 min/cycle), since the peak in the closed-loop occurs there. At lower powers and consequently lower gains G, \( |GH| \) approaches 1.0 at even lower frequencies, where the phase of GH is closer to \( -180^\circ \). This accounts for the less stable conditions at the lower powers and lower frequencies.

At the higher powers, \( |GH| \) approaches 1.0 at higher frequencies where the effect of the prompt thermal feedback is significant. For example, the peak in the 10-Mw closed-loop Bode plot of \( N/\delta k \), Fig. 9, occurs at 0.078 radians/sec. At this frequency, \( |T_{ci}/N| \) has a value of 2.0 (Fig. 15) compared with a \( T_F^*/N \) of 4.4 at \( -15^\circ \) (Fig. 16). Consequently, the prompt fuel temperature feedback term has a dominant stabilizing effect.

---

## Page 36

Fig. 16. Open-Loop Frequency-Response Diagrams of Nuclear Average Temperatures as Functions of Nuclear Power and Core Inlet Temperature.

---

## Page 37

The relative importances of the various components of feedback reactivity are shown in the directed-line diagrams of Fig. 17 for power levels of 1 and 10 Mw and at the frequencies at which the oscillations occur. The vectors labeled \( -\delta k_F \) and \( -\delta k_G \) represent the products of the nuclear temperature components and the reactivity coefficients that result from a unit vector input \( \delta k_{in} \). The vectors labeled "prompt" are the effects due to the nuclear power input based on no change in core inlet temperature. Those labeled "loop" are caused by changes in core inlet temperature alone. For example:

\[
\frac{\delta k_F \text{ prompt}}{\delta k_{in}} = \frac{N}{\delta k_{in}} \left| \begin{array}{c|c}
\text{closed loop} & \frac{T_X^*}{N} \\
\text{open loop} & \alpha_F (\delta k/^\circ F)
\end{array} \right.
\]

and

\[
\frac{\delta k_G \text{ loop}}{\delta k_{in}} = \frac{N}{\delta k_{in}} \left| \begin{array}{c|c|c|c}
\text{closed loop} & \frac{T_{ci}}{N} & \frac{T_G^*}{T_{ci}} & \alpha_G (\delta k/^\circ F)
\end{array} \right.
\]

The net \( \delta k \) vector is the sum of the input and feedback vectors. For the 1-Mw case, \( \delta k \) net is greater than \( \delta k_{in} \); this indicates regenerative feedback and shows up on the closed-loop Bode plot (Fig. 9) as a peak with a greater magnitude ratio than that of the no-feedback curve.

The increased stabilizing effect of the prompt fuel temperature term in going from 1 to 10 Mw is also evident. These plots clearly show the diminished effect of the graphite at the higher frequency.

In both cases, too, the plots show that a more negative graphite temperature coefficient would tend to increase the net \( \delta k \) vector and hence destabilize the system.

Interpretation of Early Results

The previously published results of a dynamic study performed in 1961 predicted that the MSRE would be less stable than is predicted in this study. This is partly because of differences in design parameters and partly because of differences in the models used. These differences were reviewed in Section 4 of this report.

---

## Page 38

ORNL-DWG 65-9825

\( P_0 = 10 \text{ Mw} \)
\( \omega = 0.0778 \text{ RADIANS/SEC} \)

\( \delta k_{\text{NET}} \)
\( -\delta k_{\text{F LOOP}} \)
\( -\delta k_{\text{G TOTAL}} \)
\( -\delta k_{\text{F PROMPT}} \)
\( \delta k_{\text{in}} \)

\( P_0 = 1 \text{ Mw} \)
\( \omega = 0.0145 \text{ RADIANS/SEC} \)

\( \delta k_{\text{NET}} \)
\( -\delta k_{\text{F PROMPT}} \)
\( \delta k_{\text{in}} \)
\( -\delta k_{\text{G LOOP}} \)
\( -\delta k_{\text{G PROMPT}} \)
\( -\delta k_{\text{F LOOP}} \)

Fig. 17. Directed-Line Diagrams of Reactivity Feedback Effects at 1 and 10 Mw for Complete Model.

---

## Page 39

The most significant parameter changes from 1961 to 1965 were the values for the fuel and graphite temperature coefficients of reactivity and the changes in the fuel heat capacity. Table 1 (Sect. 4) shows that the new fuel coefficient is more negative, the new graphite coefficient is less negative, and the fuel heat capacity is smaller than was thought to be the case in 1961. All these changes contribute to the more stable behavior calculated with the current data. (The destabilizing effect of a more negative graphite temperature coefficient is discussed in Section 7.)

The most important change, however, is the use of a multiregion core model and the calculation of the nuclear average temperature. In the single-region core, \( T_F^* \) is equal to the temperature of the first of the two fuel lumps or the average core temperature (in steady state). In the nine-region core, \( T_F^* \) is computed by multiplying each of the 18 fuel-lump temperatures by a nuclear importance factor, I. In the single-region model, the steady-state value of \( T_F^*/N \) (with \( T_{ci} \) constant) is only 2.8°F/Mw compared with 5.0°F/Mw for the nine-region core model. This difference occurs because in the nine-region model, the downstream fuel-lump temperatures are affected not only by the power input to that lump but also by the change in the lump's inlet temperature due to heating of the upstream lumps. This point may be illustrated by noting the difference between two single-region models, where in one case the nuclear importance of the first lump is 1.0 and in the other case the importance of each lump is 0.5. As an example, say the core outlet temperature increases 5°F/Mw. The change in \( T_F^* \) for a 1-Mw input would be

\[
\Delta T_F^* = I_1 \Delta T_1 + I_2 \Delta T_2
\]

In the first case \( I_1 = 1.0 \) and \( \Delta T_1 = 2.5°F \), so \( \Delta T_F^* = 2.5°F \). In the second case, \( I_1 = I_2 = 0.5 \), \( \Delta T_1 = 2.5°F \), and \( \Delta T_2 = 5°F \), so \( \Delta T_F^* = 3.75°F \), or a 50% greater change than in case one. For many more lumps, this effect is even greater.

As was shown above, the prompt fuel reactivity feedback effect was the dominant stabilizing mechanism at both 1 and 10 Mw, so the original single-region core model would give pessimistic results.

---

## Page 40

7. Perturbations in the Model and the Design Parameters

Every mathematical analysis of a physical system is subject to some uncertainty because of two questions: How good is the mathematical model, and how accurate are the values of the parameters used in the model? The influence of changes in the assumed model were therefore investigated, and the sensitivity to parameter variations of the results based on both the reduced and complete models was determined. An analysis was also performed to determine the worst expected stability performance within the estimated range of uncertainty of the system parameters.

Effects of Model Changes

The effects of changing the mathematical model of the system were determined by comparing the phase margins with the reference case as each part of the model was changed in turn. The following changes were made:

1. Core Representation. A single-region core model was used instead of the nine-region core used in the complete model.
2. Delayed-Neutron Groups. A single delayed-neutron group was used instead of the six-group representation in the complete model.
3. Fixed Effective \( \beta \)'s. The usual constant-delay-fraction delayed-neutron equations were used with an effective delay fraction, \( \beta \), for each precursor. The effective \( \beta \) was obtained by calculating the delayed-neutron contribution that is reduced due to fluid flow in the steady-state case. This is in contrast to the explicit treatment of dynamic circulation effects in the complete model (see Appendix A).
4. First-Order Transport Lags. The Laplace transform of a pure delay, \( e^{-\tau_S} \), was used in the complete model. The first-order well-stirred-tank approximation, \( \frac{1}{1 + \tau_S} \), was used in the modified model.
5. Single-Section Heat Exchanger and Radiator. A single section was used to represent the heat exchanger and radiator rather than the ten-section representation in the complete model.
6. Xenon. The xenon equations were omitted in contrast to the explicit xenon treatment in the complete model.

---

## Page 41

The results are shown in Table 4. The only significant effect is that due to a change in the core model. The results for the one-region core model indicate considerably less stability than for the nine-region core model. This difference is due primarily to the different way in which the nuclear average temperature of the fuel is calculated, as was discussed in detail in Section 6.

Table 4. Effects of Model Changes on Stability

<table>
  <tr>
    <th rowspan="2">Model Change</th>
    <th colspan="2">Phase Margin (deg)</th>
    <th colspan="2">Change in Phase Margin from Reference Case<sup>a</sup> (deg)</th>
  </tr>
  <tr>
    <th>At 1 Mw</th>
    <th>At 10 Mw</th>
    <th>At 1 Mw</th>
    <th>At 10 Mw</th>
  </tr>
  <tr>
    <td>Reference case (complete model)</td>
    <td>41</td>
    <td>99</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>One core region</td>
    <td>27.5</td>
    <td>56.5</td>
    <td>-13.5</td>
    <td>-42.5</td>
  </tr>
  <tr>
    <td>One delayed-neutron group</td>
    <td>38</td>
    <td>(b)</td>
    <td>-3</td>
    <td></td>
  </tr>
  <tr>
    <td>Fixed effective β's</td>
    <td>40</td>
    <td>98</td>
    <td>-1</td>
    <td>-1</td>
  </tr>
  <tr>
    <td>First-order transport lags</td>
    <td>41</td>
    <td>100</td>
    <td>0</td>
    <td>+1</td>
  </tr>
  <tr>
    <td>Single-section heat exchanger and radiator</td>
    <td>41</td>
    <td>98.5</td>
    <td>0</td>
    <td>-0.5</td>
  </tr>
  <tr>
    <td>Xenon omitted</td>
    <td>41</td>
    <td>100.5</td>
    <td>0</td>
    <td>+1.5</td>
  </tr>
</table>

<sup>a</sup>Reference case is complete model with current data. An increase in phase margin indicates greater stability.

<sup>b</sup>Nyquist plot does not cross unit circle near frequency of oscillation.

Effects of Parameter Changes

Frequency-response sensitivities and pole sensitivities were calculated. Frequency-response sensitivities are defined as fractional changes in magnitude or phase per fractional change in a system parameter. The magnitude frequency-response sensitivities were calculated for several important parameters with the MSFR code (see Appendix C) for the complete model. The sensitivities were obtained by differences between

---

## Page 42

the results of calculations at the design point and those of calculations with a single parameter changed slightly. The results of these calculations are shown in Fig. 18. Calculations were also performed on the system with the reduced model with a new computer code called SFR (Sensitivity of the Frequency Response). This code calculates magnitude and phase sensitivities for a general system by matrix methods. This calculation was restricted to the reduced system representation because of the large cost of calculations for very large matrices. The results of this calculation are given in Fig. 19. In Figs. 18 and 19, a positive sensitivity indicates that a decrease in the system parameter will decrease the magnitude of the frequency response. The situation is reversed for negative sensitivities.

The sensitivities shown in Figs. 18 and 19 can be used to estimate the effects of possible future updating of the MSRE design parameters used in this study. In addition, they support other general observations obtained by other means. For instance, Fig. 19 shows that the sensitivities to loop effects, such as primary and secondary loop transit times, are important relative to core effects. This indicates that the external loops strongly influence the system dynamics, as was concluded in Section 6.

Similar information may be obtained from pole sensitivities (or eigenvalue sensitivities). These are defined as the fractional change of a system pole due to a fractional change in a system parameter. The sensitivity of the dominant pole (the pole whose position in the complex plane determines the main characteristics of the dynamic behavior) is usually the only one of interest.

The dominant pole sensitivities for a number of system parameters are shown in Table 5 for power levels of 1 and 10 Mw. These results may be used to estimate the effect of future updating of the MSRE design parameters, and they also furnish some insight as to the causes of the calculated dynamic behavior. For instance, it is noted that the sensitivity to changes in the graphite temperature coefficient is only about one-fourteenth the sensitivity to changes in the fuel temperature coefficient at 10 Mw. At 1 Mw, the graphite effect is about one-third as large as the fuel effect. This indicates that a decrease in power level

---

## Page 43

![Frequency-Response Sensitivities of Complete Model.](https://i.imgur.com/37.png)

Fig. 18. Frequency-Response Sensitivities of Complete Model.

---

## Page 44

Fig. 19. Frequency-Response Sensitivities of Reduced Model at a Power of 10 Mw Based on Current Data.

---

## Page 45

Table 5. Pole Sensitivities

<table>
  <tr>
    <th rowspan="2">Parameter = x</th>
    <th colspan="2">|x|<br>λ<sup>2</sup> |∂λ/∂x|<br>(see footnote a)</th>
  </tr>
  <tr>
    <th>At 10 Mw</th>
    <th>At 1 Mw</th>
  </tr>
  <tr>
    <td>Fraction of power that is prompt</td>
    <td>-0.944</td>
    <td>-2.515</td>
  </tr>
  <tr>
    <td>Neutron lifetime</td>
    <td>0.00944</td>
    <td>0.0129</td>
  </tr>
  <tr>
    <td>Fuel temperature coefficient of reactivity</td>
    <td>0.858</td>
    <td>1.701</td>
  </tr>
  <tr>
    <td>Graphite temperature coefficient of reactivity</td>
    <td>-0.0627</td>
    <td>-0.493</td>
  </tr>
  <tr>
    <td>Fraction of power generated in the fuel</td>
    <td>-0.328</td>
    <td>0.561</td>
  </tr>
  <tr>
    <td>Graphite-to-fuel heat transfer coefficient</td>
    <td>0.0434</td>
    <td>0.177</td>
  </tr>
  <tr>
    <td>Fuel heat capacity</td>
    <td>1.024</td>
    <td>1.315</td>
  </tr>
  <tr>
    <td>Moderator heat capacity</td>
    <td>-0.616</td>
    <td>-0.359</td>
  </tr>
  <tr>
    <td>Fuel-salt heat exchanger heat transfer coefficient</td>
    <td>0.0157</td>
    <td>0.254</td>
  </tr>
  <tr>
    <td>Fuel transit time in core</td>
    <td>-0.606</td>
    <td>-0.787</td>
  </tr>
  <tr>
    <td>Fuel transit time in external primary circuit</td>
    <td>0.659</td>
    <td>0.804</td>
  </tr>
  <tr>
    <td>Secondary-salt heat exchanger heat transfer coefficient</td>
    <td>0.00708</td>
    <td>0.449</td>
  </tr>
  <tr>
    <td>Secondary-salt loop transit time</td>
    <td>-0.305</td>
    <td>-0.622</td>
  </tr>
  <tr>
    <td>Secondary-salt radiator heat transfer coefficient</td>
    <td>-0.0155</td>
    <td>-0.0754</td>
  </tr>
  <tr>
    <td>Heat exchanger heat capacity</td>
    <td>0.00745</td>
    <td>0.00969</td>
  </tr>
  <tr>
    <td>Effective precursor decay constant</td>
    <td>-0.304</td>
    <td>-0.726</td>
  </tr>
  <tr>
    <td>Time constant for delayed gamma emission</td>
    <td>-0.00858</td>
    <td>0.0536</td>
  </tr>
  <tr>
    <td>Total delayed-neutron fraction</td>
    <td>0.0103</td>
    <td>0.159</td>
  </tr>
  <tr>
    <td>Effective delayed-neutron fraction</td>
    <td>-0.788</td>
    <td>-0.221</td>
  </tr>
</table>

aλ is the real part of the dominant pole. The values are -0.01865 for 10 Mw and -0.001818 for 1 Mw.

---

## Page 46

causes modifications in the dynamic behavior that accentuate the relative effect of graphite temperature feedback. It is also noted that the various heat transfer coefficients have a much larger relative effect at 1 Mw than at 10 Mw; this indicates that the coupling between system components has a larger influence at low power than at high power.

Effects of Design Uncertainties

A new method\(^{16}\) for automatically finding the least stable condition in the range of uncertainty in the design parameters was used. A computer code for the IBM-7090 was used for the calculations. The method is described in some detail in Appendix D. The least stable condition is found by using the steepest-ascent (or gradient-projection) method of nonlinear programming.

The quantity that is maximized is the real part of the dominant pole of the system transfer function (or equivalently, the dominant eigenvalue of the system matrix). Less stable conditions are accompanied by less negative values for the real part of the dominant pole, and instability is accompanied by a pole with a positive real part. The maximization involves a step-wise determination of the particular combination of system parameters within the uncertainty range that causes the real part of the dominant pole to have its least negative value. If the maximized pole has a negative real part, instability is not possible in the uncertainty range. If the maximized pole has a positive real part, instability is possible in the uncertainty range if all the system parameters deviate from the design point in a particular way.

A key factor in the stability extrema analysis is the availability of the appropriate ranges to assign to the system parameters. The ranges appropriate for the MSRE were furnished by Engel.\(^{17}\) It was decided to use a wide range on the important nuclear parameters (neutron lifetime, fuel temperature coefficient of reactivity, and graphite temperature coefficient of reactivity). These parameters were allowed to range between two-thirds and three-halves of the design values. All other ranges were assigned by considering the method of evaluating them and the probable effects of aging in the reactor environment. The ranges of the 16 system parameters chosen for this study are given in Table 6.

---

## Page 47

Table 6. Ranges on System Parameters for Extrema Calculations

<table>
  <tr>
    <th rowspan="2">Parameter</th>
    <th colspan="3">Ranges</th>
  </tr>
  <tr>
    <th>Low</th>
    <th>Design Value</th>
    <th>High</th>
  </tr>
  <tr>
    <td>Neutron lifetime, sec</td>
    <td>1.6 \times 10^{-4}</td>
    <td>2.4 \times 10^{-4}</td>
    <td>3.6 \times 10^{-4}</td>
  </tr>
  <tr>
    <td>Fuel temperature coefficient, \delta k/k \cdot ^\circ F</td>
    <td>-7.26 \times 10^{-5}</td>
    <td>-4.84 \times 10^{-5}</td>
    <td>-3.23 \times 10^{-5}</td>
  </tr>
  <tr>
    <td>Graphite temperature coefficient, \delta k/k \cdot ^\circ F</td>
    <td>-5.55 \times 10^{-5}</td>
    <td>-3.70 \times 10^{-5}</td>
    <td>-2.47 \times 10^{-5}</td>
  </tr>
  <tr>
    <td>Fraction of power generated in fuel</td>
    <td>0.92</td>
    <td>0.9335</td>
    <td>0.95</td>
  </tr>
  <tr>
    <td>Graphite-to-fuel heat transfer coefficient, Mw/\degree F</td>
    <td>0.013</td>
    <td>0.02</td>
    <td>0.03</td>
  </tr>
  <tr>
    <td>Fuel heat capacity, Mw \cdot sec/\degree F</td>
    <td>1.13</td>
    <td>1.50</td>
    <td>1.910</td>
  </tr>
  <tr>
    <td>Graphite heat capacity, Mw \cdot sec/\degree F</td>
    <td>3.4</td>
    <td>3.58</td>
    <td>3.76</td>
  </tr>
  <tr>
    <td>Fuel-salt heat exchanger heat transfer coefficient, Mw/\degree F</td>
    <td>0.1613</td>
    <td>0.2424</td>
    <td>0.3636</td>
  </tr>
  <tr>
    <td>Fuel transit time in core, sec</td>
    <td>6.96</td>
    <td>8.46</td>
    <td>10.25</td>
  </tr>
  <tr>
    <td>Fuel transit time in external primary circuit, sec</td>
    <td>15.75</td>
    <td>17.03</td>
    <td>18.60</td>
  </tr>
  <tr>
    <td>Secondary-salt heat exchanger heat transfer coefficient, Mw/\degree F</td>
    <td>0.1001</td>
    <td>0.1296</td>
    <td>0.1686</td>
  </tr>
  <tr>
    <td>Secondary loop transit time, sec</td>
    <td>21.7</td>
    <td>24.2</td>
    <td>32.7</td>
  </tr>
  <tr>
    <td>Heat exchanger heat capacity, Mw \cdot sec/\degree F</td>
    <td>0.0738</td>
    <td>0.0738</td>
    <td>0.4216</td>
  </tr>
  <tr>
    <td>Effective precursor decay constant, sec^{-1}</td>
    <td>0.11</td>
    <td>0.133</td>
    <td>0.15</td>
  </tr>
  <tr>
    <td>Time constant for delayed gamma emission, sec</td>
    <td>120</td>
    <td>188</td>
    <td>270</td>
  </tr>
  <tr>
    <td>Effective delayed-neutron fraction</td>
    <td>0.0022</td>
    <td>0.0036</td>
    <td>0.0040</td>
  </tr>
</table>

---

## Page 48

The reduced model was used with current parameters for locating the least stable condition in the uncertainty range. This gave results at a much lower cost than with a more complete model. This was considered adequate because other calculations showed that the reduced model predicts lower stability than the complete model. The reasons for this were explored in Section 6. Experience with other calculations also showed that changes in system parameters gave qualitatively the same type of changes in the system performance with either model.

The set of parameters for the least stable condition is listed in Table 7. The least negative value of the dominant eigenvalue calculated with the reduced model changes from \((-0.0187 \pm 0.0474\ \mathrm{j})\ \mathrm{sec}^{-1}\) at the design point to \((-0.00460 \pm 0.0330\ \mathrm{j})\ \mathrm{sec}^{-1}\) at the worst condition for 10 Mw. For 1 Mw, the change is from \((-0.00182 \pm 0.0153\ \mathrm{j})\ \mathrm{sec}^{-1}\) to \((+0.000574 \pm 0.0134\ \mathrm{j})\ \mathrm{sec}^{-1}\). This indicates that instability is impossible in the uncertainty range at 10 Mw but that the reduced model predicts an instability at 1 Mw for a combination of parameters within the uncertainty range. This condition gives a transient with a doubling time of about 1/2 hr and a period of oscillation of about 8 min per cycle.

It is evident that the calculated instability at the extreme case for 1 Mw is due to the inherent pessimism of the reduced model (see Sect. 6). This was verified by using the MSFR code for the complete model with the parameters describing the extreme case. It was found that the phase margin for 10 Mw was 75° for the extreme condition (versus 99° for the design condition), and the phase margin for 1 Mw was 21° for the extreme condition (versus 41° for the design condition). Thus, it is concluded that the best available methods indicate that the MSRE will be stable throughout the expected range of system parameters.

6. Conclusions

This study indicates that the MSRE will be inherently stable for all operating conditions. Low-power transients without control will persist for a long time, but they will eventually die out because of inherent feedback. Other studies have shown that this sluggish response at low

---

## Page 49

Table 7. Values of System Parameters at the Least Stable Condition

<table>
  <tr>
    <th>Parameter</th>
    <th>At 10 Mw</th>
    <th>At 1 Mw</th>
  </tr>
  <tr>
    <td>Neutron lifetime, sec</td>
    <td>3.6 \times 10^{-4} (H)<sup>a</sup></td>
    <td>3.6 \times 10^{-4} (H)</td>
  </tr>
  <tr>
    <td>Fuel temperature coefficient, \delta k/k \cdot ^\circ F</td>
    <td>-3.23 \times 10^{-5} (H)</td>
    <td>-3.23 \times 10^{-5} (H)</td>
  </tr>
  <tr>
    <td>Graphite temperature coefficient, \delta k/k \cdot ^\circ F</td>
    <td>-5.55 \times 10^{-5} (L)</td>
    <td>-5.55 \times 10^{-5} (L)</td>
  </tr>
  <tr>
    <td>Fraction of power generated in fuel</td>
    <td>0.95 (H)</td>
    <td>0.95 (H)</td>
  </tr>
  <tr>
    <td>Graphite-to-fuel heat transfer coefficient, Mw/\degree F</td>
    <td>0.03 (H)</td>
    <td>0.02535</td>
  </tr>
  <tr>
    <td>Fuel heat capacity, Mw \cdot sec/\degree F</td>
    <td>1.91 (H)</td>
    <td>1.91 (H)</td>
  </tr>
  <tr>
    <td>Graphite heat capacity, Mw \cdot sec/\degree F</td>
    <td>3.40 (L)</td>
    <td>3.40 (L)</td>
  </tr>
  <tr>
    <td>Fuel-salt heat exchanger heat transfer coefficient, Mw/\degree F</td>
    <td>0.3636 (H)</td>
    <td>0.3636 (H)</td>
  </tr>
  <tr>
    <td>Fuel transit time in core, sec</td>
    <td>6.96 (L)</td>
    <td>6.96 (L)</td>
  </tr>
  <tr>
    <td>Fuel transit time in external primary circuit, sec</td>
    <td>10.25 (H)</td>
    <td>10.25 (H)</td>
  </tr>
  <tr>
    <td>Secondary-salt heat exchanger heat transfer coefficient, Mw/\degree F</td>
    <td>0.1686 (H)</td>
    <td>0.1686 (H)</td>
  </tr>
  <tr>
    <td>Secondary loop transit time, sec</td>
    <td>21.7 (L)</td>
    <td>21.7 (L)</td>
  </tr>
  <tr>
    <td>Heat exchanger heat capacity, Mw \cdot sec/\degree F</td>
    <td>0.4216 (H)</td>
    <td>0.0738 (L)</td>
  </tr>
  <tr>
    <td>Effective precursor decay constant, sec<sup>-1</sup></td>
    <td>0.11 (L)</td>
    <td>0.15 (H)</td>
  </tr>
  <tr>
    <td>Time constant for delayed gamma emission, sec</td>
    <td>120.0 (L)</td>
    <td>120.0 (L)</td>
  </tr>
  <tr>
    <td>Effective delayed-neutron fraction</td>
    <td>0.0040 (H)</td>
    <td>0.0040 (H)</td>
  </tr>
</table>

<sup>a</sup> Letters in parentheses indicate whether parameters are at high values (H) or low values (L).

---

## Page 50

power can be eliminated by the control system, which suppresses transients rapidly.

The theoretical treatment used in this study included all known effects that were considered to be capable of significantly influencing the system dynamics. Even so, for safety and also for obtaining basic reactor information, system stability will be checked experimentally in dynamic tests, which will begin with zero power and which will continue through full-power operation.

---

## Page 51

References

1. R. C. Robertson, MSRE Design and Operations Report, Part 1: Description of Reactor Design, USAEC Report ORNL-TM-728, Oak Ridge National Laboratory, January 1965.
2. Oak Ridge National Laboratory, MSRE Semiann. Progr. Rept. July 31, 1964, pp. 135-140, USAEC Report ORNL-3708.
3. P. N. Haubenreich et al., MSRE Design and Operations Report, Part 3: Nuclear Analysis, p. 156, USAEC Report ORNL-TM-730, Oak Ridge National Laboratory, Feb. 3, 1963.
4. O. W. Burke, MSRE - Preliminary Analog Computer Study: Flow Accident in Primary System, Oak Ridge National Laboratory unpublished internal document, June 1960.
5. O. W. Burke, MSRE - Analog Computer Simulation of a Loss of Flow Accident in the Secondary System and a Simulation of a Controller Used to Hold the Reactor Power Constant at Low Power Levels, Oak Ridge National Laboratory unpublished internal document, November 1960.
6. O. W. Burke, MSRE - An Analog Computer Simulation of the System for Various Conditions - Progress Report No. 1, Oak Ridge National Laboratory unpublished internal document, March 1961.
7. O. W. Burke, MSRE - Analog Computer Simulation of the System with a Servo Controller, Oak Ridge National Laboratory unpublished internal document, December 1961.
8. S. J. Ball, MSRE Rod Controller Simulation, Oak Ridge National Laboratory unpublished internal document, September 1962.
9. S. J. Ball, Simulation of Plug-Flow Systems, Instruments and Control Systems, 36(2): 133-140 (February 1963).
10. Oak Ridge National Laboratory, MSRE Semiann. Progr. Rept. July 31, 1964, pp. 167-174, USAEC Report ORNL-3708.
11. H. A. Samulon, Spectrum Analysis of Transient Response Curves, Proc. I.R.E., 39: 175-186 (February 1951).
12. S. J. Ball and R. K. Adams, MATEXP - A General Purpose Digital Computer Code for Solving Nonlinear, Ordinary Differential Equations by the Matrix Exponential Method, report in preparation.

---

## Page 52

13. J. E. Gibson, Nonlinear Automatic Control, Chapt. 1, McGraw-Hill, N.Y., 1963.
14. F. P. Imad and J. E. Van Ness, Eigenvalues by the QR Transform, SHARE-1578, Share Distribution Agency, IBM Program Distribution, White Plains, N.Y., October 1963.
15. H. Chestnut and R. W. Mayer, Servomechanisms and Regulating System Design, Vol. I, p. 346, Wiley, N.Y., 1951.
16. T. W. Kerlin and J. L. Lucius, Stability Extrema in Nuclear Power Systems with Design Uncertainties, Trans. Am. Nucl. Soc., 7(2): 221-222 (November 1964).
17. J. R. Engel, Oak Ridge National Laboratory, personal communication to T. W. Kerlin, Oak Ridge National Laboratory, Jan. 7, 1965.
18. S. J. Ball, Approximate Models for Distributed-Parameter Heat-Transfer Systems, ISA Trans., 3: 38-47 (January 1964).
19. B. Parlett, Applications of Laguerre's Method to the Matrix Eigenvalue Problem, Armed Forces Services Technical Information Agency Report AD-276-159, Stanford University, May 17, 1962.
20. F. E. Hohn, Elementary Matrix Algebra, MacMillan, N.Y., 1958.

---

## Page 53

APPENDICES

---

## Page 54

C.

---

## Page 55

Appendix A. Model Equations

Core Thermal Dynamics Equations

The differential thermal dynamics equations for a single-core region are given below (see Fig. 5).

First fuel lump:

\[
\frac{d\overline{T}_{F1}}{dt} = \frac{1}{\tau_{F1}} (T_{F1,in} - \overline{T}_{F1}) + \frac{K_1}{MC_{pl}} P_T + \frac{K_{G1}}{K_{G1} + K_{G2}} \frac{hA}{MC_{pl}} (\overline{T}_G - \overline{T}_{F1}) .
\] (A.1)

Second fuel lump:

\[
\frac{d\overline{T}_{F2}}{dt} = \frac{1}{\tau_{F2}} (\overline{T}_{F1} - \overline{T}_{F2}) + \frac{K_2}{MC_{p2}} P_T + \frac{K_{G2}}{K_{G1} + K_{G2}} \frac{hA}{MC_{p2}} (\overline{T}_G - \overline{T}_{F1}) .
\] (A.2)

Graphite lump:

\[
\frac{d\overline{T}_G}{dt} = \frac{hA}{MC_{DG}} (\overline{T}_{F1} - \overline{T}_G) + \frac{K_{G1} + K_{G2}}{MC_{DG}} P_T .
\] (A.3)

In these equations,
\(\overline{T}_{F1}\) = mean fuel temperature in first well-stirred tank, or lump, \(^\circ\)F,
\(t\) = time, sec,
\(\tau_{F1}\) = transit (or holdup) time for fuel in first lump, sec,
\(T_{F1,in}\) = inlet fuel temperature to first lump, \(^\circ\)F,
\(K_1\) = fraction of total power generated in first fuel lump,
\(MC_{pl}\) = heat capacity of first lump, Mw·sec/\(^\circ\)F,
\(P_T\) = total power, Mw,
\(K_{G1}\) = fraction of total power generated in graphite adjacent to first fuel lump,
\(K_{G2}\) = fraction of total power generated in graphite adjacent to second fuel lump,
\(hA\) = mean heat transfer coefficient times area for fuel-to-graphite heat transfer, Mw/\(^\circ\)F,
\(\overline{T}_G\) = mean graphite temperature in section, \(^\circ\)F,

---

## Page 56

\[
\overline{T}_{F2} = \text{mean fuel temperature in second lump, } ^\circ\text{F},
\]
\[
\tau_{F2} = \text{transit time for fuel in second lump, sec},
\]
\[
K_2 = \text{fraction of total power generated in second lump},
\]
\[
MC_{p2} = \text{heat capacity of second lump, Mw\cdot sec/}^\circ\text{F},
\]
\[
MC_{pG} = \text{heat capacity of graphite, Mw\cdot sec/}^\circ\text{F}.
\]

Nuclear importances:

\[
\delta k_1 = I_{F1} \frac{\partial k}{\partial T_F} \Delta \overline{T}_{F1} ,
\]
(A.4)

\[
\delta k_2 = I_{F2} \frac{\partial k}{\partial T_F} \Delta \overline{T}_{F2} ,
\]
(A.5)

\[
\delta k_G = I_G \frac{\partial k}{\partial T_G} \Delta \overline{T}_G ,
\]
(A.6)

where

\[
\delta k_{1,2,G} = \text{changes in effective reactor multiplication due to temperature change in fuel lumps 1 and 2 and the graphite, respectively},
\]
\[
I_{F1,F2,G} = \text{importance factors for fuel lumps 1 and 2 and the graphite, respectively; note that}
\]
\[
\sum_{\text{nine sections}} (I_{F1} + I_{F2}) = 1.0
\]
\[
\sum_{\text{nine sections}} (I_G) = 1.0 ,
\]
\[
\frac{\partial k}{\partial T_F} \equiv \alpha_F = \text{total fuel temperature coefficient of reactivity,} \\
\frac{\partial k}{\partial T_F} \equiv \alpha_F = \frac{\delta k}{\delta k / k \cdot ^\circ\text{F}},
\]
\[
\frac{\partial k}{\partial T_G} \equiv \alpha_G = \text{total graphite temperature coefficient of reactivity,} \\
\frac{\partial k}{\partial T_G} \equiv \alpha_G = \frac{\delta k}{\delta k / k \cdot ^\circ\text{F}}.
\]

In the nine-region core model, the individual regions are combined as shown in Fig. 5. The nuclear average fuel and graphite temperatures,

---

## Page 57

reactivity feedback, and core outlet temperatures are computed as functions of nuclear power and core inlet temperature for both the analog and frequency-response models.

The core transfer function equations solved in the MSRE frequency-response code are as follows.

Single Core Region. The equations are obtained by substituting the Laplace transform variable, s, for \( \frac{d}{dt} \) in Eqs. (A.1) through (A.6) and solving for \( \overline{T}_{FL} \), \( \overline{T}_{F2} \), \( \overline{T}_G \), and \( \delta k \) in terms of the inputs \( T_{FL,in} \) and \( P_T \). It is assumed (without loss of generality) that the variables are written as deviations from steady state. Thus the Laplace transformed equations that follow do not contain initial conditions:

\[
\frac{1}{\tau_{FL}} \hat{T}_{FL,in} + \left( \frac{K_1}{MC_{p1}} + \frac{K_{G1}}{K_{G1} + K_{G2}} \frac{hA}{MC_{p1}} \frac{K_{G1} + K_{G2}}{MC_{pG}} \frac{hA}{s + hA} \right) \hat{P}_T
\]
\[
\hat{T}_{FL} = \frac{1}{s + \frac{1}{\tau_{FL}} + \frac{K_{G1}}{K_{G1} + K_{G2}} \frac{hA}{MC_{p1}} \left( 1 - \frac{hA}{s + hA} \frac{MC_{pG}}{MC_{pG}} \right)}
\]
\[
\hat{T}_{FL} \equiv J_1(s) \hat{T}_{FL,in} + J_2(s) \hat{P}_T,
\]
(A.7a)

\[
\frac{hA}{MC_{pG}} \frac{1}{\tau_{FL}} \hat{T}_{FL,in} + \left( \frac{hA}{MC_{pG}} \frac{K_1}{MC_{p1}} \frac{1}{s + \frac{1}{\tau_{FL}} + \frac{K_{G1}}{K_{G1} + K_{G2}} \frac{hA}{MC_{p1}}} + \frac{K_{G1} + K_{G2}}{MC_{pG}} \right) \hat{P}_T
\]
\[
\hat{T}_G = \frac{\left( s + \frac{hA}{MC_{pG}} \right) \left( 1 - \frac{K_{G1}}{K_{G1} + K_{G2}} \frac{hA}{MC_{p1}} \frac{1}{s + \frac{1}{\tau_{FL}} + \frac{K_{G1}}{K_{G1} + K_{G2}} \frac{hA}{MC_{p1}}} \right)}{s + \frac{1}{\tau_{FL}} + \frac{K_{G1}}{K_{G1} + K_{G2}} \frac{hA}{MC_{p1}}}
\]
\[
\hat{T}_G \equiv J_3(s) \hat{T}_{FL,in} + J_4(s) \hat{P}_T,
\]
(A.8a)

---

## Page 58

\[
\hat{T}_{F2} = \frac{\left[ \frac{1}{\tau_{F2}} + \frac{K_{G2}}{K_{G1} + K_{G2}} \frac{hA}{MC_{PG}} \left( \frac{hA}{MC_{PG}} - 1 \right) J_1(s) \right]}{s + \frac{1}{\tau_{F2}}} \hat{T}_{Fl,in}
\]
(A.9)

\[
+ \frac{\left[ \frac{1}{\tau_{F2}} + \frac{K_{G2}}{K_{G1} + K_{G2}} \frac{hA}{MC_{PG}} \left( \frac{hA}{MC_{PG}} - 1 \right) J_2(s) + \frac{K_2}{MC_{P2}} + \frac{hA}{MC_{PG}} \frac{K_{G2}}{MC_{P2}} \right]}{s + \frac{1}{\tau_{F2}}} \hat{P}_T,
\]

\[
\hat{T}_{F2} \equiv H_1(s) \hat{T}_{Fl,in} + H_2(s) \hat{P}_T,
\]
(A.9a)

\[
\frac{\delta \hat{k}}{\hat{T}_{Fl,in}} = \left[ I_{Fl} J_1(s) + I_{F2} H_1(s) \right] \frac{\partial k}{\partial T_F} + I_G J_3(s) \frac{\partial k}{\partial T_G},
\]
(A.10)

\[
\frac{\delta \hat{k}}{\hat{P}_T} = \left[ I_{Fl} J_2(s) + I_{F2} H_2(s) \right] \frac{\partial k}{\partial T_F} + I_G J_4(s) \frac{\partial k}{\partial T_G},
\]
(A.11)

\[
\delta \hat{k} \equiv H_3(s) \hat{T}_{Fl,in} + H_4(s) \hat{P}_T.
\]
(A.12)

**Multiregion Core**

The overall transfer functions for an axial section of core consisting of several regions in series are complicated by the fact that the inputs to the upper (or downstream) regions are affected by the response of the lower regions. A block diagram illustrating the coupling in terms of the transfer functions \( H_{1-4}(s) \) is shown in Fig. A.1.

The general forms of the coupled equations of n regions in series are

\[
\frac{\hat{T}_{co}}{\hat{T}_{ci}} = \prod_{j=1}^n H_{1,j},
\]
(A.13)

---

## Page 59

Fig. A.1. Series Connection of Single-Core Regions.

---

## Page 60

\[
\frac{\hat{T}_{\mathrm{CO}}}{\hat{P}_T} = H_{2,1} (H_{1,2} H_{1,3} \cdots H_{1,n}) + H_{2,2} (H_{1,3} H_{1,4} \cdots H_{1,n}) + \ldots , \tag{A.14}
\]

\[
\frac{\delta \hat{k}}{\hat{T}_{ci}} = H_{3,1} + H_{1,1} \{ H_{3,2} + H_{1,2} [H_{3,3} + H_{1,3} (H_{3,4} + \ldots , \tag{A.15}
\]

\[
\frac{\delta \hat{k}}{\hat{P}_T} = \sum_{j=1}^n H_{4,j} + H_{2,1} H_{3,2} + (H_{2,1} H_{1,2} + H_{2,2}) H_{3,3}
\]
\[
+ (H_{2,1} H_{1,2} H_{1,3} + H_{2,2} H_{1,3} + H_{2,3}) H_{3,4} + \ldots . \tag{A.16}
\]

The mean value of the core outlet temperature, \( \overline{T}_{\mathrm{CO}} \) for m axial sections in parallel is

\[
\overline{T}_{\mathrm{CO}} = \sum_{j=1}^m (\mathrm{FF}_j) T_{\mathrm{CO},j} , \tag{A.17}
\]

where \( \mathrm{FF}_j \) is the fraction of the total flow in the jth axial section.
The total \( \delta k \) is simply the sum of all the individual contributions.

The calculation of nuclear average temperature transfer functions was added to the MSRE frequency-response code as an afterthought; consequently there is some repetition in the calculations. The transfer functions of nuclear average temperature contributions from each core region are

\[
\frac{\hat{T}_F^*}{\hat{T}_{\mathrm{Fl,in}}} = I_{\mathrm{Fl}} J_1(s) + I_{\mathrm{F2}} H_1(s) \equiv H_5(s) , \tag{A.18}
\]

\[
\frac{\hat{T}_G^*}{\hat{T}_{\mathrm{Fl,in}}} = I_G J_3(s) \equiv H_6(s) , \tag{A.19}
\]

\[
\frac{\hat{T}_F^*}{\hat{P}_T} = I_{\mathrm{Fl}} J_2(s) + I_{\mathrm{F2}} H_2(s) \equiv H_7(s) , \tag{A.20}
\]

---

## Page 61

\[
\frac{\hat{T}_G^*}{\hat{P}_T} = I_G\ J_4(s) \equiv H_8(s) ,
\]
(A.21)

where the asterisk indicates a nuclear average temperature.

The equations for the total nuclear average temperatures of the nine-region core model are derived the same way as the general equations for \( \delta k \), Eqs. (A.15) and (A.16). The second subscripts refer to the nine core regions, as designated in Fig. 5. The equations are

\[
\frac{\hat{T}_F^*}{\hat{P}_T} = \sum_{j=1}^9 H_{7,j} + H_{2,2} H_{5,3}
\]
\[
+ (H_{2,2} H_{1,3} + H_{2,3}) H_{5,4} + H_{2,5} H_{5,6}
\]
\[
+ (H_{2,5} H_{1,6} + H_{2,6}) H_{5,7} + H_{2,8} H_{5,9} ,
\]
(A.22)

\[
\frac{\hat{T}_G^*}{\hat{P}_T} = \sum_{j=1}^9 H_{8,j} + H_{2,2} H_{6,3}
\]
\[
+ (H_{2,2} H_{1,3} + H_{2,3}) H_{6,4} + H_{2,5} H_{6,6}
\]
\[
+ (H_{2,5} H_{1,6} + H_{2,6}) H_{6,7} + H_{2,8} H_{6,9} ,
\]
(A.23)

\[
\frac{\hat{T}_F^*}{\hat{T}_{ci}} = \sum_{j=1,2,5,8} H_{5,j} + H_{1,2} H_{5,3}
\]
\[
+ H_{1,2} H_{1,3} H_{5,4} + H_{1,5} H_{5,6}
\]
\[
+ H_{1,5} H_{1,6} H_{5,7} + H_{1,8} H_{5,9} ,
\]
(A.24)

---

## Page 62

\[
\frac{\hat{T}_G^*}{\hat{T}_{ci}} = \sum_{j=1,2,5,8} H_{6,j} + H_{1,2} H_{6,3}
\]
\[
+ H_{1,2} H_{1,3} H_{6,4} + H_{1,5} H_{6,6}
\]
\[
+ H_{1,5} H_{1,6} H_{6,7} + H_{1,8} H_{6,9} \cdot \tag{A.25}
\]

**Neutron Kinetics**

**Nonlinear Equations**

Neutron balance:
\[
\frac{dn}{dt} = \frac{n}{t^*} [k(1 - \beta_T) - 1] + \sum_i \lambda_i C_i \cdot \tag{A.26}
\]

Precursor balance:
\[
\frac{dc_i}{dt} = \frac{kn \beta_i}{t^*} - \lambda_i C_i \cdot \tag{A.27}
\]

In these expressions

n = neutron population,
t = time, sec,
t* = prompt-neutron lifetime, sec,
k = reactor multiplication,
\( \beta_T \) = total delayed-neutron fraction,
\( \beta_i \) = effective delayed-neutron fraction for ith precursor group,
\( \lambda_i \) = decay constant for ith precursor,
\( C_i \) = ith precursor population.

For the one-group approximation, the effective \( \beta \) in the precursor balance equation was simply the sum of the \( \beta \)'s for the six groups. The average decay constant \( \overline{\lambda} \) was calculated from Eq. (A.28):

---

## Page 63

\[
\overline{\lambda} = \frac{\sum_{i=1}^{6} \beta_i}{\sum_{i=1}^{6} \frac{\beta_i}{\lambda_i}}.
\] (A.28)

**Linearized Equations with Circulating Precursor Dynamics.** The differential equation for the precursor population in the core is

\[
\frac{dc_i(t)}{dt} = \frac{k \beta_i'}{t^*} n(t) - \lambda_i c_i(t) - \frac{c_i(t)}{\tau_c} + \frac{c_i(t - \tau_L)}{\tau_c} e^{-\lambda_i \tau_L},
\] (A.29)

\[
\begin{bmatrix}
\text{rate of change of precursor population in core} \\
\text{rate of formation in core} \\
\text{rate of decay in core}
\end{bmatrix}
= \begin{bmatrix}
\text{rate of reentry by precursors that left core } \tau_L \text{ seconds ago and decayed to a fraction } e^{-\lambda_i \tau_L} \text{ of their previous value} \\
\text{rate leaving core} \\
\text{rate of reentry by precursors that left core } \tau_L \text{ seconds ago and decayed to a fraction } e^{-\lambda_i \tau_L} \text{ of their previous value}
\end{bmatrix},
\]

where

\[
\beta_i' = \text{total delayed-neutron fraction for ith precursor group},
\]
\[
\tau_c = \text{core holdup time, sec},
\]
\[
\tau_L = \text{loop holdup time, sec}.
\]

For this treatment, we assumed that the core is a well-stirred tank and that the precursor transport around the loop is a pure delay. We obtained the linearized neutron kinetics equation used in the frequency-response calculation from Eqs. (A.26) and (A.29):

---

## Page 64

\[
\frac{1}{n_0} \frac{\hat{n}}{\hat{k}} = \frac{1 - \beta_T + \sum_{i=1}^6 \frac{\lambda_i \beta_i'}{s + \lambda_i + \frac{1}{\tau_c} \left[ 1 - e^{-\tau_L (s + \lambda_i)} \right]}}{1 - (1 - \beta_T) k_0 + s l^* - k_0 \sum_{i=1}^6 \frac{\lambda_i \beta_i'}{s + \lambda_i + \frac{1}{\tau_c} \left[ 1 - e^{-\tau_L (s + \lambda_i)} \right]}} , \tag{A.30}
\]

where

\( n_0 \) = steady-state nuclear power, Mw,
\( k_0 \) = steady-state multiplication constant,

and the circumflex (\( \hat{} \)) indicates a perturbation quantity, that is,
\( k(t) = k_0 + \hat{k} \).

The value of the critical reactor multiplication factor \( k_0 \) is computed by setting \( dn/dt \) and \( dC_1/dt \) equal to zero in Eqs. (A.26) and (A.29):

\[
k_0 \text{ critical} = \frac{1}{1 - \beta_T + \sum_{i=1}^6 \frac{\beta_i' \lambda_i}{\lambda_i + \frac{1}{\tau_c} (1 - e^{-\lambda_i \tau_L})}} . \tag{A.31}
\]

**Heat Exchanger and Radiator Equations**

The coefficients for the heat exchanger and radiator equations are given in terms of time constants and dimensionless parameters. A detailed discussion of this model is given in ref. 18. The equations, based on the model shown in Fig. A.2, are

\[
\frac{d \overline{T}_1}{dt} = \frac{2}{t_{1x}^*} (T_{1,in} - \overline{T}_1) + \frac{n_1}{t_{1x}^*} (\overline{T}_T - \overline{T}_1) , \tag{A.32}
\]

\[
\frac{dT_{1,out}}{dt} = \frac{2}{t_{1x}^*} (\overline{T}_1 - T_{1,out}) + \frac{n_1}{t_{1x}^*} (\overline{T}_T - \overline{T}_1) , \tag{A.33}
\]

\[
\frac{d \overline{T}_T}{dt} = \frac{1}{\tau_{T1}} (\overline{T}_1 - \overline{T}_T) + \frac{1}{\tau_{T2}} (\overline{T}_2 - \overline{T}_T) , \tag{A.34}
\]

---

## Page 65

ORNL-DWG 65-9829

SHELL s

TUBE T

Fig. A.2.  Heat Exchanger and Radiator Tube Model.

---

## Page 66

\[
\frac{d\overline{T}_2}{dt} = \frac{2}{t_2^*} (T_{2,in} - \overline{T}_2) + \frac{n_2}{t_2^*} (\overline{T}_T - \overline{T}_2) + \frac{n_s}{t_2^*} (\overline{T}_s - \overline{T}_2) , \tag{A.35}
\]

\[
\frac{dT_{2,out}}{dt} = \frac{2}{t_2^*} (\overline{T}_2 - T_{2,out}) + \frac{n_2}{t_2^*} (\overline{T}_T - \overline{T}_2) + \frac{n_s}{t_2^*} (\overline{T}_s - \overline{T}_2) , \tag{A.36}
\]

\[
\frac{d\overline{T}_s}{dt} = \frac{1}{\tau_s} (\overline{T}_2 - \overline{T}_s) , \tag{A.37}
\]

where the nomenclature of Fig. 7 applies to the temperatures, T, and

\[
\overline{T}_s = \text{mean shell temperature, } ^\circ\text{F},
\]
\[
t^* = \text{transport time, sec},
\]
\[
\tau = \text{heat transfer time constant } \frac{MC_p}{hA}, \text{ sec},
\]
\[
n = \text{section length} = hA/WC_p, \text{ dimensionless}.
\]

The subscripts have the following meanings:

1 = fluid 1 side,
2 = fluid 2 side,
T = tube side,
s = shell side.

Also,

h = heat transfer coefficient, Btu/sec.ft^2.^\circ F,
A = heat transfer area, ft^2,
M = mass of tube or shell, lb,
C_p = specific heat, Btu/lb.^\circ F,
W = mass flow rate, lb/sec.

Since it is the radiator air flow rate that is varied to change the load demand, the radiator shell-side coefficients will vary with power level. The coefficients listed in Appendix B are for a 197-lb/sec air flow rate, corresponding to 10-Mw power removal at design temperatures. In all the studies, h_{air} was varied as the 0.6 power of the flow rate, and W_{air} as the first power.

---

## Page 67

The solutions of the Laplace-transformed transfer function equations are

\[
\frac{\hat{T}_{1,\text{out}}}{\hat{T}_{1,\text{in}}} = \frac{(2 - n_1) + n_1 B}{t_1^* s + 2} F,
\]
(A.38)

\[
\frac{\hat{T}_{2,\text{out}}}{\hat{T}_{2,\text{in}}} = \frac{\left[ n_2 D + (2 - n_2 - n_s) + \frac{n_s}{\tau_s s + 1} \right] E}{t_2^* s + 2},
\]
(A.39)

\[
\frac{\hat{T}_{1,\text{out}}}{\hat{T}_{2,\text{in}}} = \frac{DE \left[ n_1 + C (2 - n_1) \right]}{t_1^* s + 2},
\]
(A.40)

\[
\frac{\hat{T}_{2,\text{out}}}{\hat{T}_{1,\text{in}}} = \frac{BF \left[ n_2 + (2 - n_2 - n_s) A + \frac{n_s}{\tau_s s + 1} A \right]}{t_2^* s + 2},
\]
(A.41)

where

\[
A = \frac{n_2}{t_2^* s + n_2 + 2 + n_s - \frac{n_s}{\tau_s s + 1}},
\]

\[
B = \frac{1}{\tau_{T1} s + 1 + \frac{\tau_{T1}}{\tau_{T2}} - \frac{\tau_{T1}}{\tau_{T2}} A},
\]

\[
C = \frac{n_1}{t_1^* s + n_1 + 2},
\]

\[
D = \frac{1}{\tau_{T2} s + 1 + \frac{\tau_{T2}}{\tau_{T1}} - \frac{\tau_{T2}}{\tau_{T1}} C},
\]

\[
E = \frac{2}{t_2^* s + n_2 + 2 + n_s - n_2 D - \frac{n_s}{\tau_s s + 1}},
\]

---

## Page 68

\[
F = \frac{2}{t_1^* s + n_1 + 2 - n_1 B}.
\]

To compute the transfer functions of an arbitrary number of equal lumps connected in series, we considered first the transfer functions for two lumps in series, as in Fig. A.3, where for each lump,

\[
G_1 = \frac{T_{1,\text{out}}}{T_{1,\text{in}}},
\]
\[
G_2 = \frac{T_{2,\text{out}}}{T_{2,\text{in}}},
\]
\[
G_3 = \frac{T_{2,\text{out}}}{T_{1,\text{in}}},
\]
\[
G_4 = \frac{T_{1,\text{out}}}{T_{2,\text{in}}}.
\]

The transfer functions for the two combined lumps are

\[
\left| \begin{array}{c}
\hat{T}_{1,\text{out}} \\
\hat{T}_{1,\text{in}}
\end{array} \right|_{\text{comb.}} = \frac{G_1 G_1'}{1 - G_3 G_4'},
\]
(A.42)

\[
\left| \begin{array}{c}
\hat{T}_{2,\text{out}} \\
\hat{T}_{2,\text{in}}
\end{array} \right|_{\text{comb.}} = \frac{G_2 G_2'}{1 - G_3 G_4'},
\]
(A.43)

\[
\left| \begin{array}{c}
\hat{T}_{2,\text{out}} \\
\hat{T}_{1,\text{in}}
\end{array} \right|_{\text{comb.}} = G_3' + \frac{G_1' G_2' G_3}{1 - G_3 G_4'},
\]
(A.44)

\[
\left| \begin{array}{c}
\hat{T}_{1,\text{out}} \\
\hat{T}_{2,\text{in}}
\end{array} \right|_{\text{comb.}} = G_4 + \frac{G_1 G_2 G_4'}{1 - G_3 G_4'}.
\]
(A.45)

To solve for more lumps in series, we set the primed functions equal to the respective combined transfer functions and repeated the computation.

---

## Page 69

Fig. A.3. Diagram for Computing Transfer Functions for Two Lumps in Series.

---

## Page 70

Equations for Piping Lags

The first-order (or well-stirred-tank) approximation used in the reduced model, is given by

\[
\frac{d\overline{T}}{dt} = \frac{1}{\tau} (T_{in} - \overline{T}) ,
\] (A.46)

where

\(\overline{T}\) = mean (and outlet) fluid temperature, \(^\circ\)F,
\(T_{in}\) = fluid inlet temperature, \(^\circ\)F,
\(\tau\) = fluid holdup time, sec,

and heat transfer to the piping is neglected.

In the intermediate model, fourth-order Padé approximations were used. They are series expansions of the Laplace transform expressions for a pure delay:

\[
e^{-\tau s} \approx \frac{1072 - 536 \tau s + 120 \tau^2 s^2 - 13.55 \tau^3 s^3 + \tau^4 s^4}{1072 + 536 \tau s + 120 \tau^2 s^2 + 13.55 \tau^3 s^3 + \tau^4 s^4} .
\] (A.47)

The heat transfer to the piping and the reactor vessel was approximated by lead-lag networks. The method for obtaining the coefficients \(L_1\) and \(L_2\) is described in detail in ref. 9. The general form of the equation is

\[
\frac{\hat{T}_{out}}{\hat{T}_{in}} = \frac{L_1 s + 1}{L_2 s + 1} .
\] (A.48)

In the complete model, the heat transfer to the piping and the transport lag were represented by the exact solution to the plug-flow equations:9

\[
\frac{\hat{T}_{out}}{\hat{T}_{in}} = e^{-\tau s} e^{-n} e^{n/(1+\tau_{ps})} ,
\] (A.49)

---

## Page 71

where

n = section length = hA/WC_p, dimensionless,
τ = transport lag, sec,
τ_p = time constant for heat transfer to pipe = MC_p/hA, sec.

Equations for Xenon Behavior

Xenon was considered only in the present frequency-response model. The following differential equations were used:

\[
\frac{dX_G}{dt} = K_1 X' - (K_2 + K_3 P_0) X_G ,
\] (A.50)

\[
\frac{dX'}{dt} = K_4 I + K_5 X_G - K_6 X' + K_7 P ,
\] (A.51)

\[
\frac{dI}{dt} = -K_8 I + K_9 P ,
\] (A.52)

\[
\delta k = -K_{10} X' - K_{11} X_G ,
\] (A.53)

where

X_G = xenon concentration in graphite, atoms/cc,
X' = xenon concentration in fuel salt, atoms/cc,
I = iodine concentration in fuel salt, atoms/cc,
P = nuclear power, Mw,
δk = change in reactor multiplication factor due to change in xenon concentrations,
K_1-11 = constants.

Delayed Power Equations

The equation for total thermal power, P_T, includes a first-order lag approximation of the delayed nuclear power due to gamma heating:

\[
\frac{dP_T}{dt} = (1 - K_d) \frac{dn}{dt} - \frac{(n - P_T)}{\tau_g} ,
\] (A.54)

---

## Page 72

where

K_d = the fraction of flux power delayed,
n = flux power, Mw,
P_T = total thermal power, Mw,
\tau_g = effective time constant for the delayed power, sec.

The frequency response of the thermal power in terms of n is

\[
\frac{\hat{P}_T}{\hat{n}} = \frac{(1 - K_d) \tau_g s + 1}{\tau_g s + 1}.
\]

(A.55)

---

## Page 73

Appendix B. Coefficients Used in the Model Equations

Core Thermal Equations Data

<table>
  <tr>
    <th>Study</th>
    <th>Region</th>
    <th>\( \tau_{F1} \) (sec)</th>
    <th>\( \tau_{F2} \) (sec)</th>
    <th>K<sub>1</sub></th>
    <th>K<sub>2</sub></th>
    <th>K<sub>G1</sub></th>
    <th>K<sub>G2</sub></th>
  </tr>
  <tr>
    <td colspan="8">Burke 1961 analog</td>
  </tr>
  <tr>
    <td>1</td>
    <td></td>
    <td>3.815000</td>
    <td>3.815000</td>
    <td>0.470000</td>
    <td>0.470000</td>
    <td>0.030000</td>
    <td>0.030000</td>
  </tr>
  <tr>
    <td colspan="8">Ball 1962 analog</td>
  </tr>
  <tr>
    <td>1</td>
    <td></td>
    <td>1.533</td>
    <td>1.607</td>
    <td>0.01493</td>
    <td>0.01721</td>
    <td>0.000946</td>
    <td>0.001081</td>
  </tr>
  <tr>
    <td>2</td>
    <td></td>
    <td>2.302</td>
    <td>1.974</td>
    <td>0.02736</td>
    <td>0.0455</td>
    <td>0.001685</td>
    <td>0.00306</td>
  </tr>
  <tr>
    <td>3</td>
    <td></td>
    <td>1.259</td>
    <td>1.259</td>
    <td>0.04504</td>
    <td>0.04656</td>
    <td>0.003029</td>
    <td>0.003131</td>
  </tr>
  <tr>
    <td>4</td>
    <td></td>
    <td>1.574</td>
    <td>3.064</td>
    <td>0.05126</td>
    <td>0.04261</td>
    <td>0.003477</td>
    <td>0.002395</td>
  </tr>
  <tr>
    <td>5</td>
    <td></td>
    <td>2.303</td>
    <td>1.574</td>
    <td>0.03601</td>
    <td>0.06069</td>
    <td>0.002216</td>
    <td>0.004081</td>
  </tr>
  <tr>
    <td>6</td>
    <td></td>
    <td>1.259</td>
    <td>1.259</td>
    <td>0.06014</td>
    <td>0.06218</td>
    <td>0.004044</td>
    <td>0.004182</td>
  </tr>
  <tr>
    <td>7</td>
    <td></td>
    <td>1.574</td>
    <td>3.066</td>
    <td>0.06845</td>
    <td>0.05664</td>
    <td>0.004603</td>
    <td>0.003184</td>
  </tr>
  <tr>
    <td>8</td>
    <td></td>
    <td>2.621</td>
    <td>1.525</td>
    <td>0.06179</td>
    <td>0.07707</td>
    <td>0.00392</td>
    <td>0.00583</td>
  </tr>
  <tr>
    <td>9</td>
    <td></td>
    <td>1.779</td>
    <td>2.983</td>
    <td>0.09333</td>
    <td>0.07311</td>
    <td>0.006277</td>
    <td>0.004305</td>
  </tr>
  <tr>
    <td colspan="8">1965 frequency-response and eigenvalue calculations</td>
  </tr>
  <tr>
    <td>1</td>
    <td></td>
    <td>1.386000</td>
    <td>1.454000</td>
    <td>0.014930</td>
    <td>0.017210</td>
    <td>0.000946</td>
    <td>0.001081</td>
  </tr>
  <tr>
    <td>2</td>
    <td></td>
    <td>2.083000</td>
    <td>1.424000</td>
    <td>0.027360</td>
    <td>0.045500</td>
    <td>0.001685</td>
    <td>0.003060</td>
  </tr>
  <tr>
    <td>3</td>
    <td></td>
    <td>1.139000</td>
    <td>1.139000</td>
    <td>0.045040</td>
    <td>0.046560</td>
    <td>0.003029</td>
    <td>0.003131</td>
  </tr>
  <tr>
    <td>4</td>
    <td></td>
    <td>1.424000</td>
    <td>2.772000</td>
    <td>0.051260</td>
    <td>0.042610</td>
    <td>0.003477</td>
    <td>0.002395</td>
  </tr>
  <tr>
    <td>5</td>
    <td></td>
    <td>2.084000</td>
    <td>1.424000</td>
    <td>0.036010</td>
    <td>0.060690</td>
    <td>0.002216</td>
    <td>0.004081</td>
  </tr>
  <tr>
    <td>6</td>
    <td></td>
    <td>1.139000</td>
    <td>1.139000</td>
    <td>0.060140</td>
    <td>0.062180</td>
    <td>0.004044</td>
    <td>0.004182</td>
  </tr>
  <tr>
    <td>7</td>
    <td></td>
    <td>1.424000</td>
    <td>2.774000</td>
    <td>0.068450</td>
    <td>0.056640</td>
    <td>0.004603</td>
    <td>0.003184</td>
  </tr>
  <tr>
    <td>8</td>
    <td></td>
    <td>2.371000</td>
    <td>1.380000</td>
    <td>0.061790</td>
    <td>0.077070</td>
    <td>0.003920</td>
    <td>0.005183</td>
  </tr>
  <tr>
    <td>9</td>
    <td></td>
    <td>1.610000</td>
    <td>2.700000</td>
    <td>0.093330</td>
    <td>0.073110</td>
    <td>0.006277</td>
    <td>0.004305</td>
  </tr>
  <tr>
    <td colspan="8">1965 extrema determination</td>
  </tr>
  <tr>
    <td>1</td>
    <td></td>
    <td>4.230</td>
    <td>4.230</td>
    <td>0.470</td>
    <td>0.470</td>
    <td>0.030</td>
    <td>0.030</td>
  </tr>
  <tr>
    <td colspan="8">1965 frequency-response with extrema data</td>
  </tr>
  <tr>
    <td>1</td>
    <td></td>
    <td>1.14068</td>
    <td>1.19664</td>
    <td>0.01518</td>
    <td>0.01750</td>
    <td>0.000695</td>
    <td>0.000794</td>
  </tr>
  <tr>
    <td>2</td>
    <td></td>
    <td>1.71431</td>
    <td>1.17195</td>
    <td>0.02783</td>
    <td>0.04627</td>
    <td>0.001237</td>
    <td>0.002247</td>
  </tr>
  <tr>
    <td>3</td>
    <td></td>
    <td>0.93740</td>
    <td>0.93740</td>
    <td>0.04581</td>
    <td>0.04735</td>
    <td>0.002224</td>
    <td>0.002299</td>
  </tr>
  <tr>
    <td>4</td>
    <td></td>
    <td>1.17195</td>
    <td>2.28136</td>
    <td>0.05213</td>
    <td>0.04333</td>
    <td>0.002531</td>
    <td>0.001758</td>
  </tr>
  <tr>
    <td>5</td>
    <td></td>
    <td>1.17513</td>
    <td>1.17195</td>
    <td>0.03662</td>
    <td>0.06172</td>
    <td>0.001627</td>
    <td>0.002996</td>
  </tr>
  <tr>
    <td>6</td>
    <td></td>
    <td>0.93740</td>
    <td>0.93740</td>
    <td>0.06116</td>
    <td>0.06324</td>
    <td>0.002969</td>
    <td>0.003071</td>
  </tr>
  <tr>
    <td>7</td>
    <td></td>
    <td>1.17195</td>
    <td>2.28300</td>
    <td>0.06961</td>
    <td>0.05760</td>
    <td>0.003380</td>
    <td>0.002338</td>
  </tr>
  <tr>
    <td>8</td>
    <td></td>
    <td>1.95133</td>
    <td>1.1374</td>
    <td>0.06284</td>
    <td>0.07838</td>
    <td>0.002878</td>
    <td>0.003806</td>
  </tr>
  <tr>
    <td>9</td>
    <td></td>
    <td>1.32503</td>
    <td>2.22210</td>
    <td>0.09492</td>
    <td>0.07435</td>
    <td>0.004609</td>
    <td>0.003161</td>
  </tr>
</table>

---

## Page 74

<table>
  <tr>
    <th>Study</th>
    <th>Region</th>
    <th>MC<sub>p1</sub> (Mw·sec/°F)</th>
    <th>MC<sub>p2</sub> (Mw·sec/°F)</th>
    <th>MC<sub>PG</sub> (Mw·sec/°F)</th>
    <th>hA (Mw/°F)</th>
    <th>I<sub>FL</sub></th>
    <th>I<sub>F2</sub></th>
    <th>I<sub>G</sub></th>
  </tr>
  <tr>
    <td>Burke 1961 analog</td>
    <td>1</td>
    <td>0.763000</td>
    <td>0.763000</td>
    <td>3.750000</td>
    <td>0.020000</td>
    <td>1.000000</td>
    <td>0.</td>
    <td>1.000000</td>
  </tr>
  <tr>
    <td>Ball 1962 analog</td>
    <td>1</td>
    <td>0.0188</td>
    <td>0.0197</td>
    <td>0.070</td>
    <td>0.265 × 10<sup>-3</sup></td>
    <td>0.02168</td>
    <td>0.02678</td>
    <td>0.04443</td>
  </tr>
  <tr>
    <td></td>
    <td>2</td>
    <td>0.0638</td>
    <td>0.0436</td>
    <td>0.2114</td>
    <td>0.814 × 10<sup>-3</sup></td>
    <td>0.02197</td>
    <td>0.06519</td>
    <td>0.08835</td>
  </tr>
  <tr>
    <td></td>
    <td>3</td>
    <td>0.0349</td>
    <td>0.0349</td>
    <td>0.1601</td>
    <td>0.609 × 10<sup>-3</sup></td>
    <td>0.07897</td>
    <td>0.08438</td>
    <td>0.16671</td>
  </tr>
  <tr>
    <td></td>
    <td>4</td>
    <td>0.0436</td>
    <td>0.0850</td>
    <td>0.2056</td>
    <td>0.794 × 10<sup>-3</sup></td>
    <td>0.08249</td>
    <td>0.04124</td>
    <td>0.12077</td>
  </tr>
  <tr>
    <td></td>
    <td>5</td>
    <td>0.1080</td>
    <td>0.0738</td>
    <td>0.3576</td>
    <td>1.338 × 10<sup>-3</sup></td>
    <td>0.02254</td>
    <td>0.06801</td>
    <td>0.09181</td>
  </tr>
  <tr>
    <td></td>
    <td>6</td>
    <td>0.0590</td>
    <td>0.0590</td>
    <td>0.2718</td>
    <td>1.031 × 10<sup>-3</sup></td>
    <td>0.08255</td>
    <td>0.08823</td>
    <td>0.17429</td>
  </tr>
  <tr>
    <td></td>
    <td>7</td>
    <td>0.0738</td>
    <td>0.1437</td>
    <td>0.3478</td>
    <td>1.343 × 10<sup>-3</sup></td>
    <td>0.08623</td>
    <td>0.04290</td>
    <td>0.12612</td>
  </tr>
  <tr>
    <td></td>
    <td>8</td>
    <td>0.2970</td>
    <td>0.1726</td>
    <td>0.9612</td>
    <td>3.685 × 10<sup>-3</sup></td>
    <td>0.02745</td>
    <td>0.05521</td>
    <td>0.08408</td>
  </tr>
  <tr>
    <td></td>
    <td>9</td>
    <td>0.2014</td>
    <td>0.3380</td>
    <td>0.9421</td>
    <td>3.624 × 10<sup>-3</sup></td>
    <td>0.06936</td>
    <td>0.03473</td>
    <td>0.10343</td>
  </tr>
  <tr>
    <td>1965 frequency-response and eigenvalue calculations</td>
    <td>1</td>
    <td>0.015100</td>
    <td>0.015800</td>
    <td>0.070000</td>
    <td>0.000392</td>
    <td>0.021680</td>
    <td>0.026780</td>
    <td>0.044430</td>
  </tr>
  <tr>
    <td></td>
    <td>2</td>
    <td>0.051200</td>
    <td>0.034900</td>
    <td>0.211400</td>
    <td>0.001204</td>
    <td>0.021970</td>
    <td>0.065190</td>
    <td>0.088350</td>
  </tr>
  <tr>
    <td></td>
    <td>3</td>
    <td>0.028000</td>
    <td>0.028000</td>
    <td>0.160600</td>
    <td>0.000900</td>
    <td>0.078970</td>
    <td>0.084380</td>
    <td>0.166710</td>
  </tr>
  <tr>
    <td></td>
    <td>4</td>
    <td>0.035000</td>
    <td>0.068200</td>
    <td>0.205600</td>
    <td>0.001174</td>
    <td>0.082490</td>
    <td>0.041240</td>
    <td>0.120770</td>
  </tr>
  <tr>
    <td></td>
    <td>5</td>
    <td>0.086600</td>
    <td>0.059200</td>
    <td>0.357600</td>
    <td>0.001977</td>
    <td>0.022540</td>
    <td>0.068010</td>
    <td>0.091810</td>
  </tr>
  <tr>
    <td></td>
    <td>6</td>
    <td>0.047300</td>
    <td>0.047300</td>
    <td>0.271800</td>
    <td>0.001525</td>
    <td>0.082550</td>
    <td>0.088230</td>
    <td>0.174290</td>
  </tr>
  <tr>
    <td></td>
    <td>7</td>
    <td>0.059200</td>
    <td>0.115200</td>
    <td>0.347800</td>
    <td>0.001985</td>
    <td>0.086230</td>
    <td>0.042900</td>
    <td>0.126120</td>
  </tr>
  <tr>
    <td></td>
    <td>8</td>
    <td>0.238000</td>
    <td>0.138400</td>
    <td>0.961200</td>
    <td>0.005445</td>
    <td>0.027450</td>
    <td>0.055210</td>
    <td>0.084080</td>
  </tr>
  <tr>
    <td></td>
    <td>9</td>
    <td>0.161500</td>
    <td>0.271000</td>
    <td>0.942100</td>
    <td>0.005360</td>
    <td>0.069360</td>
    <td>0.034730</td>
    <td>0.103430</td>
  </tr>
  <tr>
    <td>1965 extrema determination</td>
    <td>1</td>
    <td>0.750</td>
    <td>0.750</td>
    <td>3.58</td>
    <td>0.020</td>
    <td>1.0</td>
    <td>0.0</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>1965 frequency-response with extrema data</td>
    <td>1</td>
    <td>0.01581</td>
    <td>0.01654</td>
    <td>0.070</td>
    <td>0.588 × 10<sup>-3</sup></td>
    <td>0.02168</td>
    <td>0.02678</td>
    <td>0.04443</td>
  </tr>
  <tr>
    <td></td>
    <td>2</td>
    <td>0.05360</td>
    <td>0.03654</td>
    <td>0.2114</td>
    <td>1.806 × 10<sup>-3</sup></td>
    <td>0.02197</td>
    <td>0.06519</td>
    <td>0.08835</td>
  </tr>
  <tr>
    <td></td>
    <td>3</td>
    <td>0.02931</td>
    <td>0.02931</td>
    <td>0.1606</td>
    <td>1.35 × 10<sup>-3</sup></td>
    <td>0.07897</td>
    <td>0.08438</td>
    <td>0.16671</td>
  </tr>
  <tr>
    <td></td>
    <td>4</td>
    <td>0.03664</td>
    <td>0.07140</td>
    <td>0.2056</td>
    <td>1.761 × 10<sup>-3</sup></td>
    <td>0.08249</td>
    <td>0.04124</td>
    <td>0.12077</td>
  </tr>
  <tr>
    <td></td>
    <td>5</td>
    <td>0.09066</td>
    <td>0.06197</td>
    <td>0.3576</td>
    <td>2.965 × 10<sup>-3</sup></td>
    <td>0.06801</td>
    <td>0.06801</td>
    <td>0.09181</td>
  </tr>
  <tr>
    <td></td>
    <td>6</td>
    <td>0.04952</td>
    <td>0.04952</td>
    <td>0.2718</td>
    <td>2.287 × 10<sup>-3</sup></td>
    <td>0.08255</td>
    <td>0.08823</td>
    <td>0.17429</td>
  </tr>
  <tr>
    <td></td>
    <td>7</td>
    <td>0.06197</td>
    <td>0.12060</td>
    <td>0.3478</td>
    <td>2.977 × 10<sup>-3</sup></td>
    <td>0.08623</td>
    <td>0.04290</td>
    <td>0.12612</td>
  </tr>
  <tr>
    <td></td>
    <td>8</td>
    <td>0.24915</td>
    <td>0.14489</td>
    <td>0.9612</td>
    <td>8.167 × 10<sup>-3</sup></td>
    <td>0.02745</td>
    <td>0.05521</td>
    <td>0.08408</td>
  </tr>
  <tr>
    <td></td>
    <td>9</td>
    <td>0.16907</td>
    <td>0.28370</td>
    <td>0.9421</td>
    <td>8.04 × 10<sup>-3</sup></td>
    <td>0.06936</td>
    <td>0.03473</td>
    <td>0.10343</td>
  </tr>
</table>

---

## Page 75

Flow fractions FF in the four sections (nine-region core only) for all studies were

\[
\begin{array}{cccc}
\text{FF (1)} & \text{FF (2)} & \text{FF (3)} & \text{FF (4)} \\
0.0617 & 0.1383 & 0.234 & 0.566
\end{array}
\]

Neutron Kinetics Equations. Data*

1965 frequency-response, eigenvalue, and extrema data for decay constant \( \lambda_i (\text{sec}^{-1}) \):

\[
\begin{array}{ccccccc}
\lambda_1 & \lambda_2 & \lambda_3 & \lambda_4 & \lambda_5 & \lambda_6 \\
3.01 & 1.14 & 0.301 & 0.111 & 0.0305 & 0.0124
\end{array}
\]

1965 frequency-response data for total delayed-neutron fraction for ith precursor group, \( \beta'_i \):

\[
\begin{array}{ccccccc}
\beta'_1 & \beta'_2 & \beta'_3 & \beta'_4 & \beta'_5 & \beta'_6 \\
0.00028 & 0.000766 & 0.002628 & 0.001307 & 0.001457 & 0.000223
\end{array}
\]

1965 eigenvalue and extrema data for effective delayed-neutron fraction for ith precursor group:

\[
\begin{array}{ccccccc}
\beta_1 & \beta_2 & \beta_3 & \beta_4 & \beta_5 & \beta_6 \\
0.000277 & 0.000718 & 0.001698 & 0.000499 & 0.000373 & 0.000052
\end{array}
\]

Heat Exchanger and Radiator Data

Radiator air-side data given for 10-Mw conditions: heat exchanger fluid 1 = coolant, fluid 2 = fuel; radiator fluid 1 = coolant, fluid 2 = air.

<table>
  <tr>
    <th></th>
    <th>n_1</th>
    <th>n_2</th>
    <th>n_s</th>
    <th>t_1^*(sec)</th>
    <th>t_2^*(sec)</th>
    <th>t_{T1}^*(sec)</th>
    <th>t_{T2}^*(sec)</th>
    <th>t_s^*(sec)</th>
  </tr>
  <tr>
    <td>Burke 1961 and Ball 1962 analogs</td>
    <td>Heat exchanger</td>
    <td>0.980</td>
    <td>0.906</td>
    <td>0</td>
    <td>1.75</td>
    <td>2.24</td>
    <td>1.75</td>
    <td>1.165</td>
  </tr>
  <tr>
    <td></td>
    <td>Radiator</td>
    <td>0.0882</td>
    <td>0.260</td>
    <td>0</td>
    <td>7.14</td>
    <td>0.01</td>
    <td>2.35</td>
    <td>19.7</td>
  </tr>
  <tr>
    <td>1965 frequency-response, eigenvalue, and extrema determinations</td>
    <td>Heat exchanger</td>
    <td>1.10</td>
    <td>1.366</td>
    <td>0.1363</td>
    <td>2.01</td>
    <td>2.29</td>
    <td>0.569</td>
    <td>0.304</td>
    <td>1.14</td>
  </tr>
  <tr>
    <td></td>
    <td>Radiator</td>
    <td>0.8803</td>
    <td>0.2591</td>
    <td>0</td>
    <td>6.52</td>
    <td>0.01</td>
    <td>2.35</td>
    <td>19.7</td>
  </tr>
  <tr>
    <td>1965 frequency-response with extrema data</td>
    <td>Heat exchanger</td>
    <td>1.60</td>
    <td>1.611</td>
    <td>0.1363</td>
    <td>1.80</td>
    <td>2.29</td>
    <td>2.5</td>
    <td>1.16</td>
    <td>1.14</td>
  </tr>
  <tr>
    <td></td>
    <td>Radiator</td>
    <td>0.983</td>
    <td>0.2591</td>
    <td>0</td>
    <td>5.84</td>
    <td>0.01</td>
    <td>2.35</td>
    <td>19.7</td>
  </tr>
</table>

*See Table 1 of Section 4 for additional information.

---

## Page 76

Piping Lag Data

<table>
  <tr>
    <th></th>
    <th>Burke 1961</th>
    <th>Ball 1962</th>
    <th>1965 Frequency Response and Eigenvalue</th>
    <th>1965 Extrema Determinations</th>
    <th>1965 Frequency Response with Extrema Data</th>
  </tr>
  <tr>
    <td>Core to heat exchanger</td>
    <td>n<sub>P</sub> 3.09</td>
    <td>5.72</td>
    <td>5.77</td>
    <td>5.77</td>
    <td>6.30</td>
  </tr>
  <tr>
    <td>Heat exchanger to core</td>
    <td>n<sub>P</sub> 9.04</td>
    <td>9.02</td>
    <td>8.67</td>
    <td>8.67</td>
    <td>9.47</td>
  </tr>
  <tr>
    <td>Heat exchanger to radiator</td>
    <td>n<sub>P</sub> 5.2</td>
    <td>5.2</td>
    <td>4.71</td>
    <td>4.71</td>
    <td>4.22</td>
  </tr>
  <tr>
    <td>Radiator to heat exchanger</td>
    <td>n<sub>P</sub> 10.11</td>
    <td>10.11</td>
    <td>8.24</td>
    <td>8.24</td>
    <td>7.38</td>
  </tr>
</table>

The coefficients of the lead-lag approximation for fluid heat transfer to the piping apply to the Ball 1962 analog study:

<table>
  <tr>
    <th>Heat Exchanger to Core</th>
    <th>Heat Exchanger to Radiator</th>
    <th>Radiator to Heat Exchanger</th>
  </tr>
  <tr>
    <td>L<sub>1</sub></td>
    <td>14.35</td>
    <td>5.84</td>
    <td>5.58</td>
  </tr>
  <tr>
    <td>L<sub>2</sub></td>
    <td>16.67</td>
    <td>7.69</td>
    <td>8.33</td>
  </tr>
</table>

Xenon Equation Data

Data for 1965 frequency response and frequency response with extrema data:

\[
\begin{align*}
K_1 &= 1.587 \times 10^{-6} \\
K_2 &= 2.2575 \times 10^{-5} \\
K_3 &= 1.654 \times 10^{-6} \\
K_4 &= 2.84 \times 10^{-4} \\
K_5 &= 1.0714 \times 10^{-5} \\
K_6 &= 1.059 \times 10^{-3} \\
K_7 &= 2.885 \times 10^{-4} \\
K_8 &= 2.9 \times 10^{-5} \\
K_9 &= 9.47 \times 10^{-4} \\
K_{10} &= 3.07 \times 10^{-6} \\
K_{11} &= 1.03 \times 10^{-4}
\end{align*}
\]

Delayed Power Equation Data

See Table 1 of Section 4.

---

## Page 77

Appendix C. General Description of MSRE Frequency-Response Code

The MSRE frequency-response code (MSFR) is written in FORTRAN IV language for the IBM 7090 computers at the Oak Ridge Central Data Processing Facility. This language has builtin capabilities for handling complex algebra that result in considerable savings of programming effort.

MSFR uses transfer function techniques (rather than matrix methods) to compute frequency response. It exploits the fact that a reactor system is made up of separate components, each having a certain number of inputs and outputs, which tie in with adjacent components. The subroutines written for each subsystem were useful in other reactor and process dynamics calculations. The MAIN program of MSFR performs input, output, and supervisory chores, and calls the subroutines. A subroutine called CLOSED must be written to compute the desired closed-loop transfer functions from the component transfer functions.

The transfer function approach has several advantages over the matrix methods:

1. Input parameters are the physical coefficients of the subsystems, rather than sums and differences. This not only makes generating input data easy, it allows the computer to carry out the sum-difference-type arithmetic internally. Several matrix type computations for which the matrix coefficients were generated "carefully" with long slide rules resulted in large errors in the frequency response.

2. The frequency response of distributed-parameter models can be computed exactly with MSFR, while most matrix calculations are limited to lumped-parameter models.

3. MSFR calculations are much faster. The 7090 can put out between 1000 and 2000 frequency-response points per minute for the complete model. Typical running times for current matrix calculations are much longer.

The matrix technique has the advantages that special programming is not required for each different problem, and no algebraic manipulations of the equations are required. Also, matrix manipulations can be used

---

## Page 78

for optimization calculations, eigenvalue calculations, time-response calculations, and possibly many others, all with the same input data.

The advantages of both methods were exploited in this study.

The following subroutines of MSFR have potential as generally useful packages:

1. FWR, which calculates the frequency response (\( \hat{N}/\delta \hat{k} \)) of the nuclear kinetics equations for up to six groups of precursors, with an option for including circulating precursor dynamics.

2. CLMP, which computes the frequency response of a "typical" core region (as noted in Appendix A). Inputs are power and inlet temperature, and outputs are outlet temperature, nuclear average temperatures, and \( \delta k \).

3. COR9, which calculates the overall frequency responses of the MSRE nine-lump core model using CLMP outputs.

4. LHEX, which calculates the transfer functions of a lumped-parameter heat exchanger (as in Appendix A), with an input option for solving for up to 99 typical sections in series in a counterflow configuration.

5. FLAG, which computes the frequency response of piping lags for an arbitrary number of first-order series lags, a fourth-order Padé approximation, or a pure delay, or combinations of these, with heat transfer to the piping.

Figure C.1 shows the block diagram used as a guide to compute the closed-loop transfer functions. Typical outputs of the subroutine CLOSED are \( \hat{N}/\delta \hat{k} \) (closed loop), Nyquist stability information, nuclear average temperatures \( \hat{T}_F^*/\delta \hat{k} \) and \( \hat{T}_G^*/\delta \hat{k} \), and \( \hat{T}_{co}/\delta \hat{k} \) and \( \hat{T}_{ci}/\delta \hat{k} \).

Several commonly used transfer functions are

\[
\left| \begin{array}{c}
\hat{T}_{ci} \\
\hat{T}_{co} \text{ open primary loop}
\end{array} \right| \equiv \text{GS} = G_7 G_8 \left( G_9 + \frac{G_{10} G_{11} G_{13} G_{14} G_{15}}{1 - G_{12} G_{13} G_{14} G_{15}} \right),
\]

(C.1)

and

\[
\frac{\hat{N}}{\delta \hat{k}} = \frac{G_1}{1 + G_1 G_2 \left( \frac{G_4 G_5 \text{GS}}{1 - G_6 \text{GS}} + G_3 - \text{GX} \right)}.
\]

(C.2)

---

## Page 79

ORNL-DWG 65-9819

Fig. C.1. MSFR Reference Block Diagram.

---

## Page 80

Each of these closed-loop equations can be written as a single FORTRAN IV statement, so it is a simple matter to generate different functions. An option is also available in MSFR to print out all the internal or component transfer functions. FORTRAN IV listings, decks, and input information may be obtained from S. J. Ball.

---

## Page 81

Appendix D. Stability Extrema Calculation

For a linear description of a reactor system, the eigenvalues of the system matrix must all have negative real parts for stability. A technique\(^{16}\) was developed that systematically seeks out the combination of system parameters that causes the least stable condition in the feasible range (causes the dominant eigenvalue to become as positive as possible). This technique utilizes a form of the gradient-projection method to explore the hypersurface that defines the stability index (the negativeness of the real part of the dominant eigenvalue) as a function of the system parameters. The upper and lower limits on the expected ranges of system parameters constitute constraint surfaces that limit the area of search on the performance hypersurface.

The real part of the dominant eigenvalue is labeled \( \beta \). The change in \( \beta \) due to small changes in the system parameters, \( x_l \), is given by

\[
d\beta = \nabla \beta \cdot d\overline{x} = |\nabla \beta| \left| d\overline{x} \right| \cos \theta ,
\]

where

\[
\begin{align*}
d\beta &= \text{incremental change in } \beta, \\
\nabla \beta &= e_1 \frac{\partial \beta}{\partial x_1} + e_2 \frac{\partial \beta}{\partial x_2} + \ldots , \\
d\overline{x} &= e_1 dx_1 + e_2 dx_2 + \ldots , \\
e_i &= \text{a unit vector}, \\
\theta &= \text{angle between the vectors}.
\end{align*}
\]

Thus the maximum change in \( \beta \) occurs when \( \theta = 0 \); that is, the changes in the system parameters are in the same vector direction as the gradient vector. It is therefore expected that the greatest change in \( \beta \) will occur when the system parameters change in proportion to their corresponding elements in the gradient vector:

\[
dx_l = \gamma \frac{\partial \beta}{\partial x_l} ,
\]

---

## Page 82

where \( \gamma \) is a real positive coefficient whose magnitude is chosen to insure that constraints are satisfied.

It is clear that the calculated values of the components of \( \nabla \beta \) are the key quantities in implementation of this method. The method for finding \( \nabla \beta \) can be developed from the characteristic equation for the system given in determinant form:

\[
D = |A - sI| = 0,
\]
(D.3)

where

A = the system matrix,
s = an eigenvalue of A,
I = the unit diagonal matrix.

We now write D with some arbitrary eigenvalue, \( s_k \), factored out:

\[
D = (s - s_k) F(s) = 0,
\]
(D.4)

where F(s) is a nonzero determinant if \( s_k \) is a simple eigenvalue. We differentiate Eq. (D.4) with respect to an element, \( a_{ij} \), of the matrix, A, and with respect to s:

\[
\frac{\partial D}{\partial a_{ij}} = (s - s_k) \frac{\partial F(s)}{\partial a_{ij}} - F(s) \frac{\partial s_k}{\partial a_{ij}},
\]
(D.5)

\[
\frac{\partial D}{\partial s} = (s - s_k) \frac{\partial F(s)}{\partial s} + F(s).
\]
(D.6)

We then evaluate Eqs. (D.5) and (D.6) for \( s = s_k \) and take their ratio to get Eq. (D.7):

\[
\frac{\partial s_k}{\partial a_{ij}} = - \frac{\frac{\partial D}{\partial a_{ij}}}{\frac{\partial D}{\partial s}} \Bigg|_{s = s_k}.
\]
(D.7)

---

## Page 83

The derivative, \( \partial D / \partial a_{ij} \), is just the cofactor of \( a_{ij} \) in \( [A - sI] \), and \( \partial D / \partial s \) is the negative of the sum of the cofactors of diagonal elements of \( [A - sI] \). Thus Eq. (D.5) may be written

\[
\frac{\partial s_k}{\partial a_{ij}} = \frac{C_{ij}}{\sum\limits_{f=1}^n C_{ff}}.
\] (D.8)

If we choose \( s_k \) to be the least negative eigenvalue, the real part of \( s_k \) is just \( \beta \). Since \( a_{ij} \) is real, we may write

\[
\frac{\partial \beta}{\partial a_{ij}} = \operatorname{Re} \left[ \frac{C_{ij}}{\sum\limits_{f=1}^n C_{ff}} \right].
\] (D.9)

The derivative with respect to a system parameter, \( x_l \), is easily obtained from Eq. (D.9), since the following relation holds:

\[
\frac{\partial \beta}{\partial x_l} = \sum\limits_{i,j} \frac{\partial \beta}{\partial a_{ij}} \frac{\partial a_{ij}}{\partial x_l}.
\]

We use this in Eq. (D.9) to obtain

\[
\frac{\partial \beta}{\partial x_l} = \operatorname{Re} \left[ \frac{1}{\sum\limits_{f=1}^n C_{ff}} \sum\limits_{i=1}^n \frac{\partial a_{ij}}{\partial x_l} C_{ij} \right].
\] (D.10)

The usefulness of Eq. (D.10) rests on the ability to calculate the system eigenvalue, \( s_k \), to give \( [A - s_k I] \). This may be readily accomplished by using one of the standard eigenvalue computation methods, such as Parlett's method\(^{19}\) or the QR method.\(^{14}\)

The cofactors in Eq. (D.10) could be calculated directly with a method such as Gaussian elimination. However, this tedious procedure may be circumvented by application of a useful theorem from matrix algebra.

---

## Page 84

It is known that the cofactors of parallel lines in a matrix with order n and rank n - 1 are proportional.20 Since [A - S_k I] is a matrix with these properties, the cofactor calculation may be simplified. For instance, if the cofactors of the first row and first column of [A - s_k I] are calculated, all other cofactors are given by

\[
c_{ij} = \frac{c_{1i} c_{1j}}{c_{11}}.
\] (D.11)

Use of Eq. (D.11) to find the cofactors shown in Eq. (D.10) gives a practical method for finding the derivatives \( \partial \beta / \partial x_i \) needed to carry out the gradient-projection step shown in Eq. (D.2).

Gradient methods are useful for finding local extrema for nonlinear problems. However, it may be possible for the surface of \( \beta \) versus system parameters to have many peaks. The only technique currently suitable for handling this problem is to use multiple starts. The computer code developed to implement this method is set up to use multiple starts automatically.

The procedure for carrying out the maximization from a given base point is to recalculate the eigenvalues for several new parameter sets specified by steps out the gradient vector. The point that gives the system with the largest value of \( \beta \) is then used as a new starting point. This is repeated until a maximum within the constrained set of system parameters is found.

---

## Page 85

Internal Distribution

1. R. K. Adams
2. G. M. Adamson
3. R. G. Affel
4. L. G. Alexander
5. A. H. Anderson
6. R. F. Apple
7. C. F. Baes
8. J. M. Baker
9. M. A. Baker
10-34. S. J. Ball
35. S. E. Beall
36. E. S. Bettis
37. F. F. Blankenship
38. R. Blumberg
39. E. G. Bohlmann
40. C. J. Borkowski
41. G. H. Burger
42. O. W. Burke
43. S. Cantor
44. W. L. Carter
45. G. I. Cathers
46. E. L. Compere
47. J. A. Conlin
48. W. H. Cook
49. L. T. Corbin
50. G. A. Cristy
51. J. L. Crowley
52. F. L. Culler
53. D. G. Davis
54. S. J. Ditto
55. R. G. Donnelly
56. F. A. Doss
57. N. E. Dunwoody
58. J. R. Engel
59. E. P. Epler
60. W. K. Ergen
61. D. E. Ferguson
62. A. F. Fraas
63. E. N. Fray
64. H. A. Friedman
65. D. N. Fry
66. J. H Frye, Jr.
67. C. H. Gabbard
68. R. B. Gallaher
69. W. R. Grimes
70. A. G. Grindell
71. R. H. Guymon
72. P. H. Harley
73. C. S. Harrill
74. P. N. Haubeneich
75. G. M. Herbert
76. P. G. Herndon
77. V. D. Holt
78. P. P. Holz
79. A. Houtzeel
80. T. L. Hudson
81. P. R. Kasten
82. R. J. Kedl
83. M. J. Kelly
84-108. T. W. Kerlin
109. S. S. Kirslis
110. D. J. Knowles
111. A. I. Krakoviak
112. J. W. Krewson
113. B. R. Lawrence
114. C. G. Lawson
115. R. B. Lindauer
116. M. I. Lundin
117. R. N. Lyon
118. J. H. Marable
119. C. D. Martin
120. C. E. Mathews
121. H. G. MacPherson
122. H. C. McCurdy
123. W. B. McDonald
124. H. F. McDuffie
125. C. K. McGlothlan
126. L. E. McNees
127. A. J. Miller
128. W. R. Mixon
129. R. L. Moore
130. H. G. O'Brien
131. P. Patriarca
132. H. R. Payne
133. A. M. Perry
134. H. B. Piper
135. B. E. Prince
136. J. L. Redford
137. M. Richardson
138. R. C. Robertson
139. J. C. Robinson
140. H. C. Roller
141. D. P. Roux
142. H. C. Savage

---

## Page 86

143. H. W. Savage
144. A. W. Savolainen
145. D. Scott
146. H. E. Seagren
147. J. H. Shaffer
148. M. J. Skinner
149. A. N. Smith
150. P. G. Smith
151. W. F. Spencer
152. I. Spiewak
153. R. C. Sterfy
154. H. H. Stone
155. R. S. Stone
156. A. Teboada
157. J. R. Tallackson
158. R. E. Thoma
159. G. M. Tolson
160. D. B. Trauger
161. W. C. Ulrich
162. B. H. Webster
163. A. M. Weinberg
164. K. W. West
165. M. E. Whatley
166. J. C. White
167. G. D. Whitman
168. R. E. Whitt
169. H. D. Wills
170. J. V. Wilson
171. L. V. Wilson
172. M. M. Yarosh
173. MSRP Director's Office, Rm. 219, 9204-1
174-175. Reactor Division Library
176-177. Central Research Library
178-179. Document Reference Section
180-184. Laboratory Records Department
185. Laboratory Records, RC

External Distribution

186-187. D. F. Cope, AEC, ORO
188. R. W. Garrison, AEC, Washington, D.C.
189. S. H. Hanauer, University of Tennessee, Knoxville
190. D. C. Keeton, Tennessee Valley Authority, EGCR Site
191. H. M. Roth, AEC, ORO
192. R. F. Saxe, North Carolina State University, Raleigh, N.C.
193. W. L. Smalley, AEC, ORO
194. S. E. Stephenson, University of Arkansas, Fayetteville, Ark.
195. M. J. Whitman, AEC, Washington, D.C.
196-210. Division of Technical Information Extension