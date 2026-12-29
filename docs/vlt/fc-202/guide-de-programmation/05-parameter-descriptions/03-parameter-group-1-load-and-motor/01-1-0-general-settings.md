# 5.3.1 1-0* General Settings

Define whether the drive operates in open or closed loop.

## 1-00 Configuration Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be changed while the motor is running.

**NOTE:** When set to [3] Closed loop, the commands reversing and start reversing do not reverse the motor direction.

Select the application control principle to be used when a remote reference (that is via analog input or fieldbus) is active. A remote reference can only be active when parameter 3-13 Reference Site is set to [0] Linked to Hand/Auto or [1] Remote.

<span id="page-76"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Open loop|Motor speed is determined by applying a speed reference or by<br>setting the speed when in hand-on mode. Open loop is also used<br>if the drive is part of a closed-loop system based on an external<br>PID controller providing a speed reference signal as output.|
|[3]|Closed loop|Motor speed is determined by a reference from the built-in PID<br>controller varying the motor speed as in a closed-loop control<br>process (for example, constant pressure or flow). Configure the PID<br>controller in parameter group_20-** Feedback_or via the Function<br>Set-ups accessed by pressing [_Quick Menu_].|
|**1-01 Motor Control Principle**|||
|**Default value:**|[1] VVC+|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>False|

Select which motor control principle to employ.

**NOTE:** Flux sensorless is not available as default must be activated via a license code or ordered from factory.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|U/f|Special motor mode for parallel-connected motors in special<br>motor applications. When U/f is selected, the characteristic<br>of the control principle can be edited in parameters1-55 U/f<br>Characteristic - Uand1-56 U/f Characteristic - F.|
|[1]*|VVC+|Voltage vector control principle is suitable for most applications.<br>The main benefit of VVC+ operation is that it uses a robust motor<br>model.|
|[2]|Flux sensorless|Flux vector control without encoder feedback, for simple<br>installation and robustness against sudden load changes.|
|**1-03 Torque Characteristics**|||
|**Default value:**|–|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

**NOTE:** This parameter cannot be adjusted while the motor is running.

**NOTE:** Parameter 1-03 Torque Characteristics has no effect when parameter 1-10 Motor Construction = [1] PM, nonsalient SPM.

Select the torque characteristic required. VT and AEO are both energy-saving operations.

<span id="page-77"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Constant torque|For speed control of screw and scroll compressors. Provides<br>a voltage which is optimized for a constant torque load<br>characteristic of the motor in the entire range down to 10 Hz.|
|[1]|Variable torque|For speed control of centrifugal pumps and fans. Also to be<br>used when controlling more than 1 motor from the same drive<br>(for example, multiple condenser fans or cooling tower fans).<br>Provides a voltage which is optimized for a squared torque load<br>characteristic of the motor.|
|[2]|Auto energy optim. CT|For optimum energy-efficient speed control of screw and<br>scroll compressors. Provides a voltage which is optimized for a<br>constant torque load characteristic of the motor in the entire<br>range down to 15 Hz. In addition, the AEO feature adapts the<br>voltage exactly to the current load situation, thereby reducing<br>energy consumption and audible noise from the motor. To<br>obtain optimum performance, set the motor power factor<br>cos phi correctly. This value is set in parameter14-43 Motor<br>Cosphi. The parameter has a default value, which is automatically<br>adjusted when the motor data is programmed. These settings<br>ensure optimum motor voltage. If the motor power factor cos<br>phi requires tuning, an AMA function can be carried out using<br>parameter1-29 Automatic Motor Adaptation (AMA). It is rarely<br>necessary to adjust the motor power factor parameter manually.|
|[3]|Auto energy optim. VT|For optimum energy-efficient speed control of centrifugal pumps<br>and fans. Provides a voltage optimized for a squared torque<br>load characteristic of the motor. In addition, the AEO feature<br>adapts the voltage exactly to the current load situation, thereby<br>reducing energy consumption and audible noise from the motor.<br>To obtain optimum performance, set the motor power factor<br>cos phi correctly. This value is set in parameter14-43 Motor<br>Cosphi. The parameter has a default value and is automatically<br>adjusted when the motor data is programmed. These settings<br>ensure optimum motor voltage. If the motor power factor cos<br>phi requires tuning, an AMA function can be carried out using<br>parameter1-29 Automatic Motor Adaptation (AMA). It is rarely<br>necessary to adjust the motor power factor parameter manually.|
|**1-04 Overload Mode**|||
|**Default value:**|[1] Normal torque|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>False|
|NOTE:This parameter cannot be adjusted while the motor is running.|||

Use this parameter to configure the drive for either high or normal overload. When selecting the drive size, always review the technical data in the operating guide or the design guide to know the available output current.

<span id="page-78"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>High torque</td><td>Allows up to 160% overtorque.</td></tr>
<tr><td>[1]*</td><td>Normal torque</td><td>For oversized motor. Allows up to 110% overtorque.</td></tr>
</table>
</div>

## 1-05 Local Mode Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Open loop</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select which application configuration mode (parameter 1-00 Configuration Mode), that is application control principle, to use when a local (LCP) reference is active. A local reference can be active only when parameter 3-13 Reference Site is set to [0] Linked to Hand/Auto or [2] Local. By default the local reference is active in hand-on mode only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Open loop</td><td>This selection controls motor speed from 0 to maximum speed.</td></tr>
<tr><td>[2]</td><td>As mode par. 1-00</td><td>This selection controls motor speed from minimum to maximum reference.</td></tr>
</table>
</div>

## 1-06 Clockwise Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

This parameter defines the term clockwise corresponding to the LCP direction arrow. Used for easy change of direction of shaft rotation without swapping motor wires.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>The motor shaft turns in clockwise direction when the drive is connected U⇨U, V⇨V, and W⇨W to the motor.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>The motor shaft turns in counterclockwise direction when the drive is connected U⇨U, V⇨V, and W⇨W to the motor.</td></tr>
<tr><td>[2]</td><td>Inverse all</td><td>Inverts motor direction, feedback direction, and angle offset on PM motor.</td></tr>
</table>
</div>
