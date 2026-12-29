# 6 Position Control and Motion Features

## 6.1 Motion Application Overview

The Motion application enables position control with all motor control principles and motor types supported by iC7-Automation.

The following main functions are included in the Motion application:

- Basic functions

- Speed control

- Torque control

- Position control for both linear and rotary systems, including scaling of position unit and limit handling

- Positioning mode with relative, absolute, and touch probe positioning

- Gear mode for the synchronizing of 2 or more shafts

- Homing for defining the machine zero point

- Superimposed movement: Positioning on top of any underlying movement

- Touch probe handling including measurement of distance between sensors

- Bumpless switching of control mode while running

## 6.2 Position Control

### 6.2.1 Position Control Overview

This chapter describes the control configurations, position controller, position scaling, and limit handling, which is the basis for various motion control modes such as Positioning and Gear mode.

### 6.2.2 Control Configurations

iC7-Automation supports multiple configurations for motor, speed, and position control, with and without feedback enabling adaptation, to most applications. The following illustrations show the possible configurations for position control:

![](_img/p0053-20.png){width=682px}

**Figure 56: Control Configuration in U/f Motor Control**

<span id="page-54"></span>

![](_img/p0054-01.png){width=682px}

*Figure 57: Control Configuration in VVC+ Motor Control*

**Figure 58: Control Configuration in FVC+ Motor Control**

### 6.2.3 Control Loop

Position control is always closed-loop control. It can be either sensorless, or with physical feedback using an encoder or resolver. In sensorless mode, the motor rotor angle, estimated by the motor controller, is used as feedback for the position controller. The Encoder/ Resolver Option OC7M0 can be used to connect various encoder/resolver types as physical position feedback.

<span id="page-55"></span>

The position controller, in combination with speed feedforward, provides a speed reference for controlling the motor. Handling of the speed reference depends on how the speed and motor control is configured. The following illustrations show examples of the control structure and related parameters:

![](_img/p0055-02.png){width=682px}

**Figure 59: Control Loop in FVC+ Mode with Speed PI Controller**

### 6.2.4 Position Feedback and the Actual Position

The position feedback source is selected with parameter 5.13.2.1 Position Feedback Source, and it can be the same as the speed or motor feedback source, or a separate source.

The position feedback can be relative or absolute. Relative means that only position changes are tracked, and absolute means that absolute position values are continuously received as feedback.

Position feedback is always relative in sensorless mode or when using an incremental encoder or resolver, and absolute when using an absolute encoder.

### 6.2.5 Linear Versus Rotary Axis

The axis mode defines how the actual position is handled. The mode can be linear or rotary. The mode is selected with parameter 5.13.4.1 Axis Mode.

- In linear mode, the maximum position range is -2147483648 to +2147483647. Within this range, software position limits can be defined with configurable behavior. For more information, see “Software Position Limits”.

![](_img/p0055-11.png){width=661px}

**Figure 60: Linear Mode Example**

- In rotary mode, the position range is defined with parameters 5.13.5.4 Min. Position Limit and 5.13.5.5 Max. Position Limit. When reaching 1 of the limits, the value automatically wraps around to the other limit.

<span id="page-56"></span>

![](_img/p0056-01.png){width=661px}

**Figure 61: Rotary Example**

### 6.2.6 Position Recovery

When position recovery is activated with parameter 5.13.4.2 Position Recovery at Power-up, the actual position (Parameter 5.13.1.2 Actual Position) is saved at power-down, and the saved position value is used to recover the actual position at power-up. The recovery process depends on the feedback type with closed-loop control, as described in the following table:

**Table 11: Position Recovery**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Feedback type</strong></th><th><strong>Actual position after power-up when</strong> Position recovery <strong>is set to</strong> disabled</th><th><strong>Actual position after power-up when</strong> Position recovery <strong>is set to</strong> enabled</th><th><strong>Description</strong></th></tr>
<tr><td>Sensorless</td><td>0</td><td>Position value saved at power-down</td><td rowspan="2">Position recovery can be used to skip a new homing opera-tion after each power cycle, pro-vided there is no movement while power is off.</td></tr>
<tr><td>Incremental encoder</td><td>0</td><td>Position value saved at power-down</td></tr>
</table>
</div>

<span id="page-57"></span>

**Table 11: Position Recovery -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Feedback type</strong></th><th><strong>Actual position after power-up when</strong> Position recovery <strong>is set to</strong> disabled</th><th><strong>Actual position after power-up when</strong> Position recovery <strong>is set to</strong> enabled</th><th><strong>Description</strong></th></tr>
<tr><td>Resolver</td><td>Position value based on the analog value from the resolver. The analog value from the re-solver represents the absolute position/angle within 1 pole pair of the resolver.</td><td>Position value saved at power-down, combined with the posi-tion value from the resolver.</td><td>Position recovery can be used to skip a new homing opera-tion after each power cycle, pro-vided there is only movement within +/- half a pole pair of the resolver while the power is off.</td></tr>
<tr><td>Absolute encoder</td><td>Absolute position read from the encoder in position units. NOTE: An offset by homing is lost after a power cycle.</td><td>Absolute position read from the encoder, combined with the position value saved at power-down.<br>In addition, offset by homing is retained.</td><td>Position recovery can be used to skip a new homing operation after each power cycle when operating past the encoder range, provided there is only movement within +/- half the encoder range while the power is off.<br>Example:<br>With a single-turn encoder, the drive tracks the number of ro-tations while the encoder only provides the absolute position within 1 rotation. At power-down the actual position is stored, and at the next power-up the actual position is recov-ered using the stored number of rotations combined with the absolute position within 1 ro-tation that is read from the en-coder.</td></tr>
</table>
</div>

