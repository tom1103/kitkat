# 11 Electrical Installation Considerations

## 11.1 Wiring Diagram

![](_img/p0059-03.png){width=682px}

**Figure 23: Wiring Diagram for Drives with the Standard Control Board (B5S)**

<span id="page-60"></span>

## 11.2 Grid Type and Protection

### 11.2.1 Grid Types

The iC7-HVACR Bypass can operate in different network types with rated network supply voltage:

- TN-S, TN-C, TN-C-S, TT (grounded delta)

- IT (ungrounded delta)

Installation must be in accordance with local and national regulations which can include the NEC NFPA 70 or IEC 60364 series of standards. For detailed information about the parameters related to grid types, refer to the application guide.

### 11.2.2 Currents on Protective Earth and Potential Equalization/Leakage Currents

A properly dimensioned protective earth (PE) setup is essential for the safety of the bypass system protecting against electric shock. The PE connections of the iC7-HVACR Bypass installation ensure that the bypass system remains safe preventing that single fault currents generate hazardous voltages on accessible conductive parts, such as conductive enclosure parts.

The bypass must be installed according to the requirement for PE connection and supplementary protective bonding as specified in NEC NFPA 70 or EN 60364-5-54:2011 cl. 543 and 544. For the automatic disconnection if there is a fault at the motor side, it must be ensured that the impedance of the PE connection between bypass and motor is sufficiently low to ensure compliance to NEC NFPA 70 or IEC/EN 60364-4-41:2017 cl. 411 or 415. The impedance must be verified by initial and periodic test according to NEC NFPA 70 or IEC/EN 60364-4-41:2017.

Local requirements may also apply.

Designing the system according to NEC NFPA 70 or IEC/EN 61800-5-1:2017 ensures the suitability for the connection of PE and protective bonding of accessible conductive parts according to NEC NFPA 70 or EN 60364-5-54:2011. When the bypass is used as a component inside specific applications, special requirements for the proper connection to the PE, for example, those specified in EN 60204-1:2018 and IEC/EN 61439-1:2021, can apply.

In low-voltage networks, currents can arise on the protective conductor (PE) and equipotential bonding conductors and structures connected to ground potential as an undesirable effect. Since there are different causes for these currents, it is beneficial to know them to avoid them.

A bypass setup consists of a mains supply, the inverter, its cabling, and a motor with the load side. Due to the behavior of the active and passive components, and the electrical setup of the installation, several phenomena may appear resulting in currents on the PE conductor.

- Inductive coupling due to asymmetry in mains cables and/or busbars can cause PE current at the mains frequency and its harmonics.

- Inductive coupling due to asymmetry in motor cables can cause PE current at the motor fundamental frequency.

- As part of the EMI filter DC link, capacitive decoupling to PE can cause PE currents at 150 Hz/180 Hz.

- Voltage distortion/harmonic content on the mains can typically cause PE currents in the 150 Hz–2000 Hz range.

- Common-mode currents due to motor cable capacitance from motor phases to PE typically result in PE currents at the switching frequency and harmonics typically above 2 kHz.

The PE current is made up of several contributions and depends on various system configurations:

- RFI filtering

- Motor cable length

- Motor cable shielding

- Bypass power

<span id="page-61"></span>

### 11.2.3 PE Current Measurement

As the currents have different frequencies, it is not useful to measure an effective value only. Instead, it is required to perform a frequency/FFT measurement. This can be done by using an appropriate oscilloscope or specific measuring equipment. Just analyzing the effective value with a current clamp at the PE connection of the iC7-HVACR Bypass leads to insufficient and misleading results.

![](_img/p0061-03.png){width=682px}

**Figure 24: Example of FFT Measurement**

- 1 f < 50 Hz: Typical for inductive coupling in unsymmetrical 2 f = 150–2500 Hz: Typical harmonic components in grid. cables and conductor. f = 150 Hz: Common-mode current typical due to rectifier with DC link.

- 3 f > 2 kHz: Typical common-mode current due to capacitive coupling between cable/motor and ground.

**WARNING**

##### ELECTRICAL SHOCK HAZARD - LEAKAGE CURRENT HAZARD

Leakage currents exceed 3.5 mA. Failure to connect the bypass properly to protective earth (PE) can result in death or serious injury.

