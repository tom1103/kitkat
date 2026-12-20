# 8.8.2 Group 6.1 Status

## 8.8.2.1 Group 1.1 Grid Status

P 1.1.1 Grid Frequency

Shows the actual grid frequency.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9041|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.2 Line-To-Line Voltage (RMS)

Shows the average line-to-line voltage (RMS).

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9040|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.3 L1-L2 Line Voltage (RMS)

Shows the L1-L2 line voltage (RMS).

|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|
|**Parameter Number:**<br>9048|**Unit:**|V|
|**Data Type:**<br>REAL<br>1.1.4 L2-L3 Line Voltage (RMS)<br>hows the L2-L3 line voltage (RMS).|**Access Type:**|Read Only|
|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — \*)|

P 1.1.4 L2-L3 Line Voltage (RMS)

Shows the L2-L3 line voltage (RMS).

![](../../_img/p0328-22.png){width=701px}

<span id="page-329"></span>

|**Parameter Number:**|9049|**Unit:**|V|
|---|---|---|---|
|**Data Type:**<br>1.1.5 L3-L1 Line Vo|REAL<br>ltage (RMS)|**Access Type:**|Read Only|
|hows the L3-L1 line v<br>**Default Value:**|oltage (RMS).<br>NA|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**|9050|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.5 L3-L1 Line Voltage (RMS)

Shows the L3-L1 line voltage (RMS).

### P 1.1.6 Grid Voltage Imbalance

Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9047|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.7 Total Harmonic Distortion Voltage (THDv)

Shows the total harmonic distortion of the grid voltage (THDv) in %.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|9046|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 1.1.12 Grid Active Power

Shows the active power at the point of grid connection.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9064|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## 8.8.2.2 Group 2.1 Power Conversion & DC Link Status

### P 2.1.1 Unit Nominal Voltage

Shows the nominal voltage setting as a result of the setting of parameter "2.2.1.1 Unit Voltage Class".

|**Default Value:**|400|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2830|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 2.1.2 Unit Nominal Current

Shows the nominal current of the unit.

|**Default Value:**|23|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2831|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../../_img/p0329-20.png){width=720px}

<span id="page-330"></span>

### P 2.1.3 DC-link Voltage

Shows the actual DC-link voltage.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9044|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 2.1.7 DC-link Power

Shows the actual DC-link power.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5117|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 2.1.14 Actual Relative Output Current Limit

Shows the actual output current limit relative to the nominal motor current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 300)|
|---|---|---|---|
|**Parameter Number:**|2700|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 2.1.15 Heat Sink Temperature

Shows the temperature of the power unit heat sink.

|**Default Value:**|NA|**Parameter Type:**|Range (-50 — 200)|
|---|---|---|---|
|**Parameter Number:**|2950|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 2.1.16 Main Fan Speed

Shows the speed of the main cooling fan.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 32767)|
|---|---|---|---|
|**Parameter Number:**|2931|**Unit:**|rpm|
|**Data Type:**|INT|**Access Type:**|Read Only|

### P 2.1.17 Internal Fan Speed

Shows the speed of the internal cooling fan.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 32767)|
|---|---|---|---|
|**Parameter Number:**|2926|**Unit:**|rpm|
|**Data Type:**|INT|**Access Type:**|Read Only|

### P 2.1.18 Power Capacity

<span id="page-331"></span>

Shows the power capacity of the drive as a percentage. The value is derived from the number of active power units compared to the nominal power unit count of the drive.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2836|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 2.1.19 Heat Sink Temperature Output

Select the output indicating if the heat sink temperature is within the specified range.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2312|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 2.1.20 Drive DC-link Voltage Output

Select the output indicating if the DC-link voltage is within the specified range.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2311|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 2.1.21 Drive Thermal Load

Shows the estimated thermal load of the inverter.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|6547|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## 8.8.2.3 Group 3.1 Filters & Brake Chopper Status

### P 3.1.1 Brake Power

Shows the power dissipated in the brake resistor.

|**Default Value:**|NA|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|2933|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 3.1.2 Average Brake Power

Shows the average power dissipated in the brake resistor, calculated over 120 s.

|**Default Value:**<br>NA<br>**Parameter Type:**|Range (0.00 — \*)|
|---|---|

<span id="page-332"></span>

|**Parameter Number:**|2934|**Unit:**|kW|
|---|---|---|---|
|**Data Type:**<br>3.1.3 AHF Capacito<br>hows if the advanced|REAL<br>r Connected<br>harmonic filter (AHF) capacitor is connected.|**Access Type:**|Read Only|
|**Default Value:**|NA|**Parameter Type:**|Selection|
|**Parameter Number:**|5410|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

