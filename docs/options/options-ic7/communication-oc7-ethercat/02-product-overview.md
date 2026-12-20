# 2 Product Overview

## 2.1 EtherCAT Features and Technical Data

Fieldbus options for iC7 are integrated in the control board. Fieldbuses are enabled on communication interfaces X1 and X2 only. Modbus TCP is offered as standard, and other protocols such as EtherCAT can be selected in the configurator when ordering a drive, or alternatively, they can be activated later by a proof-of-purchase token.

**Table 3: EtherCAT Model Codes**

|**Model code**|**Description**|
|---|---|
|+BAEC|EtherCAT OS7EC|

EtherCAT is an open high-performance Ethernet-based fieldbus system.

**Table 4: EtherCAT Features**

|**Feature**|**Technical Data**|
|---|---|
|Cyclic response|l<br>1 ms or higher update cycle<br>l<br>1 RPDO and 1 TPDO assignment object, not configurable<br>l<br>1 RPDO and 1 TPDO mapping object, freely configurable|
|System integration|Supported ESI file versions:<br>l<br>ESI version: current version<br>For more information on the ESI files, see 4.5<br>EtherCAT Subdevice Information File<br>.|
|CANopen over EtherCAT (CoE)|l<br>Complete access<br>l<br>Diagnosis history|
|Modular Device Profile for application pro-<br>files|l<br>iC Speed Profile<br>l<br>iC Motion Profile<br>l<br>CiA 402 Velocity Profile|
|Addressing method|l<br>Explicit device identification<br>l<br>Station alias (second slave address)|

## 2.2 Communication Profiles and Objects

The iC7 series complies with EtherCAT and CiA DS402 profile standards, mandatory CiA and EtherCAT objects, Diagnostics and a range of vendor-specific profiles and objects for product-specific applications. Communication profiles are selected in parameter Fieldbus Profile (1301).

**Table 5: Communication Profiles and Supported Applications for iC7-Automation**

|**Profile**|**Application software**|||
|---|---|---|---|
||**Industry**|**Motion**|**Active Front End**|
|CiA 402|X|X|–|
|iC Speed|X|X|–|
|iC Motion|–|X|–|
|iC Active Front End|–|–|X|

<span id="page-11"></span>

## 2.3 iC Speed Profile

### 2.3.1 Overview

The iC Speed profile is used with the iC7 series. The iC Speed profile differs from the CiA 402 profile because it does not have a State Machine. It is only controlled by the actual state 1/0 of the control bits, not the sequence in which they are manipulated.

### 2.3.2 Control Word

**Table 6: iC Speed Profile Control Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0+1|Preset reference selector|00: Preset reference 1<br>01: Preset reference 2<br>10: Preset reference 3<br>11: Preset reference 4|
|2|Reserved|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure<br>compatibility with future extensions of the control word.|
|3|No coast/Coast|0: Causes the drive to immediately coast the motor.<br>1: No function.|
|4|No quick stop/Quick stop|0: Quick stops the drive and ramps down the motor speed to stop as de-<br>fined with the quick stop ramp parameter.<br>1: No function.|
|5|No hold/Hold output frequency|0: Hold the present output frequency (in Hz).<br>1: No function.|
|6|Start/No start|0: Stops the drive and ramps down the motor speed as defined with the<br>ramp-down parameter.<br>1: If the other starting conditions are fulfilled, this selection allows the<br>drive to start the motor.|
|7|Reset|0: No function.<br>0⇒1: Reset faults.<sup>(1)</sup>|
|8|Jog/No jog|0: No function.<br>1: Sets the output frequency to the jog speed defined with the jog speed<br>parameter.|
|9|Ramp select|0: Ramp 1 is active.<br>1: Ramp 2 is active.|
|10|Data valid|0: Ignore the current process data. This is linked to the submodule where<br>the CTW is present. If signals are to be covered, the CTW/STW profile (for<br>example, the iC Speed profile) must be part of the signals list.<br>1: Use process data (controlled by PLC).<br>Use the previously processed data when the data valid bit was true (no<br>control by PLC).|
|11|Reserved|Reserved for future use.|

<span id="page-12"></span>

