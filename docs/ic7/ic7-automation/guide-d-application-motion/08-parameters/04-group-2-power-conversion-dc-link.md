# 8.4 Group 2 Power Conversion & DC Link

## 8.4.1 Power Conversion & DC-Link Overview

This parameter group contains parameters for configuring, monitoring, and controlling the power conversion of the drive. The group lets the user configure protection settings of the power unit and settings for the rectifier, DC link, and inverter.

## 8.4.2 Group 2.1 Power Conversion & DC Link Status

#### P 2.1.1 Unit Nominal Voltage

Shows the nominal voltage setting as a result of the setting of parameter "2.2.1.1 Unit Voltage Class".

|**Default Value:**|400|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2830|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.2 Unit Nominal Current

Shows the nominal current of the unit.

|**Default Value:**|23|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|2831|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.3 DC-link Voltage

Shows the actual DC-link voltage.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9044|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.7 DC-link Power

Shows the actual DC-link power.

|**Default Value:**<br>NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>5117|**Unit:**|kW|

![](../_img/p0128-22.png){width=701px}

<span id="page-129"></span>

|**Data Type:**<br>2.1.14 Actual Relat<br>hows the actual outp|REAL<br>ive Output Current Limit<br>ut current limit relative to the nomina|**Access Type:**<br>l motor current.|Read Only|
|---|---|---|---|
|**Default Value:**|NA|**Parameter Type:**|Range (0 — 300)|
|**Parameter Number:**|2700|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.14 Actual Relative Output Current Limit

Shows the actual output current limit relative to the nominal motor current.

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.1.15 Heat Sink Temperature

Shows the temperature of the power unit heat sink.

|**Default Value:**|NA|**Parameter Type:**|Range (-50 — 200)|
|---|---|---|---|
|**Parameter Number:**|2950|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.16 Main Fan Speed

Shows the speed of the main cooling fan.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 32767)|
|---|---|---|---|
|**Parameter Number:**|2931|**Unit:**|rpm|
|**Data Type:**|INT|**Access Type:**|Read Only|

#### P 2.1.17 Internal Fan Speed

Shows the speed of the internal cooling fan.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 32767)|
|---|---|---|---|
|**Parameter Number:**|2926|**Unit:**|rpm|
|**Data Type:**|INT|**Access Type:**|Read Only|

#### P 2.1.18 Power Capacity

Shows the power capacity of the drive as a percentage. The value is derived from the number of active power units compared to the nominal power unit count of the drive.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2836|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.19 Heat Sink Temperature Output

Select the output indicating if the heat sink temperature is within the specified range.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-130"></span>

|**Parameter Number:**|2312|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.1.20 Drive DC-link Voltage Output

Select the output indicating if the DC-link voltage is within the specified range.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2311|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.1.21 Drive Thermal Load

Shows the estimated thermal load of the inverter.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|6547|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## 8.4.3 Group 2.2 Power Unit Settings

### 8.4.3.1 Group 2.2.1 General Settings

#### P 2.2.1.1 Unit Voltage Class

Select the unit voltage class to optimize the performance of the drive.

|**Default Value:**|\*|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2832|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Low-voltage range|Class 1 - Low-voltage range.|
|2|Mid-voltage range|Class 2 - Mid-voltage range.|
|3|High-voltage range|Class 3 - High-voltage range.|

<span id="page-131"></span>

This parameter specifies a focused voltage range within the input voltage rating of the power unit, for optimized drive control. Each power unit is rated for a wide input voltage range within which the drive can operate. This parameter is used to specify a narrower range within the wide range of input voltage, to determine optimized values for the nominal voltage and current of the power unit. The following table describes the selections available for the parameter.

|**Selection Name**|**Selection Description**|
|---|---|
|Low Voltage Range|Unit nominal voltage and current are configured according to the lowest voltage of the power unit's<br>voltage range. For example:<br>In 380–500 V (3N05) rated units, the range is 380–440 V AC.|
|Medium Voltage Range|Unit nominal voltage and current are configured according to the medium voltage level of the<br>power unit's voltage range. For example:<br>In 380–500 V (3N05) rated units, the range is 441–480 V AC.|
|High Voltage Range|Unit nominal voltage and current are configured according to the highest voltage level of the power<br>unit's voltage range. For example:<br>In 380–500 V (3N05) rated units, the range is 481–500 V AC.|