- Ensure reinforced protective earthing conductor according to IEC 60364-5-54 cl. 543.7 or according to local safety regulations for high touch current equipment. The reinforced protective earthing of the bypass can be done with:

- a PE conductor with a cross-section of at least 10 mm<sup>2</sup> (8 AWG) Cu or 16 mm<sup>2</sup> (6 AWG) Al.

- an extra PE conductor of the same cross-sectional area as the original PE conductor as specified by IEC 60364-5-54 with

- a minimum cross-sectional area of 2.5 mm<sup>2</sup> (14 AWG) (mechanically protected) or 4 mm<sup>2</sup> (12 AWG) (not mechanically protected).

- a PE conductor completely enclosed with an enclosure or otherwise protected throughout its length against mechanical damage.

- a PE conductor part of a multi-conductor power cable with a minimum PE conductor cross-section of 2.5 mm<sup>2</sup> (14 AWG) (permanently connected or pluggable by an industrial connector. The multi-conductor power cable shall be installed with an appropriate strain relief).

- NOTE: In IEC/EN 60364-5-54 cl. 543.7 and some application standards (for example IEC/EN 60204-1), the limit for requiring reinforced protective earthing conductor is 10 mA leakage current.

<span id="page-62"></span>

**WARNING**

##### LEAKAGE CURRENT HAZARD

Leakage currents can exceed 5%. Failure to ground the drive properly can result in death or serious injury.

- Ensure that the minimum size of the ground conductor complies with the local safety regulations for high touch current equipment.

Protective earth (PE) and equipotential bonding are usually connected to one another so that equipotential bonding currents are also distributed over the entire PE system.

PE currents and their impact on the system can be avoided or reduced by using short motor cables, symmetrical cables (especially for current ratings > 50 A), or shielded cables with low capacitance between conductors and PE.

### 11.2.4 Residual Current Device (RCD) Protection

Residual current devices (RCD) may be used to provide additional protection against electric shock and fire hazards due to fault currents because of insulation faults or high leakage currents. Additional consideration is needed when RCDs are used in front of the iC7-HVACR Bypass. RCDs must always be installed according to local regulations.

**WARNING**

##### ELECTRIC SHOCK AND FIRE HAZARD – RCD COMPLIANCE

The product can cause a DC fault current in the PE conductor.

Incorrect selection of a residual current-operated protective device (RCD) can lead to the RCD not providing the intended protection and therefore could result in death, fire, or other serious hazards.

- When an RCD is used for protection against electric shock or against fire hazard, only a Type B device is allowed on the supply side of this product.

- Follow national and local regulations for the use of RCDs to provide additional protection.

RCD/RCM devices cannot differentiate between operating and fault currents, and their function can be impaired. RCDs can be triggered even though there is no insulation fault in the installation.

The current measured by an RCD/RCM on mains phases might differ from the measured PE current. This is due to magnetic coupled PE current not being present on mains phases.

The frequency characteristic of Type B RCDs is not completely standardized, and vendor-specific differences are to be expected in the upper frequency range. Consult the documentation of the RCD in question for more information.

### 11.2.5 Isolation Monitoring Devices

When operating on an IT grid, isolation monitoring devices can be used for observing the integrity of the isolation in the supply cabling, motor, motor cabling, and the iC7-HVACR Bypass.

The typical applications are:

- Preventive detection of degradation of the isolation system.

- Ground fault detection on IT mains.

The isolation monitor is a key component in an IT mains installation. It allows preventive maintenance and warns whenever a ground fault occurs. Several types of isolation monitors exist with different operation principles, for example, DC-voltage injection, DC voltage with alternating polarity injection and current injection. Not all isolation monitors are compatible with bypass systems due to capacitances to ground and drives producing common-mode voltages. It is essential that the isolation monitor used in a bypass system installation is compatible with products.

<span id="page-63"></span>

## 11.3 EMC-compliant Installation Guidelines

### 11.3.1 Overview EMC-compliant Installation Guidelines

This chapter gives a general introduction to proper EMC-compliant installation practice. To obtain an EMC-compliant installation, follow the instructions provided in the installation and safety guides supplied with the iC7-HVACR Bypass.

**NOTICE**

