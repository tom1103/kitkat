# 12 Appendix

## 12.1 Abbreviations and Symbols

**Table 88: Abbreviations and Symbols**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>°C</td><td>Degrees Celsius</td></tr>
<tr><td>°F</td><td>Degrees Fahrenheit</td></tr>
<tr><td>A</td><td>Ampere/AMP</td></tr>
<tr><td>AC</td><td>Alternating current</td></tr>
<tr><td>AWG</td><td>American wire gauge</td></tr>
<tr><td>AMA</td><td>Automatic motor adaptation</td></tr>
<tr><td>DC</td><td>Direct current</td></tr>
<tr><td>D-TYPE</td><td>Drive dependent</td></tr>
<tr><td>EMC</td><td>Electro-magnetic compatibility</td></tr>
<tr><td>ETR</td><td>Electronic thermal relay</td></tr>
<tr><td>fM,N</td><td>Nominal motor frequency</td></tr>
<tr><td>g</td><td>Gram</td></tr>
<tr><td>Hz</td><td>Hertz</td></tr>
<tr><td>hp</td><td>Horsepower</td></tr>
<tr><td>ILIM</td><td>Current limit</td></tr>
<tr><td>IINV</td><td>Rated inverter output current</td></tr>
<tr><td>IM,N</td><td>Nominal motor current</td></tr>
<tr><td>IVLT,MAX</td><td>Maximum output current</td></tr>
<tr><td>IVLT,N</td><td>Rated output current supplied by the drive</td></tr>
<tr><td>kg</td><td>Kilogram</td></tr>
<tr><td>kHz</td><td>Kilohertz</td></tr>
<tr><td>LCP</td><td>Local control panel</td></tr>
<tr><td>m</td><td>Meter</td></tr>
<tr><td>mH</td><td>Millihenry inductance</td></tr>
<tr><td>mA</td><td>Milliampere</td></tr>
<tr><td>ms</td><td>Millisecond</td></tr>
<tr><td>min</td><td>Minute</td></tr>
<tr><td>MCT</td><td>Motion control tool</td></tr>
<tr><td>nF</td><td>Nanofarad</td></tr>
<tr><td>Nm</td><td>Newton meter</td></tr>
<tr><td>ns</td><td>Synchronous motor speed</td></tr>
<tr><td>PM,N</td><td>Nominal motor power</td></tr>
<tr><td>PELV</td><td>Protective extra low voltage</td></tr>
<tr><td>PCB</td><td>Printed circuit board</td></tr>
<tr><td>PM motor</td><td>Permanent magnet motor</td></tr>
</table>
</div>

<span id="page-144"></span>

**Table 88: Abbreviations and Symbols - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Regen</td><td>Regenerative terminals</td></tr>
<tr><td>RPM</td><td>Revolutions per minute</td></tr>
<tr><td>s</td><td>Second</td></tr>
<tr><td>TLIM</td><td>Torque limit</td></tr>
<tr><td>UM,N</td><td>Nominal motor voltage</td></tr>
<tr><td>V</td><td>Volts</td></tr>
</table>
</div>

## 12.2 Definitions

### 12.2.1 AC Drive

###### Coast

The motor shaft is in free mode. No torque on the motor.

###### IVLT, MAX

Maximum output current.

###### IVLT, N

Rated output current supplied by the drive.

###### UVLT, MAX

Maximum output voltage.

### 12.2.2 Input

###### Control commands

Start and stop the connected motor with the LCP and digital inputs.

Functions are divided into 2 groups. Functions in group 1 have higher priority than functions in group 2.

**Table 89: Function Groups**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Group 1</td><td>Reset, coast stop, reset and coast stop, quick stop, DC brake, stop, and [Off].</td></tr>
<tr><td>Group 2</td><td>Start, pulse start, reversing, start reversing, jog, and freeze output.</td></tr>
</table>
</div>

### 12.2.3 Motor

###### Motor running

Torque generated on the output shaft and speed from 0 RPM to maximum speed on the motor.

