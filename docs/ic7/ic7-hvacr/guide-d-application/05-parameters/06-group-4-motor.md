# Group 4 Motor

## Motor Overview

This parameter group contains parameters for configuring the motor, motor control, and motor protection.

<span id="page-122"></span>

## Group 4.1 Motor Status

#### P 4.1.1 Motor Current

Shows the actual motor current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9000|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.2 Relative Motor Current

Shows the actual motor current in % of the nominal motor current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|9001|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.3 U-phase RMS Current

Shows the U-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9020|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.4 V-phase RMS Current

Shows the V-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9021|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.5 W-phase RMS Current

Shows the W-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9022|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.6 Motor Voltage

Shows the actual motor voltage.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9005|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.7 Relative Motor Voltage

Shows the actual motor voltage in % of the nominal motor voltage.

<span id="page-123"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|9006|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.11 Motor Torque

Shows the actual motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (-10000000 — 10000000)|
|---|---|---|---|
|**Parameter Number:**|9009|**Unit:**|Nm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.12 Relative Motor Torque

Shows the motor torque in % of the nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1708|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.13 Motor Shaft Power

Shows the actual power at the motor shaft.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9008|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.14 Relative Motor Shaft Power

Shows the actual motor shaft power in % of the nominal motor shaft power.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|1707|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.15 Motor Electrical Power

Shows the actual motor power.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9043|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.16 Motor Thermal Load (ETR)

Shows the estimated thermal load of the motor calculated by the ETR function.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2951|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../_img/p0123-20.png){width=720px}

<span id="page-124"></span>

#### P 4.1.17 Motor Current Output

Select an output for the motor current signal. The scale of the signal is 0–100% of the nominal current.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2302|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 4.1.18 Motor Voltage Output

Select an output for the motor voltage signal. The scale of the signal is 0–100% of the nominal voltage.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2303|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 4.1.19 Absolute Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is 0–100% of the absolute value of the nominal torque.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2306|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 4.1.20 Extended Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is -200...200% of the nominal torque.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2310|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

#### P 4.1.21 Absolute Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is 0–100% of the absolute value of the nominal speed.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2301|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

#### P 4.1.22 Extended Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is -200...200% of the nominal speed.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2309|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 4.1.23 Motor Power Output

Select an output for the motor power signal. The scale of the signal is 0–100% of the nominal power.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-125"></span>

|**Parameter Number:**|2305|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 4.1.24 AMA in progress

Shows the progress of the Automatic Motor Adaptation (AMA).

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|429|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.25 Motor Shaft Power Filtered

Shows the filtered power at the motor shaft with a filter time of 1 second.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9042|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 4.1.26 Motor Temperature

Shows the actual temperature of the motor.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|1630|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## Group 4.2 Motor Data

### Group 4.2.1 General Settings

#### P 4.2.1.1 Motor Type

Select the motor type.

|**Default Value:**|0 (Induction Motor)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|407|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Induction Motor|Asynchronous Induction Motor.|
|1|Permanent Magnet Motor|Permanent Magnet Synchronous Motor.|
|2|Sync. Reluctance Motor|Synchronous reluctance motor.|

#### P 4.2.1.2 Number of Pole Pairs

Set the number of pole pairs. For example, a 4-pole motor is set as 2 pole pairs.

|**Default Value:**<br>2|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|
|**Parameter Number:**<br>406|**Unit:**|–|

<span id="page-126"></span>

|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|
|---|---|---|---|

The synchronous speed of a motor can be calculated when the supply frequency and number of pole pairs are known. The formula to calculate the synchronous speed of the motor (ns) with supply frequency (f) and number of pole pairs (p) is as follows:

![](../_img/p0126-03.png){width=682px}

**Figure 77: Two Inductors in 1 Phase Connected in Series to A) 2 Poles B) 4 Poles**

While the frequency is determined by the grid or the AC drive, the number of poles is determined by the way the stator inductors are connected. Pole pairs (p) or pole number and synchronous motor speed lists the number of poles corresponding to synchronous speed (n0) at 50 Hz and 60 Hz supply.