**Table 6: iC Speed Profile Control Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|12|User-defined|These bits are reserved for application-specific advanced control. Select|
|13|User-defined|the valueCTW bit xfor any input parameter to use this signal for the acti-<br>vation of a selected function. For more information, refer to the_Parameter_|
|14|User-defined|_Descriptions_chapter in the application guide.|
|15|User-defined||

_1) Edge-triggered from 0 to 1 to reset the fault._

### 2.3.3 Status Word

**Table 7: iC Speed Profile Status Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Control ready|0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.|
|1|Frequency converter ready|0 = The frequency converter is not ready for operation. This status does<br>not involve faults and warnings as they are indicated in their respective<br>bits elsewhere.<br>1 = The frequency converter is ready for operation.|
|2|Coast|0 = The frequency converter has an active coast signal and has released<br>the motor.<br>1 = There are no active coast signals, and the motor can start when a start<br>signal is given.|
|3|Fault|0 = There are no faults.<br>1 = A fault has occurred, and an acknowledge signal is required to re-es-<br>tablish operation.|
|4|Reserved|Reserved.|
|5|Reserved|Reserved.|
|6|Reserved|Reserved.|
|7|Warning|0 = There are no warnings.<br>1 = A warning is active.|
|8|Speed=reference|0 = The motor runs, but the current speed is different from the current<br>speed reference, for example, while the speed ramps up or down during<br>start or stop.<br>1 = The current motor speed matches the current speed reference within<br>a given tolerance. The tolerance is product-specific.|
|9|Bus control/Local operation|0 = The device does not react on commands from the fieldbus, for 1 of the<br>following reasons:<br>l<br>CTW bit 10 = 0.<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|

<span id="page-13"></span>

**Table 7: iC Speed Profile Status Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|10|Frequency limit|0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group5.8.3<br>Speed Limits and Monitors.|
|11|Operation|0 = There are no active start requests, and the process does not run. The<br>motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any<br>time.|
|12|Reserved|Reserved.|
|13|Reserved|Reserved.|
|14|User-defined|These bits are reserved for application-specific advanced control. For|
|15|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|

## 2.4 iC Motion Profile

### 2.4.1 Overview

The iC Motion profile is used with the motion features of iC7-Automation and consists of:

- Motion-specific control word, speed reference, and position reference for controlling the drive.

- Motion-specific status word, actual speed, and actual position as status.

**Table 8: Telegram Layout**

||**Word 1**|**Word 2**|**Word 3 and 4**|
|---|---|---|---|
|**Input to drive**|Control word|Speed reference|Position reference|
|**Output from drive**|Status word|Actual speed|Actual position|

Fieldbus reference is the default selection as the source for speed and position reference in the 5.5 Control Places parameters but the references can be ignored if the Control Places settings are modified.

### 2.4.2 iC Motion Profile Control and Status Words

The iC Motion profile control and status words are based on the iC speed profile, with the addition of the most used signals for positioning and synchronizing. The Motion-specific signals require the selection of the appropriate operating mode, see parameter 5.4.2.16 Operation Mode.

<span id="page-14"></span>

**Table 9: Control Word**

|**Bit**|**Name**|**Description**|
|---|---|---|
|0|Preset position reference Bit 0|000 = Preset Position Ref. 1|
|1|Preset position reference Bit 1|001 = Preset Position Ref. 2<br>010  Pt Piti Rf 3|
|2|Preset position reference Bit 2|= rese oson e.<br>011 = Preset Position Ref. 4<br>100 = Preset Position Ref. 5<br>101 = Preset Position Ref. 6<br>110 = Preset Position Ref. 7<br>111 = Preset Position Ref. 8|
|3|No Coast|0: Causes the drive to immediately coast the motor.<br>1: No function.|
|4|Start Synchronizing|0 = Ramp down to standstill.<br>1 = Follower locked to synchronizing master.|
|5|Enable Reference|0 = No Function.<br>1 = New position reference enabled.|
|6|Start|0 = Stop the frequency converter and ramp down the motor speed as de-<br>fined with the ramp down parameter.<br>1 = If the other starting conditions are fulfilled, this selection allows the<br>frequency converter to start the motor.|
|7|Reset|0: No function.<br>0⇒1: Acknowledge faults.<sup>(1)</sup>|
|8|Enable Superimposed|0 = No function.<br>1 = Execute superimposed movement.|
|9|Relative Positioning|0 = Absolute positioning.<br>1 = Relative positioning.|
|10|Data Valid|0 = Ignore the current process data. This is linked to the submodule<br>where the CTW is present. If signals are to be covered, the CTW/STW pro-<br>file (the iC Speed Profile for example) must be part of the signals list.<br>1 = Use process data (control by PLC).<br>Use the previously processed data when the data valid bit was true (no<br>control by PLC).|
|11|Enable Home|0 = Abort homing function.<br>1 = Execute homing function.|
|12|User-defined|These bits are reserved for application-specific advanced control. For|
|13|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|
|14|User-defined||
|15|User-defined||