### 6.2.7 Unit Scaling

Position values for settings and readouts can be scaled to any physical value relevant for the application. The scaling is done relative to 1 motor rotation and the default is 360° per motor rotation. To avoid rounding errors, the scaling factor is set as a fraction with 2 parameters, 5.13.4.4 Position Unit Numerator and 5.13.4.5 Position Unit Denominator.

The scaling factors are found by calculating or measuring how far the machine part is moving per motor rotation in the required unit. Measuring is typically not 100% accurate. It is often an advantage for readout resolution to scale the position units with a higher resolution than what is required for positioning accuracy. For example, scaling to 10th of a millimeter when an accuracy of 1 mm is required.

The following examples show how to calculate the scaling factors:

##### Example 1

A linear belt drive with pulley wheel is directly connected to the motor. The pulley wheel has 32 teeth, and the timing belt pitch is 10 mm.

Linear movement per motor revolution is 32 x 10 = 320 mm.

<span id="page-58"></span>

For position values in millimeters, set parameter 5.13.4.4 Position Unit Numerator to 320 and parameter 5.13.4.5 Position Unit Denominator to 1.

##### Example 2

A linear belt drive using a VLT® OneGearDrive (OGD) with a gear ratio of 14.13 is driving the pulley wheel. The pulley wheel has 32 teeth and the timing belt pitch is 10 mm. 14.13 is a rounded value, the actual gear ratio of this 2-stage gear is 43/7 for stage 1 and 46/20 for stage 2. Without making rounding errors, the resulting ratio is (43*46) : (7*20) = 1978 : 140 = 989 : 70.

The linear movement is 70*32*10 = 22400 mm per 989 motor rotations.

For position values in millimeters, set parameter 5.13.4.4 Position Unit Numerator to 22400 and parameter 5.13.4.5 Position Unit Denominator to 989.

### 6.2.8 Position Monitoring

The actual position error is the difference between the demanded position and the actual position. It is continuously monitored while position control is active. The action to be taken when the maximum tolerated position error, defined by parameter 5.13.5.1 Position Error Window and 5.13.5.2 Position Error Delay, is exceeded can be selected with parameter 5.13.5.3 Position Error Response. The available actions are:

**Table 12: Position Error Actions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Action</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Ignore</td><td>The position error window is ignored.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>Fault, ramp down to stop</td><td>The drive ramps the motor down and issues a fault. The fault must be reset before operation can be resumed.</td></tr>
</table>
</div>

![](_img/p0058-10.png){width=682px}

**Figure 62: Position Monitoring**

The value of the actual position error can be read out with parameter 5.13.1.6 Actual Position Error. Exceeding the maximum tolerated position error can be signaled by a physical output or a fieldbus status word bit, defined by parameter 5.13.1.8 Max. Position Error Exceeded Output.

### 6.2.9 Software Position Limits

In linear axis mode (set by parameter 5.13.4.1 Axis Mode), parameters 5.13.5.4 Min. Position Limit and 5.13.5.5 Max. Position Limit define the allowed range of movement. In rotary axis mode, parameters 5.13.5.4 Min. Position Limit and 5.13.5.5 Max. Position Limit define the rotary position range.

Handling of the Software Position End Limits depends on the application control mode selected with parameter 5.4.2.16 Operation Mode, as described in the following sections:

<span id="page-59"></span>

##### Position control mode

Positioning commands with a target outside the allowed position range are rejected and a warning is issued. If the actual position is already outside the allowed range, positioning commands are accepted if the target is closer to or inside the allowed range. If the target is further away from the allowed range, the command is rejected.

While executing a homing procedure, the monitoring of the Software Position Limits is disabled.

##### Other control modes

In control modes such as speed, torque, and gear control, where the final target is unknown, there is no action until reaching the configured limits. The action when a software position limit is reached is defined by parameter 5.13.5.6 Position Limit Action. The available actions are:

**Table 13: Position limit actions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Action</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Disabled</td><td>The software position limits are ignored.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>Fault</td><td>The drive coasts the motor and issues a fault. The fault must be reset before operation can be resumed.</td></tr>
</table>
</div>

### 6.2.10 Hardware End Limits

It is possible to connect hardware end limit switches to the drive and configure the reaction of the drive when a hardware end limit switch is activated. Hardware end limits are active in all control modes and when a limit switch is activated, movement is only possible in the direction away from the limit switch.

NOTE: When the reaction triggers a fault, movement is only possible after resetting the fault.

Digital inputs for connecting hardware end limit switches are selected with parameters 5.13.5.7 Negative Limit Switch Input and 5.13.5.8 Positive Limit Switch Input. The drive reaction when 1 of the hardware limit switches activates is selected with parameter 5.13.5.9 Limit Switch Action. The following actions are available:

- No action

- Ramp to stop with warning (position control remains active with zero speed after ramp down)

- Ramp to stop and coast with warning (coast after ramp down)

- Ramp to stop with fault (fault after ramp down)

- Quick stop with warning (position control remains active with zero speed after quick stop)

- Quick stop and coast with warning (coast after quick stop)

- Quick stop with fault (fault after quick stop)

- Coast with warning

- Fault (coast)

When the drive hits a limit switch while executing a homing procedure, the selected action is ignored. Instead, the drive reverses direction and searches for the home sensor in the opposite direction.

