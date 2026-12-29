# 6 Electrical Installation Considerations

## 6.1 Cable Requirements

Follow these requirements for the mains and motor cables used in the drive system.

- Select and install mains cables and motor cables according to the local safety regulations, the input voltage, and the load current of the drive.

- Use motor cables rated for at least 70 °C (158 °F) surface temperature. If sufficient airflow at motor cable terminals in the cabinet cannot be ensured, use cables rated for 90 °C (194 °F). Consider the operating temperature of the mains terminals and make sure that the mains cables do not overheat near the input terminals.

- Use symmetrical power cabling with power units connected in parallel. Each power unit must have the same number of cables with an equal cross-section and equal length.

The maximum number of power unit cables and bolts sizes can be found in 10.4.1 <u>General Cable Size Information.</u>

**Only use symmetrical and shielded 3-phase motor cables.** See Figure 31. Do not use symmetrical and shielded 3-phase cable with individual shield for each phase conductor or single-core phase conductors and PE with or without shield, see Figure 32.

To reach C3 EMC performance, use shielded motor and mains cables and ensure 360° grounding of the motor and mains cable shield at both ends.

![](_img/p0047-10.png){width=682px}

**Figure 31: Recommended Cable Types for Mains and Motor Cabling**

![](_img/p0047-12.png){width=696px}

**Figure 32: Not Recommended Motor Cable Types**

![](_img/p0047-14.png){width=696px}

## 6.2 Grounding Principles

Ground the product in accordance with applicable standards and directives.

<span id="page-48"></span>

According to IEC 60364-5-54; 543.1, unless local wiring regulations state otherwise, the cross-sectional area of the protective grounding conductor must be at least ½ times of the phase conductor and made of the same material when the phase conductor cross-section is above 35 mm<sup>2</sup> (AWG 2).

The connection must be fixed.

## 6.3 Grounding the Products

1. Ground the products at the grounding spots.

![](_img/p0048-05.png){width=638px}

**Figure 33: Grounding Stud of the System Module without Integration Unit and Grounding Terminal of the Filters and System Modules with Integration Unit**

![](_img/p0048-07.png){width=652px}

## 6.4 Installing an NFE and an Inverter Module in C3 Environment

**NOTICE**

##### DAMAGE TO THE DRIVE FROM INCORRECT EMC LEVEL

The EMC level requirements for the drive depend on the installation environment. An incorrect EMC level can damage the drive.

l Before connecting the drive to the mains, make sure that the EMC level of the drive is correct for the mains.

When the combination of NFE and inverter modules is ordered as C3/C4, the default setting for the inverter is C4. When used with the NFE module, change the EMC level of the inverter module to C3.

With the combination of AFE and inverter modules, an HF filter is not required. Thus when ordered as C3/C4, the default setting is correct.

1. To change the setting of the inverter module to C3, change the parameter HF DC-link Filter Mode value to 1.

<span id="page-49"></span>

Do not use this setting in any other case.

## 6.5 Prerequisites for Cable Installation

**Table 11: Minimum Distances from Motor Cables to Other Cables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Distance to other cables</strong><br><strong>[m (ft)]</strong></th><th><strong>Length of the shielded motor cable</strong><br><strong>[m (ft)]</strong></th></tr>
<tr><td>0.3 (1.0)</td><td>≤ 50 (164)</td></tr>
<tr><td>1.0 (3.3)</td><td>≤ 150 (492)</td></tr>
</table>
</div>

1. Before starting, make sure that none of the components of the drive is live. Read all safety precautions in this guide and other documents available for this product.

2. Make sure that the motor cables are sufficiently far from other cables.

3. The motor cables must cross other cables at an angle of 90°.

4. If it is possible, do not put the motor cables in long parallel lines with other cables.

5. If the motor cables are in parallel with other cables, obey the minimum distances (see <u>Table 11).</u>

6. The distances are also valid between the motor cables and the signal cables of other systems.

