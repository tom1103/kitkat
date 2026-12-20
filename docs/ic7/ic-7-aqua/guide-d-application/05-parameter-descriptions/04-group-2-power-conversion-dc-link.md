# Group 2 Power Conversion & DC Link

## Power Conversion & DC-Link Overview

This parameter group contains parameters for configuring, monitoring, and controlling the power conversion of the drive. Use this group to configure protection settings of the power unit and settings for the rectifier, DC link, and inverter.

## Group 2.1 Power Conversion & DC Link Status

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

|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|
|**Parameter Number:**<br>9044|**Unit:**|V|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|
|P 2.1.7 DC-link Power|||

Shows the actual DC-link power.

|**Default Value:**<br>NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>5117|**Unit:**|kW|

![](../_img/p0099-21.png){width=720px}

<span id="page-100"></span>

|**Data Type:**<br>REAL<br>2.1.10 U-phase RMS Current<br>hows the U-phase RMS current.|**Access Type:**|Read Only|
|---|---|---|
|**Default Value:**<br>NA|**Parameter Type:**|Range (0 — \*)|
|**Parameter Number:**<br>9020|**Unit:**|A|
|**Data Type:**<br>REAL|**Access Type:**|Read Only|

#### P 2.1.10 U-phase RMS Current

Shows the U-phase RMS current.

#### P 2.1.11 V-phase RMS Current

Shows the V-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9021|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.12 W-phase RMS Current

Shows the W-phase RMS current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — \*)|
|---|---|---|---|
|**Parameter Number:**|9022|**Unit:**|A|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 2.1.14 Actual Relative Output Current Limit

Shows the actual output current limit relative to the nominal motor current.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 300)|
|---|---|---|---|
|**Parameter Number:**|2700|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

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

<span id="page-101"></span>

### P 2.1.17 Internal Fan Speed

Shows the speed of the internal cooling fan.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 32767)|
|---|---|---|---|
|**Parameter Number:**|2926|**Unit:**|rpm|
|**Data Type:**|INT|**Access Type:**|Read Only|

### P 2.1.19 Heat Sink Temperature Output

Select the output indicating if the heat sink temperature is within the specified range.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2312|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 2.1.20 Drive DC-link Voltage Output

Select the output indicating if the DC-link voltage is within the specified range.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2311|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 2.1.21 Drive Thermal Load

Shows the estimated thermal load of the inverter.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|6547|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## Group 2.2 Power Unit Settings

## Group 2.2.1 General Settings

### P 2.2.1.1 Unit Voltage Class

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

<span id="page-102"></span>

This parameter specifies a focused voltage range within the input voltage rating of the power unit for optimized drive control. Each power unit is rated for a wide input voltage range within which the drive can operate. This parameter is used to specify a narrower range within the wide range of input voltage in order to determine optimized values for the nominal voltage and current of the power unit. The following table describes the selections available for the parameter.

**Table 25: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|Low Voltage Range|Unit nominal voltage and current are configured according to the lowest voltage of the power unit's<br>voltage range. For example:<br>In 380–480 V (3N04) rated units, the range is 380–414 V AC.|
|Medium Voltage Range|Unit nominal voltage and current are configured according to the medium voltage level of the<br>power unit's voltage range. For example:<br>In 380–480 V (3N04) rated units, the range is 415–440 V AC.|
|High Voltage Range|Unit nominal voltage and current are configured according to the highest voltage level of the power<br>unit's voltage range. For example:<br>In 380–480 V (3N04) rated units, the range is 441–480 V AC.|

### P 2.2.1.2 Overload Mode

Select the overload mode.

|**Default Value:**|\*|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2833|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Low overload (LO)|Low overload (LO) operation. Provides overload current up to<br>110%.|
|2|High overload (HO1)|High overload (HO1) operation. Provides higher overload current<br>up to 160% for acceleration.|
|3|High overload increased duty (HO2)|High overload with increaseed duty (HO2) operation. Provides<br>higher overload current with shorter cycle times.|

When configuring a drive, it is important to know the load characteristic and load cycle of the application, to gain the most from the drive. The available output current depends on the application load profile. In addition, derating of the output current may be needed, for example, if operational temperature is increased, or the drive is installed in an altitude above 1000 m (3300 ft).