_1) Acknowledge is edge-triggered, when the logic is changed from 0 to 1. Faults can only be acknowledged is the triggering condition has been removed and any required acknowledgment has been done._

The basic commands such as Start and Coast are configured via 5.5 Control Places. By default, the commands are mapped to the corresponding control word bits, but that can change if the Control Places settings are modified. The Motion-specific commands are not available for configuration in Control Places, but the logic when mapping these signals to digital inputs is “OR”.

<span id="page-15"></span>

**Table 10: Status Word**

|**Bit**|**Name**|**Description**|
|---|---|---|
|0|Control Ready|0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.|
|1|Drive Ready|0 = The device is not ready for operation. This status does not involve<br>faults and warnings as they are indicated in their respective bits else-<br>where.<br>1 = The device is ready for operation.|
|2|No coast (Enabled)|0 = The frequency converter has an active coast signal and has released<br>the motor.<br>1 = There are no active coast signals, and the motor can start when a start<br>signal is given.|
|3|Fault|0 = There are no faults.<br>1 = A fault has occurred, and an acknowledge signal is required to re-es-<br>tablish operation.|
|4|Home Done|0 = Homing is not completed.<br>1 = Homing is completed.|
|5|In Sync|0 = Follower is not in sync with master.<br>1 = Follower is in sync with master within the tolerance specified by para-<br>meter5.15.2.2 Synchronization Window.|
|6|Reserved|Reserved.|
|7|Warning|0 = There are no warnings.<br>1 = A warning is active.|
|8|Position error within tolerance|0 = Position error is greater than the tolerance specified by parameter<br>5.13.5.1 Position Error Window.<br>1 = Position error is within the tolerance specified by parameter5.13.5.1<br>Position Error Window.|
|9|Bus control|0 = The device does not react on commands from the fieldbus, for 1 of the<br>following reasons:<br>l<br>CTW bit 10 = 0.<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|
|10|Frequency limit OK|0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters:<br>l<br>5.8.3.1 Positive Speed Limit<br>l<br>5.8.3.2 Negative Speed Limit<br>l<br>5.8.3.3 Minimum Speed Limit|
|11|In operation|0 = There are no active start requests, and the process does not run. The<br>motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any<br>time.|

<span id="page-16"></span>

**Table 10: Status Word -** (continued)

|**Bit**|**Name**|**Description**|
|---|---|---|
|12|Target position reached|0 = Target position is not reached.<br>1 = Target position is reached within the window defined by parameter<br>5.14.2.18 On-target Windowaround the position reference.|
|13|Superimposed target reached|0 = Superimposed movement is not completed.|
|||1 = Superimposed movement is completed.|
|14|User-defined|These bits are reserved for application-specific advanced control. For|
|15|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|

### 2.4.3 Speed Reference and Actual Speed

The speed values are represented by the N2 format, a 16-bit normalized value defined in the PROFIdrive profile. They are represented in percent of nominal motor speed.

##### PROFIdrive profile definition of N2

N2 is a linear normalized value. 0% corresponds to 0 (0x0), 100% corresponds to 2<sup>14</sup> (0x4000).

**Table 11: Range of N2 values**

|**Coding**<br>113|**Data type**<br>N2|**Range of values**<br>-200% ≤ I ≤ (200-2<sup>-14</sup>)%|**Resolution**<br>2<sup>-14</sup>= 0.006 1%|**Length**<br>2 Octet|
|---|---|---|---|---|