7. The maximum length of shielded motor cables is 150 m (492 ft). If the used motor cables are longer, contact the vendor to get more information. The motor cable length is based on the maximum number of cables for each frame. For example, the 590 A inverter module is based on 3 parallel cables, and the 880 A inverter module on 4 parallel cables. The default motor cable operating capacitance is 0.75 nF/m. If some other cable type is used, or the number of cables connected in parallel does not match with recommendations, the maximum motor cable length must be derated so that the maximum total motor cable capacitance is not exceeded.

   - a. Default maximum motor cable setup for IM11: 4x(3x120+70) mm<sup>2</sup> , 150 m, 0.75 nF/m → CTOT = 4 x 150 m x 0.75 nF/m = 450 nF = CMAX

   - b. Example where the number of motor cables connected in parallel is higher than the default: 6x(3x120+70) mm<sup>2</sup> , 100 m, 0.75 nF/m → CTOT = 6 x 100 m x 0.75 nF/m = 450 nF = CMAX

   - c. Example where the motor cable capacitance is higher than the default: 4x(3x120+70) mm<sup>2</sup> , 130 m, 0.85 nF/m → CTOT = 4 x 130 m x 0.85 nF/m = 442 nF < CMAX

8. The maximum cable length of the filters is also 150 m (492 ft).

9. Only use symmetrical and shielded motor cables.

10. Use symmetrical power cabling with power units connected in parallel. Each power unit must have the same number of cables with an equal cross-section and equal length.

11. Perform the cable insulation checks if necessary.

<span id="page-50"></span>

![](_img/p0050-01.png){width=638px}

**Figure 34: Cabling Principle**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Grounding of the control cable</td><td>2</td><td>Control cable</td></tr>
<tr><td>3</td><td>Grounding conductor</td><td>4</td><td>PE busbar</td></tr>
<tr><td>5</td><td>Mains cables</td><td>6</td><td>Grounding of the enclosure</td></tr>
<tr><td>7</td><td>Motor cables</td><td>8</td><td>Strain relief</td></tr>
<tr><td>9</td><td>The grounding clamp, 360° grounding</td><td>10</td><td>Grounding of the system module to the PE busbar</td></tr>
</table>
</div>

## 6.6 Recommended Installation of Motor Cables

If the power units are connected in parallel without output filters or only with a common-mode filter, the recommended common coupling point of motor cables is at the motor terminals. It is also possible to use an alternative installation method where the common coupling point of the motor cables is near the drives. In this case, to avoid current imbalance, the installation must be symmetrical and the tolerance of cable length (impedance) to common coupling point is maximum 5%. If the cable connections are not symmetrical, use a dU/dt filter or a sine-wave filter.

![](_img/p0050-06.png){width=682px}

**Figure 35: Recommended Installation**

<span id="page-51"></span>

![](_img/p0051-01.png){width=696px}

**Figure 36: Alternative Installation Method**

1 Inverter module

## 6.7 Cable Requirements for the LCL Filter Fan Supply

|**WARNING**|
|---|

The LCL Filter fan supply is protected with internal fuses. Use external fuses if the local safety regulations or installation conditions require fuse protection.

**Table 12: DC-link Voltage Supply**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Item</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Maximum load current</td><td>2 A</td></tr>
<tr><td>Maximum voltage</td><td>05: 740 V DC<br>07: 1100 V DC</td></tr>
</table>
</div>

**Table 13: Connector X121**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Item</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Connector</td><td>Wago, 831-3103/037-000</td></tr>
<tr><td>Maximum wire insulation diameter</td><td>7 mm (0.3 in)</td></tr>
<tr><td>Wire stripping length</td><td>14 mm (0.6 in)</td></tr>
<tr><td>Conductor size</td><td>Maximum 10 mm<sup>2</sup>/AWG 8</td></tr>
<tr><td>Fine-stranded conductor</td><td>Ferrule maximum 6 mm<sup>2</sup></td></tr>
</table>
</div>