**Table 36: Number of Pole Pairs (p) and Nominal Speed (~nn) for Motors @ 50 Hz and 60 Hz**

|**Number of pole pairs (p)**|**~nn @ 50 Hz**|**~nn @ 60 Hz**|
|---|---|---|
|1|2700–2880|3250–3460|
|2|1350–1450|1625–1730|
|3|700–960|840–1153|

**Table 37: Pole Pairs (p) or Pole Number and Synchronous Motor Speed**

|**Number of pole pairs (p)**|**1**|**2**|**3**|**4**|**6**|
|---|---|---|---|---|---|
|Number of poles|2|4|6|8|12|
|50 Hz supply|3000|1500|1000|750|500|
|60 Hz supply|3600|1800|1200|900|600|

The dependency of the motor’s synchronous speed ns in RPM of the frequency f of the power supply in Hz (parameter 1.1.1 Grid Frequency) and the number of pole pairs in parameter 4.2.1.2 Number of Pole Pairs is provided by the earlier formula.

For example, for a motor with 2 pole pairs (4 poles) and a frequency of the power supply of 50 Hz, the synchronous speed of the motor is:

ns=<sup>60×</sup><sup>_f_</sup> [RPM] = 1500 RPM _p_

#### P 4.2.1.3 AMA Mode

Select the Automatic Motor Adaptation (AMA) mode. If motor type was set to induction motor, the results of the measurement can be seen under the menu Induction Motor. If motor type was set to either permanent magnet motor or synchronous reluctance motor, the result can be seen under the menu Synchronous Motor.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|420|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

![](../_img/p0126-16.png){width=701px}

<span id="page-127"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|AMA is disabled for normal operation.|
|3|Motor Data|The next start command initiates measurement of the motor data.|
|4|Reduced Motor Data (Rs)|The next start command initiates a measurement of the motor|
|||stator resistance - Rs. This method also works if a sine-wave filter is|
|||connected between the motor and drive.|

Automatic Motor Adaptation (AMA) is an automated test procedure providing an optimization of the motor parameters for improved shaft performance. The measurement is performed based on the motor product label data in parameter group 4.2.2 Motor Nameplate Data. The motor-type-specific parameters in parameter group 4.2.3 Induction Motor or parameter group 4.2.4 Permanent Magnet Motor are recalculated and used to fine-tune the motor control algorithm. Running the AMA procedure also maximizes the automatic energy optimization (AEO) feature of the drive. AMA also allows the automatic detection of the motor type based on the product label data.

- The AMA must be run on a cold motor. Running the AMA multiple times also increases the motor temperature.

- The AMA must be conducted with the motor at standstill.

- Avoid generating external torque during AMA.

- The AMA cannot run with a sine-wave filter connected.

- Uncoupling the load from the motor is not needed.

- The duration of the AMA depends on the power rating of the motor.

- Changing the product label data in parameter group 4.2.2 Motor Nameplate Data also modifies the data in the parameter group 4.2.3 Induction Motor or 4.2.4 Permanent Magnet Motor.

NOTE: The parameter automatically switches back to Off after the AMA has been performed.

#### P 4.2.1.5 Motor Cable Length

Set the motor cable length.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|425|**Unit:**|m|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

In some products, depending on the EMC configuration, this parameter may adjust the allowable switching frequency automatically to achieve optimum performance of the drive system.

Depending on whether metric or imperial units are in use, give the value for the parameter in either meters (m) or feet (ft). The value range is different with the different units.

#### P 4.2.1.6 Output Phase Sequence

Set the output phase sequence. This function virtually swaps the output phases, which can be used to change the direction of motor rotation without having to physically rewire motor cables.

|**Default Value:**|0 (UVW)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|431|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

<span id="page-128"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|UVW|Select the normal phase sequence.|
|1|WVU|Select the reverse phase sequence.|

#### P 4.2.1.7 Motor Rotation Check

