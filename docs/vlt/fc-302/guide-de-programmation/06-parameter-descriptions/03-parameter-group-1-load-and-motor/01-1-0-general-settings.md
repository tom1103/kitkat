# 6.3.1 1-0* General Settings

Define whether the drive operates in speed mode or torque mode, and whether the internal PID control should be active or not.

NOTE:

The following parameters are only available in FC 302:

- Parameter 1-02 Flux Motor Feedback Source

- Parameter 1-07 Motor Angle Offset Adjust

### 1-00 Configuration Mode

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the application control principle to be used when a remote reference (that is via analog input or fieldbus) is active. A remote reference can only be active when parameter 3-13 Reference Site is set to [0] Linked to Hand/Auto or [1] Remote.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Speed open loop|Enables speed control (without feedback signal from motor) with<br>automatic slip compensation for almost constant speed at varying<br>loads. Compensations are active, but can be disabled in parameter<br>group1-** Load and Motor. Set the speed control parameters in<br>parameter group7-0* Speed PID Ctrl.|
|[1]|Speed closed loop|Enables speed closed-loop control with feedback. Obtain full<br>holding torque at 0 RPM. For increased speed accuracy, provide<br>a feedback signal and set the speed PID control. Set the speed<br>control parameters in parameter group7-0* Speed PID Ctrl.|
|[2]|Torque|NOTE:This option is only available in FC 302.|
|||Enables torque closed-loop control with feedback. Only possible<br>when parameter1-01 Motor Control Principleis set to[3] Flux w/<br>motor feedb.|
|[3]|Process|Enables the use of process control in the drive. Set the process<br>control parameters in parameter groups7-2* Process Ctrl. Feedb.<br>and7-3* Process PID Ctrl.|
|[4]|Torque open loop|Enables the use of torque open-loop mode (parameter1-01 Motor<br>Control Principle). Set the torque PID parameters in parameter<br>group7-1* Torque PI Control.|

<span id="page-77"></span>

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[5]|Wobble|Enables the wobble functionality in parameter 30-00 Wobble<br>Mode to parameter 30-19 Wobble Delta Freq. Scaled .|||
|[6]|Surface winder|Enables the surface winder control-specific parameters in<br>parameter groups 7-2* Process Ctrl. Feedb. and 7-3* Process PID<br>Ctrl .|||
|[7]|Extended PID speed OL|Specific parameters in parameter groups 7-2* Process Ctrl. Feedb.<br>to 7-5* Ext. Process PID Ctrl .|||
|[8]|Extended PID speed CL|Specific parameters in parameter groups 7-2* Process Ctrl. Feedb.<br>to 7-5* Ext. Process PID Ctrl .|||
|[9]|Positioning|version 48.0X or newer.<br>Activates positioning mode.|NOTE: This option is only available in FC 302 with IMC software||
|[10]|Synchronization|version 48.0X or newer.<br>Activates synchronization mode.|NOTE: This option is only available in FC 302 with IMC software||
|[11]|Cyclic sync. position|version 48.8X or newer.<br>Activates cyclic synchronous position mode.|NOTE: This option is only available in FC 302 with IMC software||
|[12]|Cyclic sync. velocity|version 48.8X or newer.<br>Activates cyclic synchronous velocity mode.|NOTE: This option is only available in FC 302 with IMC software||
|[15]|Mode of operation DS402|version 48.8X or newer.<br>DS 402 operation modes are selected by parameter 1-09 Mode<br>of Operation . With this selection, parameter 8-10 Control Word<br>Profile is automatically set to [7] CANopen DSP 402 and the<br>control word bits are used according to the DS 402 profile based<br>on the selection in parameter 1-09 Mode of Operation .|NOTE: This option is only available in FC 302 with IMC software||

### 1-01 Motor Control Principle

|**Defualt value:**|–|**Parameter type:**||Option|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**||–|
|**Data type:**|Uint8|**Change during operation:**||False|

Select which motor control principle to employ. The best shaft performance is achieved by using either flux vector control modes [2] Flux sensorless or [3] Flux w/motor feedb.