<span id="page-52"></span>

**Table 14: Cable Requirements**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Area</strong></th><th><strong>Requirements</strong></th><th><strong>Example wire</strong></th></tr>
<tr><td>IEC</td><td>Voltage class 05: Minimum 800 V DC Voltage class 07: Minimum 1100 V DC Minimum current 2 A</td><td>Leoni BETAtrans® 4 GKW-ENX R 1800 V M, 1x2.5 mm<sup>2</sup>, order number 312474</td></tr>
<tr><td>UL</td><td>Minimum 600 V<br>Minimum size AWG14<br>Minimum rated for 80 °C (176 °F)</td><td>UL AWM style 10269, AWG14</td></tr>
</table>
</div>

## 6.8 Connecting the LCL Filter Fan Supply

To enable the functioning of the LCL Filter fan, do these steps.

**WARNING**

The LCL Filter fan supply is protected with internal fuses. Use external fuses if the local safety regulations or installation conditions require fuse protection.

**WARNING**

##### SHOCK HAZARD FROM THE COMPONENTS

The components of the drive are live when the drive is connected to mains.

l Do not make changes in the drive when it is connected to mains.

1. Consider ambient temperature and other installation conditions.

2. Refer to the local safety regulations.

3. Protect the installation against mechanical and environmental damage and use strain relief when necessary.

4. Connect the DC-link voltage supply from the DC link to the LCL Filter connector X121.

Pay attention to the correct polarity.

Do not connect the supply between the AFE module and the DC fuses. The supply connection point is after the AFE module fuses.

<span id="page-53"></span>

![](_img/p0053-01.png){width=652px}

*Figure 37: Fan Supply Connector of the LCL Filter*

**Figure 38: Diagram of the LCL Filter Fan Supply**

![](_img/p0053-03.png){width=652px}

## 6.9 Installation in an IT System

### 6.9.1 Installation of NFE Modules in an Impedance-grounded (IT) System

If the mains is impedance-grounded (IT), the drive must have the EMC protection level C4. If the drive has the EMC protection level C3, it is necessary to change it to C4.

<span id="page-54"></span>

These instructions apply for the NFE modules. If the grid capacitance is above 100 nF, continuous operation during motor-side IT ground fault is not allowed, because a large fault current is circulating in the system.

![](_img/p0054-02.png){width=682px}

**Figure 39: NFE Modules in IT System**

![](_img/p0054-04.png){width=696px}

### 6.9.2 Installation of AFE Modules in an Impedance-grounded (IT) System

If the mains is impedance-grounded (IT), the drive must have the EMC protection level C4. If the drive has the EMC protection level C3, it is necessary to change it to C4.

These instructions apply to the AFE modules. To change the EMC protection level of the drive from C3 to C4, disconnect the LCL Filter ground capacitor.

In a non-dedicated IT system, it is recommended to leave the LCL Filter ground capacitors connected in each AFE to limit conducted high-frequency disturbances between devices across the system. A non-dedicated IT system is defined here as a network where several separate DC links are fed from the same AC supply.

If the LCL Filter ground capacitors are connected, continuous operation during a motor-side IT ground fault is not allowed, because a large fault current is going through the capacitors.

In common DC bus installations with common-mode voltage sensitive equipment such as energy storages, it is recommended to have ground capacitors on the DC bus side (DC+ to PE and DC- to PE) to balance the DC-bus voltage against ground. In this case, the AC side ground capacitors should be disconnected. The ground capacitors should be sufficiently larger than the system parasitic capacitance to ground to be effective in limiting the common-mode voltage peaks.

As a rule-of-thumb:

- 10 x system parasitic capacitance ~ 100 V common-mode voltage to ground

- 100 x system parasitic capacitance ~ 10 V common-mode voltage to ground

Continuous operation during ground fault when DC side ground capacitors are connected is not allowed due to potentially large fault currents.

<span id="page-55"></span>

![](_img/p0055-01.png){width=682px}