#### P 2.2.1.2 Overload Mode

Select the overload mode.

|**Default Value:**|\*|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2833|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Automatic|Combination of high and low overload. Drive will start at high<br>overload, but switches to low overload for a period at too high<br>load.|
|1|Low overload (LO)|Low overload (LO) operation. Provides overload current up to<br>110%.|
|2|High overload (HO1)|High overload (HO1) operation. Provides higher overload current<br>up to 160% for acceleration.|
|3|High overload increased duty (HO2)|High overload with increaseed duty (HO2) operation. Provides<br>higher overload current with shorter cycle times.|

When configuring a drive, it is important to know the load characteristic and load cycle of the application, so that it is possible to get the most out of the drive. The available output current depends on the application load profile. In addition, derating of the output current may be needed, for example, if operational temperature is increased, or the drive is installed in an altitude above 1000 m (3300 ft).

iC7-Automation drives support 4 different overload modes:

- Low overload (LO): 110% load for a minimum of 1 minute every 10 minutes.

- High overload (HO1): Up to 160% load for 1 minute every 10 minutes, with a breakaway torque of up to 200%.

- High overload with increased duty (HO2): In drive parameters, this mode is called High overload (HO2). Up to 160% load for 1 minute every 5 minutes and with a breakaway torque of up to 200% in the start of the process.

<span id="page-132"></span>

l Automatic: In this mode, the drive automatically switches between LO and HO1 depending on the load conditions.

![](../_img/p0132-02.png){width=628px}

**Figure 111: Overload Modes**

**Table 79: Selection Descriptions**

|**Selection Name**|**Selection Description**|
|---|---|
|Automatic Mode|Automatically switches between the modes Low Overload (LO) and High Overload (HO1).|
|Low Overload Mode (LO)|For applications running at a non-varying or slowly varying load, where a limited overload capability<br>is required. This mode is typically used in applications with a variable torque load. The low overload<br>profile allows the drive to run at 110% load for a minimum of 1 minute every 10 minutes. Typical ap-<br>plications where the low overload profile is used are:<br>l<br>Fans<br>l<br>Centrifugal pumps<br>l<br>Blowers and aerators<br>l<br>Screw compressors|
|High Overload Mode (HO1)|For applications which require higher short-term overload and constant torque operations. Typical<br>applications work with continuous motion. With high overload mode HO1, the drive can run with a<br>load of up to 160% for 1 minute every 10 minutes, with a breakaway torque of up to 200%, depend-<br>ing on size. Typical applications where high overload HO1 is used are:<br>l<br>Conveyors<br>l<br>Centrifuges<br>l<br>Decanters<br>l<br>Piston compressors<br>l<br>Piston pumps<br>l<br>Mixers<br>l<br>Stirrers<br>l<br>Escalators<br>l<br>Extruders (continuous running)|
|High Overload Mode (HO2)|Used when the application has intermittent or continuous periodic duty. The resulting cyclic load re-<br>quires more considerations on the use of the drive to ensure necessary performance and lifetime. In-<br>creased short-term starting torque is often also required. To benefit from the increased dynamic per-<br>formance and not compromising lifetime, the output current is downrated by one motor size com-<br>pared to HO1. With the high overload profile with increased duty, the drive can run with up to 160%<br>load for 1 minute every 5 minutes, with a breakaway torque of up to 200%, depending on the cur-<br>rent rating. Typical applications where the high overload profile with increased duty is used are:<br>l<br>Extruders<br>l<br>Continuously accelerating conveyors<br>l<br>Lifts and hoists<br>l<br>Cranes<br>l<br>Positioning applications<br>l<br>Dosing pumps|

<span id="page-133"></span>

#### P 2.2.1.3 Relative Output Current Limit

Set the output current limit relative to the motor nominal current from the nameplate.

|**Default Value:**|150|**Parameter Type:**|Range (0 — 999)|
|---|---|---|---|
|**Parameter Number:**|1325|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.2.1.5 Supply Mode

Select the supply mode.

|**Default Value:**|0 (AC)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1328|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|AC|Drive is supplied from AC grid.|
|1|DC|Drive is supplied from DC terminals.|

#### P 2.2.1.6 Power Unit Enable Mask