According to the EMC Directive, a system is defined as a combination of several types of equipment, finished products, and/or components combined, designed and/or put together by the same person (system manufacturer) intended to be placed on the market for distribution as a single functional unit for an end user and intended to be installed and operated together to perform a specific task.

The EMC directive applies to products/systems and installations, but in case the installation is built up of CE-marked products/ systems, the installation can also be considered compliant with the EMC directive. Installations are not CE-marked.

According to the EMC Directive, as a manufacturer of products/systems is responsible for obtaining the essential requirements of the EMC directive and attaching the CE mark. For systems involving load sharing and other DC terminals, Danfoss can only ensure compliance with the EMC Directive when combinations of Danfoss products are connected as described in the technical documentation.

If any third-party products are connected to the load share or other DC terminals on the bypass, Danfoss cannot guarantee that the EMC requirements are fulfilled.

If installed in residential environments, and not compliant to category C1, the bypass may not provide adequate protection to radio reception in such locations. In such cases, supplementary mitigation measures might be required, for example, the use of shielding or increasing the distance between affected products.

If not compliant to category C1 or C2, the bypass must not be installed in a public low-voltage network, which supplies residential premises. Radio frequency interference can be expected if used on such a network. Follow the instructions for installation given in the product-specific installation guide.

If the RFI filters of the bypass are disabled, the bypass fulfills category C4. In this case, the bypass is intended to be used in an

installation powered by a supply which does not radiate, for example, a dedicated transformer or generator, or low-voltage underground lines. If guidelines for installation are not followed carefully, radio frequency interference can be expected.

See <u>Figure 25 for an example of how to ensure a proper EMC-compliant installation.</u>

<span id="page-64"></span>

![](_img/p0064-01.png){width=682px}

**Figure 25: Example of Proper EMC Installation**

- 1 Programmable logic controller (PLC) 2 Minimum 16 mm<sup>2</sup> (6 AWG) equalizing cable 3 Control cables 4 Minimum 200 mm (7.9 in) between control cables, motor cables, and mains cables

- 5 Mains supply options, see IEC/EN 61800-5-1 6 Bare (unpainted) surface 7 Star washers 8 Brake cable (shielded) – not shown, but the same grounding principle applies as for motor cable

- 9 Motor cable (shielded) 10 Mains cable (unshielded) 11 Output contactor 12 Cable insulation stripped

![](_img/p0064-04.png){width=701px}

<span id="page-65"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>13</td><td>Common ground busbar. Follow local and national requirements for cabinet grounding.</td><td>14</td><td>Brake resistor</td></tr>
<tr><td>15</td><td>Terminal box</td><td>16</td><td>Connection to motor</td></tr>
<tr><td>17</td><td>Motor</td><td>18</td><td>EMC cable gland</td></tr>
</table>
</div>

### 11.3.2 Power Cables and Grounding

Depending on the installation and the required EMC compliance level, using shielded cables is required for motor, brake, and DC connections. Alternatively, unshielded cables within a metal conduit can also be used.

If a shielded cable is used, it is important to connect the shield through a 360° connection. Connect the shield with the supplied clamps, and avoid pigtails, as they limit the shielding functionality.

![](_img/p0065-05.png){width=682px}

**Figure 26: Installation of Cable Shield**

**NOTICE**

##### SHIELDED CABLES

If shielded cables or metal conduits are not used, the unit and the installation do not meet regulatory limits.

If a non-shielded wire is used to connect a brake resistor, it is recommended to twist the wires to reduce the electric noise.

Ensure that the cables are as short as possible to reduce interference level from the entire system and minimize losses.

**WARNING**

##### ELECTRICAL SHOCK HAZARD - LEAKAGE CURRENT HAZARD

Leakage currents exceed 3.5 mA. Failure to connect the drive properly to protective earth (PE) can result in death or serious injury.

- Ensure reinforced protective earthing conductor according to IEC 60364-5-54 cl. 543.7 or according to local safety regulations for high touch current equipment. The reinforced protective earthing of the bypass can be done with:

- a PE conductor with a cross-section of at least 10 mm<sup>2</sup> (8 AWG) Cu or 16 mm<sup>2</sup> (6 AWG) Al.

- an extra PE conductor of the same cross-sectional area as the original PE conductor as specified by IEC 60364-5-54 with

- a minimum cross-sectional area of 2.5 mm<sup>2</sup> (14 AWG) (mechanically protected) or 4 mm<sup>2</sup> (12 AWG) (not mechanically protected).

