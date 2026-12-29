# 10 Appendix

## 10.1 PROFIdrive - Standard Telegram 1

### 10.1.1 Overview

Standard telegram 1 is implemented according to PROFIdrive Application Class 1 profile as defined in the PROFIdrive standard and state machine diagram. It can be used with iC7 series motor applications.

### 10.1.2 Control Word

**Table 113: Control Word Bits in PROFIdrive Standard Telegram 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>On-Off</td><td>0: Off.<br>1: On.</td></tr>
<tr><td>1</td><td>Coast stop</td><td>0: Coast stop.<br>1: No coast stop.</td></tr>
<tr><td>2</td><td>Quick stop</td><td>0: Quick stop.<br>1: No quick stop.</td></tr>
<tr><td>3</td><td>Operation</td><td>0: Disable operation.<br>1: Enable operation.</td></tr>
<tr><td>4</td><td>Ramp generator</td><td>0: Reset ramp generator. The output of the RFG is set to 0. The drive decel-erates along the current limit or along the voltage limit of the DC link.<br>1: Enable ramp generator (RFG).</td></tr>
<tr><td>5</td><td>Freeze</td><td>0: Freeze ramp generator. Freezes the present output frequency (in Hz). 1: Unfreeze ramp generator.</td></tr>
<tr><td>6</td><td>Enable setpoint</td><td>0: Disable setpoint.<br>1: Enable setpoint.</td></tr>
<tr><td>7</td><td>Fault acknowledge</td><td>0: No function.<br>0 ⇒ 1: Acknowledge faults.<sup>(1)</sup></td></tr>
<tr><td>8</td><td>Jog 1</td><td>0: Jog 1 off.<br>1: Jog 1 on.<br>Operation is enabled, drive is at standstill, and STW1 bit 4, 5, 6: 0. The drive runs up along the ramp to jogging setpoint 1.</td></tr>
<tr><td>9</td><td>Jog 2</td><td>0: Jog 2 off.<br>1: Jog 2 on.<br>Operation is enabled, drive is at standstill, and STW1 bit 4, 5, 6: 0. The drive runs up along the ramp to jogging setpoint 2.</td></tr>
<tr><td>10</td><td>Control by PLC</td><td>0: Ignores the current process data. This is linked to a submodule where the CTW is present. If signals are to be covered, the CTW/STW profile (for example, the iC Speed Profile) must be part of the signals list.<br>1: Uses process data (controlled by PLC).</td></tr>
<tr><td>11</td><td>–</td><td>Reserved</td></tr>
</table>
</div>

<span id="page-453"></span>

**Table 113: Control Word Bits in PROFIdrive Standard Telegram 1 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>12</td><td>User-defined</td><td rowspan="4">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter in the appli-cation guide.</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

_1) Acknowledging is edge-triggered, when changing from logic 0 to logic 1._

### 10.1.3 Status Word

**Table 114: Status Word Bits in PROFIdrive Standard Telegram 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready to switch on</td><td>0 = Not ready to switch on.<br>1 = Ready to switch on.</td></tr>
<tr><td>1</td><td>Ready to operate</td><td>0 = Not ready to operate.<br>1 = Ready to operate.</td></tr>
<tr><td>2</td><td>Operation enabled</td><td>0 = Operation disabled.<br>1 = Operation enabled.</td></tr>
<tr><td>3</td><td>Operation fault</td><td>0 = No fault.<br>1 = Fault present.</td></tr>
<tr><td>4</td><td>Coast stop</td><td>0 = Coast stop activated (OFF2).<br>1 = Coast stop not activated (No OFF2).</td></tr>
<tr><td>5</td><td>Quick stop</td><td>0 = Quick stop activated (OFF3).<br>1 = Quick stop not activated (No OFF3).</td></tr>
<tr><td>6</td><td>Switching on inhibited</td><td>0 = Switching on not inhibited.<br>1 = Switching on inhibited.</td></tr>
<tr><td>7</td><td>Warning</td><td>0 = There are no warnings.<br>1 = A warning has occurred.</td></tr>
<tr><td>8</td><td>Speed=reference/Speed&lt;&gt;reference</td><td>0 = The motor runs, but the current speed is different from the current speed reference. This can happen, for example, when the speed ramps up or down during start or stop.<br>1 = The current motor speed matches the current speed reference within a given tolerance. The tolerance is product specific.</td></tr>
<tr><td>9</td><td>Bus control/Local operation</td><td>0 = The device does not react on commands from fieldbus, because of one of the following reasons:<br>• CTW bit 10 = 0.<br>• HMI is in local mode.<br>• MyDrive® Insight has taken control.<br>• Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.</td></tr>
</table>
</div>

