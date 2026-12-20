# 7.6 Configuration Examples for Motion Control

iC7-Automation with the Motion application offers extensive motion functionality, enabling the use of iC7-Automation in many applications requiring position control. The following application examples present the functionalities and show the required parameter settings and connections.

The basic configuration instructions for optimizing the drive for the motor and tuning speed PI and position PID are not included. The application examples show how to configure the motion features, which are independent of the selected motor control mode.

Instructions for configuring the drive for closed-loop control with feedback via a Basic I/O or Encoder/Resolver option are also not included. See the relevant documentation for more information.

The control signals can be provided by digital I/O, or any of the supported fieldbus protocols.

The following are the recommended commissioning steps:

1. Configure the motor (motor type/data and AMA)

2. Configure the feedback (if operating in closed loop)

3. Tune the speed PI and position PID, if needed (the default settings are fine for many applications)

4. Scale the position units, scale the master for synchronizing (gear ratio)

5. Configure homing, if needed (if absolute positioning in sensorless mode or a closed loop with an incremental encoder is needed)

6. Configure control signals and references

## 7.6.1 Absolute Positioning on Linear Axis with Homing On Sensor and Hardware End Limits

This example shows a configuration for absolute positioning on a linear axis with 2 different control methods:

- I/O control, where position targets and speed reference is set by preset references

- Fieldbus control using the iC Motion profile, including control word and speed/position reference

The configuration includes the following support features:

- The actual position after powering up is defined by homing on a physical sensor that is placed at position 150 mm.

- Position values are scaled to millimeters. The application is moving 37 mm per motor revolution.

- Position limits are defined with warnings if the target is outside the allowed position range of 0–500 mm.

- There are hardware end limits that issue a fault to protect the mechanics.

<span id="page-93"></span>

![](../_img/p0093-01.png){width=490px}

**Figure 88: Absolute Positioning on Linear Axis with Homing On Sensor and Hardware End Limits**

Basic configuration (common for I/O and fieldbus control)

**Table 25: Basic configuration**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.4.2.16 Operation Mode|[3] Position Control|Enable position control.|
|5.13.2.1 Position Feedback<br>Source|[0] Inherit from motor feedback<br>mode|Position feedback comes from motor control, can be sensorless or<br>a physical feedback device. Alternatively select a dedicated posi-<br>tion feedback device.|
|5.13.4.4 Position Unit Numera-<br>tor|37|Define the distance of movement per number of motor revolu-<br>tions.|
|5.13.4.5 Position Unit Denomi-<br>nator|1||
|5.13.4.6 Position Unit|[2] mm|Millimeters used as the unit for all position parameters in the con-<br>trol panel and MyDrive® Insight.|
|5.13.5.4 Min. Position Limit|0|Define the allowed range of movement.|
|5.13.5.5 Max. Position Limit|500||
|5.13.5.6 Position Limit Response|[1] Warning|Position commands with a target outside the allowed range are<br>rejected, and a warning is issued.|
|5.13.5.7 Negative Limit Switch<br>Input|[10118] Basic I/O T18 Digital In-<br>put|Connect the negative hardware limit switch to terminal 18.|
|5.13.5.8 Positive Limit Switch In-<br>put|[10117] Basic I/O T17 Digital In-<br>put|Connect the positive hardware limit switch to terminal 17.|
|5.13.5.9 Limit Switch Response|[7] Fault|Hitting one of the limit switches triggers a fault.|
|5.17.2.2 Home Sensor Input|[10116] Basic I/O T16 Digital In-<br>put|Connect the home sensor to terminal 16.|

<span id="page-94"></span>

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.17.2.3 Home Mode|[0] Home on Switch (Rising<br>Edge)||
|5.17.2.4 Home Search Direction|[1] Negative Direction||
|5.17.2.5 Home Position|150||
|5.17.2.6 Home Speed|100||
|5.8.6.2.2 Ramp 1 Accel. Time|2 s|Ramp times used for the positioning speed profile.|
|5.8.6.2.3 Ramp 1 Decel. Time|2 s||

Additional configuration for preset references and I/O control

**Table 26: Configuring I/O Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[3] I/O Control|Control signals by digital inputs.|
|5.5.5.1 Start Input|[10113] Basic I/O T13 Digital In-<br>put|Use input terminal 13 as start. The start signal magnetizes the mo-<br>tor and starts movement towards the selected target.|
|5.5.5.10 I/O Speed Reference<br>Source|[5] Preset Reference|Speed reference is set by parameter5.8.4.8 Preset Speed 1.|
|5.5.5.13 I/O Position Reference<br>Source|[5] Preset Reference|Position reference is set by the selected preset position reference.|
|5.8.4.8 Preset Speed 1|[Speed in RPM]|Set the required positioning speed.|
|5.14.2.1 Enable Reference Input|[1] True|New position references, speed references, and ramps are used<br>immediately and executed when the drive is started.|
|5.14.1.3 Positioning Target<br>Reached Output|[10102] Basic I/O Relay T2|Select relay 1 to signal that the target position is reached within<br>the window around the position reference defined by parameter<br>5.14.2.18 On-target Window.|
|5.14.2.10 Preset Position Selec-<br>tor|[0] Bit Selection|The preset position reference is selected by selector bit.|
|5.14.2.11 Preset Selector Bit 0<br>Input|[10114] Basic I/O T14 Digital In-<br>put|Use terminal 14 to select between preset position references 1<br>and 2.|
|5.14.2.2 Preset Position Ref. 1|50|Set the desired positioning targets.|
|5.14.2.3 Preset Position Ref. 2|425||
|5.17.1.3 Home Done Output|[10105] Basic I/O Relay T5|Select relay 2 to signal that the selected home function has been<br>completed.|
|5.17.2.1 Home Enable Input|[10115] Basic I/O T15 Digital In-<br>put|Use terminal 15 to execute the selected home function. The in-<br>put is level-triggered, meaning that the home procedure is inter-<br>rupted if the input is set to low.|

