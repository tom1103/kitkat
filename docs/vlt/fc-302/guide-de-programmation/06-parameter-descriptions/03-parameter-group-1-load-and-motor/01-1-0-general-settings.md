# 6.3.1 1-0* General Settings

Define whether the drive operates in speed mode or torque mode, and whether the internal PID control should be active or not.

NOTE:

The following parameters are only available in FC 302:

- Parameter 1-02 Flux Motor Feedback Source

- Parameter 1-07 Motor Angle Offset Adjust

### 1-00 Configuration Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the application control principle to be used when a remote reference (that is via analog input or fieldbus) is active. A remote reference can only be active when parameter 3-13 Reference Site is set to [0] Linked to Hand/Auto or [1] Remote.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Speed open loop</td><td>Enables speed control (without feedback signal from motor) with automatic slip compensation for almost constant speed at varying loads. Compensations are active, but can be disabled in parameter group 1-** Load and Motor. Set the speed control parameters in parameter group 7-0* Speed PID Ctrl.</td></tr>
<tr><td>[1]</td><td>Speed closed loop</td><td>Enables speed closed-loop control with feedback. Obtain full holding torque at 0 RPM. For increased speed accuracy, provide<br>a feedback signal and set the speed PID control. Set the speed control parameters in parameter group 7-0* Speed PID Ctrl.</td></tr>
<tr><td>[2]</td><td>Torque</td><td>NOTE: This option is only available in FC 302.<br>Enables torque closed-loop control with feedback. Only possible when parameter 1-01 Motor Control Principle is set to [3] Flux w/motor feedb.</td></tr>
<tr><td>[3]</td><td>Process</td><td>Enables the use of process control in the drive. Set the process control parameters in parameter groups 7-2* Process Ctrl. Feedb. and 7-3* Process PID Ctrl.</td></tr>
<tr><td>[4]</td><td>Torque open loop</td><td>Enables the use of torque open-loop mode (parameter 1-01 Motor Control Principle). Set the torque PID parameters in parameter group 7-1* Torque PI Control.</td></tr>
</table>
</div>

<span id="page-77"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>Wobble</td><td>Enables the wobble functionality in parameter 30-00 Wobble Mode to parameter 30-19 Wobble Delta Freq. Scaled.</td></tr>
<tr><td>[6]</td><td>Surface winder</td><td>Enables the surface winder control-specific parameters in parameter groups 7-2* Process Ctrl. Feedb. and 7-3* Process PID Ctrl.</td></tr>
<tr><td>[7]</td><td>Extended PID speed OL</td><td>Specific parameters in parameter groups 7-2* Process Ctrl. Feedb. to 7-5* Ext. Process PID Ctrl.</td></tr>
<tr><td>[8]</td><td>Extended PID speed CL</td><td>Specific parameters in parameter groups 7-2* Process Ctrl. Feedb. to 7-5* Ext. Process PID Ctrl.</td></tr>
<tr><td>[9]</td><td>Positioning</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Activates positioning mode.</td></tr>
<tr><td>[10]</td><td>Synchronization</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Activates synchronization mode.</td></tr>
<tr><td>[11]</td><td>Cyclic sync. position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.<br>Activates cyclic synchronous position mode.</td></tr>
<tr><td>[12]</td><td>Cyclic sync. velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.<br>Activates cyclic synchronous velocity mode.</td></tr>
<tr><td>[15]</td><td>Mode of operation DS402</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.<br>DS 402 operation modes are selected by parameter 1-09 Mode<br>of Operation. With this selection, parameter 8-10 Control Word Profile is automatically set to [7] CANopen DSP 402 and the control word bits are used according to the DS 402 profile based on the selection in parameter 1-09 Mode of Operation.</td></tr>
</table>
</div>

### 1-01 Motor Control Principle

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Defualt value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select which motor control principle to employ. The best shaft performance is achieved by using either flux vector control modes [2] Flux sensorless or [3] Flux w/motor feedb.

<span id="page-78"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>U/f</td><td>Special motor mode, for parallel-connected motors in special motor applications. When U/f is selected, the characteristic<br>of the control principle can be edited in parameter 1-55 U/f Characteristic - U and parameter 1-56 U/f Characteristic - F.</td></tr>
<tr><td>[1]</td><td>VVC+</td><td>Voltage vector control principle is suitable for most applications. The main benefit of VVC+ operation is that it uses a robust motor model.</td></tr>
<tr><td>[2]</td><td>Flux sensorless</td><td>NOTE: This option is only available in FC 302.<br>Flux vector control without encoder feedback, for simple installation and robustness against sudden load changes.</td></tr>
<tr><td>[3]</td><td>Flux w/motor feedb</td><td>NOTE: This option is only available in FC 302.<br>High accuracy speed and torque control, suitable for the most demanding applications.</td></tr>
</table>
</div>

