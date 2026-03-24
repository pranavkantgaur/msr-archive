# ORNL-TM-1856



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
NUCLEAR DIVISION
for the
U.S. ATOMIC ENERGY COMMISSION

ORNL - TM - 1856
COPY NO. - 225
DATE - May 22, 1967

INSTRUMENTATION AND CONTROLS DEVELOPMENT FOR H.C. $3.00; MN .65
MOLTEN-SALT BREEDER REACTORS

J. R. Tallackson, R. L. Moore, S. J. Ditto

ABSTRACT

Instrumentation in use in the MSRE provides a good basis for development of the instrumentation for large molten-salt breeder reactors. The development would involve primarily the testing and improvement of existing instrument components and systems. New or much improved devices are required for measuring flows and pressures of molten salts in the fuel and blanket circulating systems. No problems are foreseen that should delay the design or construction of a breeder reactor experiment.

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

TABLE OF CONTENTS

Abstract ......................................................... 1
Introduction .................................................... 3
Instrumenting the MSRE ................................. 3
Nuclear Instrument Components and Systems ............. 4
Process Instrument Components for Direct
    Application of Molten Salt Loops ..................... 6
        Flow Measurement ..................................... 7
        Salt Inventory ....................................... 9
        Temperature Measurement ............................. 11
        Level Measurement .................................... 14
        Pressure Measurement ................................. 17
        Differential Pressure Measurement ................. 18
Process Instruments to Operate Auxiliary
    Sub-Systems ............................................. 20
Health Physics Radiation Monitoring .................... 20
Steam Plant Instrumentation ............................. 21
Computer Control and Data Logging ...................... 22
Beryllium Monitoring ....................................... 24
Component Test and Evaluation ........................... 25
        General ............................................. 25
        Electrical Control Circuit Components ............. 26
        Helium Flow Elements ............................... 26
        Gas System Control Valve .......................... 26
        Temperature Scanners ............................... 27
        Containment Penetration Seals ..................... 28
        Temperature Alarm Switches ......................... 28
Process Radiation Monitoring ............................ 29
Waste Effluent Monitoring ............................... 30
Estimate of Cost of Development Program ............... 31

---

## Page 4

3

Introduction

Operation of the Molten-Salt Reactor Experiment (MSRE) indicates that inadequate instrumentation should not become a barrier to further development of molten salt reactors. Most of the process instruments are standard industrial instruments. Some of them should be upgraded to provide the greater reliability and performance desired in a nuclear plant. The nuclear instruments are a new generation of solid state instruments. Normal evolution should provide even better equipment for future reactors. Operating experience has confirmed that some process instrument components for direct use in the molten fluoride salt are still developmental. A substantial program is required to convert those components into industrial grade instruments suitable for specification by an architect-engineer. Development of primary sensors for measuring process and nuclear variables in a highly radioactive, high temperature environment is particularly desirable.

The reference design of a molten salt breeder reactor (MSBR) is described in ORNL-3996 (Ref. 1). Criteria for a molten salt breeder experiment (MSBE) and a schedule for designing and building that reactor are presented in TM-1851 (Ref. 2). The instrumentation needed for those reactors has been examined by comparison with the MSRE and with emphasis on problems associated with heating the reactor salt systems in an oven. A program is proposed for development of instrumentation for the MSBE. The proposal does not include a discussion of control rods or other means of reactivity control; this is included in TM-1855, Component Development Program. A goal of this development is to provide instrumentation that requires only the normal improvement to be completely satisfactory for the full scale MSBR.

Instrumenting the MSBE

It is convenient and appropriate to discuss the instrumentation

---

## Page 5

of the MSRE (or any other reactor which is an extrapolation of MSRE-developed know-how) by subdividing the complete instrument system thus:

1. Nuclear instrument components and systems.
2. Process type instrument components for direct application to molten-salt loops.
3. Process type instruments required to operate auxiliaries.
4. Radiation monitoring (Health Physics) instrumentation.
5. Steam plant instrumentation.
6. Computer control and data logging.
7. Beryllium monitoring.
8. Reactivity control.
9. Component test and evaluation (new products, new methods, etc.)
10. Process radiation monitoring.

The following detailed discussion of these categories constitutes a preliminary appraisal of the anticipated development engineering needed to provide an adequately instrumented MSRE.

Nuclear Instrument Components and Systems

The MSRE employs two wide range counting channels and a BF3 channel for startup control and unambiguous power measurement over the entire operating range of the reactor. Two linear current channels, deriving their input signals from compensated ionization chambers, are equipped with range changing devices and are used in conjunction with temperature measurements for automatic control of reactor power. Three linear level safety channels using non-compensated ionization chambers provide high flux scram signals for the safety system.

A majority of the electronic components which make up these nuclear instrument channels are ORNL's recently developed line of solid state, modular components designed specifically for reactor control and safety. The performance of these instrument

---

## Page 6

modules, as individual units, has been uniformly excellent; the performance of the sub-systems or control channels which are formed by assembling and interconnecting the modules has been equally good. These instruments, in their present state of development and measured by today's standards, are satisfactory; however, continuing engineering development is foreseen which will take advantage of the rapid and continuous evolution of instrument and control system technology. The development of new modules and circuits will be required to meet those safety and control requirements peculiar to the MSRE. In addition, it is anticipated that interfacing the modular nuclear instrumentation with non-modular process equipment will require development of special components. The use of a digital computer in the MSRE system will require development of suitable interfacing equipment in the modular line.

All neutron sensors used in the MSRE are in a water-filled penetration whose temperature does not exceed 160°F. While the presently available sensors are quite satisfactory in such an environment, they could not be used without major modification at a considerably higher temperature. Considerable development will be required to provide sensors and sensor positioning equipment capable of reliable operation in the severe temperature environment of the MSRE reactor cell. Special shielding problems appear to be unavoidable because of the presence of large amounts of highly radioactive salts circulating outside the reactor.

Although development of control rods or other means of reactivity control is not a part of the instrument development program, the requirements for nuclear instrumentation will be strongly affected by the design and performance characteristics of the reactivity control device used. To insure that satisfactory overall system performance is obtained with minimum interface equipment, these two programs must be strongly coordinated.

---

## Page 7

Process Instrument Components for Direct Application to Molten-Salt Loops

Reliable, accurate, and reasonably priced sensors to measure flows, pressures, levels, weights and temperatures of molten salt in pipes, tubes, and tanks will be required for the MSBE.

Several developmental instruments have been in use on the MSRE with varying degrees of success. Performance of these instruments has been encouraging; however, in some cases there is need for further development to obtain improvements in performance, reduction in cost, or both. In other cases, satisfactory instrumentation is either not presently available or the type of instrumentation used on the MSRE would not be satisfactory for MSBE service. In particular, the use of the furnace type heating presently planned for MSBE reactor and drain cells would preclude the use of some devices and techniques that were used successfully on the MSRE. Also, the electrical conductivity of the MSBE salts(1) will have a significant effect on the type of primary sensing elements that can be used on the heated salt systems. An order of magnitude decrease in the conductivity could preclude the use of some devices presently in use on the MSRE. Conversely a significant increase in conductivity would result in better performance of existing devices and possibly permit the use of techniques (such as magnetic flowmeter) that could not be used in the MSRE.