- a PE conductor completely enclosed with an enclosure or otherwise protected throughout its length against mechanical damage.

- a PE conductor part of a multi-conductor power cable with a minimum PE conductor cross-section of 2.5 mm<sup>2</sup> (14 AWG) (permanently connected or pluggable by an industrial connector. The multi-conductor power cable shall be installed with an appropriate strain relief).

- NOTE: In IEC/EN 60364-5-54 cl. 543.7 and some application standards (for example IEC/EN 60204-1), the limit for requiring reinforced protective earthing conductor is 10 mA leakage current.

<span id="page-66"></span>

Ground the iC7-HVACR Bypass according to applicable standards and directives. Use a dedicated ground wire for input power, motor power, and control wiring. Terminate individual ground wires separately, complying with the dimension requirements.

Follow motor manufacturers wiring requirements when connecting to the motors.

Keep the grounding wire as short as possible. The minimum cable cross-section for the ground wires is 10 mm<sup>2</sup> (7 AWG). Alternatively, it is possible to use 2 rated ground wires terminated separately. Do not ground bypass units to each other in a daisy-chain fashion (see <u>Figure 27).</u>

![](_img/p0066-04.png){width=682px}

**Figure 27: Grounding Principle**

### 11.3.3 Control Cables

Use shielded cables for control wiring and avoid placing control wires next to power cables. Ideally, isolate the control cables from the power cables (mains, motor, brake, and DC) by routing them separately or keep a minimum distance of 200 mm (7.9 in). For optional shielding, both ends of the shielded control cables must have the shield connected.

Keep 24 V signal cables apart from 110 V or 230 V signals from relays, for example.

When the bypass is connected to a thermistor, ensure that the wiring is shielded and reinforced/double isolated. A 24 V DC supply voltage is recommended.

For communication purpose and command/control lines, follow the particular protocol standard.

## 11.4 Motor Installation Considerations

### 11.4.1 Overview Motor Installation Considerations

When selecting the iC7-HVACR Bypass, consider the following aspects:

- **Torque limits** : When the iC7-HVACR Bypass controls a motor, torque limits can be set for that motor. Selecting a bypass with an apparent power rating that matches the rated current or power of the motor ensures that the required load can be driven reliably. However, an extra reserve is necessary to enable smooth acceleration of the load and also cater for occasional peak loads.

- **Current ratings** of the bypass and the motor. Power rating is only a rough guide.

- Correct **operating voltage** .

- Ensure that the motor withstands the **maximum peak voltage** on the motor terminals.

- **Required speed range** : Operation above the nominal motor supply frequency (50 Hz or 60 Hz) is possible only at reduced power. Operation at low frequency and high torque can cause the motor to overheat due to lack of cooling.

- **Derating** : Synchronous motors require derating, typically by 2–3 times, because the power factor, and hence the current, can be high at low frequency.

- **Overload performance** : Depending on bypass settings, the iC7-HVACR Bypass limits the current to 130–140% of the full current in low-overload mode, and up to 170% of the full current in high-overload mode. A standard, fixed-speed motor tolerates these overloads.

<span id="page-67"></span>

- The **direction of rotation** when connected to the bypass output terminals U-V-W follows the specification from NEMA MG1 and IEC 60034-8. Ensure the correct direction of rotation in both the drive and bypass modes to avoid a potentially hazardous situation.

**WARNING**

##### INDUCED VOLTAGE

Induced voltage from output motor cables that run together or near other power cables can charge equipment capacitors, even with the mains power turned off and locked out. Failure to run output motor cables separately, or to use shielded cables, could result in death or serious injury.

l Install output motor cables in separate conduits or use shielded cables.

For the basics of protecting the motor insulation and bearings in bypass systems, see <u>11.4.3 Motor Insulation and 11.4.5 Bearing Currents.</u>

### 11.4.2 Supported Motor Types

The iC7-HVACR Bypass is compatible with induction motors. The bypass is motor-independent and can be connected to any brand of motor. For instructions on how to set up motors, refer to the relevant application guide.

For detailed information about the supported motor types, contact Danfoss.

### 11.4.3 Motor Insulation

Because of rapid switching and reflections in the cables, motors are subject to more voltage stress in the windings when fed by the bypass than with sinusoidal supply voltage.