iC7-Aqua drives support 2 different overload modes:

- Low overload (LO): 110% load for a minimum of 1 minute every 10 minutes.

- High overload (HO1): Up to 160% load for 1 minute every 10 minutes, with a breakaway torque of up to 200%.

<span id="page-103"></span>

![](../_img/p0103-01.png){width=682px}

**Figure 76: Overload Modes**

**Table 26: Selection Descriptions**

|**Selection Name**|**Selection Description**|
|---|---|
|Low Overload Mode (LO)|For applications running at a non-varying or slowly varying load, where a limited overload capability<br>is required. This mode is typically used in applications with a variable torque load. The low-overload<br>profile allows the drive to run at 110% load for a minimum of 1 minute every 10 minutes. Typical ap-<br>plications where the low-overload profile is used are:<br>l<br>Fans<br>l<br>Centrifugal pumps<br>l<br>Blowers and aerators<br>l<br>Screw compressors|
|High Overload Mode (HO1)|For applications which require higher short-term overload and constant torque operations. Typical<br>applications work with continuous motion. With high-overload mode HO1, the drive can run with a<br>load of up to 160% for 1 minute every 10 minutes, with a breakaway torque of up to 200%, depend-<br>ing on size. Typical applications where high overload HO1 is used are:<br>l<br>Decanters<br>l<br>Piston compressors<br>l<br>Piston pumps|

### P 2.2.1.3 Relative Output Current Limit

Set the output current limit relative to the motor nominal current from the nameplate.

|**Default Value:**|150|**Parameter Type:**|Range (0 — 999)|
|---|---|---|---|
|**Parameter Number:**|1325|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.2.1.5 Supply Mode

#### Select the supply mode.

|**Default Value:**|0 (AC)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1328|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|AC|Drive is supplied from AC grid.|
|1|DC|Drive is supplied from DC terminals.|

<span id="page-104"></span>

### P 2.2.1.7 HF DC-link Filter Mode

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

### P 2.2.1.8 Relative Power Limit Motor

Set the power limit in motor mode in % of nominal motor power.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1814|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.2.1.9 Relative Power Limit Generator

Set the power limit in generator mode in % of nominal motor power.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1815|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.2.1.13 Output Current Limit Response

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
|3|Warning|Event will raise a warning and be added to event history log.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 2.2.1.14 Output Current Limit Delay

Set the delay before the selected response is triggered after the drive has reached the current limit.

<span id="page-105"></span>

|**Default Value:**|–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|---|
|**Parameter Number:**|2360|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.2.1.15 Power Limit Motor Response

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
|3|Warning|Event will raise a warning and be added to event history log.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 2.2.1.16 Power Limit Motor Delay

Set the delay before the selected response is triggered after the drive has reached the power limit.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|
|**Parameter Number:**<br>2364|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 2.2.1.17 Power Limit Generator Response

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
|3|Warning|Event will raise a warning and be added to event history log.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 2.2.1.18 Power Limit Generator Delay

Set the delay before the selected response is triggered after the drive has reached the power limit.

**Default Value:** – **Parameter Type:** Range (0 — 65000)

<span id="page-106"></span>

|**Parameter Number:**<br>2365|**Unit:**|s|
|---|---|---|
|**Data Type:**<br>REAL<br>Group 2.2.2 Cooling Fan Control|**Access Type:**|Read/Write|
|2.2.2.1 Main Fan Minimum Speed<br>et the minimum speed of the main cooling fan.<br>**Default Value:**<br>–|**Parameter Type:**|Range (0 — 100)|
|**Parameter Number:**<br>2932|**Unit:**|%|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## Group 2.2.2 Cooling Fan Control

### P 2.2.2.1 Main Fan Minimum Speed

Set the minimum speed of the main cooling fan.

### P 2.2.2.2 Internal Fan Minimum Speed

Set the minimum speed of the internal cooling fan.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|2928|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.2.2.3 Main Fan Fail Response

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

### P 2.2.2.4 Internal Fan Fail Response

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

<span id="page-107"></span>

## Group 2.3 Protection

Group 2.3.1 Settings P 2.3.1.1 Retry after Fault

Enables retry functionality (ride-through) after fault.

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