It is expected that many of the problems in instrumenting the MSBE reactor systems will be common to those encountered in instrumenting the MSBE chemical processing plant. To avoid duplication of effort, the development of instrumentation for the reactor system will be coordinated with the development of instrumentation for the chemical processing plant. Techniques and instrumentation used for measurement of process variables in MSRE molten salt loops and areas where additional development may be required for the MSBE are discussed in the following paragraphs.

(1) Conductivities of MSBE salts are not presently known.

---

## Page 8

Flow Measurement

The flowrate of molten salt in the MSRE coolant salt system is measured by means of a venturi meter section. The venturi operates at system temperature and the differential pressure developed in the venturi is measured by a high-temperature, NaK-filled differential pressure transmitter. Except for some initial trouble with one of the two NaK-filled D/P transmitters installed, performance of this system has been adequate and this type of system would probably be acceptable for similar service on the MSBE.

Fuel salt flow is not measured in the MSRE because there is no acceptable flowmeter available for this service at this time. The system used for MSRE coolant salt flow measurements was not acceptable for fuel salt flow measurement because of the possibility of release of NaK into the fuel bearing salt with the resultant possibility of uranium precipitation. This consideration might not apply to the MSBE if the volume of NaK is very small in comparison with the volume of salt; however, even if this objection were removed, additional development would be required to use the venturi, NaK-filled D/P transmitter system for measurement of fuel salt flow in either the MSRE or the MSBE. The problems involved are common to those discussed under Differential Pressure Measurement.

If measurement of flow rates of fuel salt in the MSBE is required, a suitable flowmeter must be developed for this service. As mentioned previously, the present technique might be adopted if the possibility of a NaK release into the salt can be tolerated. Ultrasonic techniques offer promise for molten salt measurement. The Dynasonics Corporation is presently marketing an ultrasonic flowmeter which is capable of measuring flows in lines from one to six inches diameter. Since this instrument has piezo-electric transducers mounted on the transmitter body, it is limited to process temperatures below 500°F and is probably not suitable for use in high level nuclear radiation environment. However, a good possibility exists that these limitations can be eliminated by using the force insensitive mount techniques (developed by Aeroprojects Inc., and used in the MSRE fuel storage tank level probe) to permit the heat and radiation sensitive components to be

---

## Page 9

located outside the reactor containment and shielding. The resultant flowmeter would be capable of operating at temperatures in excess of 1300°F and would be compatible with reactor environmental conditions and containment requirements. It would be of all welded construction and would not require electrical or piping penetration of the meter body or of the containment vessel.

Other, less promising devices that should be considered for measurement of molten-salt flow are the turbine and magnetic type flowmeters. Both of these flowmeter types can be constructed for high temperature service and both have been used in liquid metal systems with varying degrees of success; however, neither has been successfully used in molten-salt service.

A turbine type flowmeter was developed for the ANP program and operated satisfactorily at 1600°F for a short period before failure. The major problem in the development of a flowmeter of this type is the high temperature physical properties of the turbine blade and bearing materials. Although the ANP development effort was not successful, it is possible that the use of improved materials now available, together with the lower MSRE temperatures might permit development of a flowmeter for MSRE service.

Magnetic flowmeters have been used extensively at high temperatures (1600°F) in liquid metal system and lower temperatures for measurement of a variety of fluid flows. This type of flowmeter could not be used in the MSRE because of consideration of containment, materials compatibility, and molten-salt conductivity. Containment and material compatibility considerations prevented the use of electrical lead-through penetrations of the meter body such as used in conventional magnetic flowmeter construction and the relatively poor (1 mho/cm) conductivity of the molten-salt prevented measurement of signal voltage at the outside surface of the meter body as is done in liquid metal flowmeters. If the conductivities of MSRE salts were found to be greater than that of the MSRE salt by a factor of 1000 or more, liquid-metal magnetic-flowmeter techniques could be used for measurement of molten-salt flow. Development of satisfactory electrical lead-through penetrations would permit development of magnetic flowmeters

---

## Page 10

for molten-salt service regardless of salt conductivity.

Salt Inventory

Inventory of the amount of molten salt in the MSRE drain and storage tanks is obtained by means of pneumatic weighing systems manufactured by the A. H. Emery Company. These systems use diaphragm type weigh cell and null balance principles and, except for some special piping connections that permit operation under conditions of varying sub-atmospheric environment pressure, are standard commercial items. This type of system is inherently radiation resistant, is not sensitive to the effects of varying ambient pressure, and is relatively insensitive to ambient temperature variations below 150°F. The basic principle of operation and method of installation are such that the sensitivity and span calibration can be checked during reactor operations at a control panel located outside the containment and the biological shield. It has the disadvantage of requiring a number of pneumatic tubing penetrations of the containment which must be guarded by safety block valves. Except for some difficulties with zero drift and with some peripheral equipment, the MSRE systems have performed acceptably. (Performance of similar systems used in the HRE-2 was also acceptable). The zero shifts are thought to be caused by changes in pipe loading rather than drift of the weigh cell system.

Although the accuracy of weighing systems may be limited by the zero shift effects produced by pipe loading, the weigh system approach appears to offer the best possibility for accurate determination of MSRE salt inventory in those applications where environmental conditions and total tank weights are such as to permit its use. Tank inventories could also be determined by measurement of level; however, this approach requires the use of corrections for tank geometry and salt density. Also, as discussed below, additional level system development would be required unless measurements of tank inventory are made under static pressure conditions and unless a continuous gas purge into the tanks can be tolerated.

It is possible that a combination of level and weight measurements will be required to obtain a total salt inventory. Present indications

---

## Page 11

are that the tare and live loads of the main MSBE drain tanks, and the ambient temperatures in the cells in which these tanks are located, will be such as to preclude direct use of the type of system used in MSRE for measurement of salt inventories in these tanks.

The pneumatic weigh cells used in the MSRE are the largest that Emery has produced. Larger cell capacities are possible but a considerable amount of re-design and developmental testing would be required to obtain significant increases in individual cell capacity. Although a number of "brute force" design techniques, such as beam balance (leverage) systems of multiple cells with mechanical averaging, could be used to obtain large weighing capacities, considerations of space and cost may preclude the use of such techniques. Also, the 150°F maximum temperature rating of the pneumatic weigh cells precludes their use in the 1200°F ambient expected in the MSBE drain tank cells.