### P 3.1.3 AHF Capacitor Connected

Shows if the advanced harmonic filter (AHF) capacitor is connected.

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

## 8.8.2.4 Group 4.1 Motor Status

### P 4.1.1 Motor Current

Shows the actual motor current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9000|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.2 Relative Motor Current

Shows the actual motor current in % of the nominal motor current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|9001|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.3 U-phase RMS Current

Shows the U-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9020|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.4 V-phase RMS Current

Shows the V-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9021|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

P 4.1.5 W-phase RMS Current

<span id="page-333"></span>

Shows the W-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9022|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.6 Motor Voltage

Shows the actual motor voltage.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9005|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.7 Relative Motor Voltage

Shows the actual motor voltage in % of the nominal motor voltage.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|9006|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.11 Motor Torque

Shows the actual motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (-10000000 — 10000000)|
|---|---|---|---|
|**Parameter Number:**|9009|**Unit:**|Nm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.12 Relative Motor Torque

Shows the motor torque in % of the nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1708|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.13 Motor Shaft Power

Shows the actual power at the motor shaft.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9008|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.14 Relative Motor Shaft Power

Shows the actual motor shaft power in % of the nominal motor shaft power.

|**Default Value:**<br>NA|**Parameter Type:**|Range|(-300 — 300)|
|---|---|---|---|
|**Parameter Number:**<br>1707|**Unit:**|%||

![](../../_img/p0333-21.png){width=720px}

<span id="page-334"></span>

|**Data Type:**<br>REAL<br>4.1.15 Motor Electrical Power<br>hows the actual motor power.|**Access Type:**|Read Only|
|---|---|---|
|**Default Value:**<br>NA|**Parameter Type:**|Range (\* — \*)|
|**Parameter Number:**<br>9043|**Unit:**|kW|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|

### P 4.1.15 Motor Electrical Power

Shows the actual motor power.

### P 4.1.16 Motor Thermal Load (ETR)

Shows the estimated thermal load of the motor calculated by the ETR function.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2951|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.17 Motor Current Output

Select an output for the motor current signal. The scale of the signal is 0–100% of the nominal current.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2302|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.1.18 Motor Voltage Output

Select an output for the motor voltage signal. The scale of the signal is 0–100% of the nominal voltage.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2303|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.1.19 Absolute Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is 0–100% of the absolute value of the nominal torque.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2306|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-335"></span>

### P 4.1.20 Extended Motor Torque Output

Select an output for the motor torque signal. The scale of the signal is -200...200% of the nominal torque.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2310|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.1.21 Absolute Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is 0–100% of the absolute value of the nominal speed.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2301|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.1.22 Extended Motor Speed Output

Select an output for the motor speed signal. The scale of the signal is -200...200% of the nominal speed.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2309|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.1.23 Motor Power Output

Select an output for the motor power signal. The scale of the signal is 0–100% of the nominal power.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2305|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 4.1.24 AMA Progress

Shows the progress of the Automatic Motor Adaptation (AMA).

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|429|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-336"></span>

### P 4.1.26 Motor Temperature

Shows the actual temperature of the motor.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|1630|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.28 Rs Measured

When a Rs measurement is stored for use after drive power recycle, the value is shown here; otherwise it is zero.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|433|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 4.1.29 Back EMF Measured Coast

Shows the measured back EMF constant of PM motors. The voltage is measured right after a coast signal has been applied. The value is given as line-line RMS at 1000 RPM. To make use of this measurement, the motor must run above 15 % of the motor nominal speed when the coast signal is applied. This measurement does not work for motors that cannot spin freely after coast.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|1631|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## 8.8.2.5 Group 5.1 Application Status

### P 5.1.1 Motor Ctrl. Status Word

Shows the motor control status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1714|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 99: Motor Ctrl. Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Ready|
|1|Run|
|2|Reverse|
|3|Fault|
|4|Reserved|
|5|At reference|
|6|Zero speed|
|7|Protection mode active|

### P 5.1.2 Motor Ctrl. Ready Status Word

Shows the motor control ready status word. All status bits must be true before the drive is ready.

<span id="page-337"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1716|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 100: Motor Ctrl. Ready Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Run Enable high.|
|1|No fault active.|
|2|DC-link pre-charging done.|
|3|DC Voltage within limits.|
|4|Power manager initialized.|
|5|Brake test not running.|
|6|System software is not blocking start.|
|7|Grid voltage within limits.|
|8|Temperature within limits.|
|9|Valid motor data.|
|10|Valid control configuration.|

