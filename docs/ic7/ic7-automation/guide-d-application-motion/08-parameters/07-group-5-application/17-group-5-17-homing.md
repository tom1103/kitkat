# 8.7.17 Group 5.17 Homing

## 8.7.17.1 Group 5.17.1 Homing Status

P 5.17.1.1 Home Status

Shows the status of homing.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5103</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Idle</td><td></td></tr>
<tr><td>1</td><td>Active</td><td></td></tr>
<tr><td>2</td><td>Done</td><td>FeatureStatusDoneText.</td></tr>
<tr><td>3</td><td>Error</td><td>FeatureStatusErrorText.</td></tr>
<tr><td>4</td><td>Aborted</td><td>FeatureStatusAbortedText.</td></tr>
</table>
</div>

![](../../_img/p0293-16.png){width=720px}

<span id="page-294"></span>

### P 5.17.1.2 Home Active Output

Select a digital output to signal that homing is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5105</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.3 Home Done Output

Select a digital output to signal that homing is done.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5106</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.4 Home Error Output

Select a digital output to signal that homing is incomplete due to an error.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5107</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.5 Home Speed Scaled

Shows the set home search speed reference in position units per second.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>861</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.17.1.6 Home Acceleration

Shows the set homing acceleration in position units per second².

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>862</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.17.1.7 Home Deceleration

Shows the set homing deceleration in position units per second².

<span id="page-295"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>863</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.17.1.9 Home Aborted Output

Select a digital output to signal that homing was interrupted before the home position is reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5108</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.1.10 Homing On The Fly Status

Shows the status of homing on the fly.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5109</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Idle</td><td></td></tr>
<tr><td>1</td><td>Active</td><td></td></tr>
<tr><td>2</td><td>Done</td><td>FeatureStatusDoneText.</td></tr>
<tr><td>3</td><td>Error</td><td>FeatureStatusErrorText.</td></tr>
<tr><td>4</td><td>Aborted</td><td>FeatureStatusAbortedText.</td></tr>
</table>
</div>

## 8.7.17.2 Group 5.17.2 Configuration

### P 5.17.2.1 Home Enable Input

Select a digital input for activating the selected home function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>850</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.2.2 Home Sensor Input

Select a digital input for connection of the home sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-296"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>840</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.17.2.3 Home Mode

Select a homing function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4 (Home Direct)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>851</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Home on Switch (Rising Edge)</td><td>Performs a search for the home sensor connected to the input selected with parameter "Home Sensor Input". Detection is done at the rising edge.</td></tr>
<tr><td>1</td><td>Home on Switch (Falling Edge)</td><td>Performs a search for the home sensor connected to the input selected with parameter "Home Sensor Input". Detection is done at the falling edge.</td></tr>
<tr><td>2</td><td>Home on Block</td><td>Homing without a sensor for machines that can run against an end, mechanically blocking the movement. Home is detected by reaching the torque set with parameter Home Torque Limit.</td></tr>
<tr><td>3</td><td>Home on Zero Pulse</td><td>Performs a search for the zero pulse from the encoder as home sensor.</td></tr>
<tr><td>4</td><td>Home Direct</td><td>Sets Actual Position and Demanded Position to the value of parameter "Home Position".</td></tr>
</table>
</div>

### P 5.17.2.4 Home Search Direction

Select the direction in which the search for home event is started.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Positive Direction)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>853</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Positive Direction</td><td>Search for home event is started in the positive direction.</td></tr>
<tr><td>1</td><td>Negative Direction</td><td>Search for home event is started in the negative direction.</td></tr>
</table>
</div>

### P 5.17.2.5 Home Position

Set the home position which is set as actual position at the found home position.

<span id="page-297"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>855</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.17.2.6 Home Speed

Set the speed reference for home search.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0.000000001 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>852</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.17.2.7 Home Speed Low

Set the low homing speed reference for accurate detection of the home position after the sensor is found. If set to 0, home speed is used.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>866</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.17.2.8 Home Ramp Selection

Select the set of ramp type and ramp times for homing.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ramp 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>793</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>4</td><td>Bit Selection</td><td>Use digital inputs to select ramp.</td></tr>
<tr><td>0</td><td>Ramp 1</td><td>Use ramp 1.</td></tr>
<tr><td>1</td><td>Ramp 2</td><td>Use ramp 2.</td></tr>
<tr><td>2</td><td>Ramp 3</td><td>Use ramp 3.</td></tr>
<tr><td>3</td><td>Ramp 4</td><td>Use ramp 4.</td></tr>
<tr><td>5</td><td>Variable Ramp.</td><td></td></tr>
</table>
</div>

