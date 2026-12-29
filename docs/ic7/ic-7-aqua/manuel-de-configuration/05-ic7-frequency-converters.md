# 5 iC7 Frequency Converters

## 5.1 Overview

The iC7 frequency converter is built as a modular, configurable drive, which can be complemented with functional extensions to match application needs. All options are configurable and can be selected when ordering the drive. Functional extensions, fieldbuses, and additional software can also be added later as a field upgrade.

The drive consists of a power unit, a control unit, and an application software package. In addition, a range of options and accessories are available. The available application software packages and features are described in chapter _iC7-Aqua Application Software_ .

## 5.2 Drive Models and Frame Designations

The iC7 frequency converters have a frame designation that indicates the characteristics of the products. The designations are used in this guide in illustrations and technical data, for example.

The frame designation consists of 4 or 5 characters, for example **FA04b** :

- The 1st character is fixed, and indicates that the hardware provides frequency converter functionality. For iC7 series frequency converters, **F** is used as the first character.

- The 2nd character indicates the protection rating:

   - ¢ **A** : IP20/UL

   - ¢ **K** : IP21/UL Type 1

   - ¢ **B** : IP54/UL Type 12 or IP55/UL Type 12

- The 3rd and 4th characters are a running number 02–12. The number is linked to a specific frame of the product, which is used, for example, in the current rating tables.

- The 5th character is optional, and is only for frames that have specific variants and therefore different dimensions:

   - ¢ **a** : Standard depth and height

   - ¢ **b** : Extended depth

   - ¢ **c** : Extended height

The dimensions of each frame type are given in Exterior and Terminal Dimensions.

Examples of frame designations used in this guide:

- l

- l

   - Frame designation FA04b translates into an IP20/UL Open Type frame 04 with extended depth.

   - Frame designation FK06 translates into an IP21/UL Type 1 frame 06.

- If the reference in an illustration, text, or table applies to all variants, the 2nd character is replaced with an **x** , for example Fx06, indicating FA06, FK06, and FB06.

- If the reference is to all variants of a specific rating, the reference is described with the first 2 characters only, for example **FA** indicating all frames from FA02 to FA12 with the IP20/UL Open Type protection rating.

## 5.3 Power Unit

The drives are designed to fit a wide variety of installation locations, and are available in different protection ratings, making them suitable for installation in cabinets, directly on machines, in dedicated control rooms, and freely installed.

- l

- l

- l

- IP20/UL Open Type frames are designed for installation in enclosed cabinets and similar setups.

- IP21/UL Type 1 frames are designed for indoor installations.

- IP54/IP55/UL Type 12 frames are designed for use in protected areas where the drive is exposed to both dust and water.

<span id="page-23"></span>

![](_img/p0023-01.png){width=682px}

**Figure 3: Frame Offering in the iC7-Aqua Range**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>IP20/UL Open Type, FA02</td><td>2</td><td>IP21/UL Type 1, FK05</td></tr>
<tr><td>3</td><td>IP20/UL Open Type, FA06</td><td>4</td><td>IP21/UL Type 1, FK09</td></tr>
<tr><td>5</td><td>IP54/IP55/UL Type 12, FB11</td><td></td><td></td></tr>
</table>
</div>

The frame variants are identified by a 4–5 character designation, where the first 2 characters indicate the protection rating, and the remaining characters indicate physical dimensions of the frame. For details on the characters in the frame designation, see 5.2 <u>Drive Models and Frame Designations.</u>

The drives are suitable for use in a wide temperature range. The standard operating temperature range for 6-pulse drives is from -30 °C up to +45 °C (-22 °F to +113 °F) when operating in low overload, and from -30 °C to +50 °C (-22 °F to +122 °F) when operating in high overload. With derating, the maximum operating temperature is increased to 60 °C (140 °F). Ultra low-harmonic (ULH) drives are rated to a maximum of 40 °C (104 °F). With derating, the maximum operating temperature is increased to 50 °C (122 °F) for ULH drives. For more information on derating, see <u>Derating for Operating Conditions.</u>

The drives are designed for operation in altitudes up to 4400 m (14400 ft). Derating should be considered for altitudes above 1000 m (3280 ft).

IP20/UL Open Type frames (up to 43 A, 400 V) have pluggable power connectors to make installation and service exchange easy.

The motor output is protected against short circuit, ground fault, and overload. Thermal monitoring is also provided to protect the motor. Unlimited switching on output enables using a contactor or disconnects between the drive and the motor. The drives can operate motors connected in parallel.

Drives rated for 206 A and up (Fx09–Fx12, 400 V) use back-channel cooling, where cooling air is ducted out from the cabinets or cooling rooms, reducing the need for extra cooling. Heat pipe technology is applied in heat sinks in frames Fx09–Fx12.