**Figure 40: AFE Modules in IT System**

![](_img/p0055-03.png){width=696px}

**Figure 41: Diagram of the LCL Filter**

![](_img/p0055-05.png){width=696px}

### 6.9.3 Changing the EMC Protection Level of the NFE Module in an IT System

In an IT system, to change the EMC protection level of the drive from C3 to C4, disconnect the HF capacitors of the inverter module, and disconnect the EMC board ground capacitor of the NFE module.

1. Go to MyDrive® Insight or use the control panel.

2. Change the parameter HF DC-link Filter Mode value of the inverter module to 0.

<span id="page-56"></span>

3. In the NFE module, disconnect the EMC board ground capacitor by detaching the jumper.

![](_img/p0056-02.png){width=638px}

**Figure 42: Detaching the Jumper**

### 6.9.4 Changing the EMC Protection Level of the AFE Module in an IT System

In an IT system, to change the EMC protection level of the drive from C3 to C4, disconnect the LCL Filter ground capacitor.

**NOTICE**

##### DAMAGE TO THE DRIVE FROM INCORRECT EMC LEVEL

The EMC level requirements for the drive depend on the installation environment. An incorrect EMC level can damage the drive.

- Before connecting the drive to the mains, make sure that the EMC level of the drive is correct for the mains.

1. Loosen the screw of the grounding wire of the capacitor of the LCL Filter.

2. Remove the grounding wire from the phase capacitor.

<span id="page-57"></span>

![](_img/p0057-01.png){width=638px}

**Figure 43: EMC Protection Level 3**

3. Move the cable lug of the grounding wire with the screw onto the insulator and tighten the screw (maximum 0.5 Nm, 4.4 in-lb).

![](_img/p0057-04.png){width=638px}

**Figure 44: EMC Protection Level 4**

<span id="page-58"></span>

4. After the change, write "The EMC level was changed" and the date on the "product modified" label. If the label is not yet attached, attach it on the drive near the product label.

## 6.10 Fuses of the Drive System

The front-end modules in the drive system must be equipped with fast-acting AC fuses to limit the damage of the drive system. The fuse sizes are based on class aR fuses. Use these fuses to achieve sufficient protection against short circuits.

DC fuses must be installed in all system modules to limit the short-circuit current in fault situations. Each DC supply line must be equipped with fuses. The fuse sizes are based on class aR fuses. The DC fuses can be provided with the delivery as option. Do not replace the DC fuses with any other types.

The protective devices must be integrated within the same overall assembly as the system module. The fuse tables can be found in <u>10.5.1 List of Fuse Size Information.</u>

Fuse ratings are based on a maximum fuse ambient temperature of 55 °C (131 °F) and at least 3 m/s airflow.

To ensure fuse performance, make sure that the available supply short-circuit current is sufficient. See minimum required values (Icp,mr) at the fuse location in the tables of AC Fuses for NFE/AFE in 10.5.1 <u>List of Fuse Size Information.</u>

The AC fuses of the NFE/AFE module are delivered separately. See installation instructions in the _iC7 Series Air-cooled System Modules Installation Guide_ .

##### Branch-circuit protection requirements for North America

A UL 489/CSA C22.2 No. 5 listed circuit breaker, or a UL 248/CSA C22.2 No. 106 listed fuse must be provided in the branch circuit supplying this equipment. Select the overcurrent protective device according to the rated supply voltage and rated current of the drive. The overcurrent protective device must have a minimum interrupting rating of 100 kA to meet the maximum SCCR rating of the equipment.

This equipment is equipped with supplementary semiconductor-protection fuses. Therefore, the branch-circuit overcurrent protective device is not required to provide semiconductor-specific protection. All short-circuit protection for the supply conductors must comply with applicable local electrical regulations (for example, NEC in the United States or CEC in Canada).

## 6.11 Guidelines for DC Connections of System Modules