### P 2.3.1.2 Smart Derate Mode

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

This parameter selects a level for the derating of the switching frequency whenever it is needed. The drive features multiple protection functions that can derate the switching frequency of the drive to avoid operating conditions that are harmful for the drive. This parameter can be used to influence the degree of derating. Following are the descriptions of the selections for this parameter:

**Table 27: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|Maximum Derating Mode|When switching frequency derating is applied, the drive reduces the switching frequency to the<br>maximum. This depends on the application scenario.|
|Minimum Derating Mode|When switching frequency derating is applied, the drive reduces the switching frequency to the min-<br>imum. This depends on the application scenario.|

<span id="page-108"></span>

### P 2.3.1.3 DC-link Voltage Ripple Response

Select the mode of excessive DC-link voltage ripple protection.

|**Default Value:**|1 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2929|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|
|he following are the s<br>**Selection Number**|elections for the parameter.<br>**Selection Name**|**Selection Description**||
|0|Disabled|Disables the protection.||
|1|Fault|The drive issues a fault if exce<br>detected.|ssive DC-link voltage ripple is|

The following are the selections for the parameter.

This parameter selects a response for excessive DC-link voltage ripple protection. Excessive voltage ripples are detected when the peakto-peak amplitude of the DC voltage exceeds the internal limit of the drive for a long period. Both the limit and time depend on the power unit type and rating. Following are the selection descriptions for the parameter:

**Table 28: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|Disabled|No action is undertaken when excessive rippling is detected.|
|Trip|After detecting excessive ripples for a long period, the drive issues a fault and performs stop modula-|
||tion.|

### P 2.3.1.4 DC-link Imbalance Response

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

### P 2.3.1.5 Rectifier Thermal Overload Response

Select the mode of rectifier thermal overload protection.

|**Default Value:**|2 (Automatically derate)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2340|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-109"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Fault|The drive issues a fault and stops.|
|2|Automatically derate|The drive continues operation with derated performance.|

This parameter selects a response to the reaction of the drive for rectifier thermal overload protection. Rectifier thermal overload is detected when the drive operates for a long period at a specified rectifier current level. Specific current levels and trip times depend on the power unit type and rating. Following are the descriptions for the selections available for the parameter:

**Table 29: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|Trip|The drive issues a fault and stops modulation.|
|Automatically derate|The drive derates the rectifier current (DC-link current) to mitigate the cause of rectifier thermal over-|
||load. When the drive exits from the overload operation window, derating is stopped.|

### P 2.3.1.6 Inverter Thermal Overload Response

Select the mode of inverter thermal overload protection.

|**Default Value:**|2 (Automatically derate)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2341|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Fault|The drive issues a fault and stops.|
|2|Automatically derate|The drive continues operation with derated performance.|

This parameter selects a response to the reaction of the drive for Inverter Thermal Overload protection. Inverter thermal overload is detected when the drive operates for a long period at a specified output current level. Specific current levels and trip times depend on the power unit type and rating. Following are the descriptions for the selections available for the parameter:

**Table 30: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|Trip|The drive issues a fault and stops modulation.|
|Automatically derate|The drive derates the rectifier current (DC-link current) to mitigate the cause of rectifier thermal over-|
||load. When the drive exits from the overload operation window, derating is stopped.|

### P 2.3.1.7 Ground Fault 0 Response

Select a response if a high-impedance ground fault occurs.

|**Default Value:**|9 (Fault, ramp to coast)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2347|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-110"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|

## Group 2.3.2 Overvoltage Protection

### P 2.3.2.1 Overvoltage Control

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

**Table 31: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|Disable|l<br>The overvoltage controller does not affect motor speed in any manner.|
||l<br>DC-link voltage is controlled with a brake chopper.|
||NOTE: A DC-link overvoltage fault is usually triggered when the DC-link voltage exceeds acceptable levels.|
|Enable|When the DC-link voltage level exceeds the overvoltage level, motor speed or deceleration is limited<br>by the controller.|

### P 2.3.2.2 Overvoltage Control Kp

Set the scaling of the overvoltage control proportional gain.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1803|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.3.2.3 Overvoltage Control Ti

Set the scaling of the overvoltage control integral time.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1804|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.3.2.4 Overvoltage Control Td

