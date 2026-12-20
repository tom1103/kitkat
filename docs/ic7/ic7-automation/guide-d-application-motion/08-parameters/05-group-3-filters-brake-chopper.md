# 8.5 Group 3 Filters & Brake Chopper

## 8.5.1 Filters Overview

This parameter group contains parameters for configuring, monitoring, and controlling the input filters and output filters.

## 8.5.2 Group 3.1 Filters & Brake Chopper Status

#### P 3.1.1 Brake Power

Shows the power dissipated in the brake resistor.

|**Default Value:**|NA|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|2933|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 3.1.2 Average Brake Power

Shows the average power dissipated in the brake resistor, calculated over 120 s.

|**Default Value:**|NA|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|2934|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 3.1.3 AHF Capacitor Connected

Shows if the advanced harmonic filter (AHF) capacitor is connected.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5410|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|False|Fixed value - False.|
|1|True|Fixed value - True.|

## 8.5.3 Group 3.2 Brake Chopper

#### P 3.2.1 Brake Chopper

Select the brake chopper operation mode. If enabled, the OVC controller is no longer active.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2935|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-146"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|1|Enabled in Run and Coast|Enables the brake chopper both while running and at coast.|
|2|Enabled in run only|Enables the brake chopper while running.|

#### P 3.2.2 Brake Chopper Voltage Reduce

Lower the activation level of the brake chopper. If set to 0, the value will be the highest one possible for the drive.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 50)|
|---|---|---|---|
|**Parameter Number:**|2938|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.5.4 Group 3.3 Brake Resistor

#### P 3.3.1 Brake Resistor Test

Enables the brake resistor test. The drive conducts a test of brake resistor presence while the drive is coasted. Starting of the drive is prohibited until the test is completed.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|430|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Enable brake chopper test run|Executes a test of the brake chopper and brake resistor to check if<br>they are operational.|

#### P 3.3.2 Brake Resistor Resistance

Set the resistance value of the brake resistor.

|**Default Value:**|5|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2936|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 3.3.3 Brake Resistor Power Limit

Set the power limit for resistor braking.

|**Default Value:**|1|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2937|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

The parameter must be configured to set the expected average power dissipated in the brake resistor over a period of 120 s. To calculate the brake resistor power limit, use the following formula.

<span id="page-147"></span>

_U_<sup>2</sup> br<sup>×</sup><sup>_t_</sup> br<sup>(</sup><sup>_s_)</sup> _P_ br, avg( _W_ )= _R_ br( _Ω_ )× _T_ br( _s_ )

The following elements are used in the formula:

- Pbr, avg is the average power dissipated in the brake resistor.

- Rbr is the resistance of the brake resistor.

- tbr is the active breaking time within 120 s. (Tbr).

- Ubr is the DC link when the brake chopper is active. The correct value depends on the selection of parameter 2.2.1 Unit Voltage Class using the following table.

**Table 87: Power rating and voltage class setting**

|**Voltage range**|**Unit voltage class 380–500 V AC (3N05)**|
|---|---|
|Low voltage range|705|
|Medium voltage range|770|
|High voltage range (low brake level)|780|
|High voltage range (high brake level)|800|

## 8.5.5 Group 3.4 Advanced Harmonic Filter

#### P 3.4.1 Advanced Harmonic Filter

Select if the Advanced Harmonic Filter is connected to the drive.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|3410|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 3.4.2 Capacitor Disconnect Output

Select the output terminal for disconnecting the capacitor.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>3412|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 3.4.3 Thermal Switch Response

Select which function is activated if the thermal input indicates too high a temperature.

|**Default Value:**<br>1 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-148"></span>

|**Parameter Number:**|3413|**Unit:**<br>–|
|---|---|---|
|**Data Type:**|UINT|**Access Type:**<br>Read/Write|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**|
|1|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|2|Derate|The drive issues a fault, continues operation, and derates to<br>protect the filter.|

The following are the selections for the parameter.

#### P 3.4.4 Thermal Switch Input

Select the digital input terminal for the thermal switch.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>3414|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 3.4.5 Power Stabilizer Gain

Set the controller gain for power stabilization. The power stabilizer dampens possible resonance with the grid. If set to -1 the value is selected automatically, if set to 0 the controller is disabled.

|**Default Value:**|-1|**Parameter Type:**|Range (-1 — 500)|
|---|---|---|---|
|**Parameter Number:**|3415|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 3.4.6 Power Stabilizer Bandwidth

Set the controller bandwidth for power stabilization.

|**Default Value:**|100|**Parameter Type:**|Range (1 — 10000)|
|---|---|---|---|
|**Parameter Number:**|3416|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.5.6 Group 3.5 Output Filter

#### P 3.5.1 Output Filter Type

Select the output filter type.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5501|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

<span id="page-149"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No output filter connected.|
|1|Sine-wave Filter|When using a sine-wave filter, the maximum output current of the<br>drive might be reduced to protect the filter and drive. Check and<br>correct the values for filter capacitance and inductance.|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 3.5.2 Filter Capacitance

Set the capacitance of the output filter.

|**Default Value:**|\*|**Parameter Type:**|Range (0.00 — 1000000.00)|
|---|---|---|---|
|**Parameter Number:**|5502|**Unit:**|μF|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Set the Cy (capacitance) value of the output filter. See the filter product label for the capacitance value. The value is the equivalent starconnected capacitance of the filter. When the filters are installed in parallel, enter the combined capacitance value of the paralleled filter. The value is the equivalent star-connected capacitance (Cy) of the filter multiplied by the number of installed paralleled filters.

#### P 3.5.3 Filter Inductance

Set the inductance of the output filter.

|**Default Value:**|\*|**Parameter Type:**|Range (0.00 — 1000.00)|
|---|---|---|---|
|**Parameter Number:**|5503|**Unit:**|mH|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

Set the inductance of the output filter. See the product label of the filter for the value of inductance. When filters are installed in parallel, enter the combined inductance value of the installed paralleled filters. The inductance value in the parameter is the inductance value of the filter divided by the number of paralleled filters.

#### P 3.5.4 Filter Series Resistance

Set the equivalent resistance for the inductance of the output filter as per filter nameplate.

|**Default Value:**|\*|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|5499|**Unit:**|Ω|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|