The DC busbars and cabling must be dimensioned according to local installation regulations and codes, so that the cross-section is sufficiently large for the current flowing at the relevant point. See the DC current ratings in <u>10.6.1 General Current Rating Information.</u>

The DC busbar itself must be designed to attain the lowest possible inductance.

Adequate fuse protection for the drive configuration must be provided on the line side and on the DC side. The power cables and busbars must be dimensioned with sufficient thermal and mechanical strength to handle short circuits in the system. See the fuse ratings in 10.5.1 <u>List of Fuse Size Information.</u>

<span id="page-59"></span>

![](_img/p0059-01.png){width=307px}

![](_img/p0059-02.png){width=30px}

**Figure 45: DC Connections of Single AFE Power Units**

![](_img/p0059-04.png){width=682px}

**Figure 46: DC Connections of Parallel AFE Power Units**

<span id="page-60"></span>

![](_img/p0060-01.png){width=682px}

**Figure 47: DC Connections of an AFE Drive Lineup**

![](_img/p0060-03.png){width=684px}

**Figure 48: DC Connections of Single NFE Power Units**

<span id="page-61"></span>

![](_img/p0061-01.png){width=682px}

**Figure 49: DC Connections of Parallel NFE Power Units**

![](_img/p0061-03.png){width=682px}

**Figure 50: DC Connections of an NFE Drive Lineup**

<span id="page-62"></span>

**NOTICE**

##### RISK OF OVERHEATING DUE TO DISABLING A MODULE

When several modules are connected in the same DC link, and there is a fault in one of the modules, the faulty module can be disabled from the DC link.

If an AFE or inverter module has been disabled due to a fan fault or a fan power supply fault, the power components can overheat. All NFE modules can overheat when disabled from the DC link. This can result in equipment damage and the loss of intended thermal protection.

l Physically isolate the faulty module and the NFE module from the energized DC bus by removing the DC fuses.

## 6.12 Terminals of the System Modules

![](_img/p0062-07.png){width=682px}

**Figure 51: Locations of the Terminals on the System Modules**

## 6.13 Auxiliary Power Connection of the Power Unit

###### IMPORTANT:

The terminals at the top of the system module have been updated. Both the versions of the terminals are shown below. If servicing a module with the older terminals, connect the 24 V service voltage to terminals X80 and X67.

![](_img/p0062-12.png){width=682px}

**Figure 52: Service Voltage Terminals of the LCL Filter and the System Module (NFE, AFE, INU, GC)**

<span id="page-63"></span>

![](_img/p0063-01.png){width=682px}

**Figure 53: Previous Revision of the Service Voltage Terminals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>X25</td><td>AuxBus terminal</td><td>X80</td><td>Service 24 V DC supply terminal</td></tr>
<tr><td>X81</td><td>Control terminal</td><td>X67</td><td>24 V DC output terminal</td></tr>
</table>
</div>

The service 24 V DC supply terminal X80 for the power unit and with older terminals, also the output terminal X67, are used for service purposes. When there is a 24 V DC power, it is possible to update the firmware, do commissioning checks, or check node communication.

The power supply is a GND referenced, +24 V DC ±5%, 40 W supply which is also used for powering the AuxBus. The AuxBus topology and connection points are described in <u>6.14.2 AuxBus Cable Requirements. The power supply is recommended and designed for</u> powering the control unit and options of the system module.

##### Servicing a module with older terminals

For service and commissioning procedures, connect 24 V DC supply to both terminals **X80 and X67** . After the tasks are completed, disconnect the 24 V DC supply.

The 24 V DC output terminal X67 provides power supply and AuxBus connectivity for the system module.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Connector type</td><td>Molex Mini-Fit Jr. Receptacle Housing, dual row, 2 circuits, part number: 39012025</td></tr>
<tr><td>Terminal type</td><td>Molex Mini-Fit Female Crimp Terminal, part number: 39000039 (bag)</td></tr>
</table>
</div>

