# 2 Product Overview

## 2.1 PROFINET Features and Technical Data

Fieldbus options for iC7 series drives and power converters are integrated in the control board. Fieldbuses are enabled on communication interfaces X1 and X2 only. Modbus TCP is offered as standard, and other protocols such as PROFINET RT can be selected in the configurator when ordering a drive or power converter, or alternatively, they can be activated later by a proof-of-purchase token.

**Table 3: PROFINET Model Codes**

|**Model code**|**Description**|
|---|---|
|+BAPR|PROFINET RT OS7PR|

PROFINET is the Ethernet-based automation standard of PROFIBUS and PROFINET International (PI) for the implementation of an integrated and consistent automation solution based on Industrial Ethernet. PROFINET supports the integration of distributed field devices and time-critical applications in switched Ethernet networks. It also supports the integration of component-based distributed automation systems for vertical and horizontal integration of networks.

**Table 4: PROFINET Features**

|**Feature**|**Technical data**|
|---|---|
|Cyclic response|1 ms update cycle|
||PROFINET RT Conformance Class B (CC-B)|
||Data consistency with submodule|
|Diagnostics|PROFINET Extended Diagnostics|
||PROFINET Diagnostics (ALARM CR)|
|Connection|MRP (Media Redundancy Protocol)|
||System Redundancy S2|
||LLDP/SNMP|
||Netload Class III, Advanced robustness against net load|
||IPv4|
||Addressing mode: DCP, STATIC, DHCP/BOOTP|
||Number of communication application relations (AR): 3|
|System integration|GSDML files for iC7-Automation application software are available at www.danfoss.com/<br>en/products/dds/low-voltage-drives/ic7-drives/ic7-automation/#tab-software<br>.<br>For information regarding the integration into 3rd party PROFINET-IO controller systems,<br>see the application guides onhttps://www.danfoss.com<br>.|
|PROFIenergy|Version 1.3|

## 2.2 Communication Profiles and Objects

The iC7 series complies with PROFINET and PROFIdrive standards, mandatory PNU objects, PROFINET Extended Diagnostics, and a range of vendor-specific profiles for product-specific applications.

**Table 5: Communication Profiles and Supported Applications**

|**Profile**|**Industry**|**Motion**|**Active Front End**|
|---|---|---|---|
|PROFIdrive Application Class 0|–|–|X|
|PROFIdrive Application Class 1|X|X|–|

<span id="page-11"></span>

iC7-Automation PROFINET > Operating Guide > Product Overview

**Table 5: Communication Profiles and Supported Applications -** (continued)

|**Profile**|**Industry**|**Motion**|**Active Front End**|
|---|---|---|---|
|PROFIenergy version 1.3|X|X|X|
|PROFIdrive standard PNUs|X|X|X|
|CiA402 CANopen Profile|X|X|–|
|iC Speed Profile|X|X|–|
|iC Motion Profile|–|X|–|
|iC Active Front End Profile|–|–|X|

## 2.3 iC Speed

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

<span id="page-12"></span>

**Table 6: iC Speed Profile Control Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|10|Data valid|0: Ignore the current process data. This is linked to the submodule where<br>the CTW is present. If signals are to be covered, the CTW/STW profile (for<br>example, the iC Speed profile) must be part of the signals list.<br>1: Use process data (controlled by PLC).<br>Use the previously processed data when the data valid bit was true (no<br>control by PLC).|
|11|Reserved|Reserved for future use.|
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

<span id="page-13"></span>

**Table 7: iC Speed Profile Status Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|9|Bus control/Local operation|0 = The device does not react on commands from the fieldbus, for 1 of the<br>following reasons:<br>l<br>CTW bit 10 = 0.<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|
|10|Frequency limit|0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group5.8.3<br>Speed Limits and Monitors.|
|11|Operation|0 = There are no active start requests, and the process does not run. The<br>motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any<br>time.|
|12|Reserved|Reserved.|
|13|Reserved|Reserved.|
|14|User-defined|These bits are reserved for application-specific advanced control. For|
|15|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|

## 2.4 iC Motion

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

|**Coding**|**Data type**|**Range of values**|**Resolution**|**Length**|
|---|---|---|---|---|
|113|N2|-200% ≤ I ≤ (200-2<sup>-14</sup>)%|2<sup>-14</sup>= 0.006 1%|2 Octet|

Coding:

- Representation in twos complement, the most significant bit (MSB) is the bit after the sign bit (SN) of the 1st octet.

- SN = 0: positive numbers including 0.

- SN = 1: negative numbers.

### 2.4.4 Position Reference and Actual Position

Position values are expressed in 32-bit signed position units. The units are scaled by parameters 5.13.4.4 Position Unit Numerator and 5.13.4.5 Position Unit Denominator.

## 2.5 iC Active Front End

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

