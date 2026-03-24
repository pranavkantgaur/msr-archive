# ORNL-TM-3359



---

## Page 1

ORNL-TM-3359

Contract No. W-7405-eng-26

Reactor Division

ROD:  A NUCLEAR AND FUEL-CYCLE ANALYSIS CODE FOR CIRCULATING-FUEL REACTORS

H. F. Bauman
G. W. Cunningham, III
J. L. Lucius
H. T. Kerr
C. W. Craven, Jr.

This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Atomic Energy Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, expressed or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

SEPTEMBER 1971

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee
operated by
UNION CARBIDE CORPORATION
for the
U. S. ATOMIC ENERGY COMMISSION

---

## Page 2

CONTENTS

Page
Foreword ......................................................... v
Abstract ......................................................... vii
Acknowledgments .................................................. ix
Computer Code Abstract ........................................... xi
1. Introduction .................................................. 1.1
2. The History of ROD ........................................... 2.1
3. The Functions of the ROD Program ............................. 3.1
4. Input Description ............................................ 4.1
    Section A. MODRIC ........................................... 4.3
    Section B. ERC ............................................... 4.18
    Section C. Fission Product and Delayed Neutron Data ....... 4.29
    Section D. OPTI ............................................. 4.31
5. Discussion of Input .......................................... 5.1
6. User Information ............................................ 6.1
    Control Cards ................................................ 6.1
    Cross-Section Tape .......................................... 6.2
    ROD Subroutines ............................................ 6.5
7. Theory ...................................................... 7.1
    MODRIC-ERC .................................................. 7.1
    Two-Dimensional Synthesis ................................... 7.6
    OPTI .......................................................... 7.7
    HISTORY ..................................................... 7.16
8. Sample Problem .............................................. 8.1
9. References .................................................. 9.1
Appendix A. The ERC Equations ................................. A.1
Appendix B. Basic MODRIC Equations ............................ B.1
Appendix C. Fission-Product Treatment .......................... C.1
Appendix D. The Processing Study Option ....................... D.1

---

## Page 3

FOREWORD

The evolutionary nature of the ROD program (see Section 2, The History of ROD) has led to certain practical limitations on the information presented in this report. We have described the uses for which the program was intended, the theory and methodology employed, and rather completely the information required for applying the program. We have not attempted a comprehensive description of the programming itself.

---

## Page 4

ABSTRACT

ROD (Reactor Optimum Design) is a computer code for simultaneously optimizing the core design and performing the fuel-cycle analysis for circulating-fuel reactors. It consists of a multigroup diffusion calculation, including multiple thermal groups with neutron upscatter, in one-dimension or in two-dimensional synthesis, combined with an equilibrium fuel-cycle calculation. Cross sections in the CITATION format are required. The equilibrium calculation is a detailed model of the fuel cycle, including the effects of processing and of nuclear transmutation and decay. Fuel-cycle costs and fission-product concentrations are calculated, the fission products by an independent calculation from internally stored two-group cross sections. Special features of ROD are an optimization routine based on the gradient-projection method, a flux-plotting option, and a subprogram for simple time-dependent calculations based on reaction rates from the main program.

Keywords: breeding performance, computer codes, fluid-fueled reactors, fuel-cycle costs, nuclear analysis, optimizations, conceptual design, cores, delayed neutrons, equilibrium, fission products, neutron flux, parametric studies, processing, time dependent.

---

## Page 5

ix

ACKNOWLEDGMENTS

A number of persons, not excluding the authors of this report, have made significant contributions to the development of the ROD code. H. F. Bauman and H. T. Kerr have been the principle users of ROD and have guided its development from the user's standpoint. The theoretical development has been the work of L. G. Alexander, T. W. Kerlin, and C. W. Craven, Jr. The programming was done by J. L. Lucius and G. W. Cunningham. Sections of pre-existing programs which have been incorporated into ROD (see Chapter 2, The History of ROD) were written by J. Replogle, W. T. Kephart, M. J. Bell, and R. S. Carlsmitn.

---

## Page 6

COMPUTER CODE ABSTRACT

1. Name: ROD
2. Computer for Which Code is Designed: The code is designed for computers in the IBM-360 series which have directly addressable storage of 300 thousand words or more.
3. Problems Solved: For nuclear reactors the code solves the eigenvalue problem with or without a critical concentration search for one dimension or for a two-dimensional synthesis, giving flux and fission-density distributions. It performs a fuel-cycle analysis, including costs, for circulating-fuel reactors, either at equilibrium, for continuous processing, or time-dependent (by assuming a separable time-dependence) for batch or continuous processing. The equilibrium problem may be solved for up to three independent fuel or fertile streams. The equilibrium concentrations for the fuel-chain nuclides and up to 200 fission-product nuclides are obtained. The optimum values of selected core-design and fuel-cycle parameters may be obtained, based on the maximization of a selected function related to the reactor performance.
4. Method of Solution: The neutronics calculation is performed by a multigroup, one-dimensional or synthetic two-dimensional diffusion calculation, including multiple thermal groups with neutron upscatter. The equilibrium calculation uses the reaction rates from the diffusion calculation to determine the equilibrium concentrations of the fuel-chain nuclides. The concentrations of the fission products are obtained from a self-contained two-group calculation. An iterative process is continued until the diffusion and equilibrium calculations converge on a common set of nuclide concentrations. The optimization is based on the gradient-projection method. The time-dependent calculation (optional) uses average reaction rates from the main calculation to calculate the concentrations of the principle fuel nuclides as a function of time.
5. Restrictions on Complexity of the Problem: The major limiting values which restrict the complexity of a problem are 15 energy groups,

---

## Page 7

including four thermal groups, 30 nuclides per region, 10 regions per dimension, 2 dimensions, 50 nuclides in the equilibrium calculation, 200 fission products, and 20 optimization variables.

6. Typical Machine Time: The running time on the IBM 360/75 varies widely depending on the type of problem. Single cases require from about one minute for a one-dimensional problem with six groups (5 fast, 1 thermal) to about 5 minutes for a two-dimensional synthesis problem with 9 groups (5 fast, 4 thermal). Cases run as part of a series (as in an optimization) run in a half to a third the time required for a single case (because they are started with the flux distribution from the previous case). An optimization with five variables, nine groups, in one dimension runs in about an hour.

7. Unusual Features of the Program: The ability to closely model the behavior of a circulating-fuel reactor, including such factors as the loss of delayed neutrons from fuel circulating outside the core, is an unusual feature of the program. Others are the availability of routines for optimization and for flux plotting.

8. Related and Auxiliary Programs: The code is designed to use a microscopic cross-section tape generated by the code XSDRN.

9. Status: ROD is in production use at ORNL on the IBM 360/75 and 360/91.

10. Machine Requirements: About 300 thousand words of core storage and three I/O devices excluding input-output and system requirements are needed by the program. Two additional I/O devices, for auxiliary output and flux-plotting, are optional. Plotting requires a CALCOMP CRT plotter.

11. Programming Language Used: FORTRAN IV.

12. Operating System: IBM 05/360 with FORTRAN H compiler.

13. Programming Information: The program consists of about 6000 FORTRAN statements. Arrays of fixed dimensions are provided for all data within the program, which requires about 300 thousand 4-byte words of core storage.

14. Users Information: The code and report may be obtained through the Argonne Code Center at Argonne National Laboratory.

---

## Page 8

15. References:
1. H. F. Bauman et al., ROD: A Nuclear and Fuel-Cycle Analysis Code for Circulating-Fuel Reactors, USAEC Report ORNL-TM-3559, Oak Ridge National Laboratory.
2. N. M. Greene and C. W. Craven, Jr., XSDRN: A Discrete Ordinates Spectral Averaging Code, USAEC Report ORNL-TM-2500, Oak Ridge National Laboratory, July 1969.

H. F. Bauman
G. W. Cunningham, III
J. L. Lucius
H. T. Kerr
C. W. Craven, Jr.

Oak Ridge National Laboratory
P. O. Box Y
Oak Ridge, Tennessee 37830

---

## Page 9

1.1

CHAPTER 1

INTRODUCTION

The Rod (Reactor Optimum Design) code is unique among reactor analysis codes in two respects; it was developed for the core design and fuel-cycle analysis of circulating-fuel reactors; and it incorporates a package for the optimization of certain design parameters. It is limited to one-dimensional, or a synthesis of two one-dimensional, neutron diffusion calculations, and is therefore suited for conceptual design studies of reactors rather than the detailed calculation of a given core geometry.

Circulating-fuel reactors, which include the aqueous homogeneous and the molten-salt reactor types, are different in several characteristics from fixed-fuel reactors. The fuel is perfectly mixed so that its composition at a given time is the same everywhere in the system. However, there may be more than one fluid stream, as when a fertile stream is used as a blanket, or the fuel may be circulated through a fixed moderator, as in the molten-salt reactor, so that the overall core composition may be different in different core zones. Circulating-fuel reactors are usually designed for continuous processing of the fuel to remove fission products and to adjust the fissile concentration. In many designs, the fuel reaches an equilibrium composition in a relatively short time. The calculation of the reactor performance at equilibrium is then a most important consideration. Finally, in circulating-fuel reactors, delayed neutrons emitted from the fuel circulating outside the core, as in a heat exchanger, are largely lost to the chain reaction and must be accounted for in the reactor neutron balance. The ROD code has been designed to take all of these factors into account.

ROD also includes a subprogram for nonequilibrium calculations, designed to calculate an average performance for a reactor over some interval of time (e.g., a reactor lifetime), either with batch fuel processing or with continuous processing. This option may also be used to calculate the average performance of a reactor in the interval from start-up until equilibrium is established. The method uses average reaction rates from a space-energy dependent calculation to calculate the time-dependent concentrations of the most important nuclides. This is, of

---

## Page 10

1.2

course, an approximation, in that space-energy and time-dependent effects are not considered simultaneously.

The optimization package in ROD is based on the gradient-projection method, or the method of steepest ascent. It will vary a given set of parameters (e.g., core dimensions, processing cycle times) within limits, in a series of cases to search out the values of the parameters which maximize the value of a given objective function (e.g., the breeding ratio, the inverse of the fuel-cycle cost). Optimization may be used in combination with a parameter survey; for example, the effect of a given parameter can be determined with other parameters adjusted to their optimum values for each case, rather than merely held fixed at some arbitrary value.

---

## Page 11

2.1

CHAPTER 2

THE HISTORY OF ROD

The ROD code was not "written" but rather "evolved". Parts of ROD were written, put together, taken apart, and revised by a number of people over a long period of time. A code with the scope and versatility of ROD could probably not have been attained without this long period of development. However, the evolutionary character of ROD has resulted almost inevitably in some disadvantages, chiefly that the input and output lack a consistent format, that many sections of the code have not been described by their authors except in the original FORTRAN, that parts of it are seldom used or obsolete, and that the program has become complex and difficult to change. Fortunately, the code was considerably unified in adapting it for the IBM System 360 computers in 1968.

In the beginning (in the 1950's) fluid-fuel reactor calculations were made with the one-dimensional diffusion-theory code GNU, written in machine language at General Motors Corporation, and ERC (for equilibrium reactor calculation), an equilibrium code written in FORTRAN at ORNL. In 1960, GNU was replaced by MODRIC,1 also a one-dimensional diffusion-theory code, but written in FORTRAN, which made modification of the program more practical. At this time, of course, the neutronic and equilibrium calculations were performed separately.

The moment of conception for ROD came in 1961 when J. L. Lucius, under the direction of L. G. Alexander and T. W. Kerlin, joined MODRIC and ERC into a single code called MERC.2 In this combination, a neutron diffusion calculation alternated with an equilibrium calculation, so that reaction rates were supplied from the diffusion calculation to the equilibrium calculation, and new equilibrium concentrations were supplied to the succeeding diffusion calculation until both converged on a single set of concentrations. This process is still the heart of the ROD calculation.

Over the next few years the code was expanded and improved. The fission-product treatment in ERC was expanded to treat first 75 and later 125 nuclides. The number of fuel streams for which equilibrium could be calculated was increased from two to three. A provision was added for calculating the withdrawal of fuel at a final concentration beyond the

---

## Page 12

equilibrium burnup - useful in calculating certain solid-fuel cores such as a pebble-bed. A two-dimensional synthesis was developed, by C. W. Craven, Jr., in which a two-dimensional calculation was synthesized from two one-dimensional calculations; for example, a cylindrical core from an axial and a radial calculation.

In 1964, T. W. Kerlin suggested that the most efficient method for finding the set of parameters which gave the best performance in a particular core design was to use a computerized optimization technique. About this same time, W. L. Kephart at the Oak Ridge Gaseous Diffusion Plant had developed an optimization code (unpublished) based on the gradient-projection method.3 We decided to link MERC with the optimization package; the results was a combined code called OPTIMERC. Development of OPTIMERC continued through 1965 and it was used extensively for molten-salt reactor calculations through mid-1968.

The OPTIMERC code had one major operational fault, which was that the entire program would not fit into the core of the IBM 7090 computer in use at that time. During a calculation, therefore, information was continually stored and retrieved from magnetic tape. This resulted in long running times - up to 2 or 3 hr for complex optimization problems - and frequent job failures because of tape input-output errors.

The IBM 360 Model 75, which became available at ORNL in 1967, seemed ideal for a large program like OPTIMERC because of its large core capacity. To take full advantage of the new computer, however, it was necessary to reprogram OPTIMERC to eliminate much of the information handling. We decided not only to reprogram OPTIMERC for the Model 75, but to take this opportunity to integrate better the various parts of the program, and to enlarge the capacity of the code to handle larger problems.

The programming of the new code, which was named ROD (for Reactor Optimum Design), was undertaken by G. W. Cunningham, under the direction of J. L. Lucius and the guidance of C. W. Craven, Jr., H. T. Kerr, and H. F. Bauman. The important new features of the ROD code were:

1. All operations, after reading of the cross-section information, are contained in core.

---

## Page 13

2.3

2. Multiple thermal groups (with upscatter) are permitted.
3. Two-dimensional synthesis is performed by energy groups.
4. ERC was expanded:
   a) up to four materials are permitted, of which three may be treated as fuel streams,
   b) the maximum number of nuclides in the equilibrium calculation was expanded from 25 to 50,
   c) the maximum number of fission-product nuclides was expanded from 125 to 200.
5. Standard optimization variables and objective function were built-in (no programming required).
6. A standard CITATION cross-section tape is read.
7. Cross-section sets are assigned by region; up to five cross-section sets are permitted.

At about this time, M. J. Bell, of the ORNL Chemical Technology Division, needed a method for calculating in detail the effects of the processing removal of various fission products from a molten-salt reactor. He used the basic ROD calculation, but substituted his own subroutine for the calculation of the fission-product absorptions. This treatment is now an option in ROD. Its use is limited to single cases (i.e., optimization is precluded).

In 1970, an option was added to ROD to permit the calculation of the average performance of a reactor over one or more batch processing cycles. It is based on a zero-dimension, one-group, time-dependent code (unpublished) written by R. S. Carlsmit in 1966, which we expanded and revised for inclusion in ROD. Called HISTORY, it takes reaction rates from the diffusion calculation to calculate the concentrations of the important fuel nuclides as a function of time. The time-weighted average concentrations are then supplied to the next diffusion calculation, and this iterative process continued until there is no further change in the average concentrations.

This brief history of ROD shows how it has grown and developed over a period of years, and we can only assume that further additions and improvements will be made. Some future developments that have already been suggested are:

---

## Page 14

2.4

1. Replacing MODRIC with ORNL's latest diffusion code, CITATION, which would permit finite-difference two-dimensional calculations.
2. Reprogramming of the "solid-fuel" option (which was not included in the conversion of OPTIMERC to ROD).
3. The standardization of the input format and the elimination of dual nuclide-identifications.

Since some of these changes, and others not yet conceived, may be made in the future, this report has been organized so far as possible into independent chapters.

---

## Page 15

3.1

CHAPTER 3

THE FUNCTIONS OF THE ROD PROGRAM

The ROD program consists of four principal parts called MODRIC, ERC, OPTI, and HISTRY. The functions of these parts, as well as several important options, are described in this section. A flow diagram of the program is given in Fig. 3.1.

MODRIC is the neutronics section of the code. It is a multigroup, one-dimensional or synthesis two-dimensional, diffusion-theory calculation. It can perform a criticality search, or simply solve the eigenvalue problem. It can be run independently, without preparing input data for the other sections of the code. The main output of MODRIC is the critical concentrations and the flux and fission density distributions.

ERC calculates the equilibrium composition of the reactor and performs the economics calculations. It requires reaction rates from MODRIC and in turn supplies nuclide concentrations for the next MODRIC iteration. Iterations between MODRIC and ERC proceed until the calculations converge on a common set of nuclide concentrations.

ERC calculates the equilibrium concentrations of the principle fuel nuclides, for which reaction rates are obtained from MODRIC, and also the concentrations of up to 200 fission-product nuclides, for each of which it makes a two-group calculation based on a thermal cross section and a resonance integral. The two-group cross-section data, along with fission yields, are stored in a separate section of the data deck known as "permanent data."

The 250 ERC nuclides may be divided into as many as ten groups for processing, each with its own processing equation in each stream. Cost data may be supplied for any of the principle nuclides from which the various components of the fuel-cycle cost are calculated. Most of the ROD output is assembled in the ERC section, including the neutron balance, fissile inventory, breeding ratio, fuel yield, and feed and production rates for the principle nuclides.

OPTI is an optimization package, based on the gradient-projection method. It controls the running of a series of cases, in which certain reactor parameters may be varied systematically within limits, in order

---

## Page 16

3.2

Fig. 3.1. Flow of the ROD Program.

---

## Page 17

3.3

to find, within some tolerance, the set of parameters which gives a maximum value of a prescribed objective function. Parameters which may be varied by OPTI include region thicknesses and fuel volume fractions, the boundary position between adjoining regions, processing cycle times, and, in HISTRY, the time in a batch cycle that the feed is switched from one fissile fuel to another. The objective function is a sum of the following components, each of which may be weighted with an optional constant coefficient, including zero: breeding ratio, fuel yield, reciprocal fuel-cycle cost, reciprocal discounted fuel cost, specific power, an inverse function of the maximum fast flux, and a function of the breeding gain and the specific power called the conservation coefficient.

HISTORY is a subprogram which can calculate the concentrations of the principle fuel nuclides as a function of time, rather than just at equilibrium. It uses reaction rates obtained from MODRIC-ERC (MERC), and supplies time-weighted average nuclide concentrations to the next iteration of MERC. The iteration process proceeds until MERC and HISTORY converge on a common set of concentrations. The HISTORY option is designed to calculate the average performance of a reactor during a batch processing cycle, or over a reactor lifetime of several processing cycles. It calculates the discounted fuel cost, based on a present-worth calculation of all purchases and sales of fissile fuel and carrier materials, over the lifetime of the reactor for a specified discount rate. It also provides useful information on the feed and production rates and inventories of the principle fuel nuclides as a function of time. Its main limitation is that the space-energy calculation is considered independent of time; which results in some lack of rigor in the burnup calculation. ROD-HISTORY, therefore, should not be considered as a substitute for more sophisticated burnup codes.

Among the main options available in ROD, perhaps the most useful is the "variables specified" option. This is a provision in the OPTI section of the code to control the running of a series of cases in which any of the standard optimization parameters ("variables") are preset to any desired values. After the base case, essentially the only data required are the values of those parameters which are to be changed from the

---

## Page 18

preceding case, since all other data are held fixed. Furthermore each case is started with the flux and fission density distribution from a previous case, which gives, typically, a factor of 3 or 4 saving in computation time over the running of an identical series of cases independently.

The output options are very important. So much output is potentially available from the (typically) 60 or 70 cases of an optimization problem that we have devised an elaborate system for selecting output. The cases are divided into four categories as follows:

1. A base case (the first case run).
2. The final or optimum case from an optimization; or the "variables specified" cases when this option is selected.
3. The final case from each optimization cycle (gradient projection).
4. Intermediate cases in an optimization.

The output itself is divided into 29 segments, any or none of which may be selected for each type of case above. In addition, an input edit of 15 segments is available. Two independent sets of output may be specified for any problem. The first, or "detailed" output, can include any or all of the edit options. The second, or "short" output, can include most of the edit options except some of the infrequently required tables. Either set may be omitted.

Finally, an option is available for flux plotting. It is included in the output options by type of case as described above. The plotting information is recorded on magnetic tape for use on a CRT (cathode ray tube) plotter. The fluxes for any or all energy groups may be selected for plotting on either a linear or logarithmic scale.

---

## Page 19

4.1

CHAPTER 4

INPUT DESCRIPTION

The input for ROD is divided into four main sections:
A. MODRIC, including HISTORY
B. ERC
C. Fission product and delayed neutron data
D. OPTI

The input description is given as concisely as possible. Items marked by an asterisk are discussed in greater detail in the following section, "Discussion of Input." The numbers following the variable name, where given, are suggested values for the data. These are intended to be helpful to users with little or no experience with ROD, and may not be appropriate for every case.

The input instructions are intended to be self-explanatory; however, the following introduction may be helpful.

The diffusion calculation is one-dimensional, along a line such as a reactor axis or radius. The reactor composition must be specified for the various regions along each line of computation. The results of the calculation are applied to a three-dimensional volume, usually in spherical or cylindrical geometry. For 2-D synthesis calculations, in particular, it is necessary to specify the composition of the subregions of the reactor that are not along an axis or radius of calculation. Usually a number of subregions are of the same composition; for example, axial, radial, and "corner" blanket subregions may all have the same composition. A superregion is a set of subregions all of the same composition. The superregion composition is specified by assigning a volume fraction for each material to that superregion.

A material is defined by its nuclide composition. There are two classes of materials; those of fixed composition, such as a graphite moderator or a Hastelloy-N structural material, and those of composition determined by the feed, processing, and nuclear reaction rates of the system. The latter materials are referred to as streams; a fuel stream for a molten-salt reactor, for example, typically consists of the carrier salt nuclides, the fissile and fertile nuclides, and the fission-product nuclides.

---

## Page 20

4.2

The program limitations on the number of materials, regions, and other input parameters are summarized in Table 4.1.

Table 4.1. Program Limits for ROD Input Parameters

<table>
  <tr>
    <th colspan="2">Limits in MODRIC</th>
  </tr>
  <tr>
    <td>Number of materials</td>
    <td>4</td>
  </tr>
  <tr>
    <td>Note: The first three materials may be treated as streams (with processing).</td>
    <td></td>
  </tr>
  <tr>
    <td>Number of nuclides, per region</td>
    <td>30</td>
  </tr>
  <tr>
    <td>Number of search nuclides</td>
    <td>30</td>
  </tr>
  <tr>
    <td>Number of energy groups</td>
    <td>15</td>
  </tr>
  <tr>
    <td>Number of space dimensions</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Number of regions, per dimension</td>
    <td>10</td>
  </tr>
  <tr>
    <td>Number of superregions</td>
    <td>20</td>
  </tr>
  <tr>
    <th colspan="2">Limits in ERC</th>
  </tr>
  <tr>
    <td>Number of principal nuclides</td>
    <td>50</td>
  </tr>
  <tr>
    <td>Number of fission-product nuclides</td>
    <td>200</td>
  </tr>
  <tr>
    <th colspan="2">Limits in OPTI</th>
  </tr>
  <tr>
    <td>Number of variables</td>
    <td>20</td>
  </tr>
