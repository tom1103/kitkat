# 7 Options and Accessories

## 7.1 Overview of Options and Accessories

The iC7 series also includes various options and accessories, including:

- Functional extensions

- Control panels

- Communication options

- Filters

When ordered separately, the option shipments include a printed guide with the basic installation and safety instructions.

## 7.2 Fieldbus Options

### 7.2.1 Serial Communication

The following serial communication protocols are available for iC7-HVACR:

- Modbus RTU OC7MR

- BACnet MSTP OS7BN

The drive is delivered with the selected protocol, but can be changed to either BACnet MSTP or Modbus RTU.

For the order codes of fieldbus options, see 12.2.4 <u>Control Board Features (+Bxxx).</u>

### 7.2.2 Ethernet Communication

The following Ethernet-based protocols are available:

- Modbus TCP OS7MT

- PROFINET RT OS7PR

- EtherCAT OS7EC

- EtherNet/IP OS7EI

- BACnet IP OS7BI

When ordering a drive with PROFINET RT OS7PR, EtherCAT OS7EC, EtherNet/IP OS7EI, or BACnet IP OS7BI, it is possible to switch between all Ethernet-based protocols.

For the order codes of fieldbus options, see 12.2.4 <u>Control Board Features (+Bxxx).</u>

## 7.3 Functional Extension Options

### 7.3.1 Overview

More I/O functions can be added to the frequency converters to match the specific needs of applications. Depending on the frequency converter variant, up to 4 functional extensions can be added.

**Table 5: Functional Extension Options for iC7-HVACR**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>General Purpose I/O OC7C0</td><td>The General Purpose I/O option adds 3 digital inputs, 2 digital outputs, 2 analog inputs, 1 analog out-put, and temperature measurement support (Pt1000, Ni1000, and KTY81).</td></tr>
<tr><td>Relay Option OC7R0</td><td>The Relay option offers 3 more relays: 2 NO/NC and 1 NO rated for up to 250 V AC/2 A.</td></tr>
</table>
</div>

<span id="page-36"></span>

**Table 5: Functional Extension Options for iC7-HVACR -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Temperature Measurement OC7T0</td><td>The Temperature Measurement option adds 5 temperature sensor inputs with compensation input. Supported sensors are Pt100, Pt1000, Ni1000, and KTY81.</td></tr>
<tr><td>Temperature &amp; Analog I/O OC7T2</td><td>The Temperature &amp; Analog I/O option adds 3 analog inputs, 3 analog output, and support for 3 tem-perature measurements. Supported sensors are 3K, 10K, and PT1000.</td></tr>
</table>
</div>

### 7.3.2 Option Slots

iC7-HVACR frequency converters with the standard control board (B5S, B5E) have 1 option slot, identified as option slot A.

IMPORTANT:

When ordering drives with no options or 1 option only, it is important to consider carefully if more than 1 option is needed later. Drives ordered with no options or 1 option only are shipped with the standard control board (B5S, B5E) and adding more options later is not possible.

If more than 1 functional extension option is selected when ordering the drive, the iC7-HVACR frequency converter is delivered with the advanced control board (A5S, A5E) which can support up to 4 functional extension options.

Drives with the advanced control board (A5S, A5E) can be fitted with 1–4 extra functional extension options, depending on the frame, whereas drives with the standard control board only have 1 functional extension option slot. See <u>Table 6</u> for more information. The following symbols are used to indicate availability:

- X indicates a standard selection.

- O indicates an optional selection.

- A dash (–) indicates that the selection is not available.

For more information on the detailed physical positions of the option slots, see Figure 8.

As the connections to some option positions are established via other options, the following dependencies must be observed when designing the system:

- An option in slot B requires an option in slot A.

- An option in slot D requires an option in slot C.

- An option in slot E requires options in both slot C and slot D.

<span id="page-37"></span>