Set this parameter to initiate a visual inspection process of the rotation direction of the motor. The process is guided. It will rotate the motor at 5 Hz.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7050|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|The feature is disabled.|
|1|On||

### Group 4.2.2 Motor Nameplate Data

These parameters allow the setting of motor nameplate data.

Often, permanent magnet motors have torque but not power given on the motor nameplate. For those motors, set the speed and torque product label settings, then the system calculates the power value. The system also calculates the torque value for induction motors, when the power and speed values are set.

When a higher priority parameter is set, the value of the lower priority parameter is calculated by the system. The parameters have the following priority order:

1. Nominal Power

2. Nominal Speed

3. Nominal Torque

To calculate the nominal torque of the motor, first set nominal power and then nominal speed.

To calculate nominal power of the motor, first set nominal speed and then nominal torque.

#### P 4.2.2.1 Nominal Power

Set the nominal motor shaft power.

|**Default Value:**|5.50|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|405|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.2.2 Nominal Current

Set the nominal motor current.

|**Default Value:**|11.5|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|400|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

<span id="page-129"></span>

#### P 4.2.2.3 Nominal Speed

Set the nominal motor shaft speed.

|**Default Value:**|1450|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|402|**Unit:**|rpm|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.2.4 Nominal Frequency

Set the nominal motor frequency.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|403|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.2.5 Nominal Voltage

Set the nominal motor voltage.

|**Default Value:**|400|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|401|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.2.6 Nominal Torque

Set the nominal torque from the nameplate of the motor.

|**Default Value:**|52521.13|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9951|**Unit:**|NomTorqueSI|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### Group 4.2.3 Induction Motor

#### P 4.2.3.1 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

|**Default Value:**|1.21|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|408|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.3.2 Rotor Resistance Rr

Set the motor rotor resistance. Overwritten by AMA.

|**Default Value:**|0.79|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|409|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Use any of the following methods for setting Rr:

- Run an AMA on a cold motor. The drive measures the value from the motor. All compensations are reset to 100%.

- Enter the Rr value manually. Obtain the value from the motor supplier.

<span id="page-130"></span>

l Use the Rr default setting. The drive establishes the setting based on the motor nameplate data.

#### P 4.2.3.3 Iron Loss Resistance Rfe

Set the motor iron-loss equivalent resistance.

|**Default Value:**|874|**Parameter Type:**|Range (0 — 11000000000)|
|---|---|---|---|
|**Parameter Number:**|413|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

The RFe value cannot be found by performing an AMA. The RFe value is especially important in torque control applications. If RFe is unknown, make sure to keep the default setting of the parameter.

#### P 4.2.3.4 Stator Leakage Reactance Xls

Set the motor stator leakage reactance. Overwritten by AMA.

|**Default Value:**|0.03|**Parameter Type:**|Range (0.00 — 62.83)|
|---|---|---|---|
|**Parameter Number:**|440|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Use any of the following methods for setting Xls:

- Run an AMA on a cold motor. The drive measures the value from the motor.

- Enter the Xls value manually. Obtain the value from the motor supplier.

- Use the Xls default setting. The drive establishes the setting based on the motor nameplate data.

#### P 4.2.3.5 Rotor Leakage Reactance Xlr

Set the motor rotor leakage reactance. Overwritten by AMA.

|**Default Value:**|0.03|**Parameter Type:**|Range (0.00 — 62.83)|
|---|---|---|---|
|**Parameter Number:**|441|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Use any of the following methods to set Xlr:

- Run an AMA on a cold motor. The drive measures the value from the motor.

- Enter the Xlr value manually. Obtain the value from the motor supplier.

- Use the Xlr default setting. The drive establishes the setting based on the motor nameplate data.

#### P 4.2.3.6 Magnetizing Reactance Xm

Set the motor magnetizing reactance. Overwritten by AMA.

|**Default Value:**|0.94|**Parameter Type:**|Range (0.00 — 62.83)|
|---|---|---|---|
|**Parameter Number:**|442|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### Group 4.2.4 Synchronous Motor