Integrated filters optimize EMC performance, reduce harmonics on the grid, and match with output requirements:

- Built-in EMC filters can be configured to fit the EMC-related installation requirements. The offering covers drives without filter, filters for use in industrial networks (C3 and C2 compliant variants), and filters compliant to domestic installations (C1 compliant). The maximum motor cable length for installations is 300 m (984 ft). For details on cable lengths, see <u>8.9 Cable Length.</u>

<span id="page-24"></span>

- All 6-pulse drives have a built-in DC-link filter, which reduces the harmonic distortion on the grid. Ultra low-harmonic drives offer active filtering of harmonics.

- External dU/dt filters, sine-wave filters, harmonic filters, and common-mode HF filters are available as optional accessories. For more information about the filters, see Input and Output Filters.

## 5.4 Power Unit Options

The product architecture allows adding configurable hardware options, which increase the robustness of the installation:

- An optional mains switch allows for the manual disconnect of mains power, which increases safety during service. The mains switch is interlocked with the cabinet cover or door to prevent them from being opened while power is still applied. If the mains switch is selected when ordering a drive, it is preinstalled in the drive.

- Optional built-in fuses that offer extra protection against failures inside the drive are available for IP21 and IP54/IP55 drives and for IP20 frames Fx09–Fx12.

- An optional touch protection in front of the power terminals adds extra protection against accidental contact when the enclosure door is open. If the touch protection option is selected when ordering frames FK09–FK12 and FB09–FB12, it is preinstalled in the drive from the factory. Touch protection kits can also be ordered as an accessory and installed as a field upgrade.

- The drives are designed to meet the typical conditions for indoor installation and use. If the drive is exposed to harsher environments, coated printed circuit boards can be selected to have more protection against the environment. Frames Fx09–Fx12 have coated printed circuit boards as a standard option.

- A heat sink access panel is available for drives in the range from 206 A and up (Fx09–Fx12, 400 V) and allows easy access to clean the heat sink fins in the cooling channel.

## 5.5 Control Unit and Interfaces

The drive has an integrated control unit, which consists of a control board with integrated functional safety, integrated communication ports, option slots for additional option boards, and a control panel.

iC7-Aqua drives are available with different control board variants with different interfaces:

- Standard control board with an RS-485 interface (B5S)

- Standard control with a dual Ethernet interface (B5E)

- Advanced control board with an RS-485 interface (A5S)

- Advanced control board with a dual Ethernet interface (A5E)

The default selection is the standard control board with the selected communication interface. The standard control board (B5S, B5E) includes 1 functional extension option slot. If more than 1 option is required, the advanced control board (A5S, A5E) is used. If upgrading to 2 or more options is expected later, a drive with the advanced control board should be selected when configuring the drive. Ethernet port X0 is used for connecting the drive to a PC or similar tools used for commissioning or service.

The control board with the RS-485 port (X4) and the control board with Ethernet ports X1 and X2 allow connecting to fieldbus systems, with support for daisy-chaining and single connections. Communication protocols can be selected when ordering the drive, or alternatively, communication protocols can be activated later with a proof-of-purchase token. If a protocol is selected when ordering a drive, the protocol is preconfigured in the drive from the factory. For more information on the features of each control board, see <u>Table 4.</u>

<span id="page-25"></span>

**Table 4: Control Board Features**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Feature</strong></th><th colspan="4"><strong>Control board</strong></th></tr>
<tr><td><strong>Standard serial (B5S)</strong></td><td><strong>Advanced serial (A5S)</strong></td><td><strong>Standard Ethernet (B5E)</strong></td><td><strong>Advanced Ethernet (A5E)</strong></td></tr>
<tr><td>Ethernet port (for ser-vice)</td><td>X0</td><td>X0</td><td>X0</td><td>X0</td></tr>
<tr><td>Communication protocol</td><td colspan="2">Serial (RS-485)</td><td colspan="2">Dual Ethernet</td></tr>
<tr><td>Communication inter-faces for fieldbus</td><td colspan="2">X4</td><td colspan="2">X1, X2</td></tr>
<tr><td>Supported fieldbus pro-tocols<sup>(1)</sup></td><td colspan="2">Modbus RTU</td><td colspan="2">Modbus TCP, PROFINET RT, EtherNet/IP, EtherCAT</td></tr>
<tr><td>24 V external supply</td><td>–</td><td>X</td><td>X</td><td>X</td></tr>
<tr><td>I/O configuration</td><td colspan="4">4 DI, 2 combined DI/DO, 2 AI, 1 AO, 2 x relay</td></tr>
<tr><td>Real-time clock with bat-tery backup</td><td>X</td><td>X</td><td>–</td><td>X</td></tr>
<tr><td>SD card reader</td><td>–</td><td>X</td><td>–</td><td>X</td></tr>
<tr><td>Number of option slots</td><td>1</td><td>2–4<sup>(2)(2)</sup></td><td>1</td><td>2–4<sup>(2)</sup></td></tr>
</table>
</div>