**Table 6: Number of Functional Extensions per Frame**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="2"><strong>Frame</strong></th><th colspan="2"><strong>Standard control board (B5S, B5E)</strong></th><th colspan="6"><strong>Advanced control board (A5S, A5E)</strong></th></tr>
<tr><td><strong>Number of options</strong></td><td><strong>Slot A</strong></td><td><strong>Number of options</strong></td><td><strong>Slot A</strong></td><td><strong>Slot B</strong></td><td><strong>Slot C</strong></td><td><strong>Slot D</strong></td><td><strong>Slot E</strong></td></tr>
<tr><td rowspan="9">IP20/UL Open Type</td><td>FA02a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA02b</td><td>–</td><td>–</td><td>2</td><td>O</td><td>O</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA03a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA03b</td><td>–</td><td>–</td><td>3</td><td>O</td><td>O</td><td>O</td><td>–</td><td>–</td></tr>
<tr><td>FA04a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA04b</td><td>–</td><td>–</td><td>3</td><td>O</td><td>O</td><td>O</td><td>–</td><td>–</td></tr>
<tr><td>FA05a</td><td>1</td><td>O</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>FA05b</td><td>–</td><td>–</td><td>4</td><td>O</td><td>O</td><td>O</td><td>O</td><td>–</td></tr>
<tr><td>FA06–FA12</td><td>1</td><td>O</td><td>4</td><td>O</td><td>–</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td rowspan="2">IP21/UL Type 1</td><td>FK03</td><td>1</td><td>O</td><td>3</td><td>O</td><td>–</td><td>O</td><td>O</td><td>–</td></tr>
<tr><td>FK05–FK12</td><td>1</td><td>O</td><td>4</td><td>O</td><td>–</td><td>O</td><td>O</td><td>O</td></tr>
<tr><td rowspan="2">IP54/IP55/UL Type 12</td><td>FB03</td><td>1</td><td>O</td><td>3</td><td>O</td><td>–</td><td>O</td><td>O</td><td>–</td></tr>
<tr><td>FB05–FB12</td><td>1</td><td>O</td><td>4</td><td>O</td><td>–</td><td>O</td><td>O</td><td>O</td></tr>
</table>
</div>

![](_img/p0037-03.png){width=682px}

**Figure 7: Option Slot Locations in iC7-HVACR Frequency Converters with the Standard Control Board**

<span id="page-38"></span>

![](_img/p0038-01.png){width=682px}

**Figure 8: Option Slot Locations in iC7-HVACR Frequency Converters with the Advanced Control Board**

<span id="page-39"></span>

## 7.4 Input and Output Filters

### 7.4.1 Sine-wave Filters

Sine-wave filters are installed on the output of the variable frequency drive when additional motor protection is needed, or for reduction of acoustical switching noise from the motor.

The filter provides a sinusoidal output to the motor. The sine-wave filter also reduces motor insulation stress, and is needed when the operating conditions on the motor terminals exceed motor specifications. The acoustic noise from the motor is also damped as a consequence of the sinusoidal wave condition.

An IP21/UL Type 1 kit is available to upgrade the protection rating of the IP20/UL Open Type Sine-wave Filter OF7S1 to IP21/UL Type 1. For guidance on selecting and ordering the correct filter and accessories, contact Danfoss.

When using sine-wave filters on the output, it is important to ensure that the drive switching frequency matches the filter characteristics. For iC7-HVACR drives, this is done by configuring the following parameters in parameter group 3.5 Output Filter:

- In parameter 3.5.1 Output Filter Type, select Sine-wave Filter.

- In parameter 3.5.2 Filter Capacitance, set the capacitance in μF.

- In parameter 3.5.3 Filter Inductance, set the inductance in mH.

- In parameter 3.5.4 Filter Inductance Resistance, set the resistance in ohm.

For more information on parameters, see the application guide of the application software in use.

Default settings of iC7-HVACR drives match the filters offered by Danfoss.

The drive protects against overload by reducing the current and switching frequency. If the filter resonance frequency is higher than the Danfoss filter, derating of the drive output current is to be expected, usually resulting in the need to select a drive 1 size larger. The resonance frequency of the filter is calculated as.

The minimum switching frequency should be at least 3 times the resonance frequency or higher.

### 7.4.2 dU/dt Filters

dU/dt filters are installed on the output of the drive, when additional motor protection is needed to reduce the dU/dt voltage stress on the motor insulation caused by the voltage commutations of the drive.

Compared to sine-wave filters, dU/dt filters have a higher cut-off frequency, and lower inductance and capacitance values. With a dU/dt filter, the voltage waveform supplied to the motor is still pulse-shaped, but the current is sinusoidal.

### 7.4.3 Common-mode Filters

High-frequency common-mode (HF-CM) filters are used to reduce common-mode currents, typically to reduce bearing currents or to reduce high-frequency currents that circulate in the system grounding.

HF-CM filters can be used with other mitigation measures, such as dU/dt and sine-wave filters.

### 7.4.4 Harmonic Filters

iC7 series frequency converters have built-in harmonic filters, offering different levels of harmonic performance.

6-pulse (3N) frequency converters have built-in DC-link filters, which comply with standard requirements. If further reduction is required, external harmonic filters can be used to reduce the THDi levels to 5% or 10%. Ultra low-harmonic (3H) drives have a built-in active filter which provides a THDi level below 5%.

