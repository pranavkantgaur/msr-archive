# ORNL-TM-1445



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

ORNL - TM - 1445
COPY NO. - 76
DATE - April 5, 1966

SIMULATORS FOR TRAINING MOLTEN-SALT REACTOR EXPERIMENT OPERATORS

S.J. Ball

ABSTRACT

Two on-site reactor kinetics simulators were developed for training operators of the Molten-Salt Reactor Experiment (MSRE) in nuclear startup and power-level operating procedures. Both simulators were set up on general purpose, portable Electronic Associates, Inc., TR-10 analog computers and were connected to the reactor control and instrumentation system.

The training program was successfully completed. Also, the reactor control and instrumentation system, the operating procedures, and the rod and radiator-door drives were checked out. Some minor modifications were made to the system as a result of the experience with these simulators.

RELEASED FOR ANNOUNCEMENT
IN NUCLEAR SCIENCE ABSTRACTS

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

CONTENTS

Abstract ............................................................................. 1

1. Introduction ................................................................. 5

2. Startup (Zero Power) Simulator ........................................ 5

3. Power Level Simulator .................................................. 8

4. Time Required for Setup of Simulators ............................. 13

5. Conclusions ............................................................... 13

6. Appendix ....................................................................... 15

   6.1 Details of Startup Simulation ................................. 15

   6.2 Details of Power Level Simulation .......................... 19

      6.2.1 Neutron Kinetics Equations ............................. 19

      6.2.2 Core Thermal Dynamic Equations ..................... 21

      6.2.3 Radiator Effectiveness ................................. 22

      6.2.4 Xenon Poisoning ......................................... 23

---

## Page 4

---

---

## Page 5

1. INTRODUCTION

Two reactor kinetics simulators were developed for training operators of the Molten-Salt Reactor Experiment (MSRE) in nuclear startup and power-level operation procedures. Both simulators were installed at the reactor site, and were connected to the reactor instrumentation and controls system. The operators were trained in startup, or zero power, operation with the simulator in February 1965 and in power-level operation in October 1965.

Both simulators were set up on general purpose, portable Electronic Associates, Inc., TR-10 analog computers (borrowed from the Instrumentation and Controls Division analog computer pool). No special hardware (other than the computers) was required. Although most of the simulation techniques were straightforward, a few special techniques were devised.

This report describes the two simulators.

2. STARTUP (ZERO POWER) SIMULATOR

The startup simulator, set up on one TR-10 analog computer (Fig. 1), computed the reactor neutron level from \(10^{-2}\) w to 1.5 Mw as a function of control-rod-induced reactivity perturbations. The effect of nuclear power on system temperatures was not included.

ORNL DWG. 66-4834

<table>
  <tr>
    <th>INPUTS</th>
    <th>OUTPUTS</th>
    <th>REACTOR INSTRUMENTATION</th>
  </tr>
  <tr>
    <td>ROD POSITIONS<br>1<br>2<br>3<br>LINEAR FLUX RANGE</td>
    <td>SIMULATOR<br>NEUTRON LEVEL:<br>LINEAR POWER<br>LOG POWER<br>LOG COUNT RATE<br>PERIOD<br>FISSION CHAMBER POSITION</td>
    <td>RR-8100<br>RR-8200<br>CONSOLE METER: CHANNEL 1<br>CONSOLE METER: CHANNEL 2<br>SPECIAL: ON CONSOLE</td>
  </tr>
</table>

Fig. 1. Diagram of Startup Simulator.

---

## Page 6

The inputs to the simulator were signals indicating the actual positions of the control rods, and the outputs (indicated on the reactor instrumentation) were log count rate, period, log power, and linear power.

The linear flux-range input signal was taken from the selector switch on the reactor console. The fission-chamber position readout was provided by a meter mounted on the console. The fission chamber is the detector for the wide-range counting channel system.1 The chamber position is servo-controlled to give a constant output signal, and the chamber position is related to the log of the nuclear power. The period interlocks and the flux control system were also used.

The operators practiced the approach-to-critical experiment (in which plots of inverse count rate vs rod position are used to extrapolate to the critical rod position) and rod-bump experiments for calculating differential rod-reactivity worth from measurements of stable reactor period. The simulator was also used to check out the flux servo controller.