</table>

---

## Page 21

4.3

Section A. MODRIC

Card Number, Description, and Format

A-1 Title (18A4).
A-2 Comment (18A4).
A-3 Program control (F2.0,I2,I1).

<table>
  <tr>
    <th>Column</th>
    <th>Name</th>
    <th>Suggested Value</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>1-2</td>
    <td>FLIP</td>
    <td></td>
    <td>Dimension option<br>&gt;0 Two-dimensional synthesis<br>&lt;0 One dimension</td>
  </tr>
  <tr>
    <td>3,4</td>
    <td>MAX3P</td>
    <td>5</td>
    <td>Maximum number of MODRIC-ERC iterations per case</td>
  </tr>
  <tr>
    <td>5</td>
    <td>MERC</td>
    <td></td>
    <td>MODRIC only option<br>&gt;0 MODRIC and ERC<br>=0 MODRIC only</td>
  </tr>
</table>

Cards A-4 to 7. Output options for detailed printout. See Table 4.2. The detailed output may be omitted by means of a dummy control card (refer to Chapter 6).

A-4 Base case (case zero), (50I1).
A-5 Final case in an optimization; variables specified cases (50I1).
A-6 Final case in each optimization cycle (50I1).
A-7 Intermediate cases in an optimization (50I1).
Cards A-8 to 11. Output options for short printout. (Same as cards A-4 to 7.) To omit short printout, leave cards A-8 to 11 blank.

A-12 Convergence information.* (2I3,6E10.4,I10)
<table>
  <tr>
    <th>Column</th>
    <th>Name</th>
    <th>Suggested Value</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>1-3</td>
    <td>NRFLX</td>
    <td></td>
    <td>Not used</td>
  </tr>
  <tr>
    <td>4-6</td>
    <td>NRFLXN</td>
    <td>1</td>
    <td>Flux normalization<br>= 1 Normalize dimension 1 true flux to dimension 2<br>= 0 Do not normalize as above</td>
  </tr>
</table>

* Asterisks refer to Chapter 5, Discussion of Input.

---

## Page 22

Table 4.2. Output Options
Enter 1 where output is desired. Otherwise enter 0 or leave blank.

<table>
  <tr>
    <th>Column or Card</th>
    <th>Output Table Controlled</th>
  </tr>
  <tr>
    <td>1<sup>a</sup></td>
    <td>MODRIC data by group, region, and dimension. Usually omitted.</td>
  </tr>
  <tr>
    <td>2<sup>a</sup></td>
    <td>Macroscopic cross sections and homogenized atom densities by region after each criticality search. Usually omitted.</td>
  </tr>
  <tr>
    <td>3<sup>a</sup></td>
    <td>MODRIC data by region and dimension. Usually omitted.</td>
  </tr>
  <tr>
    <td>4<sup>a</sup></td>
    <td>Normalized 2-D synthesis MODRIC data by nuclide, region and dimension after each MODRIC pass. Usually omitted.</td>
  </tr>
  <tr>
    <td>5<sup>a</sup></td>
    <td>Data supplied as input to ERC. Atom densities and reaction rates by nuclide and material.</td>
  </tr>
  <tr>
    <td>6</td>
    <td>k-effective and upscattering data by iteration. Usually omitted.</td>
  </tr>
  <tr>
    <td>7</td>
    <td>The main ERC output table and neutron balance.<sup>c</sup> Atom densities, inventories, and feed and production rates by nuclide and material.</td>
  </tr>
  <tr>
    <td>8</td>
    <td>Fission product atom densities and absorptions by nuclide.</td>
  </tr>
  <tr>
    <td>9</td>
    <td>Atom densities supplied to MODRIC each MERC iteration. Usually omitted.</td>
  </tr>
  <tr>
    <td>10</td>
    <td>Region thicknesses and other region information. (This table is also obtained in option 21.)</td>
  </tr>
  <tr>
    <td>11</td>
    <td>Volumes, total and by material, by super region.</td>
  </tr>
  <tr>
    <td>12</td>
    <td>Processing information.</td>
  </tr>
  <tr>
    <td>13</td>
    <td>MODRIC neutron balance by group and dimension.</td>
  </tr>
  <tr>
    <td>14</td>
    <td>Neutron absorptions and productions by region and dimension.</td>
  </tr>
  <tr>
    <td>15<sup>a</sup></td>
    <td>Macroscopic cross sections by group, region, and dimension.</td>
  </tr>
  <tr>
    <td>16</td>
    <td>Homogenized atom densities by region and dimension.</td>
  </tr>
  <tr>
    <td>17<sup>a</sup></td>
    <td>MODRIC fluxes and fission densities. Specify for "MODRIC only" runs.</td>
  </tr>
  <tr>
    <td>18</td>
    <td>Normalized point fluxes and fission density distribution.</td>
  </tr>
  <tr>
    <td>19<sup>a</sup></td>
    <td>Exercise option to plot fluxes.</td>
  </tr>
  <tr>
    <td>20<sup>b</sup></td>
    <td>Table of optimization data. Usually omitted.</td>
  </tr>
  <tr>
    <td>21<sup>b</sup></td>
    <td>Region thicknesses and other region information. Super-region volume fractions.</td>
  </tr>
</table>

---

## Page 23

4.5

Table 4.2 (contd)

<table>
  <tr>
    <th>Column on Card</th>
    <th>Output Table Controlled</th>
  </tr>
  <tr>
    <td>22<sup>b</sup></td>
    <td>Objective function output summary and optimization variables used.</td>
  </tr>
  <tr>
    <td>23</td>
    <td>Edit of data supplied to the HISIRY subprogram.</td>
  </tr>
  <tr>
    <td colspan="2">Note: Options 24 to 38 control the edit of input information. These options are ignored except when specified for the base case (case zero).</td>
  </tr>
  <tr>
    <td>24</td>
    <td>Initial atom densities by material.</td>
  </tr>
  <tr>
    <td>25</td>
    <td>MODRIC control and search information.</td>
  </tr>
  <tr>
    <td>26</td>
    <td>Cross-section listing. Enter the specified integer to obtain one of the following four options:<br>0 No output<br>1 Title of each cross-section set<br>2 Title and list of nuclides in each cross-section set<br>3<sup>a</sup> Complete listing of each cross-section set</td>
  </tr>
  <tr>
    <td>27</td>
    <td>Energy group boundary table.</td>
  </tr>
  <tr>
    <td>28</td>
    <td>Dimension information.</td>
  </tr>
  <tr>
    <td>29<sup>a</sup></td>
    <td>Initial fission density distribution.</td>
  </tr>
  <tr>
    <td>30</td>
    <td>Initial homogenized atom densities by region.</td>
  </tr>
  <tr>
    <td>31</td>
    <td>ERC input card edit.</td>
  </tr>
  <tr>
    <td>32</td>
    <td>Nuclide correspondence table.</td>
  </tr>
  <tr>
    <td>33</td>
    <td>Subregion--super region correspondence. (The "picture" of the reactor.)</td>
  </tr>
  <tr>
    <td>34</td>
    <td>Super region volume fractions.</td>
  </tr>
  <tr>
    <td>35<sup>a</sup></td>
    <td>Permanent data. (Atomic mass, beta decay constant, two-group cross sections, fission yield, by nuclide.)</td>
  </tr>
  <tr>
    <td>36</td>
    <td>Delayed neutron data.</td>
  </tr>
  <tr>
    <td>37<sup>a</sup></td>
    <td>Source and recycle-fraction data by material.</td>
  </tr>
  <tr>
    <td>38</td>
    <td>HISIRY input edit.</td>
  </tr>
</table>

---

## Page 24

4.6

Table 4.2 (contd)

<table>
  <tr>
    <th>Column on Card</th>
    <th>Output Table Controlled</th>
  </tr>
  <tr>
    <td colspan="2">Note: Options 39 to 43 are output options for the HISTRY subprogram. Option 39 must be specified to obtain any of the HISTRY output. HISTRY k<sub>eff</sub> by iteration may be specified on card A-18.</td>
  </tr>
  <tr>
    <td>39</td>
    <td>Atom densities, inventories, eigenvalues, and conversion ratios.</td>
  </tr>
  <tr>
    <td>40</td>
    <td>Cumulative purchases.</td>
  </tr>
  <tr>
    <td>41</td>
    <td>Incremental purchases.</td>
  </tr>
  <tr>
    <td>42</td>
    <td>Neutron absorptions and productions.</td>
  </tr>
  <tr>
    <td>43</td>
    <td>Costs.</td>
  </tr>
  <tr>
    <td>50<sup>a</sup></td>
    <td>ERC output for non-converged nuclides by iteration. Used only for study of ERC convergence.</td>
  </tr>
</table>

<sup>a</sup> Option not available for short printout.
<sup>b</sup> Option not available for base case.
<sup>c</sup> ERC output every pass may be specified on card B-1.

---

## Page 25

4.7

7-16  FDGV\(\phi\)L
Factor for true flux and fission power density calculation. Enter:

One-dimension:
    Sphere        1.0
    Cylinder      Overall height
    Slab          Product of overall lengths of second and third sides

Two-dimension:
    Slab-cylinder 2.0
    Slab-slab     Overall length of third side

17-26  C\(\phi\)NCSO  2.0  Factor by which the convergence criteria are tightened for base case.

27-36  C\(\phi\)NIT1  2.0  Factor by which the convergence criteria are loosened for the first MERC iteration.

37-46  CDELT  1.0E-05  The convergence requirement on the change of upscatter acceleration treatment from iteration to iteration.

47-56  CT\(\phi\)L  1.0E-04  The tolerance on the upscatter acceleration treatment approach to unity.

57-66  CP1C\(\phi\)N  1.2  Factor which limits the change in dc/dk in the criticality search.

67-76  NITEXT  3  The minimum number of MODRIC iterations required after the upscatter treatment has converged.

Cards A-13 to 17 control the flux plotting option. If no flux plots are required, these cards may be left blank. The symbols used to designate the neutron energy groups are given in Table 4.3.

A-13  Flux plot control (4I5,4E10.4).
1-5   IWADFP  Not used
6-10  IGRID  Grid options:
        = 1 Linear
        = 2 Semilog, space-coordinate logarithmic
        = 3 Semilog, flux logarithmic
        = 4 Log-log

---

## Page 26

Table 4.3. Symbols Used in Flux Plots

<table>
  <tr>
    <th>Symbol</th>
    <th>Neutron Energy Group</th>
  </tr>
  <tr>
    <td>.</td>
    <td>1, 11</td>
  </tr>
  <tr>
    <td>○</td>
    <td>2, 12</td>
  </tr>
  <tr>
    <td>△</td>
    <td>3, 13</td>
  </tr>
  <tr>
    <td>+</td>
    <td>4, 14</td>
  </tr>
  <tr>
    <td>×</td>
    <td>5, 15</td>
  </tr>
  <tr>
    <td>◇</td>
    <td>6</td>
  </tr>
  <tr>
    <td>γ</td>
    <td>7</td>
  </tr>
  <tr>
    <td>✲</td>
    <td>8</td>
  </tr>
  <tr>
    <td>✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲✲

---

## Page 27

4.9

11-15  IPTLIN
Point-line options:
= 0 Points only
= 1 Line only
= 2 Points and line
= 3 Histogram

16-20  NPRNG
Range options:
= 0 Range determined by data extrema
= 1. Range specified in next four fields

21-30  XMINN
Minimum of space-coordinate range

31-40  XMAXX
Maximum of space-coordinate range

41-50  YMINN
Minimum of flux range

51-60  YMAXX
Maximum of flux range

A-14,1-36 Plot title (9A4).

A-15,1-36 Space-coordinate axis label (9A4).

A-16,1-36 Flux axis label (9A4).

A-17 Groups to be plotted (16I2).

1-2    NGPS
Total number of groups to be plotted.

3-4    NPLTGP(I)
Remaining fields identical. Enter group number of each group to be plotted.

Cards A-18 to 34 are for input to the HISTRY subprogram. If HISTRY is not used, these cards may be left blank.

A-18 HISTRY control information (6I5,30X,E10.4).

1-5    ISTRY
Activate HISTRY subprogram.
> 0 Yes
= 0 No

6-10   KLIM   30
Limit on K iterations.

11-15  KBUG   0
Printout, K by iteration.
> 0. Yes
= 0 No

16-20  NV
Activate converter-breeder option.*
= 0 Not activated
When \( k_{\text{eff}} \) is greater than 1.0:

---

## Page 28

4.10

= 1 Bypass the criticality search
= 2 Withdraw feed in criticality search
= 3 Withdraw uranium mixture in fuel in criticality search; return as needed before resuming normal feed

21-25  NCY
Number of batch processing cycles.

26-30  NFS
Second feed key nuclide number.* (Ignored when SWCH is zero.)

61-70  SWCH
Time, full-power months, of switch to second feed. Zero for no second feed.

A-19 HI STRY data (8E10.4).
1-10    TMAX
Time, full-power months per cycle.

11-20   DT    0.05
Time step, months.

21-30   XPR   240
Number of time steps per normal data period.*

31-40   PUR
Feed options:
= 0 \(^{235}\)U feed, Th fertile
> 0 Pu feed, Th fertile
< 0 Low enriched U feed

41-50   TAU
Time constant for \(^{233}\)Pa removal, if any; fraction removed per second.

51-60   THMX
Maximum atom density of fertile nuclide if fertile-buildup option is used.*
Otherwise zero.

61-70   SHIFT   7.0
The number of data printouts before the frequency of output shifts from twelve times normal to normal.*

71-80   TOLK   0.0001
Tolerance on \(k_{eff}\).

A-19.1 Carrier cost control information* (6I5).
1-5     NS
The number of carrier nuclides for which costs are specified in ERC. Zero to five permitted.

---

## Page 29

6-10 NSC(2) Remaining fields identical. Enter the ERC number of each carrier nuclide for which a cost is specified.

A-20 Control of the restarting atom densities (after the first cycle) (14F5.1)
Enter a restart factor for each nuclide in order.
    1.0    If the nuclide is recovered and recycled.
    0.0    Otherwise.
The above entries apply to the fertile nuclide if its atom density is held constant throughout the cycle. If it is allowed to deplete during the cycle, enter:
    -2.0    If it is recovered and recycled.
    -1.0    Otherwise.

A-21 to 34 HISTORY nuclide information.* One card for each nuclide (4E10.4,2X,A8).
1-10 CSP(I)    Initial atom density for nuclide I.
11-20 FRM(I)    Feed fractions for feed nuclides. Otherwise 0.0.
21-30 FRS(I)    Feed fractions for second feed, if any.
31-40 SL(I)    Removal fraction for sale, if any.
43-50 DENI(I)    Nuclide identification.

This ends the HISTORY data section.
A-35 designates a series of cards of identical format on which the initial atom density of each nuclide in each material is entered.
A-35 Atom densities by material (I2,5(I3,El1.4)).
1-2 MX    Material number.*
3-5 IH(I)    MODRIC nuclide number (NPET).
6-16 TEMP(I)    Atom density (atom/bn-cm) in material (RHQT). Must be non-zero.

Remaining pairs of fields identical. Use as many cards as required for each material. Enter the material number in the I2 field on each card.
A-36 Blank card

---

## Page 30

A-37 Material names (8A4).
1-8  HØIMAT        Name of material 1.
    Remaining fields identical. Enter names of materials in order.
A-38 designates a series of cards, one for each region level in dimension 1, in order, on which the super region number is entered for each subregion of the reactor. These cards create a 2-D "picture" of the super-region distribution in the reactor. For 2-D problems in cylindrical geometry, by convention, the axial dimension is 1 and the radial dimension is 2.
A-38 Super-region subregion correspondence (picture).* (I3,3X,10I3).
1-3   L                Region level in dimension 1.
4-6   Blank
7-9   NTEMP(K)         Super-region number assigned to subregion defined by region levels (L,K), where K is the region level in dimension 2.
Other fields identical. Enter in order of K up to number of region levels in dimension 2.
A-39 Blank card
A-40 designates a series of cards, one for each super region, in order, on which the volume fraction of each material is entered.
A-40 Volume fractions of materials in each super region (I2,2A4,4E7.4).
1-2   J                Super-region number.
3-10  HØLVØL           Super-region name.
11-17 VFS(M,J)         Volume fraction of material M.
Remaining fields identical. Enter volume fractions in order by material. Note: The volume fraction of the last material X is set by the code so that the volume fractions sum to 1.0 in each super region.

A-41 Group structure.* (3I2)
1-2   NG               Total number of energy groups
3-4   NEITH            Group number of the last epithermal group.
5-6   NTH              Group number of the last thermal group.

---

## Page 31

4.13

A-42 MODRIC convergence information.* (I10,2E10.4,5I10).
1-10  ICON   3    Convergence options:
                = 1 on k_eff
                = 2 on fission density
                = 3 on both
11-20  EPS1  3.0E-05  Convergence requirement on k_eff in successive iterations.
21-30  EPS2  3.0E-04  Convergence requirement on fission density in successive iterations.
31-40  ITMAX  300  Maximum number of MODRIC iterations allowed.
41-50  IFD    Not used
51-60  IF0    Not used
61-70  NXOPT  1    Perform criticality search:
                = 1 Yes
                = 0 No
71-80  MAXOPT  100  Maximum number of optimization cases (may not exceed 200).

When no criticality search is specified, omit cards A-43 and 44.

A-43 MODRIC search information.* (I10,3E10.4,I5).
1-10  ICH   3    = 3 Search on atom density.
                Note: No other MODRIC search options are used in ROD.
11-20  RMD   1.0  Desired k_eff.
21-30  XK    3.0  Initial estimate of dc/dk, fractional change in atom density of search nuclides per unit change in k.*
31-40  EPSL  1.0E-04  Tolerance for k_eff.
41-45  MS    1    The material altered by the criticality search.

A-44 Criticality search nuclides.* (24I3).
1-3    NSE   Total number of search nuclides.
4-6    NPC(L)  Remaining fields identical. Enter the MODRIC number of each search nuclide.

---

## Page 32

Use an additional card (same format) if needed.

Cards A-45 to 54 specify information for dimension 1.

A-45 Two-dimensional synthesis information.* (40I2). May be left blank for a 1-D case.

1-2    KORE(LD)        Core region number.
3-4    IR3C(I, LD)     Ten identical fields. Enter numbers of regions, in order, to which core region buckling from other dimension is to be applied.
23-24  MTAB(I, LD)     Ten identical fields. Enter numbers of regions, in order, to which transverse leakage is to be distributed.

A-46 designates a series of cards, one for each region, in order, on which the region information is entered.

A-46 Region information (2X,2A4,E10.3,3I5).
3-10   AME             Region name.
11-20  THICK          Region thickness, cm.
21-25  MESH           Number of mesh spaces.*
26-30  NXS            ROD order number of cross section set to be applied in region. (Limited to integers 1 through 5).
31-35  NF             Region contains fissile material.*
                      = 0 No
                      = 1 Yes

A-47 Blank card

A-48 Shell thickness.* (7(I3,E7.4)). If no shells are specified, use a blank card.

1-3    IH(I)          Region number to the inside of the shell.
4-10   TEMP(I)        Shell thickness, cm.

Remaining pairs of fields identical. Enter region numbers and shell thicknesses in order. End data with a blank field. Use an additional card if needed.

---

## Page 33

A-49 designates a series of cards on which the boundary conditions are specified by energy group, one card for each set of boundary conditions, in order by groups. If the same boundary conditions apply to all groups, only one card is required. The constants a, b, and c apply to the origin, or inner boundary, and d, e, and f to the outer boundary. Appropriate values for the constants may be selected from Table 4.4.

Table 4.4. Boundary Condition Constants

<table>
  <tr>
    <th rowspan="2">Boundary Condition</th>
    <th colspan="3">Constant</th>
  </tr>
  <tr>
    <th>a or d</th>
    <th>b or e</th>
    <th>c or f</th>
  </tr>
  <tr>
    <td>Reflected, current zero</td>
    <td>0.0</td>
    <td>1.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>No return current, extrapolation distance = 2.13D</td>
    <td>0.94</td>
    <td>1.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>No return current, extrapolation distance = 2.0D</td>
    <td>1.0</td>
    <td>1.0</td>
    <td>0.0</td>
  </tr>
  <tr>
    <td>Flux zero</td>
    <td>1.0</td>
    <td>0.0</td>
    <td>0.0</td>
  </tr>
</table>

A-49 Boundary conditions (2I2,I6,6E10.4).
1-2   IL      Group number of highest energy group for which boundary conditions apply.
3-4   IU      Group number of lowest energy group for which boundary conditions apply.
5-10  KCK     Not used
11-20 TEMP(1) a (refer to Table 4.2).
21-30 TEMP(2) b
31-40 TEMP(3) c
41-50 TEMP(4) d
51-60 TEMP(5) e
61-70 TEMP(6) f

---

## Page 34

4.16

A-50 designates a series of cards on which are entered the attenuation coefficients for shells between regions, if any. If all coefficients are to be 1.0, or if no shells are specified, use a blank card.

A-50 Shell attenuation coefficients by energy group (3(2I2,2E8.4)).
1-2    IS(L)                Group
3-4    IH(L)                Region inside of shell.
5-12   TEMP(L)              g (refer to Eq. B.9, Appendix B)
13-20  TEMH(L)              h (refer to Eq. B.10, Appendix B)
Remaining groups of four fields identical. Enter coefficients in order by group and region. End data with a blank field.

A-51 Geometry, buckling, and initial fission density distribution options (3I2).
1-2    IP0PT(LD)            Geometry option:
                                 = 1 Slab
                                 = 2 Cylinder
                                 = 3 Sphere
3-4    IB0PT(LD) 2         Buckling option:
                                 = 1 Group and region dependent
                                 = 2 Independent of group and region
                                 = 3 Input by group and region
                                 Note: The buckling option is ignored in spherical geometry, or when the 2-D synthesis is specified.
5-6    IF0PT(LD) 2         Initial fission density distribution:
                                 = 1 Flat
                                 = 2 Cosine
                                 .
                                 Omit card A-52 unless buckling option 1 was selected. Omit for sphere and 2-D synthesis.

A-52 Buckling option 1.* (3E10.4).
1-10   TWD(LD)              Gamma
11-20  YH(LD)               y or h, cm
21-30  Z(LD)                z, cm

---

## Page 35

Card A-53. Omit for sphere. Blank for 2-D synthesis.
A-53 Buckling option 2 (E10.4). Omit unless option 2 was selected.
  1-10    BSQ(LD)        Value for buckling.
Card A-54. Omit for sphere, 2-D synthesis.
A-54 Buckling option 3 (7E10.4). Omit unless option 3 was selected.
Enter bucklings in order by group and region.
For a two-dimensional synthesis, repeat cards A-45 to 54 with information for dimension 2. Otherwise, this ends the dimension information.
A-55 designates a series of cards on which the ERC nuclide number is indicated for each MODRIC nuclide, by material. Requires at least one card per material. Use as many cards as needed. Nuclides may be entered in any order. Fields may be left blank where convenient. Omit A-55 for "MODRIC only" runs.
A-55 MODRIC-ERC nuclide number correspondence (I2,10(I3,1X,I3)).
  1-2    J                Material number.
  3-5    NITEMP(I)       ERC nuclide number.*
  7-10   IDTEMP(I)       MODRIC nuclide number.
