# ORNL-TM-4079



---

## Page 1

FORCED-CONVECTION
HEAT-TRANSFER MEASUREMENTS WITH
A MOLTEN FLUORIDE SALT MIXTURE
FLOWING IN A SMOOTH TUBE

J. W. Cooke
B. Cox

OAK RIDGE NATIONAL LABORATORY
OPERATED BY UNION CARBIDE CORPORATION • FOR THE U.S. ATOMIC ENERGY COMMISSION

---

## Page 2

This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Atomic Energy Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

---

## Page 3

Contract No. W-7405-eng-26

Reactor Division

FORCED-CONVECTION HEAT-TRANSFER MEASUREMENTS WITH A MOLTEN FLUORIDE SALT MIXTURE FLOWING IN A SMOOTH TUBE

J. W. Cooke
B. Cox

NOTICE
This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Atomic Energy Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, process or process disclosed, or represents that its use would not infringe privately owned rights.

MARCH 1973

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee 37830
operated by
UNION CARBIDE CORPORATION
for the
U. S. ATOMIC ENERGY COMMISSION

---

## Page 4

(There is no visible text on this page. Only a crescent moon symbol is present in the upper right corner.)

---

## Page 5

CONTENTS

Abstract ............................................. 1
Introduction ........................................ 1
Description of the Apparatus ......................... 2
Operating Procedures ................................ 11
Calculations ......................................... 15
Results ............................................. 16
Discussion ........................................... 24
Conclusions .......................................... 27
Acknowledgments ...................................... 27
References ........................................... 27
Appendix A - Additional Details of the Experimental System .... 29
Appendix B - Experimental Data ....................... 37
Appendix C - Computer Program ....................... 43
Appendix D - Chemical Analyses and Physical Properties of the Salt . 55

---

## Page 6

(0)
(0)

---

## Page 7

FORCED-CONVECTION HEAT-TRANSFER MEASUREMENTS WITH A MOLTEN FLUORIDE SALT MIXTURE FLOWING IN A SMOOTH TUBE

J. W. Cooke
B. Cox

ABSTRACT

Heat-transfer coefficients were determined experimentally for a proposed MSBR fuel salt (LiF-BeF2-ThF4-UF4; 67.5-20.0-12.0-0.5 mole %) flowing by forced convection through a 0.18-in.-ID horizontal, circular tube for the following range of variables:

Reynolds modulus	400 - 30,600
Prandtl modulus	4 - 14
Average fluid temperature (°F)	1050 - 1550
Heat flux (Btu/hr.ft²)	22,000 - 560,000

Within these ranges, the heat-transfer coefficient was found to vary from 320 up to 6900 Btu/hr.ft².°F (Nusselt modulus of 6.5 to 138). Correlations of the experimental data resulted in the equations:

\[
N_{Nu} = 1.89 \left[ N_{Re} N_{Pr} (D/L) \right]^{0.33} (\mu/\mu_s)^{0.14}
\]

with an average absolute deviation of 6.6% for \( N_{Re} < 1000 \);

\[
N_{Nu} = 0.107 \left( N_{Re}^{2/3} - 135 \right) N_{Pr}^{1/3} (\mu/\mu_s)^{0.14}
\]

with an average absolute deviation of 4.1% for \( 3500 < N_{Re} < 12,000 \); and

\[
N_{Nu} = 0.0234 N_{Re}^{0.8} N_{Pr}^{1/3} (\mu/\mu_s)^{0.14}
\]

with an average absolute deviation of 6.2% for \( N_{Re} > 12,000 \).

Keywords: Heat transfer, fused salts, forced convection, heat exchangers, fluid flow, correlations.

INTRODUCTION

The design of molten salt reactors requires detailed information about the transport properties of the proposed fuel, coolant and blanket mixtures. Although the molten salts generally behave as normal fluids with respect to heat transfer,\(^{1,2}\) the possibility of unexpected effects,

---

## Page 8

such as nonwetting of metallic surfaces or the formation of low-conductance surface films, indicates that heat-transfer measurements for specific reactor salts are needed.3 This report describes heat-transfer experiments with a proposed reactor fuel of mixed fluoride salts (LiF-BeF2ThF4-UF4; 67.5-20.0-12.0-0.5 mole %). The technique employs forced convection of the liquid salts through a smooth thin-walled Hastelloy N tube. Resistance heating supplies the tube with a uniform heat flux. This method is particularly well suited to the molten salt system because the electrical resistance of the molten salt is very large compared with that of the metal tube. Furthermore, the resistance of Hastelloy N remains nearly constant over the entire temperature range of the measurements, which simplifies the achievement of an axially uniform heat flux. In addition, a constant heat capacity of the molten salt in the observed temperature range makes possible several convenient assumptions in the calculation of local fluid bulk temperatures.

DESCRIPTION OF THE APPARATUS

The apparatus for studying heat transfer with the molten salt system is shown schematically in Fig. 1 and in the photograph, Fig. 2. Molten salt flows by means of gas pressure through a small diameter, electrically heated test section. The flow of molten salt alternates in direction as pressure from an inert gas supply is added to either of two storage vessels located at each end of the test channel. Each 6-gal salt reservoir is suspended from a weigh cell whose recorded signal indicates the flow rate. The flow of salt reverses automatically by the action of solenoid valves that control the flow of inert gas to the reservoirs. The rate of flow of the salt may be varied from 0.25 to 1.7 gal/min, emptying a reservoir in from 3 to 20 minutes.

The weigh cell circuit shown in Fig. 3 illustrates the electrical and mechanical systems that control the flow of gas and thereby the flow of molten salt. A second suspension system maintains tension on the test section, to prevent it from sagging, by means of counter weights connected by flexible cables. The test section consists of a smooth Hastelloy N tube, 24.5 in. long, 0.25-in. outside diameter, and 0.035-in.-wall

---

## Page 9

Fig. 1. Schematic diagram for determining the heat-transfer characteristics of molten salt by forced convection.

---

## Page 10

Fig. 2. Photograph of the apparatus viewed from the same aspect as that of Fig. 1.

---

## Page 11

ORNL-DWG 72-11510

WEIGH CELL
MECHANICAL DRIVES
HONEYWELL RECORDER CONTROL
RHEOSTAT
VIDAR
ELECTR SW
CAM
SOLENOID VALVE
SOLENOID VALVE
GAS
TANK
TANK

Fig. 3. Weigh cell circuit for molten salt heat-transfer system.

---

## Page 12

thickness and is resistance heated with a 60 Hz ac power supply. A detail of the mixing chambers located at each end of the test section is shown in Fig. A-1, Appendix A. The electrodes connecting the test section with the power circuit serve also as end plates of the disk-and-donut mixing chambers. The power circuit to the test section is shown in Fig. 4. The electrical power to the test section is supplied by a 440/25 v, 25 kva transformer and is measured with a General Electric watt transducer, also shown in Fig. 4. The test section is insulated with a 3-in.-thick layer of vermiculite powder contained in a sheet metal tray. The salt reservoirs and connecting tubes are heated by auxiliary clamshell and Calrod heaters placed in positions indicated in Fig. 1. A typical heater circuit for an auxiliary heater is depicted in Fig. 5.

The inlet and outlet salt temperatures are measured by four, 40-mil-diam, Chromel-Alumel sheathed thermocouples inserted into two wells in each mixing chamber (Fig. A-1). The temperature distribution along the test section is measured by a series of 24 Chromel-Alumel thermocouples (0.005-in.-diam wire) spot welded at 1-in. intervals to the outside tube wall. The scheme for attaching these thermocouples is shown in Fig. A-2.

Details of a salt reservoir can be seen in Fig. A-3. The interior of these tanks as well as the test section and the mixing chambers are stress relieved and hydrogen fired before they are assembled.

A data acquisition system provides for the automatic monitoring of the temperatures; record is made by a paper printout and a paper tape punch. In this system a multichannel Vidar data recorder reads emf signals from each thermocouple, from the weigh cells, and from the power circuit in a sequential switching arrangement known as a "crossbar scanner." The manufacturer claims an accuracy of better than ±0.5°F for the Vidar system. The data recording equipment is shown schematically in Fig. 6 and in a photograph in Fig. 7.

The weigh cell and wattmeter calibration curves and a list of pertinent experimental equipment may be found in Appendix A as Fig. A-4, Fig. A-5, and Table A-1, respectively.

---

## Page 13

Fig. 4. Test-section power circuit for molten salt heat-transfer experiment.

---

## Page 14

POWER CIRCUIT
115 VAC

NEUTRAL
HOT

EVI=VOLTMETER
EII=AMMETER
K=RELAY

VARIAC

EVI 0-150V
EII 0-10A
RELAY
HEATER
TE

INSTRUMENT POWER
TEMPERATURE CONTROLLER

Fig. 5. Typical heater circuit for molten salt heat-transfer experiments.

---

## Page 15

Fig. 6. Thermocouple circuit for molten salt heat-transfer system.

---

## Page 16

Fig. 7. Photograph of data recording equipment.

---

## Page 17

OPERATING PROCEDURES

In preparation for the addition of the molten salt mixtures, the system including the test section is heated to the desired temperature level above the melting point of the salt mixture. Approximately 165 lb of the molten salt is then introduced into one of the reservoirs by the force of argon gas pressure. Salt is forced back and forth through the test section as the operation of the apparatus is tested - for leaks, blockages, thermocouple and data recording functioning, etc. After the initial checkout procedure, the system is put on a standby mode by venting the gas pressure to the atmosphere and allowing the salt to siphon to equal levels in both reservoirs.* The standby mode is used to protect the test-section thermocouples by minimizing the heating of the test section.

Before each run, temperatures in the test section are raised to about 1000°F over a period of 45 minutes and the salt flow is reestablished. A fixed flow rate is established and power to the test-section heater is increased to the desired heat flux. When the temperatures indicate steady-state conditions, all parameters - power input, flow rate, and temperatures - are continuously recorded. The flow of salt is reversed when one reservoir is nearly empty, and the heat flux is momentarily reduced to about half the operating value to prevent a temperature excursion in the test section at the time of zero flow. The upper range of flow rates is limited by the time required to empty one of the reservoirs. Whenever the temperature exceeds the desired level, the system is allowed to cool by reducing the power to the test section and other appropriate heaters.

Periodic calibrations of radial heat losses were made by measuring the power required to maintain an empty test section in an isothermal condition as a function of temperature level. The information furnished by this calibration is used in each run, when an isothermal check of the test-section thermocouples is obtained at the desired temperature level

*This procedure resulted in several salt leaks when a number of power failures occurred during the standby condition. Melting of the confined salt was invariably accompanied by rupture of the thin-walled tubing due to the expansion of the salt upon partial melting. A better standby procedure would be to drain the salt into one reservoir, allowing unrestrained expansion of the salt during melting if an unexpected freeze should occur.

---

## Page 18

with the hot salt flowing and only enough heat added to the test section to equal the radial heat loss. In Fig. 8, typical test-section thermocouple readings from an isothermal run show a scatter band of ±4°F about the average outside wall temperature. The sheathed thermocouples in the mixing chambers read slightly higher during isothermal runs and are believed to be more accurate. Their readings, therefore, provide the basis for standardization and the tube wall readings are corrected to this standard.

Extensive tests were conducted to insure the reliability of the apparatus and experimental procedures. The first test-section tube produced erratic axial temperature patterns which did not improve with more thermal insulation of the test section. Subsequently, the anomalous axial temperature profiles were traced to the test section, in which a hole had burned through the wall and had been repaired by welding. Excessive weld material protruding into the tube was thought to have disturbed the temperature and velocity profiles. Replacement of the test section eliminated the difficulty.

Other possible sources of error were investigated during the search for the cause of the temperature irregularities. Electrical conduction through the molten salt would result in additional heating of the salt, but the ratio of the resistivity of the salt to that of the test section is greater than 2500, indicating very little heat generated in the salt in this manner. Additional calculations of the radial temperature distribution\(^4\) confirmed that not more than 0.2% of the power was expended by electrical conduction in the salt.

Temperature variations due to free convection are believed to be larger than those attributable to internal heating; but according to the criterion of Shannon and DePew,\(^5\) free convection in the horizontal test-section position is insignificant compared with forced convection in the range of Reynolds numbers described in this work.

As an additional check of natural-convection effects, the reactor fuel salt experiments were repeated with the test section anchored in a vertical position while other equipment arrangements and operational procedures remained unchanged. The object of the change was to compare the effects of free convection in the vertical and horizontal positions. A

---

## Page 19

Fig. 8. Tube wall thermocouple readings during isothermal salt flow.

---

## Page 20

crack developed in one of the piping connections to the test section after 8 runs and repairs were not attempted. However, the results of the vertical runs did not show any difference in the effect of free convection as related to the orientation of the test section. The data are presented later in the report and in Appendix B.

The possibility of heat conduction losses to the electrodes at the ends of the test section prompted calculations to be made based on the conservative assumptions of maximum heat flux and a minimum Reynolds number. The results of these calculations show that the net heat conduction in the axial direction is less than 0.1% of the total heat generated in the test section at a distance of 0.25 in. from the entrance.

The electrical resistivity of the Hastelloy N test-section tube varies less than 1% in the temperature range of 1000 to 1500°F and the heat capacity of the salt varies less than 5% over the same temperature range. The variation of the radial heat loss along length of tube is less than 10% and the heat loss itself is less than 5%. A constant axial voltage drop measured along the test section verified the uniformity of the heat flux generated in the test-section wall and provided a check of the wall thickness and tube radius variation as a function of its length.

Experiments conducted with a well-known heat-transfer salt (HTS)* provided a final test in the new test section of the experimental procedure. Earlier experiments2 showed that HTS data are well correlated by standard heat-transfer equations. The experiments with HTS in the present system demonstrated that the outside wall temperatures remained parallel to the mean salt temperature over half of the test-section length, indicating fully developed flow and a constant heat-transfer coefficient.

In 11 runs with HTS, the experimentally determined values of the heat-transfer coefficient were compared with those predicted by standard correlations. Ten of the values of the heat-transfer coefficient were within 13% of that predicted by the Sieder-Tate correlation6 and the other value was within 25%. Before the system was charged with reactor salts, the HTS was removed by extensively flushing with water and drying in heated vacuum for 10 days.

*HTS: KNO3-NaNO2-NaNO3 (44-49-7 mole %).

---

## Page 21

CALCULATIONS

The local coefficient of forced-convective heat transfer is defined by the equation

\[
h_x \equiv \frac{(q/A)_x}{(t_s - t_m)_x},
\]

where

h = coefficient of heat transfer, Btu/hr·ft²·°F; \( h_x \), at position x along tube;
q = heat-transfer rate to fluid, Btu/hr;
A = heat-transfer (inner) surface area, ft²;
t = temperature, °F; \( t_m \), fluid mixed mean at any position; \( t_s \), inner surface of the tube at any position x; \( t_w \), outer surface of the tube at any position x.