## 2.6 PROFIdrive Application Class 1

### 2.6.1 Overview

Standard telegram 1 is implemented according to PROFIdrive Application Class 1 profile as defined in the PROFIdrive standard and state machine diagram. It can be used with iC7 series motor applications.

<span id="page-19"></span>

### 2.6.2 Control Word

**Table 14: Control Word Bits in PROFIdrive Standard Telegram 1**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|On-Off|0: Off.<br>1: On.|
|1|Coast stop|0: Coast stop.<br>1: No coast stop.|
|2|Quick stop|0: Quick stop.<br>1: No quick stop.|
|3|Operation|0: Disable operation.<br>1: Enable operation.|
|4|Ramp generator|0: Reset ramp generator. The output of the RFG is set to 0. The drive decel-<br>erates along the current limit or along the voltage limit of the DC link.<br>1: Enable ramp generator (RFG).|
|5|Freeze|0: Freeze ramp generator. Freezes the present output frequency (in Hz).<br>1: Unfreeze ramp generator.|
|6|Enable setpoint|0: Disable setpoint.<br>1: Enable setpoint.|
|7|Fault acknowledge|0: No function.<br>0⇒1: Acknowledge faults.<sup>(1)</sup>|
|8|Jog 1|0: Jog 1 off.<br>1: Jog 1 on.<br>Operation is enabled, drive is at standstill, and STW1 bit 4, 5, 6: 0. The<br>drive runs up along the ramp to jogging setpoint 1.|
|9|Jog 2|0: Jog 2 off.<br>1: Jog 2 on.<br>Operation is enabled, drive is at standstill, and STW1 bit 4, 5, 6: 0. The<br>drive runs up along the ramp to jogging setpoint 2.|
|10|Control by PLC|0: Ignores the current process data. This is linked to a submodule where<br>the CTW is present. If signals are to be covered, the CTW/STW profile (for<br>example, the iC Speed Profile) must be part of the signals list.<br>1: Uses process data (controlled by PLC).|
|11|–|Reserved|
|12|User-defined|These bits are reserved for application-specific advanced control. For|
|13|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|
|14<br>15|User-defined<br>User-defined||

_1) Acknowledging is edge-triggered, when changing from logic 0 to logic 1._

<span id="page-20"></span>

### 2.6.3 Status Word

**Table 15: Status Word Bits in PROFIdrive Standard Telegram 1**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Ready to switch on|0: Not ready to switch on.<br>1: Ready to switch on.|
|1|Ready to operate|0: Not ready to operate.<br>1: Ready to operate.|
|2|Operation enabled|0: Operation disabled.<br>1: Operation enabled.|
|3|Operation fault|0: No fault.<br>1: Fault present.|
|4|Coast stop|0: Coast stop activated (OFF2).<br>1: Coast stop not activated (No OFF2).|
|5|Quick stop|0: Quick stop activated (OFF3).<br>1: Quick stop not activated (No OFF3).|
|6|Switching on inhibited|0: Switching on not inhibited.<br>1: Switching on inhibited.|
|7|Warning|0: There are no warnings.<br>1: A warning has occurred.|
|8|Speed error within/out of tolerance range|0: The motor runs, but the present speed is more than 1% different from<br>the reference. It could, for example, be the case while the speed ramps<br>up/down during start/stop.<br>1: The present motor speed matches the present speed reference within<br>1% of motor nominal speed.|
|9|Fieldbus control active/inactive|0: The device does not react on commands from fieldbus.<sup>(1)</sup><br>1: The device is controlled and reacting to I/O and process data.|
|10|Speed reached/Speed not reached|0: The actual speed is below the comparison value set with parameter<br>Limit Supervision 1 Threshold(5253).<br>1: The actual speed is above the comparison value set with parameter<br>Limit Supervision 1 Threshold(5253).|
|11|Reserved|Reserved|
|12|Reserved|Reserved|
|13|Reserved|Reserved|
|14|Reserved|Reserved|
|15|Reserved|Reserved|

_1) The reason why the device does not react to commands can be:_

• . _Fieldbus is not the active control place._

• . _Fieldbus signals are not configured to be part of the Advanced Control Place._

### 2.6.4 PROFIdrive State Machine

In the PROFIdrive control profile, the control bits perform different functions:

- 0–3 perform the basic startup and power-down functions.

- 4–10 perform application-oriented control.

<span id="page-21"></span>

- 12–15 can be configured for different purposes.

See <u>Figure 1</u> for the basic state transition diagram, where control bits 0–3 control the transitions and the corresponding status bit indicates the actual state. The black dots indicate the priority of the control signals. Fewer dots indicate lower priority, and more dots indicate higher priority.

The general state diagram is defined in the PROFIdrive standard.

![](_img/p0021-04.png){width=682px}

**Figure 1: General State Diagram**