Rod position signals were obtained from the three potentiometers normally used by the MSRE computer. The "S" curve relating rod worth and position was approximated for the regulating rod by a diode function generator (Fig. 2). The rod worth vs position relationship for the other two rods was linear.

1S.E. Beall et al., MSRE Design and Operations Report, Part V, Reactor Safety Analysis Report, ORNL-TM-732 (August 1964), pp. 96-98.

![Simulator Approximation of Regulating Rod Worth vs Position.](https://i.imgur.com/3Q5z5QG.png)

Fig. 2. Simulator Approximation of Regulating Rod Worth vs Position.

---

## Page 7

The analog circuit used to compute reactivity from the three rod positions included the effects of the position of one rod on the total worth of the others (Table 1).

Table 1. Full-Scale Rod Worths

<table>
  <tr>
    <th rowspan="2">Rod</th>
    <th rowspan="2">Position</th>
    <th colspan="2">Full-Scale Rod Worth (% δK/K)</th>
    <th rowspan="2">Reactivity vs Position</th>
  </tr>
  <tr>
    <th></th>
    <th></th>
  </tr>
  <tr>
    <td rowspan="2">Regulating Rod</td>
    <td>Shims out</td>
    <td>2.6</td>
    <td></td>
    <td>"S" curve</td>
  </tr>
  <tr>
    <td>Shims in</td>
    <td>1.3</td>
    <td></td>
    <td>"S" curve</td>
  </tr>
  <tr>
    <td rowspan="2">Both Shims</td>
    <td>Regulating rod out</td>
    <td>5.8</td>
    <td></td>
    <td>linear</td>
  </tr>
  <tr>
    <td>Regulating rod in</td>
    <td>4.5</td>
    <td></td>
    <td>linear</td>
  </tr>
</table>

The neutron level computation was made by converting the kinetics equations to logarithmic form,2 since the neutron level varied over eight decades. Two effective delayed-neutron precursor groups were used. The usual method of including the source term in these equations was found to be unsatisfactory, and a special circuit was used (see Sect. 6.1).

The conversion of log power to linear power was approximated by using a squaring device that gave adequate accuracy over each linear (1.5 decade) range (Fig. 3). A voltage signal from the reactor instrumentation linear-

2A.E. Rogers and T.W. Connolly, Analog Computation in Engineering Design, pp. 334-7, McGraw-Hill, New York, 1960.

![Approximate Log-to-Linear Conversion](https://i.imgur.com/3Q5z5QG.png)

Fig. 3. Approximate Log-to-Linear Conversion.

---

## Page 8

range selector circuit was subtracted from the log power signal, and this difference was then converted to the linear signal.

The equations and analog computer circuit used for the startup simulator are given in Sect. 6.1

3. POWER LEVEL SIMULATOR

The power level simulator, set up on two TR-10 analog computers (Fig. 4), simulated the kinetic behavior of the MSRE for power levels

<table>
  <tr>
    <th>INPUTS</th>
    <th>OUTPUTS</th>
    <th>REACTOR INSTRUMENTATION</th>
  </tr>
  <tr>
    <td>ROD POSITIONS<br>1<br>2<br>3</td>
    <td>NEUTRON LEVEL:<br>LINEAR POWER<br>LOG POWER<br>LOG COUNT RATE<br>PERIOD<br>FISSION CHAMBER POSITION</td>
    <td>RR-8100<br>RR-8200<br>CONSOLE METER: CHANNEL 1<br>CONSOLE METER: CHANNEL 2<br>SPECIAL: ON CONSOLE</td>
  </tr>
  <tr>
    <td>RADIATOR DOOR POSITIONS<br>1<br>2</td>
    <td>REACTOR INLET TEMPERATURE<br>REACTOR OUTLET TEMPERATURE</td>
    <td>TR-202-A5</td>
  </tr>
  <tr>
    <td>RADIATOR AIR ΔP</td>
    <td>RADIATOR SALT OUTLET TEMP.<br>RADIATOR SALT ΔT<br>RADIATOR HEAT POWER FLOW (CONST.) × ΔT</td>
    <td>TI-202-A2<br>TdI-201-A<br>XpR-201-A</td>
  </tr>
  <tr>
    <td>REACTOR CONTROL MODE</td>
    <td></td>
    <td></td>
  </tr>
</table>

Fig. 4. Diagram of Power Level Simulator.

between 0.5 and 12 MW. The inputs were signals indicating the actual positions of the rods and the radiator doors and the actual pressure drop of the cooling air across the radiator. The outputs were neutron levels and temperatures. The usual nuclear information and key system temperature outputs were indicated on the reactor instrumentation. The reactor power-level servo controller and radiator load control systems were also used.

The reactivity inputs from control-rod position signals were computed as in the startup simulation. The neutron level computation (using two delayed-neutron precursor groups) solved the linear, rather than logarithmic, kinetics equations. Only the 0 to 1.5 and the 0 to 15 MW ranges on the reactor linear power channels were operational. Conversion from linear to log power was approximated using a square-root device (Fig. 5).

---

## Page 9

ORNL DWG. 66-4838

![Block diagram and graph showing indicated power signal vs. computed linear power, with labeled points and curves for simulator approximation and desired output.](https://i.imgur.com/3Q5z5QG.png)

Fig. 5. Approximate Linear-to-Log Conversion.

---

## Page 10

Other reactivity inputs to the power level simulator were from computed xenon poisoning, noise, and fuel and graphite temperature changes. The xenon-poisoning computation (Fig. 6) was included as an option. In consideration of the long time-constants of xenon buildup and decay, the equations were time scaled to run at ten times real time.

ORNL DWG. 66-4839

![Diagram of Xenon Poisoning Computation](https://i.imgur.com/3Q5z5QG.png)

Steady-State Xe Poisoning When P = 10 Mw:
\( \delta \) K Fuel = -0.7%
\( \delta \) K Graphite = -0.79%

Fig. 6. Diagram of Xenon Poisoning Computation.

The reactivity noise input was included to offset complaints typical of usual simulators about how "smooth" the flux output is compared with the noisy output of actual reactors. An operational amplifier with high resistance feedback (40 megohms) was used as the noise source.

A simplified simulation of the thermal kinetics of the MSRE was used which was based on previous studies of reactor dynamics.3

The core was represented by two fuel "lumps," or nodes, and the graphite by one. Six more lumps were used to represent the rest of the system. The thermal characteristics are summarized in Table 2.

The heat removal rate from the radiator is controlled by varying the air flow through the radiator; hence, the radiator salt outlet temperature is affected by salt inlet temperature, air inlet temperature, and air flow rate changes. A simple but fairly accurate way of simulating the heat removal is to make use of the relationship of radiator cooling "effectiveness" as a function of air flow rate. Cooling effectiveness is defined as the ratio of the actual temperature decrease of the hot fluid to the temperature decrease in an ideal (i.e., infinite heat-transfer surface) heat exchanger:

3S.J. Ball and T.W. Kerlin, Stability Analysis of the Molten-Salt Reactor Experiment, ORNL-TM-1070 (Dec. 1965).

---

## Page 11

Table 2. MSRE Thermal Characteristics Used in the Power Level Simulator

<table>
  <tr>
    <th> </th>
    <th> </th>
  </tr>
  <tr>
    <td>Core transit time, sec</td>
    <td>7.6 (two lumps)</td>
  </tr>
  <tr>
    <td>Graphite time-constant, sec</td>
    <td>200.0</td>
  </tr>
  <tr>
    <td>Heat exchanger to core transit time, sec<sup>a</sup></td>
    <td>10.0</td>
  </tr>
  <tr>
    <td>Core to heat exchanger transit time, sec</td>
    <td>6.67</td>
  </tr>
  <tr>
    <td>Radiator transit time, sec</td>
    <td>6.67</td>
  </tr>
  <tr>
    <td>Radiator to heat exchanger transit time, sec<sup>a</sup></td>
    <td>10.0 (two lumps)</td>
  </tr>
  <tr>
    <td>Heat exchanger to radiator transit time, sec<sup>a</sup></td>
    <td>5.0</td>
  </tr>
  <tr>
    <td colspan="2">Heat exchanger "effectiveness" factors at steady state<sup>b</sup>:</td>
  </tr>
  <tr>
    <td>\( \frac{T_{po}}{T_{pi}} = 0.7029 \)</td>
    <td>\( \frac{T_{po}}{T_{si}} = 0.2971 \)</td>
  </tr>
  <tr>
    <td>\( \frac{T_{so}}{T_{pi}} = 0.4478 \)</td>
    <td>\( \frac{T_{so}}{T_{si}} = 0.5522 \)</td>
  </tr>
</table>

<sup>a</sup> Holdup time in heat exchanger is included in the other transit times.
<sup>b</sup> P, primary; S, secondary; i, inlet; and o, outlet.

---

## Page 12

\[
E_c = \frac{T_{\text{salt in}} - T_{\text{salt out}}}{T_{\text{salt in}} - T_{\text{air in}}}.
\]

The salt outlet temperature is computed from

\[
T_{\text{salt out}} = T_{\text{salt in}} - E_c (T_{\text{salt in}} - T_{\text{air in}}).
\]

The calculated cooling effectiveness as a function of air flow rate and the linear approximation used in the simulator are shown in Fig. 7.

![Graph showing cooling effectiveness vs cooling air flow rate, with calculated and simulator approximation curves](https://i.imgur.com/3Q5z5QG.png)

Fig. 7. MSRE Radiation Cooling Effectiveness vs Air Flow Rate.

---

## Page 13

The air flow rate \( W_a \) through the radiator was computed from

\[
W_a = K \sqrt{\Delta P_a} (X_1 + X_2),
\]

where

\[
K = \text{constant adjusted to give 10 Mw cooling at full air flow},
\]
\[
\Delta P_a = \text{measured air pressure-drop signal across the radiator},
\]
\[
X_1, X_2 = \text{measured radiator door positions (inches raised)}.
\]

Conversion of the analog computer voltages representing temperatures to signals compatible with the Foxboro ECI instruments was done with straightforward resistance divider networks.

The equations and analog computer circuit used for the power level simulator are given in Sect. 6.2.

4. TIME REQUIRED FOR SETUP OF SIMULATORS

The engineering and craft time required to develop, install, and check out the simulators and to train the operators in their use was as follows (all values in man-weeks):

<table>
  <tr>
    <th></th>
    <th>Startup Simulator</th>
    <th>Power Level Simulator</th>
  </tr>
  <tr>
    <th colspan="3">Engineering Labor</th>
  </tr>
  <tr>
    <td>Development</td>
    <td>1.6</td>
    <td>1.4</td>
  </tr>
  <tr>
    <td>Set up and check out</td>
    <td>0.7</td>
    <td>1.2</td>
  </tr>
  <tr>
    <td>Lecturing on use</td>
    <td>0.3</td>
    <td>1.0</td>
  </tr>
  <tr>
    <th colspan="3">Craft Labor</th>
  </tr>
  <tr>
    <td>Installation</td>
    <td>0.3</td>
    <td>0.4</td>
  </tr>
  <tr>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <th>Total</th>
    <th>2.9</th>
    <th>4.0</th>
  </tr>
</table>

5. CONCLUSIONS

The two on-site training simulators were developed and operated satisfactorily as part of the MSRE operator training program. Besides the obvious function of training the operators, the simulators served as a

---

## Page 14

means of checking out the reactor instrumentation and control system, the operating procedures, and the rod and radiator-door drives. Some minor modifications were made to the system as a result of this experience with the simulators.

All manipulations required to operate the simulated reactor were done from the reactor console, and the readout devices were part of the standard reactor instrumentation.

---

## Page 15

6. APPENDIX

6.1 Details of Startup Simulation

The neutron kinetics equations are

\[
\frac{dn}{dt} = \frac{n}{l^*} [k(1 - \beta_T) - 1] + \sum_{i=1}^{6} \lambda_i C_i + S,
\] (1)

\[
\frac{dC_i}{dt} = \frac{kn\beta_i}{l^*} - \lambda_i C_i,
\] (2)

where

n = neutron population,
t = time, sec,
l* = prompt neutron lifetime, sec,
k = reactor multiplication,
\beta_T = total delayed neutron fraction,
\beta_i = effective delayed neutron fraction for i^{th} precursor group with fuel salt circulating,
\lambda_i = decay constant for i^{th} precursor group,
C_i = i^{th} precursor population,
S = rate of neutron production by source.

Rewrite Eqs. (1) and (2), assuming k\beta_T \approx \beta_T and \frac{kn\beta_i}{l^*} \approx \frac{n\beta_i}{l^*}:

\[
\frac{dn}{dt} = \frac{\delta k - \beta_T}{l^*} n + \sum_{i=1}^{6} \lambda_i C_i + S,
\] (3)

\[
\frac{dC_i}{dt} = \frac{n\beta_i}{l^*} - \lambda_i C_i.
\] (4)

Divide Eqs. (3) and (4) by n:

---

## Page 16

\[
\frac{1}{n} \frac{dn}{dt} = \frac{\delta k - \beta_T}{1^*} + \sum_{i=1}^6 \frac{\lambda_i C_i}{n} \frac{S}{n}
\] (3')

\[
\frac{1}{n} \frac{dC_i}{dt} = \frac{\beta_i}{1^*} - \frac{\lambda_i C_i}{n}.
\] (4')

Define new variables:

\[
M = \frac{dn}{dt} \frac{1}{n} = \text{reciprocal period},
\]

\[
v_i = \frac{C_i}{n},
\]

\[
w = \frac{S}{n}.
\]

Substitute into Eqs. (3') and (4'):

\[
M = \frac{\delta k}{1^*} - \frac{\beta_T}{1^*} + \sum_{i=1}^6 v_i \lambda_i + w,
\] (5)

\[
\frac{d v_i}{dt} = \frac{\beta_i}{1^*} - \lambda_i v_i - M v_i.
\] (6)

The usual method of computing the source term is as follows: noting that \( w n = S \) and

\[
\frac{d(w n)}{dt} = \frac{dS}{dt} = 0,
\]

therefore

\[
w \frac{dn}{dt} + n \frac{dW}{dt} = 0,
\]

or

\[
\frac{dW}{dt} = -\frac{W}{n} \frac{dn}{dt} = -M W.
\] (7)

The analog computer can usually solve a first-order differential equation such as Eq. (7) for W; however in this case, W becomes so small when \( n \gg S \) that the voltage representing W is within the noise level of the amplifier, so further computation with it is meaningless. To avoid this problem, the relationship between W and \( \log n \) was approximated as shown in Fig. 8.

---

## Page 17

Fig. 8. Approximation of Logarithmic Source Term W.

The six delayed-neutron precursor groups were approximated by two groups, as follows:

\[
\overline{\beta}_{1-3} = \sum_{1=1}^{3} \beta_1 = 0.002693,
\]

\[
\overline{\beta}_{4-6} = 0.000924,
\]

\[
\overline{\lambda}_{1-3} = \frac{\overline{\beta}_{1-3}}{\sum_{1=1}^{3} \beta_1} = 0.63 \text{ sec}^{-1},
\]

\[
\overline{\lambda}_{4-6} = 0.0442 \text{ sec}^{-1}.
\]

The prompt neutron lifetime \( \tau^* \) was 0.00024 sec, and \( \beta_p \) was 0.0064 (ref 4).

The analog computer circuit for the startup simulator is shown in Fig. 9.

4R.B. Lindauer, Revisions to MERE Design Data Sheets, Issue No. 9, ORNL-CF-64-6-43 (June 24, 1964).

---

## Page 18

Fig. 9. Analog Computer Circuit for the Startup Simulator.

---

## Page 19

6.2 Details of Power Level Simulation

6.2.1 Neutron Kinetics Equations

Equations (1) and (2) of Sect. 6.1, with two delayed-neutron precursor groups, were used. An analog circuit (Fig. 10) developed many years ago5 was used to solve these equations. This circuit is superior to most of those published in the literature, mainly because of the way in which the amplitude scaling is accomplished.

A key point in the scheme for simulating the equations is the use of a small feedback capacitor for the integration of the neutron level equation, rather than solving directly for dn/dt and then integrating with a conventional large-feedback-capacitance integrator.3 In Fig. 10, amplifier 1 (which solves for n) has a feedback capacitor of 10 1* μf. The amplifier gain is 1/10 1* R_in(sec^{-1}), where R_in is in megohms. With the assumption that all input resistors are 0.1 megohm, Eq. 1 can be rearranged to show the desired form of the inputs to amplifier 1, as follows:

\[
\frac{dn}{dt} \frac{1}{1*} (kn - kn \beta_T - n + 1* \lambda_1 C_1 + 1* \lambda_2 C_2).
\]

The quantity kn is generated from n and δk as shown in Fig. 10. Typically k will vary between 1.005 and 0.98 for control studies. Owing to the inherent inaccuracy of the multiplier, it is advantageous to let the full-scale output of the (δk x n) multiplier be only a few percent of kn. In the simulator, the voltage representing zero δk was offset, i.e., -1.5% ≤ δk ≤ +0.5%, because of the apparent deadband in the quarter-square multiplier when one input operates around zero volts. The quantity kn \beta_T is generated from

\[
0.1 \text{ kn } \times \frac{100}{\text{pot 2 setting}} \times \frac{\beta_T}{1 \text{ megohm input to amplifier 1}}
\]

the gain reductions thus allowing a reasonably large gain setting on pot 2.

The 1* \lambda_i C_i terms are obtained by first taking the Laplace transform of Eq. 2:

\[
SC_i = \frac{kn \beta_i}{1*} - \lambda_i C_i,
\]

which rearranged is

5By E.R. Mann (deceased), Instrumentation and Controls Division.

---

## Page 20

NOTE:
AMPLIFIER GAIN OF 1 IMPLIES 1-MEGOHM INPUT RESISTOR; GAIN OF 10 = 0.1M

Fig. 10. Analog Circuit Designed by E.R. Mann for Neutron Kinetics Equations.

---

## Page 21

\[
1 * \lambda_i C_i = kn \beta_i \left( \frac{\lambda_i}{S + \lambda_i} \right),
\]
where S is the Laplacian argument.

Solving for the output of integrator 4 [e_{(4)}]:

\[
\frac{de_{(4)}}{dt} = Se_{(4)} = -\lambda_i e_{(4)} + 0.1 \lambda_i kn
\]
\[
e_{(4)} = -0.1 kn \left( \frac{\lambda_i}{S + \lambda_i} \right)
\]

Multiplication of e_{(4)} by 100 \( \beta_i \) gives -10 kn\( \beta_i \left( \frac{\lambda_i}{S + \lambda_i} \right) \),

which is seen from Eq. (9) to equal -10 1*\( \lambda_i C_i \) as required for generating dn/dt in Eq. (8). Again, because the amplifier gains were reduced, the gains on the \( \beta_i \) pots could be increased.

This circuit clearly shows that for small values of 1* (e.g., 10^{-4} \rightarrow 10^{-6} sec) the feedback capacitor for amplifier 1 will be very small and thus will have a negligible effect on the response of n for the slow variations normally encountered in control studies. Under these conditions the negligible effect of this capacitor implies that the neutron kinetics are independent of 1*, and for m precursor groups, the neutron kinetics can be described by m differential equations, rather than (m + 1) equations. This simplification is useful when the kinetics equations are solved on a digital computer, because the maximum computation time interval is usually governed by the 1*/\( \beta_i \) time constant and must be made quite small to give stable (and accurate) answers.

6.2.2 Core Thermal Dynamic Equations

The fuel flow in the core is approximated by two first-order lags in series, and heat transfer takes place between the first fuel lump and the graphite. The nuclear importances of the two fuel lumps are equal. Forty-seven percent of the nuclear heat is generated in each fuel lump. The remaining 6% is generated in the graphite. The heat balance equations used for the core are as follows:

a. First fuel lump

\[
\frac{d\overline{T}_c}{dt} = -0.263\ \overline{T}_c + 0.017\ \overline{T}_G + 0.246\ T_{ci} + 0.0329\ n;
\]

---

## Page 22

b. Second fuel lump

\[
\frac{dT_{co}}{dt} = -0.263\ T_{co} + 0.263\ \overline{T}_c + 0.0329\ n;
\]

c. Graphite

\[
\frac{d\overline{T}_G}{dt} = -0.005\ \overline{T}_G + 0.005\ \overline{T}_c + 0.00084\ n.
\]

Temperatures are in \( ^\circ F \), time is in seconds, and neutron level \( n \) is in megawatts.

As discussed previously, the lags due to holdup and heat transfer in the loop external to the core were represented by six first-order lags. Each lag is described by the equation

\[
\frac{d\overline{X}}{dt} = \frac{1}{T} (X_{in} - \overline{X}),
\]

where \( T \) is the time constant of the lag.

6.2.3 Radiator Effectiveness

The plot of radiator cooling effectiveness vs air flow was calculated by

\[
E_c = \frac{T_{salt\ in} - T_{salt\ out}}{T_{salt\ in} - T_{air\ in}} = \frac{1 - \exp [-(1 - N_1)N_2]}{1 - N_1 \exp [-(1 - N_1)N_2]},
\]

where

\[
N_1 = \frac{(WC_p)_{salt}}{(WC_p)_{air}}
\]

\[
N_2 = \frac{UA}{(WC_p)_{salt}}
\]

\( W \) = mass flow rate, lb/sec,

\( C_p \) = specific heat, Btu/lb-\( ^\circ F \),

\( U \) = overall heat transfer coefficient, Btu/sec-ft\(^2\)-\( ^\circ F \),

\( A \) = heat transfer area, ft\(^2\).

---

## Page 23

Since air flow is perpendicular to the tubes, the heat transfer coefficient on the air side was assumed to vary as the 0.6 power of flow rate.

6.2.4 Xenon Poisoning

Even when time scaled by a factor of 10, the xenon transients are very very slow, and care had to be taken to avoid large errors due to integrator drift. Manual drift-control pots were added to both integrators in the circuit.

Fuel xenon was assumed to build up at a rate equal to iodine production, since the xenon stripping time-constant is small compared with those for decay, burnup, and diffusion to the graphite.

\[
\frac{d(\% \delta k)_{\text{fuel Xe}}}{dt} = [0.07 n - 0.000295 (\% \delta k)_{\text{fuel Xe}}],
\]

\[
\frac{d(\% \delta k)_{\text{graphite Xe}}}{dt} = 0.00025 (\% \delta k)_{\text{fuel Xe}}
\]
\[
- 0.000198 (\% \delta k)_{\text{graphite Xe}}
\]
\[
- 0.0000157 (\% \delta k)_{\text{graphite Xe}}^n .
\]

Since simulation pressed the limitations of the accuracy of the computer, some of the coefficients had to be field set to give proper steady-state output values. Although there would have been a number of advantages in speeding up the computation even more, it was not done because we didn't want to have the xenon dynamics confused with the reactor thermal dynamics.

Fig. 11 is the analog computer circuit used for the power level simulator.

---

## Page 24

Fig. 11. Analog Computer Circuit for the Power Level Simulator.

---

## Page 25

INTERNAL DISTRIBUTION

1. R.G. Affel
2-7. S.J. Ball
8. S.E. Beall
9. E.S. Bettis
10. R. Blumberg
11. E.G. Bohlmann
12. C.J. Borkowski
13. G.A. Cristy
14. J.L. Crowley
15. F.L. Culler
16. R.A. Dandl
17. J.R. Engel
18. E.P. Epler
19. D.E. Ferguson
20. C.H. Gabbard
21. R.B. Callaher
22. A.G. Grindell
23. R.H. Guymon
24. P.H. Harley
25. C.S. Harrill
26. P.N. Haubenreich
27. V.D. Holt
28. P.P. Holz
29. T.L. Hudson
30. P.R. Kasten
31. R.J. Kedl
32. T.W. Kerlin
33. S.S. Kirsilis
34. A.I. Krakoviak
35. M.I. Lundin
36. R.N. Lyon
37. C.E. Mathews
38. H.G. MacPherson
39. W.B. McDonald
40. H.F. McDuffie
41. C.K. McGlothlan
42. H.R. Payne
43. A.M. Perry
44. H.B. Piper
45. B.E. Prince
46. M. Richardson
47. H.C. Roller
48. H.C. Savage
49. D. Scott
50. H.E. Seagren
51. M.J. Skinner
52. A.N. Smith
53. P.G. Smith
54. R.C. Steffy
55. R.E. Thoma
56. G.M. Tolson
57. W.C. Ulrich
58. B.H. Webster
59. A.M. Weinberg
60. MSRP Director's Office, Rm. 219, 9204-1
61-62. Central Research Library
63. Document Reference Section
64-93. Laboratory Records Department
94. Laboratory Records, ORNL R.C.
95. ORNL Patent Office
96-110. Division of Technical Information Extension
111. Research and Development Division, ORO
112-113. D.F. Cope, ORO
114. R.G. Garrison, AEC, Washington
115. H.M. Roth, ORO
116. W.L. Smalley, ORO
117. M.J. Whitman, AEC, Washington

EXTERNAL DISTRIBUTION

118. S.H. Hanauer, Univ. Tenn.
119. R.F. Saxe, North Carolina State Univ.
120. S.E. Stephenson, Univ. Ark.