## 6.3 Positioning Mode

### 6.3.1 Positioning Types

The drive offers 3 basic positioning types: Absolute, Relative, and Touch Probe. The difference between them is which reference point is used for the positioning target.

<span id="page-60"></span>

**Table 14: Positioning Types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Positioning type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Absolute positioning</td><td>Target position is relative to the defined zero point of the machine.</td></tr>
<tr><td>Relative positioning</td><td>Target position is relative to the actual position of the machine.</td></tr>
<tr><td>Touch Probe positioning</td><td>Target position is relative to the position of a signal on a digital input.</td></tr>
</table>
</div>

The following example shows the resulting target for each positioning type with a start position of 2000 and a position reference or target of 1000:

![](_img/p0060-04.png){width=682px}

**Figure 63: Positioning Types**

The default positioning type is Absolute. Relative positioning is selected by setting parameter 5.14.2.14 Relative Positioning Input to True, or to fieldbus bit or digital input for external activation. Input for starting Touch Probe positioning is selected with parameter 5.14.2.16 Touch Probe Positioning Input.

NOTE: A prerequisite for any positioning movement is that the drive is enabled and has received a start command.

##### Absolute positioning

Absolute movement is started by activating a new target with the Enable Reference signal. For absolute positioning, Enable Reference is level-triggered, meaning that when permanently set, any new position reference is used as the target right away, even if the new reference is selected before reaching the previous target. Any changes to speed reference and ramps are active right away while Enable Reference is set, also during ongoing movement. When Enable Reference is not set, any changes to position reference, speed reference, or ramps are inactive until Enable Reference is set.

With linear axis, the direction of movement depends on whether the target is behind or in front of the actual position. With rotary axis, the direction of movement is configurable with the following selections in parameter 5.14.2.17 Absolute Positioning Direction:

**Table 15: Directions of Movement with Rotary Axis**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Disable Direction Selection</td><td>Like linear axis, no crossing of minimum and maximum positions.</td></tr>
<tr><td>Positive Direction</td><td>Movement always in the positive direction, even if it means crossing the minimum or maximum po-sition.</td></tr>
</table>
</div>

<span id="page-61"></span>

**Table 15: Directions of Movement with Rotary Axis -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Shortest Way</td><td>Always takes the shortest way, even if it means crossing the minimum or maximum position.</td></tr>
<tr><td>Negative Direction</td><td>Movement always in the negative direction, even if it means crossing the minimum or maximum po-sition.</td></tr>
</table>
</div>

The arrows of the following illustration show the movement path with absolute movement from 50 to 330, 330 to 50, 150 to 210, and 210 to 150 for the different selections in a rotary system going from 0 to 360:

![](_img/p0061-04.png){width=682px}

**Figure 64: Directions of Movement with Rotary Axis**

##### Relative positioning

Relative movement is started by activating a new target with the Enable Reference signal. For relative positioning the Enable Reference signal is edge-triggered, meaning that a pulse executes a positioning command and completes it with the references active at the point of execution. Any change to the references is ignored unless activated with a new pulse. Speed reference and ramps can be changed during movement by keeping the Enable Reference signal active until the target is reached.

With relative positioning, the target position is calculated from the set distance (position reference) and a starting point, which can be selected with parameter 5.14.2.15 Relative Positioning Modeoffering the following selections:

**Table 16: Relative Positioning Modes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Additive</td><td>The additive distance is added to the current target even if the target has not been reached. The ad-ditive distance is added at every triggering of Enable Reference. As an example: Current position = 100, Position reference = 10, Enable Reference is toggled 5 times, the resulting target = 150.</td></tr>
<tr><td>Relative to demanded position</td><td>The relative distance is added to the demanded position (reference for the position controller) when Enable Reference is activated.</td></tr>
<tr><td>Relative to actual position</td><td>The relative distance is added to the actual position when Enable Reference is activated.</td></tr>
<tr><td>Relative to Touch Probe 1</td><td>The relative distance is added to the position of the latest Touch Probe 1. This selection requires that the Touch Probe 1 sensor has been detected at least once.</td></tr>
<tr><td>Relative to Touch Probe 2</td><td>The relative distance is added to the position of the latest Touch Probe 2. This selection requires that the Touch Probe 2 sensor has been detected at least once.</td></tr>
</table>
</div>

The sign of the position reference determines the direction of movement with both the linear and rotary axis. The distance of movement (position reference) can be greater than 1 rotation in rotary mode.

<span id="page-62"></span>

##### Touch probe positioning

Touch probe positioning can be used with either speed control or position control as the operation mode. In both modes, detection of the touch probe sensor triggers a positioning where the target is calculated from the position of the touch probe and parameter 5.14.2.17 Touch Probe Position Ref. Touch probe positioning uses Touch Probe 1, which is configured with parameter group 5.18.1 Touch Probe 1.

Touch probe positioning is enabled by the signal selected with parameter 5.14.2.16 Touch Probe Positioning Enable Input.

###### Speed control

Touch probe positioning is started by issuing a Start command and activating the touch probe positioning enable signal. The drive starts running in speed mode with the set speed reference until the touch probe sensor is detected. Then the drive switches to positioning mode, with the target calculated from the actual position at the touch probe sensor and the touch probe position reference set in parameter 5.14.2.17 Touch Probe Position Ref..

###### Position control