The Advanced Harmonic Filter OF7P2 is a passive harmonic filter with an efficient 2-stage tuned absorption circuit. The absorption circuit is specially tuned to eliminate harmonics starting with the 5th harmonic, and is designed specifically for the supply frequency. The Advanced Harmonic Filter features a compact IP20/UL Open Type enclosure that is easily integrated into existing panel space or next to the drive. The filter is intended to be mounted on a solid surface. If the filter is installed on a pedestal, or mounted on a perforated wall in a cabinet, a back plate is required.

<span id="page-40"></span>

An optional IP21/UL Type 1 kit is also available for improved protection.

For guidance on selecting and ordering the correct filter and accessories, contact Danfoss.

NOTE: Ultra low-harmonic drives (identified with code 3H in the model code) have an integrated filter and do not require an additional harmonic filter.

## 7.5 Kits and Accessories

### 7.5.1 Overview of Kits and Accessories

An extensive selection of kits, accessories, and service parts are available to support installation, flexible layout, upgradability, and continuous operation of the iC7-HVACR frequency converters.

### 7.5.2 Back-channel Cooling Kits

Back-channel cooling applies to frames Fx09–Fx12 and is an alternative to the traditional way of dissipating heat internally in an electrical installation cabinet or electrical room, where heat is removed by extra fans or cooling units.

In back-channel cooling, a unique back-channel duct passes cooling air over the heat sinks with minimal air passing through the electronics area. There is an IP54/UL Type 12 seal between the back-channel cooling duct and the electronics area of the iC7-HVACR frequency converter. Back-channel cooling allows 90% of the heat losses to be exhausted directly outside the enclosure and makes it possible to reduce the size of the cooling system in the panel or switch room considerably. This design improves reliability and prolongs component life by dramatically reducing internal cabinet temperatures and contamination of the electronic components.

Different back-channel cooling kits are available to redirect the airflow based on individual needs. For more information, see <u>10.8.8.3 Back-channel Cooling. For information on ordering cooling kits, see 12.4 Ordering Options and Accessories.</u>

### 7.5.3 Pedestal Kits

Two variants of optional pedestal kits are available for the free-standing FK09–FK12 and FB09–FB12 frequency converters:

- 200 mm (7.9 in)

- 400 mm (15.8 in)

A pedestal and a cable entry plate are required for proper operation of the drive. The pedestal features a front grill to allow proper airflow for cooling the drive.

Frames FK10c/FB10c, FK11/FB11, and FK12/FB12 are delivered with a 200 mm (7.9 in) pedestal as a standard offering, since these frequency converters are always mounted as free-standing.

Available pedestal kits are listed in 12.4 <u>Ordering Options and Accessories. For details on the installation, refer to the installation guides</u> of the kits.

### 7.5.4 Control Panel Mounting Kits and Cables

Control panels can also be mounted apart from the drives, for example, on a wall or panel, allowing remote control and monitoring of the drives. The protection rating of the mounting kits is IP55/UL Type 21.

The control panel requires a dedicated cable. The maximum supported length of the control panel cable is 10 m (33 ft).

There are 2 types of mounting kits:

- Flush mounting kit

- Surface mounting kit

<span id="page-41"></span>

![](_img/p0041-01.png){width=682px}

**Figure 9: Control Panel Mounted in Flush Mounting Kit (Left) and Surface Mounting Kit (Right)**

The available mounting kits and cable options are listed in <u>12.4 Ordering Options and Accessories. For detailed information about</u> installing mounting kits, refer to <u>[iC7 Series Control Panel Mounting Kits Installation Guide (danfoss.com).](https://assets.danfoss.com/documents/latest/407807/AN458833916975en-000301.pdf)</u>

### 7.5.5 Ground Bar Kits

The ground bar kit provides extra grounding points for the drives.

For details on ordering ground bar kits, see 12.4 <u>Ordering Options and Accessories.</u>

### 7.5.6 Cable and Wire Installation Kits

Additional cable and wire installation kits are available to facilitate wiring and to provide extra grounding points.

The multi-wire kit enables the connection of 3 wires to a single terminal in frames Fx09–Fx10. The kit includes parts for making multiwire connections to 3 mains terminals and 3 motor terminals. The ground bar kit provides extra grounding points for FK09–FK12/FB09– FB12 frames.

For details on ordering multi-wire and ground bar kits, see 12.4 <u>Ordering Options and Accessories.</u>

<span id="page-42"></span>
