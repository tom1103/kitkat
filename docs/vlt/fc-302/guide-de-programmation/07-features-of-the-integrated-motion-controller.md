# 7 Features of the Integrated Motion Controller

## 7.1 Introduction to IMC

NOTE: The integrated motion control is only available with special IMC software version 48.XX. To order the drive with the IMC software, use the type code with software release version S067.

The integrated motion controller (IMC) enables position control with all motor control principles and motor types with and without feedback.

To activate the IMC functionality, select _[9] Positioning_ or _[10] Synchronization_ in parameter 1-00 Configuration Mode. IMC enables the following functions:

- Positioning: Absolute, relative, and touch probe.

- Homing.

- Position synchronization.

- Virtual master.

Position control in both positioning and synchronization modes can be either sensorless or with feedback. In the sensorless control principle, the motor angle calculated by the motor controller is used as feedback. In the closed-loop control principle, VLT® AutomationDrive FC 302 supports most standard incremental encoders, absolute encoders, and resolvers. The position controller can handle both linear and rotary systems. The controller can scale positions to any relevant physical unit such as mm or degrees.

## 7.2 Positioning, Homing, and Synchronization

### 7.2.1 Positioning

The drive supports relative positioning and absolute positioning. A positioning command requires 3 inputs:

- Target position.

- Speed reference.

- Ramp times.

The 3 inputs can come from various sources, see Figure 101.

<span id="page-800"></span>

![](_img/p0800-01.png){width=682px}

**Figure 101: Positioning References**

In each control cycle (1 ms), the profile generator calculates position, speed, and acceleration required to do the specified movement. The outputs from the profile generator are used for the position and speed controller.

### 7.2.2 Homing

Homing is required for creating a reference to the physical machine position in closed-loop control principle with incremental encoder or in sensorless control principle. IMC supports various homing functions with or without a homing sensor. Select the homing function in parameter 17-80 Homing Function. After selecting a homing function, complete homing before executing absolute positioning.

### 7.2.3 Synchronization

In synchronization mode, the drive follows the position of a master signal. The master signal and the offset between the master and the follower are handled as shown in Figure 102.

<span id="page-801"></span>

![](_img/p0801-01.png){width=682px}

**Figure 102: Synchronization References**

In each control cycle (1 ms), the profile generator calculates position, speed, and acceleration required to do the specified movement. The outputs from the profile generator are used as inputs for the position and speed controller.

### 7.2.4 Fieldbus References

Fieldbus references for speed and position are set via the process data (PCD) configuration as shown in the example:

![](_img/p0801-06.png){width=682px}

*Figure 103: Positioning: Default settings (PCD 1 = Fieldbus REF 1)*

**Figure 104: Positioning: PCD write configuration PCD 1 = Fieldbus REF 1, PCD 2 and 3 = Fieldbus Pos REF**

<span id="page-802"></span>

![](_img/p0802-01.png){width=682px}

**Figure 105: Synchronizing: PCD write configuration PCD 1 = Fieldbus Sync REF**

## 7.3 Control

### 7.3.1 Control Loops

In positioning and synchronization mode, 2 extra control loops control the motor in addition to the motor controller running flux control principle, sensorless, or with motor feedback. The position PI controller is the outer loop providing the setpoint for the speed PID, which provides the reference for the motor controller. For a closed loop, feedback source can be selected individually for each of 3 controllers.

For sensorless control principle, select _[0] Motor feedb. P1-02_ in the following parameters:

- Speed PID: Parameter 7-00 Speed PID Feedback Source.

- Position PI: Parameter 7-90 Position PI Feedback Source.

With this set-up, both controllers use the motor angle calculated by the motor controller. See Figure 106 for control structure and parameters affecting the control behavior.

![](_img/p0802-10.png){width=682px}

**Figure 106: Positioning and Synchronization Mode**

### 7.3.2 Control and Status Signals

IMC control and status signals are available I/O bits and fieldbus bits.

**Table 90: Control and Status Signals**

|**Name**|**Function**|**Digital**|**Control**|**Digital out-**|**Status**|
|---|---|---|---|---|---|
|||**input**<sup>(1)(1)</sup>|**word**|**put**|**word**|
|**Control signals**||||||
|Enable master offset|Activates the master offset when parameter17-93|x|x|–||
||Master Offset Selectionis set to options[0]–[5].|||||
|Start homing|Starts selected homing function.|x|x|–|–|
|Start virtual master|Starts the virtual master.|x|x|–|–|

<span id="page-803"></span>

**Table 90: Control and Status Signals -** (continued)