When touch probe positioning is enabled, movement is started by executing a positioning with a target beyond the expected position of the touch probe. If the touch probe is detected before reaching the set target, a new target will be calculated based on the actual position at the touch probe sensor and the touch probe position reference set in parameter 5.14.2.17 Touch Probe Position Ref.. Positioning will then continue to the new target. If the touch probe is not detected before reaching the set target, the drive will stop at the target and wait for the next command.

### 6.3.2 Profile Generator and Reference Handling

For each positioning, the drive calculates a speed profile for moving from the current position to the target, based on the selected references for position, speed, acceleration, and deceleration.

The source for the target or reference position is selected with the Position Reference parameter in the 5.5 Control Places menu group, which offers the following options: Fieldbus reference, Preset reference, Analog input 1, and Analog input 2.

The speed reference source for positioning is selected with parameters in the 5.5 Control Places menu group. Acceleration, deceleration, and jerk are configured in the menu group 5.8.6 Speed Ramps.

The profile generator calculates the demanded values for position, speed, and acceleration, which are used as references for the position of the speed controllers.

The following illustrations show an overview of the references with the different control places. The gray background of a parameter denotes a read-only parameter:

<span id="page-63"></span>

![](_img/p0063-01.png){width=682px}

**Figure 65: Position and Speed References for Positioning when the Control Place is Fieldbus, I/O, or Combined Control**

![](_img/p0063-03.png){width=682px}

**Figure 66: Position and Speed References for Positioning when the Control Place is Local Control (Control Panel)**

<span id="page-64"></span>

![](_img/p0064-01.png){width=682px}

*Figure 67: Position and Speed References for Positioning when the Control Place is PC Control (MyDrive® Insight)*

**Figure 68: Jog in Position Control**

The starting point for the calculated speed profile is based on the actual values for position, speed, and acceleration, to ensure bumpless transition when executing a position command while the drive is moving - for example, when switching from Speed or Gear mode to Position mode while running.

### 6.3.3 Control and Status Signals

Executing and controlling the positioning is done by the following control signals:

<span id="page-65"></span>

**Table 17: Control Signals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Control signals (input)</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Enable reference</td><td>Executes a positioning command and controls when new references are used depending on the position-ing type:<br><strong>Absolute positioning</strong><br>A pulse executes a positioning command and completes it with the references active at the point of execu-tion. Any change to the references is ignored unless activated with a new pulse.<br>A permanent high signal executes a positioning command, and any changes to the references are taken into account while running or after reaching the target.<br><strong>Relative positioning</strong><br>A pulse executes a positioning command and completes it with the references active at the point of execu-tion. Any change to the references is ignored unless activated with a new pulse.<br>A permanent high signal executes a positioning command once triggered by the rising edge, and any changes to the speed and acceleration references are taken into account while running. Any change to the position reference is ignored unless activated with a new pulse.</td></tr>
<tr><td>Preset selector 1, 2, and 3</td><td>Used as binary code to select between the 8 preset position references.</td></tr>
<tr><td>Relative positioning</td><td>• Low signal = Absolute positioning<br>• High signal = Relative positioning</td></tr>
<tr><td>Touch probe positioning</td><td>At edge-triggered start of touch probe positioning, the drive runs in Speed mode until the touch sensor is detected and then switches to Positioning mode.<br>Changes to speed reference are accepted until the touch sensor has been detected. Relative positioning is executed using the actual speed and position reference.</td></tr>
</table>
</div>

**NOTICE**

A prerequisite for any positioning movement is that the drive is enabled and has received a start command.

**Table 18: Status Signals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Status signal (output)</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Positioning Active</td><td>Signals that a positioning command is active. The signal is reset when the target is reached.</td></tr>
<tr><td>Positioning Target Reached</td><td>Signals that a positioning command is completed, and the target is reached with the actual position within the On Target Window. Stays active while the actual position is inside the On Target Window, or until a new target is activated.</td></tr>
</table>
</div>

## 6.4 Gear Mode

### 6.4.1 Overview of Gear Mode

This chapter describes Gear mode, including the different synchronizing types, master handling, and control/status signals. Gear mode is selected with the parameter 5.4.2.16 Operation Mode.

In Gear mode, the drive is position-controlled. The target position is given by a master signal taking the gear ratio into account, thus synchronizing the movement of the follower to the master and forming an electronic shaft.

The position of the follower can be further adjusted or displaced, relative to the master position, by superimposed positioning. Superimposed positioning can either be activated manually or automatically based on sensor signals.

The signal Start Synchronizing controls the starting and stopping of synchronization. The signal can be assigned to a digital input or set via the fieldbus control word.

<span id="page-66"></span>

### 6.4.2 Synchronization Types

There are 2 main synchronization types: position synchronizing, and marker synchronizing that has automatic correction of the master - follower relation based on sensor signals connected to digital inputs. For position synchronizing, it is possible to select the point at which the follower position is locked to the master position. For marker synchronizing, it is possible to select how the first marker correction is executed. The synchronization type and behavior is selected with parameter 5.15.3.1 Sync Mode & Start Behavior. The parameter has the following selections:

- Relative Sync At Start

- Relative Sync

- Absolute Sync

- Marker Catch Up

- Marker Sync

- Marker Slow Down

The follower speed during catch up and slow down is limited relative to the master speed with +/- the value set with parameter 5.15.3.4 Superimposed Speed Difference.

##### Relative sync at start

With Relative Sync at Start, the follower position is locked to the master position when the following 3 conditions are true:

- Operation mode is Gear Control.

- The drive in enabled and started.

- Start Synchronizing is True.