Beyond the thermal and hydrodynamic entrance regions, \( h_x \) reaches an asymptotic value. For a constant heat flux, \( (q/A)_x \), this limiting value will occur when \( (t_s - t_m)_x \) reaches a constant value.

The inside tube wall temperature is related to the measured outside tube wall temperature by the equation

\[
t_w - t_s = \frac{q + q_L}{2 \pi L k_m} \left[ \frac{(r_w)^2}{(r_w)^2 - (r_s)^2} \ln \left( \frac{r_w}{r_s} \right) - \frac{1}{2} \right] - \frac{q_L}{2 \pi L k_m} \left( \ln \frac{r_w}{r_s} \right),
\]

where

k = thermal conductivity of fluid, Btu/hr·ft·°F; \( k_m \), thermal conductivity of tube;
L = test-section length, ft;
r = test-section tube radius, ft; \( r_s \), inner surface; \( r_w \), outer surface;

this is the solution to the one-dimensional steady-state heat conduction equation with a source term and a heat loss, \( q_L \), at the outside wall.7
The only variable on the right-hand side of Eq. (2) is the thermal conductivity of the metal wall, \( k_m \), which remains nearly constant over small temperature rises along the tube. Thus, when the temperature profiles \( t_w \) and \( t_m \) are parallel, the fluid flow in the tube is essentially fully developed.

---

## Page 22

For most of the measurements, the heat gained by the fluid in traversing the test section was calculated by the equation

\[
q = w C_p (t_{m,o} - t_{m,i})
\]

in which

\( C_p \) = specific heat of fluid at constant pressure, Btu/lb·°F,
\( w \) = mass flow rate, lb/hr,
and subscripts
\( o \) = outlet
\( i \) = inlet.

For the later measurements (Runs 210 through 220), the heat gained by the fluid was determined from the electrical heat generation in the test section corrected for the calibrated heat loss. By calculating the heat input in this manner, the influence of the uncertainties in measuring the fluid mixed-mean inlet and outlet temperatures can be reduced.

The computer program used for reducing the experimental data is given in Appendix C.

RESULTS

Heat-transfer coefficients were determined experimentally in 70 runs covering the laminar, transition, and turbulent flow regimes. Ten runs with HTS to test the equipment are included with data shown in Appendix B. The physical properties and chemical analyses of the molten salt are listed in Appendix D, Tables D-1 and D-2, respectively.

The duration of a run usually permitted time for three thermocouple scans to demonstrate thermal steady state. Figure 9 shows typical outside wall temperatures and mean fluid temperatures. A straight line is drawn between the mean inlet and mean outlet fluid temperatures by assuming constant physical properties of the molten salt and uniform heat transfer over the inner surface of the test-section wall. These assumptions are supported by the constant heat capacity of the molten salt in the observed temperature range and the constant resistance of the Hastelloy N test section mentioned earlier.

---

## Page 23

Fig. 9. Axial temperature profiles for molten salt flowing in a smooth tube at laminar (\( N_{Re} = 597 \)), turbulent (\( N_{Re} = 28,104 \)), and transition (\( N_{Re} = 4277 \)) flow.

---

## Page 24

Three regions of \( N_{Re} \) are shown in Fig. 9 - the laminar, transition, and turbulent at \( N_{Re} = 597, 4277, \) and \( 28,104 \), respectively. The coefficient of heat transfer \( h_x \) assumes its limiting value rapidly for turbulent flow; but in laminar and transition flows, a significant entrance region is evident. This entrance region is seen more clearly when \( h_x \) is plotted versus the distance along the test section \( x \) as in Fig. 10 for the transition flow run. After the thermal and hydrodynamic boundary layers become fully developed, \( h_x \) decreases to a limiting value. The test section is not long enough for \( h_x \) to reach the limiting value in laminar flow. Therefore, integrated values of \( h_x \) over the entire tube length, coupled with the parameter \( D/L \), are used in developing the laminar flow correlations; whereas, the limiting constant \( h \) values are used for the transition and turbulent heat-transfer correlations.

Standard heat-transfer correlations for the three flow regimes are given in the following discussion of Eqs. (4) through (8). Heat-transfer data from the 70 runs are then presented in the dimensionless forms of standard correlations for comparison using the data listed in Appendix B and the physical properties in Table D-1.

1. For laminar, forced flow in the absence of natural convection, the equations of Sieder and Tate\(^6\) and Martinelli and Boelter\(^8\) are, respectively:

\[
N_{Nu} = 1.86 \left[ N_{Re} \ N_{Pr} \ (D/L) \right]^{1/3} (\mu/\mu_s)^{0.14}
\] (4)

and

\[
N_{Nu} = 1.62 \left[ N_{Re} \ N_{Pr} \ (D/L) \right]^{1/3}
\] (5)

2. For transition region flow beyond the entrance region, a modified form of Hausen equation\(^2\) is:

\[
N_{Nu} = 0.116 \left( N_{Re}^{2/3} - 125 \right) N_{Pr}^{1/3} (\mu/\mu_s)^{0.14}
\] (6)

3. For turbulent flow, the equations recommended in Ref. 9 and attributed to McAdams and to Sieder and Tate are respectively:

\[
N_{Nu} = 0.023 N_{Re}^{0.8} N_{Pr}^{0.4}
\] (7)

\[
N_{Nu} = 0.027 N_{Re}^{0.8} N_{Pr}^{1/3} (\mu/\mu_s)^{0.14}
\]

---

## Page 25

Fig. 10.  Axial variation of the heat-transfer coefficient (N_{Re} = 4277).

---

## Page 26

where

\[
N_{Nu} = \text{Nusselt modulus, } hD/k, \text{ dimensionless,}
\]
\[
N_{Pr} = \text{Prandtl modulus, } C_p \mu / k, \text{ dimensionless,}
\]
\[
N_{Re} = \text{Reynolds modulus, } \rho V D / \mu, \text{ dimensionless,}
\]

and

\[
V = \text{mean velocity of fluid, ft/hr,}
\]
\[
D = \text{inside diameter of tube, ft,}
\]
\[
\rho = \text{fluid density evaluated at fluid mixed-mean temperature, lb/ft}^3,
\]
\[
\mu = \text{fluid viscosity evaluated at fluid mixed-mean temperature, lb/hr-ft; } \mu_s, \text{ evaluated at temperature of the inner surface of the tube.}
\]

Equations (4), (6), and (8) are compared with the experimental data in Fig. 11. The experimental results are in good agreement in the laminar region but are slightly below the equations representing the transition and turbulent regions. For example, in the range \( 3500 < N_{Re} < 30,000 \), the data lie about 13% below Eqs. (6) and (8). The heat-transfer data could not be correlated in the transition range \( 2000 < N_{Re} < 4000 \) because of entrance effects that persisted over the length of the test section. The laminar data do not fit Eq. (5) as well as Eq. (4), as shown by comparing Figs. 12 and 11. Similarly, Eq. (7) provides no significant improvement in the correlation of the data for \( N_{Re} > 10,000 \) over that of Eq. (8) [compare Figs. 13 and 11].

The data plotted in Figs. 11 through 13 suggest that the experimental data for laminar and turbulent flow can be fitted to functions of the form:

\[
\text{Ordinate} = K N_{Re}^n,
\]

where K and n are dimensionless constants having different values for laminar and turbulent flows and the "ordinate" is the ordinate used in Fig. 11. Least-squares fits of the data to the form of Eq. (9) were carried out assuming a constant value (1/3) for the Prandtl modulus exponent. These fits were tried with and without a viscosity ratio correction term. We found that when the viscosity ratio correction term was included, the values for the Reynolds modulus exponent, n, came closer to the commonly accepted values of 1/3 for laminar flow and 0.8 for turbulent flow. The resulting equations fitting the experimental

---

## Page 27

\begin{figure}
\centering
\includegraphics{fig11.png}
\caption{Comparisons of the molten salt data for Eqs. (4), (6), and (8).}
\end{figure}

---

## Page 28

Fig. 12. Comparison of laminar flow data of molten salt with Eq. (5).

---

## Page 29

Fig. 13. Comparison of transition and turbulent data of molten salt with Eq. (7).

---

## Page 30

data are

\[
N_{Nu} = 1.89 \left[ N_{Re} \ N_{Pr} \ (D/L) \right]^{0.33} (\mu/\mu_s)^{0.14} ,
\]
(10)

with an average absolute deviation of 6.6% for \( N_{Re} < 1000 \); and

\[
N_{Nu} = 0.0234 \ N_{Re}^{2/3} \ N_{Pr}^{1/3} \ (\mu/\mu_s)^{0.14} ,
\]
(11)

with an average absolute deviation of 6.2% for \( N_{Re} > 12,000 \).

Because the data in the transition region did not follow the form of Eq. (9), the equation for the experimental data in this range of \( N_{Re} \) was obtained by adjusting the coefficient in Eq. (6), giving the following relation:

\[
N_{Nu} = 0.107 \left( N_{Re}^{1/3} - 135 \right) N_{Pr} \ (\mu/\mu_s)^{0.14} ,
\]
(12)

with an average absolute deviation of 4.1% for \( 3500 < N_{Re} < 12,000 \).

The heat-transfer measurements made with the test section oriented in a vertical position to test for the possible effects of free convection are in good agreement with the standard correlations, except for four higher points (see Figs. 11 and 13). These higher points were obtained with downflow in contradiction to the predicted enhancement of heat transfer with upflow. Thus, a systematic thermocouple error in one of the mixing chambers is the most probable cause of the higher results with downflow.

DISCUSSION

The results indicate that the proposed reactor fuel salt behaves as a normal fluid in the range \( 0.5 < N_{Pr} < 100 \) with regard to heat transfer. It should be noted that uncertainties in the physical properties of the salts reflect as great an effect on the correlations as does the uncertainty in the heat-transfer coefficient.

Our data lie below the standard correlations in the turbulent and transition regions but not in the laminar region. If the deviations in our data were caused by low-conductance surface films or entrained gas, one would expect the effect to be apparent in all three regions. An uncertainty in the viscosity of the salt might explain the discrepancies in

---

## Page 31

the turbulent and the transition regions since the heat-transfer function in the laminar region is almost independent of the viscosity. In addition, the lower values in the transition regime could be the result of the failure of the thermal boundary layer to fully develop over the length of the test section.

The problem of boundary-layer development is most pronounced in the range of Reynolds number 2000 < N_{Re} < 4000, where entrance effects persisted for the entire length of the test section. The same effect could be produced up to N_{Re} = 5000 at higher wall heat fluxes. Figure 14 illustrates the apparent effect of heat flux on the entrance region length. At N_{Re} = 3762 and a wall heat flux of 2.55 \times 10^6 \text{ Btu/hr-ft}^2, there is no region of constant heat-transfer coefficient. In contrast, temperature profiles at a similar Reynolds number, N_{Re} = 3565 and the lower wall heat flux of 0.74 \times 10^6 \text{ Btu/hr-ft}^2 show a constant heat-transfer coefficient over most of the test-section length. Since the viscosity of the fluid decreases with increasing temperature, heat transfer from the tube wall may be exerting a stabilizing effect on the laminar boundary layer,\(^{9,10}\) thus delaying transition.

Future experiments with the fuel salt should include system modifications so that the entrance region effects in transition flow can be better evaluated. Possible modifications would be the insertion of an unheated calming section prior to heat addition to permit establishment of the hydrodynamic boundary layer before changing the temperature profile. This would separate the two effects that now occur simultaneously. Another possibility would be to increase the length of the test section while maintaining a constant heat flux along the length. A sufficiently long tube might allow fully developed flow patterns to be reached before the test-section exit.

---

## Page 32

Fig. 14. Comparison of axial temperature profiles of the molten salt at similar \( N_{Re} \) with heat flux varied by a factor of 3.5.

---

## Page 33

CONCLUSIONS

We have found molten fluoride salt mixtures to behave, for the most part, as normal fluids with respect to forced-convection heating in a smooth tube. Although the present results average ~13% below the standard literature heat-transfer correlations, one must realize that some uncertainties exist in the physical properties of the salt and that the standard correlations themselves are based on heat-transfer data using fluids such as air, steam, water, petroleum, etc., which exhibit a ±20% scatter band around the standard curves.

No evidence of the existence or influence of low-conductance surface films, such as corrosion products, gases, or oxides, was found in the present studies. In the Reynolds modulus range from 2000 to 5000, we did find the heat-transfer coefficient to vary along the length of the tube in a manner which appeared related to a delay in the transition to turbulent flow. We believe this delay in transition is abetted by the stabilizing influence of heating a fluid whose viscosity has a large negative temperature coefficient. We intend to make further studies of this phenomenon.

ACKNOWLEDGMENTS

The design, construction, and operation of these experiments were made possible by the able assistance of J. J. Keyes, Jr., H. W. Hoffman, R. L. Miller, J. W. Krewson, W. A. Bird, and L. G. Alexander.

REFERENCES

1. H. W. Hoffman, Turbulent Forced-Convection Heat Transfer in Circular Tubes Containing Molten Sodium Hydroxide, USAEC Report ORNL-1370, Oak Ridge National Laboratory, October 1952; see also Proceedings of the 1953 Heat Transfer and Fluid Mechanics Institute, p. 83, Stanford University Press, Stanford, California, 1953.

2. H. W. Hoffman and S. I. Cohen, Fused Salt Heat Transfer - Part III: Forced-Convection Heat Transfer in Circular Tubes Containing the Salt Mixture NaNO2-NaNO3-KNO3, USAEC Report ORNL-2433, Oak Ridge National Laboratory, March 1960.

---

## Page 34

3. H. W. Hoffman and J. Lones, Fused Salt Heat Transfer - Part II: Forced-Convection Heat Transfer in Circular Tubes Containing NaK-KF-LiF Eutectic, USAEC Report ORNL-1777, Oak Ridge National Laboratory, February 1955.

4. H. F. Poppendiek and L. D. Palmer, Application of Temperature Solutions for Forced-Convection Systems with Volume Heat Sources to General Convection Problems, USAEC Report ORNL-1933, Oak Ridge National Laboratory, September 1955.

5. R. L. Shannon and C. A. DePew, Forced Laminar Flow Convection in a Horizontal Tube with Variable Viscosity and Free-Convection Effects, ASME Technical Paper 68-WA/HT-20.

6. E. N. Sieder and G. E. Tate, Heat Transfer and Pressure Drops of Liquids in Tubes, Ind. Eng. Chem. 28(12): 1429-1435 (1936).

7. P. F. Massier, A Forced-Convection and Nuclear-Boiling Heat-Transfer Test Apparatus, JPL-TR-32-47, Jet Propulsion Laboratory, March 3, 1961.

8. E. R. G. Eckert, A. J. Diaguila, and A. N. Curren, Experiments on Mixed-Free-and-Forced-Convective Heat Transfer Connected with Turbulent Flow Through a Short Tube, NACA TN-2974, National Advisory Committee for Aeronautics, July 1953.