|**Name**|**Function**|**Digital**<br>**input**<sup>(1)(1)</sup>|**Control**<br>**word**|**Digital out-**<br>**put**|**Status**<br>**word**|
|---|---|---|---|---|---|
|Activate touch|Selects touch probe positioning mode.|x|x|–|–|
|Relative position|Selects between absolute and relative positioning.|x|x|–|–|
|Enable reference|Starts selected motion.|x|x|–|–|
|Sync. to position mode|Selects positioning in synchronizing mode.|x|x|–|–|
|Home sensor|Selects input for home sensor.|x|x|–|–|
|Home sensor inverse|Selects input for home sensor.|x|–|–|–|
|Touch sensor|Selects input for touch probe sensor.|x|x|–|–|
|Touch sensor inverse|Selects input for touch probe sensor.|x|–|–|–|
|Speed mode|Selects speed mode when parameter1-00<br>Configuration Modeis set to[9] Positioningor[10]<br>Synchronization.|x|x|–|–|
|Target inverse|Changes the sign of the set target position. For ex-<br>ample, if the set target is 1000, the activation of this<br>option changes the value to -1000.|x|x|–|–|
|**Status signals**||||||
|Reverse after ramp|Indicates the sign of speed reference after the ramp.|–|–|x|–|
|Virtual master dir.|Controls the direction of followers.|–|–|x|–|
|Homing OK|Homing is completed with the selected homing<br>function.|–|–|X|X|
|On target|Positioning: Target position reached.<br>Synchronization: Follower position aligned with<br>master position.|–|–|x|x|
|Position error|Maximum position error exceeded.|–|–|x|x|
|Position limit|A position limit is reached (parameter3-06 Minimum<br>Positionor parameter3-07 Maximum Position).|–|–|x|–|
|Touch on target|Target position is reached in touch probe position<br>mode.|–|–|x|x|
|Touch activated|Touch probe positioning active.|–|–|x|x|

_1) For best accuracy, use fast digital inputs 18, 32, and 33 for home and touch probe sensors._

When [3] FC Motion Profile is selected in parameter 8-10 Control Word Profile, the bits in the control word and the status word have the following meaning:

**Table 91: Control Word**

|**Bit**|**0**|**1**|
|---|---|---|
|0|Preset reference LSB|–|
|1|Preset reference MSB|–|
|2<sup>(1)(1)</sup>|Preset reference EXB|–|
|3|Coast stop|No coast stop|
|4|Quick stop|No quick stop|

<span id="page-804"></span>

**Table 91: Control Word -** (continued)

|**Bit**|**0**|**1**|
|---|---|---|
|5<sup>(1)</sup>|No reference|Enable reference|
|6|Ramp stop|Start|
|7|No reset|Reset|
|8|No jog|Jog|
|9<sup>(1)</sup>|Absolute|Relative|
|10|Data not valid|Data valid|
|11<sup>(1)</sup>|No homing|Start homing|
|12<sup>(1)</sup>|No touch|Activate touch|
|13|Set-up select LSB|–|
|14|Set-up select MSB|–|
|15|No reversing|Reversing|

_1) Different from [0] FC Profile. Options for bits 0–2, and 12–15 in parameter 8-14 Configurable Control Word CTW:_

- [11] Start Homing

- [12] Activate Touch Probe

- [13] Sync. to Pos. Mode

- [14] Ramp 2

- [15] Relay 1

- [16] Relay 2

- [17] Speed Mode

- [18] Start Virtual Master

- [19] Activate Master Offset

- [20] Target Inverse

- [26] Home Sensor

- [27] Touch Sensor

**Table 92: Status Word**

|**Bit**|**0**|**1**|
|---|---|---|
|0|Control not ready|Control ready|
|1|Drive not ready|Drive ready|
|2|Coasting|Enable|
|3|No error|Trip|
|4<sup>(1)(1)</sup>|Not homed|Home done|
|5|Reserved|Reserved|
|6|No error|Trip lock|
|7|No warning|Warning|
|8<sup>(1)</sup>|Not on target position|Target position reached|
|9|Local operation|Bus control|
|10|Out of frequency limit|Frequency limit OK|
|11|No operation|In operation|

<span id="page-805"></span>

VLT® AutomationDrive FC 301/FC 302 > Programming Guide > Features of the Integrated Motion Controller

**Table 92: Status Word -** (continued)

|**Bit**|**0**|**1**|
|---|---|---|
|12|Drive OK|Stopped, auto start|
|13|Voltage OK|Voltage exceeded|
|14|Torque OK|Torque exceeded|
|15|Timer OK|Timer exceeded|

_1) Different from [0] FC Profile. Options for bits 5 and 12–15 in parameter 8-13 Configurable Status Word STW:_

- [4] Position Error

- [5] Position Limit

- [6] Touch on Target

- [7] Touch Activated

<span id="page-806"></span>