<span id="page-95"></span>

![](../_img/p0095-01.png){width=682px}

**Figure 89: I/O Control Connection Diagram**

Additional configuration for fieldbus control using the iC motion profile

**Table 27: Configuring Fieldbus Control**

![](../_img/p0095-05.png){width=698px}

**Figure 90: Fieldbus Control Connection Diagram**

**Table 28: iC Motion Profile Data Layout**

||**Word 1 (16 bits)**|**Word 2 (16 bits)**|**Words 3 and 4 (32 bits)**|
|---|---|---|---|
|Input to drive|Control word|Speed reference|Position reference|
|Output from drive|Status word|Actual speed|Actual position|

<span id="page-96"></span>

**Table 29: Control Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|3|Coast|0: The motor is coasted<br>1: Operation is enabled|
|5|Enable Reference|0: No function<br>1: Enable current speed and position reference|
|6|Start|0: Ramp down<br>1: Start|
|10|Data Valid|0: Ignore process data (control word and references)<br>1: Use current process data|
|11|Home Enable|0: No function/abort ongoing home function<br>1: Execute the selected home function|

**Table 30: Status Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|2|No Coast|0: Motor is coasted|
|||1: Operation is enabled|
|4|Home Done|0: No home function completed|
|||1: Selected home function completed|
|12|Target Position Reached|0: Target position not reached|
|||1: Target position reached within the window around the position reference de-<br>fined by parameter5.14.2.19 On-target Window|

## 7.6.2 Relative Positioning of Rotary Axis with Homing on the Fly

This example shows a configuration with an indexing table with 8 stations, relative positioning 45°, and sensorless control of the induction motor with a gearbox ratio of 6.14:1. Home on switch (90°) is used to get the correct starting position and the homing on the fly function is used to avoid position drifting while running due to motor slip. Position values are scaled to degrees.

![](../_img/p0096-07.png){width=682px}

**Figure 91: Relative Positioning of Rotary Axis with Homing on the Fly**

<span id="page-97"></span>

#### Basic configuration (common for I/O and fieldbus control)

**Table 31: Basic configuration**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.4.2.16 Operation Mode|[3] Position Control|Enable position control.|
|4.3.1.5 Motor Feedback Mode|[0] Open Loop|Sensorless motor and position control.|
|5.13.2.1 Position Feedback<br>Source|[0] Inherit from motor feedback<br>mode||
|5.13.4.1 Axis Mode|[1] Rotary Axis|Rotary axis, the actual position counting is between the minimum<br>and maximum positions (0° – 360°).|
|5.13.4.4 Position Unit Numera-<br>tor|2520|Define the distance of movement per motor revolution. The gear-<br>box is really 43/7 to 1 (6.14 is a rounded value causing additional|
|5.13.4.5 Position Unit Denomi-<br>nator|43|position drift over time) and there is 360° per revolution, so the<br>numerator is 360*7 and the denominator is 43.|
|5.13.4.6 Position Unit|[4] °|° used as the unit for all position parameters in the control panel<br>and MyDrive® Insight.|
|5.13.5.4 Min. Position Limit|0°|Define the allowed range of movement.|
|5.13.5.5 Max. Position Limit|360°||
|5.14.2.14 Relative Positioning<br>Input|[1] True|Relative positioning permanently selected. If selecting between<br>relative and absolute positioning is required, this setting can also<br>be linked to a digital input/control word bit.|
|5.17.2.2 Home Sensor Input|[10116] Basic I/O T16 Digital In-<br>put|Connect the home sensor to terminal 16.|
|5.17.2.3 Home Mode|[0] Home on Switch (Rising<br>Edge)||
|5.17.2.4 Home Search Direction|[0] Positive Direction||
|5.17.2.5 Home Position|90°||
|5.17.2.6 Home Speed|100||
|5.17.2.15 Homing On The Fly|[10] Every time||
|5.8.6.2.2 Ramp 1 Accel. Time|2 s|Ramp times used for the positioning speed profile.|
|5.8.6.2.3 Ramp 1 Decel. Time|2 s||

Additional configuration for preset references and I/O control

**Table 32: Configuring I/O Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[3] I/O Control|Control signals by digital inputs.|
|5.5.5.1 Start Input|[10113] Basic I/O T13 Digital In-<br>put|Use input terminal 13 as start. The start signal magnetizes the mo-<br>tor and enables movement that is triggered byEnable Reference.|
|5.5.5.10 I/O Speed Reference|[5] Preset Reference|Speed reference is set by parameter5.8.4.8 Preset Speed 1.|
|Source|||
|5.5.5.13 I/O Position Reference|[5] Preset Reference|Position reference is set by the selected preset position reference.|
|Source|||
|5.8.4.8 Preset Speed 1|[Speed in RPM]|Set the required positioning speed.|

<span id="page-98"></span>