<span id="page-454"></span>

**Table 114: Status Word Bits in PROFIdrive Standard Telegram 1 -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Frequency limit ok/Out of frequency limit</td><td>0 = The output frequency has exceeded the defined motor limits given by parameters.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group 5.8.3 Speed Limits and Monitors.</td></tr>
<tr><td>11</td><td>User-defined</td><td rowspan="5">These bits enable the mapping of application functionality of the drive to the status word. Mapping is done through parameters. For more informa-tion, refer to the Parameter Descriptions chapter in the application guide.</td></tr>
<tr><td>12</td><td>User-defined</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0+1</td><td>Preset reference selector</td><td>00: Preset reference 1<br>01: Preset reference 2<br>10: Preset reference 3<br>11: Preset reference 4</td></tr>
<tr><td>2</td><td>Reserved</td><td>Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure compatibility with future extensions of the control word.</td></tr>
<tr><td>3</td><td>No coast/Coast</td><td>0: Causes the drive to immediately coast the motor.<br>1: No function.</td></tr>
<tr><td>4</td><td>No quick stop/Quick stop</td><td>0: Quick stops the drive and ramps down the motor speed to stop as de-fined with the quick stop ramp parameter.<br>1: No function.</td></tr>
<tr><td>5</td><td>No hold/Hold output frequency</td><td>0: Hold the present output frequency (in Hz).<br>1: No function.</td></tr>
<tr><td>6</td><td>Start/No start</td><td>0: Stops the drive and ramps down the motor speed as defined with the ramp-down parameter.<br>1: If the other starting conditions are fulfilled, this selection allows the drive to start the motor.</td></tr>
<tr><td>7</td><td>Reset</td><td>0: No function.<br>0 ⇒ 1: Reset faults.<sup>(1)</sup></td></tr>
<tr><td>8</td><td>Jog/No jog</td><td>0: No function.<br>1: Sets the output frequency to the jog speed defined with the jog speed parameter.</td></tr>
<tr><td>9</td><td>Ramp select</td><td>0: Ramp 1 is active.<br>1: Ramp 2 is active.</td></tr>
<tr><td>10</td><td>Data valid</td><td>0: Ignore the current process data. This is linked to the submodule where the CTW is present. If signals are to be covered, the CTW/STW profile (for example, the iC Speed profile) must be part of the signals list.<br>1: Use process data (controlled by PLC).<br>Use the previously processed data when the data valid bit was true (no control by PLC).</td></tr>
<tr><td>11</td><td>Reserved</td><td>Reserved for future use.</td></tr>
</table>
</div>

<span id="page-456"></span>

**Table 115: iC Speed Profile Control Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>12</td><td>User-defined</td><td rowspan="4">These bits are reserved for application-specific advanced control. Select the value CTW bit xfor any input parameter to use this signal for the acti-vation of a selected function. For more information, refer to the Parameter Descriptionschapter.</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

_1) Edge-triggered from 0 to 1 to reset the fault._

### 10.2.3 Status Word

**Table 116: iC Speed Profile Status Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Control ready</td><td>0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.</td></tr>
<tr><td>1</td><td>Frequency converter ready</td><td>0 = The frequency converter is not ready for operation. This status does not involve faults and warnings as they are indicated in their respective bits elsewhere.<br>1 = The frequency converter is ready for operation.</td></tr>
<tr><td>2</td><td>Coast</td><td>0 = The frequency converter has an active coast signal and has released the motor.<br>1 = There are no active coast signals, and the motor can start when a start signal is given.</td></tr>
<tr><td>3</td><td>Fault</td><td>0 = There are no faults.<br>1 = A fault has occurred, and an acknowledge signal is required to re-es-tablish operation.</td></tr>
<tr><td>4</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>5</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>6</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>7</td><td>Warning</td><td>0 = There are no warnings.<br>1 = A warning is active.</td></tr>
<tr><td>8</td><td>Speed=reference</td><td>0 = The motor runs, but the current speed is different from the current speed reference, for example, while the speed ramps up or down during start or stop.<br>1 = The current motor speed matches the current speed reference within a given tolerance. The tolerance is product-specific.</td></tr>
<tr><td>9</td><td>Bus control/Local operation</td><td>0 = The device does not react on commands from the fieldbus, for 1 of the following reasons:<br>• CTW bit 10 = 0.<br>• HMI is in local mode.<br>• MyDrive® Insight has taken control.<br>• Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.</td></tr>
</table>
</div>