A number of other weighing devices are commercially available which could be used for weighing of large tanks but all of those considered to date have characteristics which preclude or seriously limit their operation under reactor environmental conditions. One weigh system, offered by a Swedish company (ASEA), has considerable promise.(2) The load cell in this system is essentially a misdesigned transformer utilizing the magnetic anisotropy which occurs in a magnetic material under mechanical stress. Desirable features of the cell include its high load capacity, electrical output, solid state structure, low output impedance, low sensitivity to temperature effects and high output signal. The standard model ASEA load cell is not suitable for extended service in high level radiation or high temperature (1200°F) environments; however, available information indicates that adequate radiation resistance could be obtained by replacement of organic electrical insulation materials with inorganic materials and that the maximum operating temperature might be extended to the point where satisfactory operation could be obtained by air cooling the load cells. However, extensive laboratory and field testing should be performed on radiation-resistant high-temperature equipment before committing the reactor system design to the use of this device.

(2) The ASEA system was seriously considered for the MSRE but a program to evaluate it was abandoned because of the press of time and procurement problems rising from the "Buy America" act.

---

## Page 12

Another promising technique (which would require development) would be the use of a NaK filled (hydraulic) load cell. Oil and mercury filled hydraulic systems having high load capacity and accuracy are commercially available. Substitution of NaK for oil should permit operation of the primary load cell at 1200°F. In this system, weight would be converted to NaK pressure which would be transmitted via a capillary tube to a transducer located in a more hospitable environment. The principle in this case would be similar to that of the NaK-filled pressure and differential pressure cells discussed below.

In some cases it may be possible to ease the requirements on the basic weighing system by a suitable design of the reactor system. One possible, but not particularly promising, approach would be to bring suspension rods through containment (with bellows seals) to weigh cells located above the biological shielding. This approach would permit the use of variety of basic weighing systems but would introduce serious structural, operational, and maintenance problems. Another more promising approach would involve weighing of a side tank rather than the entire tank. This approach would ease the problem of load cell capacity but not the ambient temperature problem. Possible problems with this approach includes removal of afterheat from the side tank and elimination of extraneous loads produced by stresses in piping connecting the side tank to the main tank. In any case, it is anticipated that considerable coordination of design and development will be required to obtain accurate inventory measurements.

Temperature Measurement

The temperature of heated pipes and vessels in the MSRE are measured by means of mineral-insulated, Inconel-sheathed, Chromel-Alumel thermocouples. Results of developmental tests and observation of field performance of this type of thermocouple indicate that an initial (hot junction) measurement accuracy of \( \pm 2^\circ \mathrm{F} \) and a long term drift rate of less than \( 2^\circ \mathrm{F}/\mathrm{year} \) can be obtained at operating temperatures in the range of 0-1300°F if couples are selected and calibrated and if attention is paid to details during design, fabrication, and installation. Errors of \( \pm 8^\circ \mathrm{F} \) under static and protected conditions may result if a

---

## Page 13

standard grade of wire is used and normal installation practices are followed and errors can be even greater if the couples are exposed to moving air or are directly exposed to electrical heaters.

Since the MSBE temperatures will not be significantly greater than those encountered in the MSRE, the materials and basic techniques used for measurement of MSRE temperatures should be adequate for MSBE installations. The use of the furnace concept for heating of reactor and drain cells will, however, introduce problems which will necessitate further development of in-cell lead-wire, disconnects, and containment penetration seals. Also, if accuracies greater than those obtained in the MSRE are needed, additional development will be required. Further development effort could also be profitably applied in the areas of thermocouple attachment, investigation of the feasibility and desirability of using infra-red photography or radiation pyrometry techniques, and the measurement of small differential temperatures at elevated temperatures.

The thermocouple attachment techniques used on the MSRE would probably be satisfactory for most and possibly for all MSBE thermocouple attachments; however, the methods used on the MSRE are time consuming and costly, and small improvements in techniques could yield large dividends where large numbers of couples are required. (Over 1000 thermocouples were installed on the MSRE.)

Multiconductor, glass-insulated, silicone-impregnated, copper-sheathed thermocouple cables are used in the MSRE between the in-cell disconnects and the out-of-cell junction boxes. These cables penetrate the containment and are sealed. This sealing introduced problems because of the effort involved and because of pressure buildup produced by outgassing of the silicone-insulating materials. This type of wiring will not be useable in the MSBE if the furnace concept is used for heating the reactor and drain tank cells. The expected 1200°F ambient in these cells will require the use of inorganic insulated leadwire. Furnace heating of the cells will also require protective sheathing of all in-cell thermocouple wiring and the development of disconnect devices which are compatible with the furnace atmosphere and with remote maintenance requirements. Multiconductor, mineral-insulated, sheathed-

---

## Page 14

thermocouple cable assemblies were considered for in-cell leadwire and containment penetration service at the start of MSRE design, but this approach was abandoned because of high costs and the difficulty of fabricating satisfactory end seals. The cost of this type cable is now reduced and their use should be re-evaluated. The major problem involved in the use of mineral-insulated thermocouple cable for penetration of containments would be the development of satisfactory methods of sealing the ends of the cable. Although the development and fabrication of end seals and techniques for installation of multiconductor cable will be much more difficult than would be the case if thermocouples were brought out through individual penetrations, it is expected that the reduction in the number of penetrations, which would be obtained by using multiconductor cable will more than justify the additional cost. However, other considerations such as maintenance requirements could necessitate the use of individual penetrations. Therefore, both approaches must be considered initially.

The use of infra-red photographic and radiation pyrometry techniques offers the possibility of mapping of temperature contours on large exposed surfaces (such as the MSBE reactor vessel). On-line viewing of temperature distribution might be obtained by viewing a heated system with a closed-circuit television camera equipped with an infra-red filter. A more accurate determination of temperature profile might be obtained by mechanically maneuvering a radiation pyrometer to produce a scan pattern similar to the raster produced on a television screen. Since the feasibility of using these techniques would be strongly dependent on the physical geometry of the system viewed and of the surrounding area, investigation of feasibility and development of equipment and techniques should be performed before the start of design of the system on the facility.

The problem of measurement of small differences in large temperatures has not been satisfactorily solved. The accuracies obtainable by using series-opposed (bucking) thermocouples, and extreme care in design and installation, are barely adequate for MSRE purposes and might be inadequate for the MSBE. There is room for a considerable amount of original work in this field. Several

---

## Page 15

commercially available, high-temperature resistance elements were tested to determine the feasibility of using such elements for precise measurements at high temperatures. Results were, in general, disappointing but the performance of one unit was sufficiently encouraging to lend support to the belief that a suitable resistance element could be developed.

A possibility exists that differential temperatures could be measured by use of ultra-sonic techniques. One company (Aeroprojects, Inc.) is presently investigating the feasibility of the ultrasonic measurement of absolute temperatures. Representatives of that company (3) have expressed the opinion that accurate differential temperature measurements could be made by means of ultrasonic devices.

Level Measurement

Several methods have been successfully used for single point and continuous measurement of molten salt level in the MSRE. All those methods could be used in the MSRE under similar conditions; however, all have limitations which would preclude their use under certain conditions.