**Table 32: Configuring I/O Control -** (continued)

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.14.1.3 Positioning Target<br>Reached Output|[10102] Basic I/O Relay T2|Select relay 1 to signal that the target position is reached within<br>the window around the position reference defined by parameter<br>5.14.2.18 On-target Window.|
|5.14.2.1 Enable Reference Input|[10114] Basic I/O T14 Digital In-<br>put|A positive edge triggers a movement with the distance ofPosition<br>Reference.|
|5.14.2.10 Preset Position Selec-<br>tor|[1] Preset 1|Preset position reference 1 is selected.|
|5.14.2.2 Preset Position Ref. 1|45°|Set the desired positioning targets.|
|5.17.1.3 Home Done Output|[10105] Basic I/O Relay T5|Select relay 2 to signal that the selected home function has been<br>completed.|
|5.17.2.1 Home Enable Input|[10115] Basic I/O T15 Digital In-<br>put|Use terminal 15 to execute the selected home function. The in-<br>put is level-triggered, meaning that the home procedure is inter-<br>rupted if the input is set to low.|
|iC7|.10||
|+24 V<br>11<br>Start<br>Enable<br>Start h<br>Home<br>+24 V<br>12<br>D I1<br>13<br>D I2<br>14<br>DI/DO1<br>15<br>DI/DO2<br>16<br>D I3<br>17<br>D I4<br>18<br>GND<br>19<br>GND<br>20<br>Digital I/O (X11)|e30bn679<br>reference<br>oming<br>sensor||
|On targ<br>AC<br>01<br>02<br>03<br>Relay 1<br>(X102)|et||
|04<br>05<br>06<br>Relay 2<br>(X102)<br>Homin<br>AC|g ok||

**Figure 92: I/O Control Connection Diagram**

Additional configuration for fieldbus control using the iC motion profile

**Table 33: Configuring Fieldbus Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[2] Fieldbus Control|Control commands and references via fieldbus.|

<span id="page-99"></span>

![](../_img/p0099-01.png){width=682px}

**Figure 93: Fieldbus Control Connection Diagram**

**Table 34: iC Motion Profile Data Layout**

||**Word 1 (16 bits)**|**Word 2 (16 bits)**|**Words 3 and 4 (32 bits)**|
|---|---|---|---|
|Input to drive|Control word|Speed reference|Position reference|
|Output from drive|Status word|Actual speed|Actual position|

**Table 35: Control Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|3|Coast|0: The motor is coasted|
|||1: Operation is enabled|
|5|Enable Reference|0→1: Trigger movement with the distance ofPosition Reference.|
|6|Start|0: Ramp down|
|||1: Start|
|10|Data Valid|0: Ignore process data (control word and references)|
|||1: Use current process data|
|11|Home Enable|0: No function/abort ongoing home function|
|||1: Execute the selected home function|

**Table 36: Status Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|2|No Coast|0: Motor is coasted|
|||1: Operation is enabled|
|4|Home Done|0: No home function completed|
|||1: Selected home function completed|
|12|Target Position Reached|0: Target position not reached|
|||1: Target position reached within the window around the position reference de-<br>fined by parameter5.14.2.19 On-target Window|

<span id="page-100"></span>

## 7.6.3 Touch Probe Positioning in Speed Control

This example shows a configuration for a speed-controlled roller conveyor where pallets must stop in a specific position ready to be picked up. As the pallet starting position is random, the positioning is based on detecting the pallet by the touch probe sensor. The final target position is then determined from the position of the touch probe sensor and the distance between the touch probe sensor and the pickup position.

A limit switch is used to prevent moving the pallet beyond the end of the conveyor in case the touch probe sensor is missing or fails.

Motor and position control can be sensorless or with feedback. The configuration of the features in this example is independent of the control mode.

The positioning unit is millimeters, and the pallet is moved 29.3 mm per motor revolution; position scaling is determined from the drive train and the roller diameter.

![](../_img/p0100-06.png){width=413px}

**Figure 94: Touch Probe Positioning in Speed Control**

Basic configuration (common for I/O and fieldbus control)

**Table 37: Basic configuration**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.4.2.16 Operation Mode|[0] Speed Control|Enable speed control.|
|5.13.2.1 Position Feedback<br>Source|[0] Inherit from motor feedback<br>mode|Position feedback comes from motor control, can be sensorless or<br>a physical feedback device. Alternatively select a dedicated posi-<br>tion feedback device.|
|5.13.4.4 Position Unit Numera-<br>tor|293|Define the distance of movement per motor revolution. The val-<br>ues must be integers, so the numerator is 29,3 * 10 = 293 and the|
|5.13.4.5 Position Unit Denomi-<br>nator|10|denominator is 10.|
|5.13.4.6 Position Unit|[2] mm|Millimeters are used as the unit for all position parameters in the<br>control panel and MyDrive® Insight.|
|5.18.1.2.1 Touch Probe 1 Input|[10114] Basic I/O T14 Digital In-<br>put|Connect the touch probe sensor to terminal 14.|
|5.18.1.2.2 Touch Probe 1 Enable<br>Input|[1] True|Enable the touch probe input.|
|5.8.6.2.2 Ramp 1 Accel. Time|2 s|Ramp times used for the positioning speed profile.|
|5.8.6.2.3 Ramp 1 Decel. Time|2 s||

<span id="page-101"></span>

Additional configuration for preset references and I/O control