<span id="page-78"></span>

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[0]|U/f|Special motor mode, for parallel-connected motors in special<br>motor applications. When U/f is selected, the characteristic<br>of the control principle can be edited in parameter 1-55 U/f<br>Characteristic - U and parameter 1-56 U/f Characteristic - F .|||
|[1]|VVC+|Voltage vector control principle is suitable for most applications.<br>The main benefit of VVC+ operation is that it uses a robust motor<br>model.|||
|[2]|Flux sensorless|Flux vector control without encoder feedback, for simple<br>installation and robustness against sudden load changes.|NOTE: This option is only available in FC 302.||
|[3]|Flux w/motor feedb|High accuracy speed and torque control, suitable for the most<br>demanding applications.|NOTE: This option is only available in FC 302.||

1-02 Flux Motor Feedback Source

|**Default value:**|[1] 24V encoder 32/33|**Parameter type:**||Option|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**||–|
|**Data type:**|Uint8|**Change during operation:**||False|

NOTE: This parameter cannot be adjusted while the motor is running.

NOTE: Options [12] MCB 102 Absolute and [13] 24V encoder 27/29 are only available in FC 302 with IMC software version 48.3X or newer.

Select the source of the feedback for flux closed-loop motor control. Set parameter 1-01 Motor Control Principle to [3] Flux with motor feedback option. The feedback device is typically mounted directly on the motor shaft. The feedback device can also be mounted in the application, provided that the gear ratio between motor and encoder is fixed and accurate. Configure the gear ratio between motor and encoder in parameter 7-94 Position PI Feedback Scale Numerator and parameter 7-95 Position PI Feedback Scale Denominator without any rounding error.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|24V encoder 32/33|Single signal generated from 24 V High Threshold Logic (HTL)<br>encoder connected to terminals 32 and 33. Configure the 24 V<br>encoder interface in parameter group5.7* 24 V Encoder Input.<br>Program terminals 32/33 to[0] No operation.|
|[2]|MCB 102|This option is only available for VLT® Encoder Option MCB 102.<br>Configure the encoder interface in parameter groups17-0*<br>Encoder Interface,17-1* Inc. Enc. Interface, and17-2* Abs. Enc.<br>Interface.|
|[3]|MCB 103|This option is only available for VLT® Resolver Option MCB 103.<br>Configure the resolver interface in parameter group17-5*<br>Resolver Interface.|

<span id="page-79"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[4]|MCO Encoder 1 X56|The MCO encoder 1 X56 is only available with motion control<br>options MCO 305, MCO 350 and MCO 351. Configure the encoder<br>interface in parameter group 32-3* Encoder 1 .||
|[5]|MCO Encoder 2 X55|The MCO encoder 1 X56 is only available with motion control<br>options MCO 305, MCO 350 and MCO 351. Configure the encoder<br>interface in parameter group 32-0* Encoder 2 .||
|[6]|Analog input 53|||
|[7]|Analog input 54|||
|[8]|Frequency input 29|||
|[9]|Frequency input 33|||
|[11]|MCB 15X|||
|[12]|MCB 102 Absolute|The option is only available for VLT® Encoder Option MCB 102<br>with version 4.00 and higher and when parameter 17-00 Encoders<br>Connected is set to [1] Two Encoders .||
|[13]|24V encoder 27/29|Single-signal HTL encoder connected to digital inputs 27 and 29.<br>24 V encoder is configured in parameter group 5.7* 24V Encoder<br>Input . Program terminals 27/29 to [0] No operation .||
|[20]|None|||

### 1-03 Torque Characteristics

|**Default value:**|[0] Constant torque|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter cannot be adjusted while the motor is running.