Continuous measurements of molten salt level in the MSRE coolant system pump bowls are made by means of "bubbler" type (dip tube) and float type level systems. Continuous measurement of molten salt level in the fuel pump bowl is also made by means of a "bubbler" type system and a future pump installation will include a float level transmitter.

Two-level, single-point measurements of molten salt level in the MSRE fuel and coolant system drain tank are made by means of conductivity type level probes. The information obtained from these probes is used to check the performance and calibration of the tank weighing systems. The probe signals operate lamps (or other binary devices) which indicate whether the level is above or below two pre-selected points.

An ultra-sonic level probe is used for single-point measurement of level in the fuel storage tank. Except that the ultrasonic probe presently installed is a one-level device, the information obtained

(3) Personal communication, Mr. Kartluke and Dr. Boyd to R. L. Moore.

---

## Page 16

from the ultrasonic probe is identical to that obtained from the conductivity type probe and is used for the same purpose.

All of the systems used for measurement of molten-salt level in the MSRE were specially developed for the service and further development or re-design would be required for other applications. The "bubbler" system is basically the simplest and most versatile method of measuring molten salt level under relatively static conditions of level and cover gas pressure. This type of system can be used for narrow or wide ranges and the vessel modifications required to install the system are simple and inexpensive. However, since the "bubbler" system performance is dependent on maintaining a gas purge flow through the dip tube, this system can only be used where the purge can be tolerated. Also, the response characteristics of this type system are dependent on the purge flow rate which, in turn, is dependent on supply pressure, cover gas pressure, and other factors. In general, the low purge rate required for accurate measurement is not compatible with requirements for fast response and fast variations in cover gas pressure, such as can occur in the drain tanks and pump bowl during filling and draining operations, can render the system inoperative unless accompanied by corresponding changes in purge flow rate. The desirability of using presently developed "bubbler" techniques for measurement of levels in systems containing highly radioactive liquids and gases is considerably reduced by the necessity of providing adequate means to detect and prevent the release of activity through the purge line. Development of a system wherein the purge gas would be recycled within primary and secondary containment would greatly extend the usefulness of this type of system.

The float type level system offers the best method of continuous measurement of molten salt levels over narrow ranges. This device is completely contained, has fast response, and requires only electrical penetrations of secondary containment. Present designs are limited to measurement spans less than ten inches. The span can be extended but this type of device is basically more suited to low span than to high span measurements.

---

## Page 17

The conductivity type level probe has performed well in MSRE service. With the possible exception of redesign of the tank penetration to improve containment the present probe design could be easily adapted to installations in MSBE tanks. The MSRE conductivity probe has the disadvantage of having (and requiring) thin walls in the tubes extending into the tank. This type of device is therefore not suitable for use in corrosive environments such as that in the MSRE fuel storage tank.

The output signal obtained from the MSRE conductivity probes was much greater than had been expected. Since the output signal is much greater than required the possibility exists that a more rugged and corrosion resistant single point probe could be developed (by increasing tube wall thickness) and that a continuous type conductivity probe (similar to the "I" or "J" tubes used in liquid metal systems) could be developed. An increase in the electrical conductivity of the salt (over that of the MSRE salt) would result in either better single point probe design or improved prospects of using the conductivity probes for continuous level measurement. Conversely a significant decrease in electrical conductivity could prevent the use of the conductivity probe for either single point or continuous measurement.

Except for some problems with oscillator frequency drift which caused the instrument to become inoperative, the performance of the Aeroprojects ultrasonic level probe has been dependable and accurate. Some additional development will be required in the area of main chassis electronics and packaging before this device can be considered to be a reactor grade instrument; however, the remaining problems with this instrument appear to be amenable to solution by routine re-design and development testing.

The Aeroprojects single-point ultrasonic level probe is considerably more rugged and corrosion resistant than the conductivity type probe and, when the remaining problems are solved, should be the preferred method of single-point level measurement in installations where the technique is applicable.

Aeroprojects has done some work on development of a continuous ultrasonic level probe. Such a level probe would be very useful in

---

## Page 18

molten salt systems (and in aqueous and liquid metal systems) and development of this device should be supported.

An obvious method of level measurement which should be considered for possible use in the MSBE is the direct measurement of level by the differential (head) pressure method. This method was not used in the MSRE because a suitable device for measuring differential pressure was not available. The problems associated with measurement of differential pressures in molten salt systems are discussed below.

With the possible exception of the differential (head) pressure method, all of the methods discussed above are compatible with the concept of furnace heating of reactor and drain tank cells. The float type transmitter is especially attractive since the transformer and other parts of this device not only can but are required to operate at (or near) system temperature. The conductivity and ultrasonic probes might possibly be used in a furnace atmosphere in their present form; however, some additional development work on leadwire, penetrations, and disconnects will probably be desirable.

Pressure Measurement

Pressures in the MSRE molten salt loops are obtained indirectly by measuring the pressures in gas purge or supply lines connected to drain tank and pump bowl gas spaces. The pressures measured in the MSRE are, therefore, those of the cover gas and not of the salt.

The techniques used for measurement of cover gas pressures in the MSRE may or may not be applicable to larger reactors of different design. In any event there is no pressure measuring device available that is suitable in its present form for directly measuring pressures (or differential pressures) of the fuel salt. Also the system used could be strongly effected by the method of heating of lines and vessels. The use of oven type heating would impose the additional restriction (over those encountered in the MSRE) that all components of the pressure transmitters be located outside the heated zone or be capable of operating at the temperatures present in the oven.

Measurement of cover gas pressure in the MSBE would require little additional development if the indirect methods can be used as in the MSRE. However, considerable additional development would be

---

## Page 19

required for measuring salt pressures since part or all of the pressure measuring device would have to be located within containment and biological shielding in close proximity to the pressure tap and would have to be capable of withstanding the environmental effects of temperature, radiation and varying ambient pressure.

The pressure transmitters presently used in the MSRE or equivalent devices constructed in accordance with the same specification should be adequate for measurement of cover gas pressure by the indirect method. NaK-filled pressure transmitters offer the best prospects for direct measurement of cover gas or fluid pressures in molten salt systems. Use of this type of device would require acceptance of the possibility of release of a small quantity of NaK into the system in the event of a rupture of the seal diaphragm. Also, additional development would be required to obtain adequate containment if the transmitting element is located outside of the reactor secondary containment or to reduce the environment effects of temperature, radiation, and varying ambient pressure to acceptable levels if the entire transmitter is located inside reactor secondary containment and biological shielding.

Another, less promising, approach is offered by the possibility of adapting a thermionic diode type of pressure transmitter, which is presently being developed for use in high temperature liquid metal systems, for use in molten salt systems. The progress of this and other developments in liquid metal system instrumentation should be followed to determine whether they can be applied to molten salt systems.

Differential Pressure Measurement

With the possible exception of the measurement of pressure drop across the charcoal beds, all differential pressure measurements made in the MSRE molten salt system were for the purpose of measuring flows of gas or molten salt. No direct differential pressure measurements were made in the liquid portion of the MSRE fuel salt system. The performance of the differential pressure transmitters for measuring gas flow was satisfactory and no additional development is needed in this area. As mentioned above, some difficulties were experienced