**Table 38: Configuring I/O Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[3] I/O Control|Control signals by digital inputs.|
|5.5.5.1 Start Input|[10113] Basic I/O T13 Digital In-<br>put|Use input terminal 13 as start.|
|5.5.5.10 I/O Speed Reference<br>Source|[5] Preset Reference|Speed reference is set by parameter5.8.4.8 Preset Speed 1.|
|5.8.4.8 Preset Speed 1|[Speed in RPM]|Set the required speed for both speed mode and positioning.|
|5.14.1.3 Positioning Target<br>Reached Output|[10102] Basic I/O Relay T2|Select relay 1 to signal that the target position is reached within<br>the window around the position reference defined by parameter<br>5.14.2.18 On-target Window.|
|5.14.2.16 Touch Probe Position-<br>ing Enable Input|[10115] Basic I/O T15 Digital In-<br>put|Touch Probe detection is enabled and disabled by digital input 15.<br>If permanent touch probe detection is required, set this parameter<br>to [1] True.|
|5.14.2.17 Touch Probe Position|[Distance in mm]|Set the distance between the touch sensor and the required stop|
|Ref.||position.|
|iC7|.10||
|+24 V<br>11<br> <br>|n681||
|Start<br>Touch<br>Touch<br>+24 V<br>12<br>D I1<br>13<br>D I2<br>14<br>DI/DO1<br>15<br>DI/DO2<br>16<br>D I3<br>17<br>D I4<br>18<br>GND<br>19<br>GND<br>20<br>Digital I/O (X11)|e30b<br>sensor<br>probe enable||
|On tar<br>AC<br>01<br>02<br>03<br>Relay 1<br>(X102)|get||
|04<br>05<br>06<br>Relay 2<br>(X102)|||

**Figure 95: I/O Control Connection Diagram**

Additional configuration for fieldbus control using the iC motion profile

**Table 39: Configuring Fieldbus Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[2] Fieldbus Control|Control commands and references via fieldbus.|
|5.14.2.16 Touch Probe Position-<br>ing Enable Input|[6412]CTW1 bit 12|Touch Probe detection is enabled and disabled by control word bit<br>12.|
|||If permanent touch probe detection is required, set this parameter<br>to [1] True.|

<span id="page-102"></span>

![](../_img/p0102-01.png){width=682px}

**Figure 96: Fieldbus Control Connection Diagram**

**Table 40: iC Motion Profile Data Layout**

||**Word 1 (16 bits)**|**Word 2 (16 bits)**|**Words 3 and 4 (32 bits)**|
|---|---|---|---|
|Input to drive|Control word|Speed reference|Not used|
|Output from drive|Status word|Actual speed|Actual position|

**Table 41: Control Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|3|Coast|0: The motor is coasted<br>1: Operation is enabled|
|5|Enable Reference|0→1: Trigger movement with the distance ofPosition Reference.|
|6|Start|0: Ramp down|
|||1: Start|
|10|Data Valid|0: Ignore process data (control word and references)|
|||1: Use current process data|
|12|Enable Touch Probe|0: Disable touch probe detection|
|||1: Enable touch probe detection|

**Table 42: Status Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|2|No Coast|0: Motor is coasted|
|||1: Operation is enabled|
|12|Target Position Reached|0: Target position not reached|
|||1: Target position reached within the window around the position reference de-|
|||fined by parameter5.14.2.19 On-target Window|

## 7.6.4 Touch Probe Positioning in Position Control

This example shows a configuration for the vertical axis of a palletizer, where the touch probe is used to detect the existing top of the stack. The basic movement is positioning with the lowest allowed position as the target. This limits the movement in case no touch probe is detected.

<span id="page-103"></span>

#### Operating cycle:

1. Homing

2. Go to upper position

3. Touch probe positioning

4. Repeat 2 and 3

- 2 preset position references: upper position = 100, lower position = 2300

- Position limits with a warning that is triggered if the target is outside the allowed position range of 0–2500mm.

- Hardware end limits with a fault to protect mechanics.

- Homing on negative limit switch (top).

![](../_img/p0103-10.png){width=682px}

**Figure 97: Touch Probe Positioning in Position Control**

### Basic configuration (common for I/O and fieldbus control)

**Table 43: Basic configuration**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.4.2.16 Operation Mode|[3] Position Control|Enable position control.|
|5.8.6.2.2 Ramp 1 Accel. Time|2 s|Ramp times used for the positioning speed profile.|
|5.8.6.2.3 Ramp 1 Decel. Time|2 s||
|5.13.2.1 Position Feedback|[0] Inherit from motor feedback|Position feedback comes from motor control, can be sensorless or|
|Source|mode|a physical feedback device. Alternatively select a dedicated posi-<br>tion feedback device.|

<span id="page-104"></span>

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.13.4.4 Position Unit Numera-|37|Define the distance of movement per motor revolution.|
|tor|||
|5.13.4.5 Position Unit Denomi-<br>nator|1||
|5.13.4.6 Position Unit|[2] mm|Millimeters are used as the unit for all position parameters in the<br>control panel and MyDrive® Insight.|
|5.13.5.4 Min. Position Limit|0|Define the allowed range of movement|
|5.13.5.5 Max. Position Limit|2500||
|5.13.5.6 Position Limit Response|[1] Warning|Position commands with a target outside the allowed range are<br>rejected and a warning is issued.|
|5.13.5.7 Negative Limit Switch<br>Input|[10118] Basic I/O T18 Digital In-<br>put|Connect the negative hardware limit switch to terminal 18.|
|5.13.5.8 Positive Limit Switch In-<br>put|[10117] Basic I/O T17 Digital In-<br>put|Connect the positive hardware limit switch to terminal 17.|
|5.13.5.9 Limit Switch Response|[7] Fault|Hitting one of the limit switches triggers a fault.|
|5.17.2.2 Home Sensor Input|[10118] Basic I/O T18 Digital In-<br>put|Use the negative hardware end limit on terminal 18 as the home<br>sensor.|
|5.17.2.3 Home Mode|[0] Home on Switch (Rising<br>Edge)||
|5.17.2.4 Home Search Direction|[1] Negative Direction||
|5.17.2.5 Home Position|0||
|5.17.2.6 Home Speed|100||
|5.18.1.2.1 Touch Probe 1 Input|[10114] Basic I/O T14 Digital In-<br>put|Connect the touch probe sensor to terminal 14.|
|5.18.1.2.2 Touch Probe 1 Enable<br>Input|[1] True|Enable the touch probe input.|