The offset between master and follower is thus locked when setting Start or Start Synchronizing, depending on the order in which they are set as shown in the following diagram:

![](_img/p0066-16.png){width=682px}

**Figure 69: Relative Sync at Start**

##### Relative sync

In Relative Sync, the follower position is locked to the master position when Start Synchronizing is set, independent of Operation mode and drive status, and the offset remains the same while Start Synchronizing is true. However, movement of the follower and actual synchronization only commences when Operation mode is set to Gear Control and the drive is started.

The offset between master and follower thus remains the same while Start Synchronizing is set, independent of drive status. This enables resynchronizing after stopping and restarting the follower drive, for example, as shown in the following diagram:

<span id="page-67"></span>

![](_img/p0067-01.png){width=682px}

**Figure 70: Relative Sync**

##### Absolute sync

In Absolute Sync, the follower position is locked to the same master position when Start Synchronizing is set. However, movement of the follower and actual synchronization only commences when Operation mode is set to Gear Control and drive is started, as shown in the following diagram:

![](_img/p0067-05.png){width=682px}

**Figure 71: Absolute Sync**

##### Marker synchronizing

The 2 touch probes can be selected as master and follower markers. The touch probe inputs must be configured in parameter groups 5.18.1 Touch Probe 1 and 5.18.2 Touch Probe 2.

When marker synchronizing is selected, the Start Synchronizing signal starts the Relative Sync mode, and the follower position is locked to the master position until the 1st pair of markers is found. At this point, the 1st alignment of the markers is done. The 1st marker alignment is done by the follower catching up or slowing down depending on the selected behavior. When synchronizing to a running master, the follower first catches up with the master. When the follower is in sync, marker correction commences with the 1st pair of markers.

The 3 start behaviors are illustrated in the following picture:

<span id="page-68"></span>

![](_img/p0068-01.png){width=682px}

**Figure 72: Marker Synchronizing Behaviors**

##### Marker validation

To make marker synchronizing more robust against noise and missing signals, it is possible to add validation of markers by defining a marker window (parameter 5.15.4.4 Marker Window) as well as the distance between 2 consecutive markers (parameter 5.15.4.3 Marker Distance). Only the 1st marker detected within the window around the distance from the previous marker is considered valid. Any marker signals outside the window, or additional marker signals inside the window, will be ignored. The 1st marker after the start of synchronizing is always considered valid. Marker correction requires a pair (master/follower) of valid markers, so if a marker is invalid no marker correction will be executed.

When both marker distance and marker window are at 0 there is no marker validation, meaning that all detected markers will be considered valid and used for correction.

When marker distance is 0, the marker window is used as the distance between master marker and follower marker, so a pair of markers is only considered valid if the distance between the 2 markers is less than the set marker window.

Marker window and distance is set in position units which are defined by parameters 5.13.4.4 Position Unit Numerator and 5.13.4.5 Position Unit Denominator.

The following illustration shows examples of valid and invalid marker pairs with and without marker distance:

![](_img/p0068-09.png){width=682px}

**Figure 73: Marker Distance and Window**

<span id="page-69"></span>

![](_img/p0069-01.png){width=682px}

**Figure 74: Marker Window**

##### Offset adjustment

The offset between master and follower can be adjusted by using superimposed movement. Superimposed movement displaces the follower relative to the master by an absolute or a relative positioning, on top of the ongoing synchronization. If marker synchronizing is selected, the superimposed movement offsets the alignment of the markers.

### 6.4.3 Gear Generator and Reference Handling

The reference for gear mode is selected with parameter 5.16.2.1 Master Source Selection. The parameter has selections device 1 and device 2, if Encoder/Resolver Option OC7M0 is installed. An overview of supported devices can be found in the _iC7 Series Functional Extension Options Operating Guide_ .

The reference or master signal is converted to follower position units by the gear ratio, which is set with parameters 5.15.3.2 Gear Ratio Numerator and 5.15.3.3 Gear Ratio Denominator. The actual master position readout in parameter 5.16.1.1 Master Position is thus in follower position units.

Based on the master position and the selected synchronizing mode and start behavior, the gear generator calculates demanded values for position, speed, and acceleration. Those values are used as references for the position and speed controllers.

In marker synchronizing, the superimposed profile generator is adding to the demanded values, modifying the master – follower offset to align the markers. For marker correction, the follower speed is limited relative to the master speed with +/- the value set with parameter 5.15.3.4 Superimposed Speed Difference.

The following image shows an overview of the synchronizing references.

![](_img/p0069-11.png){width=682px}

**Figure 75: Synchronizing references**

### 6.4.4 Control and Status

The Start Synchronizing signal is level-triggered, and synchronization is active while the signal is true. When Start Synchronizing is set to false while the drive is running, the drive ramps to standstill and maintain the position.

<span id="page-70"></span>

When starting synchronization, the follower must sometimes compensate for initial position differences between the master and follower, especially if the master is already running. In this case, the correction is done using the active ramps and the speed set in parameter 5.15.3.4 Superimposed Speed Difference, which is added to the actual master speed. This means that the maximum speed for correcting a position deviation is given by the equation:

Actual master speed x Gear ratio + Superimposed Speed Difference

The offset between master and follower can be corrected while synchronizing by using the Superimposed Movement function. For more information, see <u>6.7 Superimposed Movement.</u>

The In Sync signal is true when the position deviation between master and follower is within the tolerance specified with parameter 5.15.2.2 Synchronization Window for more than the time specified with parameter 5.15.2.3 Synchronization Window Delay.