---

## Page 20

with one of the two NaK-filled differential pressure cells used for measuring salt flow during initial operations of the MSRE. The performance of the other transmitter originally installed and of the replacement for the defective transmitter has been satisfactory and this type transmitter would probably be acceptable for similar service on the MSBE. While two of the three NaK filled D/P transmitters purchased for the MSRE have performed satisfactorily, the difficulties experienced with the third transmitter and with a spare recently purchased (as well as with procurement on all four) indicate that an alternate source of supply should be developed. A NaK filled transmitter is now being offered by Barton Instrument Corporation but this instrument is not reactor grade and performance has not been tested at ORNL.

The problems associated with making direct measurement of differential pressures in the liquid-filled portion of the MSBE fuel salt are similar to those discussed above for measuring pressure under similar conditions. The main differences in the two problems are that the differential pressure transmitter is not affected by variations in ambient pressure and usually is required to measure much smaller variations in pressure. In applications such as level measurements where relatively small spans might be required the effects of variations of ambient temperature, process temperature and process pressure on the span and zero of the transmitter are of prime importance and could be the deciding factor in determining the suitability of NaK-filled differential-pressure transmitters for a given application. For example, determination of the inventory of MSRE drain tanks by measurement of level using the NaK-filled differential pressure transmitters presently available would not be a suitable substitute for the weigh system now in use. However, if the performance of the transmitters were sufficiently improved by further development, level measurement might be considered an acceptable alternative to weighing.

As in the case of the pressure transmitters, another, but less promising, approach to the problem of direct measurement of differential pressures in molten-salt systems is offered by the thermionic diode type elements presently under development for the liquid metals program.

---

## Page 21

Process Instruments to Operate Auxiliary Sub-Systems

These are the instruments used to measure and control auxiliaries such as process and cooling water, cooling and ventilating air flows, helium purge flows, etc. In most cases, instrumenting these systems is old art and presents no problems of consequence. Exceptions arise when system containment, remote handling, entrainment of foreign matter, intense radiation, extreme temperatures, and very low flow rates enter into the design. A typical example in the MSRE is the off-gas system discussed under Gas-System Control Valves. The experimental pump loops and ETU which will be built and operated in the near future will require instruments. This instrumentation, regardless of how conventional it is, should be designed to meet the criteria and conditions anticipated for the MSBE. The improved and tested instruments should be used on the MSRE and the cost of the improvement regarded as development expense.

Health Physics Radiation Monitoring

The MSRE is equipped with three (3) general types of radiation monitoring equipment. These are:
1. Monitrons to detect sources of gamma radiation.
2. Constant air monitors to detect airborne particulate sources of gamma and beta radiation.
3. Portable beta-gamma monitors.

A total of seven monitrons are used with six of these being interconnected so that if any two monitrons indicate a high radiation level, a building evacuation alarm is produced. Four of the seven constant air monitors are also used in a similar coincidence arrangement. The evacuation alarm originating from this coincidence circuitry is also transmitted to ORNL's Laboratory Emergency Control Center where appropriate emergency actions are initiated without waiting for further instructions from the alarmed site.

Several beta-gamma monitors are used to supplement the coverage of the permanent, fixed location monitors in areas less likely to experience excessive radiation levels. The beta-gamma monitors produce a local alarm signal only and are not connected to the general evacuation alarm system.

---

## Page 22

This equipment and the way it is used represent standard design practices at ORNL. The coincidence and switching circuitry is assembled from modules developed specifically for health-physics monitoring installations. These modules are in general use at ORNL and may be interconnected to produce a wide variety of coincidence arrangements depending on the particular installation.

The components making up the system are, for the most part, commercially available. No unusual criteria are anticipated for the MSBE which cannot be met by using typical and available health-physics instruments; hence, no development work is foreseen.

Steam Plant Instrumentation

It has been pointed out elsewhere in this report that the steam plant which extracts power from the MSBE will be modeled after TVA's Bull Run system. Such a plant exemplifies the prevailing trend to power generation with high temperature, supercritical pressure steam.

Public utilities, TVA, and the instrument manufacturers all have strong incentives to promote and develop the instruments and techniques required to operate supercritical steam systems. ORNL is reasonably confident that, when the time arrives to design the system and to specify the steam power plant instruments, this technology will be approaching "standard practice" type of application engineering. It is fortuitous that TVA's Bull Run plant is virtually contiguous to ORNL and that they must, of necessity, develop a satisfactory plant. We expect to draw heavily on TVA experience augmented by developments elsewhere should they appear worthwhile.

It would be unwise at this time for us to dilute our efforts elsewhere by engaging in development engineering for steam system instrumentation.

The heat exchange interface between the steam plant and the molten salt may provide problems. It is too early to draw firm conclusions but it cannot be assumed that instrument design for this portion of the MSBE will be routine and conventional. Design criteria, loop and mockup tests should disclose any need to test and evaluate critical components.

---

## Page 23

Computer Control and Data Logging

MSRE instrumentation includes a digital data logger and computer which is supplementing the more conventional instruments making up the primary measurement and control system.

The data logger collects and stores information from up to 350 field-mounted instruments of all types. These instruments are scanned at 5-second intervals and selected groups of the numerical readings are automatically printed on log sheets in the appropriate engineering units once every hour, 4 hours, and 8 hours, or at any time, should the operator so request. Out-of-limit alarms are actuated if any one of the 350 data points goes beyond acceptable values in either the high or low direction. If the out-of-limit point or points are critical for good operation, the logger will scan a selected group of 64 data points continuously at a repetition rate of five times per second until the reactor system is again within its proper limits.

The system is programmed to compute a reactivity balance once every hour or upon request of the operator.

Other typical programs now in use are:
1. Heat balance,
2. Cell average temperature,
3. Salt inventory,
4. Average reactor fuel and coolant radiator outlet temperature,
5. Nuclear average temperature,
6. Reactor cell evacuation volume,
7. \( \Delta T \) at fuel inlet and lower head,
8. Fuel pump \( \Delta T \) and minor thermal cycles.

The machine is also programmed as a temperature controller in an experimental creep stress facility (the Surveillance Test Rig) which is installed at the reactor site. This facility simulates and follows reactor temperatures and temperature gradients in the environment surrounding the creep test specimen.

The potential application of a digital computer in the reactor control system of the MSRE will be reviewed in detail. The most important basic questions which will require early study are:

---

## Page 24

1) To what extent should the system be controlled by the computer,
2) What will be the required reliability of the digital system, and
3) The degree and type of back-up control to be used in the event the primary system is rendered inoperative.

Detailed answers to the first question must be deferred until preliminary reactor system design has been completed; however, one basic objective may be stated. Control functions which have been satisfactorily handled by conventional analog control devices will not be converted to computer control unless there is strong economic and technical incentive and clear evidence of technical feasibility. Some pre-specification testing of the newer digital controllers would be advantageous.