Set the scaling of the overvoltage control derivation time.

<span id="page-111"></span>

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1805|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.3.2.5 Overvoltage Control Upper Limit

Set the upper limit for the overvoltage control. However, the voltage can be limited further due to internal derating.

|**Default Value:**|796.5|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1816|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 2.3.3 Power Loss

### P 2.3.3.3 Power Loss Response

Select the response to an insufficient supply voltage.

|**Default Value:**|1 (Undervoltage control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1818|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|The function is disabled.|
|1|Undervoltage control|Drive utilizes the kinetic energy in the system to maintain|
|||operation as long as possible.|
|2|Controlled ramp down|Drive utilizes the kinetic energy in the system to perform a|
|||controlled ramp down.|
|3|Coast|Drive coasts the motor.|

This parameter sets the reaction of the drive when the drive has insufficient supply voltage (DC-link voltage). Insufficient voltage is detected when the actual voltage falls below the undervoltage limit.

**Table 32: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|None|During a power loss scenario, the drive takes no action. The undervoltage controlled is disabled.|
|Undervoltage control|l<br>When the voltage falls below the undervoltage level, the undervoltage controller is activated.<br>l<br>The controller decelerates the motor speed to regenerate energy to DC-link.<br>l<br>Use this selection for system module drives.|
|Controlled Ramp Down|When the voltage falls below the undervoltage level, the drive stops by ramping the motor speed to<br>zero before stopping modulation.|
|Coast|When the voltage falls below the undervoltage level, the drive immediately stops modulating.|

### P 2.3.3.4 Power Recovery Response

Select the action to take when supply voltage returns after a power loss.

<span id="page-112"></span>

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

**Table 33: Selection Descriptions**

|**Selection name**|**Selection description**|
|---|---|
|Ramp to Reference|This is the recommended selection for a system drive. The drive ramps from the actual speed to the<br>reference.|
|Ramp Fast to Reference|The drive bypasses ramping and operates directly with the reference.|
||NOTE: This selection is only available with the flux motor control principle.|

### P 2.3.3.5 Undervoltage Control Kp

Set the scaling of the undervoltage control proportional gain.

|**Default Value:**|100|**Parameter Type:**|Range (0.001 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1806|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.3.3.6 Undervoltage Control Ti

Set the scaling of the undervoltage control integral time.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1807|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.3.3.7 Undervoltage Control Td

Set the scaling of the undervoltage control derivation time.

|**Default Value:**|100|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1808|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.3.3.8 Undervoltage Control Activation Level

<span id="page-113"></span>

Set the level at which undervoltage control is activated.

|**Default Value:**|100|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1817|**Unit:**|V|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.3.3.12 Deceleration Time Power Loss

Set the deceleration time from nominal speed to 0 when in power-loss mode.

|**Default Value:**|0.5|**Parameter Type:**|Range (0.02 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1139|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 2.4 Modulation

### P 2.4.1 Max. Switching Frequency

Set the maximum switching frequency.

|**Default Value:**|16.00|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2924|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.4.2 Min. Switching Frequency

Set the minimum switching frequency.

|**Default Value:**|1.00|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2925|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.4.3 Switching Frequency

Set the switching frequency.

|**Default Value:**|1.00|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|2920|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 2.4.4 Control Frequency Request

Set the requested control frequency. A constant control frequency is enabled by setting this value. If set to 0.0, constant control frequency is disabled.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|2921|**Unit:**|kHz|
|**Data Type:**|REAL|**Access Type:**|Read/Conditional Write|

### P 2.4.6 Overmodulation

Enables the modulation index to exceed 1.0.

<span id="page-114"></span>

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5094|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 2.4.8 Minimum Pulse Number Mode

Activate the minimum pulse number mode.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5122|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|2|User Selection|Use the Minimum Pulse Number set with parameter No. 5123.|

### P 2.4.9 Minimum Pulse Number

Set the minimum number of switching cycles per motor electrical period. This setting is used when parameter No. 5122 Minimum Pulse Number Mode is set to User Selection.

|**Default Value:**|15|**Parameter Type:**|Range (5 — 30)|
|---|---|---|---|
|**Parameter Number:**|5123|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
