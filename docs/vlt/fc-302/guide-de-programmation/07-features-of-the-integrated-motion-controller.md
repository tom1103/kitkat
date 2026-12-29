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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Name</strong></th><th><strong>Function</strong></th><th><strong>Digital input</strong><sup>(1)(1)</sup></th><th><strong>Control word</strong></th><th><strong>Digital out-put</strong></th><th><strong>Status word</strong></th></tr>
<tr><td colspan="6"><strong>Control signals</strong></td></tr>
<tr><td>Enable master offset</td><td>Activates the master offset when parameter 17-93 Master Offset Selection is set to options [0]–[5].</td><td>x</td><td>x</td><td>–</td><td></td></tr>
<tr><td>Start homing</td><td>Starts selected homing function.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Start virtual master</td><td>Starts the virtual master.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-803"></span>

**Table 90: Control and Status Signals -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Name</strong></th><th><strong>Function</strong></th><th><strong>Digital input</strong><sup>(1)(1)</sup></th><th><strong>Control word</strong></th><th><strong>Digital out-put</strong></th><th><strong>Status word</strong></th></tr>
<tr><td>Activate touch</td><td>Selects touch probe positioning mode.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Relative position</td><td>Selects between absolute and relative positioning.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Enable reference</td><td>Starts selected motion.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Sync. to position mode</td><td>Selects positioning in synchronizing mode.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Home sensor</td><td>Selects input for home sensor.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Home sensor inverse</td><td>Selects input for home sensor.</td><td>x</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Touch sensor</td><td>Selects input for touch probe sensor.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Touch sensor inverse</td><td>Selects input for touch probe sensor.</td><td>x</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>Speed mode</td><td>Selects speed mode when parameter 1-00 Configuration Mode is set to [9] Positioning or [10] Synchronization.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td>Target inverse</td><td>Changes the sign of the set target position. For ex-ample, if the set target is 1000, the activation of this option changes the value to -1000.</td><td>x</td><td>x</td><td>–</td><td>–</td></tr>
<tr><td colspan="6"><strong>Status signals</strong></td></tr>
<tr><td>Reverse after ramp</td><td>Indicates the sign of speed reference after the ramp.</td><td>–</td><td>–</td><td>x</td><td>–</td></tr>
<tr><td>Virtual master dir.</td><td>Controls the direction of followers.</td><td>–</td><td>–</td><td>x</td><td>–</td></tr>
<tr><td>Homing OK</td><td>Homing is completed with the selected homing function.</td><td>–</td><td>–</td><td>X</td><td>X</td></tr>
<tr><td>On target</td><td>Positioning: Target position reached. Synchronization: Follower position aligned with master position.</td><td>–</td><td>–</td><td>x</td><td>x</td></tr>
<tr><td>Position error</td><td>Maximum position error exceeded.</td><td>–</td><td>–</td><td>x</td><td>x</td></tr>
<tr><td>Position limit</td><td>A position limit is reached (parameter 3-06 Minimum Positionor parameter 3-07 Maximum Position).</td><td>–</td><td>–</td><td>x</td><td>–</td></tr>
<tr><td>Touch on target</td><td>Target position is reached in touch probe position mode.</td><td>–</td><td>–</td><td>x</td><td>x</td></tr>
<tr><td>Touch activated</td><td>Touch probe positioning active.</td><td>–</td><td>–</td><td>x</td><td>x</td></tr>
</table>
</div>

_1) For best accuracy, use fast digital inputs 18, 32, and 33 for home and touch probe sensors._

When [3] FC Motion Profile is selected in parameter 8-10 Control Word Profile, the bits in the control word and the status word have the following meaning:

**Table 91: Control Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>0</td><td>Preset reference LSB</td><td>–</td></tr>
<tr><td>1</td><td>Preset reference MSB</td><td>–</td></tr>
<tr><td>2<sup>(1)(1)</sup></td><td>Preset reference EXB</td><td>–</td></tr>
<tr><td>3</td><td>Coast stop</td><td>No coast stop</td></tr>
<tr><td>4</td><td>Quick stop</td><td>No quick stop</td></tr>
</table>
</div>

<span id="page-804"></span>

**Table 91: Control Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>5<sup>(1)</sup></td><td>No reference</td><td>Enable reference</td></tr>
<tr><td>6</td><td>Ramp stop</td><td>Start</td></tr>
<tr><td>7</td><td>No reset</td><td>Reset</td></tr>
<tr><td>8</td><td>No jog</td><td>Jog</td></tr>
<tr><td>9<sup>(1)</sup></td><td>Absolute</td><td>Relative</td></tr>
<tr><td>10</td><td>Data not valid</td><td>Data valid</td></tr>
<tr><td>11<sup>(1)</sup></td><td>No homing</td><td>Start homing</td></tr>
<tr><td>12<sup>(1)</sup></td><td>No touch</td><td>Activate touch</td></tr>
<tr><td>13</td><td>Set-up select LSB</td><td>–</td></tr>
<tr><td>14</td><td>Set-up select MSB</td><td>–</td></tr>
<tr><td>15</td><td>No reversing</td><td>Reversing</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>0</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>1</td><td>Drive not ready</td><td>Drive ready</td></tr>
<tr><td>2</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>3</td><td>No error</td><td>Trip</td></tr>
<tr><td>4<sup>(1)(1)</sup></td><td>Not homed</td><td>Home done</td></tr>
<tr><td>5</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>6</td><td>No error</td><td>Trip lock</td></tr>
<tr><td>7</td><td>No warning</td><td>Warning</td></tr>
<tr><td>8<sup>(1)</sup></td><td>Not on target position</td><td>Target position reached</td></tr>
<tr><td>9</td><td>Local operation</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of frequency limit</td><td>Frequency limit OK</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td></tr>
</table>
</div>

<span id="page-805"></span>

VLT® AutomationDrive FC 301/FC 302 > Programming Guide > Features of the Integrated Motion Controller

**Table 92: Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>12</td><td>Drive OK</td><td>Stopped, auto start</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td></tr>
<tr><td>15</td><td>Timer OK</td><td>Timer exceeded</td></tr>
</table>
</div>

_1) Different from [0] FC Profile. Options for bits 5 and 12–15 in parameter 8-13 Configurable Status Word STW:_

- [4] Position Error

- [5] Position Limit

- [6] Touch on Target

- [7] Touch Activated

<span id="page-806"></span>
