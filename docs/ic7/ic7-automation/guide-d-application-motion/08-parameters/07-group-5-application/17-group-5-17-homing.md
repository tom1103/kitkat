# 8.7.17 Group 5.17 Homing

## 8.7.17.1 Group 5.17.1 Homing Status

P 5.17.1.1 Home Status

Shows the status of homing.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5103|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Idle||
|1|Active||
|2|Done|FeatureStatusDoneText.|
|3|Error|FeatureStatusErrorText.|
|4|Aborted|FeatureStatusAbortedText.|

![](../../_img/p0293-16.png){width=720px}

<span id="page-294"></span>

### P 5.17.1.2 Home Active Output

Select a digital output to signal that homing is active.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5105|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.3 Home Done Output

Select a digital output to signal that homing is done.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5106|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.4 Home Error Output

Select a digital output to signal that homing is incomplete due to an error.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5107|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.5 Home Speed Scaled

Shows the set home search speed reference in position units per second.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|861|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.17.1.6 Home Acceleration

Shows the set homing acceleration in position units per second².

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|862|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.17.1.7 Home Deceleration

Shows the set homing deceleration in position units per second².

<span id="page-295"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|863|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

### P 5.17.1.9 Home Aborted Output

Select a digital output to signal that homing was interrupted before the home position is reached.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5108|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.10 Homing On The Fly Status

Shows the status of homing on the fly.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5109|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Idle||
|1|Active||
|2|Done|FeatureStatusDoneText.|
|3|Error|FeatureStatusErrorText.|
|4|Aborted|FeatureStatusAbortedText.|

## 8.7.17.2 Group 5.17.2 Configuration

### P 5.17.2.1 Home Enable Input

Select a digital input for activating the selected home function.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>850|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.2.2 Home Sensor Input

Select a digital input for connection of the home sensor.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-296"></span>

|**Parameter Number:**|840|**Unit:**|–|
|---|---|---|---|
|**Data Type:**|UINT|**Access Type:**|Read/Conditional Write|

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.2.3 Home Mode

Select a homing function.

|**Default Value:**|4 (Home Direct)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|851|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Home on Switch (Rising Edge)|Performs a search for the home sensor connected to the input<br>selected with parameter "Home Sensor Input". Detection is done<br>at the rising edge.|
|1|Home on Switch (Falling Edge)|Performs a search for the home sensor connected to the input<br>selected with parameter "Home Sensor Input". Detection is done<br>at the falling edge.|
|2|Home on Block|Homing without a sensor for machines that can run against an<br>end, mechanically blocking the movement. Home is detected by<br>reaching the torque set with parameter Home Torque Limit.|
|3|Home on Zero Pulse|Performs a search for the zero pulse from the encoder as home<br>sensor.|
|4|Home Direct|Sets Actual Position and Demanded Position to the value of<br>parameter "Home Position".|

### P 5.17.2.4 Home Search Direction

Select the direction in which the search for home event is started.

|**Default Value:**|0 (Positive Direction)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|853|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Positive Direction|Search for home event is started in the positive direction.|
|1|Negative Direction|Search for home event is started in the negative direction.|

### P 5.17.2.5 Home Position

Set the home position which is set as actual position at the found home position.

<span id="page-297"></span>

|**Default Value:**|0|**Parameter Type:**|Range (-2147483648 —|
|---|---|---|---|
||||2147483647)|
|**Parameter Number:**|855|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.17.2.6 Home Speed

Set the speed reference for home search.

|**Default Value:**|10|**Parameter Type:**|Range (0.000000001 —|
|---|---|---|---|
||||16777216)|
|**Parameter Number:**|852|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.17.2.7 Home Speed Low

Set the low homing speed reference for accurate detection of the home position after the sensor is found. If set to 0, home speed is used.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|866|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.17.2.8 Home Ramp Selection

Select the set of ramp type and ramp times for homing.

|**Default Value:**|0 (Ramp 1)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|793|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|4|Bit Selection|Use digital inputs to select ramp.|
|0|Ramp 1|Use ramp 1.|
|1|Ramp 2|Use ramp 2.|
|2|Ramp 3|Use ramp 3.|
|3|Ramp 4|Use ramp 4.|
|5|Variable Ramp.||

### P 5.17.2.9 Home Torque Limit

Torque limit in Homing mode in percent of motor nominal torque. Homing torque limit is only valid during the homing procedure "Homing on block".

|**Default Value:**|80|**Parameter Type:**|Range (0 — 500)|
|---|---|---|---|
|**Parameter Number:**|858|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