Regardless of frequency, the bypass output comprises pulses of approximately the bypass DC-bus voltage with a short rise time. The pulse voltage can almost double at the motor terminals, depending on the attenuation and reflection properties of the motor cable and the terminals. This stresses the motor winding insulation and can cause it to break down, resulting in possible sparking.

Depending on voltage and cable length, a filter or reinforced insulation of the motor is required.

**Table 33: Recommended Motor Winding Protection**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Voltage (V)</strong></th><th><strong>Cable length (m [ft])</strong></th><th><strong>Protection</strong></th></tr>
<tr><td>500–600</td><td>&lt;150 (492)</td><td>Insulation and dU/dt filter</td></tr>
<tr><td>&gt;600</td><td>&lt;150 (492)</td><td>Insulation and dU/dt filter</td></tr>
<tr><td>&gt;600</td><td>&gt;150 (492)</td><td>Insulation</td></tr>
</table>
</div>

### 11.4.4 Parallel Motors

Many applications use more motors operating at the same speed. In some cases, 1 bypass controls multiple motors. When controlling multiple motors, the following conditions must be fulfilled:

- All motors must operate at the same speed.

- The design must accommodate the iC7-HVACR Bypass as a single point of failure.

- All motors must be started simultaneously by the bypass. If an additional motor is connected during the operation of motors, oversizing the bypass might be needed to avoid overcurrent faults.

### 11.4.5 Bearing Currents

The iC7-HVACR Bypass can cause common-mode voltages which induce voltages across motor bearings, leading to current flow through motor bearings. To protect against bearing currents, use either sine-wave filters, common-mode filters, or a combination of the two.

Two types of bearing current behaviors exist:

- Capacitive bearing behavior

<span id="page-68"></span>

###### Resistive bearing behavior

The steep switching rate of the bypass output voltage combined with the inherent common-mode voltage produced by the bypass causes shaft voltage. Motor asymmetries, or the use of asymmetric motor cables especially in high-power applications where the motor current exceeds 100–200 A can also cause shaft voltage.

Bearing currents cannot be directly measured. Only rotor-to-ground can be measured to some extent. At motor sizes of 100 kW and up, it can be assumed that 10–30% of the measured common-mode current is bearing currents.

The bearing current type is a consequence of all elements in the installation, for example, the motor cable, bypass, motor type and topology, shaft load and mechanical installation, and system grounding. The best way to control bearing currents is to combine common-mode filtering with a sine-wave filter, or to use an all-mode filter that significantly reduces bearing currents.

### 11.4.6 Motor Thermal Protection

During operation, the motor connected to the iC7-HVACR Bypass can be monitored to avoid overheating.

**NOTICE**

##### EXCESSIVE HEAT AND PROPERTY DAMAGE

Overcurrent can generate excessive heat within the bypass. Failure to provide overcurrent protection can result in risk of fire and property damage.

- Use additional protective devices such as short-circuit protection or motor thermal protection between the bypass and motor for applications with multiple motors.

- Input fusing is required to provide short-circuit and overcurrent protection. If fuses are not factory-supplied, the installer must provide them. Refer to the product-specific documentation for fuse specifications.

Depending on the criticality of overheating, different monitoring methods can be used:

- Built-in Electronic Thermal Motor monitoring

- External connected sensors (Pt, Ni, PTC, or KTY sensors)

For information on configuring the functionalities, refer to the application guide.

### 11.4.7 Electronic Thermal Relay Function

The electronic thermal relay (ETR) function protects the motor from thermal overload without connecting an external device by estimating the motor temperature based on present load and time.

The ETR function meets the relevant requirements of UL 61800-5-1, including the Thermal Memory Retention requirement, and ensures a class 20 protection level.

**NOTICE**

##### PROPERTY DAMAGE

Protection against motor overload is not included in the default setting. The ETR function provides class 20 motor overload protection. Failure to set the ETR function means that motor overload protection is not provided and property damage can occur if the motor overheats.

l Enable the ETR function. Refer to the application guide for more information.

### 11.4.8 External Connected Sensors

Monitoring can be done by using analog input or digital inputs on the I/O board or with functional extension options. The sensors must be either double isolated or have reinforced insulation between motor and bypass control.