9. W. M. Rohsenow and H. Y. Choi, Heat, Mass, and Momentum Transfer, Prentice-Hall, Englewood Cliffs, New Jersey, 1961.

10. H. Schlichting, Boundary Layer Theory, 4th ed., McGraw-Hill, New York, 1960.

11. A. R. Wazzan, The Stability of Incompressible Flat Plate Laminar Boundary Layer in Water with Temperature Dependent Viscosity, pp. 184-202 in Proceedings of the Sixth Southeastern Seminar on Thermal Sciences, Raleigh, North Carolina, April 13-14, 1970.

12. S. Cantor, ed., Physical Properties of Molten-Salt Reactor Fuel, Coolant, and Flush Salts, USAEC Report ORNL-TM-2316, Oak Ridge National Laboratory, August 1968.

13. J. W. Cooke, Thermophysical Properties, pp. 89-93 in MSRE Semian. Progr. Rept. Aug. 31, 1969, USAEC Report ORNL-4449, Oak Ridge National Laboratory.

---

## Page 35

APPENDIX A

ADDITIONAL DETAILS OF THE EXPERIMENTAL SYSTEM

---

## Page 36

<table>
  <tr>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
    <th>7</th>
    <th>8</th>
    <th>9</th>
    <th>10</th>
    <th>11</th>
    <th>12</th>
    <th>13</th>
    <th>14</th>
    <th>15</th>
    <th>16</th>
    <th>17</th>
    <th>18</th>
    <th>19</th>
    <th>20</th>
    <th>21</th>
    <th>22</th>
    <th>23</th>
    <th>24</th>
    <th>25</th>
    <th>26</th>
    <th>27</th>
    <th>28</th>
    <th>29</th>
    <th>30</th>
    <th>31</th>
    <th>32</th>
    <th>33</th>
    <th>34</th>
    <th>35</th>
    <th>36</th>
    <th>37</th>
    <th>38</th>
    <th>39</th>
    <th>40</th>
    <th>41</th>
    <th>42</th>
    <th>43</th>
    <th>44</th>
    <th>45</th>
    <th>46</th>
    <th>47</th>
    <th>48</th>
    <th>49</th>
    <th>50</th>
    <th>51</th>
    <th>52</th>
    <th>53</th>
    <th>54</th>
    <th>55</th>
    <th>56</th>
    <th>57</th>
    <th>58</th>
    <th>59</th>
    <th>60</th>
    <th>61</th>
    <th>62</th>
    <th>63</th>
    <th>64</th>
    <th>65</th>
    <th>66</th>
    <th>67</th>
    <th>68</th>
    <th>69</th>
    <th>70</th>
    <th>71</th>
    <th>72</th>
    <th>73</th>
    <th>74</th>
    <th>75</th>
    <th>76</th>
    <th>77</th>
    <th>78</th>
    <th>79</th>
    <th>80</th>
    <th>81</th>
    <th>82</th>
    <th>83</th>
    <th>84</th>
    <th>85</th>
    <th>86</th>
    <th>87</th>
    <th>88</th>
    <th>89</th>
    <th>90</th>
    <th>91</th>
    <th>92</th>
    <th>93</th>
    <th>94</th>
    <th>95</th>
    <th>96</th>
    <th>97</th>
    <th>98</th>
    <th>99</th>
    <th>100</th>
    <th>101</th>
    <th>102</th>
    <th>103</th>
    <th>104</th>
    <th>105</th>
    <th>106</th>
    <th>107</th>
    <th>108</th>
    <th>109</th>
    <th>110</th>
    <th>111</th>
    <th>112</th>
    <th>113</th>
    <th>114</th>
    <th>115</th>
    <th>116</th>
    <th>117</th>
    <th>118</th>
    <th>119</th>
    <th>120</th>
    <th>121</th>
    <th>122</th>
    <th>123</th>
    <th>124</th>
    <th>125</th>
    <th>126</th>
    <th>127</th>
    <th>128</th>
    <th>129</th>
    <th>130</th>
    <th>131</th>
    <th>132</th>
    <th>133</th>
    <th>134</th>
    <th>135</th>
    <th>136</th>
    <th>137</th>
    <th>138</th>
    <th>139</th>
    <th>140</th>
    <th>141</th>
    <th>142</th>
    <th>143</th>
    <th>144</th>
    <th>145</th>
    <th>146</th>
    <th>147</th>
    <th>148</th>
    <th>149</th>
    <th>150</th>
    <th>151</th>
    <th>152</th>
    <th>153</th>
    <th>154</th>
    <th>155</th>
    <th>156</th>
    <th>157</th>
    <th>158</th>
    <th>159</th>
    <th>160</th>
    <th>161</th>
    <th>162</th>
    <th>163</th>
    <th>164</th>
    <th>165</th>
    <th>166</th>
    <th>167</th>
    <th>168</th>
    <th>169</th>
    <th>170</th>
    <th>171</th>
    <th>172</th>
    <th>173</th>
    <th>174</th>
    <th>175</th>
    <th>176</th>
    <th>177</th>
    <th>178</th>
    <th>179</th>
    <th>180</th>
    <th>181</th>
    <th>182</th>
    <th>183</th>
    <th>184</th>
    <th>185</th>
    <th>186</th>
    <th>187</th>
    <th>188</th>
    <th>189</th>
    <th>190</th>
    <th>191</th>
    <th>192</th>
    <th>193</th>
    <th>194</th>
    <th>195</th>
    <th>196</th>
    <th>197</th>
    <th>198</th>
    <th>199</th>
    <th>200</th>
    <th>201</th>
    <th>202</th>
    <th>203</th>
    <th>204</th>
    <th>205</th>
    <th>206</th>
    <th>207</th>
    <th>208</th>
    <th>209</th>
    <th>210</th>
    <th>211</th>
    <th>212</th>
    <th>213</th>
    <th>214</th>
    <th>215</th>
    <th>216</th>
    <th>217</th>
    <th>218</th>
    <th>219</th>
    <th>220</th>
    <th>221</th>
    <th>222</th>
    <th>223</th>
    <th>224</th>
    <th>225</th>
    <th>226</th>
    <th>227</th>
    <th>228</th>
    <th>229</th>
    <th>230</th>
    <th>231</th>
    <th>232</th>
    <th>233</th>
    <th>234</th>
    <th>235</th>
    <th>236</th>
    <th>237</th>
    <th>238</th>
    <th>239</th>
    <th>240</th>
    <th>241</th>
    <th>242</th>
    <th>243</th>
    <th>244</th>
    <th>245</th>
    <th>246</th>
    <th>247</th>
    <th>248</th>
    <th>249</th>
    <th>250</th>
    <th>251</th>
    <th>252</th>
    <th>253</th>
    <th>254</th>
    <th>255</th>
    <th>256</th>
    <th>257</th>
    <th>258</th>
    <th>259</th>
    <th>260</th>
    <th>261</th>
    <th>262</th>
    <th>263</th>
    <th>264</th>
    <th>265</th>
    <th>266</th>
    <th>267</th>
    <th>268</th>
    <th>269</th>
    <th>270</th>
    <th>271</th>
    <th>272</th>
    <th>273</th>
    <th>274</th>
    <th>275</th>
    <th>276</th>
    <th>277</th>
    <th>278</th>
    <th>279</th>
    <th>280</th>
    <th>281</th>
    <th>282</th>
    <th>283</th>
    <th>284</th>
    <th>285</th>
    <th>286</th>
    <th>287</th>
    <th>288</th>
    <th>289</th>
    <th>290</th>
    <th>291</th>
    <th>292</th>
    <th>293</th>
    <th>294</th>
    <th>295</th>
    <th>296</th>
    <th>297</th>
    <th>298</th>
    <th>299</th>
    <th>300</th>
    <th>301</th>
    <th>302</th>
    <th>303</th>
    <th>304</th>
    <th>305</th>
    <th>306</th>
    <th>307</th>
    <th>308</th>
    <th>309</th>
    <th>310</th>
    <th>311</th>
    <th>312</th>
    <th>313</th>
    <th>314</th>
    <th>315</th>
    <th>316</th>
    <th>317</th>
    <th>318</th>
    <th>319</th>
    <th>320</th>
    <th>321</th>
    <th>322</th>
    <th>323</th>
    <th>324</th>
    <th>325</th>
    <th>326</th>
    <th>327</th>
    <th>328</th>
    <th>329</th>
    <th>330</th>
    <th>331</th>
    <th>332</th>
    <th>333</th>
    <th>334</th>
    <th>335</th>
    <th>336</th>
    <th>337</th>
    <th>338</th>
    <th>339</th>
    <th>340</th>
    <th>341</th>
    <th>342</th>
    <th>343</th>
    <th>344</th>
    <th>345</th>
    <th>346</th>
    <th>347</th>
    <th>348</th>
    <th>349</th>
    <th>350</th>
    <th>351</th>
    <th>352</th>
    <th>353</th>
    <th>354</th>
    <th>355</th>
    <th>356</th>
    <th>357</th>
    <th>358</th>
    <th>359</th>
    <th>360</th>
    <th>361</th>
    <th>362</th>
    <th>363</th>
    <th>364</th>
    <th>365</th>
    <th>366</th>
    <th>367</th>
    <th>368</th>
    <th>369</th>
    <th>370</th>
    <th>371</th>
    <th>372</th>
    <th>373</th>
    <th>374</th>
    <th>375</th>
    <th>376</th>
    <th>377</th>
    <th>378</th>
    <th>379</th>
    <th>380</th>
    <th>381</th>
    <th>382</th>
    <th>383</th>
    <th>384</th>
    <th>385</th>
    <th>386</th>
    <th>387</th>
    <th>388</th>
    <th>389</th>
    <th>390</th>
    <th>391</th>
    <th>392</th>
    <th>393</th>
    <th>394</th>
    <th>395</th>
    <th>396</th>
    <th>397</th>
    <th>398</th>
    <th>399</th>
    <th>400</th>
    <th>401</th>
    <th>402</th>
    <th>403</th>
    <th>404</th>
    <th>405</th>
    <th>406</th>
    <th>407</th>
    <th>408</th>
    <th>409</th>
    <th>410</th>
    <th>411</th>
    <th>412</th>
    <th>413</th>
    <th>414</th>
    <th>415</th>
    <th>416</th>
    <th>417</th>
    <th>418</th>
    <th>419</th>
    <th>420</th>
    <th>421</th>
    <th>422</th>
    <th>423</th>
    <th>424</th>
    <th>425</th>
    <th>426</th>
    <th>427</th>
    <th>428</th>
    <th>429</th>
    <th>430</th>
    <th>431</th>
    <th>432</th>
    <th>433</th>
    <th>434</th>
    <th>435</th>
    <th>436</th>
    <th>437</th>
    <th>438</th>
    <th>439</th>
    <th>440</th>
    <th>441</th>
    <th>442</th>
    <th>443</th>
    <th>444</th>
    <th>445</th>
    <th>446</th>
    <th>447</th>
    <th>448</th>
    <th>449</th>
    <th>450</th>
    <th>451</th>
    <th>452</th>
    <th>453</th>
    <th>454</th>
    <th>455</th>
    <th>456</th>
    <th>457</th>
    <th>458</th>
    <th>459</th>
    <th>460</th>
    <th>461</th>
    <th>462</th>
    <th>463</th>
    <th>464</th>
    <th>465</th>
    <th>466</th>
    <th>467</th>
    <th>468</th>
    <th>469</th>
    <th>470</th>
    <th>471</th>
    <th>472</th>
    <th>473</th>
    <th>474</th>
    <th>475</th>
    <th>476</th>
    <th>477</th>
    <th>478</th>
    <th>479</th>
    <th>480</th>
    <th>481</th>
    <th>482</th>
    <th>483</th>
    <th>484</th>
    <th>485</th>
    <th>486</th>
    <th>487</th>
    <th>488</th>
    <th>489</th>
    <th>490</th>
    <th>491</th>
    <th>492</th>
    <th>493</th>
    <th>494</th>
    <th>495</th>
    <th>496</th>
    <th>497</th>
    <th>498</th>
    <th>499</th>
    <th>500</th>
    <th>501</th>
    <th>502</th>
    <th>503</th>
    <th>504</th>
    <th>505</th>
    <th>506</th>
    <th>507</th>
    <th>508</th>
    <th>509</th>
    <th>510</th>
    <th>511</th>
    <th>512</th>
    <th>513</th>
    <th>514</th>
    <th>515</th>
    <th>516</th>
    <th>517</th>
    <th>518</th>
    <th>519</th>
    <th>520</th>
    <th>521</th>
    <th>522</th>
    <th>523</th>
    <th>524</th>
    <th>525</th>
    <th>526</th>
    <th>527</th>
    <th>528</th>
    <th>529</th>
    <th>530</th>
    <th>531</th>
    <th>532</th>
    <th>533</th>
    <th>534</th>
    <th>535</th>
    <th>536</th>
    <th>537</th>
    <th>538</th>
    <th>539</th>
    <th>540</th>
    <th>541</th>
    <th>542</th>
    <th>543</th>
    <th>544</th>
    <th>545</th>
    <th>546</th>
    <th>547</th>
    <th>548</th>
    <th>549</th>
    <th>550</th>
    <th>551</th>
    <th>552</th>
    <th>553</th>
    <th>554</th>
    <th>555</th>
    <th>556</th>
    <th>557</th>
    <th>558</th>
    <th>559</th>
    <th>560</th>
    <th>561</th>
    <th>562</th>
    <th>563</th>
    <th>564</th>
    <th>565</th>
    <th>566</th>
    <th>567</th>
    <th>568</th>
    <th>569</th>
    <th>570</th>
    <th>571</th>
    <th>572</th>
    <th>573</th>
    <th>574</th>
    <th>575</th>
    <th>576</th>
    <th>577</th>
    <th>578</th>
    <th>579</th>
    <th>580</th>
    <th>581</th>
    <th>582</th>
    <th>583</th>
    <th>584</th>
    <th>585</th>
    <th>586</th>
    <th>587</th>
    <th>588</th>
    <th>589</th>
    <th>590</th>
    <th>591</th>
    <th>592</th>
    <th>593</th>
    <th>594</th>
    <th>595</th>
    <th>596</th>
    <th>597</th>
    <th>598</th>
    <th>599</th>
    <th>600</th>
    <th>601</th>
    <th>602</th>
    <th>603</th>
    <th>604</th>
    <th>605</th>
    <th>606</th>
    <th>607</th>
    <th>608</th>
    <th>609</th>
    <th>610</th>
    <th>611</th>
    <th>612</th>
    <th>613</th>
    <th>614</th>
    <th>615</th>
    <th>616</th>
    <th>617</th>
    <th>618</th>
    <th>619</th>
    <th>620</th>
    <th>621</th>
    <th>622</th>
    <th>623</th>
    <th>624</th>
    <th>625</th>
    <th>626</th>
    <th>627</th>
    <th>628</th>
    <th>629</th>
    <th>630</th>
    <th>631</th>
    <th>632</th>
    <th>633</th>
    <th>634</th>
    <th>635</th>
    <th>636</th>
    <th>637</th>
    <th>638</th>
    <th>639</th>
    <th>640</th>
    <th>641</th>
    <th>642</th>
    <th>643</th>
    <th>644</th>
    <th>645</th>
    <th>646</th>
    <th>647</th>
    <th>648</th>
    <th>649</th>
    <th>650</th>
    <th>651</th>
    <th>652</th>
    <th>653</th>
    <th>654</th>
    <th>655</th>
    <th>656</th>
    <th>657</th>
    <th>658</th>
    <th>659</th>
    <th>660</th>
    <th>661</th>
    <th>662</th>
    <th>663</th>
    <th>664</th>
    <th>665</th>
    <th>666</th>
    <th>667</th>
    <th>668</th>
    <th>669</th>
    <th>670</th>
    <th>671</th>
    <th>672</th>
    <th>673</th>
    <th>674</th>
    <th>675</th>
    <th>676</th>
    <th>677</th>
    <th>678</th>
    <th>679</th>
    <th>680</th>
    <th>681</th>
    <th>682</th>
    <th>683</th>
    <th>684</th>
    <th>685</th>
    <th>686</th>
    <th>687</th>
    <th>688</th>
    <th>689</th>
    <th>690</th>
    <th>691</th>
    <th>692</th>
    <th>693</th>
    <th>694</th>
    <th>695</th>
    <th>696</th>
    <th>697</th>
    <th>698</th>
    <th>699</th>
    <th>700</th>
    <th>701</th>
    <th>702</th>
    <th>703</th>
    <th>704</th>
    <th>705</th>
    <th>706</th>
    <th>707</th>
    <th>708</th>
    <th>709</th>
    <th>710</th>
    <th>711</th>
    <th>712</th>
    <th>713</th>
    <th>714</th>
    <th>715</th>
    <th>716</th>
    <th>717</th>
    <th>718</th>
    <th>719</th>
    <th>720</th>
    <th>721</th>
    <th>722</th>
    <th>723</th>
    <th>724</th>
    <th>725</th>
    <th>726</th>
    <th>727</th>
    <th>728</th>
    <th>729</th>
    <th>730</th>
    <th>731</th>
    <th>732</th>
    <th>733</th>
    <th>734</th>
    <th>735</th>
    <th>736</th>
    <th>737</th>
    <th>738</th>
    <th>739</th>
    <th>740</th>
    <th>741</th>
    <th>742</th>
    <th>743</th>
    <th>744</th>
    <th>745</th>
    <th>746</th>
    <th>747</th>
    <th>748</th>
    <th>749</th>
    <th>750</th>
    <th>751</th>
    <th>752</th>
    <th>753</th>
    <th>754</th>
    <th>755</th>
    <th>756</th>
    <th>757</th>
    <th>758</th>
    <th>759</th>
    <th>760</th>
    <th>761</th>
    <th>762</th>
    <th>763</th>
    <th>764</th>
    <th>765</th>
    <th>766</th>
    <th>767</th>
    <th>768</th>
    <th>769</th>
    <th>770</th>
    <th>771</th>
    <th>772</th>
    <th>773</th>
    <th>774</th>
    <th>775</th>
    <th>776</th>
    <th>777</th>
    <th>778</th>
    <th>779</th>
    <th>780</th>
    <th>781</th>
    <th>782</th>
    <th>783</th>
    <th>784</th>
    <th>785</th>
    <th>786</th>
    <th>787</th>
    <th>788</th>
    <th>789</th>
    <th>790</th>
    <th>791</th>
    <th>792</th>
    <th>793</th>
    <th>794</th>
    <th>795</th>
    <th>796</th>
    <th>797</th>
    <th>798</th>
    <th>799</th>
    <th>800</th>
    <th>801</th>
    <th>802</th>
    <th>803</th>
    <th>804</th>
    <th>805</th>
    <th>806</th>
    <th>807</th>
    <th>808</th>
    <th>809</th>
    <th>810</th>
    <th>811</th>
    <th>812</th>
    <th>813</th>
    <th>814</th>
    <th>815</th>
    <th>816</th>
    <th>817</th>
    <th>818</th>
    <th>819</th>
    <th>820</th>
    <th>821</th>
    <th>822</th>
    <th>823</th>
    <th>824</th>
    <th>825</th>
    <th>826</th>
    <th>827</th>
    <th>828</th>
    <th>829</th>