## 2.7 Submodules

In iC7 series, the exchange of process data values is done through submodules:

- Profile signals

- Process data input and output signals. The available signal content can be browsed in the iC7-Automation device description files (see <u>4.7 GSDML File (Device Description File)</u> for further information).

**Table 16: Submodule Sizes**

|**Application**|**Cyclic input data**|**Cyclic output data**|
|---|---|---|
|PROFIdrive Standard telegram 1|[STW] [MAV]|[CTW] [REF]|
|iC Speed Profile|[STW] [MAV]|[CTW] [REF]|
|iC Active Front End Profile|[STW] [MAV]|[CTW] [REF]|
|CTW2/STW2|[STW2]|[CTW2]|

<span id="page-22"></span>

**Table 17: Signal Module Sizes**

|**Application**|**Cyclic input data**|**Cyclic output data**|
|---|---|---|
|Industry|4 signals (16 bytes)|4 signals (16 bytes)|
||8 signals (32 bytes)|8 signals (32 bytes)|
||12 signals (48 bytes)|12 signals (48 bytes)|
||16 signals (64 bytes)|16 signals (64 bytes)|
||20 signals (80 bytes)|20 signals (80 bytes)|
|Motion|4 signals (16 bytes)|4 signals (16 bytes)|
||8 signals (32 bytes)|8 signals (32 bytes)|
||12 signals (48 bytes)|12 signals (48 bytes)|
||16 signals (64 bytes)|16 signals (64 bytes)|
||20 signals (80 bytes)|20 signals (80 bytes)|
|Active Front End|4 signals (16 bytes)|–|
||8 signals (32 bytes)||
||12 signals (48 bytes)||
||16 signals (64 bytes)||
||20 signals (80 bytes)||

Each of the selections in a signal module can comprise the following data types:

- Boolean

- Unsigned 8/16/32

- Signed 8/16/32

- Float 32

The buffer size adapts to the data type of the selected signals. If a Boolean type is mapped, only bit 0 is used in the selected signal address, and the remaining 7 bits are not used. The actual interpretation of the value that is read or written depends on the data type and representation. For example, motor current is a real-type 32-bit value that is represented as float, and publishing the motor current as an actual value does not need any scaling and factoring.

## 2.8 Functional Extension Options

Each functional extension option is defined by its own PROFINET device model with a module and submodule(s)

Slot 1 contains the application and the subsequent slots contain the installed options. Each option supports a module access point (MAP), and other submodules contain the process data.

<span id="page-23"></span>

iC7-Automation PROFINET > Operating Guide > Product Overview

![](_img/p0023-01.png){width=682px}

**Figure 2: Example of a PROFINET Device Model with Functional Extension Options Installed in an iC7-Automation Drive**

IMPORTANT: The Encoder/Resolver Option OC7M0 must be installed in option slot A. This means that data access to the encoder/resolver option is done via slot 2, if the Basic I/O option is not installed, or slot 3, if the Basic I/O option is installed. For more information on option slot locations, refer to the product-specific design guide.

## 2.9 Network Topologies

### 2.9.1 Overview

Communication interface X1/X2 is used for fieldbus connection.

The communication interface in the iC7 drives and power converters has 2 Ethernet ports (X1 and X2) and an embedded switch with 2 Ethernet RJ45 connectors. It has 1 MAC and IP address, and is considered a single device in the network. The communication interface supports 3 network topologies:

- Line topology

- Star topology

- Ring topology

### 2.9.2 Line Topology

In many applications, line topology enables simpler cabling and the use of fewer Ethernet switches. Observe network performance and the number of devices in a line topology. Too many devices in a line may exceed network update time limits.

**NOTICE**

When line topology is used, take precautions to avoid timeout in the PLC when more than 8 drives or power converters are installed in series. Each drive or power converter in the network adds a small delay to the communication due to the built-in Ethernet switch. When the update time is too short, the delay can lead to a timeout in the PLC.

l Set the update time as shown in the table. The numbers given are typical values and can vary from installation to installation.

|**Number of units connected in series**|**Minimum update time [ms]**|
|---|---|
|<8|2|
|8–16|4|
|16–32|8|
|33–50|16|
|>50|Not recommended|

<span id="page-24"></span>

IMPORTANT: Using tools such as MyDrive® Insight may influence system performance in a line topology.

![](_img/p0024-02.png){width=682px}

**Figure 3: Example of Line Topology**

**NOTICE**

Installing drives or power converters of different current ratings in line topology may result in unwanted fieldbus timeout messages in the event log.

- Mount the drives or power converters with the longest discharge time first in the line topology. In normal operation, the drives or power converters with bigger current ratings have a longer discharge time.

### 2.9.3 Star Topology