Select the torque characteristic required. VT and AEO are both energy-saving operations.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Constant torque|Motor shaft output provides constant torque under variable speed<br>control.|
|[1]|Variable torque|Motor shaft output provides variable torque under variable speed<br>control. Set the variable torque level in parameter14-40 VT Level.|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Speed open loop|This selection controls the motor speed from 0 to maximum<br>speed.|
|[1]|Speed closed loop||
|[2]*|As mode par. 1-00|This selection controls the motor speed from minimum to<br>maximum reference.|
|[4]|Positioning||

### 1-06 Clockwise Direction

|**Default value:**|[0] Normal|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

This parameter defines the term clockwise corresponding to the LCP direction arrow. Used for easy change of direction of shaft rotation without swapping motor wires.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Normal|The motor shaft turns in clockwise direction when the drive is<br>connected U⇨U, V⇨V, and W⇨W to the motor.|
|[1]|Inverse|The motor shaft turns in counterclockwise direction when the<br>drive is connected U⇨U, V⇨V, and W⇨W to the motor.|
|[2]|Inverse all|Inverts motor direction, feedback direction, and angle offset on|
|||PM motor.|

### 1-07 Motor Angle Offset Adjust

|**Default value:**|[0] Manual|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter is only valid in the combination of a PM motor with feedback.

<span id="page-82"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Manual|The functionality of this option depends on the type of the<br>feedback device. This option sets the drive to use the motor angle<br>offset entered in parameter1-41 Motor Angle Offset, if an absolute<br>feedback device is used. If an incremental feedback device is<br>selected, the drive automatically adjusts the motor angle offset on<br>the 1st start after power-up, or when the motor data is changed.|
|[1]|Auto|The drive adjusts the motor angle offset automatically on the<br>1st start after power-up, or when the motor data is changed no<br>matter what feedback device is selected. This means that the<br>options[1] Manualand[2] Autoare identical for the incremental<br>encoder.|
|[2]|Auto every start|The drive adjusts the motor angle offset automatically on every<br>start, or when the motor data is changed.|
|[3]|Off|Selecting this option turns the automatic offset adjustment off.|
|[4]|Once with store|This option updates parameter1-41 Motor Angle Offset<br>automatically when the angle value is 0. This option is valid only<br>for absolute feedback devices. The function uses rotor detection<br>and then applies DC hold to make the offset adjustment more<br>accurate.|
|[5]|Auto Every Start & Run|Rotor angle offset is adjusted at every start and when reducing<br>speed below parameter1-53 Model Shift Frequency. Motor control<br>is sensorless above parameter1-53 Model Shift Frequencyusing<br>the estimated rotor position as feedback. Below parameter1-53<br>Model Shift Frequencythe encoder is used as feedback.|
|[6]|Auto first start & run|See the descriptions of[1] Autoand[5] Auto every start & run.|
|[7]|Manual & run|See the descriptions of[0] Manualand[5] Auto every start & run.|

1-09 Mode of Operation

|**Default value:**|[0] No mode change|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|NOTE: This parameter is only available with software version 48.8X and newer.||||

Select mode of operation according to CANopen DS402. This parameter is only active when parameter 1-00 Configuration Mode is set to [15] Mode of operation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No mode change|No mode of operation selected. Active mode of operation is|
|||velocity mode.|
|[1]|Profile position mode|Basic positioning mode where the drive profile generator<br>calculates the speed profile based on set target position, speed|
|||and ramps.|
|[2]|Velocity mode (vl)|Basic speed mode using the set speed and ramps.|

![](../../_img/p0082-06.png){width=701px}

<span id="page-83"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[6]|Homing mode|Activates the homing function selected in parameter17-80<br>Homing Function.|
|[8]|Cyclic sync position mode|The drive controls the position based on cyclic position reference<br>from an external controller. Speed/ramp profile must be<br>calculated/handled by the external controller.|
|[9]|Cyclic sync velocity mode|The drive controls the speed based on cyclic speed reference from<br>an external controller. Acceleration/deceleration must be handled<br>by the external controller.|
|[249]|Gear mode|The drive is synchronizing to the provided master positions using<br>the set gear ratio.|
|[250]|Cam mode|The drive is synchronizing to the provided master positions<br>according to the set Cam table.|