---

## Page 37

LAVITE WEDGE TO HOLD THERMOCOUPLES AGAINST WALL

0.040 in. CHROMEL-ALUMEL STAINLESS STEEL SHEATH THERMOCOUPLE

1 in. SCH. 40 PIPE

1/4 x 0.035 in. TUBES, WALL TURNED TO 0.010 in.

1/2 x 0.042 in. TUBE

1/6 in. RADIUS

1/6 in. RADIUS

2 7/8 in.

ELECTRODE

TEST SECTION

8 HOLES 5/32 in. DIAM EQUALLY SPACED ON 1 3/16 in. DIAM CIRCLE.

3/8 in. DIAM HOLE

SECTION A-A

Fig. A-1. Mixing chamber weldment.

---

## Page 38

ORNL-DWG 72-11524

CERAMIC FIBER INSULATION SLEEVE

36 GA. C. A. BARE WIRE SPOT WELDED TO THE TEST SECTION

TEST SECTION

Fig. A-2. Scheme for the attachment of a test-section thermocouple.

---

## Page 39

Fig. A-3. Detail of a Salt reservoir.

---

## Page 40

Fig. A-4. Weigh cell calibration curve.

---

## Page 41

Fig. A-5. Wattmeter calibration curve.

---

## Page 42

PERTINENT EXPERIMENTAL EQUIPMENT

<table>
  <tr>
    <th>Equipment</th>
    <th>Capacity or Range</th>
    <th>Accuracy</th>
  </tr>
  <tr>
    <td colspan="3"><b>Load Cells</b></td>
  </tr>
  <tr>
    <td>BLH electronics<br>Type T3P1 and T3P2B</td>
    <td>500 lb (150% overload)<br>3 mv/v input</td>
    <td>±0.02% full scale<br>(see Fig. A-4)</td>
  </tr>
  <tr>
    <td colspan="3"><b>Strip Recorder</b></td>
  </tr>
  <tr>
    <td>Honeywell<br>Model BY153X2VV-(W7)-(IV)A1 (modified)</td>
    <td>L-2 Special</td>
    <td>±0.25% full scale</td>
  </tr>
  <tr>
    <td colspan="3"><b>Current Transformer</b></td>
  </tr>
  <tr>
    <td>Nothelfer windings<br>Labs, Incorporated<br>Model 14388</td>
    <td>25 kva (prim. & sec.)<br>48 v prim.<br>4 x 250 amp sec</td>
    <td>-</td>
  </tr>
  <tr>
    <td colspan="3"><b>Digital Voltmeter</b></td>
  </tr>
  <tr>
    <td>Vidar<br>Model 521</td>
    <td>±10 mv to ±1000 v in<br>6 decade stages</td>
    <td>±0.01% of full scale<br>(least count 1.0 μv)</td>
  </tr>
  <tr>
    <td colspan="3"><b>System Coupler</b></td>
  </tr>
  <tr>
    <td>Vidar<br>Model 650-12</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td colspan="3"><b>Scanner</b></td>
  </tr>
  <tr>
    <td>Cunningham<br>Scannex Control<br>Model 000113G</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td colspan="3"><b>Tape Digital Printer</b></td>
  </tr>
  <tr>
    <td>Franklin Electronics, Inc.</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td colspan="3"><b>Tape Punch Process</b></td>
  </tr>
  <tr>
    <td>Tally Corporation<br>Model 1665<br>Tape Drive Model P150<br>Tape Reader Model 1848</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td colspan="3"><b>Wattmeter</b></td>
  </tr>
  <tr>
    <td>General Electric<br>Type 4701<br>Watt Transducer</td>
    <td>2.5 - 10.0<br>in 2.5 steps</td>
    <td>(see Fig. A-5)</td>
  </tr>
  <tr>
    <td colspan="3"><b>Thermocouple Reference-Junction Compensator</b></td>
  </tr>
  <tr>
    <td>Universal Compensator<br>Model RJ4801-CS</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td colspan="3"><b>Thermocouples</b></td>
  </tr>
  <tr>
    <td>Chromel-Alumel</td>
    <td>-</td>
    <td>±0.75%</td>
  </tr>
</table>

---

## Page 43

APPENDIX B

EXPERIMENTAL DATA

---

## Page 44

<table>
  <tr>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
    <th>7</th>
    <th>8</th>
    <th>9</th>
    <th>10</th>
    <th>11</th>
    <th>12</th>
    <th>13</th>
    <th>14</th>
    <th>15</th>
    <th>16</th>
    <th>17</th>
    <th>18</th>
    <th>19</th>
    <th>20</th>
    <th>21</th>
    <th>22</th>
    <th>23</th>
    <th>24</th>
    <th>25</th>
    <th>26</th>
    <th>27</th>
    <th>28</th>
    <th>29</th>
    <th>30</th>
    <th>31</th>
  </tr>
  <tr>
    <td>1</td>
    <td>2</td>
    <td>3</td>
    <td>4</td>
    <td>5</td>
    <td>6</td>
    <td>7</td>
    <td>8</td>
    <td>9</td>
    <td>10</td>
    <td>11</td>
    <td>12</td>
    <td>13</td>
    <td>14</td>
    <td>15</td>
    <td>16</td>
    <td>17</td>
    <td>18</td>
    <td>19</td>
    <td>20</td>
    <td>21</td>
    <td>22</td>
    <td>23</td>
    <td>24</td>
    <td>25</td>
    <td>26</td>
    <td>27</td>
    <td>28</td>
    <td>29</td>
    <td>30</td>
    <td>31</td>
  </tr>
</table>

---

## Page 45

Table B-1. Experimental Data for Heat-Transfer Studies Using the Salt LiF-BeF₂-ThF₄-UF₄; 67.5-20.0-12.0-0.5 mole %

<table>
  <tr>
    <th>Run No.</th>
    <th>T<sub>in</sub> (°F)</th>
    <th>T<sub>out</sub> (°F)</th>
    <th>δT (°F)</th>
    <th>w (lb/hr)</th>
    <th>q/A (Btu/hr·ft<sup>2</sup> x 10<sup>-5</sup>)</th>
    <th>Heat Balance<sup>a</sup></th>
    <th>h (Btu/hr·ft<sup>2</sup>·°F)</th>
    <th>Re</th>
    <th>Pr</th>
    <th>Nu</th>
    <th>N<sub>St</sub></th>
  </tr>
  <tr><td>107</td><td>1388.3</td><td>1436.0</td><td>47.7</td><td>2532.0</td><td>4.07</td><td>1.05</td><td>4882</td><td>15,993</td><td>6.3</td><td>106.1</td><td>56.000</td></tr>
  <tr><td>115</td><td>1362.7</td><td>1415.8</td><td>53.1</td><td>1387.2</td><td>2.48</td><td>1.12</td><td>2831</td><td>8,345</td><td>6.6</td><td>61.5</td><td>31.902</td></tr>
  <tr><td>117</td><td>1383.7</td><td>1438.4</td><td>54.7</td><td>1807.2</td><td>3.33</td><td>1.01</td><td>3617</td><td>11,419</td><td>6.3</td><td>78.6</td><td>41.497</td></tr>
  <tr><td>119</td><td>1379.1</td><td>1436.6</td><td>57.5</td><td>1185.0</td><td>2.30</td><td>1.05</td><td>2302</td><td>7,495</td><td>6.3</td><td>50.0</td><td>26.270</td></tr>
  <tr><td>121</td><td>1418.0</td><td>1474.4</td><td>56.4</td><td>2191.2</td><td>4.16</td><td>1.04</td><td>4590</td><td>14,917</td><td>5.8</td><td>99.8</td><td>54.082</td></tr>
  <tr><td>122</td><td>1456.2</td><td>1507.9</td><td>51.7</td><td>2968.2</td><td>5.17</td><td>1.04</td><td>6192</td><td>21,617</td><td>5.5</td><td>134.6</td><td>74.415</td></tr>
  <tr><td>123</td><td>1488.2</td><td>1537.8</td><td>49.6</td><td>3206.4</td><td>5.36</td><td>1.00</td><td>6462</td><td>25,119</td><td>5.1</td><td>140.4</td><td>79.762</td></tr>
  <tr><td>127</td><td>1097.9</td><td>1156.4</td><td>58.5</td><td>1636.8</td><td>3.23</td><td>1.05</td><td>1936</td><td>5,005</td><td>13.1</td><td>42.1</td><td>16.713</td></tr>
  <tr><td>129</td><td>1082.7</td><td>1163.3</td><td>80.6</td><td>250.8</td><td>0.68</td><td>1.01</td><td>396</td><td>738</td><td>13.5</td><td>8.6</td><td>3.359</td></tr>
  <tr><td>130</td><td>1081.5</td><td>1177.1</td><td>95.6</td><td>279.6</td><td>0.90</td><td>1.00</td><td>427</td><td>839</td><td>13.3</td><td>9.2</td><td>3.563</td></tr>
  <tr><td>131</td><td>1089.8</td><td>1159.9</td><td>70.1</td><td>227.4</td><td>0.54</td><td>1.02</td><td>407</td><td>673</td><td>13.5</td><td>8.8</td><td>3.488</td></tr>
  <tr><td>132</td><td>1090.6</td><td>1160.2</td><td>69.6</td><td>256.2</td><td>0.60</td><td>0.97</td><td>381</td><td>760</td><td>13.4</td><td>8.3</td><td>3.265</td></tr>
  <tr><td>133</td><td>1029.6</td><td>1118.7</td><td>89.1</td><td>221.4</td><td>0.66</td><td>0.93</td><td>357</td><td>550</td><td>15.9</td><td>7.7</td><td>2.821</td></tr>
  <tr><td>134</td><td>1036.3</td><td>1134.8</td><td>98.5</td><td>155.4</td><td>0.52</td><td>0.93</td><td>358</td><td>405</td><td>15.3</td><td>7.8</td><td>2.944</td></tr>
  <tr><td>143</td><td>1062.8</td><td>1117.7</td><td>54.9</td><td>1785.0</td><td>3.30</td><td>1.04</td><td>1940</td><td>4,940</td><td>14.5</td><td>42.2</td><td>16.148</td></tr>
  <tr><td>144</td><td>1075.4</td><td>1135.7</td><td>60.3</td><td>1900.8</td><td>3.87</td><td>1.04</td><td>2200</td><td>5,523</td><td>13.8</td><td>47.8</td><td>18.563</td></tr>
  <tr><td>145</td><td>1048.2</td><td>1103.4</td><td>55.2</td><td>2007.6</td><td>3.73</td><td>1.04</td><td>2129</td><td>5,304</td><td>15.0</td><td>46.3</td><td>17.159</td></tr>
  <tr><td>146</td><td>1064.0</td><td>1115.9</td><td>51.9</td><td>2199.6</td><td>3.85</td><td>1.04</td><td>2513</td><td>6,026</td><td>14.6</td><td>54.7</td><td>20.984</td></tr>
  <tr><td>147</td><td>1076.9</td><td>1131.0</td><td>54.1</td><td>2307.6</td><td>4.20</td><td>1.04</td><td>2727</td><td>6,573</td><td>14.0</td><td>59.2</td><td>23.072</td></tr>
  <tr><td>148</td><td>1093.5</td><td>1148.3</td><td>54.8</td><td>2506.8</td><td>4.63</td><td>1.03</td><td>3068</td><td>7,583</td><td>13.2</td><td>66.7</td><td>26.549</td></tr>
  <tr><td>149</td><td>1460.4</td><td>1482.9</td><td>22.5</td><td>1166.4</td><td>0.89</td><td>0.94</td><td>2230</td><td>8,393</td><td>5.6</td><td>48.5</td><td>27.007</td></tr>
  <tr><td>150</td><td>1460.6</td><td>1489.5</td><td>28.9</td><td>1700.4</td><td>1.66</td><td>1.03</td><td>3434</td><td>12,260</td><td>5.5</td><td>74.7</td><td>41.743</td></tr>
  <tr><td>151</td><td>1469.4</td><td>1488.4</td><td>19.0</td><td>2093.4</td><td>1.34</td><td>1.01</td><td>3977</td><td>15,282</td><td>5.5</td><td>86.4</td><td>48.472</td></tr>
  <tr><td>152</td><td>1477.0</td><td>1501.8</td><td>24.8</td><td>2458.2</td><td>2.05</td><td>1.00</td><td>4573</td><td>18,300</td><td>5.4</td><td>99.5</td><td>56.022</td></tr>
  <tr><td>153</td><td>1486.7</td><td>1513.4</td><td>26.7</td><td>2784.6</td><td>2.51</td><td>1.09</td><td>5426</td><td>21,235</td><td>5.6</td><td>117.9</td><td>65.520</td></tr>