Remaining pairs of fields identical. Fields may be left blank.
A-56 Blank card. Omit for "MODRIC only".
A-57 Blank card. Omit for "MODRIC only".
A-58 Cross section set assignment.* (5I3).
  1-3    NXDDR(I)        Set number of cross section set on CITATION tape to be stored in core.
Remaining fields identical. Up to five cross section sets may be stored for use in the ROD calculation. The order in which they are specified establishes the ROD order number for card A-46.
* For MODRIC only, end the data here.

---

## Page 36

4.18

Section B. ERC

The card number in the ERC section not only identifies the input, but is also an integer variable, entered in columns 1 to 3 on each card, which defines the format for the data on that card. This allows the data cards in this section to be assembled in any order, and, although they are usually arranged in sequence, no error is introduced by misplacing a card within the section.

B-1 ERC data (3X,9I5).

<table>
  <tr>
    <th>Column</th>
    <th>Name</th>
    <th>Suggested Value</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>1-3</td>
    <td>KARD</td>
    <td>001</td>
    <td></td>
  </tr>
  <tr>
    <td>4-8</td>
    <td>L/D</td>
    <td>0</td>
    <td>Output by MERC iteration option.*<br>= 0 Normal<br>> 0 Output options 7, 9, and 38-43, if specified, printout for each MERC iteration.</td>
  </tr>
  <tr>
    <td>9-15</td>
    <td>NEW</td>
    <td></td>
    <td>Not used</td>
  </tr>
  <tr>
    <td>14-18</td>
    <td>MAX</td>
    <td>40</td>
    <td>Maximum number of ERC iterations.</td>
  </tr>
  <tr>
    <td>19-23</td>
    <td>I89</td>
    <td></td>
    <td>Not used</td>
  </tr>
  <tr>
    <td>24-28</td>
    <td>IFP6</td>
    <td>2</td>
    <td>Fission product option (refer to Appendix 3).<br>= 0 Omit fission product calculation<br>= 1 All fission product nuclides calculated in ERC.<br>= 2 Normal. Reaction rates for selected fission products may be calculated in MDDRIC.*</td>
  </tr>
  <tr>
    <td>29-33</td>
    <td>IRE</td>
    <td></td>
    <td>ERC number of fission product reference element.*</td>
  </tr>
  <tr>
    <td>34-38</td>
    <td>NR01</td>
    <td></td>
    <td>Not used</td>
  </tr>
  <tr>
    <td>39-43</td>
    <td>N0PP</td>
    <td></td>
    <td>ROD options:<br>= 0 Optimization<br>= 1 Variables specified<br>= 2 Base case only.*<br>= -1 Processing study option.*</td>
  </tr>
</table>

---

## Page 37

44-18 NWPCV Processing cost option.*
    > 0 Volume basis
    ≤ 0 Other

B-2 ERC convergence and other data (3X,6E10.4).
    1-3    KARD    002
    4-13   C0NVEG  1.0E-04  Convergence, ERC atom densities.
    14-23  B26     0.5      Atom density damping/forcing coefficient.*
    24-33  B27     2.0      Limit on change of atom density per iteration.*
    34-43  P       Reactor power, Mw(thermal).
    44-53  F36     Plant factor.*
    54-63  F36     Thermal efficiency.

B-3 ERC residence times and other data (3X,6E10.4).
    1-3    KARD    003
    4-13   GK53    Fission-product resonance integral.
    14-23  AK      Not used
    24-33  B55     Fuel residence time, in core, sec.
                  (For loss of delayed neutrons calculation.)
    34-43  B56     Fuel residence time, out of core, sec.
    44-53  B57     0.4      Scaling factor for processing plant capital cost.*
    54-63  WINT    Interest rate, fraction per annum.

B-4 Tolerance for MERC convergence and other data (3X,3E10.4).
    1-3    KARD    004
    4-13   W7      Fission-product thermal spectrum factor.*
    14-23  SEPS    1.0E-03  Tolerance for MERC convergence.
    24-33  UPLTJ    1.01     Limiting factor for change of the recycle fraction per iteration.*

    Cards B-5 to 7 are currently not activated.

B-8 Transverse dimension factor (3X,E10.4).  Omit for sphere or 2-D synthesis.
    1-3    KARD    008
    4-13   FUDGE   Transverse dimension factor:
                  Cylinder - overall height, cm

---

## Page 38

Slab - product of second and third overall lengths, \( \text{cm}^2 \).

Cards B-9 to 13 specify the processing information. In the B-9 and B-10 series, one card is required for each material to be processed as a stream.

B-9 Processing data (3X,3I5).
1-3    KARD    009
4-8    J        Material number.
9-13   NTIME   Number of processing cycle times to be defined for material J (limit 10).
14-18  NPGEQ   Number of processing equations to be defined for material J (limit 10).

Card B-10 may be omitted if all times are in days.

B-10 Time units (3X,15,10A4).
1-3    KARD    010
4-8    J        Material number.
9-12   TUNITS(1) DAYS   The first time is the master cycle time which must be given in days.

Other fields identical. Enter units for processing times in order. Only the following entries are permitted:

SECS
MINS
HOUR
DAYS
YEAR

Card B-11 designates a series of cards, one for each processing time for each material stream on which time and cost information are entered. Cards may be omitted for times not being used, without changing the "number of times" on card B-9.

B-11 Processing cycle times (3X,2I3,2E10.4).
1-3    KARD    011
4-6    J        Material number.
7-9    NT       Time number.

---

## Page 39

4.21

10-19  GPTIME (J,NT)    Processing cycle time, in units specified on card B-10.* Enter full-capacity operating time, not calendar time.

20-29  WPCV(J, NT)    Processing cost factor, volume basis.* (Zero permitted.)

B-12 designates a series of cards, one for each processing equation, on which the times used in each equation are indicated by entering 1.0 in the proper positions.

B-12 Processing equations.* (3X,2I3,10F6.0).
  1-3    KARD    012
  4-6    J        Material number.
  7-9    K        Processing equation number.
Remaining ten fields identical. Enter 1.0 in each field corresponding to a cycle time to be used in the processing equation.
    (Time)
10-15   (1)
16-21   (2)
22-27   (3)
28-33   (4)
34-39   (5)
40-45   (6)
46-51   (7)
52-57   (8)
58-63   (9)
64-69   (10)

Card B-13 designates a series of cards, one for each processing equation, on which the group of nuclides to be treated by each equation may be given a keyword identification.

B-13 Processing nuclide group names (3X,2I3,3A4).
  1-3    KARD    013
  4-6    J        Material number.
  7-9    K        Number of the processing equation.
10-21   ROLPGE    Keyword name of the nuclide group to be treated by the equation.

---

## Page 40

Cards B-14 to 19 are currently not activated.
B-20 designates a series of cards, one for each material to be treated as a stream.
B-20 Stream data (3X,I3,4E10.4,I10,E10.4).
1-3    KARD    020
4-6    J        Material number.
7-16   SPIVEV   External volume, ft^3.*
        (J)      Not used
27-36  STP(J)   Holdup time in the processing plant, days.*
37-46  STR(J)   Operating time on reserve fuel, days.*
47-56  NWL(J)   0    Withdrawal option:
                  = 0 Fluid fuel
                  = 1 Solid fuel. (Note: The solid fuel option is currently not activated.)
57-66  XE21(J)  A fixed poison fraction (used for xenon).*
B-21 designates a series of cards, one for each group of contiguous nuclides for which information is identical, for which nonstandard values of the following data are to be entered. (Omit for nuclides for which standard values apply.)

<table>
  <tr>
    <th>Name</th>
    <th>Std. Value</th>
  </tr>
  <tr>
    <td>Fraction processed per cycle</td>
    <td>E(I,J)</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>Fraction removed in processing</td>
    <td>SCE(I,J)</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>Fraction recycle to same stream (J=JD)</td>
    <td>RCF(I,J,JD)</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>Fraction recycled to other streams (J≠JD)</td>
    <td>RCF(I,J,JD)</td>
    <td>0.0</td>
  </tr>
</table>

B-21 Removal and recycle data* (3X,I2,2I3,I1,2E8.4,I2,4E7.4).
1-3    KARD    021
4-5    J        Material number.
6-8    I        First nuclide for which data applies.
9-11   I1       Last nuclide for which data applies.
12     NESCE    E and SCE data control:
                  = 0 Use standard values.
                  = 1 Read values from following two fields.

---

## Page 41

13-20  DUM1      Enter E(I,J), fraction processed per cycle.
21-28  DUM2      Enter SCE(I,J), fraction removed, or lost in recycling.
29-30  NRCP      Recycle fraction control:
                = 0 Use standard values.
                = 1 Read from next four fields.
31-37  DUM(1)    Recycle fraction to material 1.
38-44  DUM(2)    Recycle fraction to material 2.
45-51  DUM(3)    Recycle fraction to material 3.
52-58  DUM(4)    Recycle fraction to material 4.

B-22 designates a series of cards, one for each principal nuclide in each material treated as a stream, on which the feed, atom density, and recycle options are entered. The options are listed in Table 4.5. Cards may be omitted for nuclides for which all data are zero.

B-22 Feed, atom density, and recycle options.* (3X,2I3,F7.3,I3,5X,3I5).
1-3    KARD      033
4-6    J         Material number.
7-9    I         ERC nuclide number.
10-16  Q(I,J)    Special feed rate or atom density specifications. See Table 4.5
17-19  IUM0
25-29  M655(I, J) Feed option (Q).
30-34  N(I,J)    Atom density option (N).
35-39  J655(I, J) Recycle option (J).

B-23 designates a series of cards, one for each principal nuclide, on which are entered data required for the material balance.

B-23 ERC material balance data (5X,7I5,2E10.3,2A4,I5).
1-3    KARD      025
4-6    I         ERC nuclide number.
7-9    IP(I,1)   Processing source nuclide number.*
10-12  IP(I,2)   Processing source nuclide number.
13-15  IT(I,1)   Transmutation source nuclide number.
16-18  IT(I,2)   Transmutation source nuclide number.

---

## Page 42

Table 4.5. Feed, Atom Density, and Recycle Options, Card B-22

<table>
  <tr>
    <th>Option Number</th>
    <th>Description</th>
  </tr>
  <tr>
    <td colspan="2"><b>Feed Options:</b></td>
  </tr>
  <tr>
    <td>0</td>
    <td>No feed.</td>
  </tr>
  <tr>
    <td>1</td>
    <td>Feed rate calculated by ERC to maintain the equilibrium or critical concentration.</td>
  </tr>
  <tr>
    <td>2</td>
    <td>Feed rate specified as input. Enter (kg/day) in the form ±0.yyyxx in columns 11-19, where xx is the exponent for the data yyy.</td>
  </tr>
  <tr>
    <td>3</td>
    <td>Feed rate proportional to the feed rate of another nuclide. Enter in the form txx.yyyzz in columns 10-19, where:<br>xx = the reference feed nuclide<br>±.yyyzz = the ratio of the feed rate of nuclide I to that of the reference feed nuclide.</td>
  </tr>
  <tr>
    <td colspan="2"><b>Atom Density Options:</b></td>
  </tr>
  <tr>
    <td>0</td>
    <td>Atom density held constant.</td>
  </tr>
  <tr>
    <td>1</td>
    <td>Equilibrium atom density calculated by ERC.</td>
  </tr>
  <tr>
    <td>2</td>
    <td>Critical atom density calculated by EPC. This option permitted for one nuclide only.</td>
  </tr>
  <tr>
    <td>3</td>
    <td>Atom density adjusted by ERC to keep reaction rate constant.</td>
  </tr>
  <tr>
    <td>4</td>
    <td>Special \(^{235}\)U option. Calculates the average atom density of \(^{238}\)U over the reactor lifetime for startup with \(^{235}\)U feed. Enter in the form txx.yyyzz in columns 10-19, where:<br>xx = the core lifetime, calendar years.<br>±.yyyzz = the ratio of \(^{238}\)U to \(^{235}\)U in the feed.<br>Refer to Eq. (A.32), Appendix A. Specific for \(^{235}\)U as ERC nuclide 5.</td>
  </tr>
  <tr>
    <td>5</td>
    <td>Specifies a pseudo-nuclide representing the loss of delayed neutrons.</td>
  </tr>
  <tr>
    <td>6</td>
    <td>Specifies a pseudo-nuclide for the fixed poison fraction.</td>
  </tr>
  <tr>
    <td>7</td>
    <td>Specifies a pseudo-nuclide representing the lumped fission products.</td>
  </tr>
</table>

---

## Page 43

Table 4.5 (contd)

<table>
  <tr>
    <th>Option Number</th>
    <th>Description</th>
  </tr>
  <tr>
    <td colspan="2">Recycle Fraction Options:</td>
  </tr>
  <tr>
    <td>0</td>
    <td>Recycle fractions held constant.</td>
  </tr>
  <tr>
    <td colspan="2">The following options allow ERC to calculate the recycle fractions for the fuel nuclides for a breeder reactor in which excess fuel may be produced for sale. In each case, any remaining fuel from materials 1, 2, and 3 is recycled to material 1.</td>
  </tr>
  <tr>
    <td>1</td>
    <td>Specifies the key nuclide for the sale of excess fuel, if any, based on the composition of material 1.</td>
  </tr>
  <tr>
    <td>2</td>
    <td>Specifies the key nuclide for the sale of excess fuel, if any, based on the mixed composition of materials 1, 2, and 3.</td>
  </tr>
  <tr>
    <td>3</td>
    <td>Specifies the key nuclide for the sale of excess fuel, if any, based on the composition of material 3.</td>
  </tr>
  <tr>
    <td>4</td>
    <td>Specifies the key nuclide for the sale of excess fuel, if any, based on the mixed composition of materials 2 and 3.</td>
  </tr>
  <tr>
    <td>5</td>
    <td>Specifies a nuclide to be sold in proportion to the key nuclide in option 1.</td>
  </tr>
  <tr>
    <td>6</td>
    <td>Specifies a nuclide to be sold in proportion to the key nuclide in option 2.</td>
  </tr>
  <tr>
    <td>7</td>
    <td>Specifies a nuclide to be sold in proportion to the key nuclide in option 3.</td>
  </tr>
  <tr>
    <td>8</td>
    <td>Specifies a nuclide to be sold in proportion to the key nuclide in option 4.</td>
  </tr>
</table>

---

## Page 44

19-21    ID(I,1)        Decay source nuclide number.
22-24    ID(I,2)        Decay source nuclide number.
25-34    AMASS(I)      Atomic mass of nuclide I.
35-44    AMBA(I)       Beta decay constant for nuclide I.
45-52    H6LL          Nuclide name.
53-55    NPGFNI(I)     Number of processing group.*
    B-24 designates a series of cards, one for each nuclide, in each material, for which cost data are assigned.
B-24 Value of materials (5X,2I3,3E10.4).
    1-3      KARD      024
    4-6      J         Material number.
    7-9      I         ERC nuclide number.
    10-19    W1(I,J)   Value of nuclide I in materials 1, 2, and 3 in the reactor system. The value assigned to nuclide I in material 1 is automatically assigned in materials 2 and 3 also.*
    20-29    W3(I,J)   Unit processing cost, $/kg (non-zero for weight-basis calculation only).*
    30-39    W4(I,J)   Processing unit capital cost factor (non-zero for capital cost basis calculation only).*
    40-49    W5(I,J)   Value of nuclide I in material J as feed material. Assign for each material.
    B-25 designates a series of cards, one for each nuclide for which an interest rate different from that entered on card B-3 is specified for the calculation of an inventory charge. Omit if none are different.
B-25 Interest rates (5X,I3,E10.4).
    1-3      KARD      025
    4-6      I         ERC nuclide number.
    7-16     W2(I)     Interest rate, fraction per year.
    Cards B-26 to 28 are currently not activated.

---

## Page 45

B-29 List fertile nuclides (3X,23I3).
  1-3    KARD    029
  4-6    L22NL
Remaining fields identical. Enter the ERC nuclide numbers designating the fertile nuclides for the breeding ratio calculation. Refer to Eq. (A.37), Appendix A.
B-30 List fissile precursors (3X,23I3).
  1-3    KARD    030
  4-6    L22N2
Remaining fields identical. Enter the ERC nuclide numbers of fissile precursors, for example, \(^{233}\)Pa.
B-31 List fissile nuclides for breeding ratio (3X,23I3).
  1-3    KARD    031
  4-6    L22D
Remaining fields identical. Enter the ERC nuclide numbers designating the fissile nuclides for the breeding ratio calculation.
B-32 List fissile nuclide for mean eta (3X,23I3).
  1-3    KARD    032
  4-6    L23D
Remaining fields identical. Enter the ERC nuclide numbers designating the fissile nuclides for the mean eta calculation. Refer to Eq. (A.38), Appendix A.
B-33 List fissile nuclides and precursors for inventory (3X,23I3).
  1-3    KARD    033
  4-6    L29N
Remaining fields identical. Enter the ERC nuclide numbers designating the fissile nuclides and precursors for the fissile inventory calculation. Refer to Eq. (A.45), Appendix A.
B-34 List fissile nuclides and precursors for processing loss (3X,23I3).
  1-3    KARD    034
  4-6    L30N
Remaining fields identical. Enter the ERC nuclide numbers designating the fissile nuclides and precursors for the processing loss calculation (numerator). Refer to Eq. (A.46), Appendix A.

---

## Page 46

B-35 List fissile nuclides for processing loss (3X,23I3).
  1-3    KARD    035
  4-6    L30D
  Remaining fields identical. Enter the ERC nuclide numbers designating the fissile nuclides (only) for the processing loss calculation (denominator).
  Card B-36 is currently not activated.
B-37 List fissile nuclides for fixed poison fraction (3X,23I3).
  1-3    KARD    037
  4-6    N21L
  Remaining fields identical. Enter the ERC nuclide numbers designating the fissile nuclides (only) for the fixed poison-fraction calculation. Refer to Eq. (A.34), Appendix A.
B-38 Blank card. This ends ERC data Section B.

---

## Page 47

Section C. Fission Product and Delayed Neutron Data

This section contains the fission yields, two-group cross sections, and transmutation and decay chain data for up to 200 fission-product nuclides. It is referred to as permanent data, because, once set up, it may be used for the calculation of any thermal reactor. However, the processing group number has been superimposed on the permanent data in this section, and this would be expected to change with the processing method employed. Finally, the last six cards in this section contain the data for six groups of delayed neutron precursors.

C-1 Fissionable nuclide correspondence (6I3).
Fields may be left blank for nuclides not being used. Specific for ERC numbers in the range of 1 to 13.

1-3   NFPYS(1)        ERC nuclide number for \(^{232}\)Th.
4-6   NFPYS(2)        ERC nuclide number for \(^{233}\)U.
7-9   NFPYS(3)        ERC nuclide number for \(^{235}\)U.
10-12 NFPYS(4)        ERC nuclide number for \(^{238}\)U.
13-15 NFPYS(5)        ERC nuclide number for \(^{239}\)Pu.
16-18 NFPYS(6)        ERC nuclide number for \(^{241}\)Pu.

C-2 designates a group of up to 200 cards, one for each fission-product nuclide. End the fission-product data with a blank card.

Fission-product permanent data (5I3,E9.1,8E6.1,2A4,T80,II1).

1-3   I                ERC nuclide number (starting with 5I).
4-6   IT1              Transmutation source nuclide number.
7-9   IT2              Transmutation source nuclide number.
10-12 ID1              Decay source nuclide number.
13-15 ID2              Decay source nuclide number.
16-24 BDECAY           Beta decay constant.
25-30 SA2200           Absorption cross section (2200 m/sec).
31-36 RESINT           Resonance integral.
37-42 YT(1)            Fission yield from \(^{232}\)Th.
43-48 YT(2)            Fission yield from \(^{233}\)U.
49-54 YT(3)            Fission yield from \(^{235}\)U.
55-60 YT(4)            Fission yield from \(^{238}\)U.

---

## Page 48

4.30

61-66    YT(5)        Fission yield from \(^{239}\)Pu.
67-72    YT(6)        Fission yield from \(^{241}\)Pu.
73-79    H0LL        Nuclide name.
80       MPG          Processing group number.

C-3 designates a group of six cards, one for each delayed neutron group.

C-3 Delayed neutron data (I2,7E10.4).

1-2      I            Delayed neutron group.
3-12     AMA3(I)      Decay constant.
13-22    YT(1)        Delayed neutron fraction for \(^{232}\)Th.
23-32    YT(2)        Delayed neutron fraction for \(^{233}\)U.
33-42    YT(3)        Delayed neutron fraction for \(^{235}\)U.
43-52    YT(4)        Delayed neutron fraction for \(^{236}\)U.
53-62    YT(5)        Delayed neutron fraction for \(^{239}\)Pu.
63-72    YT(6)        Delayed neutron fraction for \(^{241}\)Pu.

This ends data Section C. It is the end of the data for running a single case; that is, when the optimization or variables specified options are not required.

---

## Page 49

Section D. OPTI

The data for optimization or for the variables specified option are entered in this section. When these options are not required, this section may be omitted.

The coefficients for the standard terms of the objective function are entered on card D-1. The value of each coefficient determines the weight of each objective in the optimization. Terms that need not be considered in a particular optimization may be given zero coefficients.

D-1 Objective function coefficients.* (7E10.4).
  1-10   \( \phi_{BC1} \)   Coefficient for breeding ratio.
  11-20  \( \phi_{BC2} \)   Coefficient for fuel yield.
  21-30  \( \phi_{BC3} \)   Coefficient for reciprocal of fuel-cycle cost.
  31-40  \( \phi_{BC4} \)   Coefficient for reciprocal of fuel specific inventory.
  41-50  \( \phi_{BC5} \)   Coefficient for the group one (damage) fast flux factor.
  51-60  \( \phi_{BC6} \)   Coefficient for the conservation coefficient.
  61-70  \( \phi_{BC7} \)   Coefficient for the reciprocal of discounted fuel cost (from HISTRY).

D-2 Allowable flux (E10.4).
  1-10   FLXALW   The allowable group 1 (fast) flux. Must be none-zero if the coefficient of the flux factor (card D-1) is non-zero.

Cards D-3 to 5 form a set; one such set is required for each variables-specified case. The independent variables which may be specified (that is, assigned fixed values) or optimized are given in Table 4.6. They include region thicknesses, the volume fractions of each material in each superregion, the locations of region boundaries, processing cycle times, and the time at which feeds may be switched in a HISTRY cycle.

---

## Page 50

Table 4.6. Types of Variables

<table>
  <tr>
    <th>Description</th>
    <th>Type Number</th>
    <th colspan="3">Indices</th>
  </tr>
  <tr>
    <th></th>
    <th></th>
    <th>1</th>
    <th>2</th>
    <th>3</th>
  </tr>
  <tr>
    <td>Region thickness</td>
    <td>1</td>
    <td>Region</td>
    <td>Dimension</td>
    <td>None</td>
  </tr>
  <tr>
    <td>Volume fraction</td>
    <td>2</td>
    <td>Material</td>
    <td>Super region</td>
    <td>None</td>
  </tr>
  <tr>
    <td>Boundary<sup>a</sup></td>
    <td>9</td>
    <td>Region</td>
    <td>Dimension</td>
    <td>None</td>
  </tr>
  <tr>
    <td>Processing cycle time</td>
    <td>10</td>
    <td>Material</td>
    <td>Time number</td>
    <td>None</td>
  </tr>
  <tr>
    <td>Feed switch time</td>
    <td>11</td>
    <td>None</td>
    <td></td>
    <td></td>
  </tr>