Coding:

- Representation in twos complement, the most significant bit (MSB) is the bit after the sign bit (SN) of the 1st octet.

- SN = 0: positive numbers including 0.

- SN = 1: negative numbers.

### 2.4.4 Position Reference and Actual Position

Position values are expressed in 32-bit signed position units. The units are scaled by parameters 5.13.4.4 Position Unit Numerator and 5.13.4.5 Position Unit Denominator.

## 2.5 iC Active Front End Profile

### 2.5.1 Overview

The iC Active Front End profile is used in the iC7 series with the Active Front End application.

<span id="page-17"></span>

### 2.5.2 Control Word

**Table 12: iC Active Front End Profile Control Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Switch On Enabled|0: DC-link pre-charging, MCB closure, and running are prevented/inter-<br>rupted. MCB is opened if closed.<br>1: DC-link pre-charging, MCB closure, and running are not prevented/in-<br>terrupted. MCB is not opened if closed.|
|1|MCB Close Enabled|0: If pre-charging is completed, the MCB is not allowed to close. Running<br>is also prevented or interrupted. MCB is opened if closed.<br>1: If pre-charging is completed, the MCB is allowed to close.|
|2|Quick Stop Inverse|0: Initiate quick stop.<br>1: Do not initiate quick stop.|
|3|Start|0: Stop the unit if it is running, or stop the pre-charging sequence if it is<br>not completed.<br>1: Start running if already precharged. Otherwise initiate pre-charging and<br>then start running.<br>Use the parameterFieldbus Start Mode(5114) to configure whether a new<br>start command is required after the unit has been stopped, or whether<br>the unit starts running immediately after all stopping conditions (quick<br>stop, faults, and so on) are cleared.|
|4|Pre-charge|0: Stop the DC-link pre-charging, if ongoing.<br>1: Start/continue the DC-link pre-charging.<br>Only used when the DC-link pre-charging is not controlled externally.|
|5|–|Reserved|
|6|–|Reserved|
|7|Fault Reset|0: Do not reset faults.<br>1: Reset active faults.<br>A rising edge (a transition from false to true) on this bit issues a fault reset<br>request.|
|8|–|Reserved|
|9|–|Reserved|
|10|Data Valid|0: Ignore the current incoming process data values, instead use the last<br>processed value whenData Validbit was true.1:<br>Use the current incoming process data values.|
|11|Watchdog|Incoming fieldbus watchdog bit. used for monitoring the fieldbus connec-<br>tion.|
|12|User-defined|These bits are reserved for application-specific advanced control. Select|
|13|User-defined|the valueCTW bit xfor any input parameter to use this signal for the acti-<br>vation of a selected function. For more information, refer to the_Parameter_|
|14<br>15|User-defined<br>User-defined|_Descriptions_chapter in the application guide.|

<span id="page-18"></span>

### 2.5.3 Status Word

**Table 13: iC Active Front End Profile Status Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Ready to Switch On|0: The unit is not ready to run.<br>1: The unit is ready to run.<br>This bit indicates that the unit is ready to start the startup sequence, that<br>is, pre-charging and/or MCB closure, if controlled by the application.<br>There are no active faults and the Switch on Enabled bit is active.|
|1|Converter Ready|0: The unit is not ready to run.<br>1: The unit is ready to run.<br>When this bit is true, it indicates that the unit can be successfully started<br>with the Start bit (bit 3) of the control word.|
|2|Running|0: The unit is not running (modulating).<br>1: The unit is running (modulating).|
|3|Fault|0: No faults active.<br>1: One or more faults active.|
|4|--|Reserved|
|5|Quick Stop Inverse|0: Quick stop is active.<br>1: Quick stop not active.|
|6|--|Reserved|
|7|Warning|0: No active warnings.<br>1: One or more warnings are active.|
|8|--|Reserved|
|9|Control by PLC|0: Fieldbus is not the active control place.<br>1: Fieldbus is the active control place.|
|10|--|Reserved|
|11|Run Enabled|0: Run enable from a dedicated input signal is missing.<br>1: Run enable from a dedicated input signal is present.<br>This bit indicates the state of parameterRun Enable Input(103)|
|12|--|Reserved|
|13|--|Reserved|
|14|--|Reserved|
|15|Watchdog|Outgoing fieldbus watchdog bit, mirroring control word bit Watchdog (bit<br>11).|