</table>

---

## Page 46

Table B-1 (Continued)

<table>
  <tr>
    <th>Run No.</th>
    <th>T<sub>in</sub> (°F)</th>
    <th>T<sub>out</sub> (°F)</th>
    <th>δT (°F)</th>
    <th>w (lb/hr)</th>
    <th>q/A (Btu/hr·ft<sup>2</sup> × 10<sup>5</sup>)</th>
    <th>Heat Balance<sup>a</sup></th>
    <th>h (Btu/hr·ft<sup>2</sup>·°F)</th>
    <th>Re</th>
    <th>Pr</th>
    <th>Nu</th>
    <th>N<sub>St</sub></th>
  </tr>
  <tr><td>154</td><td>1496.1</td><td>1523.3</td><td>27.2</td><td>3057.0</td><td>2.80</td><td>1.04</td><td>5740</td><td>23,719</td><td>5.1</td><td>124.8</td><td>71.557</td></tr>
  <tr><td>155</td><td>1466.3</td><td>1484.7</td><td>18.4</td><td>3205.2</td><td>1.99</td><td>1.02</td><td>5551</td><td>23,214</td><td>5.5</td><td>120.7</td><td>67.668</td></tr>
  <tr><td>156</td><td>1475.0</td><td>1488.2</td><td>13.2</td><td>3262.2</td><td>1.45</td><td>0.99</td><td>5229</td><td>23,861</td><td>5.5</td><td>113.7</td><td>63.927</td></tr>
  <tr><td>157</td><td>1479.7</td><td>1502.7</td><td>23.0</td><td>3505.8</td><td>2.72</td><td>1.07</td><td>6627</td><td>26,192</td><td>5.4</td><td>144.1</td><td>81.181</td></tr>
  <tr><td>158</td><td>1466.3</td><td>1483.8</td><td>17.5</td><td>1282.2</td><td>0.76</td><td>0.89</td><td>2236</td><td>9,284</td><td>5.5</td><td>48.6</td><td>27.265</td></tr>
  <tr><td>159</td><td>1466.7</td><td>1492.6</td><td>25.9</td><td>1401.6</td><td>1.22</td><td>0.99</td><td>2708</td><td>10,171</td><td>5.5</td><td>58.9</td><td>32.943</td></tr>
  <tr><td>160</td><td>1471.3</td><td>1492.2</td><td>20.9</td><td>1512.0</td><td>1.06</td><td>0.93</td><td>2741</td><td>11,107</td><td>5.5</td><td>59.6</td><td>33.394</td></tr>
  <tr><td>161</td><td>1472.4</td><td>1494.4</td><td>22.0</td><td>1615.2</td><td>1.20</td><td>0.99</td><td>3033</td><td>11,853</td><td>5.5</td><td>66.0</td><td>36.980</td></tr>
  <tr><td>162</td><td>1463.7</td><td>1522.0</td><td>58.3</td><td>1254.6</td><td>2.46</td><td>1.04</td><td>2675</td><td>9,464</td><td>5.2</td><td>58.2</td><td>32.754</td></tr>
  <tr><td>163</td><td>1470.0</td><td>1527.5</td><td>57.5</td><td>1425.6</td><td>2.76</td><td>1.05</td><td>3071</td><td>10,884</td><td>5.2</td><td>66.7</td><td>37.571</td></tr>
  <tr><td>164</td><td>1480.0</td><td>1535.8</td><td>55.8</td><td>1513.8</td><td>2.85</td><td>1.07</td><td>3334</td><td>11,770</td><td>5.1</td><td>72.5</td><td>41.151</td></tr>
  <tr><td>165</td><td>1486.9</td><td>1539.2</td><td>52.3</td><td>2105.4</td><td>3.71</td><td>1.02</td><td>4385</td><td>16,497</td><td>5.1</td><td>95.3</td><td>54.119</td></tr>
  <tr><td>166</td><td>1501.6</td><td>1546.2</td><td>44.6</td><td>2803.2</td><td>4.21</td><td>1.06</td><td>5852</td><td>22,512</td><td>5.0</td><td>127.2</td><td>72.942</td></tr>
  <tr><td>167</td><td>1513.9</td><td>1561.7</td><td>47.8</td><td>3471.0</td><td>5.60</td><td>1.02</td><td>6892</td><td>28,499</td><td>4.9</td><td>149.8</td><td>86.348</td></tr>
  <tr><td>170</td><td>1064.6</td><td>1080.1</td><td>15.5</td><td>1797.0</td><td>0.94</td><td>0.97</td><td>1737</td><td>4,524</td><td>15.9</td><td>37.7</td><td>14.620</td></tr>
  <tr><td>171</td><td>1066.3</td><td>1082.2</td><td>15.9</td><td>2346.0</td><td>1.26</td><td>1.01</td><td>2340</td><td>5,938</td><td>15.7</td><td>50.9</td><td>19.818</td></tr>
  <tr><td>172</td><td>1069.8</td><td>1084.0</td><td>14.2</td><td>2722.8</td><td>1.31</td><td>1.05</td><td>2905</td><td>6,939</td><td>15.6</td><td>63.2</td><td>24.811</td></tr>
  <tr><td>173</td><td>1049.0</td><td>1081.2</td><td>32.2</td><td>202.2</td><td>0.22</td><td>0.96</td><td>320</td><td>493</td><td>16.3</td><td>7.0</td><td>2.671</td></tr>
  <tr><td>186</td><td>1061.6</td><td>1076.2</td><td>14.6</td><td>1597.8</td><td>0.79</td><td>0.94</td><td>1445</td><td>3,906</td><td>16.0</td><td>31.4</td><td>12.161</td></tr>
  <tr><td>191</td><td>1062.0</td><td>1078.5</td><td>16.5</td><td>1318.2</td><td>0.74</td><td>0.94</td><td>1041</td><td>3,322</td><td>15.9</td><td>22.6</td><td>8.713</td></tr>
  <tr><td>192</td><td>1064.6</td><td>1080.3</td><td>15.7</td><td>1460.4</td><td>0.77</td><td>0.99</td><td>1337</td><td>3,690</td><td>15.7</td><td>29.0</td><td>11.274</td></tr>
  <tr><td>193</td><td>1235.2</td><td>1262.7</td><td>27.5</td><td>1106.4</td><td>1.03</td><td>1.01</td><td>1591</td><td>4,731</td><td>9.3</td><td>34.6</td><td>16.075</td></tr>
  <tr><td>195</td><td>1247.0</td><td>1270.6</td><td>23.7</td><td>2333.4</td><td>1.86</td><td>1.04</td><td>3560</td><td>10,200</td><td>9.1</td><td>77.4</td><td>36.392</td></tr>
  <tr><td>198</td><td>1255.8</td><td>1296.0</td><td>40.2</td><td>3001.8</td><td>4.07</td><td>1.04</td><td>4645</td><td>13,693</td><td>8.7</td><td>101.0</td><td>47.638</td></tr>
  <tr><td>199</td><td>1273.2</td><td>1294.4</td><td>21.2</td><td>3219.6</td><td>2.30</td><td>1.09</td><td>4752</td><td>14,944</td><td>8.6</td><td>103.3</td><td>49.533</td></tr>
</table>

---

## Page 47

Table B-1 (Continued)

<table>
  <tr>
    <th>Run No.</th>
    <th>T<sub>in</sub> (°F)</th>
    <th>T<sub>out</sub> (°F)</th>
    <th>δT (°F)</th>
    <th>w (lb/hr)</th>
    <th>q/A (Btu/hr·ft<sup>2</sup> × 10<sup>-5</sup>)</th>
    <th>Heat Balance<sup>a</sup></th>
    <th>h (Btu/hr·ft<sup>2</sup>·°F)</th>
    <th>h<sub>Re</sub></th>
    <th>h<sub>Pr</sub></th>
    <th>h<sub>Nu</sub></th>
    <th>h<sub>St</sub></th>
  </tr>
  <tr><td>200</td><td>1279.6</td><td>1303.7</td><td>24.1</td><td>3392.4</td><td>2.76</td><td>1.07</td><td>5050</td><td>16,088.0</td><td>8.4</td><td>109.8</td><td>53.017</td></tr>
  <tr><td>201<sup>c</sup></td><td>1237.8</td><td>1263.8</td><td>26.0</td><td>1351.2</td><td>1.18</td><td>1.07</td><td>2406</td><td>5,892.4</td><td>9.14</td><td>52.3</td><td>24.7</td></tr>
  <tr><td>202<sup>c</sup></td><td>1250.7</td><td>1272.6</td><td>21.9</td><td>1717.8</td><td>1.27</td><td>1.01</td><td>2762</td><td>7,660.9</td><td>8.94</td><td>60.0</td><td>28.6</td></tr>
  <tr><td>203<sup>c</sup></td><td>1252.2</td><td>1276.2</td><td>24.0</td><td>2050.2</td><td>1.66</td><td>1.16</td><td>4029</td><td>9,200.0</td><td>8.89</td><td>87.6</td><td>41.9</td></tr>
  <tr><td>204<sup>c</sup></td><td>1258.4</td><td>1282.4</td><td>24.0</td><td>2299.2</td><td>1.86</td><td>0.99</td><td>3625</td><td>10,435.5</td><td>8.79</td><td>78.8</td><td>37.7</td></tr>
  <tr><td>205<sup>c</sup></td><td>1229.9</td><td>1255.0</td><td>25.0</td><td>1395.0</td><td>1.18</td><td>1.01</td><td>2119</td><td>5,910.9</td><td>9.41</td><td>46.1</td><td>21.5</td></tr>
  <tr><td>206<sup>c</sup></td><td>1231.7</td><td>1255.4</td><td>23.7</td><td>1704.0</td><td>1.36</td><td>1.10</td><td>3004</td><td>7,238.9</td><td>9.39</td><td>65.3</td><td>30.7</td></tr>
  <tr><td>207<sup>c</sup></td><td>1243.6</td><td>1268.1</td><td>24.5</td><td>2036.4</td><td>1.68</td><td>0.97</td><td>3122</td><td>8,947.4</td><td>9.08</td><td>67.9</td><td>32.1</td></tr>
  <tr><td>208<sup>c</sup></td><td>1247.2</td><td>1270.6</td><td>23.4</td><td>2338.8</td><td>1.84</td><td>1.12</td><td>4337</td><td>10,359.7</td><td>9.00</td><td>94.2</td><td>44.9</td></tr>
  <tr><td>210</td><td>1132.4</td><td>1156.1</td><td>70.1</td><td>2110</td><td>1.69</td><td>1.01</td><td>2416</td><td>6,512</td><td>12.5</td><td>52.5</td><td>22.15</td></tr>
  <tr><td>211</td><td>1168.4</td><td>1215.4</td><td>150.8</td><td>2105</td><td>3.38</td><td>1.01</td><td>3049</td><td>7,696</td><td>10.8</td><td>66.3</td><td>28.96</td></tr>
  <tr><td>212</td><td>1203.4</td><td>1226.7</td><td>59.9</td><td>2102</td><td>1.69</td><td>1.03</td><td>2823</td><td>8,230</td><td>10.2</td><td>61.4</td><td>27.89</td></tr>
  <tr><td>213</td><td>1138.1</td><td>1168.7</td><td>30.6</td><td>2654</td><td>2.76</td><td>1.04</td><td>3477</td><td>8,566</td><td>12.2</td><td>75.6</td><td>32.07</td></tr>
  <tr><td>214</td><td>1097.9</td><td>1149.6</td><td>51.7</td><td>2807</td><td>4.92</td><td>1.01</td><td>3573</td><td>8,297</td><td>13.3</td><td>77.7</td><td>31.27</td></tr>
  <tr><td>215</td><td>1248.1</td><td>1256.1</td><td>8.0</td><td>2887</td><td>0.79</td><td>0.97</td><td>4335</td><td>12,374</td><td>9.2</td><td>94.2</td><td>44.98</td></tr>
  <tr><td>216</td><td>1258.3</td><td>1276.2</td><td>18.0</td><td>2914</td><td>1.77</td><td>1.03</td><td>4490</td><td>12,957</td><td>8.8</td><td>97.6</td><td>46.89</td></tr>
  <tr><td>217</td><td>1280.6</td><td>1310.6</td><td>30.1</td><td>2791</td><td>2.85</td><td>1.05</td><td>4616</td><td>13,454</td><td>8.2</td><td>100.3</td><td>49.10</td></tr>
  <tr><td>218</td><td>1288.1</td><td>1341.7</td><td>53.6</td><td>2753</td><td>5.03</td><td>1.03</td><td>4915</td><td>14,035</td><td>7.7</td><td>106.9</td><td>52.56</td></tr>
  <tr><td>219</td><td>1293.8</td><td>1383.2</td><td>89.4</td><td>1593</td><td>5.04</td><td>1.03</td><td>2999</td><td>8,620</td><td>7.3</td><td>65.2</td><td>32.12</td></tr>
  <tr><td>220</td><td>1118.5</td><td>1155.7</td><td>136.1</td><td>1140</td><td>1.51</td><td>1.02</td><td>1082</td><td>3,554</td><td>12.8</td><td>23.5</td><td>9.60</td></tr>
