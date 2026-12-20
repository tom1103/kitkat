# 10 Appendix

## 10.1 PROFIdrive - Standard Telegram 1

### 10.1.1 Overview

Standard telegram 1 is implemented according to PROFIdrive Application Class 1 profile as defined in the PROFIdrive standard and state machine diagram. It can be used with iC7 series motor applications.

### 10.1.2 Control Word

**Table 113: Control Word Bits in PROFIdrive Standard Telegram 1**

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
|10<br>11|Control by PLC<br>–|0: Ignores the current process data. This is linked to a submodule where<br>the CTW is present. If signals are to be covered, the CTW/STW profile (for<br>example, the iC Speed Profile) must be part of the signals list.<br>1: Uses process data (controlled by PLC).<br>Reserved|

<span id="page-453"></span>

**Table 113: Control Word Bits in PROFIdrive Standard Telegram 1 -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|12|User-defined|These bits are reserved for application-specific advanced control. For|
|13|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|
|14|User-defined||
|15|User-defined||

_1) Acknowledging is edge-triggered, when changing from logic 0 to logic 1._

### 10.1.3 Status Word

**Table 114: Status Word Bits in PROFIdrive Standard Telegram 1**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Ready to switch on|0 = Not ready to switch on.<br>1 = Ready to switch on.|
|1|Ready to operate|0 = Not ready to operate.<br>1 = Ready to operate.|
|2|Operation enabled|0 = Operation disabled.<br>1 = Operation enabled.|
|3|Operation fault|0 = No fault.<br>1 = Fault present.|
|4|Coast stop|0 = Coast stop activated (OFF2).<br>1 = Coast stop not activated (No OFF2).|
|5|Quick stop|0 = Quick stop activated (OFF3).<br>1 = Quick stop not activated (No OFF3).|
|6|Switching on inhibited|0 = Switching on not inhibited.<br>1 = Switching on inhibited.|
|7|Warning|0 = There are no warnings.<br>1 = A warning has occurred.|
|8|Speed=reference/Speed<>reference|0 = The motor runs, but the current speed is different from the current<br>speed reference. This can happen, for example, when the speed ramps up<br>or down during start or stop.<br>1 = The current motor speed matches the current speed reference within<br>a given tolerance. The tolerance is product specific.|
|9|Bus control/Local operation|0 = The device does not react on commands from fieldbus, because of<br>one of the following reasons:<br>l<br>CTW bit 10 = 0.<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|

<span id="page-454"></span>

**Table 114: Status Word Bits in PROFIdrive Standard Telegram 1 -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|10|Frequency limit ok/Out of frequency limit|0 = The output frequency has exceeded the defined motor limits given by<br>parameters.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group5.8.3<br>Speed Limits and Monitors.|
|11|User-defined|These bits enable the mapping of application functionality of the drive to|
|12<br>13|User-defined<br>User-defined|the status word. Mapping is done through parameters. For more informa-<br>tion, refer to the_Parameter Descriptions_chapter in the application guide.|
|14|User-defined||
|15|User-defined||

### 10.1.4 PROFIdrive State Machine

In the PROFIdrive control profile, the control bits perform different functions:

- 0–3 perform the basic startup and power-down functions.

- 4–10 perform application-oriented control.

- 12–15 can be configured for different purposes.

See <u>Figure 151</u> for the basic state transition diagram, where control bits 0–3 control the transitions and the corresponding status bit indicates the actual state. The black dots indicate the priority of the control signals. Fewer dots indicate lower priority, and more dots indicate higher priority.

The general state diagram is defined in the PROFIdrive standard.

![](_img/p0454-10.png){width=682px}

**Figure 151: General State Diagram**

<span id="page-455"></span>

## 10.2 iC Speed Profile

### 10.2.1 Overview

The iC Speed profile is used with the iC7 series motor applications. The iC Speed profile differs from the PROFIdrive profile, because it does not have a state machine. It is only controlled by the actual state 1/0 of the control bits, not the sequence in which they are manipulated.

### 10.2.2 Control Word

**Table 115: iC Speed Profile Control Word Bits**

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

<span id="page-456"></span>

**Table 115: iC Speed Profile Control Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|12|User-defined|These bits are reserved for application-specific advanced control. Select|
|13|User-defined|the valueCTW bit xfor any input parameter to use this signal for the acti-<br>vation of a selected function. For more information, refer to the_Parameter_|
|14|User-defined|_Descriptions_chapter.|
|15|User-defined||

_1) Edge-triggered from 0 to 1 to reset the fault._

### 10.2.3 Status Word

**Table 116: iC Speed Profile Status Word Bits**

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

<span id="page-457"></span>