Select which of the commissioned power units are enabled. The value is given bitwise per each unit. Bit 0 corresponds to the first port in the star coupler board, bit 15 to the 16th port, and so on.

|**Default Value:**|65535|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2835|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Conditional Write|

#### P 2.2.1.7 HF DC-link Filter Mode

Select the mode of the high-frequency filter in the DC link.

|**Default Value:**|\*|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2944|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Filter inactive|The filter is inactive.|
|1|Filter active|The filter is active.|
|2|Filter matches grid type selection|The filter is set according to the selected grid type.|

#### P 2.2.1.8 Relative Power Limit Motor

<span id="page-134"></span>

Set the power limit in motor mode in % of nominal motor power.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1814|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.2.1.9 Relative Power Limit Generator

Set the power limit in generator mode in % of nominal motor power.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1815|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.2.1.12 Output Current Limit Scale Input

Select the input for scaling the output current limit between 0% and 100% of the defined current limit. Off equals 100%.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1322|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.2.1.13 Output Current Limit Response

Select the response for running at the current limit after the time delay set.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2359|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|10|Fault|The drive issues a fault and coasts the motor.|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 2.2.1.14 Output Current Limit Delay

Set the delay before the selected response is triggered after the drive has reached the current limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|---|
|**Parameter Number:**|2360|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../_img/p0134-19.png){width=701px}

<span id="page-135"></span>

#### P 2.2.1.15 Power Limit Motor Response

Select the response for running at the power limit after the time delay set.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2366|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 2.2.1.16 Power Limit Motor Delay

Set the delay before the selected response is triggered after the drive has reached the power limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|---|
|**Parameter Number:**|2364|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.2.1.17 Power Limit Generator Response

Select the response for running at the power limit after the time delay set.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2367|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 2.2.1.18 Power Limit Generator Delay

Set the delay before the selected response is triggered after the drive has reached the power limit.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|---|
|**Parameter Number:**|2365|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-136"></span>

### 8.4.3.2 Group 2.2.2 Cooling Fan Control

#### P 2.2.2.1 Main Fan Minimum Speed

Set the minimum speed of the main cooling fan.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2932|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.2.2.2 Internal Fan Minimum Speed

Set the minimum speed of the internal cooling fan.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2928|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.2.2.3 Main Fan Fail Response

Select the drive response to a main fan fail.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2939|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 2.2.2.4 Internal Fan Fail Response

Select the drive response to an internal fan fail.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2940|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 2.2.2.5 Main Fan Operating Mode

Select the main fan operating mode.

|**Default Value:**|0 (Standard Operation)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2949|**Unit:**|–|

![](../_img/p0136-21.png){width=701px}

<span id="page-137"></span>

|**Data Type:**<br>UINT<br>The following are the selections for the parameter.|**Access Type:**|Read/Write|
|---|---|---|
|**Selection Number**<br>**Selection Name**|**Selection Description**||
|0<br>Standard Operation|||
|1<br>Reduced Acoustics|||
|2<br>Cooler Operation|||
|8.4.4 Group 2.3 Protection|||
|8.4.4.1 Group 2.3.1 Settings|||
|P 2.3.1.1 Retry after Fault|||
|Enables retry functionality (ride-through) after fault.|||

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2927|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

This parameter enables the retry functionality (fault ride-through) after 1 of the common power conversion protections has activated. The number of retries or the retrying window depends on the power unit type and rating. The protections that can utilize retry are:

- Output current ground leakage fault

- Output overcurrent faults

- DC-link overvoltage and undervoltage faults

- Brake resistor or switching element short circuit faults

#### P 2.3.1.2 Smart Derate Mode

Select the level of derating if the nominal operational limits of the drive have been exceeded.

|**Default Value:**|0 (Maximum derating)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2345|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Maximum derating|Drive derates as much as possible.|
|1|Minimum derating|Drive derates as little as possible.|

<span id="page-138"></span>

This parameter selects a level for the derating of the switching frequency whenever it is needed. The drive features multiple protection functions that can derate the switching frequency of the drive, to avoid operating conditions that are harmful for the drive. This parameter can be used to influence the degree of derating. Following are the descriptions of the selections for this parameter:

