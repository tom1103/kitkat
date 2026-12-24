# 8.6.3 Group 4.2 Motor Data

## 8.6.3.1 Group 4.2.1 General Settings

### P 4.2.1.1 Motor Type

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

NOTE: If the motor type is a PM-assisted synchronous reluctance motor, select [1] Permanent Magnet Motor.

### P 4.2.1.2 Number of Pole Pairs

Set the number of pole pairs. For example, a 4-pole motor is set as 2 pole pairs.

|**Default Value:**|2|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|406|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The synchronous speed of a motor can be calculated when the supply frequency and number of pole pairs are known. The formula to calculate the synchronous speed of the motor (ns) with supply frequency (f) and number of pole pairs (p) is as follows:

ns=<sup>60×</sup><sup>_f_</sup> [RPM] _p_

<span id="page-155"></span>

![](../../_img/p0155-01.png){width=682px}

**Figure 112: Two Inductors in 1 Phase Connected in Series to A) 2 Poles B) 4 Poles**

While the frequency is determined by the grid or the drive, the number of poles is determined by the way the stator inductors are connected. Pole pairs (p) or pole number and synchronous motor speed lists the number of poles corresponding to synchronous speed (n0) at 50 Hz and 60 Hz supply.

**Table 88: Number of Pole Pairs (p) and Nominal Speed (~nn) for Motors @ 50 Hz and 60 Hz**

|**Number of pole pairs (p)**|**~nn @ 50 Hz**|**~nn @ 60 Hz**|
|---|---|---|
|1|2700–2880|3250–3460|
|2|1350–1450|1625–1730|
|3|700–960|840–1153|

**Table 89: Pole Pairs (p) or Pole Number and Synchronous Motor Speed**

|**Number of pole pairs (p)**|**1**|**2**|**3**|**4**|**6**|
|---|---|---|---|---|---|
|Number of poles|2|4|6|8|12|
|50 Hz supply|3000|1500|1000|750|500|
|60 Hz supply|3600|1800|1200|900|600|

The dependency of the motor’s synchronous speed ns in RPM of the frequency f of the power supply in Hz (parameter 1.1.1 Grid Frequency) and the number of pole pairs in parameter 4.2.1.2 Number of Pole Pairs is provided by the earlier formula.

For example, for a motor with 2 pole pairs (4 poles) and a frequency of the power supply of 50 Hz, the synchronous speed of the motor is:

ns=<sup>60×</sup><sup>_f_</sup> [RPM] = 1500 RPM _p_

### P 4.2.1.3 AMA Mode

Select the Automatic Motor Adaptation (AMA) mode. If motor type was set to induction motor, the results of the measurement can be seen under the menu Induction Motor. If motor type was set to either permanent magnet motor or synchronous reluctance motor, the result can be seen under the menu Synchronous Motor.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|420|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

<span id="page-156"></span>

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

- The Motor Data mode (selection 3) cannot be run with a sine-wave filter connected. The Reduced Motor Data (Rs) mode (selection 4) can be run with a sine-filter connected.

- Uncoupling the load from the motor is not needed.

- The duration of the AMA depends on the power rating of the motor.

- Changing the product label data in parameter group 4.2.2 Motor Nameplate Data also modifies the data in the parameter group 4.2.3 Induction Motor or 4.2.4 Permanent Magnet Motor.

NOTE: The parameter automatically switches back to Off after the AMA has been performed.

### P 4.2.1.4 Rs Measurement at start

Determine when a Rs measurement is performed.

|**Default Value:**|0 (Off)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|432|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|Select this setting to disable Rs measurement. To reset the<br>triggering, this setting must be selected in between the other<br>methods.|
|1|First start after power on|Select performing a Rs measurement at the first start after the<br>drive is powered on.|
|2|Every start|A Rs measurement is performed before every start.|
|3|First start with store|Enable performing a Rs measurement at the first start. The<br>measurement is stored.|

Use Rs measurement at start to measure the resistance of the stator (Rs) before motor start, for induction and permanent magnet motors running FVC+. For induction motors, the rotor resistance (Rr) is also provided.

<span id="page-157"></span>

Accurate motor parameters are important for optimum motor performance, and measuring resistances before starting the motor can help compensate for variation caused by changes in motor operating temperature.

It is important that the shaft is not rotating when the measurement is made. If it cannot be guaranteed, use DC hold to stop the shaft before start.

### P 4.2.1.5 Motor Cable Length

Set the motor cable length.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|425|**Unit:**|m|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

In some products, depending on the EMC configuration, this parameter may adjust the allowable switching frequency automatically to achieve optimum performance of the drive system.

Depending on whether metric or imperial units are in use, give the value for the parameter in either meters (m) or feet (ft). The value range is different with the different units.

### P 4.2.1.6 Output Phase Sequence

Set the output phase sequence. This function virtually swaps the output phases, which can be used to change the direction of motor rotation without having to physically rewire motor cables.

|**Default Value:**|0 (UVW)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|431|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|UVW|Select the normal phase sequence.|
|1|WVU|Select the reverse phase sequence.|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## 8.6.3.2 Group 4.2.2 Motor Nameplate Data

These parameters allow the setting of motor nameplate data.