The actual synchronizing status is shown in parameter 5.15.1.1 Synchronizing Status. The possible synchronizing states are:

- Idle

- Active

- Error

- Aborted

- In Sync

### 6.4.5 Master

The source of the master reference signal is selected with parameter 5.16.2.1 Master Source Selection. The master source can be an encoder or resolver connected as device 1 or 2 to the Encoder/Resolver Option OC7M0 or the virtual master. The master position can be set to a predefined position defined with parameter 5.16.2.3 Master Home Position and activated by the Master Home signal. The Master Home signal can be assigned to a digital input or fieldbus bit with parameter 5.16.2.2 Master Home Input.

### 6.4.6 Virtual Master

The drive can generate a virtual master signal which can be used for synchronizing several drives/motors. The master signal is distributed from the drive hosting the virtual master as a TTL encoder signal via the virtual output of the Encoder/Resolver Option OC7M0 as illustrated:

![](_img/p0070-15.png){width=236px}

![](_img/p0070-16.png){width=140px}

**Figure 76: Virtual Master**

The virtual master is:

- Speed controlled. The reference selected with parameter 5.16.2.6 Virtual Master Speed Reference Source sets the speed.

- Independent of the operation mode and status of the hosting drive.

- Started by the signal selected with parameter 5.16.2.5 Virtual Master Start Input. The signal is level triggered, meaning that TRUE = start and FALSE = stop.

<span id="page-71"></span>

- Ramping up and down using the acceleration and deceleration set by the ramp selected with parameter 5.16.2.7 Virtual Master Ramp Selection Only a linear ramp can be used.

The virtual master status is shown in parameter 5.16.1.3 Virtual Master Status. The status can be 1 of the following:

- Idle – Virtual master not started

- Active – Virtual master started and ramping up or down, but not at reference

- At Reference – Virtual master started and running at reference

Distributing the virtual master from the hosting drive requires an Encoder/Resolver option where device 2 is configured as Virtual Out with parameter 9.4.6 Interface Configuration for Device 2, and parameter 5.16.2.4 Virtual Output Source Selection is set to Virtual Master.

In the followers, Feedback Device 1 or 2 must be selected as master source with parameter 5.16.2.1 Master Source Selection.

In the hosting drive, Virtual Master can be selected directly as the master source. However, the timing of the master signal will be slightly different from the other followers. To ensure identical timing of the master signal in all followers, the virtual out (device 2) can also be connected as device 1 on the hosting drive. However, this occupies both devices on the Encoder/Resolver option.

## 6.5 Homing

### 6.5.1 Overview of Homing

The Homing function is used to define the zero point of the machine, thus creating a relation between the physical position of the machine and position values registered by the drive. Homing is needed in different situations depending on the operating mode and type of feedback.

- With sensorless operation, homing is needed after power-up and when the motor is moved while not controlled by the drive; after a fault, for example.

- With incremental feedback, homing is needed after power-up.

- If Position Recovery is enabled, homing can be skipped after power-up with sensorless or incremental encoder operation, provided there is no movement while the power is off. For more details, see <u>6.2.6 Position Recovery.</u>

- With absolute feedback, homing can be used during commissioning to define an offset for the absolute positions received from the encoder, as an alternative to physically aligning the encoder with the machine position.

NOTE: The offset is only retained at power-down if Position Recovery is enabled with parameter 5.13.2.4 Position Recovery at Power-up.

- The Homing on the fly function refreshes the home position while the drive is running, without affecting the ongoing movement. It can be used to avoid position drifting especially for induction motors in sensorless operation.

### 6.5.2 One Time Homing Methods

The drive supports several different homing methods, selectable with parameter 5.17.2.3 Home Mode:

- Home Direct

- Home on Sensor

- Home on Block

- Home on Zero Pulse

These homing functions are executed by the **Home Enable** signal, which must remain high until the selected homing function is completed. If the **Home Enable** signal is removed before home is found, the ongoing homing movement is interrupted. The source for the **Home Enable** signal is selected with parameter 5.17.2.1 Home Enable Input.

<span id="page-72"></span>

NOTE: A prerequisite for any homing movement is that the drive is in positioning mode, is enabled, and has received a start command.

It is possible to set time and distance limits for finding the home position with parameters 5.17.2.10 Home Time Limit and 5.17.2.11 Home Distance Limit. A fault occurs if home is not found within the set time or distance.

##### Home direct

Home Direct sets **Actual Position** and **Demanded Position** to the value of parameter 5.17.2.5 Home Position and the **Home Done** signal is set, meaning there is no movement of the motor.

##### Home on sensor

Home on Sensor performs a search for the home sensor connected to the input selected with parameter 5.17.2.2 Home Sensor Input, and sets **Actual Position** to the value of parameter 5.17.2.5 Home Position at the edge of the home sensor signal. The home sensor can be a separate sensor, or 1 of the Hardware End limits can be used as home sensor.

Speed, ramps, and the direction for home sensor search are configured by parameters 5.17.2.6 Home Speed, 5.17.2.8 Home Ramp Selection, and 5.17.2.4 Home Search Direction.

A 2nd home speed can be defined. It enables the drive to find the home sensor at a high speed set with parameter 5.17.2.6 Home Speed, while doing the actual home sensor detection at a lower speed, for higher accuracy, set with parameter 5.17.2.7 Home Speed Low. When parameter 5.17.2.7 Home Speed Low is set to zero (which is the default), the speed set with parameter 5.17.2.6 Home Speed is used for the entire homing procedure.