The recommended connector is 1769919/Phoenix Contact. The correct tightening torque is 0.22–0.25 Nm (1.9–2.2 in-lb).

##### Servicing a module with updated terminals

For service and commissioning procedures, connect 24 V DC supply to terminal **X80** . After the tasks are completed, disconnect the 24 V DC supply.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Connector type</td><td>Molex Mini-Fit Jr. Receptacle Housing, dual row, 2 circuits, part number: 39012025</td></tr>
<tr><td>Terminal type</td><td>Molex Mini-Fit Female Crimp Terminal, part number: 39000039 (bag)</td></tr>
</table>
</div>

The recommended connector for terminal X67 is Wago 2-pole female plug (172Z0289), and for terminal X25 Wago 5-pole female plug (172K9710). The correct tightening torque is 0.22–0.25 Nm (1.9–2.2 in-lb).

## 6.14 AuxBus Communication

### 6.14.1 Usage of AuxBus

AuxBus enables communication for the filters. When AuxBus is connected, the drive provides temperature monitoring and other diagnostics of the used options thus giving vital information about the system. AuxBus is also used to create warning and fault signals for the system.

The AuxBus network topology is a 2-wire CAN-based bus line terminated at both ends by resistors. The connection includes a feedback loop wire which disables automatic termination in the AuxBus board. The last AuxBus board automatically enables termination when feedback is not present. Additional termination resistors are not necessary.

<span id="page-64"></span>

![](_img/p0064-01.png){width=700px}

![](_img/p0064-02.png){width=682px}

*Figure 54: AuxBus Topology for Inverter Modules*

**Figure 55: AuxBus Topology for AFE Modules and LCL Filters**

### 6.14.2 AuxBus Cable Requirements

It is recommended to use the AuxBus cables that are provided by Danfoss. AuxBus is delivered with 3 m (10 ft) of cable. If other cables are used, see <u>Table 15.</u>

<span id="page-65"></span>

**NOTICE**

##### RISK OF ELECTRICAL INTERFERENCE

AuxBus consists of point-to-point connection, but the signals are connected in series. Cables that are longer than 10 m (33 ft) can create interference and communication problems.

- Do not exceed 10 m (33 ft) of total AuxBus cabling.

l Keep AuxBus cables as short as possible and separate them from high-power cables.

**Table 15: Cable Requirements for Other than Danfoss-provided Cables**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Item</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Cable type</td><td>6-wire, shielded and twisted pair (STP)</td></tr>
<tr><td>Impedance</td><td>120 Ω</td></tr>
<tr><td>Maximum length</td><td>10 m (33 ft)</td></tr>
</table>
</div>

Cable (example): LAPP KABEL, UNITRONIC® BUS LD FB P, 2170215.

Cable (example, UL): LAPP KABEL, UNITRONIC® BUS LD FB P A, 2170815.

Connector:

- For older terminals: Phoenix Contact, MC 1,5/ 5-ST-3,5 BK, 1769919. See <u>6.13 Auxiliary Power Connection of the Power Unit.</u>

- For updated terminals: Wago 5-pole female plug (172K9710).

- LCL Filter: 2721-105/026-000.

### 6.14.3 AuxBus Grounding Principles

To ensure robust communication, a good grounding strategy is needed. Below is a recommended grounding strategy illustrated using integration units. Same strategy can be applied for loose option filters.

![](_img/p0065-16.png){width=682px}

**Figure 56: AuxBus Circuit Diagram**

![](_img/p0065-18.png){width=696px}

<span id="page-66"></span>

### 6.14.4 AuxBus Terminals of the LCL Filter and the Integration Unit

![](_img/p0066-02.png){width=682px}

**Figure 57: AuxBus Terminals of the LCL Filter**

![](_img/p0066-04.png){width=696px}

![](_img/p0066-05.png){width=682px}

**Figure 58: AuxBus Terminals of the Integration Unit**

1 AuxBus out (X85)

![](_img/p0066-08.png){width=356px}

<span id="page-67"></span>