### P 5.1.3 Motor Regulator Status Word

Shows the current state of the motor regulator status word. The status word indicates if a limit controller is active.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1715|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 101: Motor Regulator Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Current limit control active (motoring side).|
|1|Current limit control active (generator side).|
|2|Torque limit control active (motoring side).|
|3|Torque limit control active (generator side).|
|4|Overvoltage control active.|
|5|Undervoltage control active.|
|6|Power limit control active (motoring side).|
|7|Power limit control active (generator side).|
|8|Speed limit control active.|
|9|AC-brake control active.|

### P 5.1.5 Fault Status Word 1

Shows the fault status word 1.

<span id="page-338"></span>

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6203|**Unit:**|–|
|**Data Type:**|DWORD|**Access Type:**|–|

**Table 102: Fault Status Word 1 bit descriptions**

|**Bit**|**Description**|**Event number**|
|---|---|---|
|0|Overcurrent|4384, 4373, 5170, 4368, 4369, 4375, 4377, 4380, 4097|
|1|Overvoltage|4164, 4162, 4144 4145|
|2|Undervoltage|4165, 4146|
|3|Unit temperature high|4117, 4118, 4119|
|4|Unit temperature low|4116|
|5|Control board overtemperature|4121, 4122, 4123, 4120|
|6|Input phase|4160, 4163|
|7|Output phase|4175, 4176|
|8|Ground fault|4379, 4352, 4353, 4354, 4355|
|9|Fan failure|4128, 4129, 4133, 4130|
|10|Fieldbus communication|5162, 4256, 4257, 4258, 4260, 4261, 4263, 4265,<br>4266 ,4267, 4268, 4269, 4280, 4281, 4270, 4271, 4272,<br>4273, 4282, 4274, 4275, 4276, 4277, 4283, 4278, 4279|
|11|HMI connection|5141, 5142|
|12|Feedback connection|4418|
|13|Thermistor input|5157|
|14|Auxiliary device (temperature)|4200, 4201, 4203, 4202|
|15|External temperature measurement|5132, 5133, 5134, 5135, 5136, 5137, 5158|

### P 5.1.8 Warning Status Word 1

Shows the warning status word 1.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6205|**Unit:**|–|
|**Data Type:**|DWORD|**Access Type:**|–|

**Table 103: Warning Status Word 1 bit descriptions**

|**Bit**|**Description**|**Event number**|
|---|---|---|
|0|Overcurrent|4384, 4373, 5170, 4368, 4369, 4375, 4377, 4380, 4097|
|1|Overvoltage|4164, 4162, 4144 4145|
|2|Undervoltage|4165, 4146|
|3|Unit temperature high|4117, 4118, 4119|
|4|Unit temperature low|4116|
|5|Control board overtemperature|4121, 4122, 4123, 4120|

<span id="page-339"></span>

**Table 103: Warning Status Word 1 bit descriptions -** (continued)

|**Bit**|**Description**|**Event number**|
|---|---|---|
|6|Input phase|4160, 4163|
|7|Output phase|4175, 4176|
|8|Ground fault|4379, 4352, 4353, 4354, 4355|
|9|Fan failure|4128, 4129, 4133, 4130|
|10|Fieldbus communication|5162, 4256, 4257, 4258, 4260, 4261, 4263, 4265,<br>4266 ,4267, 4268, 4269, 4280, 4281, 4270, 4271, 4272,<br>4273, 4282, 4274, 4275, 4276, 4277, 4283, 4278, 4279|
|11|HMI connection|5141, 5142|
|12|Feedback connection|4418|
|13|Thermistor input|5157|
|14|Auxiliary device (temperature)|4200, 4201, 4203, 4202|
|15|External temperature measurement|5132, 5133, 5134, 5135, 5136, 5137, 5158|

### P 5.1.13 Application Status Word

Shows the application-specific status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1608|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 104: Application Status Word bit descriptions**

|**Bit**|**Bit = False**|**Bit = True**|
|---|---|---|
|0|Local Control|Remote Control|
|1|Jogging not Active|Jogging Active|
|2|Reserved|Reserved|
|3|-|Start Interlock|
|4|STO Not Active|STO Active|
|5|No Warning|Warning Active|
|6|No Fault|Fault Active|
|7|No Homing Attained|Homing Attained|
|8|Not In Sync with Master|In Sync with Master|
|9|Position Error Present|No Position Error|
|10|No Target Reached for Position/Superimposed|Target Reached for Position/Superimposed|
|11|Reserved|Reserved|
|12|Reserved|Reserved|
|13|Normal Reference|Freeze Reference|
|14|Normal Reference|Reverse Reference|
|15|Speed Within Limits|Speed Limit Active|