The following illustrations show different scenarios with different positions defined as home:

<span id="page-73"></span>

![](_img/p0073-01.png){width=682px}

**Figure 77: Home on Sensor Scenarios**

The illustrations show the position which is defined as Home Position, with the **Home Done** signal set. The function to be executed after finding the home position is configurable via parameter 5.17.2.12 Function after Home Found, with the following selections:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Speed Stop</td><td>Ramp down to zero speed. The stop position depends on speed reference and ramps.</td></tr>
<tr><td>Position Stop</td><td>Positioning to the target of parameter 5.17.2.13 Home Offset, relative to the Home Position.</td></tr>
</table>
</div>

##### Home on block

Home on Block enables homing without a sensor for machines that can run against an end mechanically blocking the movement. Searching for the block is done with speed, ramps, and direction configured with parameters 5.17.2.6 Home Speed, 5.17.2.8 Home Ramp Selection, and 5.17.2.4 Home Search Direction. The block is detected by using the home torque limit, set with parameter 5.17.2.9 Home Torque Limit while the motor is at standstill. Adapt the home torque limit accordingly so it will not damage the machine. **Actual Position** is set to the value of parameter 5.17.2.5 Home Position and the **Home Done** signal is set when a block is detected.

<span id="page-74"></span>

##### Home on zero pulse

Home on Zero Pulse performs a search for the zero pulse of a 3 track incremental encoder that is connected to the Encoder/Resolver Option OC7M0.

Speed, ramps, and the direction for home search are configured with parameters 5.17.2.6 Home Speed, 5.17.2.8 Home Ramp Selection, and 5.17.2.4 Home Search Direction.

When the signal is found, Home on Zero Pulse sets Actual Position and Demanded Position to the value of parameter 5.17.2.5 Home Position, and the Home Done signal is set.

### 6.5.3 Homing on the Fly

Homing on the fly adjusts _Actual Position_ and _Demanded Position_ when passing the home sensor, thus refreshing the home position while running, without affecting the ongoing movement.

Homing on the fly can be used in all operating modes as a one-time homing maneuver after power-up, instead of having to execute a separate one-time homing function before starting. Alternatively it can be used as a continuous function to avoid position drifting. Homing on the fly is activated as a background task by selecting the required function with parameter _5.17.2.15 Homing On The Fly_ . The following selections are available:

- 1st time after power-up

- 1st time after power-up (running in the positive direction)

- 1st time after power-up (running in the negative direction)

- 1st time after start

- 1st time after start (running in the positive direction)

- 1st time after start (running in the negative direction)

- 1st time after coast

- 1st time after coast (running in the positive direction)

- 1st time after coast (running in the negative direction)

- Every time

- Every time (running in the positive direction)

- Every time (running in the negative direction)

- Disabled (default)

The _Home Done_ signal is set at the first occurrence of the home sensor.

### 6.5.4 Control and Status Signals

Executing and controlling homing is done by the following control signals:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Control signal (input)</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Home Enable</td><td>Executes the selected home function and starts searching for<br>the home position, provided that the drive is enabled and has received a start command. Homing is interrupted if Home Enable is removed before finding the home position.</td></tr>
<tr><td>Home Sensor</td><td>The signal used for Home on sensor and Homing on the fly.</td></tr>
</table>
</div>

The following status signals are available for monitoring homing status:

<span id="page-75"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Status signal (output)</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Home Active</td><td>Signals that a homing procedure is active. The signal is reset when homing is done and the Home Enable signal is inactive.</td></tr>
<tr><td>Home Done</td><td>Signals that home is found. The condition for resetting the signal is selected with parameter 5.17.2.14 Reset of Home Done.</td></tr>
</table>
</div>

## 6.6 Touch Probe

### 6.6.1 Overview of Touch Probe

The Touch probe function captures the actual position at the edge of a signal on a digital input, independent of the operating mode.

2 simultaneous touch probes are supported, called Touch Probe 1 (menu group 5.18.1) and Touch Probe 2 (menu group 5.18.2). The following describes Touch probe 1 but is applicable to both as the 2 touch probes and their parameters are identical, the only difference being level 3 of the parameter index number.

The source of the touch probe signal is selected with parameter 5.18.1.2.1 Touch Probe 1 Input and it is possible to enable and disable monitoring of the touch probe by a digital input or a fieldbus control word bit, selected with parameter 5.18.1.2.2 Touch Probe 1 Enable Input.

There are 2 modes for capturing the touch probe position selected via parameter 5.18.1.2.5 Touch Probe 1 Mode:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Single Shot</td><td>After the touch probe is enabled, only the 1st occurrence of the touch probe is captured. The actual position at the occurrence of the touch probe is shown in parameter 5.18.1.1.5 Touch Probe 1 Recorded Position.</td></tr>
<tr><td>Continuous</td><td>All occurrences of the touch probe are captured while the touch probe is enabled. The actual position at the latest occurrence of the touch probe is shown in parameter 5.18.1.1.5 Touch Probe 1 Recorded Position. The number of occurrences is counted and shown in parameter 5.18.1.1.7 Touch Probe 1 Counter. The counter is automatically reset when the touch probe is enabled, but it can also be reset at any time by parameter 5.18.1.2.4 Touch Probe 1 Reset Counter.</td></tr>
</table>
</div>

The captured touch probe positions can be read out and used by an external controller, while they can be used inside the drive for Touch probe positioning, distance measurement, and marker synchronizing.