### P 5.17.2.9 Home Torque Limit

Torque limit in Homing mode in percent of motor nominal torque. Homing torque limit is only valid during the homing procedure "Homing on block".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>80</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>858</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-298"></span>

### P 5.17.2.10 Home Time Limit

Set a timeout for finding the home position. A fault is raised if time runs out before home has been found. 0 disables time limit monitoring.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>859</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.17.2.11 Home Distance Limit

Set a distance limit for finding the home position. A fault is raised if the home position is not found within the distance limit. 0 disables distance limit monitoring.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>860</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.17.2.12 Function After Home Found

Select the function that is executed after home position is found.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Position Stop)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5101</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

**Selection Number Selection Name Selection Description** 0 Position Stop Positioning to the target of parameter "Home Offset", relative to the Home Position. 1 Speed Stop Ramp down to zero speed. The stop position depends on speed reference and ramps.

### P 5.17.2.13 Home Offset

Set the position offset relative to the home position which is used for position stop after home found. Stop position = Home position + Home offset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-16777216 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5102</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.17.2.14 Reset of Home Done

Select when homing done is reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Power Down)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>854</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-299"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Power Down</td><td>"Home done" is cleared at power down. The option is a typical selection when using incremental encoder and position tracking is lost at power down only.</td></tr>
<tr><td>1</td><td>Coast</td><td>"Home done" is cleared every time the motor coasts. The option is a typical selection for sensorless control, as position tracking is lost when the motor is coasted.</td></tr>
<tr><td>2</td><td>Coast Running</td><td>"Home done" is cleared when the motor coasts only while the motor is running. The option is a typical selection for sensorless control with a mechanical brake holding the position at standstill.</td></tr>
<tr><td>3</td><td>Homing Only</td><td>"Home done" is cleared at a new start of the homing procedure. The option is a typical selection for absolute encoders.</td></tr>
<tr><td>4</td><td>Coast Running or Homing</td><td>'Home Done' is cleared when motor coasts only while the motor is running or at the new start of the homing procedure. The option is a typical selection for sensorless control using a mechanical brake and position recovery.</td></tr>
</table>
</div>

### P 5.17.2.15 Homing On The Fly

Activate the desired homing on the fly function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>856</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>1</td><td>1st time after power up</td><td>Actual Position is set to Home Position at first passing of the home sensor after powering up. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>2</td><td>1st time after power up (running in positive direction)</td><td>Actual Position is set to Home Position at first passing of the home sensor in positive direction after power up. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>3</td><td>1st time after power up (running in negative direction)</td><td>Actual Position is set to Home Position at first passing of the home sensor in the negative direction after powering up. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>4</td><td>1st time after start</td><td>Actual Position is set to Home Position at first passing of the home sensor after coasting. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>5</td><td>1st time after start (running in positive direction)</td><td>Actual Position is set to Home Position at first passing of the home sensor in the positive direction after starting. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>6</td><td>1st time after start (running in negative direction)</td><td>Actual Position is set to Home Position at first passing of the home sensor in the negative direction after start. Can be used instead of executing a one-time homing function before starting.</td></tr>
</table>
</div>

![](../../_img/p0299-07.png){width=720px}

<span id="page-300"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>7</td><td>1st time after coast</td><td>Actual Position is set to Home Position at first passing of the home sensor after coasting. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>8</td><td>1st time after coast (running in positive direction)</td><td>Actual Position is set to Home Position at first passing of the home sensor in the positive direction after coasting. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>9</td><td>1st time after coast (running in negative direction)</td><td>Actual Position is set to Home Position at first passing of the home sensor in the negative direction after coasting. Can be used instead of executing a one-time homing function before starting.</td></tr>
<tr><td>10</td><td>Every time</td><td>Actual Position is set to Home Position at every passing of the home sensor to avoid position drifting in sensorless mode.</td></tr>
<tr><td>11</td><td>Every time (running in positive direction)</td><td>Actual Position is set to Home Position at every passing of the home sensor in the positive direction to avoid position drifting in sensorless mode.</td></tr>
<tr><td>12</td><td>Every time (running in negative direction)</td><td>Actual Position is set to Home Position at every passing of the home sensor in the negative direction to avoid position drifting in sensorless mode.</td></tr>
</table>
</div>