_1) See 12.2.4 Control Board Features (+Bxxx) for a list of available fieldbus protocols._

_2) The number of option slots varies between frames. For details, see 7.3.2 Option Slots._

###### See <u>Figure 4</u> for an illustration of the control unit mechanics.

![](_img/p0025-06.png){width=253px}

![](_img/p0025-07.png){width=56px}

![](_img/p0025-08.png){width=55px}

![](_img/p0025-09.png){width=10px}

**Figure 4: Control Unit Mechanics for iC7-Aqua Frequency Converters with the Advanced Control Board (A5S, A5E)**

- 1 Control board

- 3 Option placed in slot C

- 2 Interface board 4 Option connectors

![](_img/p0025-14.png){width=720px}

<span id="page-26"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>5</td><td>EMC plate</td><td>6</td><td>Terminal cover</td></tr>
<tr><td>7</td><td>Control panel</td><td>8</td><td>Options placed in slots A and B</td></tr>
<tr><td>9</td><td>EMC plate</td><td>10</td><td>Basic I/O board</td></tr>
</table>
</div>

iC7-Aqua is delivered with the Aqua application software package and the selected fieldbus protocol. Updates can be made later with a proof-of-purchase token.

## 5.6 Control Panels

The iC7 series offers user interfaces to suit different operational needs.

![](_img/p0026-05.png){width=682px}

**Figure 5: Control Panel Options**

- **Blind Panel OPX00** : The Blind Panel has indicators showing the status of the drive and the fieldbus connection. It is typically used when limited interaction is required with the drive after installation and commissioning, or when the drives are controlled by fieldbus.

- **Control Panel 2.8 OPX20** : The Control Panel 2.8 is typically used when regular interaction with the drive is expected. The Control Panel 2.8 has the basic status and fieldbus indicators, a 2.8 inch graphical display, and tactile feedback buttons. The halo around the navigation buttons indicates the drive status and is visible from a long distance.

Mounting kits are available for external mounting of control panels. For more information, see 7.5.4 <u>Control Panel Mounting Kits and Cables.</u>

## 5.7 Functional Safety

A galvanic isolated, dual channel Safe Torque Off (SIL 3, PL e) input is offered as standard in the drive. It also contains an STO feedback output that can be used as a status signal, or as a diagnostic signal to external safety equipment. This version of functional safety cannot be upgraded in the field.

## 5.8 Overload Capability

### 5.8.1 Load Profile Overview

When selecting a drive, it is important to know the load characteristic and load cycle of the application to ensure optimal performance.

The output current rating is selected based on the application load profile. In addition, derating of the output current may be needed, for example, if operational temperature is increased, or the drive is installed in an altitude above 1000 m (3300 ft). For more information on derating, see <u>Derating for Operating Conditions.</u>

<span id="page-27"></span>

iC7-Aqua drives are rated with 2 output current categories:

- **Low overload (LO)** : 110% load for 1 minute every 10 minutes.

- **High overload (HO1)** : Up to 150% load for 1 minute every 10 minutes, with a break-away torque of up to 170%.

![](_img/p0027-04.png){width=682px}

**Figure 6: Low-overload and High-overload Curves**

For the startup of motors, a short-time break-away torque can be applied for 2 s (frames Fx02–Fx08) or 3 s (frames Fx09–Fx12). The rating depends on setting and actual current rating.

For ratings of the drives at rated voltage and frequency, see Ratings.

MyDrive® Select can also be used to support the selection, including calculations and optimizations, of the drive.

### 5.8.2 Low Overload (LO)

The low-overload profile supports applications running at a non-varying or slowly varying load, where a limited overload capability is required. It is typically used in applications with a variable torque load.

The low-overload profile allows the drive to run at **110% load for 1 minute every 10 minutes** .

Typical applications where the low-overload profile is used are:

- Fans

- Centrifugal pumps

- Blowers and aerators

- Screw compressors

- Mixers

### 5.8.3 High Overload (HO1)

The high-overload profile is typical for applications which require higher short-term overload and constant-torque operations.

When operated in the high-overload mode, the drive output rating is defined for 1 motor size down compared to the low-overload profile.

With the high-overload profile, the drive is able to run with a load of **up to 150% for 1 minute every 10 minutes, with a break-away torque of up to 170%** , depending on size. For drive-specific data, see Ratings.

Typical applications where the high-overload profile is used are:

- Decanter/centrifuge

- Piston compressors

- Piston pumps

- High-pressure pumps

- Mixers

- Agitators

<span id="page-28"></span>
