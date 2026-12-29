# 8.7.13 Group 5.13 Position Control

## 8.7.13.1 Group 5.13.1 Position Control Status

### P 5.13.1.2 Actual Position

Shows the actual position in position units.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>729</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.13.1.3 Actual Position Output

Select an analog output to represent the actual position. The signal is scaled between Min. Position Limit and Max. Position Limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>735</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.1.4 Position Demanded

Shows the demanded position (output of the profile generator).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>741</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.13.1.6 Actual Position Error

Shows the position error (difference between actual position and demanded position).

<span id="page-273"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>737</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.13.1.7 Actual Position Error Output

Select an analog output to represent the position error. The signal is scaled between Min. Position Limit and Max. Position Limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>738</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.1.8 Max. Position Error Exceeded Output

Select a digital output to signal that the maximum allowed position error is exceeded.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>739</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.1.10 Position Speed

Shows the set positioning speed reference in position units per second.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-16777216 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>769</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.13.1.11 Position Acceleration

Shows the set positioning acceleration in position units per second².

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>761</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.13.1.12 Position Deceleration

Shows the set positioning deceleration in position units per second².

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 16777216)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>762</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

![](../../_img/p0273-19.png){width=720px}

<span id="page-274"></span>

## 8.7.13.2 Group 5.13.2 Position Feedback

### P 5.13.2.1 Position Feedback Source

Select the source of the feedback signal for position control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Inherit from motor feedback mode)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>740</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inherit from motor feedback mode</td><td>The selected motor feedback source is also used as position feedback.</td></tr>
<tr><td>1</td><td>Sensorless</td><td>Position feedback is based on rotor position estimated by the motor control.</td></tr>
<tr><td>2</td><td>Feedback Device 1</td><td>Source is device 1 of Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>3</td><td>Feedback Device 2</td><td>Source is device 2 of Encoder/Resolver Option OC7M0.</td></tr>
<tr><td>4</td><td>Basic I/O Feedback</td><td>The source is basic I/O feedback.</td></tr>
</table>
</div>

## 8.7.13.3 Group 5.13.3 Position Controller

### P 5.13.3.1 Proportional Gain Kp

Set the proportional gain of the position controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4030</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.13.3.2 Integral Time Ti

Set the integral time of the position controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1000</td><td><strong>Parameter Type:</strong></td><td>Range (0.001 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4032</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.13.3.3 Derivative Time Td

Set the derivative time of the position controller. 0 = off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4031</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.13.3.4 Speed Feedforward Gain

Set the speed feedforward gain to improve ability to follow dynamic speed profiles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200)</td></tr>
</table>
</div>

<span id="page-275"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4033</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.13.4 Group 5.13.4 Position Scaling

### P 5.13.4.1 Axis Mode

Select Linear for linear axis without wraparound. Select Rotary for endless operation with wraparound at minimum and maximum position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Linear Axis)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4029</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Linear Axis</td><td>Select for linear axis without wraparound.</td></tr>
<tr><td>1</td><td>Rotary Axis</td><td>Select for endless operation with wraparound at minimum and maximum position.</td></tr>
</table>
</div>

### P 5.13.4.2 Position Recovery at Power-up

The actual position is stored at power down and used again when powered up.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7051</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.13.4.4 Position Unit Numerator

Set the distance moved in the desired unit per number of motor rotations set as Position Unit Denominator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>360</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>770</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.13.4.5 Position Unit Denominator

Set the number of motor rotations for moving the distance set as Position Unit Numerator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>771</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0275-19.png){width=720px}

<span id="page-276"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.13.4.6 Position Unit

Unit of position references and feedbacks (no automatic conversion is done when the value of this parameter is changed).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (pu)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7052</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>pu</td><td></td></tr>
<tr><td>1</td><td>m</td><td></td></tr>
<tr><td>2</td><td>mm</td><td>Millimeter.</td></tr>
<tr><td>3</td><td>inc</td><td>Increments.</td></tr>
<tr><td>4</td><td>°</td><td>Degrees.</td></tr>
<tr><td>5</td><td>rad</td><td>Radian.</td></tr>
<tr><td>6</td><td>%</td><td>Percent.</td></tr>
<tr><td>7</td><td>qc</td><td>Quad count.</td></tr>
</table>
</div>

## 8.7.13.5 Group 5.13.5 Limit handling/Protection

### P 5.13.5.1 Position Error Window

Set window for maximum tolerated position error (difference between demanded and actual position).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>772</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.13.5.2 Position Error Delay

Set the time where the actual position error must be outside the position error window before the position error response is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100.00</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 16777216000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>773</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.13.5.3 Position Error Response

Select the reaction of the drive when the actual position error is outside the position error window for the position error delay time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ignore)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>774</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-277"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Ignore</td><td></td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>17</td><td>Fault, Ramp down to stop</td><td></td></tr>
</table>
</div>

### P 5.13.5.4 Min. Position Limit

Set the minimum position limit. Minimum position limit and maximum position limit define the allowed range of movement in linearaxis mode and the rotary range in rotary-axis mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-100000</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>766</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.13.5.5 Max. Position Limit

Set the maximum position limit. Minimum position limit and maximum position limit define the allowed range of movement in linearaxis mode and the rotary range in rotary-axis mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100000</td><td><strong>Parameter Type:</strong></td><td>Range (\* — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>767</td><td><strong>Unit:</strong></td><td>CustomPositionUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.13.5.6 Position Limit Response

Select the reaction of the drive when exceeding the configured position limits. This reaction applies for linear-axis mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>777</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>16</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

### P 5.13.5.7 Negative Limit Switch Inverted Input

Select a digital input for the inverted negative limit switch.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>841</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

<span id="page-278"></span>

### P 5.13.5.8 Positive Limit Switch Inverted Input

Select a digital input for the inverted positive limit switch.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>842</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.13.5.9 Limit Switch Response

Select the reaction of the drive when a limit switch is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>7 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>843</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>1</td><td>Ramp down to stand still Warning</td><td>Ramp to stop with a warning (position control remains active with zero speed after ramp down).</td></tr>
<tr><td>2</td><td>Ramp Stop with Warning</td><td>Ramp to stop and coast with a warning (coast after ramp down).</td></tr>
<tr><td>3</td><td>Ramp stop with Fault</td><td>Ramp to stop with a fault (fault after ramp down).</td></tr>
<tr><td>4</td><td>Quick stop with Warning</td><td>Quick stop and coast with a warning (coast after quick stop).</td></tr>
<tr><td>5</td><td>Quick stop with Fault</td><td>Quick stop with a fault (fault after quick stop).</td></tr>
<tr><td>6</td><td>Coast with Warning</td><td>Drive coasts, shows a warning, no reset required.</td></tr>
<tr><td>7</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>