<span id="page-457"></span>

**Table 116: iC Speed Profile Status Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Frequency limit</td><td>0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group 5.8.3 Speed Limits and Monitors.</td></tr>
<tr><td>11</td><td>Operation</td><td>0 = There are no active start requests, and the process does not run. The motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any time.</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>13</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>14</td><td>User-defined</td><td rowspan="2">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter.</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

## 10.3 iC Motion Profile

### 10.3.1 Overview

The iC Motion profile is used with the motion features of iC7-Automation and consists of:

- Motion-specific control word, speed reference, and position reference for controlling the drive.

- Motion-specific status word, actual speed, and actual position as status.

**Table 117: Telegram Layout**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Word 1</strong></th><th><strong>Word 2</strong></th><th><strong>Word 3 and 4</strong></th></tr>
<tr><td><strong>Input to drive</strong></td><td>Control word</td><td>Speed reference</td><td>Position reference</td></tr>
<tr><td><strong>Output from drive</strong></td><td>Status word</td><td>Actual speed</td><td>Actual position</td></tr>
</table>
</div>

Fieldbus reference is the default selection as the source for speed and position reference in the 5.5 Control Places parameters but the references can be ignored if the Control Places settings are modified.

### 10.3.2 iC Motion Profile Control and Status Words

The iC Motion profile control and status words are based on the iC speed profile, with the addition of the most used signals for positioning and synchronizing. The Motion-specific signals require the selection of the appropriate operating mode, see parameter

#### 5.4.2.16 Operation Mode.

**Table 118: Control Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Preset position reference Bit 0</td><td rowspan="3">000 = Preset Position Ref. 1<br>001 = Preset Position Ref. 2<br>010 = Preset Position Ref. 3<br>011 = Preset Position Ref. 4<br>100 = Preset Position Ref. 5<br>101 = Preset Position Ref. 6<br>110 = Preset Position Ref. 7<br>111 = Preset Position Ref. 8</td></tr>
<tr><td>1</td><td>Preset position reference Bit 1</td></tr>
<tr><td>2</td><td>Preset position reference Bit 2</td></tr>
</table>
</div>

<span id="page-458"></span>

**Table 118: Control Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>No Coast</td><td>0: Causes the drive to immediately coast the motor.<br>1: No function.</td></tr>
<tr><td>4</td><td>Start Synchronizing</td><td>0 = Ramp down to standstill.<br>1 = Follower locked to synchronizing master.</td></tr>
<tr><td>5</td><td>Enable Reference</td><td>0 = No Function.<br>1 = New position reference enabled.</td></tr>
<tr><td>6</td><td>Start</td><td>0 = Stop the frequency converter and ramp down the motor speed as de-fined with the ramp down parameter.<br>1 = If the other starting conditions are fulfilled, this selection allows the frequency converter to start the motor.</td></tr>
<tr><td>7</td><td>Reset</td><td>0: No function.<br>0 ⇒ 1: Acknowledge faults.<sup>(1)</sup></td></tr>
<tr><td>8</td><td>Enable Superimposed</td><td>0 = No function.<br>1 = Execute superimposed movement.</td></tr>
<tr><td>9</td><td>Relative Positioning</td><td>0 = Absolute positioning.<br>1 = Relative positioning.</td></tr>
<tr><td>10</td><td>Data Valid</td><td>0 = Ignore the current process data. This is linked to the submodule where the CTW is present. If signals are to be covered, the CTW/STW pro-file (the iC Speed Profile for example) must be part of the signals list.<br>1 = Use process data (control by PLC).<br>Use the previously processed data when the data valid bit was true (no control by PLC).</td></tr>
<tr><td>11</td><td>Enable Home</td><td>0 = Abort homing function.<br>1 = Execute homing function.</td></tr>
<tr><td>12</td><td>User-defined</td><td rowspan="4">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter in the appli-cation guide.</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