</table>

<sup>a</sup> Heat balance = (sensible heat gained by fluid + heat loss)/(electrical heat generation).
<sup>b</sup> \( \overline{N}_{St} = \overline{N}_{Nu} (\overline{N}_{Pr})^{-1/3} (\mu/\mu_s)^{-0.14} \).
<sup>c</sup> Test section oriented vertically.

---

## Page 48

Table B-2. Experimental Data for Heat-Transfer Studies Using the Salt Hitec (KNO3-NaNO2-NaNO3; 44-49-7 mole %)

<table>
  <tr>
    <th>Run No.</th>
    <th>Tin (°F)</th>
    <th>Tout (°F)</th>
    <th>δT (°F)</th>
    <th>w (lb/hr)</th>
    <th>q/A (Btu/hr-ft² x 10⁻⁵)</th>
    <th>Heat Balance<sup>a</sup></th>
    <th>h (Btu/hr-ft²-°F)</th>
    <th>Re</th>
    <th>Pr</th>
    <th>Nu</th>
    <th>St<sup>b</sup></th>
  </tr>
  <tr>
    <td>87</td>
    <td>537.6</td>
    <td>677.3</td>
    <td>139.7</td>
    <td>157.2</td>
    <td>0.85</td>
    <td>0.99</td>
    <td>283.5</td>
    <td>2,314</td>
    <td>9.3</td>
    <td>17.0</td>
    <td>7.34</td>
  </tr>
  <tr>
    <td>88</td>
    <td>540.8</td>
    <td>591.3</td>
    <td>50.5</td>
    <td>1375.2</td>
    <td>2.69</td>
    <td>1.05</td>
    <td>2499.4</td>
    <td>15,450</td>
    <td>11.3</td>
    <td>150.0</td>
    <td>64.3</td>
  </tr>
  <tr>
    <td>89</td>
    <td>567.5</td>
    <td>621.0</td>
    <td>53.4</td>
    <td>2071.8</td>
    <td>4.30</td>
    <td>0.98</td>
    <td>3516.6</td>
    <td>25,640</td>
    <td>10.2</td>
    <td>211.0</td>
    <td>93.1</td>
  </tr>
  <tr>
    <td>96</td>
    <td>574.8</td>
    <td>624.3</td>
    <td>49.5</td>
    <td>2195.4</td>
    <td>4.21</td>
    <td>1.08</td>
    <td>4450.9</td>
    <td>27,578</td>
    <td>10.1</td>
    <td>267.1</td>
    <td>119.7</td>
  </tr>
  <tr>
    <td>97</td>
    <td>601.4</td>
    <td>650.7</td>
    <td>49.3</td>
    <td>1589.4</td>
    <td>3.04</td>
    <td>1.00</td>
    <td>3045.6</td>
    <td>21,716</td>
    <td>9.3</td>
    <td>182.7</td>
    <td>84.2</td>
  </tr>
  <tr>
    <td>98</td>
    <td>608.4</td>
    <td>658.5</td>
    <td>50.1</td>
    <td>1097.4</td>
    <td>2.13</td>
    <td>1.06</td>
    <td>2473.8</td>
    <td>15,349</td>
    <td>9.1</td>
    <td>148.4</td>
    <td>69.3</td>
  </tr>
  <tr>
    <td>99</td>
    <td>618.5</td>
    <td>672.5</td>
    <td>54.0</td>
    <td>630.6</td>
    <td>1.32</td>
    <td>1.03</td>
    <td>1386.4</td>
    <td>9,165</td>
    <td>8.7</td>
    <td>83.2</td>
    <td>39.2</td>
  </tr>
  <tr>
    <td>101</td>
    <td>608.8</td>
    <td>702.4</td>
    <td>93.6</td>
    <td>592.8</td>
    <td>2.15</td>
    <td>1.10</td>
    <td>1332.4</td>
    <td>9,065</td>
    <td>8.3</td>
    <td>79.9</td>
    <td>37.6</td>
  </tr>
  <tr>
    <td>102</td>
    <td>633.1</td>
    <td>657.2</td>
    <td>24.1</td>
    <td>640.2</td>
    <td>0.60</td>
    <td>0.99</td>
    <td>1656.8</td>
    <td>9,142</td>
    <td>8.9</td>
    <td>99.4</td>
    <td>47.7</td>
  </tr>
  <tr>
    <td>103</td>
    <td>618.8</td>
    <td>634.8</td>
    <td>16.1</td>
    <td>1551.6</td>
    <td>0.97</td>
    <td>1.05</td>
    <td>4151.9</td>
    <td>20,848</td>
    <td>9.4</td>
    <td>249.1</td>
    <td>117.6</td>
  </tr>
  <tr>
    <td>104</td>
    <td>582.2</td>
    <td>669.1</td>
    <td>86.9</td>
    <td>1603.8</td>
    <td>5.41</td>
    <td>0.99</td>
    <td>3096.6</td>
    <td>22,357</td>
    <td>9.1</td>
    <td>185.8</td>
    <td>84.1</td>
  </tr>
</table>

<sup>a</sup>Heat balance = (sensible heat gained by fluid + heat loss)/(electrical heat generation).
<sup>b</sup>\( \overline{N}_{St} = \overline{N}_{Nu} (\overline{N}_{Pr})^{-1/3} (\mu/\mu_s)^{-0.14} \).

---

## Page 49

APPENDIX C
COMPUTER PROGRAM

---

## Page 50

(There is no visible text on this page. Only a crescent moon symbol is present in the upper right corner.)

---

## Page 51