1-02 Flux Motor Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] 24V encoder 32/33</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Options [12] MCB 102 Absolute and [13] 24V encoder 27/29 are only available in FC 302 with IMC software version 48.3X or newer.

Select the source of the feedback for flux closed-loop motor control. Set parameter 1-01 Motor Control Principle to [3] Flux with motor feedback option. The feedback device is typically mounted directly on the motor shaft. The feedback device can also be mounted in the application, provided that the gear ratio between motor and encoder is fixed and accurate. Configure the gear ratio between motor and encoder in parameter 7-94 Position PI Feedback Scale Numerator and parameter 7-95 Position PI Feedback Scale Denominator without any rounding error.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>24V encoder 32/33</td><td>Single signal generated from 24 V High Threshold Logic (HTL) encoder connected to terminals 32 and 33. Configure the 24 V encoder interface in parameter group 5.7* 24 V Encoder Input. Program terminals 32/33 to [0] No operation.</td></tr>
<tr><td>[2]</td><td>MCB 102</td><td>This option is only available for VLT® Encoder Option MCB 102. Configure the encoder interface in parameter groups 17-0* Encoder Interface, 17-1* Inc. Enc. Interface, and 17-2* Abs. Enc. Interface.</td></tr>
<tr><td>[3]</td><td>MCB 103</td><td>This option is only available for VLT® Resolver Option MCB 103. Configure the resolver interface in parameter group 17-5* Resolver Interface.</td></tr>
</table>
</div>

<span id="page-79"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>MCO Encoder 1 X56</td><td>The MCO encoder 1 X56 is only available with motion control options MCO 305, MCO 350 and MCO 351. Configure the encoder interface in parameter group 32-3* Encoder 1.</td></tr>
<tr><td>[5]</td><td>MCO Encoder 2 X55</td><td>The MCO encoder 1 X56 is only available with motion control options MCO 305, MCO 350 and MCO 351. Configure the encoder interface in parameter group 32-0* Encoder 2.</td></tr>
<tr><td>[6]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[7]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[8]</td><td>Frequency input 29</td><td></td></tr>
<tr><td>[9]</td><td>Frequency input 33</td><td></td></tr>
<tr><td>[11]</td><td>MCB 15X</td><td></td></tr>
<tr><td>[12]</td><td>MCB 102 Absolute</td><td>The option is only available for VLT® Encoder Option MCB 102 with version 4.00 and higher and when parameter 17-00 Encoders Connected is set to [1] Two Encoders.</td></tr>
<tr><td>[13]</td><td>24V encoder 27/29</td><td>Single-signal HTL encoder connected to digital inputs 27 and 29. 24 V encoder is configured in parameter group 5.7* 24V Encoder Input. Program terminals 27/29 to [0] No operation.</td></tr>
<tr><td>[20]</td><td>None</td><td></td></tr>
</table>
</div>

### 1-03 Torque Characteristics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Constant torque</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Select the torque characteristic required. VT and AEO are both energy-saving operations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Constant torque</td><td>Motor shaft output provides constant torque under variable speed control.</td></tr>
<tr><td>[1]</td><td>Variable torque</td><td>Motor shaft output provides variable torque under variable speed control. Set the variable torque level in parameter 14-40 VT Level.</td></tr>
</table>
</div>

<span id="page-80"></span>

|**Option**<br>**Name**|**Description**|
|---|---|
|[2]<br>Auto energy optim.|Automatically optimizes energy consumption by minimizing<br>magnetization and frequency via parameter14-41 AEO Minimum<br>Magnetisationand parameter14-42 Minimum AEO Frequency.|
|[5]<br>Constant power|The function provides a constant power in the field weakening<br>area. The torque shape of motor mode is used as a limit in the<br>generator mode. This is done to limit the power in generator<br>mode that otherwise becomes considerably larger than in motor<br>mode, due to the high DC-link voltage available in generator<br>mode.|
||ωnom<br>2ωnom<br>ω [rad/S]<br>P[W]<br>e30bb655.11<br>T[Nm]<br>P<br>T<br>Pnom<br>Tnom<br>**Figure 31: Relationship with Constant Power**|
|1-04 Overload Mode||
|**Default value:**<br>–|**Parameter type:**<br>Option|
|**Setup:**<br>All setups|**Conversion index:**<br>–|
|**Data type:**<br>Uint8|**Change during operation:**<br>False|
|NOTE: This parameter cannot be adjusted while the motor is running.||

Use this parameter to configure the drive for either high or normal overload. When selecting the drive size, always review the technical data in the operating guide or the design guide to know the available output current.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|High torque|Allows up to 160% overtorque.|
|[1]|Normal torque|For oversized motor. Allows up to 110% overtorque.|
|1-05 Local Mode|Configuration||
|**Default value:**|[2] As mode par. 1-00|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

<span id="page-81"></span>