Often, permanent magnet motors have torque but not power given on the motor nameplate. For those motors, set the speed and torque product label settings, then the system calculates the power value. The system also calculates the torque value for asynchronous motors, when the power and speed values are set.

When a higher priority parameter is set, the value of the lower priority parameter is calculated by the system. The parameters have the following priority order:

1. Nominal Power

2. Nominal Speed

3. Nominal Torque

To calculate the nominal torque of the motor, first set nominal power and then nominal speed.

To calculate nominal power of the motor, first set nominal speed and then nominal torque.

<span id="page-158"></span>

### P 4.2.2.1 Nominal Power

Set the nominal motor shaft power.

|**Default Value:**|5.50|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|405|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.2.2 Nominal Current

Set the nominal motor current.

|**Default Value:**|11.5|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|400|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.2.3 Nominal Speed

Set the nominal motor shaft speed.

|**Default Value:**|1450|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|402|**Unit:**|rpm|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.2.4 Nominal Frequency

Set the nominal motor frequency.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|403|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.2.5 Nominal Voltage

Set the nominal motor voltage.

|**Default Value:**|400|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|401|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.2.6 Nominal Torque

Set the nominal torque from the nameplate of the motor.

|**Default Value:**|52521.13|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9951|**Unit:**|NomTorqueSI|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

## 8.6.3.3 Group 4.2.3 Induction Motor

### P 4.2.3.1 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

<span id="page-159"></span>

|**Default Value:**|1.21|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|408|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.3.2 Rotor Resistance Rr

Set the motor rotor resistance. Overwritten by AMA.

|**Default Value:**|0.79|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|409|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Use any of the following methods for setting Rr:

- Run an AMA on a cold motor. The drive measures the value from the motor. All compensations are reset to 100%.

- Enter the Rr value manually. Obtain the value from the motor supplier.

- Use the Rr default setting. The drive establishes the setting based on the motor nameplate data.

### P 4.2.3.3 Iron Loss Resistance Rfe

Set the motor iron-loss equivalent resistance.

|**Default Value:**|874|**Parameter Type:**|Range (0 — 11000000000)|
|---|---|---|---|
|**Parameter Number:**|413|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

The RFe value cannot be found by performing an AMA. The RFe value is especially important in torque control applications. If RFe is unknown, make sure to keep the default setting of the parameter.

### P 4.2.3.4 Stator Leakage Reactance Xls

Set the motor stator leakage reactance. Overwritten by AMA.

|**Default Value:**|0.03|**Parameter Type:**|Range (0.00 — 62.83)|
|---|---|---|---|
|**Parameter Number:**|440|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Use any of the following methods for setting Xls:

- Run an AMA on a cold motor. The drive measures the value from the motor.

- Enter the Xls value manually. Obtain the value from the motor supplier.

- Use the Xls default setting. The drive establishes the setting based on the motor nameplate data.

### P 4.2.3.5 Rotor Leakage Reactance Xlr

Set the motor rotor leakage reactance. Overwritten by AMA.

|**Default Value:**|0.03|**Parameter Type:**|Range (0.00 — 62.83)|
|---|---|---|---|
|**Parameter Number:**|441|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Use any of the following methods to set Xlr:

- Run an AMA on a cold motor. The drive measures the value from the motor.

<span id="page-160"></span>

- Enter the Xlr value manually. Obtain the value from the motor supplier.

- Use the Xlr default setting. The drive establishes the setting based on the motor nameplate data.

### P 4.2.3.6 Magnetizing Reactance Xm

Set the motor magnetizing reactance. Overwritten by AMA.

|**Default Value:**|0.94|**Parameter Type:**|Range (0.00 — 62.83)|
|---|---|---|---|
|**Parameter Number:**|442|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

## 8.6.3.4 Group 4.2.4 Synchronous Motor

### P 4.2.4.1 Back EMF

Set the stator nominal induced voltage (back-EMF voltage) when running at 1000 RPM (line-to-line RMS). Overwritten by AMA.

|**Default Value:**|190|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|415|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.4.2 Stator Resistance Rs

Set the motor stator resistance. Overwritten by AMA.

|**Default Value:**|1.21|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|408|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.4.3 d-axis Inductance Ld

Set the motor non-saturated d-axis inductance. Overwritten by AMA.

|**Default Value:**|23.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|417|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.4.4 d-axis Inductance Ld-Sat

Set the motor saturated d-axis inductance. Overwritten by AMA.

|**Default Value:**|23.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|418|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.4.5 Ld Saturation Point

Set the point (in % of nominal motor current) at which the Ld inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 300)|
|---|---|---|---|
|**Parameter Number:**|426|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

![](../../_img/p0160-22.png){width=701px}

<span id="page-161"></span>

### P 4.2.4.6 q-axis Inductance Lq

Set the motor non-saturated q-axis inductance. Overwritten by AMA.

|**Default Value:**|85.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|427|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.4.7 q-axis Inductance Lq-Sat

Set the motor saturated q-axis inductance. Overwritten by AMA.

|**Default Value:**|85.00|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|422|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 4.2.4.8 Lq Saturation Point

Set the point (in % of nominal motor current) at which the Lq inductance saturates (average of non-saturated and saturated). Overwritten by AMA.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 300)|
|---|---|---|---|
|**Parameter Number:**|424|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|