</table>

<sup>a</sup>Omit cards D-3 to 5 for optimization.

D-3 Number of variables (2I5).
  1-5 NVSFC      Case number.
  6-10 NVAR      Number of variables specified for given case.

D-4 Case information (I5,E10.4,I5).
  1-5 MAX35      MERC iteration limit for case.
  6-15 HELP      Factor by which all convergence criteria are multiplied for case.
  16-20 NSET     Control of initial flux, fission density distribution, and atom densities:
                 = 0 Taken from previous case
                 > 0 Taken from base case.

D-5 designates a group of cards, one for each variable whose value is to be changed from the preceding case. The number of cards in this group must equal NVAR on card D-3.

Note: A card "D-9, optimization variable" is compatible in format and may be used as a D-5 card. The fields containing optimization information are not read at this point.

---

## Page 51

D-5 Specified variable (4I3,10X,E10.4,4OX,2A4).
  1-3   ITYPE(I)           Variable type number (see Table 4.6).
  4-6   INDX1(I)           First subscript.
  7-9   INDX2(I)           Second subscript.
 10-12  INDX3(I)           Third subscript, if any.
 23-32  XB(I)              Specified value for variable.
 73-80  H016PT             Name of variable.
    End the variables-specified data with a blank card. This ends the data deck for a variables-specified run.

D-6 Number of OPTI cycles (I3).
  1-3   MAXCYC             10    Maximum number of optimization cycles (gradient projections).*

D-7 OPTI control (3I5,B5.0,5E10.4).
  1-5   N                  Number of OPTI variables.*
  6-10  KNTVEC             -1    Vector count for parallel tangent acceleration method.
                                 = -1 New case. (No other options activated)
 11-15  NH01D              0     Number of cycles a variable is held at a limit (zero permitted).*
 16-20  CMK                +1.0  Ascent/descent control.
                                 = -1.0 to maximize objective function
                                 = -1.0 to minimize objective function
 21-30  ALPHA              0.05  Fraction of range each variable is moved to calculate derivatives.
 31-40  BETA               0.10  Fraction of range that the controlling variable is moved in the initial step along a vector.
 41-50  SF1                1.1   Step factor by which BETA is multiplied after each successful step.
 51-60  EPS                0.0005 Step tolerance; a lower limit on the fractional improvement in the objective function required for a step to be considered successful.

---

## Page 52

61-70 PER 0.003 Cycle tolerance; a lower limit on the fractional improvement in the objective function per cycle required for continuation of the optimization.

D-8 OPTII control (I5,2E10.4,I5).
1-5 NORED Bypass the reduced-step option:
= 1 Yes
= 0 No
6-15 REDAB 2.0 Factor by which ALPHA and BETA are reduced in the reduced-step option.
16-25 ALPLIM 0.02 Minimum ALPHA permitted.*
26-30 KAFLSM 0 Activate end-effect option 1. Ridge-analysis factor reduced when derivative is negative.*
= 1 Yes
= 0 No
31-35 INTV 0 Activate end-effect option 2. Variables with negative derivatives restrained after an unsuccessful first step. Interval scan omitted.
= 1 No
= 0 Yes

D-9 designates a group of cards, one for each variable, on which the starting value and range are entered. The number of cards in this group must equal N on card D-7.

D-9 Optimization variable* (4I3,3E10.4,25X,F5.0,2A4).
1-3 ITYPE(I) Variable type number. (Refer to Table 4.6).
4-6 INDX1(I) First subscript.
7-9 INDX2(I) Second subscript.
10-12 INDX3(I) Third subscript, if any.
13-22 XL(I) Minimum value (lower limit of range).
23-32 XB(I) Initial value.
33-42 XH(I) Maximum value (upper limit of range).

---

## Page 53

68-72    SLEFAC    1.0    Initial value of ridge-analysis factor.
           (I)                        Must be non-zero and not greater than
                                         1.0.  Usually 1.0.
This ends the ROD data for an optimization run.
This ends the input description.

---

## Page 54

5.1

CHAPTER 5

DISCUSSION OF INPUT

Many of the features of ROD require more exposition than is appropriate for the preceding section, "Description of Input". Such items, which have been marked with asterisks in the description, are discussed in this section. Each discussion is keyed to the appropriate input card number.

A-12 Convergence Information

Refer to card A-12 for a discussion of the convergence criteria.

A-18 HISTORY Control Information

Converter-breeder option. At the beginning of a batch processing cycle, a converter reactor may have a temporary excess of fissile material, because fission-product poisoning has been reduced to zero and fissile material (e.g., \(^{233}\mathrm{U}\)) may be available from precursors (e.g., \(^{233}\mathrm{Pa}\)) produced in the previous cycle. HISTORY normally "sells" any excess fissile material. The converter-breeder option provides the following alternatives, which apply when \(k_{\text{eff}}\) exceeds 1.0:

1. Shut off the criticality search. This allows the excess fissile to be retained in the system, thus delaying the point at which fissile feed must again be resumed. This expedient introduces a small error in the fissile balance, (because \(k_{\text{eff}}\) is greater than 1.0) but may be the best alternative when \(k_{\text{eff}}\) only slightly exceeds 1.0 for a short time.

2. Withdraw feed in the criticality search. Note, however, that it is usually not practical to withdraw feed from an actual reactor.

3. Withdraw, in the criticality search, uranium nuclides in the proportions present in the fuel stream. This simulates withholding some of the uranium separated from the fuel at the end of a cycle, and feeding it back as needed during the following cycle, before resuming normal feed. The simulation is imperfect in that the instantaneous fuel composition is used rather than the composition at the end of the cycle. This alternative is recommended when considerable excess fuel is available at the beginning of a cycle.

---

## Page 55

5.2

Second feed. For reactors with plutonium feed, where uranium is recovered at the end of a cycle but plutonium is not, there is an advantage in switching to a uranium feed near the end of the cycle. To activate this option, enter the time in the cycle at which the feed is to be switched and specify the ERC number of the key nuclide of the second feed (e.g., 5, for \( ^{235}\mathrm{U} \), for enriched uranium as second feed). Also specify the feed fractions for the second feed on cards A-21 to 34.

A-19 HISTRY Data

Frequency of output. The frequency of output is determined by specifying the number of timesteps in a data storage interval. A frequency of once or twice a year is adequate for most of a typical cycle. However, the fuel composition usually changes rapidly at the beginning of a cycle, and the program provides for 12 times the normal frequency of output at the beginning of a cycle, that is, data once or twice a month. SHIFT specifies the total number of printouts at the higher frequency (starting with the first at time zero).

Fertile buildup option. Certain fuel cycles are characterized by a fissile inventory which starts at a high level and decreases. One then has the option of starting with a lower fissile and fertile inventory and adding fertile material with time instead of removing fissile. To exercise this option, specify the final fertile atom-density desired as THMX, and enter a smaller atom-density for the initial value.

A-19.1 HISTRY Carrier Cost Control Information

Fuel carrier cost data are usually part of the ERC input. The carrier cost in HISTRY is calculated from the ratio, carrier cost per kilogram of thorium purchased, which is calculated from ERC data as follows:

\[
\text{SCR} = \frac{\sum_{I=1,NS}^{M=\text{NSC}(I)} (\text{SI}(M,1)*\text{WL}(M,1))}{\text{SI}(1,1)} + \text{WL}(1,1)
\]

where

SCR = the carrier cost ratio,

---

## Page 56

SI(M,1) = the inventory of carrier nuclide M in material 1,
SI(1,1) = the inventory of thorium in material 1,
WL(I,1) = the cost per kilogram assigned to each nuclide,
NSC(I) = the ERC numbers of the carrier nuclides specified on card A-19.1.

A-21 HISTRY Nuclide Information

The HISTRY subprogram is set up for a specific configuration of the ERC data as follows:

Nuclides 1 to 12 in order are: \(^{232}\)Th, \(^{233}\)Pa, \(^{235}\)U, \(^{234}\)U, \(^{235}\)U, \(^{236}\)U, \(^{237}\)U, \(^{238}\)U, \(^{239}\)Pu, \(^{240}\)Pu, \(^{241}\)Pu, and \(^{242}\)Pu.

HISTRY nuclide 13, fixed absorbers, corresponds to the summation of ERC nuclides 13 to 50, except 25.

HISTORY nuclide 14, fission products, corresponds to the summation of ERC nuclides 25 (lumped fission products), 229 (\(^{149}\)Sm), and 231 (\(^{151}\)Sm).

A-35 Atom Densities by Material

By convention, the fuel stream is material 1, the fertile stream, if any, is material 2, and the moderator, if any, is the last material specified.

A-36 Super Region Subregion Correspondence

The "super region" was conceived as a convenient method of indicating the distribution of materials (that is, the volume fractions) in regions of the 2-D reactor that do not lie on one of the calculational axes. It is convenient to assign subregions of identical composition the same super region number. (The same form of data is followed for a 1-D reactor, although the form then has no special utility.)

A-41 Group Structure

When only one thermal group is indicated, the upscatter treatment is shut off. We have noted that the use of multiple thermal groups with upscatter, although valuable in certain cases, results in increased running time by a factor of 2 or more.

---

## Page 57

A-42,43 MODRIC Convergence and Search Information

A certain balance in the convergence requirements of the various sections of the code is essential to the efficient functioning of ROD. It is convenient to use EPSL, the tolerance for \( k_{\text{eff}} \), as a reference. Experience has shown that the ratio of the value of a given convergence criterion to that selected for EPSL should be about as indicated in Table 5.1. The recommended absolute value of EPSL of \( 1.0 \times 10^{-4} \) is adequate for most single or "variables specified" cases, and gives results for the breeding ratio and fissile inventory consistent to about one part per thousand. It is sometimes necessary to tighten the convergence criteria for difficult optimization problems, because the direction of the optimization depends on the ratio of the results of two very similar cases, and therefore may be very sensitive to slight imprecision in the individual cases.

Table 5.1. Recommended Balance Among Convergence Criteria

<table>
  <tr>
    <th>Input Card Number</th>
    <th>Name</th>
    <th>Description</th>
    <th>Recommended Ratio to EPSL</th>
  </tr>
  <tr>
    <td>A-43</td>
    <td>EPSL</td>
    <td>Tolerance for \( k_{\text{eff}} \)</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>A-42</td>
    <td>EPS1</td>
    <td>Convergence on \( k_{\text{eff}} \)</td>
    <td>0.3</td>
  </tr>
  <tr>
    <td>A-42</td>
    <td>EPS2</td>
    <td>Convergence on fission density</td>
    <td>3.0</td>
  </tr>
  <tr>
    <td>A-12</td>
    <td>CT6L</td>
    <td>Tolerance, upscatter acceleration</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>A-12</td>
    <td>CDELT</td>
    <td>Convergence, upscatter acceleration</td>
    <td>0.1</td>
  </tr>
  <tr>
    <td>B-2</td>
    <td>C6NVEG</td>
    <td>Convergence, ERC atom densities</td>
    <td>1.0</td>
  </tr>
  <tr>
    <td>B-4</td>
    <td>SEPS</td>
    <td>Tolerance, MERC balance</td>
    <td>10.0</td>
  </tr>
</table>

The balance between tightness of convergence and the running time is critical for optimizations. When the convergence criteria are set tight enough (say, \( 10^{-5} \) for EPSL) to get very precise derivative calculations, the running times become long. If set too loose (say, \( 10^{-3} \) for EPSL) the derivative calculations may become so imprecise as to direct an optimization

---

## Page 58

vector in a false direction. Optimizations usually run most efficiently at moderately tight convergence (near \( 10^{-4} \) for EPSL).

Two "tricks" are employed in ROD to save running time (refer to card A-12). We have found that optimization runs can be made efficiently with relatively looser convergence when the convergence is tighter for the rare case. This gives a firm starting flux distribution for the first optimization case, whereas otherwise the flux distribution may tend to change over the first few cases even though the convergence criteria are satisfied. The other trick is to loosen the convergence slightly for the first MERC iteration, since it is wasteful for the diffusion calculation to be tightly converged until it has received a set of altered concentrations from ERC. To accommodate this provision, and to prevent MERC from stopping with a fortuitous balance while MODRIC and ERC are not converged, the program requires a minimum of two MERC iterations per case.

A-43 MODRIC Search Information

