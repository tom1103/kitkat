# 8.7.13 Group 5.13 Position Control

## 8.7.13.1 Group 5.13.1 Position Control Status

### P 5.13.1.2 Actual Position

Shows the actual position in position units.

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|729|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.13.1.3 Actual Position Output

Select an analog output to represent the actual position. The signal is scaled between Min. Position Limit and Max. Position Limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>735|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.1.4 Position Demanded

Shows the demanded position (output of the profile generator).

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|741|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.13.1.6 Actual Position Error

Shows the position error (difference between actual position and demanded position).

<span id="page-273"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|737|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read Only|

### P 5.13.1.7 Actual Position Error Output

Select an analog output to represent the position error. The signal is scaled between Min. Position Limit and Max. Position Limit.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>738|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.1.8 Max. Position Error Exceeded Output

Select a digital output to signal that the maximum allowed position error is exceeded.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>739|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.1.10 Position Speed

Shows the set positioning speed reference in position units per second.

|**Default Value:**|NA|**Parameter Type:**|Range (-16777216 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|769|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.13.1.11 Position Acceleration

Shows the set positioning acceleration in position units per second².

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|761|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.13.1.12 Position Deceleration

Shows the set positioning deceleration in position units per second².

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|762|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

![](../../_img/p0273-19.png){width=720px}

<span id="page-274"></span>

## 8.7.13.2 Group 5.13.2 Position Feedback

### P 5.13.2.1 Position Feedback Source

Select the source of the feedback signal for position control.

|**Default Value:**|0 (Inherit from motor feedback mode)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|740|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inherit from motor feedback mode|The selected motor feedback source is also used as position|
|||feedback.|
|1|Sensorless|Position feedback is based on rotor position estimated by the<br>motor control.|
|2|Feedback Device 1|Source is device 1 of Encoder/Resolver Option OC7M0.|
|3|Feedback Device 2|Source is device 2 of Encoder/Resolver Option OC7M0.|
|4|Basic I/O Feedback|The source is basic I/O feedback.|

## 8.7.13.3 Group 5.13.3 Position Controller

### P 5.13.3.1 Proportional Gain Kp

Set the proportional gain of the position controller.

|**Default Value:**|2|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4030|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.13.3.2 Integral Time Ti

Set the integral time of the position controller.

|**Default Value:**|1000|**Parameter Type:**|Range (0.001 — 1000)|
|---|---|---|---|
|**Parameter Number:**|4032|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.13.3.3 Derivative Time Td

Set the derivative time of the position controller. 0 = off.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|4031|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.13.3.4 Speed Feedforward Gain

Set the speed feedforward gain to improve ability to follow dynamic speed profiles.

|**Default Value:**<br>100|**Parameter Type:**|Range (0 — 200)|
|---|---|---|

<span id="page-275"></span>

|**Parameter Number:**|4033|**Unit:**|%|
|---|---|---|---|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## 8.7.13.4 Group 5.13.4 Position Scaling

### P 5.13.4.1 Axis Mode

Select Linear for linear axis without wraparound. Select Rotary for endless operation with wraparound at minimum and maximum position.

|**Default Value:**|0 (Linear Axis)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4029|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Linear Axis|Select for linear axis without wraparound.|
|1|Rotary Axis|Select for endless operation with wraparound at minimum and<br>maximum position.|

### P 5.13.4.2 Position Recovery at Power-up

The actual position is stored at power down and used again when powered up.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7051|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.13.4.4 Position Unit Numerator

Set the distance moved in the desired unit per number of motor rotations set as Position Unit Denominator.

|**Default Value:**|360|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|770|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Conditional Write|

### P 5.13.4.5 Position Unit Denominator

Set the number of motor rotations for moving the distance set as Position Unit Numerator.

|**Default Value:**<br>1|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|
|||2147483647)|
|**Parameter Number:**<br>771|**Unit:**|–|

![](../../_img/p0275-19.png){width=720px}

<span id="page-276"></span>

|**Data Type:**|DINT|**Access Type:**|Read/Conditional Write|
|---|---|---|---|

### P 5.13.4.6 Position Unit

Unit of position references and feedbacks (no automatic conversion is done when the value of this parameter is changed).

|**Default Value:**|0 (pu)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7052|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|pu||
|1|m||
|2|mm|Millimeter.|
|3|inc|Increments.|
|4|°|Degrees.|
|5|rad|Radian.|
|6|%|Percent.|
|7|qc|Quad count.|

## 8.7.13.5 Group 5.13.5 Limit handling/Protection

### P 5.13.5.1 Position Error Window

Set window for maximum tolerated position error (difference between demanded and actual position).

|**Default Value:**|10|**Parameter Type:**|Range (0 — 2147483647)|
|---|---|---|---|
|**Parameter Number:**|772|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.13.5.2 Position Error Delay

Set the time where the actual position error must be outside the position error window before the position error response is activated.

|**Default Value:**|100.00|**Parameter Type:**|Range (0.00 —|
|---|---|---|---|
||||16777216000.00)|
|**Parameter Number:**|773|**Unit:**|ms|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.13.5.3 Position Error Response

Select the reaction of the drive when the actual position error is outside the position error window for the position error delay time.

|**Default Value:**|0 (Ignore)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|774|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-277"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Ignore||
|3|Warning|The drive issues a warning.|
|17|Fault, Ramp down to stop||

### P 5.13.5.4 Min. Position Limit

Set the minimum position limit. Minimum position limit and maximum position limit define the allowed range of movement in linearaxis mode and the rotary range in rotary-axis mode.

|**Default Value:**|-100000|**Parameter Type:**|Range (-2147483648 — \*)|
|---|---|---|---|
|**Parameter Number:**|766|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Conditional Write|

### P 5.13.5.5 Max. Position Limit

Set the maximum position limit. Minimum position limit and maximum position limit define the allowed range of movement in linearaxis mode and the rotary range in rotary-axis mode.

|**Default Value:**|100000|**Parameter Type:**|Range (\* — 2147483647)|
|---|---|---|---|
|**Parameter Number:**|767|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Conditional Write|

### P 5.13.5.6 Position Limit Response

Select the reaction of the drive when exceeding the configured position limits. This reaction applies for linear-axis mode.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|777|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|3|Warning|The drive issues a warning.|
|16|Fault|The drive issues a fault and coasts the motor.|

### P 5.13.5.7 Negative Limit Switch Inverted Input

Select a digital input for the inverted negative limit switch.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|841|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

<span id="page-278"></span>

### P 5.13.5.8 Positive Limit Switch Inverted Input

Select a digital input for the inverted positive limit switch.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|842|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.5.9 Limit Switch Response

Select the reaction of the drive when a limit switch is activated.

|**Default Value:**|7 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|843|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|1|Ramp down to stand still Warning|Ramp to stop with a warning (position control remains active with<br>zero speed after ramp down).|
|2|Ramp Stop with Warning|Ramp to stop and coast with a warning (coast after ramp down).|
|3|Ramp stop with Fault|Ramp to stop with a fault (fault after ramp down).|
|4|Quick stop with Warning|Quick stop and coast with a warning (coast after quick stop).|
|5|Quick stop with Fault|Quick stop with a fault (fault after quick stop).|
|6|Coast with Warning|Drive coasts, shows a warning, no reset required.|
|7|Fault|The drive issues a fault and coasts the motor.|