COMPILER OPTIONS - NAME = MAIN,OPT=02,LINFCNT=6),SOURCE,LECOIC,NOLIST,DECK,LOAD,MAP,NOEDIT,NOID,NOXPER
C I AM A WILLEN SALT HEAT TRANSFER PROGRAM
1SN 0002      REAL L,MDOT,K1,K2,K3,K4,AINC,MU,NAIVG,ANG,K1NOW
16
1SN 0003      DIMENSION TO(30),XL(3C),T1(30),T8(30),H(30),IN(200),OU(200),D(200)
12
1SN 0004      DIMENSION R(30)
13
1SN 0005      INTEGER RTC,CTC
15
1SN 0006      6 DO 10 I=1,13
30
1SN 0007      1L=I+1
40
1SN 0008      1L=50J
50
1SN 0009      READ 7,(IN(I),DU(I),I=1L,1U)
60
1SN 0010      7 FORMAT(5(I,5F,2,2X))
70
1SN 0011      10 CONTINUE
75
1SN 0012      03 20 I=1,10
76
1SN 0013      11 I=I+1
77
1SN 0014      IF(DU(I).GE.0.01) D(I)=DU(I)
77A1
1SN 0015      20 CONTINUE
77A2
1SN 0016      IF (D(45).LT.900.) GC TO 21
77B
1SN 0017      GJ TO 22
77C
1SN 0018      21 D(46)=D(46)
77D
1SN 0019      22 CONTINUE
77E
1SN 0020      D(30)=1.50
78A
1SN 0021      DU(I)=0(I)
78B
1SN 0022      30 CONTINUE
78C
C TEMP FIT FOLLOWS FOR 150 F REF JUNCTION UP TO 1900 DEGREES F
1SN 0023      03 420 I=1,46
79A
1SN 0024      IF (D(I).LT.1.591) GC TO 400
79B
1SN 0025      IF (D(I).GE.1.999.AND.D(I).LT.5.301) GO TO 401
79C
1SN 0026      IF (D(I).GE.5.01.AND.D(I).LT.10.01) GO TO 402
79D
1SN 0027      IF (D(I).GE.10.01.AND.D(I).LT.13.01) GO TO 403
79E
1SN 0028      IF (D(I).GE.13.01.AND.D(I).LT.17.01) GO TO 404
79F
1SN 0029      IF (D(I).GE.17.01.AND.D(I).LT.22.99) GO TO 405
79G
1SN 0030      IF (D(I).GE.22.99.AND.D(I).LT.28.99) GO TO 406
79H
1SN 0031      IF (D(I).GE.28.99.AND.D(I).LT.35.00) GO TO 407
79I
1SN 0032      IF (D(I).GE.35.00.AND.D(I).LT.39.00) GO TO 408
79J
1SN 0033      IF (D(I).GE.39.00) GC TO 410
79K
1SN 0034      D(I)=1.50*(236.-150./1.999*D(I)-1.)
79L1
1SN 0035      GO TO 420
79M
1SN 0036      4K1 D(I)=232.1+(371.-236.1/(5.01-1.999)*D(I)-1.999)
79N1
1SN 0037      IF (D(I).GE.256.-AND.D(I).LE.290.) D(I)=D(I)-0.6
79N1
1SN 0038      IF (D(I).GE.280..AND.D(I).LE.314.) D(I)=D(I)-0.5
79N2
1SN 0039      GO TO 420
79O
1SN 0040      4K2 D(I)=371.+(592.-371.1/(10.01-5.01)*(C(I)-5.01)
79P
1SN 0041      IF (D(I).GE.532.00) D(I)=D(I)-3.20
79P1
1SN 0042      IF (D(I).LE.425.) C(I)=D(I)-0.20
79P2
1SN 0043      GO TO 420
79Q
1SN 0044      4K3 D(I)=522.+(721.-592.1/(13.01-10.01)*(C(I)-10.01)
79R
1SN 0045      GO TO 420
79S
1SN 0046      4K4 D(I)=721.+(891.-721.1/(17.01-13.01)*(C(I)-13.01)
79T
1SN 0047      GO TO 420
79U
1SN 0048      4K5 D(I)=511.+(1143.-941.1/(22.99-17.01)*(C(I)-17.01)
79V
1SN 0049      GO TO 420
79W
1SN 0050      4K6 D(I)=1143.+(1444.-1143.1/(30.00-22.99)*(C(I)-23.00)-C.10
79X
1SN 0051      IF (D(I).GE.1396.) D(I)=C(I)+3
79X1
1SN 0052      IF (D(I).LE.1234.) D(I)=D(I)+30
79X2
1SN 0053      GO TO 420
79Y
1SN 0054      4K7 D(I)=444.+(1576.-1444.1/(33.00-29.99)*(C(I)-29.99)
79Z
1SN 0055      IF (D(I).LE.1528.) D(I)=D(I)-0.5
79Z1

---

## Page 52

ISN 0078    GO TO 420
ISN 0079    408   DI(11)=1.0+(1710.-1576.)/(36.00-33.00)*(DI(1)-33.00)
ISN 0080    IF (DI(1))GE.1635..AND.(DI(1))LE.1670.) DI(1)=DI(1)*0.4
ISN 0082    GO TO 420
ISN 0083    409   DI(1)=1710.+(1848.-1710.)/(139.00-36.00)*(DI(1)-36.00)+10
ISN 0084    GO TO 420
ISN 0085    410   DI(1)=1648.+(1941.-1848.)/(41.00-39.00)*(DI(1)-39.00)-10
ISN 0086    IF (DI(1))GE.1892.) DI(1)=DI(1)*0.5
ISN 0088    420 CONTINUE
ISN 0089    PRINT 23
ISN 0090    23   FORMAT(1H1)
ISN 0091    DO 25 I=1,20
ISN 0092    J=D(50)*I+2
ISN 0093    PRINT 24,J
ISN 0094    24   FORMAT(1H0,'*NEXT IS RUN ',I4)
ISN 0095    CONTINUE
ISN 0096    DI(41)=DU(41)
ISN 0097    DI(42)=DU(42)
ISN 0098    FTC=DU(41)*0.2
ISN 0099    CTC=DU(42)*0.2
ISN 0100    UMAVG=UMAVG(1,24.,750,23.,7501)
ISN 0101    CALL TKRD(46,UMAVG)
ISN 0102    PRINT 51
ISN 0103    51   FORMAT (1H1,4X,9HSUBSCRIPT,6X,6HJ CAT4,9X,6HC DATA)
ISN 0104    00_58_I=1,50
ISN 0105    PRINT 52,I,DU(1),E(1)
ISN 0106    52   FORMAT(1X,13,8X,F8.2,8X,F8.2)
ISN 0107    CONTINUE
C CONSTANTS FOLLOW.  THE THERMAL K'S ARE TEMP DEPENDENT
ISN 0108    R1=180/2.
ISN 0109    D1=0.180/12.
ISN 0110    R2=250/2.
ISN 0111    R3=6.0/2.
ISN 0112    R4=0.05/2.
C K1 IS GIVEN ON CARD 845
ISN 0113    K2=0.06
ISN 0114    K3=9.00
ISN 0115    K4=14.32
ISN 0116    N=2
ISN 0117    L=4.5
ISN 0118    SPHI=0.324
ISN 0119    DAA=0.5
ISN 0120    DXB=0.5
C END OF CONSTANTS
ISN 0121    XL(11)=.750
ISN 0122    DX=1.00
ISN 0123    D3=0.12,2.24
ISN 0124    M=1-1
ISN 0125    XL(11)=XL(M)+DX
ISN 0126    60   CONTINUE
ISN 0127    TAO=(0.277+0.0281)/2.
ISN 0128    TAI=(0.291+0.0311)/2.
ISN 0129    T881=(0.311+0.0321)/2.
ISN 0130    TRR=(0.333+0.0361)/2.
ISN 0131    IF (TAO.GT.TAI) GO TO 61
ISN 0132    TA=TAI
ISN 0133    GJ TO 62
ISN 0134    61   TA=TAO
ISN 0135    61   TA=TAO

---

## Page 53

SN 0136   62 IF(TAB0.GT.TBB1) GO TO 63
SN 0137   63 TAB0=TA0
SN 0138   64 GO TO 64
SN 0139   65 TAB=TR0
SN 0140   66 CONTINUE
SN 0141   67 IF (TA-TBB166.68.68
SN 0142   68 TIN=TA
SN 0143   69 TOUT=TBB
SN 0144   70 CONTINUE
SN 0145   71 GO TO 72 1-1,24
SN 0146   72 CONTINUE
SN 0147   73 GO TO 74
SN 0148   74 GO TO 80
SN 0149   75 TO(1)=C(1)
SN 0150   76 CONTINUE
SN 0151   77 CONTINUE
SN 0152   78 CONTINUE
SN 0153   79 CONTINUE
SN 0154   80 CONTINUE
SN 0155   81 CONTINUE
SN 0156   82 CONTINUE
SN 0157   83 CONTINUE
SN 0158   84 CONTINUE
SN 0159   85 QMH=0.00/.83.60(47)*200.03.612/D(449)
SN 0160   86 MOOT=0.48*600.
SN 0161   87 DT=UNAVG - D(46)
SN 0162   88 QLCAL=(10.2757E-3)*ACT*DT + 0.1100*DT - 0.1724E-1)
SN 0163   89 QEL=QEL/(2.03.14*R2/L144.)
SN 0164   90 QEL=QEL
SN 0165   91 QEL=K4*375917.78./12.*((D(43)-D(25))/DXA+(D(44)-D(26))/DXB)
SN 0166   92 DT=AVG (D1.124,750.23.7501 - D146)
SN 0167   93 QINS=2.*5.14*(L-0.5)/12.*(-DT)/(ALOG(R3/R2)/K2+ALOG(R4/R3)/K3)
SN 0168   94 QEST=QEL + QINS
SN 0169   95 QMHDT=SPH1*(TOUT-TIN)
SN 0170   96 QDPR=QEL /12.*0.3.14*R1*L144.
SN 0171   97 QBAL=(QF-QLCAL)/QMH
SN 0172   98 X1=TC
SN 0173   99 X1=X1-250
SN 0174  100 X2=TC+CTC-1
SN 0175  101 X2=X2-250
SN 0176  102 110 F3RMAT (1H1.09X,1HX,11X,3HX/0.10X,1MH,11X,2MTB,11X,2MTI,11X,2HTO
SN 0177  103 111 F3RMAT (1H1.09X,1HX,11X,3HX/0.10X,1MH,11X,2MTB,11X,2MTI,11X,2HTO
SN 0178  104 112 DO 115 1=1,24
SN 0179  105 X=XL(1)
SN 0180  106 ATT=T(1)-25.
SN 0181  107 KL=KL(ATT)
SN 0182  108 TI(1)=TC(1)-(OF - CLCAL) / (2.*3.14*L/12.*K11*
SN 0183  109 (R2*R2/(R2*R2-R1*R1)*ALOG(R2/R1)-0.500)
SN 0184  110 (R2*R2/(R2*R2-R1*R1)*ALOG(R2/R1)
SN 0185  111 ATT=(TI(1)+T(1))/2.
SN 0186  112 KL=KL(ATT)
SN 0187  113 X=XL(1)
SN 0188  114 IF (XK.GE.0.11 GO TO 112
SN 0189  115 X0D=X/(2.*R1)
SN 0190  116 TB(1)=TIN + QDOP*3.14*2.*R1*X/MOCT/SPH1/144.
SN 0191  117 H(1)=QDOP/(TI(1)-T(1))
SN 0192  118 CALL PRC(IREAD,PRNC,PU,RHO,TB(1),R1,CCND,SPH1,MDGT)

---

## Page 54

ISN 0192        NUNO(I)=H(I)*2.*R1/12./CCND                897
ISN 0193        PRINT 114,A,XD0,H(I),T8(I),T1(I),TO(I),NUNO(I),RENO,PRNO   900
ISN 0194        114 FORMAT (1H0,9F13.4)                   910
ISN 0195        115 COND=H(I)                           920
ISN 0196        HAVG=AVG(H,FTC,CTC,X1,X2)                930
ISN 0197        PRINT 490,HAVG                           935
ISN 0198        490 FORMAT (1H0,'AVG H BTU/HRS0FTDEGF = ','F10.2')   940
ISN 0199        HAVG=AVG(T1,FTC,CTC,X1,X2)                950
ISN 0200        PRINT 481,HAVG                           955
ISN 0201        451 FORMAT (1H0,'AVG INNER WALL TEMP DEGF = ','F10.3') 960
ISN 0202        541 BAVG=AVG(FTC,CTC,X1,X2)              970
ISN 0203        PRINT 482,BAVG                           975
ISN 0204        452 FORMAT (1H0,'AVG BULK TEMP DEGF = ','F10.3')   980
ISN 0205        DAVG=AVG(TO,FTC,CTC,X1,X2)               990
ISN 0206        PRINT 453,DAVG                           995
ISN 0207        453 FORMAT (1H0,'AVG OUTER WALL TEMP DEGF = ','F10.3') 1000
ISN 0208        NUAVG=AVG(NU,FTC,CTC,X1,X2)              1005
ISN 0209        PRINT 454,NUAVG                          1010
ISN 0210        454 FORMAT (1H0,'AVG NUSSELT NO. = ','F10.5')   1015
ISN 0211        CALL PROG(RENO,PRNO,PU,RHO,RAVG,R1,CCAD,SPH1,MDOT) 1017
ISN 0212        VRAT=RHU                                 1018
ISN 0213        BETAO=0.02328/RHD                       1019
ISN 0214        PRINT 90,QWM                           1020A
ISN 0215        90 FORMAT (1H0,'*WATTMETER BTU/HR = ','T35,F10.3') 1020B
ISN 0216        PRINT 91,SL0                            1020C
ISN 0217        91 PRINT1100,'*HEAT TO SALT BTU/HR = ','T35,F10.3') 1020D
ISN 0218        PRINT 92,OLCAL                          1020C
ISN 0219        93 FORMAT (1H0,'*CAL HEAT LOSS RTU/HR = ','T35,F10.3') 1020D
ISN 0220        PRINT 94,OLEST                          1020E
ISN 0221        94 FORMAT (1H0,'*EST HEAT LOSS BTU/HR = ','T35,F10.3') 1020F
ISN 0222        PRINT 95,OL                            1020G
ISN 0223        96 PRINT1100,'*TEST SECTION NO. = ','T35,I10') 1020J
ISN 0224        G=MDOT/(13.*4*R1*R1)*144.                1020J
ISN 0225        PRINT 97,G                              1020J
ISN 0226        97 FORMAT (1H0,'*G LB/MHFT2 = ','T33,E12.5') 1020J
ISN 0227        VEL=MDOT/RHO/(3.14*R1*R1/144./13600.     1020L1
ISN 0228        PRINT 98,VEL                            1020L2
ISN 0229        98 FORMAT (1H0,'*TEST VELOCITY FT/SEC = ','T35,F10.3') 1020L3
ISN 0230        99 FORMAT (1H0,'*BULK SALT DENSITY LB/FT3 = ','T35,F10.2') 1055
ISN 0231        PRINT 100,PU                            1060
ISN 0232        100 FORMAT (1H0,'*BULK SALT VISCOSITY LB/MFT = ','T35,F10.3') 1065
ISN 0233        PRINT 101,CCNO                          1080
ISN 0234        101 FORMAT (1H0,'*BULK SALT CCND BTU/MHFTDEGF = ','T35,F10.3') 1090
ISN 0235        PRINT 472,TIN                            1110
ISN 0236        472 FORMAT (1H0,'*INLET TEMP DEGF = ','T35,F10.3') 1120
ISN 0237        PRINT 473,TOU                            1130
ISN 0238        473 FORMAT (1H0,'*OUTLET TEMP DEGF = ','T35,F10.3') 1140
ISN 0239        TCHG=TOUT-TIN                           1150
ISN 0240        PRINT 474,TCHG                          1160
ISN 0241        474 FORMAT (1H0,'*TOUT - TIN DEGF = ','T35,F10.3') 1170
ISN 0242        PRINT 471,MDOT                          1180
ISN 0243        471 FORMAT (1H0,'*MASS FLOW RATE LB/HR = ','T35,F10.3') 1185
ISN 0244        PRINT 477,RENO                          1190
ISN 0245        477 FORMAT (1H0,'*BULK REYNOLDS NO. = ','T35,F10.2') 1200
ISN 0246        PRINT 478,PRNO                          1210
ISN 0247        478 FORMAT (1H0,'*BULK PRANCL NO. = ','T35,F10.3') 1220
ISN 0248        PRINT 470,CDDP                          1230

---

## Page 55

ISN 0248  470 FORMAT(1HO,'*NET HEAT FLUX PTU/HRSQFT = ',T33,E12.5)
ISN 0249  PRINT 476,QBAL
ISN 0250  476 FORMAT(1HO,'HEAT BALANCE = ',T35,F10.3)
ISN 0251  DEPH=HDOT*SPLH*(TOUT-TIN)/2.8314*R1/144.*(WAVG-BAVG)
ISN 0252  PRINT 477,DEPH
ISN 0253  477 FORMAT(1HO,'BY DEF BTU/HRSQFTDEGF = ',T35,F10.2)
ISN 0254  NNO=DEPH*R2.*R1/12./CCNC
ISN 0255  PRINT 4751,NNO
ISN 0256  4751 FORMAT (1HC,'MUSSELT NO. = ',T35,F10.2)
C FROM HERE ON THE NNO USED WILL BE THE INTEGRATED VALUE
ISN 0257  NNO=WAVG
ISN 0258  GNO=0.01  *3*8ETA*32.2*RHO*02*(WAVG-BAVG)/(MU/3600.)**2
ISN 0259  PRINT 981,GNO
ISN 0260  981 FORMAT(1HO,'GRASHOF NO. = ',T35,F10.4)
ISN 0261  GZN0=3.14/4.*RENO*PRNO*2.*R1/(X2-X1)
ISN 0262  PRINT 4752,GZN0
ISN 0263  4752 FORMAT(1HC,'GRAETZ NO.(F-B) = ',T35,F10.4)
ISN 0264  BTRM=0.075*RENO*PRNO*2.*R1/(X2-X1)+0.75
ISN 0265  PRINT 4753,BTRM
ISN 0266  4753 FORMAT (1HO,'BUOYANCY TERM FOR VERT,LAN = ',T35,F10.4)
ISN 0267  STF=NNO/(PRNO*0.331)/(MU*0.14)
ISN 0268  DBH=COND/(2.*R1/12.*R0.023*(RENO*0.81)*PRNO*0.4)
ISN 0269  PRINT 481,DBH
ISN 0270  481 FORMAT(1HO,'MC ADAMS H BTU/HRSQFTCEGF = ',T35,F10.2)
ISN 0271  STTH=COND/(2.*R1/12.*R0.027*(RENO*0.81)*(PRNO*0.331)/(MU*0.14))
ISN 0272  HTRH=COND/(2.*R1/12.*R0.116*(RENO*0.667 - 125.)*PRNO*0.331)/(MU*0.14)
ISN 0273  IF (TA-TB1) 200,210,210
ISN 0274  200 DLH=COND/(1.75*GZNO + BTRM)*0.33
ISN 0275  210 DLH=COND/(1.75*GZNO + BTRM)*0.33
ISN 0276  GO TO 220
ISN 0277  220 CONTINUE
ISN 0278  210 DLH=COND/(1.75*GZNO + BTRM)*0.33
ISN 0279  220 CONTINUE
ISN 0280  STH=STH/(MU*0.14)
ISN 0281  COLH=0.023*(1.05*0.8/0.14*COND*0.667*SPH1*0.33
ISN 0282  CLM=0.65*COND/(0.16*GZN0*MU)*0.33
ISN 0283  FGNO=GRNO*0.992
ISN 0284  CF=NNO/(PRNO*0.331)/(MU*0.331)
ISN 0285  FILM=(WAVG+BAVG)/2.
C DIM GROUPS AND PROPS THAT FOLLOW ARE NO LONGER AT BULK TEMP
ISN 0286  CF=CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*CF*

---

## Page 56

<table>
  <tr>
    <th>ISN</th>
    <th>482</th>
    <th>FORMAT(1H0,'S-T TURBULENT H BTU/HRSQFTDEGF = ',T35,F10.2)</th>
    <th>1365</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0304</th>
    <th>PRINT 482,HTRW</th>
    <th>1366</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0305</th>
    <th>4821 FORMAT (1H0,'MAUSER TR H BTU/HRSQFTDEGF = ',T35,F10.2)</th>
    <th>1366A</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0306</th>
    <th>PRINT 483,STH</th>
    <th>1367</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0307</th>
    <th>483 FORMAT (1H0,'S-T LAMINAR H BTU/HRSQFTCEGF = ',T35,F10.2)</th>
    <th>1368</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0308</th>
    <th>PRINT 484,DLH</th>
    <th>1369A</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0309</th>
    <th>484 FORMAT(1H0,'MART VERT,LAM H BTU/HRSQFTCEGF = ',T35,F10.2)</th>
    <th>1369B</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0310</th>
    <th>PRINT 4840,CLME</th>
    <th>1369B1</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0311</th>
    <th>4840 FORMAT (1H0,'COL VERT,LAM H BTU/HRSQFTDEGF = ',T35,F10.2)</th>
    <th>1369B2</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0312</th>
    <th>PRINT 4841,CLME</th>
    <th>1369C1</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0313</th>
    <th>4841 FORMAT (1H0,'MC ADAMS FACTCR = ',T35,F10.3)</th>
    <th>1369C2</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0314</th>
    <th>PRINT 4842,CF</th>
    <th>1369C3</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0315</th>
    <th>4852 FORMAT (1H0,'COLBURN FACTOR = ',T35,F10.3)</th>
    <th>1369C4</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0316</th>
    <th>PRINT 4843,CRENO</th>
    <th>1369C5</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0317</th>
    <th>4843 FORMAT (1H0,'COLBURN RENC = ',T35,F10.2)</th>
    <th>1369C6</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0318</th>
    <th>STEST(1H0,0.14)</th>
    <th>1370A</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0319</th>
    <th>PRINT 485,STH</th>
    <th>1370B</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0320</th>
    <th>485 FORMAT (1H0,'S-T FACTOR = ',T35,F10.3)</th>
    <th>1370C</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0321</th>
    <th>ETL=X2-X1</th>
    <th>1372</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0322</th>
    <th>PRINT 486,ETL</th>
    <th>1373</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0323</th>
    <th>486 FORMAT (1H0,'EFF TUBE LENGTH IN = ',T35,F10.3)</th>
    <th>1374</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0324</th>
    <th>VRAT=VRAT/VRAT**0.14</th>
    <th>1375</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0325</th>
    <th>PRINT 487,VRAT</th>
    <th>1376</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0326</th>
    <th>487 FORMAT (1H0,'RATIOS RATIO TO 0.14 = ',T35,F10.4)</th>
    <th>1377</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0327</th>
    <th>DFACT=STF*VRAT</th>
    <th>1378</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0328</th>
    <th>PRINT 488,DFACT</th>
    <th>1379</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0329</th>
    <th>488 FORMAT (1H0,'MART FACTCR = ',T35,F10.3)</th>
    <th>1380</th>
  </tr>
  <tr>
    <th colspan="4">C A LOOK AT A SMOOTH CURVE THRU THE DATA POINTS MAY BE EDUCATIONAL</th>
    <th>1390</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0330</th>
    <th>CALL VLS(1TC,FTC,CTC+2)</th>
    <th>1391</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0331</th>
    <th>G0 TO 6</th>
    <th>1400</th>
  </tr>
  <tr>
    <th>ISN</th>
    <th>0332</th>
    <th>END</th>
    <th>1401</th>
  </tr>
</table>

AOCNS FOR EXTERNAL REFERENCES

---

## Page 57

COMPILER OPTIONS - NAME= MAIN,OPT=02,LINECNT=63,SOURCE=EBCDIC,NOLIST,DECK,LOAD,MAP,NOEDIT,NOID,NOXREF
C THIS FUNCTION COMPUTS 3RD ORDER ORTHOGONAL SINS BY AVERAGING VALUES
C BEGINNING WITH NO. M AT X1 AND ENDING WITH I CONSECUTIVE VALUES AT X2
ISN 0002    FUNCTION AVG(W,Y,I,X1,X2)
ISN 0003    DIMENSION Y(50),X(50),A(4),P(50,4),SP(50,4)
ISN 0004    REAL NP,LS
ISN 0005    A(1)=0
ISN 0006    A(2)=0
ISN 0007    A(3)=0
ISN 0008    A(4)=0
ISN 0009    P(1,1)=1.
ISN 0010    P(1,2)=1.
ISN 0011    P(1,3)=1.
ISN 0012    P(1,4)=1.
ISN 0013    NP=1-1
ISN 0014    DO 490 L=2,Y
ISN 0015    X(L)=L-1
ISN 0016    P(L,1)=1.
ISN 0017    P(L,2)=1.-2.*X(L)/NP
ISN 0018    P(L,3)=1.-6.*X(L)/NP+9.*X(L)*(X(L)-1.)/NP/(NP-1.)
ISN 0019    P(L,4)=1.-12.*X(L)/NP+30.*X(L)*(X(L)-1.)/NP/(NP-1.)
         9    -20.*X(L)*(X(L)-1.)*(X(L)-2.)/NP/(NP-1.)/(NP-2.)
ISN 0020    490 CONTINUE
ISN 0021    SP2(1,1)=NP+1.
ISN 0022    SP2(1,2)=(NP+1.)*(NP+2.)/(3.*NP)
ISN 0023    SP2(1,3)=(NP+1.)*(NP+2.)*(NP+3.)/(3.*NP)/(NP-1.)
ISN 0024    SP2(1,4)=(NP+1.)*(NP+2.)*(NP+3.)*(NP+4.)/(17.*NP)/(NP-1.)/(NP-2.)
ISN 0025    DT 530 CONTINUE
ISN 0026    DO 500 K=1,I
ISN 0027    A(J)=A(J)+Y(K+M-1)*P(K,J)
ISN 0028    500 CONTINUE
ISN 0029    A(J)=A(J)/SP2(I,J)
ISN 0030    550 CONTINUE
ISN 0031    PRINT 560
ISN 0032    600 FORMAT (1H1,10HORIGINAL ,13HLEAST SQUARES,10H PDEV)
ISN 0033    DD 700 =1,I
ISN 0034    LS=A(1)*P(J,1)+A(2)*P(J,2)+A(3)*P(J,3)+A(4)*P(J,4)
ISN 0035    PDEV=(LS-Y(J,M-1))*100./Y(J,M-1)
ISN 0036    PRINT 650,Y(J,M-1),LS,PDEV
ISN 0037    650 FORMAT (F8.2,5X,F8.2,5X,F8.2)
ISN 0038    700 CONTINUE
ISN 0039    X3=X2-X1
ISN 0040    750 AINT=A(1)*Y3 + A(2)*((X3-X3**2/3)/NP) + 
         8    A(3)*((X3-3.*X3**2/3+X3**3/3.)/NP/(NP-1.)*(X3**3/3.-X3**2/2.)
         8    A(4)*((X3-6.*X3**2/3+X3**3/3.)/NP/(NP-1.)*(X3**3/3.-X3**2/2.)
         8    /2.)-20./NP/(NP-1.)/(NP-2.)*(X3**4/4.-X3**3+3*X3*X1)
ISN 0041    AVG=AINT/X3
ISN 0042    RETURN
ISN 0043    END

---

## Page 58

COMPILER OPTIONS - NAME= MAIN,CPT=02,LINECNT=60,SOURCE,EBCDIC,NOLIST,DECK,LOAD,MAP,NOFOIT,NOID,NOXREF
C THIS FUNCTION DETERMINES THERMAL K FOR TACR-8
ISN 0002    FUNCTION TK(TEMPF)
ISN 0003    TEMP=TEMPF-32.1*5./9.
ISN 0004    IF (TEMP<440.110,110,20
ISN 0005    10 TK=0.128*(.155-.1281/200.*TEMP-202.)
ISN 0006    GO TO 80
ISN 0007    20 IF (TEMP<400.130,30,40
ISN 0008    30 TK=0.160*(.176-.1601/60.*TEMP-440.)
ISN 0009    GO TO 80
ISN 0010    40 IF (TEMP<480.150,50,60
ISN 0011    50 TK=0.174*(.193-.1741/100.*TEMP-502.)
ISN 0012    GO TO 80
ISN 0013    60 IF (TEMP<740.170,70,75
ISN 0014    70 TK=0.208*(.230-.2081/60.*TEMP-680.)
ISN 0015    GO TO 80
ISN 0016    75 TK=0.230*(.248-.2301/160.*TEMP-740.)
ISN 0017    80 TK=TK*57.82
ISN 0018    RETURN
ISN 0019    END

---

## Page 59

COMPILER OPTIONS - NAME= MAIN,OPT=02,LINECNT=60,SOURCE=BCOIC,NOLIST,DECK,LOAD,MAP,NOEDIT,NCID,NOXREF
C THIS SUBROUTINE TAKES AN ARRAY Y WHOSE 1ST VALUE IS AT M WITH I TOTAL CONSECUTIVE VALUES AND REPLACES THIS ARRAY WITH AN NTH ORDER FIT
SUBROUTINE YLS(Y,N,Y1,N)
DIMENSION Y(50),X(50),A(4),P(50,4),SP2(50,4)
REAL NP,LS
A(1)=0
A(2)=0
A(3)=0
A(4)=0
P(1,1)=1.
P(1,2)=1.
P(1,3)=1.
P(1,4)=1.
NP=1.
DO 90 L=2,I
K=L-1
P(L,1)=1.
P(L,2)=1.-2.*X(L)/NP
P(L,3)=1.-6.*X(L)/NP+4.*X(L)*(X(L)-1.)/NP/(NP-1.)
P(L,4)=1.-12.*X(L)/NP+30.*X(L)*(X(L)-1.)/NP/(NP-1.)/(NP-2.)
8    -20.*X(L)*(X(L)-1.)*(X(L)-2.)/NP/(NP-1.)/(NP-2.)
490 CONTINUE
SP2(1,1)=NP*1.
SP2(1,2)=(NP*1.)*(NP+2.)/(3.*NP)
SP2(1,3)=(NP*1.)*(NP+2.)*(NP+3.)/(5.*NP)/(NP-1.)
SP2(1,4)=(NP*1.)*(NP+2.)*(NP+3.)*(NP+4.)/(7.*NP)/(NP-1.)/(NP-2.)
DO 590 J=1,N
DO 500 K=1,I
A(J)=A(J)+Y(K+M-1)*P(K,J)
500 CONTINUE
A(J)=A(J)/SP2(I,J)
550 CONTINUE
PRINT 600
600 FORMAT (1H1,10HORIGINAL ,13HLEAST SCUARES,10H PDEV)
DO 700 J=1,I
IF (NLT,3) A(4)=0
IF(NLT,2) A(3)=0
IF(NLT,1) A(2)=0
LS=A(1)+P(J,1)+A(2)*P(J,2)+A(3)*P(J,3)+A(4)*P(J,4)
PDEV=(LS-Y(J+M-1))*100./Y(J+M-1)
PRINT 650,Y(J+M-1),LS,PDEV
650 FORMAT (F8.2,F8.2,F8.2,F8.2)
Y(J+M-1)=LS
700 CONTINUE
RETURN
END

---

## Page 60

COMPILER_OPTIONS = NAME=, MAIN,OPT=02,LINEMIN=60,SIZE=0000K,
SOURCE=EBDCIT,NOEDIT,NOID,NOXREF
C THIS SUBROUTINE USES THERMOPHYSICAL DATA FROM CRNL-TM-2316 AND CRNL-4449
ISN 0002  SUBROUTINE PROPRE(PV,VRH0,TEMPF,R,COND,CP,M)  P20
ISN 0003  T=TEMPF-32.0/1.8
ISN 0004  T=T+273.15
ISN 0005  V=0.07785*EXP(4430.0/T)
ISN 0006  V=2.419*V
ISN 0007  RH0=3.687-16.5E-04*T1
ISN 0008  RH0=RH0*62.428
ISN 0009  COND=0.69
ISN 0010  PV=V/COND  P140
ISN 0011  REA=1/2.14/12.*R/12.1*M  P150
ISN 0012  RETURN  P199
ISN 0013  END.  P200

---

## Page 61

APPENDIX D
CHEMICAL ANALYSES AND PHYSICAL PROPERTIES OF THE SALT

---

## Page 62

.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.

---

## Page 63

Table D.1. Analyses of the Fluoride Salt Mixture (LiF-BeF2-ThF4-UF4; 67.5-20.0-12.0-0.5 mole %) Before, During, and After Heat-Transfer Determinations

<table>
  <tr>
    <th rowspan="2">Impurity</th>
    <th colspan="3">Weight %</th>
  </tr>
  <tr>
    <th>Before</th>
    <th>During<sup>a</sup></th>
    <th>After</th>
  </tr>
  <tr>
    <td>Li</td>
    <td>7.14</td>
    <td>7.27</td>
    <td>6.64</td>
  </tr>
  <tr>
    <td>Be</td>
    <td>2.57</td>
    <td>2.53</td>
    <td>2.46</td>
  </tr>
  <tr>
    <td>Th</td>
    <td>42.1</td>
    <td>41.3</td>
    <td>43.5</td>
  </tr>
  <tr>
    <td>U</td>
    <td>1.87</td>
    <td>1.84</td>
    <td>1.72</td>
  </tr>
  <tr>
    <td>F</td>
    <td>45.4</td>
    <td>46.4</td>
    <td>45.4</td>
  </tr>
  <tr>
    <td>Ni</td>
    <td>20 ppm</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td>Cr</td>
    <td>&lt;25 ppm</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td>Fe</td>
    <td>78 ppm</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td>S</td>
    <td>&lt;10 ppm</td>
    <td>-</td>
    <td>-</td>
  </tr>
  <tr>
    <td>Na</td>
    <td>-</td>
    <td>0.66</td>
    <td>0.55</td>
  </tr>
</table>

<sup>a</sup>Analysis made just prior to removal of the first test section.

---

## Page 64

Table D.2. Thermophysical Property Data for Molten Salt Mixture LiF-BeF₂-ThF₄-UF₄ (67.5-20-12-0.5 Mole %)

<table>
  <tr>
    <th></th>
    <th>Uncertainty</th>
    <th>Ref.</th>
  </tr>
  <tr>
    <td>μ (lb/ft·hr) = 0.187 exp [8000/T(°R)]<sup>a</sup></td>
    <td>±25%</td>
    <td>12</td>
  </tr>
  <tr>
    <td>k (Btu/hr·ft·°F) = 0.69<sup>b</sup></td>
    <td>±12%</td>
    <td>13</td>
  </tr>
  <tr>
    <td>ρ (lb/ft³) = 230.89 - 22.54 × 10⁻³ t (°F)<sup>a</sup></td>
    <td>± 3%</td>
    <td>12</td>
  </tr>
  <tr>
    <td>C<sub>p</sub> (Btu/lb·°F) = 0.324<sup>a</sup></td>
    <td>± 4%</td>
    <td>12</td>
  </tr>
  <tr>
    <td>Liquidus temperature ≈ 895°F<sup>a</sup></td>
    <td>±10°F</td>
    <td>12</td>
  </tr>
</table>

<sup>a</sup>Estimated values for the salt mixture LiF-BeF₂-ThF₄-UF₄ (68-20-11.7-0.3 mole %).
<sup>b</sup>Measured value for the subject salt mixture.

---

## Page 65

INTERNAL DISTRIBUTION

1. L. B. Alexander
2. J. L. Anderson
3. S. E. Beall
4. M. Bender
5. E. S. Bettis
6. E. G. Bohlmann
7. C. J. Borkowski
8. C. E. Boyd
9. R. B. Briggs
10. R. H. Chapman
11. S. J. Claiborne, Jr.
12-21. J. W. Cooke
22. W. B. Cottrell
23-27. B. Cox (K-25)
28. F. L. Culler
29. J. H. DeVan
30. J. R. DiStefano
31. S. J. Ditto
32. A. S. Dworkin
33. W. P. Eatherly
34. D. M. Eissenberg
35. J. R. Engel
36. D. E. Ferguson
37. L. M. Ferris
38. A. P. Fraas
39. J. H. Frye
40. C. H. Gabbard
41. R. B. Gallaher
42. W. R. Gambill
43. R. H. Guymon
44. P. N. Haubenreich
45. R. B. Heimdahl
46-55. H. W. Hoffman
56. W. R. Huntley
57. P. R. Kasten
58. R. J. Kedl
59. J. J. Keyes, Jr.
60. O. H. Klepper
61. A. I. Krakoviak
62. T. S. Kress
63. J. W. Krewson
64. C. G. Lawson
65. M. I. Lundin
66. R. N. Lyon
67. H. G. MacPherson
68. R. E. MacPherson
69. H. E. McCoy
70. H. C. McCurdy
71. D. L. McElroy
72. H. A. McLain
73. L. E. McNeese
74. J. R. McWherter
75. A. S. Meyer
76. A. J. Miller
77. S. L. Milora
78. W. R. Mixon
79. R. L. Moore
80. A. M. Perry
81. J. Pidkowicz
82-83. M. W. Rosenthal
84. W. K. Sartory
85. Dunlap Scott
86. J. H. Shaffer
87. Myrtleen Sheldon
88. J. D. Sheppard
89. M. J. Skinner
90. I. Spiewak
91. D. A. Sunberg
92. R. E. Thoma
93. D. G. Thomas
94. D. B. Trauger
95. J. R. Weir
96. G. D. Whitman
97. R. P. Wichner
98. M. K. Wilkinson
99. A. M. Weinberg
100-102. Central Research
103. Y-12 Document Reference Section
104-105. Laboratory Records
106. Laboratory Records - Record Copy

---

## Page 66

EXTERNAL DISTRIBUTION

107. Branch Chief, Special Technology, RDT, USAEC, Washington, DC 20545
108. Director, Division of Reactor Development and Technology, USAEC, Washington, DC 20545
109-111. Director, Division of Reactor Licensing, USAEC, Washington, DC 20545
112-113. Director, Division of Reactor Standards, USAEC, Washington, DC 20545
114-130. Manager, Technical Information Center, USAEC (For ACRS Members)
131-132. MSBR Program Manager, USAEC, Washington, DC 20545
133. Research and Technical Support Division, USAEC, ORO
134-135. Technical Information Center, USAEC
136. D. F. Cope, RDT Site Office, ORNL
137. A. R. DeGrazia, USAEC, Washington, DC 20545
138-139. Norton Haberman, USAEC, Washington, DC 20545
140. Kermit Laughton, RDT Site Office, ORNL