<span id="page-298"></span>

### P 5.17.2.10 Home Time Limit

Set a timeout for finding the home position. A fault is raised if time runs out before home has been found. 0 disables time limit monitoring.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|859|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.17.2.11 Home Distance Limit

Set a distance limit for finding the home position. A fault is raised if the home position is not found within the distance limit. 0 disables distance limit monitoring.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 2147483647)|
|---|---|---|---|
|**Parameter Number:**|860|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.17.2.12 Function After Home Found

Select the function that is executed after home position is found.

|**Default Value:**|0 (Position Stop)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5101|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

**Selection Number Selection Name Selection Description** 0 Position Stop Positioning to the target of parameter "Home Offset", relative to the Home Position. 1 Speed Stop Ramp down to zero speed. The stop position depends on speed reference and ramps.

### P 5.17.2.13 Home Offset

Set the position offset relative to the home position which is used for position stop after home found. Stop position = Home position + Home offset.

|**Default Value:**|0|**Parameter Type:**|Range (-16777216 — 16777216)|
|---|---|---|---|
|**Parameter Number:**|5102|**Unit:**|CustomPositionUnit|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

### P 5.17.2.14 Reset of Home Done

Select when homing done is reset.

|**Default Value:**|0 (Power Down)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|854|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-299"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Power Down|"Home done" is cleared at power down. The option is a typical<br>selection when using incremental encoder and position tracking is<br>lost at power down only.|
|1|Coast|"Home done" is cleared every time the motor coasts. The option is<br>a typical selection for sensorless control, as position tracking is lost<br>when the motor is coasted.|
|2|Coast Running|"Home done" is cleared when the motor coasts only while the<br>motor is running. The option is a typical selection for sensorless<br>control with a mechanical brake holding the position at standstill.|
|3|Homing Only|"Home done" is cleared at a new start of the homing procedure.<br>The option is a typical selection for absolute encoders.|
|4|Coast Running or Homing|'Home Done' is cleared when motor coasts only while the motor is<br>running or at the new start of the homing procedure. The option<br>is a typical selection for sensorless control using a mechanical<br>brake and position recovery.|

### P 5.17.2.15 Homing On The Fly

Activate the desired homing on the fly function.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|856|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled||
|1|1st time after power up|Actual Position is set to Home Position at first passing of the home<br>sensor after powering up. Can be used instead of executing a one-<br>time homing function before starting.|
|2|1st time after power up (running in positive<br>direction)|Actual Position is set to Home Position at first passing of the home<br>sensor in positive direction after power up. Can be used instead of<br>executing a one-time homing function before starting.|
|3|1st time after power up (running in<br>negative direction)|Actual Position is set to Home Position at first passing of the home<br>sensor in the negative direction after powering up. Can be used<br>instead of executing a one-time homing function before starting.|
|4|1st time after start|Actual Position is set to Home Position at first passing of the home<br>sensor after coasting. Can be used instead of executing a one-time<br>homing function before starting.|
|5|1st time after start (running in positive<br>direction)|Actual Position is set to Home Position at first passing of the home<br>sensor in the positive direction after starting. Can be used instead<br>of executing a one-time homing function before starting.|
|6|1st time after start (running in negative<br>direction)|Actual Position is set to Home Position at first passing of the home<br>sensor in the negative direction after start. Can be used instead of<br>executing a one-time homing function before starting.|

![](../../_img/p0299-07.png){width=720px}

<span id="page-300"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|7|1st time after coast|Actual Position is set to Home Position at first passing of the home<br>sensor after coasting. Can be used instead of executing a one-time<br>homing function before starting.|
|8|1st time after coast (running in positive<br>direction)|Actual Position is set to Home Position at first passing of the home<br>sensor in the positive direction after coasting. Can be used instead<br>of executing a one-time homing function before starting.|
|9|1st time after coast (running in negative<br>direction)|Actual Position is set to Home Position at first passing of the<br>home sensor in the negative direction after coasting. Can be used<br>instead of executing a one-time homing function before starting.|
|10|Every time|Actual Position is set to Home Position at every passing of the<br>home sensor to avoid position drifting in sensorless mode.|
|11|Every time (running in positive direction)|Actual Position is set to Home Position at every passing of the<br>home sensor in the positive direction to avoid position drifting in<br>sensorless mode.|
|12|Every time (running in negative direction)|Actual Position is set to Home Position at every passing of the<br>home sensor in the negative direction to avoid position drifting in<br>sensorless mode.|