The assessment of the required reliability will also depend on what exact control functions are assigned to the computer. It is likely that high reliability will be required and consequently schemes should be investigated which will result in a system with higher reliability than can be obtained with a single computer. An example is a two computer system in which the second machine is normally occupied with logging and computation of a non-vital nature and could be called on a priority basis to serve as a controller when the main computer fails or is down for maintenance.

The basic approach to these questions and the detailed design problems in general will be much better founded within the next few months. By mid-year (FY-68) the HFIR control computer will be installed and the results of the preliminary control experiments will be available. In addition about six months of computer and interface operating experience will have been logged.

Computer control of the testing process, along with computer techniques to analyze the system loops based on the ever present process noise level, are attractive possibilities which should be explored. Such techniques, if successful, would pay off well in terms of improved reliability.

The application of the Bunker-Ramo 340 computer on the MSRE has demonstrated the desirability of providing this type of on-line

---

## Page 25

data acquisition and computation system to assist with the operation and analysis of such large complicated engineering experiments. To aid in further analysis of the benefits of on-line computers, several experiments and demonstrations are planned to gather additional information and verify some theories on the use of this type of computer for process control of reactor system auxiliary devices such as heaters, etc.

The shakedown problems experienced while putting the MSRE computer into operation suggest several areas which should be investigated prior to the application of a similar computer system on the MSRE. These potential trouble areas are all in the analog signal handling part of the system and have to do with 1) noise rejection and filtering of the input signals, 2) analog input signal commutation, and 3) generation of analog output signals. Each of these problems is primarily economic in nature and though the MSRE computer does an adequate job in these three areas, computer system costs on a larger system such as would be required for the MSRE would be very high if more economical ways to do these jobs are not found. For instance, an approximate cost to handle input signals on the MSRE computer is more than $100 per process variable. A conservative estimate of the number of signals to be brought into a computer on the MSRE would be 2000, which emphasizes the need for finding ways to reduce the input signal handling costs.

The study of possible use of multiple small computers instead of one large computer should also be done with the actual application of one of the smallest computers to a mock-up or test stand in the early part of the MSRE program. In this way, it may be possible to avoid over-specifying or under-specifying the MSRE computer. The actual experience of applying such a computer is needed

Beryllium Monitoring

The two beryllium monitors presently in use at the MSRE are intended to detect airborne beryllium from systems not sufficiently radioactive to permit detection by activity monitoring. One is an air sampling system which requires laboratory analysis, while the other is a nearly continuous monitor in the radiator air stack.

---

## Page 26

The air sampler uses a suction pump to draw air through filter papers located at fifteen strategically placed collecting stations. After a suitable interval for sample collection, the filter papers are spectrographically analyzed for beryllium content.

The exhaust air from the radiator stack is monitored and the results recorded almost continuously by an on-line spectrograph. This instrument, at 1-1/2 minute intervals, automatically strikes an arc in a small bypass stream of air pumped from the stack and the light output is examined photoelectrically for the characteristic line produced by beryllium.

Although the filter paper sampler has worked satisfactorily, it is limited in scope in that the information is delayed. The online monitor is a developmental device which has demonstrated a principle but has not provided the required degree of reliability for this type application.

The MSRE will most likely employ non-beryllium-bearing coolant salt; if so, no beryllium monitor will be needed for the reactor system. However, the ETU, the chemical processing plant, and the fuel processing facility will have large amounts of beryllium. Consequently there exists a need for a monitor having better performance than can be obtained from those presently in use. Development work will be continued toward achieving a reliable continuous on-line monitor.

Component Test and Evaluation

General

New devices are continuously appearing on the market, yet there is no general program for testing and evaluating these devices at ORNL. General Electric, Motorola, Taylor and Minneapolis-Honeywell are now offering systems which are in strong competition with the Foxboro ECI system used extensively in the MSRE. We must know more about these systems if we are to evaluate bids properly and assure ourselves that the components and instruments selected are the best choice for the job.

---

## Page 27

Electrical Control Circuit Components

Performance of all reactor systems is strongly dependent on the performance characteristics of all components of electrical control and alarm circuit. Reliability is of particular importance since the large number of control circuit components dictates that the reliability of each individual component be extremely high in order to obtain an acceptable overall system reliability. Poor system reliability will result in frequent shutdowns which in turn will result in low plant availability. To insure that adequate control component performance will be obtained a program of test and evaluation of control components is needed. The scope of this program would include testing and/or evaluation of such components as relays, control switches, wire terminals, connectors, indicator lamps, and annunciators.

Helium Flow Elements

In the MSRE, matrix type flow elements are used for measurement of gas flows and capillary tubes are used for restrictors. The performance of these devices has been very good; however, the procurement or fabrication of the devices required a great deal of engineering labor. A number of laminar flow elements are available commercially for a reasonably wide range of gas flows. These devices should be investigated to determine whether they would be an acceptable substitute for the devices now in use and whether they offer any significant advantages.

Gas-System Control Valves

Helium purge flow and cover-gas pressures in the MSRE are controlled by means of throttling valves. Due to the very low flows and pressure drops involved, the clearances in these valves are extremely small. These small clearances together with a lubricant problem were the apparent causes of trim galling which caused failures of a number of valves in MSRE service. The lubricant problem results from the need for cleanliness and from the lack of any lubricant in the dry helium which flows through the valves. Improvements have been made in valve assembly procedures which have resulted in a reduction

---

## Page 28

in the failure rate, but additional effort should be spent on developing better valves for control of small helium flows.

MSRE operating experience with the off-gas system revealed a possible future need for the suitable means to control very low flows of helium contaminated with solid particulate material and with hydrocarbons, in all phases, originating with the salt pump lubricant. It is a foregone conclusion that conventional valves and flow elements will clog and stick in this service. Unless it is certain that the MSBE will not generate similar flow and pressure control problems, a solution is required. Three lines of attack are suggested: First (and best), eliminate the problem at its source; second, develop valves which will do the job; third, develop other, and probably unorthodox, methods of handling small flows of dirty helium. Development work on these problems will be done in cooperation with the program of development and testing the off-gas system.

Temperature Scanners

A scanning system was developed for use in scanning temperatures on heated pipes and vessels in the MSRE, displaying a profile of the temperature on a cathode ray oscilloscope and producing an alarm if any temperature is outside the pre-set limits. Similar or equivalent systems will undoubtedly be desirable for the MSBE.

The performance of the MSRE system has been very satisfactory. The signals are scanned by a mercury jet commutator switch. Since the commutator switch used in the MSRE is no longer commercially available, another source of supply of switches or an alternative scanning device must be developed if this type system is used on the MSBE. The use of reed relay or transistor switches for this service offers promise and should be investigated. The use of solid state commutators or multiplexers is increasing. It is likely that all the components required to assemble a scanning system will be commercially available in the near future. In developing a suitable scanning system for the MSBE, the test loops and mockups of the reactor system can be used advantageously.

---