The analog input allows measurement of the temperature by using external sensors.

<span id="page-69"></span>

Using a digital input allows monitoring with a PTC sensor. The PTC must be connected from 24 V DC to the digital input.

## 11.5 Power Cable Considerations

### 11.5.1 Overview Power Cable Consideration

The products have been designed for installation type E/F according to IEC 60204-1/60364-5-52/61439-1 and NPFA 70, with a maximum of 3 sets of power cables in parallel in 1 tray. When selecting power cables, consider the following:

- All wiring must comply with local and national regulations regarding cross-section and ambient temperature requirements.

- The iC7-HVACR Bypass is designed for use with 70 °C (158 °F) rated copper cables. Unless otherwise stated, the ambient temperature of the drive matches the cable rating.

- Aluminum cables can be used from 35 mm<sup>2</sup> (2 AWG) onwards. Proper connections must be secured by removing the oxide layer and applying joint compound.

- Cable lugs are required for the PE wire.

- Details on the connections and torque required to tighten the connections are stated in the product-specific installation guide.

For details on power connector sizing, see <u>8.4 Mains, Motor, and Ground Cables. The dimensions apply to both solid and stranded cables.</u>

### 11.5.2 Torque Requirements

Connections must be tightened with the correct torque.

**Table 34: Torque Requirements**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Frame</strong></th><th><strong>Mains/Motor [Nm (in-lb)]</strong></th><th><strong>PE/Ground connection [Nm (in-lb)]</strong></th></tr>
<tr><td>PK11</td><td>1.2 (11)</td><td>2–3 (17.7–26.5)</td></tr>
<tr><td>PK12</td><td>1.2–1.5 (11-15)</td><td>2–3 (17.7–26.5)</td></tr>
</table>
</div>

## 11.6 Control Connections

### 11.6.1 Overview Control Connections

Standard I/O configurations are described with references to functionalities and connector numbering. For detailed information on I/O performance, see the _General Technical Data_ section. For detailed information on addressing the I/O, refer to the application guide of the application software in use.

The control connections in the iC7-HVACR Bypass comes in 2 different colors, each color indicating a different characteristic of the connector. Standard setup is for 24 V logic (NPN logic). Operation with reverse logic is set in the software. For the locations of all I/O connections of the control boards with the Ethernet interface (B5E, A5E), see Figure 28.

**Table 35: Control Connector Colors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Color</strong></th><th><strong>Functionality</strong></th></tr>
<tr><td>Gray</td><td>Low-voltage control (up to 24 V)</td></tr>
<tr><td>Black</td><td>Isolated I/O control that can support up to 250 V AC</td></tr>
</table>
</div>

<span id="page-70"></span>

![](_img/p0070-01.png){width=22px}

![](_img/p0070-02.png){width=413px}

**Figure 28: Location of Connections on the Standard Control Board (B5S)**

**Table 36: I/O Connectors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Location</strong></th><th><strong>Connector name</strong></th><th><strong>Function</strong></th><th><strong>Color</strong></th></tr>
<tr><td>Control board</td><td>X61</td><td>24 V external supply</td><td>Gray</td></tr>
<tr><td rowspan="4">Integrated or Basic I/O (+BDBA)</td><td>X11</td><td>Digital I/O connector</td><td>Gray</td></tr>
<tr><td>X12</td><td>Analog I/O connector</td><td>Gray</td></tr>
<tr><td>X101</td><td>Relay 2</td><td>Black</td></tr>
<tr><td>X102</td><td>Relay 5</td><td>Black</td></tr>
</table>
</div>

![](_img/p0070-07.png){width=701px}

<span id="page-71"></span>

The bypass can be equipped with 1–4 functional extension options. The number of options depends on the frame and the control board. For detailed information about the number of option slots in each frame, see 7.3.1 <u>Overview of Functional Extension Options.</u>

### 11.6.2 External 24 V Supply (X61)

An external 24 V DC supply can be connected to the control board in the standard control board B5E. If the mains supply is disconnected, the external 24 V supply allows continued operation of bus communication, built-in control programs, and control of I/Os.

**Table 37: External 24 V (X61)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Function</strong></th></tr>
<tr><td>61</td><td>+24 V external supply</td></tr>
<tr><td>62</td><td>GND</td></tr>
</table>
</div>