Select which application configuration mode (parameter 1-00 Configuration Mode), that is application control principle, to use when a local (LCP) reference is active. A local reference can be active only when parameter 3-13 Reference Site is set to [0] Linked to Hand/Auto or [2] Local. By default the local reference is active in hand-on mode only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Speed open loop</td><td>This selection controls the motor speed from 0 to maximum speed.</td></tr>
<tr><td>[1]</td><td>Speed closed loop</td><td></td></tr>
<tr><td>[2]*</td><td>As mode par. 1-00</td><td>This selection controls the motor speed from minimum to maximum reference.</td></tr>
<tr><td>[4]</td><td>Positioning</td><td></td></tr>
</table>
</div>

### 1-06 Clockwise Direction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

This parameter defines the term clockwise corresponding to the LCP direction arrow. Used for easy change of direction of shaft rotation without swapping motor wires.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td>The motor shaft turns in clockwise direction when the drive is connected U⇨U, V⇨V, and W⇨W to the motor.</td></tr>
<tr><td>[1]</td><td>Inverse</td><td>The motor shaft turns in counterclockwise direction when the drive is connected U⇨U, V⇨V, and W⇨W to the motor.</td></tr>
<tr><td>[2]</td><td>Inverse all</td><td>Inverts motor direction, feedback direction, and angle offset on PM motor.</td></tr>
</table>
</div>

### 1-07 Motor Angle Offset Adjust

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Manual</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only valid in the combination of a PM motor with feedback.

<span id="page-82"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Manual</td><td>The functionality of this option depends on the type of the feedback device. This option sets the drive to use the motor angle offset entered in parameter 1-41 Motor Angle Offset, if an absolute feedback device is used. If an incremental feedback device is selected, the drive automatically adjusts the motor angle offset on the 1st start after power-up, or when the motor data is changed.</td></tr>
<tr><td>[1]</td><td>Auto</td><td>The drive adjusts the motor angle offset automatically on the<br>1st start after power-up, or when the motor data is changed no matter what feedback device is selected. This means that the options [1] Manual and [2] Auto are identical for the incremental encoder.</td></tr>
<tr><td>[2]</td><td>Auto every start</td><td>The drive adjusts the motor angle offset automatically on every start, or when the motor data is changed.</td></tr>
<tr><td>[3]</td><td>Off</td><td>Selecting this option turns the automatic offset adjustment off.</td></tr>
<tr><td>[4]</td><td>Once with store</td><td>This option updates parameter 1-41 Motor Angle Offset automatically when the angle value is 0. This option is valid only for absolute feedback devices. The function uses rotor detection and then applies DC hold to make the offset adjustment more accurate.</td></tr>
<tr><td>[5]</td><td>Auto Every Start &amp; Run</td><td>Rotor angle offset is adjusted at every start and when reducing speed below parameter 1-53 Model Shift Frequency. Motor control is sensorless above parameter 1-53 Model Shift Frequency using the estimated rotor position as feedback. Below parameter 1-53 Model Shift Frequency the encoder is used as feedback.</td></tr>
<tr><td>[6]</td><td>Auto first start &amp; run</td><td>See the descriptions of [1] Auto and [5] Auto every start &amp; run.</td></tr>
<tr><td>[7]</td><td>Manual &amp; run</td><td>See the descriptions of [0] Manual and [5] Auto every start &amp; run.</td></tr>
</table>
</div>

1-09 Mode of Operation

|**Default value:**|[0] No mode change|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|NOTE: This parameter is only available with software version 48.8X and newer.||||

Select mode of operation according to CANopen DS402. This parameter is only active when parameter 1-00 Configuration Mode is set to [15] Mode of operation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No mode change</td><td>No mode of operation selected. Active mode of operation is velocity mode.</td></tr>
<tr><td>[1]</td><td>Profile position mode</td><td>Basic positioning mode where the drive profile generator calculates the speed profile based on set target position, speed and ramps.</td></tr>
<tr><td>[2]</td><td>Velocity mode (vl)</td><td>Basic speed mode using the set speed and ramps.</td></tr>
</table>
</div>

![](../../_img/p0082-06.png){width=701px}

<span id="page-83"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Homing mode</td><td>Activates the homing function selected in parameter 17-80 Homing Function.</td></tr>
<tr><td>[8]</td><td>Cyclic sync position mode</td><td>The drive controls the position based on cyclic position reference from an external controller. Speed/ramp profile must be calculated/handled by the external controller.</td></tr>
<tr><td>[9]</td><td>Cyclic sync velocity mode</td><td>The drive controls the speed based on cyclic speed reference from an external controller. Acceleration/deceleration must be handled by the external controller.</td></tr>
<tr><td>[249]</td><td>Gear mode</td><td>The drive is synchronizing to the provided master positions using the set gear ratio.</td></tr>
<tr><td>[250]</td><td>Cam mode</td><td>The drive is synchronizing to the provided master positions according to the set Cam table.</td></tr>
</table>
</div>