|**Selection Name**|**Selection Description**|
|---|---|
|Maximum Derating Mode|When switching frequency derating is applied, the drive reduces the switching frequency to the<br>maximum. This depends on the application scenario.|
|Minimum Derating Mode|When switching frequency derating is applied, the drive reduces the switching frequency to the min-<br>imum. This depends on the application scenario.|

#### P 2.3.1.3 DC-link Voltage Ripple Response

Select the mode of excessive DC-link voltage ripple protection.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2929|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the protection.|
|1|Fault|The drive issues a fault if excessive DC-link voltage ripple is<br>detected.|

This parameter selects a response for excessive DC-link voltage ripple protection. Excessive voltage ripples are detected when the peakto-peak amplitude of the DC voltage exceeds the internal limit of the drive for a long period. Both the limit and time depend on the power unit type and rating. Following are the selection descriptions for the parameter:

**Table 81: Selection Descriptions**

|**Selection Name**|**Selection Description**|
|---|---|
|Disabled|No action is undertaken when excessive rippling is detected.|
|Trip|After detecting excessive ripples for a long period, the drive issues a fault and performs stop modula-|
||tion.|

#### P 2.3.1.4 DC-link Imbalance Response

Select a response to an imbalance across the DC-link capacitors' voltage.

|**Default Value:**|10 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2346|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning|The drive issues a warning.|
|10|Fault|The drive issues a fault and coasts the motor.|

![](../_img/p0138-17.png){width=701px}

<span id="page-139"></span>

#### P 2.3.1.5 Rectifier Thermal Overload Response

Select the mode of rectifier thermal overload protection.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2340|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Fault|The drive issues a fault and stops.|
|2|Automatically derate|The drive continues operation with derated performance.|

This parameter selects a response to the reaction of the drive for rectifier thermal overload protection. Rectifier thermal overload is detected when the drive operates for a long period at a specified rectifier current level. Specific current levels and trip times depend on the power unit type and rating. Following are the descriptions for the selections available for the parameter:

**Table 82: Selection Descriptions**

|**Selection Name**|**Selection Description**|
|---|---|
|Trip|The drive issues a fault and stops modulation.|
|Automatically derate|The drive derates the rectifier current (DC-link current) to mitigate the cause of rectifier thermal over-|
||load. When the drive exits from the overload operation window, derating is stopped.|

#### P 2.3.1.6 Inverter Thermal Overload Response

Select the mode of inverter thermal overload protection.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2341|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Fault|The drive issues a fault and stops.|
|2|Automatically derate|The drive continues operation with derated performance.|

This parameter selects a response to the reaction of the drive for Inverter Thermal Overload protection. Inverter thermal overload is detected when the drive operates for a long period at a specified output current level. Specific current levels and trip times depend on the power unit type and rating. Following are the descriptions for the selections available for the parameter:

**Table 83: Selection Descriptions**

|**Selection Name**|**Selection Description**|
|---|---|
|Trip|The drive issues a fault and stops modulation.|
|Automatically derate|The drive derates the rectifier current (DC-link current) to mitigate the cause of rectifier thermal over-|
||load. When the drive exits from the overload operation window, derating is stopped.|

#### P 2.3.1.7 Ground Fault 0 Response

<span id="page-140"></span>

Select a response if a high-impedance ground fault occurs.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2347|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|

#### P 2.3.1.8 Constant Loss Controller

Enables the constant-loss controller. The function maintains a constant temperature in the drive at low-load conditions.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2355|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### 8.4.4.2 Group 2.3.2 Overvoltage Protection

#### P 2.3.2.1 Overvoltage Control

Enables the DC-link overvoltage controller. It is recommended to disable the overvoltage controller if brake is enabled, or the unit is supplied with a regulated DC.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1802|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

<span id="page-141"></span>

|**Selection name**|**Selection description**|
|---|---|
|Disable|l<br>The overvoltage controller does not affect motor speed in any manner.|
||l<br>DC-link voltage is controlled with a brake chopper.|
||NOTE:A DC-link overvoltage fault is usually triggered when the DC-link voltage exceeds acceptable<br>levels.|
|Enable|When the DC-link voltage level exceeds the overvoltage level, motor speed or deceleration is limited<br>by the controller.|

#### P 2.3.2.2 Overvoltage Control Kp

Set the scaling of the overvoltage control proportional gain.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1803|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.3.2.3 Overvoltage Control Ti

