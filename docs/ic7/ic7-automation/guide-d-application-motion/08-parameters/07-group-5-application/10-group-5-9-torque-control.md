# 8.7.10 Group 5.9 Torque control

## 8.7.10.1 Torque Control Overview

![](../../_img/p0254-03.png){width=682px}

**Figure 126: Reference Handling for Torque Control**

The gray background of a parameter in the illustration denotes a read-only parameter.

While the drive is in torque control, motor speed is not controlled. Motor speed can reach speed limits, when the load application or upper system such as PLC system does not operate within the speed limits. If a speed limit is reached, the drive prevents itself from exceeding the limit depending on the selection in the parameter Speed Limit Mode Torque Ctrl. Detailed descriptions of the selections available in parameter Speed Limit Mode Torque Ctrl.

### Pos./neg. frequency limit

By default, the selection for the parameter Speed Limit Mode Torque Ctrl. is Pos./Neg. Frequency Limit. While the drive is in torque control, the speed is not limited by the speed reference, only by the positive frequency limit and by the negative frequency limit.

<span id="page-255"></span>

![](../../_img/p0255-01.png){width=682px}

**Figure 127: Pos./Neg. Frequency Limit**

### Limited by ramp

While the drive is in torque control, the speed is limited by the reference (after ramp). The speed increases with the set ramp time until the actual torque is equal to the torque reference. If the speed is below the reference when load is removed from the shaft, the speed increases without ramp.

![](../../_img/p0255-05.png){width=682px}

**Figure 128: Limited by Ramp**

### Neg. limit to ramp

The torque controller operates in the range between the frequency limit for the negative direction and the speed limit given by the ramp.

![](../../_img/p0255-09.png){width=682px}

**Figure 129: Neg. Limit to Ramp**

Ramp to max. limit

<span id="page-256"></span>

The maximum of the speed controller output and the torque reference is selected as final torque reference. The torque controller operates in the range between the frequency limit for the positive direction and the speed limit given by the ramp.

![](../../_img/p0256-02.png){width=682px}

**Figure 130: Ramp to Max. Limit**

### Window

Torque control is active within a speed window around the speed reference. Speed control activation limit is different from the speed limit. Therefore speed is required to reach first to upper or lower window limit before the speed controller activates.

![](../../_img/p0256-06.png){width=682px}

**Figure 131: Window**

## 8.7.10.2 Group 5.9.1 Torque Control Status

### P 5.9.1.1 Motor Torque

Shows the actual motor torque.

|**Default Value:**|NA|**Parameter Type:**|Range (-10000000 — 10000000)|
|---|---|---|---|
|**Parameter Number:**|9009|**Unit:**|Nm|
|**Data Type:**|REAL|**Access Type:**|Read Only|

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

![](../../_img/p0256-18.png){width=701px}

<span id="page-257"></span>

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

|**Default Value:**|NA|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|21111|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.10.3 Group 5.9.2 Limits

### P 5.9.2.1 Maximum Torque Limit

Set the overall permissible torque for the motor in % of nominal motor torque (used in all 4 quadrants).

|**Default Value:**|300|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1823|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.2 Positive Torque Limit

Set the positive torque limit (quadrants 1 and 2) in % of nominal motor torque.

<span id="page-258"></span>

|**Default Value:**|300|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1810|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.3 Negative Torque Limit

Set the negative torque limit (quadrants 3 and 4) in % of nominal motor torque.

|**Default Value:**|-300|**Parameter Type:**|Range (-500 — 0)|
|---|---|---|---|
|**Parameter Number:**|1811|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.4 Motoring Torque Limit

Set the torque limit in motoring mode (quadrants 1 and 3) in % of nominal motor torque.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1321|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.5 Regenerative Torque Limit

Set the torque limit in regenerative mode (quadrants 2 and 4) in % of nominal motor torque.

|**Default Value:**|300|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|1323|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.6 Speed Limit Mode Torque Ctrl.

Select the speed limiting mode during torque control.

|**Default Value:**|0 (Pos./Neg. Speed Limit)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2332|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Pos./Neg. Speed Limit|Limit between positive and negative speed limit.|
|1|Speed Limit Setpoint|Limit between +/- speed limit setpoint.|
|2|Window around Speed Limit Setpoint|Limit window around torque mode speed limit.|

### P 5.9.2.7 Lower Window Limit

Set the window size towards the positive speed direction.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10)|
|---|---|---|---|
|**Parameter Number:**|2333|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

![](../../_img/p0258-19.png){width=701px}

<span id="page-259"></span>

### P 5.9.2.8 Upper Window Limit