## 2.6 CiA 402 Profile

### 2.6.1 Overview

Velocity mode is implemented according to the CiA 402 profile as defined in the CiA 402 standard and state machine diagram.

<span id="page-19"></span>

### 2.6.2 Control Word

**Table 14: Control Word Bits in CiA 402 – Velocity Mode**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Switch On-Off|1 = On.<br>0 = Off.|
|1|Voltage Enable-Disable (coast)|1= No coast stop.<br>0 = Coast stop.|
|2|Quick stop|1= No quick stop.<br>0 = Quick stop.|
|3|Operation Enable-Disable|1 = Enable operation.<br>0 = Disable operation.|
|4|Ramp generator Enable-Disable|1 = Enable ramp generator (RFG).<br>0 = Reset ramp generator.|
|5|Ramp generator Lock-Unlock (freeze)|1 = Unfreeze ramp generator.<br>0= Freeze ramp generator. Freezes the present output frequency<br>(in Hz).|
|6|Reference ramp Enable-Disable (setpoint)|1 = Enable setpoint.<br>0 = Disable setpoint.|
|7|Fault acknowledge (reset)|0⇒1 = Acknowledge faults. Acknowledging is edge triggered,<br>when changing from logic 0 to logic 1.<br>0 = No function.|
|8|Halt (stop)|1 = Motor ramp stop.<br>0 = No function.|
|9|Reserved|Operation mode specific.|
|10|Manufacturer-specific (reserved)|Reserved for future use.|
|11|Manufacturer-specific (reserved)|Reserved for future use.|
|12|Manufacturer-specific (reserved)|Reserved for future use.|
|13|Manufacturer-specific (reserved)|Reserved for future use.|
|14|Manufacturer-specific (reserved)|Reserved for future use.|
|15|Manufacturer-specific (reserved)|Reserved for future use.|

### 2.6.3 Status Word

**Table 15: Status Word Bits in CiA 402 – Velocity Mode**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Ready to switch on|0= Not ready to switch on.<br>1= Ready to switch on.|
|1|Switched on (operational)|0 = Not ready to operate.|
|||1 = Ready to operate.|
|2|Operation enabled|0 = Operation disabled.|
|||1= Operation enabled.|

<span id="page-20"></span>

**Table 15: Status Word Bits in CiA 402 – Velocity Mode -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|3|Fault|0 = No fault.<br>1= Fault present.|
|4|Voltage Enabled-Disabled (coast)|0 = Coast stop activated.<br>1= Coast stop not activated.|
|5|Quick stop|0 = Quick stop activated.<br>1= Quick stop not activated.|
|6|Switching on Enabled-Disabled|0 = Switching on Disabled.<br>1 = Switching on Enabled.|
|7|Warning|0 = There are no warnings.<br>1= A warning has occurred.|
|8|Manufacturer-specific (reserved)|Reserved for future use.|
|9|Control Remote(bus)-Local|0 = The device does not react on commands from fieldbus, be-<br>cause of one of the following reasons:<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|
|10|Target reached (speed=reference)|0 = The motor runs, but the current speed is different from the<br>current speed reference, for example while the speed ramps up or<br>down during start or stop.<br>1= The current motor speed matches the current speed reference<br>within a given tolerance. The tolerance is product-specific.|
|11|Speed limit|0 = The output frequency is within the defined motor limits.<br>1 = The output frequency has exceeded the defined motor limits.<br>The speed limits are set with the parameters:<br>l<br>5.8.3.1 Positive Speed Limit<br>l<br>5.8.3.2 Negative Speed Limit<br>l<br>5.8.3.3 Minimum Speed Limit|
|12|Reserved|Operation-mode specific.|
|13|Reserved|Operation-mode specific.|
|14|Manufacturer-specific (reserved)|Reserved for future use.|
|15|Manufacturer-specific (reserved)|Reserved for future use.|