#### P 4.2.4.1 Back EMF

Set the stator nominal induced voltage (back-EMF voltage) when running at 1000 RPM (line-to-line RMS). Overwritten by AMA.

|**Default Value:**<br>190|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|

<span id="page-131"></span>

|**Parameter Number:**|415|**Unit:**|V|
|---|---|---|---|
|**Data Type:**<br>4.2.4.2 Stator Resis<br>et the motor stator re|REAL<br>tance Rs<br>sistance. Overwritten by AMA.|**Access Type:**|Read/Conditional Write|
|**Default Value:**|1.21|**Parameter Type:**|Range (0 — 1000000)|
|**Parameter Number:**|408|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.4.2 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

#### P 4.2.4.3 d-axis Inductance Ld

Set the motor non-saturated d-axis inductance. Overwritten by AMA.

|**Default Value:**|23.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|417|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.4.4 d-axis Inductance Ld-Sat

Set the motor saturated d-axis inductance. Overwritten by AMA.

|**Default Value:**|23.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|418|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.4.5 Ld Saturation Point

Set the point (in % of nominal motor current) at which the Ld inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 300)|
|---|---|---|---|
|**Parameter Number:**|426|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.4.6 q-axis Inductance Lq

Set the motor non-saturated q-axis inductance. Overwritten by AMA.

|**Default Value:**|85.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|427|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 4.2.4.7 q-axis Inductance Lq-Sat

Set the motor saturated q-axis inductance. Overwritten by AMA.

|**Default Value:**|85.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|422|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

![](../_img/p0131-19.png){width=720px}

<span id="page-132"></span>

#### P 4.2.4.8 Lq Saturation Point

Set the point (in % of nominal motor current) at which the Lq inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 300)|
|---|---|---|---|
|**Parameter Number:**|424|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

## Group 4.3 Motor Control

### Group 4.3.1 General Settings

#### P 4.3.1.1 Motor Control Principle

Select the motor control principle.