## Page 29

As an alternative to the MSRE type scanning system, or an improvement, the feasibility of using a computer data-logger system for scanning temperatures should be investigated. Comparison of the two methods should be based on considerations of cost and operational requirements.

Containment Penetration Seals

Electrical instrument signal penetrations in the MSRE were made by means of mineral-insulated cables; by sheathed, glass-insulated, silicone-impregnated multiconductor cables with soldered hermetic seals inside the cell and with organic seals outside the cell; and by hermetically sealed connectors welded to the containment vessels. Labor costs to install these seals were high and their performance has been marginal. The techniques used on the MSRE could be used on the MSBE if environmental conditions were similar; however, development of new techniques would probably be required if large systems were heated in an oven rather than by heaters attached to the equipment. The amount of effort required to develop satisfactory seals for contained, oven-heated, areas will be strongly dependent on the design of the containment vessel and the oven. Extensive seal development will be required unless the design is such that the oven wall is not the containment wall (i.e. unless seals can be located in a cool area). As a minimum, a different type of seal will be required for thermocouple penetrations since the type of leadwire cable used in the MSRE is not compatible with the oven heating concept. In any event, a program is needed to study and develop better methods of making electrical penetrations into the containment and to evaluate hardware.

Temperature Alarm Switches

A number of alarm, interlock, and control actions in the MSRE are accomplished by means of bi-stable magnetic amplifier-type switch modules that were manufactured by Electra Systems, Inc. A considerable amount of trouble was experienced with these devices during initial operation of the MSRE. Investigations showed that several defects

---

## Page 30

existed in the modules and modifications were made in all modules.

At this time, the performance of the modules is being observed to determine whether all causes of troubles have been eliminated. Regardless of the results of these observations, there is need for significant improvement in the design of sensitive switches of this general type. For example, a sensitive switch providing a null balance type high impedance input with cold junction compensation should be made available. Since Electra Systems does not offer the unit anymore, we should develop other sources of supply. For critical service, a unit constructed using the input stage of a Foxboro EMF/I converter and components of the Foxboro ECI switch would be preferable to the Electra Systems module.

The MSRE has disclosed a general need for improved small signal limit switching devices of this general type. These switches should be capable of being used with input signals in the millivolt and milliamperc region; operate consistently and reliably on small signal changes and be relatively insensitive to changes in line voltage and ambient temperature. For example, on-off limit switching in the MSRE is desirable over a 25°F or less temperature increment at average temperatures of 1200°F. This is only a 2% change and represents a severe challenge to existing methods. As a very minimum, a program to evaluate the state of the art as it is developing is needed.

Process Radiation Monitoring

The radiation level of many flows which enter or leave the MSRE containment are continuously monitored. These are lines carrying helium, off gas, cooling water, etc., and should a monitored line indicate excessive radiation, the usual control system action is to close block valves as required.

A typical arrangement calls for two or more ion chambers in a lead shield around the pipe being monitored. Where system safety is involved this redundancy is carried all the way from the ion chamber through the control system output action. When on-line testing without system perturbation is required, the redundancy is two out of three.

---

## Page 31

The signals from the ion chambers are amplified by vacuum tube electrometers whose outputs are used for alarm and control signals. The foregoing is representative of standard radiation monitoring practice today, but it is not one which is exploiting the relatively recent advances in solid state electronics. It has the merit that it is relatively immune to large overload signals but the disadvantage that frequent calibration and reference point checking is required.

Based on experience at the MSRE, a substantial program to improve process radiation monitoring methods and components is under way. The advent of reliable solid state current sensors has enabled the design of a system using the pulse mode of operation of G-M tubes, thereby eliminating the need for frequent reference level calibration and permitting long, uninterrupted cable runs to a central control area. A prototype has been built and laboratory tested. Complete engineering drawings and specifications are available. This pulse mode equipment appears to be particularly attractive where reliability is the primary consideration but its performance must be verified by field testing. The materials of construction of the probe, however, limit the environmental temperature to approximately 70°C for the sensor.

For critical applications involving high temperatures, high radiation levels, and wide variations in radiation levels, the ion chamber-current mode instruments will still be used. Modernization by conversion from vacuum tube to solid state electrometers and provision for analogue to digital output conversion is required. The need for better ceramic to metal seals and their application to ion chambers has been established. Better vacuum seals, coaxial connectors and radiation resistant high temperature cabling methods are required to provide economical, low maintenance, long lived, process radiation monitoring systems for the future.

Waste Effluent Monitoring

Some high level, intermediate level and low level aqueous wastes will be produced at the MSBE site. Standard practices will be used for

---

## Page 32

handling these wastes. Standard monitoring instrumentation such as that in common use at ORNL should be adequate. Gaseous effluent (off-gas and cell ventilation) will be disposed of through a stack. Standard packages for disposal stacks are available and will be used, but the nature of the installation would seem to make the final development of an additional device necessary.

The present scheme is to pass a sample of stack gas through a paper filter, a charcoal trap and a clean shielded volume in succession. Each of the devices is continuously monitored by a \( \beta-\gamma \) detector and the filter is also continuously monitored for alpha activity. This scheme separates the effluent material into a particulate component, a volatile component (adsorbable on charcoal) and a component which is rare gas. In case of a burst of activity, this system furnishes the first information as to the source and the extent of the incident. A sample taken directly from the stack is next analyzed in a lab for more definite information. The laboratory analysis may take an hour or longer before this information is available, however, and it is highly recommended that the development of a system using a detector at the top of the stack and a multichannel analyzer be completed. This will allow essentially instantaneous analysis of the effluent gas and is a necessary addition to the stack monitoring equipment for this project.

Estimate of Cost of Development Program
An estimate of the cost of the development is shown in Table 1.

---

## Page 33

Table 1. Estimate of Costs for Instrument Development