**Table 116: iC Speed Profile Status Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|10|Frequency limit|0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group5.8.3<br>Speed Limits and Monitors.|
|11|Operation|0 = There are no active start requests, and the process does not run. The<br>motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any<br>time.|
|12|Reserved|Reserved.|
|13|Reserved|Reserved.|
|14|User-defined|These bits are reserved for application-specific advanced control. For|
|15|User-defined|more information, refer to the_Parameter Descriptions_chapter.|

## 10.3 iC Motion Profile

### 10.3.1 Overview

The iC Motion profile is used with the motion features of iC7-Automation and consists of:

- Motion-specific control word, speed reference, and position reference for controlling the drive.

- Motion-specific status word, actual speed, and actual position as status.

**Table 117: Telegram Layout**

||**Word 1**|**Word 2**|**Word 3 and 4**|
|---|---|---|---|
|**Input to drive**|Control word|Speed reference|Position reference|
|**Output from drive**|Status word|Actual speed|Actual position|

Fieldbus reference is the default selection as the source for speed and position reference in the 5.5 Control Places parameters but the references can be ignored if the Control Places settings are modified.

### 10.3.2 iC Motion Profile Control and Status Words

The iC Motion profile control and status words are based on the iC speed profile, with the addition of the most used signals for positioning and synchronizing. The Motion-specific signals require the selection of the appropriate operating mode, see parameter

#### 5.4.2.16 Operation Mode.

**Table 118: Control Word**

|**Bit**|**Name**|**Description**|
|---|---|---|
|0|Preset position reference Bit 0|000 = Preset Position Ref. 1|
|1<br>2|Preset position reference Bit 1<br>Preset position reference Bit 2|001 = Preset Position Ref. 2<br>010 = Preset Position Ref. 3<br>011 = Preset Position Ref. 4<br>100 = Preset Position Ref. 5<br>101 = Preset Position Ref. 6<br>110 = Preset Position Ref. 7<br>111 = Preset Position Ref. 8|

<span id="page-458"></span>

**Table 118: Control Word -** (continued)

|**Bit**|**Name**|**Description**|
|---|---|---|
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
|14<br>15|User-defined<br>User-defined||

_1) Acknowledge is edge-triggered, when the logic is changed from 0 to 1. Faults can only be acknowledged is the triggering condition has been removed and any required acknowledgment has been done._

The basic commands such as Start and Coast are configured via 5.5 Control Places. By default, the commands are mapped to the corresponding control word bits, but that can change if the Control Places settings are modified. The Motion-specific commands are not available for configuration in Control Places, but the logic when mapping these signals to digital inputs is “OR”.

**Table 119: Status Word**

|**Bit**|**Name**|**Description**|
|---|---|---|
|0|Control Ready|0 = The device controls are not ready and do not react to process data.|
|||1 = The device controls are ready and react to process data.|
|1|Drive Ready|0 = The device is not ready for operation. This status does not involve<br>faults and warnings as they are indicated in their respective bits else-<br>where.|
|||1 = The device is ready for operation.|

<span id="page-459"></span>

**Table 119: Status Word -** (continued)

|**Bit**|**Name**|**Description**|
|---|---|---|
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
|12|Target position reached|0 = Target position is not reached.<br>1 = Target position is reached within the window defined by parameter<br>5.14.2.18 On-target Windowaround the position reference.|
|13|Superimposed target reached|0 = Superimposed movement is not completed.<br>1 = Superimposed movement is completed.|

<span id="page-460"></span>

**Table 119: Status Word -** (continued)

|**Bit**|**Name**|**Description**|
|---|---|---|
|14|User-defined|These bits are reserved for application-specific advanced control. For|
|15|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|

### 10.3.3 Speed Reference and Actual Speed

The speed values are represented by the N2 format, a 16-bit normalized value defined in the PROFIdrive profile. They are represented in percent of nominal motor speed.

#### PROFIdrive profile definition of N2

N2 is a linear normalized value. 0% corresponds to 0 (0x0), 100% corresponds to 2<sup>14</sup> (0x4000).

**Table 120: Range of N2 values**

|**Coding**<br>113|**Data type**<br>N2|**Range of values**<br>-200% ≤ I ≤ (200-2<sup>-14</sup>)%|**Resolution**<br>2<sup>-14</sup>= 0.006 1%|**Length**<br>2 Octet|
|---|---|---|---|---|

Coding:

- Representation in twos complement, the most significant bit (MSB) is the bit after the sign bit (SN) of the 1st octet.

- SN = 0: positive numbers including 0.

- SN = 1: negative numbers.

### 10.3.4 Position Reference and Actual Position

Position values are expressed in 32-bit signed position units. The units are scaled by parameters 5.13.4.4 Position Unit Numerator and 5.13.4.5 Position Unit Denominator.

<span id="page-461"></span>

<span id="page-462"></span>

![](_img/p0462-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