###### fJOG

Motor frequency when the jog function is activated (via digital terminals or bus).

###### fM

Motor frequency.

###### fMAX

Maximum motor frequency.

<span id="page-145"></span>

###### fMIN

Minimum motor frequency.

###### fM, N

Rated motor frequency (nameplate data).

###### IM

Motor current (actual).

###### IM, N

Nominal motor current (nameplate data).

###### nM, N

Nominal motor speed (nameplate data).

###### ns

Synchronous motor speed.

###### nslip

Motor slip.

###### PM, N

Rated motor power (nameplate data in kW or hp).

###### TM, N

Rated torque (motor).

###### UM

Instantaneous motor voltage.

###### UM, N

Rated motor voltage (nameplate data).

###### Break-away torque

![](_img/p0145-24.png){width=684px}

**Figure 128: Break-away Torque**

###### ηVLT

<span id="page-146"></span>

The efficiency of the drive is defined as the ratio between the power output and the power input.

###### Start-disable command

A start-disable command belonging to the control commands in group 1. See the table in the _chapter Input_ for more details.

###### Stop command

A stop command belonging to the control commands in group 1. See the table in the _chapter Input_ for more details.

### 12.2.4 References

###### Analog reference

A signal transmitted to the analog inputs 53 or 54 can be voltage or current.

- Current input: 0–20 mA and 4–20 mA

- Voltage input: 0–10 V DC

###### Bus reference

A signal transmitted to the serial communication port (FC port).

###### Binary reference

A signal transmitted via the serial communication port.

###### Preset reference

A defined preset reference to be set from -100% to +100% of the reference range. Selection of 8 preset references via the digital terminals. Selection of 4 preset references via the bus.

###### RefMAX

Determines the relationship between the reference input at 100% full-scale value (typically 10 V, 20 mA) and the resulting reference. The maximum reference value is set in parameter 3-03 Maximum Reference.

###### RefMIN

Determines the relationship between the reference input at 0% value (typically 0 V, 0 mA, 4 mA) and the resulting reference. The minimum reference value is set in parameter 3-02 Minimum Reference.

### 12.2.5 Miscellaneous

###### Analog inputs

The analog inputs are used for controlling various functions of the drive.

There are 2 types of analog inputs:

- Current input: 0–20 mA and 4–20 mA.

- Voltage input: 0–10 V DC.

###### Analog outputs

The analog outputs can supply a signal of 0–20 mA, 4– 20 mA, or a digital signal.

###### Automatic motor adaptation, AMA

The AMA algorithm determines the electrical parameters for the connected motor at standstill and compensates for the resistance based on the length of the motor cable.

###### Digital inputs

The digital inputs can be used for controlling various functions of the drive.

<span id="page-147"></span>

###### Digital outputs

Terminals 42 and 45 can be programmed as digital outputs.

###### DSP

Digital signal processor.

###### Relay outputs

The drive provides 2 programmable relay outputs.

###### ETR

Electronic thermal relay is a thermal load calculation based on present load and time. Its purpose is to estimate the motor temperature and prevent overheating of the motor.

###### Initializing

If initializing is carried out (parameter 14-22 Operation Mode), the drive returns to the default setting. Parameter 14-22 Operation Mode does not initialize communication parameters, fault log, or fire mode log.

###### Intermittent duty cycle

An intermittent duty rating refers to a sequence of duty cycles. Each cycle consists of an on-load and an off-load period. The operation can be either periodic duty or non-periodic duty.

###### LCP

The local control panel makes up a complete interface for control and programming of the drive. The LCP is detachable. With the installation kit option, the LCP can be installed up to 3 m (9.8 ft) from the drive in a front panel.

###### GLCP

The graphical local control panel interface for control and programming of the drive. The display is graphical and the panel is used to show process values. The GLCP has storing and copy functions.

###### NLCP

The numerical local control panel interface for control and programming of the drive. The display is numerical and the panel is used to show process values. The NLCP has storing and copy functions.

###### lsb