### Additional configuration for preset references and I/O control

**Table 44: Configuring I/O Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[3] I/O Control|Control signals by digital inputs.|
|5.5.5.1 Start Input|[10113] Basic I/O T13 Digital In-<br>put|Use input terminal 13 as start. The signal magnetizes the motor<br>and starts movement towards the selected target.|
|5.5.5.10 I/O Speed Reference<br>Source|[5] Preset Reference|Speed reference is set by parameter5.8.4.8 Preset Speed 1.|
|5.5.5.13 I/O Position Reference<br>Source|[5] Preset Reference|Position reference is set by the selected preset position reference|
|5.8.4.8 Preset Speed 1|[Speed in RPM]|Set the required positioning speed.|
|5.14.2.1 Enable Reference Input|[1] True|New position references, speed references, and ramps are used<br>immediately and executed when the drive is started.|

<span id="page-105"></span>

**Table 44: Configuring I/O Control -** (continued)

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.14.1.3 Positioning Target<br>Reached Output|[10102] Basic I/O Relay T2|Select relay 1 to signal that the target position is reached within<br>the window around the position reference defined by parameter<br>5.14.2.18 On-target Window.|
|5.14.2.2 Preset Position Ref. 1|100|Set the desired positioning targets.|
|5.14.2.3 Preset Position Ref. 2|2300||
|5.14.2.10 Preset Position Selec-<br>tor|[0] Bit Selection|The preset position reference is selected by the selector bit.|
|5.14.2.11 Preset Selector Bit 0<br>Input|[10115] Basic I/O T15 Digital In-<br>put|2 functions linked to terminal 15:<br>False = Select position reference 1 and no touch probe position-|
|5.14.2.16 Touch Probe Position-<br>ing Enable Input|[10115] Basic I/O T15 Digital In-<br>put|ing.<br>True = Select position reference 2 and enable touch probe posi-<br>tioning.|
|5.17.1.3 Home Done Output|[10105] Basic I/O Relay T5|Select relay 2 to signal that the selected home function has been<br>completed.|
|5.17.2.1 Home Enable Input|[10116] Basic I/O T16 Digital In-<br>put|Use terminal 16 to execute the selected home function. The in-<br>put is level-triggered, meaning that the home procedure is inter-<br>rupted if the input is set to low.|