It is possible to define a position window for accepting the touch probe by defining 1st and last positions for the acceptable position area with parameters 5.18.1.2.7 Touch Probe 1 First Position and 5.18.1.2.8 Touch Probe 1 Last Position. The following illustrations show different scenarios for linear and rotary axis:

<span id="page-76"></span>

![](_img/p0076-01.png){width=643px}

**Figure 78: Touch Probe Scenarios for Linear and Rotary Axis**

### 6.6.2 Control and Status Signals

Controlling touch probes is done by the following control signals:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Control signal (input)</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Touch Probe 1 Enable</td><td>Activates monitoring and capturing of Touch Probe 1 while signal is high (level-triggered)</td></tr>
<tr><td>Touch Probe 2 Enable</td><td>Activates monitoring and capturing of Touch Probe 2 while signal is high (level-triggered)</td></tr>
<tr><td>Touch Probe 1</td><td>The signal for capturing Actual Position of Touch Probe 1, edge-triggered.</td></tr>
<tr><td>Touch Probe 2</td><td>The signal for capturing Actual Position of Touch Probe 2, edge-triggered.</td></tr>
</table>
</div>

The following status signals are available for monitoring Touch Probe status:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Status signal (output)</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Touch Probe 1 Detected</td><td>Signals that Touch Probe 1 has been detected. The signal is reset when the Touch Probe is disabled.</td></tr>
<tr><td>Touch Probe 2 Detected</td><td>Signals that Touch Probe 2 has been detected. The signal is reset when the Touch Probe is disabled.</td></tr>
<tr><td>Touch Probe 1 Active</td><td>Signals that Touch Probe 1 is enabled.</td></tr>
<tr><td>Touch Probe 2 Active</td><td>Signals that Touch Probe 2 is enabled.</td></tr>
</table>
</div>

### 6.6.3 Distance Measurement

The drive can measure the distance between 2 Touch Probe events in position units. It can be the distance between 2 separate Touch Probes or the distance between 2 instances of the same Touch Probe. The measured distance is shown in parameter 5.18.3.1.1 Touch Probe Distance, and the number of measurements is shown in parameter 5.18.3.1.3 Distance Measurement Counter. The counter is reset when the source selection is changed.

Measurement is done between 2 sources, A and B, selected with parameters 5.18.3.2.1 Selection Source A and 5.18.3.2.2 Selection Source B with the following selections:

- None

<span id="page-77"></span>

- Touch Probe 1

- Touch Probe 2

The distance is measured between source B and the latest occurrence of source A and is calculated at every occurrence of source B: Distance = [Position of source B] – [Position of source A].

The following illustrations show how the distance is measured in different scenarios:

![](_img/p0077-05.png){width=682px}

*Figure 79: Two Separate Touch Probes as Sources A and B*

**Figure 80: The Same Touch Probe as Sources A and B**

## 6.7 Superimposed Movement

Superimposed movement is positioning on top of an underlying motion in Speed mode or Gear mode, used for offsetting the position while running. Superimposed movement is controlled by a separate profile generator, which calculates a speed profile on top of the underlying movement based on distance, speed, and ramps, defined with the following parameters:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Description</strong></th></tr>
<tr><td>5.19.2.4 Superimposed Speed Difference</td><td>Sets the speed reference for the superimposed motion, which is added to the actual speed of the underlying motion.</td></tr>
<tr><td>5.19.2.5 Superimposed Distance</td><td>Sets the distance for superimposition in position units.</td></tr>
<tr><td>5.19.2.6 Superimposed Ramp Selection</td><td>Selects the set of ramp type and ramp times for the superimposed movement.</td></tr>
</table>
</div>

Superimposed movement is triggered by the signal Superimposed Start. The source for this signal is selected with parameter 5.19.2.1 Superimposed Start Input. The superimposed distance can be relative to the previous target, the actual position, or an absolute value. This is configurable via parameter 5.19.2.2 Superimposed Mode, with the following selections:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Additive to Previous Target</td><td>Distance is added to the previous superimposed target even if the target is not yet reached.</td></tr>
<tr><td>Additive to Covered Distance</td><td>Distance is added to the actual position meaning that the target of an ongoing superimposed movement is replaced by the new target.</td></tr>
<tr><td>Absolute</td><td>Distance is used as the absolute target, relative to the starting point of the first superimposed movement since the underlying movement was started.</td></tr>
</table>
</div>

The following figures illustrate the results of different superimposed movements:

<span id="page-78"></span>

![](_img/p0078-01.png){width=682px}

**Figure 81: Speed Control Superimposed Mode - Additive to Previous Target**

<span id="page-79"></span>

![](_img/p0079-01.png){width=682px}

**Figure 82: Speed Control Superimposed Mode - Additive to Covered Distance**

<span id="page-80"></span>

![](_img/p0080-01.png){width=682px}

**Figure 83: Speed Control Superimposed Mode - Absolute**

Control and status signals

Controlling superimposed movement is done by the following control signal:

![](_img/p0080-05.png){width=703px}

The following status signals are available for monitoring superimposed movement status:

<span id="page-81"></span>

iC7 Series Motion > Application Guide > Position Control and Motion Features

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Status signal (output)</strong></th><th><strong>Function</strong></th></tr>
<tr><td>Superimposed Active</td><td>Signals that superimposed movement is ongoing.</td></tr>
<tr><td>Superimposed Target Reached</td><td>Signals that the superimposed target has been reached.<br>The condition is that Superimposed Demanded Position = Superimposed Target Position.</td></tr>
</table>
</div>

<span id="page-82"></span>