### 11.6.3 Digital and Analog I/O (X11/X12)

Digital and analog I/Os are available on control boards B5E and B5S by default. Basic configuration and supported functions of each I/O are presented here. For more information on the details of the functionalities, refer to the application guide of the application software in use.

The standard setting is NPN logic (24 V), but can be changed by a parameter to PNP (negative logic). Connector X12 supports analog I/O and temperature sensors.

**Table 38: I/O Connector X11: Digital and Pulse I/O**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal number</strong></th><th><strong>Terminal name</strong><sup>(1)</sup></th><th><strong>Function</strong></th></tr>
<tr><td>11</td><td>–</td><td>+24 V</td></tr>
<tr><td>12</td><td>–</td><td>+24 V</td></tr>
<tr><td>13</td><td>T13</td><td>Digital input 1</td></tr>
<tr><td>14</td><td>T14</td><td>Digital input 2</td></tr>
<tr><td>15</td><td>T15</td><td>Digital input/Digital output 1</td></tr>
<tr><td>16</td><td>T16</td><td>Digital input/Digital output 2</td></tr>
<tr><td>17</td><td>T17</td><td>Digital input 3</td></tr>
<tr><td>18</td><td>T18</td><td>Digital input 4</td></tr>
<tr><td>19</td><td>–</td><td>GND</td></tr>
<tr><td>20</td><td>–</td><td>GND</td></tr>
</table>
</div>

_1) The terminal name is used in application software to identify the terminal._

**Table 39: I/O Connector X12: Analog I/O**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal number</strong></th><th><strong>Terminal name</strong><sup>(1)</sup></th><th><strong>Function</strong></th></tr>
<tr><td>31</td><td>T31</td><td>Analog output (0–10 V, 0/4–20 mA)</td></tr>
<tr><td>32</td><td>–</td><td>+10 V reference</td></tr>
<tr><td>33</td><td>T33</td><td>Analog input 1 (±10 V, 0/4–20 mA)</td></tr>
<tr><td>34</td><td>T34</td><td>Analog input 2 (±10 V, 0/4–20 mA)</td></tr>
<tr><td>35</td><td>–</td><td>GND</td></tr>
</table>
</div>

_1) The terminal name is used in application software to identify the terminal._

<span id="page-72"></span>

**CAUTION**

##### THERMISTOR INSULATION

Risk of personal injury or equipment damage.

l To meet the PELV insulation requirements, use only thermistors with reinforced or double insulation.

### 11.6.4 Relay (X101/X102)

Control boards B5E and B5S have 2 relays by default. on the basic I/O board.

Each relay is galvanically isolated from other controls, and can operate voltages up to 250 V. Relevant installation requirements must be observed.

![](_img/p0072-08.png){width=682px}

**Figure 29: Relay X101 and X102 Functionality**

**Table 40: Connector X101 and X102 Functions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Terminal X101</strong><br><strong>(Terminal name: T2)</strong><sup>(1)(1)</sup></th><th colspan="2"><strong>Terminal X102</strong><br><strong>(Terminal name: T5)</strong><sup>(1)</sup></th></tr>
<tr><td><strong>Number</strong></td><td><strong>Function</strong></td><td><strong>Number</strong></td><td><strong>Function</strong></td></tr>
<tr><td>1</td><td>Common</td><td>4</td><td>Common</td></tr>
<tr><td>2</td><td>Normally Open (NO)</td><td>5</td><td>Normally Open (NO)</td></tr>
<tr><td>3</td><td>Normally Closed (NC)</td><td>6</td><td>Normally Closed (NC)</td></tr>
</table>
</div>

_1) The terminal name is used in application software to identify the terminal._

### 11.6.5 Communication Ports (X0, X1, X2, X4)

#### 11.6.5.1 Overview Communication Ports

The control board has built-in communication ports. The configuration depends on the selected control board.

**Table 41: Communication Ports on Control Boards**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Control board</strong></th><th colspan="4"><strong>Ports</strong></th></tr>
<tr><td><strong>X0 (Ethernet)</strong></td><td><strong>X1 (Ethernet)</strong></td><td><strong>X2 (Ethernet)</strong></td><td><strong>X4 (serial)</strong></td></tr>
<tr><td>B5S</td><td>X</td><td>–</td><td>–</td><td>X</td></tr>
<tr><td>B5E</td><td>X</td><td>X</td><td>X</td><td>–</td></tr>
</table>
</div>

