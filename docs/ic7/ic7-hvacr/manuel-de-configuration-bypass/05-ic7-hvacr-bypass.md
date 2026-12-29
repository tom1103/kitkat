# 5 iC7-HVACR Bypass

## 5.1 Overview

The iC7-HVACR Bypass is built as a modular, configurable unit, which can be complemented with functional extensions to match application needs. All options are configurable and can be selected when ordering the bypass. Functional extensions, fieldbuses, and additional software can also be added later as a field upgrade.

The bypass consists of a power unit, a control unit, and an application software package. In addition, a range of options and accessories are available. The available application software packages and features are described in chapter _iC7-HVACR Bypass Application Software_ .

## 5.2 Bypass Frame Designations

The iC7-HVACR Bypass has a frame designation that indicates the characteristics of the unit. The designations are used in this guide in illustrations and technical data, for example.

The frame designation consists of 4 characters, for example **PK11** :

![](_img/p0017-08.png){width=682px}

**Figure 3: Frame Designation for iC7-HVACR Bypass**

The dimensions of each frame type are given in 9.1 <u>Exterior and Terminal Dimensions Overview.</u>

## 5.3 Bypass Unit

The bypass has a UL Type 1 protection rating and is designed for indoor installations, although it is suitable for use in a wide temperature range. The standard operating temperature range is from -10 °C to +40 °C (-14 °F to +104 °F). With derating, the maximum operating temperature increases to +55 °C (+131 °F). For more information on derating, see <u>10.4.1 Derating for Operating Conditions.</u>

The bypass is designed for operation in altitudes up to 4400 m (14400 ft). Derating should be considered for altitudes above 1000 m (3280 ft).

The motor output is protected against short circuit, ground fault, and overload. Thermal monitoring is also provided to protect the motor.

## 5.4 Power Unit Configurations

The iC7-HVACR Bypass can be configured with 2 types of switches to prevent damage to wiring and equipment: mains fusible disconnect and a circuit breaker.

- The mains fusible disconnect uses a replaceable fuse to prevent damage to the unit. When the current exceeds a safe level due to short circuits or overloads, the fuse melts and the mains power supply is interrupted until the fuse is replaced. The mains fusible disconnect can also be used as a manual switch to temporarily turn off power to the unit.

<span id="page-18"></span>

- The circuit breaker uses a physical switch that automatically turns off to prevents damage to the unit. When the current exceeds a safe level due to short circuits or overloads, the circuit breaker automatically trips and turns off, which interrupts the mains power. Power is restored by physically turning the switch the on position. The circuit breaker switch can also be used as a manual switch to temporarily turn off power to the unit.

## 5.5 Control Unit and Interfaces

The iC7-HVACR Bypass has an integrated control unit, which consists of a control board with integrated communication ports, option slots for additional option boards, and a control panel. The control board has an RS-485 interface (B5S) that includes 1 functional extension option slot. Ethernet port X0 is used for connecting the drive to a PC or similar tools used for commissioning or service. The RS-485 port (X4) allows connecting to fieldbus systems, with support for daisy-chaining and single connections.

Communication protocols can be selected when ordering the bypass, or alternatively, communication protocols can be activated later with a proof-of-purchase token. If a protocol is selected when ordering the bypass, the protocol is preconfigured in the drive from the factory. For more information on the features of each control board, see Table 3.

**Table 3: Control Board Features**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Feature</strong></th><th><strong>Control board</strong></th></tr>
<tr><td><strong>Standard serial (B5S)</strong></td></tr>
<tr><td>Ethernet port (for service)</td><td>X0</td></tr>
<tr><td>Communication protocol</td><td>Serial (RS-485)</td></tr>
<tr><td>Communication interfaces for fieldbus</td><td>X4</td></tr>
<tr><td>Supported fieldbus protocols<sup>(1)</sup></td><td>Modbus RTU, BACnet MSTP</td></tr>
<tr><td>24 V external supply</td><td>–</td></tr>
<tr><td>I/O configuration</td><td>4 DI, 2 combined DI/DO, 2 AI, 1 AO, 2 x relay</td></tr>
<tr><td>Real-time clock with battery backup</td><td>X</td></tr>
<tr><td>SD card reader</td><td>–</td></tr>
<tr><td>Number of option slots</td><td>1</td></tr>
</table>
</div>

_1) See 12.2.3 Communication Interface (+Bxxx) for a list of available fieldbus protocols._

## 5.6 Control Panel

The iC7-HVACR Bypass provides a control panel on the bypass exterior for the user interface. The OPX26 control panel is equipped with a graphical display and buttons enabling access to bypass parameters and settings. The control panel is designed for ease of use with dedicated fieldbus indicators and a color coded halo to quickly identify operational status, even from a distance.

<span id="page-19"></span>

![](_img/p0019-01.png){width=525px}

![](_img/p0019-02.png){width=8px}

**Figure 4: OXP26 Control Panel**

![](_img/p0019-04.png){width=696px}

## 5.7 Overload Capability

### 5.7.1 Load Profile Overview

When selecting the bypass, it is important to know the load characteristic and load cycle of the application to ensure optimal performance.

The output current rating is selected based on the application load profile. In addition, derating of the output current may be needed, for example, if operational temperature is increased, or the bypass is installed in an altitude above 1000 m (3300 ft). For more information on derating, see <u>Derating for Operating Conditions.</u>

The iC7-HVACR Bypass is rated with 2 output current categories:

- **Low overload (LO)** : 110% load for 1 minute every 10 minutes.

- **High overload (HO1)** : Up to 150% load for 1 minute every 10 minutes, with a break-away torque of up to 200%.

![](_img/p0019-12.png){width=682px}

**Figure 5: Low Overload and High Overload Curves**

For the start up of motors, a short time break-away torque can be applied for 2 s. The rating depends on setting and actual current rating. For ratings of the bypass at rated voltage and frequency, see <u>8.1.2 441–480 V AC, Current and Power Ratings.</u>

MyDrive® Select can also be used to support the selection, including calculations and optimizations, of the bypass.

### 5.7.2 Low Overload (LO)

The low-overload profile supports applications running at a non-varying or slowly varying load, where a limited overload capability is required. It is typically used in applications with a variable torque load.

The low-overload profile allows the bypass to run at **110% load for 1 minute every 10 minutes** .

<span id="page-20"></span>

Typical applications where the low-overload profile is used are:

- Air handling units (AHU)

- Rooftop units (RTU)

- Chilled water pumps

- Cooling tower fans

### 5.7.3 High Overload (HO)

The high-overload profile is typical for applications which require higher short-term overload and constant torque operations.

When operated in the high-overload mode, the bypass output rating is defined for 1 motor size down compared to the low-overload profile.

With the high-overload profile, the bypass is able to run with a load of **up to 150% for 1 minute every 10 minutes, with a break-away torque of up to 200%** , depending on size.

Typical applications where the high-overload profile is used are:

- High-pressure pumps

- Piston compressors

- Piston pumps

<span id="page-21"></span>