||iC7||||.10|
|---|---|---|---|---|---|
||+24 V|11|||n684|
|1)|+24 V|12|||b|
|X1|D I1|13||Start|e30|
|O (|D I2|14||Touch sensor||
|l I/|DI/DO1|15||Touch probe enable/preset selector||
|ita|DI/DO2|16||Start homing||
|ig|D I3|17||Positive end switch||
|D|D I4<br>GND<br>GND|18<br>19<br>20||Negative end switch/Home sensor||
|(X102)|Relay 1|01<br>02<br>03|AC|On target||
|(X102)|Relay 2|04<br>05<br>06|AC|Homing ok||

**Figure 98: I/O Control Connection Diagram**

Additional configuration for fieldbus control using the iC motion profile

**Table 45: Configuring Fieldbus Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[2] Fieldbus Control|Control commands and references via fieldbus.|
|5.14.2.16 Touch Probe Position-|[6412] CTW1 bit 12|Touch Probe detection is enabled and disabled by control word bit|
|ing Enable Input||12.|
|||If permanent touch probe detection is required, set this parameter<br>to [1] True.|

<span id="page-106"></span>

![](../_img/p0106-01.png){width=682px}

**Figure 99: Fieldbus Control Connection Diagram**

**Table 46: iC Motion Profile Data Layout**

||**Word 1 (16 bits)**|**Word 2 (16 bits)**|**Words 3 and 4 (32 bits)**|
|---|---|---|---|
|Input to drive|Control word|Speed reference|Not used|
|Output from drive|Status word|Actual speed|Actual position|

Additional process data as input to the drive: Touch Probe Position Reference (32bit).

**Table 47: Control Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|3|Coast|0: The motor is coasted<br>1: Operation is enabled|
|5|Enable Reference|0→1: Trigger movement with the distance ofPosition Reference.|
|6|Start|0: Ramp down<br>1: Start|
|10|Data Valid|0: Ignore process data (control word and references)<br>1: Use current process data|
|11|Home Enable|0: No function/abort the ongoing home function<br>1: Execute the selected home function|
|12|Enable Touch Probe|0: Disable touch probe detection<br>1: Enable touch probe detection|

**Table 48: Status Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|2|No Coast|0: Motor is coasted|
|||1: Operation is enabled|
|12|Target Position Reached|0: Target position not reached|
|||1: Target position reached within the window around the position reference de-<br>fined by parameter5.14.2.19 On-target Window|

<span id="page-107"></span>

## 7.6.5 Synchronizing with External Master

This example shows a configuration where the vertical conveyor must be synchronized to the horizontal conveyor for the transfer of boxes. A master signal comes from an HTL encoder on the horizontal conveyor. The vertical conveyor is driven by a PM motor in sensorless control. The gear ratio is determined from the physical set-up: Slot lengths are different, so the follower must make 1 rotation when the master makes 1.3 rotations. The follower position must be aligned with the master position before starting synchronization. Aligning can be done manually or by homing both the master and follower, but it is not covered in this example.

![](../_img/p0107-03.png){width=610px}

**Figure 100: Synchronizing with External Master**

Basic configuration (common for I/O and fieldbus control)

**Table 49: Basic configuration**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.4.2.16 Operation Mode|[4] Gear Control|Enable synchronizing control.|
|5.13.2.1 Position Feedback<br>Source|[0] Inherit from motor feedback<br>mode|Position feedback comes from motor control, can be sensorless or<br>a physical feedback device. Alternatively select a dedicated posi-<br>tion feedback device.|
|||Physical feedback requires the Encoder/Resolver option.|
|5.15.2.2 Synchronization Win-<br>dow||TheIn Syncsignal is set when the master-follower position devia-<br>tion has been within theSynchronization Windowfor the time set|
|5.15.2.3 Synchronization Win-<br>dow Delay||bySynchronization Window Delay.|
|5.15.3.1 Sync Mode & Start Be-<br>havior|[0] Relative Sync at Start|The follower is locked to the master when bothStartandStart<br>Synchronizingare true.|
|5.15.3.2 Gear Ratio Numerator|13|The gear ratio is set as a fraction to avoid rounding errors. The fac-|
|5.15.3.3 Gear Ratio Denomina-<br>tor|10|tors must be set as integers. These settings give a ratio of 13 to 10.|
|5.16.2.1 Master Source Selection|[5] Basic I/O Feedback|Select the 24 V encoder connected to the basic I/O as master.|

<span id="page-108"></span>

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|9.4.6.1 T17 Terminal Mode|[8] Encoder A Input|Use terminals 17 and 18 as encoder inputs.|
|9.4.7.1 T18 Terminal Mode|[9] Encoder B Input||
|9.4.8.1 Encoder Resolution||Set the resolution of the encoder on terminals 17 and 18.|

Additional configuration for preset references and I/O control

**Table 50: Configuring I/O Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[3] I/O Control|Control signals by digital inputs.|
|5.5.5.1 Start Input|[10113] Basic I/O T13 Digital In-<br>put|Use input terminal 13 as start. The signal magnetizes the motor<br>and locks on to the master ifStart Synchronizingis true.|
|5.15.1.3 Synchronizing In Sync|[10102] Basic I/O Relay T2|Synchronizing error < theIn Syncwindow|
|Output|||
|5.15.2.1 Start Synchronizing In-|[10114] Basic I/O T14 Digital In-|Locks the follower position to the master position ifStartis true.|
|put|put||

![](../_img/p0108-06.png){width=682px}

**Figure 101: I/O Control Connection Diagram**

Additional configuration for fieldbus control using the iC motion profile

**Table 51: Configuring Fieldbus Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[2] Fieldbus Control|Control commands and references via fieldbus.|

<span id="page-109"></span>

![](../_img/p0109-01.png){width=682px}

**Figure 102: Fieldbus Control Connection Diagram**

**Table 52: iC Motion Profile Data Layout**

||**Word 1 (16 bits)**|**Word 2 (16 bits)**|**Words 3 and 4 (32 bits)**|
|---|---|---|---|
|Input to drive|Control word|Speed reference|Not used|
|Output from drive|Status word|Actual speed|Actual position|

**Table 53: Control Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|3|Coast|0: The motor is coasted<br>1: Operation is enabled|
|4|Start Synchronizing|0: Ramp down to standstill<br>1: Lock on to master|
|6|Start|0: Ramp down<br>1: Start|
|10|Data Valid|0: Ignore process data (control word and references)<br>1: Use current process data|

**Table 54: Status Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|2|No Coast|0: Motor is coasted|
|||1: Operation is enabled|
|5|in Sync|0: Synchronizing error > the window around the position reference defined by<br>parameter5.15.2.2 Synchronization Window<br>1: Synchronizing error < the window around the position reference defined by<br>parameter5.15.2.2 Synchronization Window|

<span id="page-110"></span>

## 7.6.6 Synchronizing with Virtual Master

This example shows a configuration for a platform lift with 4 identical screw actuators/motors. The 4 motors are synchronized in position to a virtual master hosted by one of the drives. The speed of the virtual master is set by an analog signal of 0–10 V. All 4 drives have an Encoder/Resolver option, and the encoder simulation output of the drive hosting the virtual master is distributing the master signal (TTL) to the other 3 drives. The 4 actuators must be aligned before synchronization is started. The aligning could be done by using the homing function of the drives, for example, but that is not included in this example.

![](../_img/p0110-03.png){width=682px}

**Figure 103: Synchronizing with Virtual Master**

Basic configuration (common for I/O and fieldbus control)

**Table 55: Basic configuration**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.4.2.16 Operation Mode|[4] Gear Control|Enable synchronizing control.|
|5.13.2.1 Position Feedback<br>Source|[0] Inherit from motor feedback<br>mode|Position feedback comes from motor control, can be sensorless or<br>a physical feedback device. Alternatively select a dedicated posi-<br>tion feedback device.<br>Physical feedback requires the Encoder/Resolver option.|
|5.15.2.2 Synchronization Win-<br>dow||TheIn Syncsignal is set when the master-follower position devia-<br>tion has been within theSynchronization Windowfor the time set|
|5.15.2.3 Synchronization Win-<br>dow Delay||bySynchronization Window Delay.|
|5.15.3.1 Sync Mode & Start Be-<br>havior|[0] Relative Sync at Start|The follower is locked to the master when bothStartandStart<br>Synchronizingare true.|
|5.15.3.2 Gear Ratio Numerator|1|The gear ratio is set as a fraction to avoid rounding errors. The fac-|
|5.15.3.3 Gear Ratio Denomina-<br>tor|1|tors must be set as integers. These settings give a ratio of 1 to 1.|
|**Only the drives that do not host**|**the virtual master:**||
|5.16.2.1 Master Source Selection|[2] Feedback Device 1|Select the Encoder/Resolver option Feedback Device 1 as the mas-<br>ter source.|

<span id="page-111"></span>

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|9.4.3 Interface Configuration for<br>Device 1|[1] 2 Track Incremental A, B|For the master signal coming from the drive hosting the virtual<br>master, configure device 1 on the Encoder/Resolver option as an|
|9.5.1 Resolution for Device 1|1024|incremental input with 1024 pulses per revolution.|
|**Only the drive hosting the virtua**|**l master:**||
|5.16.2.1 Master Source Selection|[4] Virtual Master|Select Virtual Master as the master source.|
|9.4.6 Interface Configuration for<br>Device 2|[6] Virtual Out|For sharing the virtual master position with the followers, config-<br>ure device 2 on the Encoder/Resolver option as an incremental|
|9.5.3 Resolution for Device 2|1024|output with 1024 pulses per revolution.|
|5.16.2.4 Virtual Output Source<br>Selection|[3] Virtual Master||

Additional configuration for preset references and I/O control

**Table 56: Configuring I/O Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[3] I/O Control|Control signals by digital inputs.|
|5.5.5.1 Start Input|[10113] Basic I/O T13 Digital In-<br>put|Use input terminal 13 as start. The signal magnetizes the motor<br>and locks on to the master ifStart Synchronizingis true.|
|5.15.1.3 Synchronizing In Sync<br>Output|[10102] Basic I/O Relay T2|Use relay 1 to indicate that the follower is in sync with the master:<br>synchronizing error < theIn Syncwindow.|
|5.15.2.1 Start Synchronizing In-<br>put|[10114] Basic I/O T14 Digital In-<br>put|Use digital input 14 to lock the follower position to the master po-<br>sition ifStartis true.|
|**Only the drive hosting the virtua**|**l master:**||
|5.16.2.5 Virtual Master Start In-<br>put|[10115] Basic I/O T15 Digital In-<br>put|Use digital input 15 to start the virtual master.|
|5.8.4.1 Speed Reference 1 Input|[10133] Basic I/O T33 Analog In-<br>put|Analog input 33 as speed reference for the virtual master.|
|5.16.2.6 Virtual Master Speed<br>Reference Source|[3] Reference 1 input||

<span id="page-112"></span>

![](../_img/p0112-01.png){width=682px}

**Figure 104: I/O Control Connection Diagram**

### Additional configuration for fieldbus control using the iC motion profile

**Table 57: Configuring Fieldbus Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[2] Fieldbus Control|Control commands and references via fieldbus.|
|**Only the drive hosting the virtu**|**al master:**||
|5.16.2.5 Virtual Master Start In-|[6412] CTW1 bit 12|Use bit 12 of the control word to start the virtual master.|
|put|||
|5.16.2.6 Virtual Master Speed|[2] Fieldbus reference|Use the fieldbus speed reference as reference for the virtual mas-|
|Reference Source||ter.|

<span id="page-113"></span>

![](../_img/p0113-01.png){width=682px}

**Figure 105: Fieldbus Control Connection Diagram**

**Table 58: iC Motion Profile Data Layout**

||**Word 1 (16 bits)**|**Word 2 (16 bits)**|**Words 3 and 4 (32 bits)**|
|---|---|---|---|
|Input to drive|Control word|Speed reference|Not used|
|Output from drive|Status word|Actual speed|Actual position|

**Table 59: Control Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|3|Coast|0: The motor is coasted<br>1: Operation is enabled|
|4|Start Synchronizing|0: Ramp down to standstill<br>1: Lock on to master|
|6|Start|0: Ramp down<br>1: Start|
|10|Data Valid|0: Ignore process data (control word and references)<br>1: Use current process data|
|12|Start Virtual Master|0: Ramp stop virtual master<br>1: Start virtual master|

<span id="page-114"></span>

**Table 60: Status Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|2|No Coast|0: Motor is coasted|
|||1: Operation is enabled|
|5|in Sync|0: Synchronizing error > the window around the position reference defined by<br>parameter5.15.2.2 Synchronization Window<br>1: Synchronizing error < the window around the position reference defined by<br>parameter5.15.2.2 Synchronization Window|

## 7.6.7 Synchronizing with Marker Correction

This example shows a configuration where every product on the upper conveyor must be aligned with a box on the lower conveyor. Products and boxes are not fixed to the conveyors, so it is not sufficient to synchronize the position of the 2 conveyors. To enable alignment of product and box, the position of each product and box is detected by a sensor providing marker signals which are used to automatically adjust the offset of the follower drive that controls the upper conveyor. The follower drive is thus synchronizing and doing marker correction to align product with box based on an encoder signal from the lower, master conveyor and the 2 marker signals.

The master signal comes from the HTL encoder on the lower conveyor, the upper conveyor is running sensorless control. The gear ratio is 1:1 as the 2 conveyors are identical.

![](../_img/p0114-06.png){width=682px}

**Figure 106: Synchronizing with Marker Correction**

Basic configuration (common for I/O and fieldbus control)

**Table 61: Basic configuration**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.4.2.16 Operation Mode|[4] Gear Control|Enable synchronizing control.|
|5.13.2.1 Position Feedback|[0] Inherit from motor feedback|Position feedback comes from motor control, can be sensorless or|
|Source|mode|a physical feedback device. Alternatively select a dedicated posi-|
|||tion feedback device.|
|||Physical feedback requires the Encoder/Resolver option.|

<span id="page-115"></span>

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.15.2.2 Synchronization Win-||TheIn Syncsignal is set when the master-follower position devia-|
|dow||tion has been within theSynchronization Windowfor the time set|
|5.15.2.3 Synchronization Win-<br>dow Delay||bySynchronization Window Delay.|
|5.15.3.1 Sync Mode & Start Be-<br>havior|[5] Marker Slow Down|The follower is locked to the master when bothStartandStart<br>Synchronizingare true, and the first marker correction is done by<br>slowing down the follower waiting for the next box.|
|5.15.3.2 Gear Ratio Numerator|1|The gear ratio is set as a fraction to avoid rounding errors. The fac-|
|5.15.3.3 Gear Ratio Denomina-<br>tor|1|tors must be set as integers. The gear ratio is 1:1 as the 2 convey-<br>ors are identical.|
|5.15.4.1 Master Marker Selec-<br>tion|[0] Touch Probe 1|Select touch probe 1 as the master marker.|
|5.18.1.2.1 Touch Probe 1 Input|[10115] Basic I/O T15 Digital In-<br>put|Use terminal 15 as touch probe 1, that is, the master marker.|
|5.18.1.2.2 Touch Probe 1 Enable<br>Input|[1] True|Enable touch probe 1|
|5.15.4.2 Follower Marker Selec-<br>tion|[1] Touch Probe 2|Select touch probe 2 as the follower marker.|
|5.18.2.2.1 Touch Probe 2 Input|[10116] Basic I/O T16 Digital In-<br>put|Use terminal 16 as touch probe 2, that is, the follower marker.|
|5.18.2.2.2 Touch Probe 2 Enable<br>Input|[1] True|Enable touch probe 2|
|5.16.2.1 Master Source Selection|[5] Basic I/O Feedback|Select the 24 V encoder connected to basic I/O as the master.|
|9.4.6.1 T17 Terminal Mode|[8] Encoder A Input|Use terminals 17 and 18 as encoder inputs.|
|9.4.7.1 T18 Terminal Mode|[9] Encoder B Input||
|9.4.8.1 Encoder Resolution||Set the resolution of the encoder on terminals 17 and 18.|

### Additional configuration for preset references and I/O control

**Table 62: Configuring I/O Control**

|**Parameter**|**Setting**|**Description**|
|---|---|---|
|5.5.2.1 Control Place Selection|[3] I/O Control|Control signals by digital inputs.|
|5.5.5.1 Start Input|[10113] Basic I/O T13 Digital In-<br>put|Use input terminal 13 as start. The signal magnetizes the motor<br>and locks on to the master ifStart Synchronizingis true.|
|5.15.1.3 Synchronizing In Sync|[10102] Basic I/O Relay T2|Synchronizing error < theIn Syncwindow.|
|Output|||
|5.15.2.1 Start Synchronizing In-|[10114] Basic I/O T14 Digital In-|Lock the follower position to the master position ifStartis true.|
|put|put||

<span id="page-116"></span>

![](../_img/p0116-01.png){width=682px}

**Figure 107: I/O Control Connection Diagram**

Additional configuration for fieldbus control using the iC motion profile

**Table 63: Configuring Fieldbus Control**

![](../_img/p0116-05.png){width=698px}

**Figure 108: Fieldbus Control Connection Diagram**

**Table 64: iC Motion Profile Data Layout**

||**Word 1 (16 bits)**|**Word 2 (16 bits)**|**Words 3 and 4 (32 bits)**|
|---|---|---|---|
|Input to drive|Control word|Speed reference|Not used|
|Output from drive|Status word|Actual speed|Actual position|

<span id="page-117"></span>

iC7 Series Motion > Application Guide > Configuration Setup Examples

**Table 65: Control Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|3|Coast|0: The motor is coasted|
|||1: Operation is enabled|
|4|Start Synchronizing|0: Ramp down to standstill<br>1: Lock on to master|
|6|Start|0: Ramp down|
|||1: Start|
|10|Data Valid|0: Ignore process data (control word and references)|
|||1: Use current process data|

**Table 66: Status Word Bits Used**

|**Bit number**|**Function**|**Description**|
|---|---|---|
|2|No Coast|0: Motor is coasted|
|||1: Operation is enabled|
|5|in Sync|0: Synchronizing error > the window around the position reference defined by<br>parameter5.15.2.2 Synchronization Window<br>1: Synchronizing error < the window around the position reference defined by<br>parameter5.15.2.2 Synchronization Window|

<span id="page-118"></span>