Set the scaling of the overvoltage control integral time.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1804|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.3.2.4 Overvoltage Control Td

Set the scaling of the overvoltage control derivation time.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1805|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.3.2.5 Overvoltage Control Upper Limit

Set the upper limit for the overvoltage control. However, the voltage can be limited further due to internal derating.

|**Default Value:**|796.5|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1816|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### 8.4.4.3 Group 2.3.3 Power Loss

#### P 2.3.3.3 Power Loss Response

Select the response to an insufficient supply voltage.

|**Default Value:**|1 (Undervoltage control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1818|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

![](../_img/p0141-19.png){width=720px}

<span id="page-142"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|The function is disabled.|
|1|Undervoltage control|Drive utilizes the kinetic energy in the system to maintain|
|||operation as long as possible.|
|2|Controlled ramp down|Drive utilizes the kinetic energy in the system to perform a|
|||controlled ramp down.|
|3|Coast|Drive coasts the motor.|

This parameter sets the reaction of the drive when the drive has insufficient supply voltage (DC-link voltage). Insufficient voltage is detected when the actual voltage falls below the undervoltage limit.

**Table 85: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|None|During a power loss scenario, the drive takes no action. The undervoltage controlled is disabled.|
|Undervoltage control|l<br>When the voltage falls below the undervoltage level, the undervoltage controller is activated.<br>l<br>The controller decelerates the motor speed to regenerate energy to DC-link.<br>l<br>Use this selection for system module drives.|
|Controlled Ramp Down|When the voltage falls below the undervoltage level, the drive stops by ramping the motor speed to<br>zero before stopping modulation.|
|Coast|When the voltage falls below the undervoltage level, the drive immediately stops modulating.|

#### P 2.3.3.4 Power Recovery Response

Select the action to take when supply voltage returns after a power loss.

|**Default Value:**|0 (Ramp to reference)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1819|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Ramp to reference|Drive ramps to reference.|
|1|Ramp fast to reference|Drive ramps as fast as possible to reference.|
|2|Ramp to zero|Drive ramps down and coasts.|
|3|Flystart and ramp to reference|Drive executes a flystart and ramps to reference. This setting is<br>only active if Power Loss Response is set to coast.|

Sets the reaction of the drive when the supply voltage (DC-link voltage) returns after a power loss event. The reaction occurs when the actual voltage returns and exceeds the undervoltage limit.

<span id="page-143"></span>

|**Selection name**|**Selection description**|
|---|---|
|Ramp to Reference|This is the recommended selection for a system drive. The drive ramps from the actual speed to the<br>reference.|
|Ramp Fast to Reference|The drive bypasses ramping and operates directly with the reference.|
||NOTE:This selection is only available with the flux motor control principle.|

#### P 2.3.3.5 Undervoltage Control Kp

Set the scaling of the undervoltage control proportional gain.

|**Default Value:**|100|**Parameter Type:**|Range (0.001 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1806|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.3.3.6 Undervoltage Control Ti

Set the scaling of the undervoltage control integral time.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1807|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.3.3.7 Undervoltage Control Td

Set the scaling of the undervoltage control derivation time.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1808|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.3.3.8 Undervoltage Control Activation Level

Set the level at which undervoltage control is activated.

|**Default Value:**|100|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1817|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.3.3.12 Deceleration Time Power Loss

Set the deceleration time from nominal speed to 0 when in power-loss mode.

|**Default Value:**|0.5|**Parameter Type:**|Range (0.02 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1139|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-144"></span>

## 8.4.5 Group 2.4 Modulation

#### P 2.4.1 Max. Switching Frequency

Set the maximum switching frequency.

|**Default Value:**|16.00|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2924|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.4.2 Min. Switching Frequency

Set the minimum switching frequency.

|**Default Value:**|1.00|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2925|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.4.3 Switching Frequency

Set the switching frequency.

|**Default Value:**|1.00|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2920|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 2.4.4 Control Frequency Request

Set the requested control frequency. A constant control frequency is enabled by setting this value. If set to 0.0, constant control frequency is disabled.

|**Default Value:**|4.00|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|2921|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

#### P 2.4.6 Overmodulation

Enables the modulation index to exceed 1.0.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5094|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

<span id="page-145"></span>