<span id="page-340"></span>

### P 5.1.22 Motion Error Function Block Instance

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|1170|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

### P 5.1.23 Motion Error Information

Shows the specific error information which was raised by a function block.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1171|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No motion error||
|1|No communication||
|2|Fault active; Please reset||
|3|Timeout Op mode change||
|4|Internal error||
|5|Command rejected||
|6|Drive not started||
|7|In stopping state||
|8|In homing state||
|9|Unknown drive state||
|10|Executing non-abortable command||
|11|Parameter out of range||
|12|Local Control Active||
|13|Invalid enumeration value||
|14|Internal homing error||
|15|Home mode not allowed in stopped||
|16|Invalid Home Mode||
|17|Homing error, ending in standstill||
|18|Homing error, not in standstill||
|19|Drive is not homed||
|20|Executing continuous motion||
|21|Executing discrete motion||
|22|Executing synchronized motion||
|23|Invalid Superimposed Mode||
|24|Superimposed error||

![](../../_img/p0340-08.png){width=701px}

<span id="page-341"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|25|Touchprobe timeout||
|26|Not at zero speed||
|256|Too many buffered commands||
|512|Continuous update not applicable for||
||buffered command||

### P 5.1.34 Estimated Motor Temperature

Shows the calculated motor temperature based on the thermal model. This value is an estimate and depends on the correct configuration of the motor parameters.

|**Default Value:**|NA|**Parameter Type:**|Range (-60 — 250)|
|---|---|---|---|
|**Parameter Number:**|1014|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## 8.8.2.6 Group 5.2.3.1 Measured Temp. Protection Status

### P 5.2.3.1.1 Protection 1 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5200|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.2 Protection 2 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5201|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.3 Protection 3 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5202|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.4 Protection 4 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5203|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

P 5.2.3.1.5 Protection 5 Temp.

<span id="page-342"></span>

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5204|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.2.3.1.6 Protection 6 Temp.

Shows the temperature measured for the temperature protection.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|5205|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## 8.8.2.7 Group 5.3.1 Load Status

### P 5.3.1.1 Inertia Estimation Status

Shows the status of the inertia estimation routine. 0 = Inactive, 1 = In progress, 2 = Completed successfully, 3 = Completed unsuccessfully.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|666|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive||
|1|In progress||
|2|Completed successfully||
|3|Completed unsuccessfully||

## 8.8.2.8 Group 5.5.1 Control Places Status

### P 5.5.1.1 Active Control Place

Shows the control place that is currently controlling the drive.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|113|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|PC control|The drive is controlled by a software tool.|
|1|Local Control|The drive is controlled by a connected control panel.|
|2|Fieldbus control|The drive is controlled via a fieldbus.|

<span id="page-343"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|I/O control|The drive is controlled via I/O.|
|4|Combined control|The drive is controlled via a combination of I/O and fieldbus.|

### P 5.5.1.2 Control Panel Active Output

Select an output terminal for indicating that the drive is controlled by a connected control panel.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5178|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.1.3 Fieldbus Control Active Output

Select an output terminal for indicating that the drive is in fieldbus control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5197|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.1.4 I/O Control Active Output

Select an output terminal for indicating that the drive is in I/O control.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5177|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.5.1.5 Combined Control Active Output

Select an output terminal for indicating that the drive is in combined control.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4727|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-344"></span>

## 8.8.2.9 Group 5.8.1 Speed Control Status

### P 5.8.1.2 Motor Speed

Shows the actual motor speed.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9011|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.3 Output Frequency

Shows the output frequency.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|9015|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.8.1.4 Feedback Speed

Shows the feedback speed.

|**Default Value:**|NA|**Parameter Type:**|Range (-10000 — 10000)|
|---|---|---|---|
|**Parameter Number:**|9007|**Unit:**|rpm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.5 Feedback Electrical Angle

Shows the feedback device angle in the electrical domain. Its value is needed for manually tuning the feedback angle offset.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 360)|
|---|---|---|---|
|**Parameter Number:**|9016|**Unit:**|°|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.6 Speed Error

Shows the difference between speed reference after ramp and motor speed.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|4023|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.7 Speed Reference

Shows the speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|1718|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0344-21.png){width=701px}

<span id="page-345"></span>

### P 5.8.1.8 Speed Reference Before Ramp

Shows the value of speed reference before the ramp generator.