### 2.6.4 CiA 402 State Machine

In the CiA 402 control profile, the control bits perform different functions:

- Transition 0–3 and 6-7 perform the basic startup and power-down functions.

- Transition 4–5 and 11-12 perform application-oriented control.

- Transition 13–15 perform fault and fault acknowledge functions.

The general state diagram is defined in the CiA 402 standard.

<span id="page-21"></span>

Data objects CiA 402 control word and CiA 402 status word can be used to control the CiA 402 state machine of the drive and to read the state of the CiA 402 state machine of the drive. See descriptions in 2.6.2 <u>Control Word and 2.6.3 Status Word. The possible CiA 402 state</u> machine states and transitions are shown in Figure 1. The state of the CiA 402 state machine of the drive can be changed by writing the corresponding bits 0–3 and 7 to the CiA 402 Control Word data object. The needed bit values for each command are shown in Figure 1.

**Table 16: CiA 402 Control Word Commands**

|**Command**|**Control wor**|**d bits**||||**Transitions**|
|---|---|---|---|---|---|---|
||**Bit 7**|**Bit 3**|**Bit 2**|**Bit 1**|**Bit 0**||
|Shutdown|0|X|1|1|0|2.6.8|
|Switch on|0|0|1|1|1|3|
|Switch on + en-<br>able operation|0|1|1|1|1|3 + 4<sup>(1)</sup>|
|Disable voltage|0|X|X|0|X|7, 9, 10, 12|
|Quick stop|0|X|0|1|X|7, 10, 11|
|Disable opera-|0|0|1|1|1|5|
|tion|||||||
|Enable operation|0|1|1|1|1|4, 16|
|Fault reset||X|X|X|X|15|

_1) Automatic transition to Enable operation state after executing SWITCHED ON state functionality._

If CiA 402 mode is enabled, the state machine will always follow the state of the drive. However, the state machine is controllable via CiA 402 Control Word only if parameter 5.5.1.1 Active Control Place is set to Advanced Control or Fieldbus Control. The table below explains the actions taken in different state transitions and which event triggers which state transition. If the used drive/application does not support different stop bits in Fixed Control Word, the stop method will always be according to set stop function.

**Table 17: State Transition Events and Actions**

|**Transition**|**Event(s)**|**Action(s)**|**Drive state**|
|---|---|---|---|
|0|Automatic transition after power-on or<br>reset|Self-initialization is performed|–|
|1|Automatic transition after drive status<br>is**ready**.|None|Start Interlock|
|2, 6|Shutdown command|None|Drive Off|
|3|Shutdown command|None|Drive Ready|
|4|Enable operation command|Drive function is enabled|Running Disabled Reference 0.0 rpm|
|5|Disable operation command|Drive function ramp stop|Stopping|
|7|Disable voltage or quick stop com-<br>mand|None|Quick Stop/Drive Off|
|8|Shutdown command|Ramp stop|Stopping|
|9, 12|Disable voltage command|Coast stop|Start Interlock|
|10|Disable voltage command|None|Start Interlock|
|11|Quick stop command|Quick stop|Quick Stop|
|13|Fault signal|Go to fault state|Fault! Start Blocked|

![](_img/p0021-08.png){width=720px}

<span id="page-22"></span>

**Table 17: State Transition Events and Actions -** (continued)

![](_img/p0022-02.png){width=698px}

**Figure 1: CiA 402 General State Diagram**

### 2.6.5 Configuring Quick Start

##### Prerequisites:

The drive is connected to mains, is powered on, and reports _Start Interlock_ .

1. Type in motor nameplate data and perform AMA.

- Wait for AMA to be completed.

- 2. Write 0x0006 in the CTW.The drive reports _Motor Off_ .

- 3. Write 0x0007 in the CTW.

   - The drive reports _Drive Ready_ .

4. Write 0x000F in the CTW.

<span id="page-23"></span>

The drive reports _Running Disabled Reference 0.0 rpm_ .

5. Write 0x007F in the CTW.
The drive reports _Running at Standstill_ .
The reference can now be changed and the motor follows the requested reference.

<span id="page-24"></span>