The value of dC/dk, the ratio of change in composition to change in \( k_{eff}' \) is highly dependent on the reactor composition. The best guide for selecting an initial value is to look at the final value calculated in a similar case (given as CPI in the output).

A-44 Criticality Search Nuclides

It is usually more efficient to specify as search nuclides all the nuclides in the fissile chain rather than just the main fuel nuclide. Specifically, those nuclides whose concentrations tend to vary with the concentration of the fuel nuclide should be included as search nuclides, while those nuclides which tend to reach an equilibrium concentration independent of the fuel nuclide should not be included. If such "independent" nuclides are treated as search nuclides, they tend to cause the calculation to oscillate between MCDRIC and ERC. Suspect this effect if more than three MERC iterations are required for convergence.

A-45 Two-Dimensional Synthesis Information

The two-dimensional synthesis is described in Chapter 7, p. 7.6.

By convention, for a 2-D synthesis in cylindrical geometry, dimension 1 is axial and dimension 2 is radial.

---

## Page 59

5.6

In the 2-D synthesis, there is a provision for adjusting the flux in the core to take into account neutrons which leave the core in the transverse direction. The region specified as "core" can only be the center region of the reactor. The computed net flow of neutrons out of this region (by group) determines a buckling for the calculation of transverse "leakage" in the other dimension. The leakage neutrons may be distributed in proportion to the absorptions in as many regions as may be desired. These are the "transverse leakage distribution" regions and should always include the core region.

A-46 Region Information

A reasonable number of mesh spaces per region might range from 5 for a small region to 50 for a large region. Avoid large differences in the size of a mesh interval from one region to the next. The running time is not very sensitive to the number of mesh spaces, and is moderately affected by the number of regions.

The fission-density distribution is calculated over all regions specified as containing fissile material.

A-48 and 50 Shell Thicknesses and Attenuation Coefficients

If desired, regions may be separated by "shells" in which the neutron current may be attenuated (refer to Appendix B).

A-52 Buckling Option 1

This option calculates the buckling by group and region from the equations:

Slab:

\[
B^2 = \left( \frac{\pi}{y + \gamma D} \right)^2 + \left( \frac{\pi}{z + \gamma D} \right)^2
\]

Cylinder:

\[
B^2 = \left( \frac{\pi}{h + D} \right)^2 ,
\]

where

y, z, h = perpendicular dimensions of the reactor,

---

## Page 60

\[
\gamma = \text{constant for calculating the extrapolation distance,}
\]
\[
D = \text{diffusion coefficient, a function of group and region.}
\]

A-55 MODRIC-ERC Nuclide Number Correspondence

The fissionable nuclides (for which fission yields are given on card C-2) must be assigned ERC nuclide numbers in the range 1 to 13.

A-58 Cross-Section Set Assignment

For many calculations the use of a single cross-section set weighted for the average flux-spectrum is adequate. However, for cases in which the flux-spectrum effects are different in different regions of the reactor, cross sections appropriate to the various spectra can be prepared and assigned to the different regions.

B-1 ERC Data

A "MERC iteration" is one pass through MODRIC and ERC. Typically two or three MERC iterations are required for convergence. Normally, output is obtained for only the final iteration. For the purpose of code development, some of the ERC and HISTORY output may be obtained each iteration.

The fission-product reference element must correspond to an artificial element in MODRIC which has cross sections for a 1/v absorber with \( c_a^{2200} = 1.0 \).

Some of the important fission products (e.g., \( ^{149}\mathrm{Sm} \)) may be included explicitly in the multigroup diffusion calculation, if desired. To do this, select fission product option 2, list the nuclides in the MODRIC-ERC correspondence table, and include them on the cross-section tape. Such nuclides are edited separately by material in the second part of the ERC output table (output option 7), but are included in the lumped fission products in the preceding summary neutron balance.

Base-case only option. When this option is specified the program will stop after running the base case (case zero) even when the data deck is otherwise set up for the optimization or variables-specified options. It may be used to check the base case before proceeding with, say, a long optimization run.

---

## Page 61

The processing study option substitutes a more sophisticated fission-product treatment for that normally used in ERC. It is described in Appendix D.

Three processing cost options are available (refer to card B-24). For molten-salt reactors, the processing cost depends mainly on the volume of salt stream processed, and is, therefore, usually calculated on the "volume basis."

B-2 ERC Convergence and Other Data

The atom-density damping/forcing coefficient is a factor by which the calculated change in atom density per iteration is multiplied. It is usually set less than 1.0 to dampen cycling of the atom densities from iteration to iteration.

The limit on the change in atom density permitted per iteration is used to help prevent cycling and to prevent atom densities from becoming negative. The limit is in effect for each ERC iteration after the first.

The plant factor is defined as the anticipated energy production as a fraction of the energy that would be produced if the plant were operated continuously at full power.

B-3 ERC Residence Times and Other Data

The capital cost of a processing plant is assumed to be proportional to its capacity raised to a fractional power called the scaling factor.

B-4 Tolerance for MERC Convergence and Other Data

The fission-product thermal spectrum factor is defined as follows:

\[
W = \frac{1}{\Delta u_f \frac{\pi}{4} \left( \frac{298}{T + 273} \right)}
\]

where

\[
\Delta u_f = \text{lethargy width of fast energy groups,}
\]
\[
T = \text{temperature, } ^\circ\text{C.}
\]

The limiting factor for change of the recycle fraction is used to dampen oscillations in ERC, and is applied in each iteration after the first.

---

## Page 62

B-11 Processing Cycle Times

A processing cycle time is the time required to process one system volume of a material. Processing may consist of several steps, and each step can have its own cycle time. Usually the cost of processing can be related to one or two main steps, and these may have a processing cost factor, volume basis, assigned to them, as follows:

\[
PCV_{n,j} = U_{n,j} \frac{t}{n,j}^{(1-SF)},
\]

where
PCV = processing cost factor, volume basis,
n = number of processing cycle time associated with a given processing step,
j = material number,
U = unit processing cost, dollars per cubic foot of material j, for processing step n in a reference plant,
t = throughput, cubic feet of material j processed per day in step n in the reference plant,
SF = scaling factor. The capital cost of a processing plant is assumed to be proportional to its capacity raised to a fractional power, the scaling factor.
Processing cycle time 1 is used as a reference cycle time for calculating the material holdup in the processing plant. Refer to Eq. (A.40), Appendix A.

B-12 Processing Equations

The removal rate of any nuclide in ERC is calculated for each material stream by the processing equation to which it is assigned. The removal rate is calculated from the cycle times for the processing steps in which it is removed. The cycle times that apply to each group equation are indicated on the processing equation card by entering a 1.0 in the position corresponding to the number of each cycle time. For example, if the nuclides in processing group one are removed from material one in processing steps 2 and 4, the card for material one processing equation one should

---

## Page 63

have 1.0 entered in fields 2 (col. 16-21) and 4 (col. 28-33), which correspond to cycle times 2 and 4; the other fields are left blank.

B-20 Stream Data

The code calculates the volume of each material in the reactor core. However, in a circulating-fuel reactor, a considerable volume of the fuel stream is outside the core in piping and heat exchangers. To allow the code to calculate the true reactor inventories and inventory costs, the amount of such external volume for each stream may be entered here.

In addition, if the stream is processed, the holdup time in the processing plant may be entered. The volume of the holdup is then calculated as a function of the reactor volume and the ratio of the holdup time to the reference processing cycle time (processing cycle time 1).

Reserve fuel. If the reactor requires a fissile feed, a fuel reserve sufficient to feed the reactor for some period of time may be included in the inventory. This is calculated from the net burnup (burnup less production) of the feed nuclide (see Eq. A.43, Appendix A.

Fixed poison fraction. The strong fission-product poison \(^{135}\)Xe may be treated as a special case in molten-salt reactors. It is insoluble in the salt, and is either removed by gas stripping or is absorbed by the graphite moderator. Its true removal efficiency is not easily determined. The problem has been side-stepped by assigning a removal efficiency of 1.0 to the gas-stripping process, and adding a fixed poison-fraction to allow for the holdup of xenon in the moderator.

B-21 Removal and Recycle Data

The "removal efficiency" in processing may be defined as the product of E, the fraction processed per cycle, and SCE, the fraction removed (or lost, for nuclides which are recycled). Normally the removal efficiency is 1.0, and E and SCE are automatically assigned the value of 1.0. This value is not appropriate for all nuclides, however, and other values may be assigned on cards B-21. Some examples are:

(a) Nuclides which are recycled (either back to the stream from which they were removed, or to another stream) such as the uranium nuclides.

---

## Page 64

They may be assigned an SCE of 0.0, or a small non-zero value representing the fraction lost per cycle in processing.

(b) Nuclides which are only partially removed by processing. An appropriate removal fraction may be assigned.

(c) Nuclides which are removed in smaller side streams taken from another processing step. They may be assigned the appropriate processing fraction. (Alternatively, such nuclides may be placed in separate processing groups, to which independent processing cycle times can be assigned.)

(d) To simulate batch processing. E values greater than 1.0 may be assigned to groups of fission products to simulate the greater removal in batch processing compared to continuous processing for the same cycle time. E values less than 1.0 may be assigned to nuclides such as the plutoniums, when, because of decreasing concentrations during a cycle, their removal at the end of a batch cycle is less than would be obtained by continuous removal (based on their average concentrations and the average carrier discard rate).

Recycle fraction. Any nuclide which, wholly or partially, is not removed in processing, presumably remains in its original stream and is returned to the reactor. In the calculation this is considered recycle to the same stream, and the recycle fraction for a stream to itself is automatically set at 1.0. Similarly, the recycle fraction from one stream to another stream is automatically set at 0.0.

Sometimes it is essential to recycle certain nuclides from one stream to another, as in the case of a reactor with a separate fertile stream, or blanket. The key to the high performance of such reactors is in the transfer of the fissile material bred in the fertile stream to a fuel stream. Nuclides to be so transferred must be assigned ERC nuclide numbers in the range 1 to 25, and their recycle fractions set appropriately on cards B-21. The permitted values for the recycle fractions are 1.0 and 0.0. The lumped fission products may not be transferred.

B-22 Feed, Atom-Density, and Recycle Options

ERC works best when one nuclide, usually the most important fuel nuclide, is selected as the "key nuclide" for these options. It is normally assigned feed option 1, atom-density option 2, and one of the

---

## Page 65

recycle key-nuclide options 1 to 4. It is also usually a criticality-search nuclide in MODRIC. This selection allows MERC to either feed or sell the key nuclide, as required, as MERC converges on a solution.

For a reactor with a breeding ratio near 1.0, we might wish to sell one nuclide if the reactor were a breeder, and feed another nuclide if it were not. In theory, MERC could do this, but in practice, because of imbalance in ERC, it may sell one fuel nuclide while feeding the other. We recommend that a preliminary case be run to determine the breeding ratio, and the key nuclide then be selected accordingly.

When the HISTRY option is used, atom-density option 2 (criticality) may be specified for the key nuclide, but option 0 should be specified for the other nuclides in the fertile-fissile chain. This will hold the atom densities fixed in ERC at the time-averaged values obtained from HISTRY.

B-23 ERC Material-Balance Data

Any nuclide for which one of the non-zero recycle options was specified (card B-22) must be specified as its own processing source. In addition, \(^{233}\)Pa should be specified as a processing source for \(^{233}\)U, assuming that \(^{233}\)U formed by the decay of \(^{233}\)Pa in the processing plant is returned to the reactor. The processing group number determines the processing equation applied to a given nuclide in each material. Note that the processing equations are material-dependent while the processing group assignments are not. The number of processing groups is limited to ten. The reference processing cycle time is applied to all nuclides for which no processing group number is specified.

B-24 Value of Materials

The value of each material may be specified (for the purpose of computing inventory and replacement costs) by assigning a value to one or more nuclides in that material. A different value may be assigned to a nuclide in the system from the value assigned to the same nuclide as feed material. This allows, for example, that \(^{235}\)U be assigned a higher value as feed material than as a part of the fuel stream, where it is contaminated with \(^{236}\)U.

---

## Page 66

Three options are available for computing processing costs. One, based on the volume of material processed, has already been discussed. The others are the weight-basis option, based on the weight of some nuclide or nuclides processed, and the capital-cost-basis option, based on the unit capital cost of the processing plant. (Refer to Eq. A.60, Appendix A). The options are selected merely by making the appropriate coefficient non-zero.

The processing unit-capital-cost factor is defined, for a reference processing plant, as follows:

\[
U = \frac{(C)(i)}{Q^s},
\]

where
U = unit capital cost factor,
C = capital investment, $,
i = interest rate,
Q = throughput of nuclide I, kg/day,
s = scaling factor (refer to card B-3).

D-1 Objective-Function Coefficients

The standard equation for the objective function is:

\[
O = aB + bY + c/M + d/I + eF + fC + g/D,
\]

where
O = objective function,
a,b,c,d,e,f,g = coefficients,
B = breeding ratio,
Y = fuel yield, percent of fissile inventory per year,
M = fuel-cycle cost, mills/kwhr,
I = specific inventory, kg fissile/MW(thermal),
F = flux factor,

\[
- \frac{F_a - F_m}{10^{14}}
\]

F_a = allowable group-1 flux; input on card D-2,

---

## Page 67

\[
F_m = \text{a maximum group-1 point flux in the core, calculated in MERC.}
\]
When \((F_a - F_m) \geq 0\), F is set to zero.

\[
C = \text{conservation coefficient,}
\]
\[
\frac{100(B-1)}{I^2},
\]
D = discounted fuel cost (from HISTORY), in mills/kwhr.

D-2 Allowable Flux

The allowable group-1 flux may be specified as required to limit the fast-neutron damage to the materials in the core. Whenever the allowable flux is exceeded, the flux factor, a negative term, reduces the value of the objective function. The net effect is to shift the optimum to that set of conditions which gives the highest performance consistent with a peak flux exceeding the allowable flux by some margin which depends on the relative weight given the flux factor.

D-6 Number of OPTI Cycles

The number of OPTI cycles (gradient projections) should be set to stop the run before the running-time limit is exceeded. An OPTI cycle, or gradient projection, consists of the calculation of derivatives to determine a gradient vector, the taking of steps along the vector, and the calculation of the maximum of the objective function along the vector. When a run is stopped in the middle of a cycle, the information generated for that cycle is wasted. Specifying zero as the number of cycles will halt the calculation at the end of the base case.

D-7 OPTI Control

Although 20 OPTI variables are allowed, there are good reasons for holding the number of variables as small as possible. The most obvious is to save running time. Less obvious but perhaps more important is a certain decrease in precision as the number of variables is increased. This may be explained as follows: As steps are taken along a vector, we can think of the variables one by one reaching their optimum values

---

## Page 68

and continuing on beyond, until the variables beyond their optima are balanced by those that have not reached their optima, and the objective function reaches its maximum. The greater the number of variables, the more likely that some of them will stop at some distance from their true optima. This effect can be countered by tightening the convergence criteria and reducing the step size, but, of course, at the expense of increasing the running time.

When a variable reaches one of its limiting values, it may be held there for any specified number of optimization cycles. During these cycles, no derivative is calculated for the held variable and it does not affect the size of step of the other variables.

D-8 OPTT Control

The minimum ALPHA is the mechanism which halts the step-reduction procedure. If a step reduction would result in an ALPHA less than the minimum, the reduction is not permitted and the optimization is terminated. The minimum ALPHA determines the "fineness" to which the optimum is located. In reactor calculations there is little incentive to locate the optimum with great precision, and the step reduction is often bypassed, or held to one reduction by the choice of minimum ALPHA.

End-effect options. The end-effect is described in Chapter 7, p.7.15. End-effect option 1 applies a reduction in the ridge-analysis factor whenever the derivative is negative, as well as whenever it changes sign. When this option is used, it may be advantageous to select initial values for the variables such that the initial derivatives are likely to be positive.

End-effect option 2 is applied only after a normal first step has been unsuccessful. This must occur at least once at the end of every optimization. The variables with negative derivatives are then restrained (by a factor of 0.01) and steps are started along a vector determined essentially by the positive derivatives. The interval scan is omitted. Often, successful steps can be taken along the new vector. In general, we recommend the activation of end-effect option 2.

---

## Page 69

D-9 Optimization Variable

The sensitivity of an optimization to a given variable is influenced by the range assigned that variable. The step factors ALPHA and BETA are defined as fractional factors of the range; therefore, when the range is large, the steps will be large and the resulting change in the objective function is likely to be large. The optimization works best when the change in the objective function is about the same for each variable — that is, when the "derivatives" are of roughly the same magnitude. Often this is not the case. When the optimization is dominated by one or two variables, the "ridge effect" may result; that is, the path of the optimization jumps back and forth across a "ridge" as the value of the dominant variable is alternately too high and too low. The "parallel tangent" and "ridge-analysis" techniques are used in OPTI to get around the ridge effect (see Chapter 7), but the optimization must run several cycles to accumulate the information required for these techniques. When the user knows from experience that a given variable will tend to dominate, the sensitivity of the optimization to this variable can be reduced by giving it a small range compared to the range of other variables. However, a small range is not always practical. The range should be large enough to include, with high probability, the optimum value of the variable (otherwise the entire run could be wasted). When the range cannot practically be reduced, the sensitivity to a given variable may be reduced by assigning it a fractional initial ridge-analysis factor. The ridge-analysis factor is applied to both derivative and vector-step calculations.

Frozen variable. If the minimum and maximum values of a variable are set equal to its initial value, it becomes a "frozen" variable. No derivatives or other calculations are made for frozen variables. The frozen variable has two uses:

(1) To remove a variable from the optimization, perhaps just for a particular run, without removing it from the edit of the variables.

(2) To satisfy the requirement that the region thicknesses on either side of a boundary variable be variables, without increasing the number of active variables.

---

## Page 70

6.1

CHAPTER 6

USER INFORMATION

Control Cards

Typical control cards for running ROD on the ORNL IBM 360/75 or 360/91a computers are:

//HFB0    JOB (12073),'Y-12 9104-2 H BAUMAN',MSGLEVEL=1,
// CLASS=F,TYPRUN=HOLD,REGION=1536K
//ROD EXEC LINK=GO,PARM=LINK='LIST',REGION=GO=1536K
//LINK.FT33F001 DD UNIT=TAPE9, LABEL=(,NL),VOLUME=SER=33,b
//                DISP=(OLD,PASS),b
//                DCR=(RECFM=FBS,LRECL=80,BLKSIZE=3200),b
//LINK.SYSIN DD *
INCLUDE FT33F001
/*
//GO.FT09F001 DD SYSOUT=A,DCB=(RECFM=FBA,LRECL=133,BLKSIZE=3458),c
// SPACE=(3458,(2000),RLSE)c
//GO.FT08F001 DD SYSOUT=A,DCB=(RECFM=FBA,LRECL=133,BLKSIZE=3458),
// SPACE=(3458,(600),RLSE)
//GO.FT01F001 DD UNIT=SYSDA,SPACE=(TRK,(27)),DCB=(RECFM=F,BLKSIZE=80)
//GO.FT02F001 DD UNIT=TAPE9, LABEL=(,NL),VOLUME=SER=2,DISP=OLD,
//                DCB=(RECFM=VB,LRECL=3600,BLKSIZE=3604)
//GO.CRTTAPE DD UNIT=TAPE9, LABEL=(,NL),DISP=OLD,VOLUME=SER=4d
//GO.FT10F001 DD *
/*

a When running on the ORNL/91, only two nine-track tapes are available; therefore, when plotting is required, the program must reside on disk.

b For running with the program on tape. If the program resides on disk, the following cards should be used instead:

//LINK.FT33F001 DD VOLUME=REF=ZZZZZZ,DISP=SHR,
//                DCR=(RECFM=FBS,LRECL=80,BLKSIZE=3200),
//                DSMAR=AZ.G4.P35614.C12073.BAUMAN.A

c To omit detailed output, replace these two cards with the following:

//GO.FT09F001 DD DUMMY

d For plotting only. Otherwise, omit this card so that no plotting tape will be mounted.

---

## Page 71

6.2

The input/output devices are listed in Table 6.1. ROD requires a minimum core region allocation of 1200K bytes (300K words).

Table 6.1. Input/Output Devices Used for the ROD Program

<table>
  <tr>
    <th>Logical Number</th>
    <th>Stepname.ddname</th>
    <th>Use</th>
  </tr>
  <tr>
    <td>1</td>
    <td>G0.FT01F001</td>
    <td>Disk-scratch</td>
  </tr>
  <tr>
    <td>2</td>
    <td>G0.FT02F001</td>
    <td>Tape or disk - cross section library</td>
  </tr>
  <tr>
    <td>4</td>
    <td>G0.CRTTAPE</td>
    <td>Tape, for plotting, 9 track</td>
  </tr>
  <tr>
    <td>8</td>
    <td>G0.FT08F001</td>
    <td>Auxiliary output</td>
  </tr>
  <tr>
    <td>9</td>
    <td>G0.FT09F001</td>
    <td>Standard output</td>
  </tr>
  <tr>
    <td>10</td>
    <td>G0.FT10F001</td>
    <td>Standard input</td>
  </tr>
  <tr>
    <td>33</td>
    <td>LINK.FT33F001</td>
    <td>Tape or disk for ROD</td>
  </tr>
</table>

Cross-Section Tape

The cross-section tape used by ROD is in the same format as that used by the code CITATION.3 This binary tape is normally prepared by the code XSDRN4 but may be prepared from cards using the CITATION auxiliary program.

The format for a cross-section set on the tape is given in Table 6.2.

The n,2n reaction, if any, is included in the fission cross section as follows:

\[
\sigma_f^* = \sigma_f^{\text{true}} + \sigma_{n,2n}^*,
\]

\[
\nu \sigma_f^* = \nu \sigma_f^{\text{true}} + 2.0 \times \sigma_{n,2n}^*,
\]

\[
\nu^* = \frac{\nu \sigma_f^*}{\sigma_f^*},
\]

where \( \sigma_f^* \) and \( \nu^* \) are reported on the cross-section tape.

---

## Page 72

6.3

Table 6.2. Format of the ROD Cross-Section Tape

<table>
  <tr>
    <th>Record Number</th>
    <th>Variable Name</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>1</td>
    <td>(TPTIT(I),I=1,18)</td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>TPTIT</td>
    <td>72 character title for set</td>
  </tr>
  <tr>
    <td>2</td>
    <td>NTYPE,NTAPE,NGT, NDS,NUS</td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>NTYPE</td>
    <td>Not used</td>
  </tr>
  <tr>
    <td></td>
    <td>NTAPE</td>
    <td>Number of nuclides in set</td>
  </tr>
  <tr>
    <td></td>
    <td>NGT</td>
    <td>Number of energy groups in set</td>
  </tr>
  <tr>
    <td></td>
    <td>NDS</td>
    <td>Not used</td>
  </tr>
  <tr>
    <td></td>
    <td>NUS</td>
    <td>Not used</td>
  </tr>
  <tr>
    <td>3</td>
    <td>(FUS(I),I=L,NGT), (ET(I),I=1,NGT), (EM(I),I=1,NGT)</td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>FUS</td>
    <td>Fission source distribution function by group</td>
  </tr>
  <tr>
    <td></td>
    <td>ET</td>
    <td>Upper energy of each discrete group (eV)</td>
  </tr>
  <tr>
    <td></td>
    <td>EM</td>
    <td>Mean energy of each discrete group (eV), that is, the energy corresponding to the midpoint lethargy of the group</td>
  </tr>
  <tr>
    <td colspan="3">Repeat records 4 and 5 for each nuclide.</td>
  </tr>
  <tr>
    <td>4</td>
    <td>NID,N2,N3,N4, N5,(AME(I),I=1,6), (TAB(I),I=1,60)</td>
    <td></td>
  </tr>
  <tr>
    <td></td>
    <td>NID</td>
    <td>Nuclide number</td>
  </tr>
  <tr>
    <td></td>
    <td>N2</td>
    <td>Not used</td>
  </tr>
  <tr>
    <td></td>
    <td>N3</td>
    <td>Not used</td>
  </tr>
  <tr>
    <td></td>
    <td>N4</td>
    <td>Not used</td>
  </tr>
  <tr>
    <td></td>
    <td>N5</td>
    <td>Not used</td>
  </tr>
  <tr>
    <td></td>
    <td>AME</td>
    <td>24 character nuclide name</td>
  </tr>
  <tr>
    <td></td>
    <td>TAB</td>
    <td>Not used</td>
  </tr>
</table>

---

## Page 73

6.4

Table 6.2 (contd)

<table>
  <tr>
    <th>Record Number</th>
    <th>Variable Name</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>5</td>
    <td>(ALA(IG),FISS(IG),<br>ALT(IG),FNUS(IG),<br>DUMMY,IG=1,NGT),<br>((FMU(IG,L),L=1,NGT,<br>IG=1,NGT)<br>ALA(IG)<br>FISS(IG)<br>ALT(IG)<br>FNUS(IG)<br>DUMMY<br>FMU(IG,L)</td>
    <td>Absorption cross section for group IG<br>Fission cross section for group IG<br>Transport cross section for group IG<br>Neutrons/fission for group IG<br>Not used<br>Total scattering from group IG to group L</td>
  </tr>
  <tr>
    <td>6</td>
    <td>NEND<br>NEND</td>
    <td>Closure record (=-1)</td>
  </tr>
</table>

As many sets as desired may be included on the tape, but only five may be used by the code for any given case.

---

## Page 74

6.5

The \( ^9\mathrm{Be}(n,\alpha) \) cross section is treated specifically by MODRIC nuclides number 4 and 70 so that the buildup of \( ^6\mathrm{Li} \) from \( ^9\mathrm{Be} \) may be treated explicitly. For \( ^9\mathrm{Be} \) (MODRIC nuclide number 4) the group 1 absorption cross section on the tape is given by

\[
\sigma_a^4(1) = \sigma_{n,\alpha}^4(1) + \sigma_{n,2n}^4(1) .
\]

We say that

\[
\sigma_a^4(1) = \sigma_{n,2n}^4(1)
\]

and create a MODRIC nuclide number 70 such that

\[
\sigma_a^{70}(1) = \sigma_{n,\alpha}^4(1) .
\]

The cross-section tape must have nuclides number 4 and 70 on it, in that order, where the cross sections listed for nuclide 70 are all zero.

ROD Subroutines

The subroutines in ROD, with their function and the location from which they are called, are given in Table 6.3.

---

## Page 75

<table>
  <tr>
    <th>Subroutine</th>
    <th>Called From</th>
    <th>Description</th>
  </tr>
  <tr>
    <th colspan="3">A. Input and Calculation Subroutines</th>
  </tr>
  <tr>
    <td>MAIN</td>
    <td></td>
    <td>Control calculation.</td>
  </tr>
  <tr>
    <td>ZER0</td>
    <td>MAIN</td>
    <td>Zeroes common.</td>
  </tr>
  <tr>
    <td>SPLIT</td>
    <td></td>
    <td>General input.</td>
  </tr>
  <tr>
    <td>PART2</td>
    <td>SPLIT</td>
    <td>Diffusion calculation input.</td>
  </tr>
  <tr>
    <td>RPCS1</td>
    <td>MAIN</td>
    <td>Processes microscopic cross section tape.</td>
  </tr>
  <tr>
    <td>CIN</td>
    <td>MAIN</td>
    <td>Equilibrium calculation input.</td>
  </tr>
  <tr>
    <td>BTM0D</td>
    <td>ERC0UT</td>
    <td>Converts the equilibrium material densities to the form used by the diffusion calculation. (Entry point in CIN)</td>
  </tr>
  <tr>
    <td>M0D8C</td>
    <td>MAIN</td>
    <td>Diffusion calculation.</td>
  </tr>
  <tr>
    <td>CRSCH</td>
    <td>M0D8C</td>
    <td>Criticality search.</td>
  </tr>
  <tr>
    <td>RC5HN</td>
    <td>D0ALL, M0D8C</td>
    <td>Performs a geometry-dependent region boundary correction on flux and fission density integrations.</td>
  </tr>
  <tr>
    <td>SAMMY</td>
    <td>M0D8C</td>
    <td>Calculates k-effective for two-dimensional synthesis.</td>
  </tr>
  <tr>
    <td>ERCP</td>
    <td>MAIN, M0D8C</td>
    <td>Argument = 0: Calculates absorptions, fissions, and neutrons produced by nuclide and region.<br>Argument = 9: Two-dimensional synthesis; normalizes dimension one results to dimension two, and sets up the linkage between the diffusion calculation and equilibrium calculation.</td>
  </tr>
  <tr>
    <td>D0ALL</td>
    <td>MAIN, M0D8C<br>PART2</td>
    <td>Argument = 2: Computes region densities from material densities.<br>Argument = 3: Modifies densities after criticality search.<br>Argument = -3: Corrects macroscopic cross sections after criticality search.<br>Argument = 5: Calculates a complete set of macroscopic cross sections.<br>Argument = 6: Calculates mesh and region boundaries.</td>
  </tr>
</table>

---

## Page 76

<table>
  <tr>
    <th>Subroutine</th>
    <th>Called From</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>ERCM</td>
    <td>MAIN</td>
    <td>Argument = 7: Fission density normalization.<br>Equilibrium calculation.</td>
  </tr>
  <tr>
    <td>CYC18</td>
    <td>ERCM</td>
    <td>Recycle calculation.</td>
  </tr>
  <tr>
    <td>ERCOUT</td>
    <td>ERCM</td>
    <td>Fuel-cycle and economics calculations.</td>
  </tr>
  <tr>
    <td>HISTORY</td>
    <td>ERCOUT</td>
    <td>Time-dependent calculation.</td>
  </tr>
  <tr>
    <td>ALLD6</td>
    <td>ERCM,MAIN</td>
    <td>Argument = 1: Performs the linkage to the optimization routine. Calculates the objective function.<br>Argument = 2: Performs the linkage from the optimization routine back to the diffusion-equilibrium calculation. Assures that the super region volume fractions sum to unity by modifying the final material (moderator) volume fraction. Recalculates the diffusion volume fractions. Performs the boundary variable manipulation.<br>Argument = 3: Calculates the region volumes and the equilibrium material volumes. Treats the processing equations by calculating removal efficiencies.</td>
  </tr>
  <tr>
    <td>WLKEP</td>
    <td>MAIN</td>
    <td>Optimization routine.</td>
  </tr>
  <tr>
    <td>FLUX</td>
    <td>MAIN</td>
    <td>Calculates true flux and average fission power density.</td>
  </tr>
  <tr>
    <td>OUTSET</td>
    <td>WLKEP</td>
    <td>Controls the output options in optimization.</td>
  </tr>
  <tr>
    <td>EPSILN</td>
    <td>MAIN</td>
    <td>Multiplies all convergence epsilons by an input constant (variables-specified cases only).</td>
  </tr>
  <tr>
    <td>TIGHT</td>
    <td>MAIN</td>
    <td>Divides all convergence epsilons by an input constant.</td>
  </tr>
  <tr>
    <td>SLACK</td>
    <td>MAIN</td>
    <td>Multiplies all convergence epsilons by an input constant.</td>
  </tr>
  <tr>
    <td>BELL</td>
    <td>MAIN</td>
    <td>Interfaces a special fission-product treatment.</td>
  </tr>
  <tr>
    <td>SET</td>
    <td>MAIN</td>
    <td>Stores a set of material densities, fluxes, and fission densities for use at a later time.</td>
  </tr>
</table>

---

## Page 77

<table>
  <tr>
    <th>Subroutine</th>
    <th>Called From</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>RESET</td>
    <td>MAIN</td>
    <td>Restores the previously saved material densities, fluxes, and fission densities. (Entry point in SET)</td>
  </tr>
  <tr>
    <td>B0UND</td>
    <td>ALLD0</td>
    <td>Changes region thicknesses when the boundary variable option has been specified for an optimization or variables-specified case.</td>
  </tr>
  <tr>
    <td>FIXQ</td>
    <td>CIN</td>
    <td>Input processing routine.</td>
  </tr>
  <tr>
    <td>BL0CK DATA</td>
    <td></td>
    <td>Initializes COMMON/PRESET/.</td>
  </tr>
  <tr>
    <th colspan="3">B. Edit Subroutines</th>
  </tr>
  <tr>
    <td>ED01</td>
    <td>SPLIT</td>
    <td>Edits nuclide number correspondence table.</td>
  </tr>
  <tr>
    <td>ED02</td>
    <td>SPLIT</td>
    <td>Edits super region subregion correspondence.</td>
  </tr>
  <tr>
    <td>ED03</td>
    <td>ALLD0,SPLIT</td>
    <td>Edits super region volume fractions.</td>
  </tr>
  <tr>
    <td>ED04</td>
    <td>ALLD0,MAIN</td>
    <td>Edits region thickness, mesh spaces, cross-section set, whether fissionable, distance to start of region, and distance to end of region.</td>
  </tr>
  <tr>
    <td>ED05</td>
    <td>MAIN</td>
    <td>Edits super region volumes and material volumes.</td>
  </tr>
  <tr>
    <td>ED07</td>
    <td>MAIN,MD8C</td>
    <td>Edits macroscopic cross sections.</td>
  </tr>
  <tr>
    <td>ED08</td>
    <td>MAIN</td>
    <td>Edits the material densities after the equilibrium calculation.</td>
  </tr>
  <tr>
    <td>ED09</td>
    <td>MAIN,MD8C</td>
    <td>Edits homogenized region densities.</td>
  </tr>
  <tr>
    <td>ED10</td>
    <td>MAIN</td>
    <td>Edits processing information.</td>
  </tr>
  <tr>
    <td>ED12</td>
    <td>MAIN</td>
    <td>Edits group neutron balance.</td>
  </tr>
  <tr>
    <td>ED15</td>
    <td>ERCP,MAIN</td>
    <td>Edits absorptions, neutrons produced, and fissions by nuclide and region.</td>
  </tr>
  <tr>
    <td>ED14</td>
    <td>MAIN</td>
    <td>Edits optimization summary table.</td>
  </tr>
  <tr>
    <td>ED15</td>
    <td>MAIN</td>
    <td>Edits total region absorptions, neutrons produced, fissions, and ratio of productions to absorptions.</td>
  </tr>
  <tr>
    <td>ED16</td>
    <td>MAIN</td>
    <td>Edits forward leakage, transverse leakage, absorption, fission, and neutrons produced by region.</td>
  </tr>
</table>

---

## Page 78

Table 6.3 (contd)

<table>
  <tr>
    <th>Subroutine</th>
    <th>Called From</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>ED17</td>
    <td>SPLIT</td>
    <td>Edits plotting input options.</td>
  </tr>
  <tr>
    <td>ED18</td>
    <td>SPLIT</td>
    <td>Edits diffusion calculation convergence and control information.</td>
  </tr>
  <tr>
    <td>ED20</td>
    <td>MAIN</td>
    <td>Edits true flux, fission density, and average fission power density.</td>
  </tr>
  <tr>
    <td>ED21</td>
    <td>ED22, ERCOUT</td>
    <td>Edits short summary table of the equilibrium calculation results. The table includes breeding ratio, eta, yield, fuel-cycle cost, fissile inventory and processing losses.</td>
  </tr>
  <tr>
    <td>ED22</td>
    <td>ERCOUT</td>
    <td>Edits equilibrium calculation summary table.</td>
  </tr>
  <tr>
    <td>ED22E</td>
    <td>ERCOUT</td>
    <td>Edits equilibrium calculation summary table. (Entry point in ED22)</td>
  </tr>
  <tr>
    <td>ED23</td>
    <td>ERCOUT</td>
    <td>Edits fission-product densities and absorptions for material one only.</td>
  </tr>
  <tr>
    <td>ED24</td>
    <td>ERCP</td>
    <td>Edits input to equilibrium calculation from diffusion calculation. The table includes densities, absorptions, neutrons produced, and fissions by nuclide and material.</td>
  </tr>
  <tr>
    <td>ED25</td>
    <td>WLKEP</td>
    <td>Edits input for an optimization case.</td>
  </tr>
  <tr>
    <td>ED26</td>
    <td>MAIN</td>
    <td>Edits input for a variables-specified case.</td>
  </tr>
  <tr>
    <td>ED27</td>
    <td>ERCOUT</td>
    <td>Edits input to HISTRY from MERC.</td>
  </tr>
  <tr>
    <td>COUT</td>
    <td>CIN</td>
    <td>Edits input for ERC.</td>
  </tr>
  <tr>
    <td>GONE</td>
    <td>WLKEP</td>
    <td>Edits debugging information for optimization.</td>
  </tr>
  <tr>
    <td>DIVID</td>
    <td>MAIN</td>
    <td>Controls case heading printout.</td>
  </tr>
  <tr>
    <td>FHLPR</td>
    <td>DIVID</td>
    <td>Prints case heading.</td>
  </tr>
  <tr>
    <td>BLOCK</td>
    <td>DATA</td>
    <td>Initializes COMM/LETTER/. Stores characters to be printed.</td>
  </tr>
  <tr>
    <td>HISOUT</td>
    <td>HISTORY</td>
    <td>Edits results from HISTRY.</td>
  </tr>
</table>

---

## Page 79

6.10

Table 6.3 (contd)

<table>
  <tr>
    <th>Subroutine</th>
    <th>Called From</th>
    <th>Description</th>
  </tr>
  <tr>
    <th colspan="3">C. Plotting Subroutines</th>
  </tr>
  <tr>
    <td>SETPLT</td>
    <td>MAIN</td>
    <td>Initializes plotting package.</td>
  </tr>
  <tr>
    <td>ELXPLT</td>
    <td>MAIN</td>
    <td>Sets up the fluxes to be plotted.</td>
  </tr>
  <tr>
    <td>ADDTIT</td>
    <td>FLXPLT</td>
    <td>Puts additional heading on plots.</td>
  </tr>
  <tr>
    <td>PLTTRM</td>
    <td>MAIN</td>
    <td>Terminates plotting.</td>
  </tr>
  <tr>
    <td>GE0PLT</td>
    <td>Never called</td>
    <td>Dummy subroutine.</td>
  </tr>
  <tr>
    <td>0PTPLT</td>
    <td>MAIN</td>
    <td>Dummy subroutine</td>
  </tr>
  <tr>
    <td>BPL0T$</td>
    <td>FLXPLT</td>
    <td></td>
  </tr>
  <tr>
    <td>BLAB</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>XY</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>LG</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>TITLE</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>LINE</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>LINSCL</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>HIST</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>CRTGRD</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <td>RANGE</td>
    <td>BPL0T</td>
    <td></td>
  </tr>
  <tr>
    <th colspan="3">D. Additional System Subroutines and Functions Required</th>
  </tr>
  <tr>
    <td>AL0G</td>
    <td>BPL0T, RPCS1</td>
    <td>Natural logarithm function.</td>
  </tr>
  <tr>
    <td>AL0G10</td>
    <td>CRTGRD</td>
    <td>Common Logarithm function.</td>
  </tr>
  <tr>
    <td>C0S</td>
    <td>PART2</td>
    <td>Cosine function.</td>
  </tr>
  <tr>
    <td>CRT$</td>
    <td>BPL0T, CRTGRD, HIST, LINE, PLTTRM, SETPLT, TITLE</td>
    <td></td>
  </tr>
  <tr>
    <td>CRTNUM$</td>
    <td>ADDTIT, LG, XY</td>
    <td></td>
  </tr>
  <tr>
    <td>CRTSYM$</td>
    <td>ADDTIT, BPL0T, LG, LINE, TITLE</td>
    <td></td>
  </tr>
  <tr>
    <td>EXP</td>
    <td>ERCM, MAIN</td>
    <td>Exponential function.</td>
  </tr>
</table>

---

## Page 80

6.11

Table 6.3 (contd)

<table>
  <tr>
    <th>Subroutine</th>
    <th>Called From</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>ICLOCK</td>
    <td>CIN, ERCM, ERCOUT, MAIN, M2D8C, WLKEP</td>
    <td>Returns CPU time in hundredths of seconds.</td>
  </tr>
  <tr>
    <td>IDAY</td>
    <td>DIVID</td>
    <td>Returns the date as 8 EBCDIC characters.</td>
  </tr>
  <tr>
    <td>SLITE</td>
    <td>MAIN, PART2</td>
    <td>Alters status of sense lights.</td>
  </tr>
  <tr>
    <td>SLITET</td>
    <td>MAIN</td>
    <td>Tests and records status of sense lights.</td>
  </tr>
  <tr>
    <td>SQRT</td>
    <td>HISTORY</td>
    <td>Square root function.</td>
  </tr>
</table>

aPlotting routines for a CALCIMP model 835 cathode-ray tube plotter.

---

## Page 81

7.1

CHAPTER 7

THEORY

MODRIC-ERC*

MODRIC is a typical neutron-diffusion-theory code. It allows 50 neutron energy groups with downscattering from a group to any of the following ten groups. It has been modified in ROD, where only 15 energy groups are permitted, but where a multiple-thermal group treatment with upscatter has been added.

It will perform concentration searches on specified elements. The output consists of critical concentrations, group macroscopic cross sections, normalized nuclear events (absorptions, fission, leakage, etc.) by region and group, absorptions and fissions by material and region, group flux distributions, and fission density distributions. The basic MODRIC equations are given in Appendix B.

Basically, ERC solves two main equations. They are:

\[
\frac{dN_{ij}}{dt} = Q^F_{ij} + R_{ij} + F_{ij} + T_{ij} + D_{ij} - N_{ij}(t_{ij} + d_{ij} + a_{ij} - r_{ij}) = 0 \tag{7.1}
\]

\[
\left[ N^S_{ij} - N^{S-1}_{ij} \right] \nu_i \sum_k C^F_{ijk} = \sum_{ijk} N^{S-1}_{ij} C^a_{ijk} - \sum_{ijk} N^{S-1}_{ij} C^F_{ijk} \nu_i \tag{7.2}
\]

Equation (7.2) is just the conservation requirement, saying that enough fissile material must be added (or removed) in iteration s to overcome the neutron production deficiency (or excess) in iteration (s-1). These are inner iterations in ERC. The terms are defined as:

* This section has been largely excerpted from Ref. 2.

---

## Page 82

v_j = volume of stream j, cm^3,
N_{i,j} = atoms of nuclide i per barn cm of stream j,
t = time, sec,
Q_{i,j} = feed rate of nuclide i into stream j, atoms/sec,
R_{i,j} = rate of production of nuclide i in stream j due to recycle from other streams, atoms/sec,
F_{i,j} = rate of production of fission fragment i in stream j, atoms/sec,
T_{i,j} = rate of production of nuclide i in stream j due to neutron absorptions in other nuclides, atoms/sec,
D_{i,j} = rate of production of nuclide i in stream j due to radioactive decay of other nuclides, atoms/sec,
t_{i,j} = rate coefficient for loss of nuclide i in stream j because of neutron capture, atoms/sec/atom/barn cm,
d_{i,j} = rate coefficient for loss of nuclide i in stream j because of radioactive decay, atoms/sec/atom/barn cm,
q_{i,j} = rate coefficient for loss of nuclide i in stream j because of processing removal, atoms/sec/atom/barn cm,
r_{i,j} = rate coefficient for production of nuclide i in stream j because of recycle from stream j, atoms/sec/atom/barn cm,
\nu_i = neutrons produced per fission in nuclide i,
C^f_{i,jk} = reaction rate coefficient, number of fissions in nuclide i per atom/barn cm in stream j in region k per fission neutron born in reactor;
C^a_{i,jk} = reaction rate coefficient, number of absorptions in nuclide i per atom/barn cm in stream j in region k per fission neutron born in reactor.

Subscripts:
i = nuclide,
j = stream, or material,
k = region.

The use of stream and region indexes allows reactors with two or more streams in the same region to be analyzed.

---

## Page 83

The sequence of computations goes as follows. MODRIC, with trial values of the \( N_{ij} \), calculates absorption rates which are converted (in ERC) to the reaction rate coefficients, \( C_{ijk} \). These are used in Eq. (7.1), with specified feed and removal rates, to calculate new values of the \( N_{ij} \). Equation (7.2) then indicates the adjustment to be made in the concentration of a key fissile nuclide in order to restore the balance between neutron productions and losses. Since this new concentration is no longer consistent with the solution of Eq. (7.1), an adjustment in feed rate, \( q_{ij} \), or removal rate coefficient, \( q_{ij}^* \), must be made and Eq. (7.1) solved again for a new set of \( N_{ij} \)'s, which are then tested again in Eq. (7.2). This sequence of computations is indicated in Fig. 7.1. Note that an essential step in the ERC inner iteration, not shown on Fig. 7.1, is the adjustment of \( q_{ij} \) or \( q_{ij}^* \), by application of a single equation from the coupled set, Eq. (7.1) with the adjusted \( N_{ij}^s \) obtained from Eq. (7.2), prior to the next complete solution of the system of equations, Eq. (7.1), with the revised feed or removal rate.

The equilibrium concentration calculations in ERC use reaction rate coefficients (\( C_{ijk} \)) obtained from an earlier MODRIC calculation. However, the initial concentrations used in the MODRIC calculation will not, in general, agree with the equilibrium concentrations computed by ERC. This new set of concentrations will alter the neutron spectrum and flux distribution, thereby changing the reaction rate coefficients. Therefore, it is necessary to repeat the MODRIC criticality calculation with the latest value for the estimated concentrations to get new reaction rate coefficients. This process is repeated until the MODRIC and ERC concentrations converge.

The reaction rate coefficients (\( C_{ijk} \)) used in ERC are spectrum-averaged cross sections which are available directly from MODRIC. The MODRIC calculation gives \( A_{ik} \) and \( \nu F_{ik} \), the absorptions and neutron productions in nuclide i in region k, normalized to 1.0 total neutron produced. The distribution of nuclear events between multiple streams in a region is accomplished by introducing the stream volume fractions, \( f_{jk} \), in this manner:

---

## Page 84

First guess at concentrations

MODRIC

Calculate k_{eff}
Is k_{eff} = 1.0?
  No → Change Conc.
  Yes → Calculate equilibrium concentrations
        Calculate concentration to make k_{eff}=1.0
        Do these two concentrations agree?
          No → Do MODRIC and ERC agree on all concentrations?
            No → Is maximum number of iterations exceeded?
              No → Return to Calculate k_{eff}
              Yes → Output
            Yes → Output
          Yes → Output

ERC

Fig. 7.1. MERC Flow Diagram.

---

## Page 85

7.5

\[
A_{ijk} = a_{ik} \cdot \left( \frac{\text{atoms of i in stream j in region k}}{\text{atoms of i in region k}} \right) ,
\] (7.3)

\[
\nu_i F_{ijk} = \nu_{iFik} \cdot \left( \frac{\text{atoms of i in stream j in region k}}{\text{atoms of i in region k}} \right) .
\] (7.4)

The multiplying factor in each term is

\[
\left( \frac{\text{atoms of i in stream j in region k}}{\text{atoms of i in region k}} \right) = \frac{N_{ij} f_{jk}}{\sum_j N_{ij} f_{jk}} ,
\] (7.5)

where the units on these factors are

\[
N_{ij} = \frac{\text{atoms of i in stream j}}{\text{barn cm of stream j}} ,
\] (7.6)

\[
f_{jk} = \frac{\text{cm}^3 \text{ of stream j in region k}}{\text{cm}^3 \text{ of region k}} .
\] (7.7)

The nuclide, stream, and region dependent absorption and production terms are automatically transferred from the MODRIC link to the ERC link of the MERC calculation. ERC obtains the reaction rate coefficients (intensive quantities) from the absorption and production terms (extensive quantities) by dividing by \( N_{ij} \), the stream concentration

\[
C_{ijk}^a = \frac{A_{ijk}}{N_{ij}} ,
\] (7.8)

\[
\nu_i C_{ijk}^r = \frac{\nu_i F_{ijk}}{N_{ij}} .
\] (7.9)

The absolute reaction rate coefficient (\( \overline{C}_{ijk}^a \)) is obtained in the ERC calculation using the total neutron production rate as determined by the reactor power

\[
\overline{C}_{ijk}^a = C_{ijk}^a \times 3.1 \times 10^{16} \text{ P} \overline{\nu} \times 10^{-24} ,
\] (7.10)

where

---

## Page 86

7.6

\( 3.1 \times 10^{16} = \) number of fissions/sec/megawatt,
\( P = \) power level in megawatts,
\( \overline{\nu} = \) average number of neutrons produced per fission \( = \)

\[
\frac{\sum_{ijk} N_{ij} C_{ijk}^{\nu} \nu_i}{\sum_{ijk} N_{ij} C_{ijk}^{\nu}}.
\]

(7.11)

A similar argument applies for the fission reaction rate.

The ERC equations, including those for calculation of inventories and fuel-cycle costs, are given in Appendix A.

Two-Dimensional Synthesis

The two-dimensional synthesis in ROD is based on the assumption that for a symmetrical cylindrical reactor, the shape of the flux distribution in the axial direction everywhere is well represented by the flux distribution along the axis, and similarly that the shape of the flux distribution in the radial direction everywhere is well represented by a radial flux distribution at the midplane. The complete spatial flux distribution may then be inferred from two one-dimensional calculations, one along the axis and the other along a radius at the midplane.

The two-dimensional synthesis is implemented in the MODRIC section of ROD as follows:

Starting from an assigned initial flux distribution (e.g., cosine), a new set of fluxes and neutron reaction rates is calculated, for the first neutron energy group, along the reactor axis. At each region boundary, the net transport of neutrons (for the group) across the boundary is calculated. The user may select an appropriate boundary (e.g., that of the core region) where a buckling is calculated for use in the second dimension.

Still for the first energy group, a new set of fluxes and reaction rates is calculated for the radial dimension. The radial fluxes are normalized to the axial dimension. The buckling obtained from the first dimension may be applied to specified regions to calculate the transverse leakage or net transport of neutrons transverse to the line of calculation.

---

## Page 87

The reactions of these neutrons are assigned to the various nuclides and regions in proportion to the reaction rates obtained for specified regions selected from the first dimension (the transverse leakage distribution regions). At the same time the net forward transport of neutrons across each boundary is calculated, from which an appropriate boundary may be selected for the calculation of a buckling to be used in the first dimension.

MODRIC then performs the same calculations for each of the remaining energy groups in turn. The reactions from the axial and radial calculations including the transverse distribution reactions are summed and normalized to give the required fission rate. MODRIC iterations are continued until the flux, fission density, and \( k_{\text{eff}} \) convergence criteria are met.

OPTI

The optimization routine (OPTI) is based on the method of steepest ascent. It permits up to 20 reactor parameters to be varied, within limits, in order to find a maximum (or minimum) in a specified objective function, calculated from the MERC output (see Chapter 5, paragraph D-1). It requires two links with MERC; one to transmit the values of the variables to MERC at the start of the calculation, and another to calculate and return to OPTI the resulting value of the objective function.

Starting values, and ranges, defined by upper and lower limits, are supplied for each variable. OPTI transmits the starting values to MERC, which runs a base-point case and returns the base-point result (value of the objective function). OPTI then changes the first variable by a small increment (ALPHA, a specified fraction of the range) and obtains a new objective function result from MERC to approximate the (partial) derivative of the objective function with respect to the first variable:

\[
\frac{\partial O}{\partial X_i} \approx \frac{\Delta O}{\Delta X_i},
\]

where

---

## Page 88

O = objective function,
X_i = variable i.
By this method, derivatives are calculated for each variable in turn. The derivatives determine the direction of a vector (in hyperspace) originating at the base point and extending in the direction of the most rapid increase in the objective function, that is, the path of steepest ascent. OPTI now changes the values of all the variables simultaneously in order to take steps along this vector. The variable with the largest derivative is changed by a unit, (BETA, a specified fraction of its range), while each of the other variables is changed by a fraction of a unit, determined by the ratio of its derivative to the largest derivative. At the end of each step, a new value for the objective function is obtained from MERC. OPTI compares this value with the previous one; if it is greater, by a specified increment, OPTI proceeds with another step; if not, a parabola is fitted to the last three points along the vector, and the maximum of the parabola is taken as a new base point. If the value of the objective function at the maximum of the parabola does not exceed the value for the last successful step, the parabolic fit is rejected and the last successful step is taken as the new base point.

Additional optimization cycles, like the one just described, are started from each new base point, until the increase in the objective function in the last cycle is less than a specified increment, or until no successful step is found in the cycle. OPTI can then declare the last base point to be the optimum, and terminate the search, or can reduce the size of the increments (ALPHA and BETA) and carry the search further.

Reducing the size of the increments increases the precision of the optimization; in particular, the finite-difference approximation to the derivative approaches the true value as the increment ALPHA approaches zero. In practice, the precision of the optimization is limited by the precision of the calculation of the objective function; e.g., in ROD, by the precision of the MERC calculation. The increments must not be reduced to the point that the vector calculations founder in the imprecision of the reactor calculations.

---

## Page 89

The steepest ascent method works very well for regular response surfaces; however, in many practical problems the response surface forms a sharp ridge; the steepest ascent method is notoriously inefficient for such cases, because the path of the search tends to zig-zag back and forth across the ridge. However, acceleration methods have been developed which handle such problems fairly well. Two acceleration methods available in OPTI are the "parallel tangent" method and a method invented in the development of OPTIMERC called the "ridge analysis" method.

Consider, for simplicity, a two-variable problem, so that the response surface can be represented by a contour map in which the x and y coordinates are the two variables, expressed as fractions of their range, and the contour height is the value of the objective function. For the case of a regular response surface, the maximum, or peak, is surrounded by nearly circular contours as shown in Fig. 7.2, so that a vector indicating the path of steepest ascent points toward the maximum. But suppose that the contours are elliptically elongated, forming a sharp ridge, as shown in Fig. 7.3. A vector indicating the direction of steepest ascent from any random point (except on the ridge) now points across the crest of the ridge rather than toward the peak. Consequently, the search path tends to zig-zag back and forth across the ridge, gradually working up toward the peak (vectors V1 to V6, Fig. 7.3).

The "ridge analysis" method is based on the observation that the derivative, d0/dY, with respect to a dominating variable will change sign every time a vector crosses a ridge. If the Y component of the succeeding vector is decreased by a suitable factor every time d0/dY changes sign, the X component becomes relatively more important and the vectors (R2 to R4, Fig. 7.4) tend to follow the ridge.

The "parallel tangent" method is based on the observation that alternate base points tend to line up along a ridge. When this is so, a vector determined by two alternate base points will point toward the peak (vector P5, determined by base points V2 and V4, Fig. 7.5).

Both methods may be used simultaneously (vector RF5, determined by base points R2 and R4, Fig. 7.6).

The ridge-analysis method is "free", that is, it does not require that additional cases be calculated. The parallel-tangent method, since

---

## Page 90

7.10

ORNL-DWG 71-1887

END
V_1
V_2
START

Fig. 7.2. Path of Hypothetical Optimization for a Regular Response Surface.

---

## Page 91

7.11

ORNL-DWG 71-1888

![Path of Hypothetical Optimization for a Ridged Response Surface](https://i.imgur.com/3Q5z5QG.png)

Fig. 7.3. Path of Hypothetical Optimization for a Ridged Response Surface.

---

## Page 92

ORNL-DWG 71-1885

![Path of Hypothetical Optimization Employing the Ridge-Analysis Technique.](https://i.imgur.com/3Q5z5QG.png)

Fig. 7.4. Path of Hypothetical Optimization Employing the Ridge-Analysis Technique.

---

## Page 93

Fig. 7.5. Path of Hypothetical Optimization Employing the Parallel-Tangent Technique.

---

## Page 94

7.14

ORNL-DWG 71-2566

![Path of Hypothetical Optimization Employing the Ridge-Analysis and Parallel-Tangent Techniques Simultaneously.](https://i.imgur.com/3Q5z5QG.png)

Fig. 7.6. Path of Hypothetical Optimization Employing the Ridge-Analysis and Parallel-Tangent Techniques Simultaneously.

---

## Page 95

it employs an "extra" (P) vector not in the normal series, requires that at least one additional case be calculated to determine whether any successful steps can be taken along the P vector.

In ROD, the ridge-analysis method is used in calculating every vector after the first, and the parallel-tangent method is used to calculate "RP" vectors after every normal vector following the third. Experience has shown that the RP vectors, although much of their work may have already been done by the ridge-analysis method, are successful often enough to justify using both methods together.

Another phenomenon, the "end effect", occurs as the optimum is approached. It occurs because the approximation to the derivative is one-sided; that is, the increment is taken in only one (the positive) direction. If a variable is at about its optimum value, increasing or decreasing its value can only give a poorer result; therefore, the one-sided approximation to the derivative becomes negative as the optimum is approached, whereas the true derivative would approach zero. Toward the end of the optimization, often all the derivatives but one have become negative. The presence of one positive derivative means that one variable, at least, must have a more favorable value; it may be, however, that no successful step is found. This can occur when the variables with negative derivatives are actually at about their optima, so that stepping in either the positive or negative direction would be unfavorable. As the variable with the positive derivative is stepped toward its optimum, the others step off their optima, and the net effect is an unsuccessful step. There are several theoretical solutions to this problem; the most obvious is to use a two-sided approximation to the derivative. However, this would double the number of cases required to calculate derivatives. We have elected to provide two options that require no additional cases. The first is to apply the reduction in the ridge-analysis factor whenever the derivative is negative (in addition to whenever it changes sign). Thus variables with consistently negative derivatives are restrained more and more as the optimization proceeds. The other is to limit the movement of variables with negative derivatives (by a factor of 0.01) after a normal first step along a vector has been unsuccessful. This is done

---

## Page 96

instead of the interval scan described below. The procedure is bypassed when the derivatives are either all negative or all positive.

Another procedure in OPTI, called the interval scan, is used when the first step along a vector is unsuccessful. It runs one or more cases along the vector in the interval between the base point and the first step, starting a factor of 0.6 from the base, to test whether the optimum might lie in this interval. If one or more successful steps are taken in this interval, the usual parabolic fit is applied; if not, the cycle is considered unsuccessful.

HISTORY

The premise of the HISTORY code is that a great amount of useful information can be obtained from a simple time-dependent reactor calculation when a good set of average reaction rates are available for the principle nuclides in the fertile-fissile chain. HISTORY can give an approximation to the time-dependent fuel-cycle analysis of a reactor, adequate for many purposes (e.g., conceptual design studies) where the effort of a full space-energy-time dependent calculation may not be justified.

HISTORY solves the time-dependent material-balance equations for the chain of 12 nuclides beginning with \(^{232}\)Th and ending with \(^{242}\)Pu. All other neutron absorbers are lumped together into two groups; the fixed absorbers, mainly moderator, core structure, and fuel carrier nuclides, and the fission products. The fission products may be treated either as a fixed poison, or as a poison which builds-in as a parabolic function during the cycle.

The first step in HISTORY is a criticality search. The initial \(k_{\text{eff}}\) is adjusted so that \(k_{\text{eff}}\) will average 1.0 over each time step. Various nuclides or mixtures of nuclides may be designated for feed or for sale (depending on whether or not the reactor is breeding at the given time-step). After the critical concentrations are determined, the concentrations of the other nuclides at the end of the time-step are calculated from the material-balance equations. The above calculations are repeated for as many time-steps as specified over the reactor cycle. For the case

---

## Page 97

of batch processing, the reactor lifetime may be divided into several batch processing cycles. HISTRY calculates atom densities, inventories, neutron absorptions and productions, and purchases or sales for each nuclide as a function of time. The time-averaged atom densities are calculated and returned to MERC for the next iteration.

The fuel and carrier costs are calculated by the discounted cash flow method.

---

## Page 98

9.1

CHAPTER 9

REFERENCES

1. J. Replogle, MODRIC - A One-Dimensional Diffusion Code, USAEC Report K-1520, Oak Ridge Gaseous Diffusion Plant (Sept. 6, 1962).

2. L. G. Alexander et al., The MERC-1 Equilibrium Reactor Code, USAEC Report ORNL-TM-847, Oak Ridge National Laboratory (Apr. 22, 1964).

3. J. R. Copper and W. L. Kephart, Some Improvements in the Gradient Search Method of Optimization, USAEC Report K-DP-1063, Oak Ridge Gaseous Diffusion Plant (December 1965).

4. T. B. Fowler and D. R. Vondy, Nuclear Reactor Core Analysis Code: CITATION, USAEC Report ORNL-TM-2496, Oak Ridge National Laboratory (July 1969).

5. N. M. Greene and C. W. Craven, Jr., XSDRN: A Discrete Ordinates Spectral Averaging Code, USAEC Report ORNL-TM-2500, Oak Ridge National Laboratory (July 1969).

6. R. Q. Wright, BPLT, A Generalized Fortran Plot Package for the IBM 360, TIDBITS, Vol. 4, No. 6, June 1968.

---

## Page 99

APPENDICES

---

## Page 100

A.1

Appendix A
THE ERC EQUATIONS

Subscripts

<table>
  <tr>
    <th>Name</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>I</td>
    <td>Nuclide number</td>
  </tr>
  <tr>
    <td>J</td>
    <td>Material number</td>
  </tr>
  <tr>
    <td>JD</td>
    <td>Number of material from which recycled</td>
  </tr>
  <tr>
    <td>IP</td>
    <td>Nuclide number, processing source</td>
  </tr>
  <tr>
    <td>IT</td>
    <td>Nuclide number, transmutation source</td>
  </tr>
  <tr>
    <td>ID</td>
    <td>Nuclide number, decay source</td>
  </tr>
  <tr>
    <td>ISTAR</td>
    <td>Nuclide number of reference feed nuclide</td>
  </tr>
  <tr>
    <td>L</td>
    <td>Delayed neutron group number</td>
  </tr>
</table>

Input Variables (in order of appearance in equations)

<table>
  <tr>
    <th>Name</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>P</td>
    <td>Power, MW(th)</td>
  </tr>
  <tr>
    <td>CIMI</td>
    <td>Initial atom density in material stream, atoms/barn cm</td>
  </tr>
  <tr>
    <td>MATS</td>
    <td>Number of materials</td>
  </tr>
  <tr>
    <td>E</td>
    <td>Fraction processed</td>
  </tr>
  <tr>
    <td>SCE</td>
    <td>Fraction removed or lost in processing</td>
  </tr>
  <tr>
    <td>GPTIME</td>
    <td>Processing cycle time</td>
  </tr>
  <tr>
    <td>Y</td>
    <td>Fission product yield</td>
  </tr>
  <tr>
    <td>M655</td>
    <td>Feed option</td>
  </tr>
  <tr>
    <td>Q</td>
    <td>Feed rate, kg/day</td>
  </tr>
  <tr>
    <td>AMASS</td>
    <td>Atomic weight</td>
  </tr>
  <tr>
    <td>AMBA</td>
    <td>Decay constant</td>
  </tr>
  <tr>
    <td>N</td>
    <td>Atom-density option</td>
  </tr>
  <tr>
    <td>BETA</td>
    <td>Delayed neutron fraction</td>
  </tr>
  <tr>
    <td>AMA3</td>
    <td>Delayed neutron decay constant</td>
  </tr>
  <tr>
    <td>B55</td>
    <td>Residence time, in core, sec</td>
  </tr>
  <tr>
    <td>B56</td>
    <td>Residence time, out of core, sec</td>
  </tr>
  <tr>
    <td>XE21</td>
    <td>Fixed poison fraction</td>
  </tr>
</table>

---

## Page 101

A.2

Name                Description
I22N1               Array, nuclide numbers of fertile nuclides
I22N2               Array, nuclide numbers of fissile precursor nuclides
I22D                Array, nuclide numbers of fissile nuclides
I23D                Array, nuclide numbers of fissile nuclides
I29N                Array, nuclide numbers of fissile nuclides
L30N                Array, nuclide numbers of fissile and fissile precursor nuclides
L30D                Array, nuclide numbers of fissile nuclides
N21L                Array, nuclide numbers of fissile nuclides
TP                  Holdup time in processing plant, days
TR                  Operating time on reserve fuel, days
F36                 Plant factor
E36                 Thermal efficiency
W1                  Value, in system, $/kg
W2                  Interest rate, fraction per year
W3                  Unit processing cost, weight basis, $/kg
W4                  Processing plant unit cost, $
WNREW               Processing cost, reference, volume basis
B57                 Scaling factor
W5                  Value of feed, $/kg

Computed Variables

<table>
  <tr>
    <th>Name</th>
    <th>Defining Equation</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>F</td>
    <td>1</td>
    <td>Fission rate, fissions/sec × 10<sup>24</sup></td>
  </tr>
  <tr>
    <td>CIM</td>
    <td>2,25,26, 29-35</td>
    <td>Atom density in material stream, atoms/barn-cm</td>
  </tr>
  <tr>
    <td>CAP</td>
    <td>3</td>
    <td>Neutron capture rate</td>
  </tr>
  <tr>
    <td>CA</td>
    <td></td>
    <td>Neutron absorption rate</td>
  </tr>
  <tr>
    <td>CF</td>
    <td></td>
    <td>Neutron fission rate</td>
  </tr>
  <tr>
    <td>B</td>
    <td>4</td>
    <td>Total neutron absorptions</td>
  </tr>
  <tr>
    <td>VM</td>
    <td>5</td>
    <td>Mean nu</td>
  </tr>
  <tr>
    <td>CN</td>
    <td></td>
    <td>Neutron production rate</td>
  </tr>
</table>

---

## Page 102

<table>
  <tr>
    <th>Name</th>
    <th>Defining Equation</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>FVB</td>
    <td>6</td>
    <td>Neutron balance, neutrons produced per absorption</td>
  </tr>
  <tr>
    <td>S16</td>
    <td>7</td>
    <td>Total neutrons produced</td>
  </tr>
  <tr>
    <td>R</td>
    <td>8</td>
    <td>External recycle rate (recycle to material from other materials)</td>
  </tr>
  <tr>
    <td>V</td>
    <td></td>
    <td>Material volume, cm<sup>3</sup></td>
  </tr>
  <tr>
    <td>SDC</td>
    <td></td>
    <td>Discharge concentration (SDC = CIM for fluid-fuel reactors)</td>
  </tr>
  <tr>
    <td>RCF</td>
    <td></td>
    <td>Recycle fraction</td>
  </tr>
  <tr>
    <td>TS</td>
    <td></td>
    <td>= GPTIME(1). Reference processing cycle time, days</td>
  </tr>
  <tr>
    <td>FISS</td>
    <td>9</td>
    <td>Fission product source</td>
  </tr>
  <tr>
    <td>CR94</td>
    <td>10,12,13, 27,28</td>
    <td>Processing source (internal recycle)</td>
  </tr>
  <tr>
    <td>FRATE</td>
    <td>11,14-16</td>
    <td>Feed rate, atoms/sec</td>
  </tr>
  <tr>
    <td>TRSK</td>
    <td>24</td>
    <td>Capture sink</td>
  </tr>
  <tr>
    <td>BDS</td>
    <td>17</td>
    <td>Decay sink</td>
  </tr>
  <tr>
    <td>PRS</td>
    <td>18</td>
    <td>Processing sink</td>
  </tr>
  <tr>
    <td>D</td>
    <td>19</td>
    <td>Decay source</td>
  </tr>
  <tr>
    <td>TRAS</td>
    <td>20-23</td>
    <td>Transmutation source</td>
  </tr>
  <tr>
    <td>FFFS</td>
    <td>36</td>
    <td>Fraction of fissions in material 1</td>
  </tr>
  <tr>
    <td>BR</td>
    <td>37</td>
    <td>Breeding ratio</td>
  </tr>
  <tr>
    <td>ETA</td>
    <td>38</td>
    <td>Mean eta</td>
  </tr>
  <tr>
    <td>SI</td>
    <td>39</td>
    <td>Inventory in reactor system, kg</td>
  </tr>
  <tr>
    <td>PI</td>
    <td>40,41</td>
    <td>Inventory in processing plant, kg</td>
  </tr>
  <tr>
    <td>RSI</td>
    <td>42,43</td>
    <td>Inventory in reserve, kg</td>
  </tr>
  <tr>
    <td>TOTI</td>
    <td>44</td>
    <td>Inventory total, kg</td>
  </tr>
  <tr>
    <td>FISSI</td>
    <td>45</td>
    <td>Total fissile inventory, kg</td>
  </tr>
  <tr>
    <td>PL</td>
    <td>46</td>
    <td>Fissile loss in processing as fraction of burnup</td>
  </tr>
  <tr>
    <td>YIELD</td>
    <td>47</td>
    <td>Fissile yield, percent of fissile inventory per year</td>
  </tr>
  <tr>
    <td>FRTE</td>
    <td>48</td>
    <td>Feed rate, by material, kg/day</td>
  </tr>
  <tr>
    <td>FRTEI</td>
    <td>49</td>
    <td>Feed rate, total, kg/day</td>
  </tr>
  <tr>
    <td>PDRTE</td>
    <td>50</td>
    <td>Production rate, by material, kg/day</td>
  </tr>
  <tr>
    <td>PDRAI</td>
    <td>51</td>
    <td>Production rate, total, kg/day</td>
  </tr>
  <tr>
    <td>PCRTE</td>
    <td>52</td>
    <td>Processing rate, by material, kg/day</td>
  </tr>
</table>

---

## Page 103

<table>
  <tr>
    <th>Name</th>
    <th>Defining Equation</th>
    <th>Description</th>
  </tr>
  <tr>
    <td>FCRIEI</td>
    <td>53</td>
    <td>Processing rate, total, kg/day</td>
  </tr>
  <tr>
    <td>PE36</td>
    <td>54</td>
    <td>Power, electrical, MW</td>
  </tr>
  <tr>
    <td>FCIC</td>
    <td>55</td>
    <td>Inventory charges, by material, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>FCICI</td>
    <td>56</td>
    <td>Inventory charges, total, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>RC</td>
    <td>51, 58</td>
    <td>Replacement charges, by material, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>RCI</td>
    <td>59</td>
    <td>Replacement charges, total, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>PC</td>
    <td>60</td>
    <td>Processing charges, by material, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>PCI</td>
    <td>61</td>
    <td>Processing charges, total, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>SV</td>
    <td></td>
    <td>Material volume, ft<sup>3</sup></td>
  </tr>
  <tr>
    <td>STS</td>
    <td></td>
    <td>Processing cycle time, days</td>
  </tr>
  <tr>
    <td>PCR</td>
    <td>62</td>
    <td>Production credit, by material, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>PCRI</td>
    <td>63</td>
    <td>Production credit, total, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>FCC</td>
    <td>64</td>
    <td>Fuel-cycle cost, mills/kwhr(e)</td>
  </tr>
  <tr>
    <td>ANDX</td>
    <td>65</td>
    <td>Neutron absorptions, by material</td>
  </tr>
  <tr>
    <td>ANDI</td>
    <td>66</td>
    <td>Neutron absorptions, total, normalized to ETA</td>
  </tr>
  <tr>
    <td>RPIV</td>
    <td>67</td>
    <td>Neutron captures, total, normalized to ETA</td>
  </tr>
  <tr>
    <td>CPIV</td>
    <td>68</td>
    <td>Fissions, total, normalized to ETA</td>
  </tr>
  <tr>
    <td>TOTALI</td>
    <td>69</td>
    <td>Total inventory, kg</td>
  </tr>
  <tr>
    <td>RSIV</td>
    <td>70</td>
    <td>Processing removal rate, kg/day</td>
  </tr>
  <tr>
    <td>CALC</td>
    <td>71-74</td>
    <td>Calculated value for recycle fraction</td>
  </tr>
  <tr>
    <td>BCD</td>
    <td>75</td>
    <td>Processing source (external recycle)</td>
  </tr>
  <tr>
    <td>A1</td>
    <td>76</td>
    <td>Decay source</td>
  </tr>
  <tr>
    <td>A2</td>
    <td>77</td>
    <td>Decay and removal sink</td>
  </tr>
  <tr>
    <td>A3</td>
    <td>78</td>
    <td>Burnup</td>
  </tr>
  <tr>
    <td>A4</td>
    <td>79</td>
    <td>Transmutation source</td>
  </tr>
  <tr>
    <td>A</td>
    <td>80</td>
    <td>Net sink</td>
  </tr>
</table>

Equations in ERCM

Fission rate

\[
F = P*3.1E-8
\]

---

## Page 104

A.5

Atom density

\[
\mathrm{CIM}(I,J) = \mathrm{CIMI}(I,J) \quad \text{all } I,J
\] (A.2)

Capture rate

\[
\mathrm{CAP}(I,J) = \mathrm{CA}(I,J) - \mathrm{CF}(I,J) \quad I \leq 50
\] (A.3)

Total neutron absorptions

\[
B = \sum_{J=1}^{\mathrm{MATS}} \sum_{I=1}^{200} \mathrm{CIM}(I,J) \cdot \mathrm{CA}(I,J)
\] (A.4)

Mean nu

\[
\mathrm{VM} = \frac{\sum_{J=1}^{\mathrm{MATS}} \sum_{I=1}^{20} \mathrm{CIM}(I,J) \cdot \mathrm{CN}(I,J)}{\sum_{J=1}^{\mathrm{MATS}} \sum_{I=1}^{20} \mathrm{CIM}(I,J) \cdot \mathrm{CF}(I,J)}
\] (A.5)

Neutron balance

\[
\mathrm{FVB} = \mathrm{F} \cdot \mathrm{VM} / B
\] (A.6)

Total neutrons produced

\[
S16 = \sum_{J=1}^{\mathrm{MATS}} \sum_{I=1}^{50} \mathrm{CIM}(I,J) \cdot \mathrm{CN}(I,J)
\] (A.7)

External recycle rate

\[
R[I,J] = \sum_{JP=1}^{\mathrm{MATS}} \sum_{\substack{\mathrm{IPC}=\mathrm{IP}(I,1) \\ \mathrm{IPC} \neq 0}}^{\mathrm{IP}(I,2)} ((V(JP) \cdot \mathrm{SDC}(\mathrm{IPC},JP) \cdot \mathrm{E}(\mathrm{IPC},JP) \cdot (1.0 - \mathrm{SCE}(\mathrm{IPC},JP))) \cdot \mathrm{RCF}(\mathrm{IPC},JP,J)) / \mathrm{TS}(JP))
\] (A.8)

for \( \mathrm{IPC} \neq I \)
\( \mathrm{IPC} = I \) and \( JP \neq J \)

---

## Page 105

A.6

Fission product source

\[
\text{FISS}(I,J) = \text{FVB} \sum_{IJ=1}^{13} \text{CIM}(IJ,J) \times \text{CF}(IJ,J) \times \text{Y}(I,J)
\]

\[
I > 21 \text{ except } 24 \tag{A.9}
\]

Feed rate and processing source equations:

For \( M655(I,J) = 0 \)

\[
\text{CR94}(I,J) = 0.0 \tag{A.10}
\]

\[
\text{FRATE}(I,J) = 0.0 \tag{A.11}
\]

For \( M655(I,J) = 1 \)
  If \( \text{IP}(I+1,1) = I \)
  or
    If \( \text{IP}(I+1,2) = I \) \( \text{CR94}(I,J) = 0.0 \) \tag{A.12}
    If \( \text{IP}(I+1,1) \neq I \) and \( \text{IP}(I+1,2) \neq I \)
      \[
      \text{CR94}(I,J) = V(J) \times E(I,J) \times (1.0 - \text{SCE}(I,J)) \times \text{RCF}(I,J,J) / \text{TS}(J) \tag{A.13}
      \]
      \[
      \text{FRATE}(I,J) = \text{CIM}(I,J) \times (\text{TRSK}(I,J) + \text{BDS}(I,J) + \text{PRS}(I,J) - \text{CR94}(I,J))
      \]
      \[
      - (R(I,J) + \text{FISS}(I,J) + \text{TRAS}(I,J) + D(I,J)) \tag{A.14}
      \]

For \( M655(I,J) = 2 \)

\[
\text{FRATE}(I,J) = (Q(I,J)/\text{AMASS}(I)) \times 6.9710648 \times 10^{-3} \tag{A.15}
\]

For \( M655(I,J) = 3 \)

\[
\text{FRATE}(I,J) = Q(I,J) \times \text{FRATE}(\text{ISTAR}(I,J),J) \tag{A.16}
\]

Beta decay sink coefficient

\[
\text{BDS}(I,J) = V(J) \times \text{AMBA}(I) \tag{A.17}
\]

Processing removal sink coefficient

\[
\text{PRS}(I,J) = V(J) \times E(I,J) / \text{TS}(J) \tag{A.18}
\]

---

## Page 106

A.7

Beta decay source rate

\[
D(I,J) = V(J) * \sum_{\substack{ID1=ID(I,1) \\ ID1\neq 0}}^{ID(I,2)} CIM(ID1,J)*AMBA(ID1)
\] (A.19)

Transmutation source rate

\[
TRAS(I,J) = FVB * \sum_{\substack{IT1=IT(I,1) \\ IT1\neq 0}}^{IT(I,2)} CIM(IT1,J)*CAP(IT1,J)
\] (A.20)

\[
TRAS(I,J) = FVB * \sum_{\substack{IT1=IT(I,1) \\ IT1\neq 0}}^{IT(I,2)} CIM(IT1,J)*CA(IT1,J)
\] (A.21)

\[
TRAS(223,J) = FVB*CIM(222,J)*CA(222,J)*0.47
\] (A.22)

\[
TRAS(224,J) = FVB*CIM(222,J)*CA(222,J)*0.53
\] (A.23)

Transmutation sink coefficient

\[
TRSK(I,J) = FVB*CA(I,J)
\] (A.24)

Atom-density equations:

For N(I,J) = 0

\[
CIM(I,J) = CIMI(I,J)
\] (A.25)

For N(I,J) = 1

If \( M655(I,J) = 1 \)

\[
CIM(I,J) = \frac{FRATE(I,J)+R(I,J)+FISS(I,J)+TRAS(I,J)+D(I,J)}{TRSK(I,J)+BDS(I,J)+PRS(I,J)-CR94(I,J)}
\] (A.26)

If \( M655(I,J) \neq 1 \)

If \( IP(I+1,1) = I \)

or

If \( IP(I+1,2) = I \) \( CR94(I,J) = 0.0 \) (A.27)

---

## Page 107

A.8

If IP(I+1,1) \neq I and IP(I+1,2) \neq I

\[
\text{CR94}(I,J) = \frac{V(J)*E(I,J)*(1.0 - \text{SCE}(I,J))*\text{RCF}(I,J,J)}{\text{TS}(J)} \tag{A.28}
\]

\[
\text{CIM}(I,J) = \frac{\text{FRATE}(I,J)+\text{R}(I,J)+\text{FISS}(I,J)+\text{TRAS}(I,J)+\text{D}(I,J)}{\text{TRSK}(I,J)+\text{BDS}(I,J)+\text{PRS}(I,J)-\text{CR94}(I,J)} \tag{A.29}
\]

For N(I,J) = 2

\[
\text{CIM}(I,J) = \text{CIM}(I,J) + \frac{\sum_{JJ=1}^{MATS} \sum_{II=1}^{N200} \text{CIM}(II,JJ)*\text{CA}(II,JJ) - \sum_{JJ=1}^{MATS} \sum_{II=1}^{50} \text{CIM}(II,JJ)*\text{CN}(II,JJ)}{\text{CN}(I,J)} \tag{A.30}
\]

For N(I,J) = 3

\[
\text{CIM}(I,J) = B*\text{CIMI}(I,J) \tag{A.31}
\]

For N(I,J) = 4
(Option for \(^{235}\mathrm{U}\) only)

A31 = \text{CIM}(3,J)*\text{CA}(3,J)
A51 = \text{CIM}(5,J)*\text{CA}(5,J)
A11 = \text{CIM}(1,J)*\text{CA}(1,J)
A41 = \text{CIM}(4,J)*\text{CA}(4,J)
A21 = \text{CIM}(2,J)*\text{CA}(2,J)
F31 = \text{CIM}(3,J)*\text{CF}(3,J)
F51 = \text{CIM}(5,J)*\text{CF}(5,J)

\[
\text{FA016} = \frac{A51 + A51 - A11 - A41 + A21 + A21}{(F31 + F51)*V(J)} \tag{A.32}
\]

UAL = 3.452E-5*P*F36*Q(I,J)*FA016

UB2 = \frac{0.863E-4*P*F36*\text{CA}(1,J)}{V(J)}

TAR = ISTAR(I,J)

BT1 = UB2*TAR

---

## Page 108

A.9

EX1 = \( \frac{1.0 - \exp(-BT1)}{BT1} \)

UAB = \( \frac{UA1}{UB2} \)

EIB = UAB - (Q(I,J)*(CIMI(3,J) + CIMI(5,J))

\[
\text{CIM}(I,J) = \text{UAB} - (\text{EX1} \times \text{EIB})
\] (A.32)

For N(I,J) = 5
(delayed neutron nuclide)

\[
\text{CIM}(I,J) = \frac{1}{B*CA(I,J)} * \sum_{M=1}^{MATS} \left[ \sum_{K=1}^{13} \text{CIM}(K,M)*\text{CN}(K,M) \right.
\]
\[
\left. * \sum_{L=1}^{6} \frac{\text{BETA}(K,L)*(1.0-\exp(-\text{AMA3}(L)*B55))*(1.0-\exp(-\text{AMA3}(L)*B56))}{\text{AMA5}(L)*B55*(1.0-\exp(-\text{AMA5}(L)*(B55+B56))} \right]
\] (A.33)

For N(I,J) = 6
(fixed poison fraction)

\[
\text{CIM}(I,J) = \frac{\text{N21L}(N21K)}{\text{B*CA}(I,J)} * \frac{\text{XE21}(J) * \sum_{K=N21L(1)} \text{CIM}(K,J)*\text{CA}(K,J)}{\text{B*CA}(I,J)}
\] (A.34)

For N(I,J) = 7
(lumped fission product)

\[
\text{CIM}(I,J) = \frac{\sum_{II=1}^{250} \text{CIM}(II,J)*\text{CA}(II,J)}{\text{INE}(II,J)=0} * \frac{1}{\text{B*CA}(I,J)}
\] (A.35)

INE(II,J)≠0 for fission products treated specifically in MODRIC.

---

## Page 109

Equations in ERCOUT

Fraction of fission in material 1 (fuel)

\[
\text{FFFS} = \frac{\sum_{I=1}^{N50} \text{CIM}(I,1)*\text{CF}(I,1)}{\sum_{J=1}^{\text{MATS}} \sum_{I=1}^{N50} \text{CIM}(I,J)*\text{CF}(I,J)}
\] (A.36)

Breeding ratio

\[
\text{BR} = \frac{\sum_{J=1}^{\text{MATS}} \left[ \sum_{K=\text{L22NL}(1)}^{\text{L22NL}(K22NL)} \text{CIM}(K,J)*\text{CAP}(K,J) - \sum_{K=\text{L22N2}(1)}^{\text{L22N2}(K22N2)} \text{CIM}(K,J)*\text{CA}(K,J) \right]}{\sum_{J=1}^{\text{MATS}} \sum_{K=\text{L22D}(1)}^{\text{L22D}(K22D)} \text{CIM}(K,J)*\text{CA}(K,J)}
\] (A.37)

Mean eta

\[
\text{ETA} = \frac{B}{\sum_{J=1}^{\text{MATS}} \sum_{K=\text{L23D}(1)}^{\text{L23D}(K23D)} \text{CIM}(K,J)*\text{CA}(K,J)}
\] (A.38)

Material inventory in kg

\[
\text{SI}(I,J) = \frac{\text{CIM}(I,J)*V(J)*\text{AMASS}(I)}{602.3} \quad I = 1,16 \quad J = 1,\text{MATS}
\] (A.39)

Processing inventory in kg

\[
\text{PI}(I,J) = \frac{\text{SDC}(I,J)*V(J)*E(I,J)*\text{TP}(J)*\text{AMASS}(I)}{\text{TS}(J)*602.3} \quad I = 1,16 \quad J = 1,\text{MATS}
\] (A.40)

Exception:

IF \( I = 2 \) and \( \text{IF}(3,1) = 2 \) or \( \text{IP}(3,2) = 2 \)

\[
\text{PI}(2,J) = \frac{\text{SDC}(2,J)*V(J)*E(2,J)*\text{AMASS}(2)}{\text{AMBA}(2)*\text{TS}(J)*602.3}
\] (A.41)

---

## Page 110

A.11

SI(I,J) = 0.0 }   I = 17,N200
PI(I,J) = 0.0 }   J = 1,MATS
Reserve inventory in kg

RSI(I,J) = 0.0   I = 1,N200   if N(I,J) \neq 2   (A.42)
                J = 1,MATS

If   N(I,J) = 2

\[
\text{RSI}(I,J) = \frac{F*VM * \left[ \sum_{IX=IT(I,2)} \text{CIM}(IX,J)*\text{CA}(IX,J) - \sum_{IX=IT(I,1)} \text{CIM}(IX,J)*\text{CAP}(IX,J) \right]}{B*602.3} * \text{AMAS}*1.1*\text{TR}(J) \tag{A.43}
\]

Total inventory in kg

\[
T\text{OTI}(I,J) = \text{SI}(I,J) + \text{PI}(I,J) + \text{RSI}(I,J) \tag{A.44}
\]

Fissionable inventory in kg

\[
\text{FISSI} = \sum_{J=1}^{\text{MATS}} \sum_{K=\text{L29N}(1)}^{\text{L29N}(K29N)} \text{SI}(K,J) + \text{PI}(K,J) + \text{RSI}(K,J) \tag{A.45}
\]

Processing losses

\[
\text{PL} = \frac{\sum_{J=1}^{\text{MATS}} \frac{V(J)}{\text{TS}(J)} * \sum_{K=\text{L30N}(1)}^{\text{L30N}(K30N)} \text{SDC}(K,J)*\text{E}(K,J)*\text{SCE}(K,J)}{\frac{F*VM}{B} * \sum_{J=1}^{\text{MATS}} \sum_{K=\text{L30D}(1)}^{\text{L30D}(K30D)} \text{CIM}(K,J)*\text{CA}(K,J)} \tag{A.46}
\]

Yield

\[
\text{YIELD} = \frac{37.8*VM*P*F36*(BR-1.0-PL)}{\text{ETA}*FISSI} \tag{A.47}
\]

Feed rate in kg/day

\[
\text{FRTE}(I,J) = \text{FRATE}(I,J)*\text{AMASS}(I)*143.4501 \quad I = 1,N50 \quad J = 1,MATS \tag{A.48}
\]

---

## Page 111

A.12

\[
\text{FRTEI}(I) = \sum_{J=1}^{\text{MATS}} \text{FRTE}(I,J) \qquad I = 1, N50 \tag{A.49}
\]

Production rate in kg/day

\[
\text{PDRTE}(I,J) = \frac{\text{SDC}(I,J)*V(J)*E(I,J)*(1.0 - \text{SCE}(I,J))*\text{AMASS}(I)*143.4501}{\text{TS}(J)} \tag{A.50}
\]
\[
\qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \q

---

## Page 112

A.13

Replacement charges in mills/kwhr(e)

\[
RC(I,J) = \frac{0.0417*FRTE(I,J)*W5(I,J)}{PE36} \quad \text{if } M655(I,J) \neq 0 \tag{A.57}
\]

\[
RC(I,J) = 0.0 \quad \text{if } M655(I,J) = 0 \quad I = 1, N50 \\
\quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad J = 1, MATS \tag{A.58}
\]

\[
RCI(I) = \sum_{J=1}^{MATS} RC(I,J) \quad I = 1, N50 \tag{A.59}
\]

Processing costs in mills/kwhr

\[
PC(I,J) = \frac{PCRTE(I,J)*W5(I,J)*0.0417}{PE36}
\]
\[
+ \frac{WL(I,J)*(PCRTE(I,J)*F36)**B57*0.114E-3}{PE36*F36}
\]
\[
+ \frac{WNEW(I,J)*0.0417 * \left[ \frac{SV(J)*E(I,J)}{STS(J)} \right] **B57}{PE36} \tag{A.60}
\]
\[
\quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad I = 1, N50 \\
\quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad J = 1, MATS
\]

\[
PCI(I) = \sum_{J=1}^{MATS} PC(I,J) \quad I = 1, N50 \tag{A.61}
\]

Production credits in mills/kwhr(e)

\[
PCR(I,J) = \frac{0.0417*PDRTE(I,J)*WL(I,J)}{PE36} \quad I = 1, N50 \\
\quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad J = 1, MATS \tag{A.62}
\]

\[
PCRI(I) = \sum_{J=1}^{MATS} PCR(I,J) \quad I = 1, N50 \tag{A.63}
\]

---

## Page 113

A.14

Fuel-cycle costs in mills/kwhr(e)

\[
\text{FCC} = \sum_{J=1}^{\text{MATS}} \sum_{I=1}^{N50} \text{FCIC}(I,J) + \text{RC}(I,J) + \text{PC}(I,J) - \text{PCR}(I,J) \tag{A.64}
\]

Neutron absorptions

\[
\text{ANDX}(I,J) = \text{CIM}(I,J) * \text{CA}(I,J) \tag{A.65}
\]

\[
\text{ANDI}(I) = \text{ETA} * \sum_{J=1}^{\text{MATS}} \text{ANDX}(I,J) \tag{A.66}
\]

Neutron captures

\[
\text{RPIV}(I) = \text{ETA} * \sum_{J=1}^{\text{MATS}} \text{CIM}(I,J) * \text{CAP}(I,J) \tag{A.67}
\]

Fissions

\[
\text{CPIV}(I) = \text{ETA} * \sum_{J=1}^{\text{MATS}} \text{CTM}(I,J) * \text{CF}(I,J) \tag{A.68}
\]

Total inventory

\[
\text{TOTALI}(I) = \sum_{J=1}^{\text{MATS}} \text{SI}(I,J) + \text{PI}(I,J) + \text{RSI}(I,J) \tag{A.69}
\]

Processing removal rate, kg/day

\[
\text{RSIV}(I) = \sum_{J=1}^{\text{MATS}} \text{SDC}(I,J) * \text{V}(J) * \text{E}(I,J) * \text{SCE}(I,J) * \text{AMASS}(I) * 143.4501 / \text{TS}(J) \tag{A.70}
\]

Equations in CYC18

Recycle fractions

If CALC \( \geq 1.0 \)
  \[
  \text{RCF}(I,1,1) = 1.0 \\
  \text{RCF}(I,1,2) = 0.0 \\
  \text{RCF}(I,1,3) = 0.0
  \]

---

## Page 114

RCF(I,2,1) = 1.0
RCF(I,2,2) = 0.0
RCF(I,2,3) = 0.0
RCF(I,3,1) = 1.0
RCF(I,3,2) = 0.0
RCF(I,3,3) = 0.0
If CALC < 1.0
    M655(I,J) = 0
If J655(I,J) = 1
    RCF(I,1,1) = CALC

    CALC = \frac{A(I,1) - BCD(I,2) - BCD(I,3)}{BCD(I,1)} \tag{A.71}

If J655(I,J) = 2
    RCF(I,1,1) = CALC
    RCF(I,2,1) = CALC
    RCF(I,3,1) = CALC

    CALC = \frac{A(I,1)}{(BCD(I,1) + BCD(I,2) + BCD(I,3))} \tag{A.72}

If J655(I,J) = 3
    RCF(I,3,1) = CALC

    CALC = \frac{A(I,1) - BCD(I,1) - BCD(I,2)}{BCD(I,3)} \tag{A.73}

If J655(I,J) = 4
    RCF(I,2,1) = CALC
    RCF(I,3,1) = CALC

    CALC = \frac{A(I,1) - BCD(I,1)}{BCD(I,2) - BCD(I,3)} \tag{A.74}

Processing source

    BCD(I,J) = \sum_{\substack{LAL=IP(I,1) \\ LAL\neq 0}} \frac{SDC(LAL,J)*V(J)*E(LAL,J)*(1.0 - SCE(LAL,J))}{TS(J)} \tag{A.75}

---

## Page 115

A.16

Decay source

\[
A1(I,1) = \sum_{\substack{ID1=ID(I,1) \\ ID1 \neq 0}}^{ID(I,2)} CIM(ID1,1)*V(1)*AMBA(ID1)
\] (A.76)

Decay and removal sink

\[
A2(I,1) = V(1)*\left[ CIM(I,1)*AMBA(I) + \frac{SDC(I,1)*E(I,1)}{TS(I)} \right]
\] (A.77)

Burnup

\[
A3(I,1) = CA(I,1)*CIM(I,1)
\] (A.78)

Transmutation source

\[
A4(I,1) = \sum_{\substack{IT1=IT(I,1) \\ IT1 \neq 0}}^{IT(I,2)} CIM(IT1,1)*CAP(IT1,1)
\] (A.79)

Net sink

\[
A(I,1) = FVB*(A3 - A4) - A1 + A2
\] (A.80)

---

## Page 116

B.1

Appendix B

BASIC MODRIC EQUATIONS

The following description of the basic MODRIC equations is taken from Ref. 1.

The diffusion equation which describes the neutron flux \( \phi(r,g) \) at a point r in the reactor within the energy group g has the form:

\[
\nabla^2 \phi(r,g) + R(r,g) \, \phi(r,g) + S(r,g) = 0 \tag{B.1}
\]

where

\[
R(r,g) = \frac{\sum_{i=g+1}^{g+10} U_i^g}{D} - B^2, \tag{B.2}
\]

\[
S(r,g) = \frac{\chi_g^f(r) + \sum_{i=g-10}^{g-1} \Delta u_i U_i^g \, \phi(r,i)}{D(\Delta u_g)}. \tag{.3}
\]

For the geometries here \( \nabla^2 \phi \equiv \phi'' + \frac{\rho}{r} \phi' \), where

\( \rho = 0 \) for a slab,
\( = 1 \) for a cylinder,
\( = 2 \) for a sphere.

In order to state the problem in its entirety, it is convenient to change the notation so that the dependence of the variables and parameters on a particular energy group is omitted. Thus, the diffusion equation can be written:

\[
\phi''(r) + \frac{\rho}{r} \phi'(r) + R(r) \, \phi(r) + S(r) = 0 \tag{B.4}
\]

The boundary conditions at the origin (\( r = 0 \)) and the outer boundary* (\( r = R_N \)) are:

* May include the extrapolated distance.

---

## Page 117

B.2

\[
a \phi(0) + 2b D \phi'(0) = c \tag{B.5}
\]
\[
d \phi(R_N) + 2e D \phi'(R_N) = f \tag{B.6}
\]

where a, b, c, d, e, and f are parameters which can vary with the energy group.

Another type of boundary condition occurs between regions at radius \( R_I \). This takes the following form for an interface with no shell:

\[
[\phi(R_I) - 2D \phi'(R_I)]_- = [\phi(R_I) - 2D \phi'(R_I)]_+ \tag{B.7}
\]
\[
[\phi(R_I) + 2D \phi'(R_I)]_- = [\phi(R_I) + 2D \phi'(R_I)]_+ \tag{B.8}
\]

where the - and + signs refer to values at the left and right of the interface respectively. An interface with a shell is a subregion from \( R_I \) to \( R_J \) with attenuation of the neutron currents given by the following:

\[
G R_I^0 [\phi(R_I) - 2D \phi'(R_I)]_- = R_J^0 [\phi(R_J) - 2D \phi'(R_I)]_+ \tag{B.9}
\]
\[
R_I^0 [\phi(R_I) + 2D \phi'(R_I)]_- = H R_J^0 [\phi(R_J) + 2D \phi'(R_J)]_+ \tag{B.10}
\]

Again, G and H can vary with energy group. The - and + signs refer to values to the left of \( R_I \) and the right of \( R_J \) respectively. We can use Eqs. (B.9) and (B.10) for the special case of no shell by setting \( R_I = R_J \). For continuity of the flux and current across the interface, \( G = H = 1 \), but this is not necessary if desired otherwise.

---

## Page 118

B.3

Nomenclature

r = Radial distance for a cylinder or sphere, longitudinal distance through a slab

g = Lethargy group index

\( \phi(r,g) \) = Neutron flux per unit lethargy at distance r in group g

\( \sigma_a^g \) = Macroscopic absorption cross section* for group g

\( \sigma_s^g \) = Macroscopic scattering cross section* for heavy elements from group g to group i

\( \sigma_f^g \) = Macroscopic fission cross section* in group g multiplied by the neutrons/fission

\( B^2 \) = Transverse buckling

D = Diffusion coefficient*

\( \Delta u_g \) = Lethargy width of group g

\( \chi_g \) = Fraction of fission neutrons emitted in group g

\( f(r) \) = Fission density at distance r

\( R(r,g) \) = Removal term in diffusion equation

\( S(r,g) \) = Source term in diffusion equation

* Assumed to be constant over a region, but can vary with g.

---

## Page 119

C.1

Appendix C

FISSION PRODUCT TREATMENT*

The fission-product reaction rate coefficient is obtained by reference to a specified standard absorber:

\[
C^{FP} = C^R \frac{\bar{\sigma}^{FP}}{\bar{\sigma}^R},
\] (C.1)

where
\( C^{FP} \) = fission-product reaction rate coefficient,
\( C^R \) = reference material reaction rate coefficient,
\( \bar{\sigma}^{FP} \) = effective fission-product absorption cross section,
\( \bar{\sigma}^R \) = effective reference material absorption cross section.

The effective cross section ratio is obtained from a two-group formulation:

\[
\frac{\bar{\sigma}^{FP}}{\bar{\sigma}^R} = \frac{(\sigma_1 \phi_1 / \phi_2 + \sigma_2)^{FP}}{(\sigma_1 \phi_1 / \phi_2 + \sigma_2)^R},
\] (C.2)

where

\[
\sigma_1 = \text{fast absorption cross section} = \frac{\int_0^{u_{th}} \sigma_a(u) \, du}{u_{th}} = \frac{(RI)_a}{u_{th}},
\]

\( \bar{\sigma}_2 \) = absorption cross section averaged over the thermal flux,
\( \phi_1 \) = fast flux,
\( \phi_2 \) = average thermal flux.

For a two-group treatment, all neutrons removed from the fast group must either be absorbed or leak from the reactor while thermal:

\[
\sum_{R_1} \phi_1 = \sum_{a_2} \phi_2 + DB^2 \phi_2.
\] (C.3)

Ignoring leakage,

* This section has been revised from Ref. 2.

---

## Page 120

C.2

\[
\frac{\phi_1}{\phi_2} = \frac{\Sigma_{a2}}{\Sigma_{R1}}.
\] (C.4)

Also,

\[
\sigma_2 = f \, \sigma_a^{2200},
\] (C.5)

where

f = thermal spectrum factor = \( \sqrt{\left( \frac{2}{\pi} \right) \left( \frac{298}{T + 273} \right)} \) for a Maxwell-Boltzmann distribution,
\( \sigma_a^{2200} = 2200 \) m/s absorption cross section.

Substituting Eqs. (C.2), (C.4), and (C.5) into (C.1) gives

\[
C^{FP} = C^R \left[ \frac{(K(RI) + \sigma_a^{2200})^{FP}}{\alpha} \right],
\] (C.6)

where

\[
K = \frac{\Sigma_{a2}}{\Sigma_{R1}} \frac{f}{\Delta u},
\]

\[
\alpha = (K(RI) + \sigma_a^{2200})^R.
\]

K is calculated as follows:

K = WS,
W = \( \frac{1}{f \, \Delta u} \) = input
S = \( \frac{\Sigma_{a2}}{\Sigma_{R1}} \) = value automatically calculated by MODRIC for the composition being studied.

The nuclear constants for a 1/v absorber with a 2200 m/s cross section of 1.0 barns are built into the code. Therefore, the reference element must correspond to an artificial element in MODRIC which has cross sections for a 1/v absorber with \( \sigma_a^{2200} = 1.0 \).

Certain important fission products may be calculated explicitly by the multigroup diffusion calculation in MODRIC, using fission product option 2. Cross sections for such nuclides must be provided in the usual format on the cross section tape.

---

## Page 121

Appendix D
THE PROCESSING STUDY OPTION

An Alternative Calculation of Fission-Product Poisoning

For some applications it is necessary to compute the fission-product poisoning using a model other than the first-order removal process considered in the ERC calculations. An option has been provided in RCD with which it is possible to call a subroutine, named BELL, to be supplied by the user, to perform an alternative calculation of the lumped fission-product poisoning (refer to card B-1). If this option is designated, equilibrium concentrations will be computed in the ERC calculation for only those nuclides treated explicitly in the MODRIC diffusion calculation. When both the diffusion and equilibrium calculations have converged to within the specified limits for a given value of the lumped fission-product concentration, the program will call subroutine BELL to obtain a new estimate of the lumped fission-product concentration. This subroutine is called with the following argument list: SUBROUTINE BELL (C0NC, ABSRC, HR, Y, BAL, P8, SV, RIFAC, ALPHA, FCC, C0NCFF, ETA). The variables C0NC and ABSRC are each dimensioned for fifty values in the calling program and contain, using the ERC numbering system, the atom densities, in atoms/barn-cm, and the relative absorption rates per unit atom density, absorption/(fissile absorption-atom/barn-cm), for the ERC principle nuclides. The definitions of the remaining variables are:

BR = breeding ratio,
Y = fuel yield, percent per annum,
BAL = ratio of two previous iterations of the converged equilibrium calculation,
P8 = reactor thermal power, MW,
SV = fuel salt volume, ft^3,
RIFAC = resonance integral factor, flux per unit lethargy/thermal flux,
ALPHA = spectrum-averaged neutron cross section for a 1/v absorber whose 2200 m/sec cross section is 1.0 barn, barns,
FCC = fuel-cycle cost, mills/kwhr(e),

---

## Page 122

C\(\bar{O}\)NCFP = new value of lumped fission-product concentration computed by subroutine BELL, atoms/barn-cm,

ETA = effective value of \(\eta\epsilon\), neutrons produced/fissile absorption.

With the exception of the variable C\(\bar{O}\)NCFP, the values of all the arguments are computed by ROD for use by subroutine BELL. BELL uses the information in the argument list, and an independent set of fission yields, decay schemes, thermal neutron cross sections, and resonance integrals to compute the fission-product inventories and poisoning for a given set of processing conditions. The individual fission-product poisonings are summed, and this lumped fission-product poisoning is used to compute the concentration of the reference 1/v absorber which would produce the same poisoning. This concentration is the value of the variable C\(\bar{O}\)NCFP which is returned to the calling program in ROD. The diffusion and equilibrium calculations are repeated using the new value of the lumped fission-product concentration, and the process is continued until the lumped fission-product concentration from two successive iterations converges to within a predetermined relative error. At this point the entire process may be repeated for another set of processing conditions, or the calculations may be terminated. When using this option to calculate the poisoning by the lumped fission products it is necessary to remove the permanent fission product data from the ERC input and to specify atom-density option 0 on ERC input card B-22 for the lumped fission-product nuclide. This specifies that the value of the lumped fission-product concentration is not to be changed in the equilibrium calculation.