|**Default Value:**|NA|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|6049|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.9 Speed Reference After Ramp

Shows the value of the speed reference after the ramp generator.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6150|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.10 Final Speed Reference

Shows the value of the speed reference before feeding it to the speed controller.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6151|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.11 Control Panel Speed Reference

Shows the value of the speed reference given from the control panel.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6153|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.8.1.12 Absolute Output Frequency Output

Select an output terminal for the output frequency scaled between 0 Hz and positive speed limits in Hz.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>2300|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.8.1.13 Absolute Speed Reference Output

Select an output terminal for the absolute speed reference, scaled between 0 and positive speed limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-346"></span>

|**Parameter Number:**|2304|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.8.1.14 Output Frequency Output

Select an output terminal for the output frequency scaled between minimum speed limit and positive speed limits in Hz.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2308|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.8.1.16 Load Drooping Speed

Shows the load drooping speed.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 2000)|
|---|---|---|---|
|**Parameter Number:**|674|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.8.1.17 Logic Speed Reference

Shows Logic speed reference.

|**Default Value:**|NA|**Parameter Type:**|Range (-1000 — 1000)|
|---|---|---|---|
|**Parameter Number:**|21110|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.8.2.10 Group 5.9.1 Torque Control Status

### P 5.9.1.1 Motor Torque

Shows the actual motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (-10000000 — 10000000)|
|---|---|---|---|
|**Parameter Number:**|9009|**Unit:**|Nm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../../_img/p0346-19.png){width=701px}

<span id="page-347"></span>

### P 5.9.1.2 Relative Motor Torque

Shows the motor torque in % of the nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1708|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.9.1.3 Torque Limit Motoring

Shows the torque limit in motoring mode in % of nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1812|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.1.4 Torque Limit Regenerative

Shows the regenerative torque limit in % of nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1813|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.1.5 Control Panel Torque Reference

Shows the local torque reference set in the control panel.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|6155|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.1.6 Torque Reference

Shows the value of the current torque reference in the reference chain in % of nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|6152|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.1.7 Torque Reference Final

Shows the value of the final torque reference given to the motor controller in % of nominal motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|6154|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.9.1.8 Logic Torque Reference

Shows Logic torque reference.

|**Default Value:**<br>NA<br>**Parameter Type:**|Range (-300 — 300)|
|---|---|

<span id="page-348"></span>

|**Parameter Number:**|21111|**Unit:**|%|
|---|---|---|---|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.8.2.11 Group 5.12.1 Mechanical Brake Control Status

### P 5.12.1.1 Mechanical Brake Status Word

Shows the mechanical brake status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|3016|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 105: Status Word Description**

|**Bit Num-**|**Bit Name**|**Description**|
|---|---|---|
|**ber**|||
|0|Enabled|Mechanical brake is enabled by a parameter.|
|1|Start|A start signal is provided to mechanical brake control.|
|2|Brake open feedback signal|Brake feedback is enabled and brake open is active.|
|3|Brake close feedback|Brake feedback is enabled and brake closed is active.|
|4–8|N/A||
|9|Brake slip error|A higher slip than the defined limit has been detected in the mechanical brake.|
|10|Brake feedback state error|Brake feedback is in the wrong state.|
|11|Priming|The required release torque could not be generated.|
|12|Brake release timeout|Feedback is enabled but brake open feedback was not provided during brake<br>release time.|
|13|Brake close timeout|Feedback is enabled but brake close feedback was not provided during brake<br>close time.|
|14|BrakeCtrl active|Brake control is either in progress of opening or closing brake.|
|15|Brake open|Brake control has activated digital output.|

### P 5.12.1.2 Mechanical Brake State

Shows the state of the mechanical brake controller.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 32767)|
|---|---|---|---|
|**Parameter Number:**|3017|**Unit:**|–|
|**Data Type:**|INT|**Access Type:**|Read Only|

### P 5.12.1.3 Brake Release Time Detected

Shows the time from brake release until load change is detected, where motor takes over the load from mechanical brake.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|3041|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read Only|

<span id="page-349"></span>

## 8.8.2.12 Group 6.1.1 Maintenance & Service

### P 6.1.1.1 Last Fault Number

Shows the number of the most recent active fault.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|1610|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 6.1.1.2 Last Warning Number

Shows the number of the most recent active warning.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|1609|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 6.1.1.3 Control Unit Temperature

Shows the temperature of the control unit.

|**Default Value:**|NA|**Parameter Type:**|Range (-50 — 200)|
|---|---|---|---|
|**Parameter Number:**|2952|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|