<table>
  <tr>
    <th rowspan="2"> </th>
    <th colspan="8">FY-1968 1969 1970 1971 1972 1973 1974 1975</th>
  </tr>
  <tr>
    <th colspan="8">(costs in thousands of dollars)</th>
  </tr>
  <tr>
    <td>Containment penetration seals</td>
    <td>20</td>
    <td>25</td>
    <td>20</td>
    <td>10</td>
    <td>5</td>
    <td>2</td>
    <td>2</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Helium control valves</td>
    <td>15</td>
    <td>15</td>
    <td>13</td>
    <td>10</td>
    <td>10</td>
    <td>1</td>
    <td>1</td>
    <td>1</td>
  </tr>
  <tr>
    <td>Test and evaluation of process instruments</td>
    <td>40</td>
    <td>50</td>
    <td>45</td>
    <td>25</td>
    <td>20</td>
    <td>20</td>
    <td>20</td>
    <td>20</td>
  </tr>
  <tr>
    <td>Level instruments</td>
    <td>60</td>
    <td>85</td>
    <td>75</td>
    <td>35</td>
    <td>10</td>
    <td>10</td>
    <td>10</td>
    <td>10</td>
  </tr>
  <tr>
    <td>Pressure and differential pressure instruments</td>
    <td>30</td>
    <td>38</td>
    <td>37</td>
    <td>16</td>
    <td>3</td>
    <td>3</td>
    <td>3</td>
    <td>3</td>
  </tr>
  <tr>
    <td>Ultrasonic flowmeter</td>
    <td>15</td>
    <td>35</td>
    <td>32</td>
    <td>15</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Salt inventory systems</td>
    <td>25</td>
    <td>25</td>
    <td>20</td>
    <td>10</td>
    <td>5</td>
    <td>2</td>
    <td>2</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Temperature measuring instruments</td>
    <td>50</td>
    <td>60</td>
    <td>50</td>
    <td>25</td>
    <td>12</td>
    <td>3</td>
    <td>3</td>
    <td>3</td>
  </tr>
  <tr>
    <td>Temperature scanner</td>
    <td>5</td>
    <td>30</td>
    <td>25</td>
    <td>12</td>
    <td>5</td>
    <td>3</td>
    <td>3</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Nuclear instruments</td>
    <td>35</td>
    <td>35</td>
    <td>30</td>
    <td>20</td>
    <td>20</td>
    <td>20</td>
    <td>20</td>
    <td>20</td>
  </tr>
  <tr>
    <td>Test and evaluation of power plant instruments</td>
    <td>0</td>
    <td>0</td>
    <td>6</td>
    <td>10</td>
    <td>10</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Computer control and data logging systems</td>
    <td>18</td>
    <td>18</td>
    <td>16</td>
    <td>10</td>
    <td>10</td>
    <td>10</td>
    <td>10</td>
    <td>10</td>
  </tr>
  <tr>
    <td>Beryllium monitoring</td>
    <td>10</td>
    <td>10</td>
    <td>8</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Process radiation monitoring</td>
    <td>20</td>
    <td>40</td>
    <td>20</td>
    <td>10</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
    <td>5</td>
  </tr>
  <tr>
    <td>Total</td>
    <td>343</td>
    <td>466</td>
    <td>397</td>
    <td>213</td>
    <td>125</td>
    <td>94</td>
    <td>94</td>
    <td>93</td>
  </tr>
</table>

---

## Page 34

References

1. Paul R. Kasten, E. S. Bettis, R. C. Robertson, Design Studies of 1000-Mw(E) Molten-Salt Breeder Reactors, ORNL-3996 (August 1966).

2. R. B. Briggs, Summary of Objectives and a Program of Development of Molten-Salt Breeder Reactors, TM-1851 (June 1967).

---

## Page 35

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

## Page 36

Internal Distribution

1-50. MSRE Director's Office
    Rm. 325, 9204-1
51. R. K. Adams
52. G. M. Adamson
53. R. G. Affel
54. L. G. Alexander
55. R. F. Apple
56. C. F. Baes
57. J. M. Baker
58. S. J. Ball
59. W. P. Barthold
60. H. F. Bauman
61. S. E. Beall
62. M. Bender
63. E. S. Bettis
64. F. F. Blankenship
65. R. E. Blanco
66. J. O. Blomeke
67. R. Blumberg
68. E. G. Bohlman
69. C. J. Borkowski
70. G. E. Boyd
71. M. A. Bredig
72. R. B. Briggs
73. H. R. Bronstein
74. G. D. Brunton
75. D. A. Canonico
76. S. Cantor
77. W. L. Carter
78. G. I. Cathers
79. J. M. Chandler
80. E. L. Compere
81. W. H. Cook
82-83. D. F. Cope
84. L. T. Corbin
85. J. L. Crowley
86. F. L. Culler
87. J. M. Dale
88. D. G. Davis
89. S. J. Ditto
90. J. R. Engel
91. E. P. Epler
92. D. E. Ferguson
93. L. M. Ferris
94. A. P. Fraas
95. H. A. Friedman
96. J. H. Frye, Jr.
97. C. H. Gabbard
98. R. B. Gallaher
99. A. Giambusso, AEC-Washington
100. H. E. Goeller
101. W. R. Grimes
102. A. G. Grindell
103. R. H. Guymon
104. B. A. Hannaford
105. P. H. Harley
106. D. G. Harman
107. C. S. Harrill
108. P. N. Haubenreich
109. F. A. Heddleson
110. P. G. Herndon
111. J. R. Hightower
112. H. W. Hoffman
113. R. W. Horton
114. T. L. Hudson
115. W. H. Jordan
116. P. R. Kasten
117. R. J. Kedl
118. M. J. Kelly
119. M. T. Kelley
120. C. R. Kennedy
121. T. W. Kerlin
122. H. T. Kerr
123. S. S. Kirslis
124. D. J. Knowles
125. A. I. Krakoviak
126. J. W. Krewson
127. C. E. Lamb
128. J. A. Lane
129. W. L. Larkin, AEC-ORO
130. R. B. Lindauer
131. A. P. Litman
132. M. I. Lundin
133. R. N. Lyon
134. H. G. MacPherson
135. R. E. MacPherson
136. C. D. Martin
137. C. E. Mathews
138. C. L. Matthews
139. R. W. McClung
140. H. E. McCoy
141. H. F. McDuffie
142. C. K. McGlothlan
143. C. J. McHargue
144-158. T. W. McIntosh, AEC-Washington

---

## Page 37

Internal Distribution
(continued)

159. L. E. McNeese
160. A. S. Meyer
161. R. L. Moore
162. J. P. Nichols
163. E. L. Nicholson
164. L. C. Oakes
165. P. Patriarca
166. A. M. Perry
167. H. B. Piper
168. B. E. Prince
169. J. L. Redford
170. M. Richardson
171. R. C. Robertson
172. H. C. Roller
173. H. M. Roth, AEC-ORO
174. H. C. Savage
175. C. E. Schilling
176. Dunlap Scott
177. H. E. Seagren
178. W. F. Schaffer
179. J. H. Shaffer
180-181. M. Shaw, AEC-Washington
182. M. J. Skinner
183. G. M. Slaughter
184. W. L. Smalley, AEC-ORO
185. A. N. Smith
186. F. J. Smith
187. G. P. Smith
188. O. L. Smith
189. P. G. Smith
190. W. F. Spencer
191. I. Spiewak
192. R. C. Steffy
193. H. H. Stone
194. R. F. Sweek, AEC, Washington
195.
196. R. E. Thoma
197. J. S. Watson
198. S. S. Watson
199. C. F. Weaver
200. B. H. Webster
201. A. M. Weinberg
202. J. R. Weir
203. W. J. Werner
204. K. W. West
205. M. E. Whatley
206. J. C. White
207. L. V. Wilson
208. G. Young
209. H. C. Young
210-211. Central Research Lib.
212-213. Document Reference Sect.
214-223. Laboratory Records
224. Laboratory Records - RC

External Distribution

225-239. Division of Technical Information Extension (DTIE)
240. Research and Development Director (ORO)
241-242. Reactor Division (ORO)