Least significant bit.

###### msb

Most significant bit.

###### MCM

Short for mille circular mil, an American measuring unit for cable cross-section. 1 MCM = 0.5067 mm<sup>2</sup> .

###### On-line/off-line parameters

Changes to on-line parameters are activated immediately after the data value is changed. To activate changes to offline parameters, press [ _OK_ ].

###### PI controller

The PI controller maintains the desired speed, pressure, temperature, and so on, by adjusting the output frequency to match the varying load.

###### Process PID

<span id="page-148"></span>

The PID control maintains speed, pressure, and temperature by adjusting the output frequency to match the varying load.

###### PCD

Process control data.

###### PFC

Power factor correction.

###### Power cycle

Switch off the mains until the display (LCP) is dark, then turn power on again.

###### Power factor

The power factor is the relation between I1 and IRMS, where I1 is the fundamental current, and IRMS is the total RMS current including harmonic currents.

For this drive, , therefore:

The power factor indicates to which extent the drive imposes a load on the mains supply.

The lower the power factor, the higher the IRMS for the same kW performance.

In addition, a high power factor indicates that the different harmonic currents are low.

The built-in DC coils produce a high power factor, minimizing the imposed load on the mains supply.

###### Pulse input/incremental encoder

An external, digital pulse transmitter used for feeding back information on motor speed. The encoder is used in applications where great accuracy in speed control is required.

###### RCD

Residual current device.

###### Setup

Save parameter settings in 2 setups. Change between the 2 parameter setups and edit 1 setup while the other setup is active.

###### SFAVM

Acronym describing the switching pattern stator flux-oriented asynchronous vector modulation.

###### Slip compensation

The drive compensates for the motor slip by giving the frequency a supplement that follows the measured motor load, keeping the motor speed almost constant.

###### Smart logic control (SLC)

The SLC is a sequence of user-defined actions executed when the associated user-defined events are evaluated as true by the SLC. (Parameter group 13-** Smart Logic).

###### STW

Status word.

###### THD

<span id="page-149"></span>

Total harmonic distortion states the total contribution of harmonic distortion.

###### Thermistor

A temperature-dependent resistor placed where the temperature is to be monitored (drive or motor).

###### Trip

A state entered in fault situations, for example if the drive is subject to overvoltage or when it is protecting the motor, process, or mechanism. Restart is prevented until the cause of the fault has disappeared, and the trip state is canceled by activating reset or, sometimes, by being programmed to reset automatically. Do not use trip for personal safety.

###### Trip lock

Trip lock is a state entered in fault situations when the drive is protecting itself and requiring physical intervention. An example causing a trip lock is the drive being subject to a short circuit on the output. A locked trip can only be canceled by cutting off mains, removing the cause of the fault, and reconnecting the drive. Restart is prevented until the trip state is canceled by activating reset or, sometimes, by being programmed to reset automatically. Do not use trip lock for personal safety.

###### VT characteristics

Variable torque characteristics for pumps and fans.

###### VVC+

If compared with standard voltage/frequency ratio control, Voltage Vector Control (VVC+) improves the dynamics and stability, both when the speed reference is changed and in relation to the load torque.

###### 60° AVM

Refers to the switching pattern 60° asynchronous vector modulation.

## 12.3 Conventions

- Numbered lists indicate procedures.

- Bulleted and dashed lists indicate listings of other information where the order of the information is not relevant.

- Bolded text indicates important information and section headings.

- Italicized text indicates the following:

   - ¢ Cross-reference.

   - ¢ Link.

   - ¢ Footnote.

   - ¢ Alarms/warnings

- Bolded and italicized text indicates the following:

   - ¢ Parameter name.

   - ¢ Parameter option.

   - ¢ Parameter group name.

- All dimensions in drawings are in metric values (imperial values in brackets).

- An asterisk (*) indicates the default setting of a parameter.

<span id="page-150"></span>

<span id="page-151"></span>

<span id="page-152"></span>

![](_img/p0152-00.png){width=681px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