Set the window size towards the negative speed direction.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10)|
|---|---|---|---|
|**Parameter Number:**|2334|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.26 Speed Limit Setpoint

Set the variable speed limit setpoint in torque mode. This is used when fixed speed limits are not desired.

|**Default Value:**|50|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|1336|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.27 Speed Limit Setpoint Ramp Time

Set the speed limit setpoint ramp time. When running in speed limit in torque mode, the drive will accelerate/decelerate towards the speed limit setpoint using this ramp time.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|1337|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.2.28 Maximum Torque Limit Scale Input

Select the input for scaling the maximum torque limit between 0% and 100% of the value defined in maximum torque limit. Off equals 100%.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1331|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.9.2.32 Speed Limit setpoint Scale Input

Select the input for scaling speed limit setpoint in torque mode between 0% and 100% of parameter value. Off equals 100%.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>1334|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.9.2.33 Motoring Torque Limit Response

Select the response for running in motoring torque limit after the time delay defined.

<span id="page-260"></span>

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2361|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 5.9.2.34 Motoring Torque Limit Delay

Set the delay the drive is allowed to be in motoring torque limit before a response is issued.

|**Default Value:**<br>–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|
|**Parameter Number:**<br>2358|**Unit:**|s|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

### P 5.9.2.35 Regenerative Torque Limit Response

Select the response for running in regenerative torque limit after the time delay defined.

|**Default Value:**|0 (No response)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|2362|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No response|The event is ignored.|
|1|Info|The event is logged in the event log.|
|10|Fault|The drive issues a fault and coasts the motor.|

### P 5.9.2.36 Regenerative Torque Limit Delay

Set the delay the drive is allowed to be in regenerative torque limit before a response is issued.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 65000)|
|---|---|---|---|
|**Parameter Number:**|2363|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.10.4 Group 5.9.3 Torque Reference

### P 5.9.3.1 Torque Reference 1 Input

Select the input terminal or a predefined fixed value for the torque reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>4534|**Unit:**|–|

![](../../_img/p0260-19.png){width=701px}

<span id="page-261"></span>

|**Data Type:**<br>UINT|**Access Type:**|Read/Write|
|---|---|---|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

### P 5.9.3.2 Torque Reference 2 Input

Select the input terminal or a predefined fixed value for the torque reference.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4535|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

### P 5.9.3.3 Torque Reference 1 Max.

Set the maximum torque reference value in % of nominal motor torque.

|**Default Value:**|100|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|4530|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.4 Torque Reference 1 Min.

Set the minimum torque reference value in % of nominal motor torque.

|**Default Value:**|–|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|4531|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.5 Torque Reference 2 Max.

Set the maximum torque reference value in % of nominal motor torque.

|**Default Value:**|100|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|4532|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.6 Torque Reference 2 Min.

Set the torque minimum reference value in % of nominal motor torque.

|**Default Value:**|–|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|4533|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 5.9.3.7 Preset Torque Selector

<span id="page-262"></span>

Select the preset torque number.

|**Default Value:**|1 (Preset 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|724|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Bit Selection|Use digital inputs to select the preset reference number.|
|1|Preset 1|Use preset 1.|
|2|Preset 2|Use preset 2.|
|3|Preset 3|Use preset 3.|
|4|Preset 4|Use preset 4.|

### P 5.9.3.8 Preset Torque 1

Set the torque preset value in % of the nominal motor torque.

|**Default Value:**|0|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|725|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.9 Preset Torque 2

Set the torque preset value in % of the nominal motor torque.

|**Default Value:**|25|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|726|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.10 Preset Torque 3

Set the torque preset value in % of the nominal motor torque.

|**Default Value:**|50|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|727|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.11 Preset Torque 4

Set the torque preset value in % of the nominal motor torque.

|**Default Value:**|100|**Parameter Type:**|Range (-300 — 300)|
|---|---|---|---|
|**Parameter Number:**|728|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.12 Preset Torque Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

<span id="page-263"></span>

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>721|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

### P 5.9.3.13 Preset Torque Bit 1 Input

Select the digital input used as bit 1 addressing the preset reference.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>722|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list.

### P 5.9.3.14 Torque Reference Ramp Time

Set the ramping time from 0 to nominal motor torque.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|2330|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.9.3.15 Torque Ref. Lowpass Filter Tc

Set the time constant of the reference filter. Setting it to 0 disables the filter.

|**Default Value:**<br>–|**Parameter Type:**|Range (0.00 — 1000000.00)|
|---|---|---|
|**Parameter Number:**<br>2335|**Unit:**|ms|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|