All connections are placed in the control board, but some connection points are extended to a more accessible location inside the drive. For details, see the product-specific installation guide.

For Ethernet ports X0, X1, and X2, industrial-grade RJ45 connectors are recommended for optimal connection.

#### 11.6.5.2 Communication Port Location

The communication interface X4 is located inside the bypass, above the control unit as shown in Figure 30.

<span id="page-73"></span>

![](_img/p0073-02.png){width=628px}

**Figure 30: Location of the Communication Interface X4**

### 11.6.6 Control Panel Connection (X8)

The control panel is typically mounted on the bypass. It is also possible to mount the control panel externally with a control panel mounting kit. See the _iC7 Series Control Panels Mounting Kits Installation Guide_ for more information on external mounting the control panel.

<span id="page-74"></span>

![](_img/p0074-01.png){width=682px}

**Figure 31: Location of the X8 Connector**

### 11.6.7 Functional Extension Options

The iC7-HVACR Bypass can be fitted with 1 functional extension option, which is always installed in slot A. When installing control cables, wires are connected to the connectors of the selected options, and the cable is fixed (shield connected) in the clamp connection.

For details on the control wiring for options, refer to _iC7 Series Functional Extension Options Operating Guide_ .

### 11.6.8 Control Wire Sizes and Stripping Lengths

Connections are made by pushing solid wire into the connector. If flexible (multicore) wire is used, ferrules are recommended. When flexible wire is used without ferrules, the connector is pushed with a small screwdriver. The maximum size of the screwdriver is 3 mm (2.5 mm for connectors X31 and X32).

![](_img/p0074-08.png){width=682px}

**Figure 32: Inserting Wires into the Connector**

**Table 42: Cable Sizing for Connector X4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Stripping length [mm (in)]</strong></th></tr>
<tr><td>Flexible/rigid wire without cable end sleeves</td><td>0.2–1.5 mm² (24–16 AWG)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible wire without cable end sleeves</td><td>0.2–1.5 mm² (24–16 AWG)</td><td>10 (0.4)</td></tr>
</table>
</div>

<span id="page-75"></span>

iC7-HVACR Bypass > Design Guide > Electrical Installation Considerations

**Table 43: Cable Sizing for Connectors X31, X32**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Wire type</strong></th><th><strong>Cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Stripping length [mm (in)]</strong></th></tr>
<tr><td>Solid</td><td>0.2–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible</td><td>0.2–1.5 (24–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule w/o plastic sleeve</td><td>0.5–1.5 (20–16)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule w plastic sleeve</td><td>0.5 (24)</td><td>10 (0.4)</td></tr>
</table>
</div>

**Table 44: Cable Sizing for Connectors X11, X12, X61**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Wire type</strong></th><th><strong>Cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Stripping length [mm (in)]</strong></th></tr>
<tr><td>Solid</td><td>0.2–2.5 (24–14)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible</td><td>0.2–2.5 (24–14)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule without plastic sleeve</td><td>0.5–2.5 (20–14)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible without ferrule with plastic sleeve</td><td>0.5–1 (20–17)</td><td>10 (0.4)</td></tr>
</table>
</div>

**Table 45: Cable Sizing for Connectors X101, X102**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Wire type</strong></th><th><strong>Cross-section [mm<sup>2</sup> (AWG)]</strong></th><th><strong>Stripping length [mm (in)]</strong></th></tr>
<tr><td>Solid</td><td>0.2–2.5 (24–14)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible</td><td>0.2–2.5 (24–14)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible with ferrule without plastic sleeve</td><td>0.25–2.5 (24–14)</td><td>10 (0.4)</td></tr>
<tr><td>Flexible without ferrule with plastic sleeve</td><td>0.25–2.5 (24–14)</td><td>10 (0.4)</td></tr>
</table>
</div>

### 11.6.9 Cable Shield Connection

The cable shield must be completely in contact with the EMC clamp on the EMC plate. Cable isolation must be removed and the cable shield exposed for the entire surface. Avoid pigtails.

![](_img/p0075-09.png){width=682px}

**Figure 33: Correct Connection of the Cable Shield**

<span id="page-76"></span>