In a star network, all devices are connected to the same switch or switches. Star topology reduces the damage caused by a single cable failure. In a star topology, a single cable failure affects a single device instead of all devices in the network. In many applications, this topology enables simpler cabling depending on the location and distance of the device.

<span id="page-25"></span>

![](_img/p0025-01.png){width=682px}

**Figure 4: Example of Star Topology**

### 2.9.4 Ring Topology

Ring topology enables the same simpler cabling and reduced cabling costs as line topology, but also reduces the damage caused by a single cable failure in a similar manner as star topology.

**NOTICE**

When ring topology is used, take precautions to avoid timeout in the PLC when more than 8 drives or power converters are installed in series. Each drive or power converter in the network adds a small delay to the communication due to the built-in Ethernet switch. When the update time is too short, the delay can lead to a timeout in the PLC.

l Set the update time as shown in the table. The numbers given are typical values and can vary from installation to installation.

|**Number of units connected in series**|**Minimum update time [ms]**|
|---|---|
|<8|2|
|8–16|4|
|16–32|8|
|33–50|16|
|>50|Not recommended|

The ring topology protocol depends on the protocol in use.

For PROFINET, the Media Redundancy Protocol (MRP) is used. The MRP is designed to react deterministically on a cable failure. One of the nodes in the network has the role of Media Redundancy Manager (MRM), which observes and controls the ring topology to react to network faults. Usually this device is a PLC or network switch.

<span id="page-26"></span>

![](_img/p0026-01.png){width=682px}

**Figure 5: Example of Ring Topology**

## 2.10 System Redundancy

To maximize operational continuity and minimize potential downtime in critical infrastructure, PROFINET incorporates advanced redundancy paradigms. S2 redundancy is a central methodology, and is designed to strengthen overall system reliability and ensure uninterrupted process availability. **S2** stands for a single NAP with 2 ARs.

#### S2 redundancy architecture

PROFINET S2 redundancy, as defined in the PROFINET standard, is a system architecture where 2 automation IO-Controllers, denoted as Primary and Backup, are simultaneously networked to a single field device (IO-Device). Both controllers establish parallel, sustained communication links with the IO-Device. However, only the Primary controller actively governs process operations under normal circumstances. The Backup controller continuously monitors the system and maintains a passive, synchronized state. If the Primary IOController fails or loses communication, the Backup controller takes control instantaneously.

<span id="page-27"></span>

![](_img/p0027-01.png){width=682px}

**Figure 6: S2 Redundancy**

![](_img/p0027-03.png){width=696px}

iC7 supports PROFINET S2 with the use of a single PROFINET interface (NAP) and 2 SR-ARs: 1 connection to each PROFINET IO-Controller. Redundant PROFINET IO-Controllers have parallel access to the iC7 SR-PROFINET device.

#### Operational principles

In an S2-redundant configuration, the IO-Device is engineered to support concurrent logical connections with both Primary and Backup controllers. Real-time exchange of process data and device status is maintained with both controllers, guaranteeing that the Backup remains fully synchronized with the latest process state.

If the Primary controller fails, switching to the Backup controller occurs autonomously and with minor latency. Operational integrity and continuity are sustained without manual intervention. This redundancy mechanism is useful in sectors with strict reliability requirements, such as chemical processing, power generation, and other mission-critical industrial domains.

The key features of S2 redundancy are:

- Dual controller connectivity: The IO-Device maintains persistent, simultaneous connections with both Primary and Backup controllers, ensuring continuous redundancy coverage.

- Autonomous seamless switchover: If the Primary controller fails, the system architecture facilitates the immediate and automatic transition of process control to the Backup controller and eliminates operational disruptions.

<span id="page-28"></span>

- Controller-level redundancy: S2 redundancy exclusively addresses controller redundancy, without needing redundant network topologies. S2 redundancy streamlines system design and deployment compared to alternative redundancy classes such as R1 or R2, which require additional hardware support.

- Continuous data synchronization: The Backup controller receives uninterrupted updates of process data and device status, which guarantees readiness for takeover.

The advantages of implementing S2 redundancy include:

- Maximized system availability enables prompt and automatic failover between controllers, significantly reducing the risk of process downtime and production losses.

- The cost-optimized redundancy achieves high system resilience and redundancy without the requirement for additional network infrastructure, contributing to economical deployment.

- The broad applicability and scalability of S2 redundancy offer a robust and scalable solution for diverse industrial environments where uninterrupted controller operation is required.

S2 redundancy, as specified in the PROFINET standard, provides a rigorous, efficient, and cost-effective approach for enhancing system dependability in industrial automation. By enabling dual-controller management of a single IO-Device and supporting seamless failover processes, S2 redundancy ensures that critical operations continue without interruption, even if a fault occurs in the controller. As such, S2 redundancy is a fundamental consideration in the design of high-availability, safety-critical automation infrastructures.

<span id="page-29"></span>