_1) Acknowledge is edge-triggered, when the logic is changed from 0 to 1. Faults can only be acknowledged is the triggering condition has been removed and any required acknowledgment has been done._

The basic commands such as Start and Coast are configured via 5.5 Control Places. By default, the commands are mapped to the corresponding control word bits, but that can change if the Control Places settings are modified. The Motion-specific commands are not available for configuration in Control Places, but the logic when mapping these signals to digital inputs is “OR”.

**Table 119: Status Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Control Ready</td><td>0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.</td></tr>
<tr><td>1</td><td>Drive Ready</td><td>0 = The device is not ready for operation. This status does not involve faults and warnings as they are indicated in their respective bits else-where.<br>1 = The device is ready for operation.</td></tr>
</table>
</div>

<span id="page-459"></span>

**Table 119: Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>2</td><td>No coast (Enabled)</td><td>0 = The frequency converter has an active coast signal and has released the motor.<br>1 = There are no active coast signals, and the motor can start when a start signal is given.</td></tr>
<tr><td>3</td><td>Fault</td><td>0 = There are no faults.<br>1 = A fault has occurred, and an acknowledge signal is required to re-es-tablish operation.</td></tr>
<tr><td>4</td><td>Home Done</td><td>0 = Homing is not completed.<br>1 = Homing is completed.</td></tr>
<tr><td>5</td><td>In Sync</td><td>0 = Follower is not in sync with master.<br>1 = Follower is in sync with master within the tolerance specified by para-meter 5.15.2.2 Synchronization Window.</td></tr>
<tr><td>6</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>7</td><td>Warning</td><td>0 = There are no warnings.<br>1 = A warning is active.</td></tr>
<tr><td>8</td><td>Position error within tolerance</td><td>0 = Position error is greater than the tolerance specified by parameter 5.13.5.1 Position Error Window.<br>1 = Position error is within the tolerance specified by parameter 5.13.5.1 Position Error Window.</td></tr>
<tr><td>9</td><td>Bus control</td><td>0 = The device does not react on commands from the fieldbus, for 1 of the following reasons:<br>• CTW bit 10 = 0.<br>• HMI is in local mode.<br>• MyDrive® Insight has taken control.<br>• Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.</td></tr>
<tr><td>10</td><td>Frequency limit OK</td><td>0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters:<br>• 5.8.3.1 Positive Speed Limit<br>• 5.8.3.2 Negative Speed Limit<br>• 5.8.3.3 Minimum Speed Limit</td></tr>
<tr><td>11</td><td>In operation</td><td>0 = There are no active start requests, and the process does not run. The motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any time.</td></tr>
<tr><td>12</td><td>Target position reached</td><td>0 = Target position is not reached.<br>1 = Target position is reached within the window defined by parameter 5.14.2.18 On-target Window around the position reference.</td></tr>
<tr><td>13</td><td>Superimposed target reached</td><td>0 = Superimposed movement is not completed.<br>1 = Superimposed movement is completed.</td></tr>
</table>
</div>

<span id="page-460"></span>

**Table 119: Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>14</td><td>User-defined</td><td rowspan="2">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter in the appli-cation guide.</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

### 10.3.3 Speed Reference and Actual Speed

The speed values are represented by the N2 format, a 16-bit normalized value defined in the PROFIdrive profile. They are represented in percent of nominal motor speed.

#### PROFIdrive profile definition of N2

N2 is a linear normalized value. 0% corresponds to 0 (0x0), 100% corresponds to 2<sup>14</sup> (0x4000).

**Table 120: Range of N2 values**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coding</strong></th><th><strong>Data type</strong></th><th><strong>Range of values</strong></th><th><strong>Resolution</strong></th><th><strong>Length</strong></th></tr>
<tr><td>113</td><td>N2</td><td>-200% ≤ I ≤ (200-2<sup>-14</sup>)%</td><td>2<sup>-14</sup> = 0.006 1%</td><td>2 Octet</td></tr>
</table>
</div>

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