|**Default Value:**|1 (VVC+ Control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2503|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|U/f Control|Selects U/f control as motor control.|
|1|VVC+ Control|Selects Voltage Vector Control (VVC+) as motor control.|
|2|FVC+ Control|Selects Flux Vector Control (FVC+) as motor control.|

#### P 4.3.1.2 Breakaway Current Boost

Enables the breakaway current boost, which temporarily allows a higher starting current.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2930|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 4.3.1.9 Maximum Motor Voltage

Set the maximum output voltage applied to the motor. This can be used to avoid a field-weakening operation when running at speeds above the nominal motor speed, when the drive is supplied with a voltage higher than the nominal motor voltage.

|**Default Value:**|400|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|5433|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-133"></span>

#### P 4.3.1.10 Motor Voltage Limitation Mode

Motor voltage limitation mode selection. The limitation is performed based on the DC-link voltage.

|**Default Value:**|0 (Average DC-link voltage)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4620|**Unit:**|–|
|**Data Type:**<br>he following are the s|UINT<br>elections for the parameter.|**Access Type:**|Read/Write|
|**Selection Number**|**Selection Name**|**Selection Description**||
|0|Average DC-link voltage|Motor voltage is limited bas|ed on the average DC-link voltage.|
|1|Minimum DC-link voltage|Motor voltage is limited bas|ed on the minimum DC-link voltage.|

The following are the selections for the parameter.

### Group 4.3.2 U/f Settings

The parameters are used to set the U/f motor control curve manually. Make sure that the parameter Motor Control Principle is set to U/f.

![](../_img/p0133-07.png){width=682px}

**Figure 78: U/f Settings**

#### P 4.3.2.1 Voltage Point 0

Set the U/f curve voltage point 0.

|**Default Value:**|8|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2600|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.2 Voltage Point 1

Set the U/f curve voltage point 1.

|**Default Value:**|80|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2601|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.3 Voltage Point 2

Set the U/f curve voltage point 2.

|**Default Value:**<br>160|**Parameter Type:**<br>Range (0 — \*)|
|---|---|

<span id="page-134"></span>

|**Parameter Number:**|2602|**Unit:**|V|
|---|---|---|---|
|**Data Type:**<br>4.3.2.4 Voltage Poi|REAL<br>nt 3|**Access Type:**|Read/Write|
|et the U/f curve volta<br>**Default Value:**|ge point 3.<br>240|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**|2603|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.4 Voltage Point 3

Set the U/f curve voltage point 3.

#### P 4.3.2.5 Voltage Point 4

Set the U/f curve voltage point 4.

|**Default Value:**|320|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2604|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.6 Voltage Point 5

Set the U/f curve voltage point 5.

|**Default Value:**|400|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2605|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.7 Frequency Point 0

Set the U/f curve frequency point 0.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2610|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.8 Frequency Point 1

Set the U/f curve frequency point 1.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2611|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.9 Frequency Point 2

Set the U/f curve frequency point 2.

|**Default Value:**|20|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2612|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 4.3.2.10 Frequency Point 3

<span id="page-135"></span>

Set the U/f curve frequency point 3.

|**Default Value:**|30|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2613|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.11 Frequency Point 4

Set the U/f curve frequency point 4.

|**Default Value:**|40|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2614|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.2.12 Frequency Point 5

Set the U/f curve frequency point 5.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|2615|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 4.3.4 VVC+ & U/f Settings

#### P 4.3.4.1 Slip Compensation

Set the slip compensation in % of nominal motor slip.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2804|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.2 Slip Compensation Tc

Set the slip compensation time constant.

|**Default Value:**|50.00|**Parameter Type:**|Range (0.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|2805|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.3 High-speed Load Comp.

Set the high-speed load compensation in % of the motor voltage drop.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2803|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

The parameters 4.3.4.3 High-speed Load Comp. and 4.3.4.4 Low Speed Load Comp. are used to set the % value to compensate voltage in relation to load when the motor is running at high/low speed, and obtain the optimum U/f characteristics. The motor size determines the frequency range within which the parameters are active, as shown in the illustration.

<span id="page-136"></span>

![](../_img/p0136-01.png){width=682px}

**Figure 79: Changeover from Low Speed Load Compensation to High Speed Load Compensation**

#### P 4.3.4.4 Low-speed Load Comp.

Set the low-speed load compensation in % of the motor voltage drop.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2802|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.5 Res. Damp. Gain

Set the resonance damping gain in % of nominal slip for induction motors, and 0.1 times the nominal frequency for permanent magnet motors.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2806|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.6 Res. Damp. High Pass Tc

Set the resonance damping high-pass time constant.

|**Default Value:**|50.00|**Parameter Type:**|Range (0.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|2807|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.7 Res. Damp Low Pass Tc

Set the resonance damping low-pass time constant.

|**Default Value:**|1.00|**Parameter Type:**|Range (0.00 — 100000.00)|
|---|---|---|---|
|**Parameter Number:**|2808|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.9 Res. Damp. High Pass Tc (SM)

Set time constant of resonance damping for VVC+ control of synchronous motors (SM).

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 1)|
|---|---|---|
|**Parameter Number:**<br>2819|**Unit:**|s|

<span id="page-137"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|

#### P 4.3.4.10 Motor Model Tc (SM)

Set the time constant of the internal model used for VVC+ control of synchronous motors (SM). A lower value improves the dynamic control performance. A higher value improves the noise reduction.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|2820|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.11 Low Speed Minimum Current

Set the low-speed minimum current reference in % of nominal motor current.

|**Default Value:**|20|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2837|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.12 Nominal Magnetization Speed

Set the minimum speed for nominal motor magnetization. Used by constant torque (CT).

|**Default Value:**|0.5|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2844|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.13 Zero Speed Magnetization

Set the % of motor magnetization at 0 speed used by constant torque (CT). The selection of a low value reduces energy loss in the motor, but also reduces load capacity.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|2845|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.14 Current Limiter Kp

Set the proportional gain of the current limit controller.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|3193|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.3.4.15 Current Limiter Ti

Set the integration time of the current limit controller. The value is scaled to % of the nominal setting.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|3194|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-138"></span>

## Group 4.5 Protection

#### P 4.5.4 ETR Overtemperature Response

Select the response to motor overtemperature indicated by the electronic thermal relay (ETR).

|**Default Value:**|10 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2825|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 4.5.5 Motor Thermistor Input

Select an input for the motor thermistor feedback.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2839|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 4.5.6 Motor Thermistor Response

Select the response to a motor thermistor event.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2846|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 4.5.7 Motor Temperature Input

Select the input for the motor temperature sensor.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2847|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

![](../_img/p0138-18.png){width=701px}

<span id="page-139"></span>

#### P 4.5.8 Motor Temperature Warning Level

Set the temperature level for issuing a warning.

|**Default Value:**|120|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|2848|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.5.9 Motor Temperature Fault Level

Set the temperature level for issuing a fault. The response is ramp down and coast.

|**Default Value:**|150|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|2919|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.5.10 Motor Sync Loss

Select the drive response if the synchronization between motor and drive is lost. This is only relevant when using a permanent magnet or synchronous reluctance motor.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2922|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disable|Synchronization loss detection is disabled.|
|1|Fault|The drive issues a fault if this event happens.|
|3|Warning|The drive will issue a warning if this event happens.|

#### P 4.5.12 Demagnetization Protection

Set the maximum allowed motor current. At this level the drive will disable the inverter to protect the motor. This limit can be used to

protect PM motors from demagnetization caused by too high peak currents. The value is given in percentage of motor nominal current. If set to 0, the function is disabled.

|**Default Value:**|–|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2368|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 4.6 Connection Monitors

### Group 4.6.1 While Running

#### P 4.6.1.1 Start-up Detection

Specific monitor to check for disconnections when a start command is received. The associated responses be configured in the following parameters.

|**Default Value:**<br>0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-140"></span>

|**Parameter Number:**|6070|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**||
|0|Disabled|Disables the function.||
|1|Enabled|Enables the function.||

The following are the selections for the parameter.

#### P 4.6.1.2 Missing Motor Phase Response

Select the response to a missing motor phase.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2348|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|2|Warning|The drive issues a warning.|
|1|Fault|The drive issues a fault and coasts the motor.|

#### P 4.6.1.3 Disconnected Motor Response

Select the response to a disconnected motor.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2349|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|2|Warning|The drive issues a warning.|
|1|Fault|The drive issues a fault and coasts the motor.|
|3|Connection Check|Drive will coast, and monitor if the connection is re-established<br>and if so the drive will ramp towards reference. The interval can be<br>programmed separately. Useful if the disconnection is expected,<br>e.g. via door switch.|

#### P 4.6.1.4 Connection Check Retry Time

Set the time for the motor check retry. Used in combination with Motor Check as Disconnected Motor response. If the retry check fails, a Disconnected Motor event is given. When set to zero, it keeps checking for a connected motor at regular time intervals.

|**Default Value:**<br>–|**Parameter Type:**<br>Range (0 — 5)|
|---|---|

<span id="page-141"></span>

|**Parameter Number:**|2350|**Unit:**|s|
|---|---|---|---|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### Group 4.6.2 While Stopped

#### P 4.6.2.1 Motor Check Detection

Enables Motor Check while stopped. Motor Check will happen when the drive state is Drive Ready.

|**Default Value:**|false|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9597|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 4.6.2.2 Motor Check Interval

Set time interval between each Motor Check.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 60000)|
|---|---|---|---|
|**Parameter Number:**|9599|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 4.6.2.3 Motor Check Response

Response in case the motor is disconnected.

|**Default Value:**|2 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9598|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Warning|The drive issues a warning.|
|1|Fault|The drive issues a fault and coasts the motor.|
