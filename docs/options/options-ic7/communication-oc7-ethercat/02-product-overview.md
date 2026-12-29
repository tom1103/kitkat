# 2 Product Overview

## 2.1 EtherCAT Features and Technical Data

Fieldbus options for iC7 are integrated in the control board. Fieldbuses are enabled on communication interfaces X1 and X2 only. Modbus TCP is offered as standard, and other protocols such as EtherCAT can be selected in the configurator when ordering a drive, or alternatively, they can be activated later by a proof-of-purchase token.

**Table 3: EtherCAT Model Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Model code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>+BAEC</td><td>EtherCAT OS7EC</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Profile</strong></th><th colspan="3"><strong>Application software</strong></th></tr>
<tr><td><strong>Industry</strong></td><td><strong>Motion</strong></td><td><strong>Active Front End</strong></td></tr>
<tr><td>CiA 402</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>iC Speed</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>iC Motion</td><td>–</td><td>X</td><td>–</td></tr>
<tr><td>iC Active Front End</td><td>–</td><td>–</td><td>X</td></tr>
</table>
</div>

<span id="page-11"></span>

## 2.3 iC Speed Profile

### 2.3.1 Overview

The iC Speed profile is used with the iC7 series. The iC Speed profile differs from the CiA 402 profile because it does not have a State Machine. It is only controlled by the actual state 1/0 of the control bits, not the sequence in which they are manipulated.

### 2.3.2 Control Word

**Table 6: iC Speed Profile Control Word Bits**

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

<span id="page-12"></span>

**Table 6: iC Speed Profile Control Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>12</td><td>User-defined</td><td rowspan="4">These bits are reserved for application-specific advanced control. Select the value CTW bit xfor any input parameter to use this signal for the acti-vation of a selected function. For more information, refer to the Parameter Descriptions chapter in the application guide.</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

_1) Edge-triggered from 0 to 1 to reset the fault._

### 2.3.3 Status Word

**Table 7: iC Speed Profile Status Word Bits**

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

<span id="page-13"></span>

**Table 7: iC Speed Profile Status Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Frequency limit</td><td>0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group 5.8.3 Speed Limits and Monitors.</td></tr>
<tr><td>11</td><td>Operation</td><td>0 = There are no active start requests, and the process does not run. The motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any time.</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>13</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>14</td><td>User-defined</td><td rowspan="2">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter in the appli-cation guide.</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

## 2.4 iC Motion Profile

### 2.4.1 Overview

The iC Motion profile is used with the motion features of iC7-Automation and consists of:

- Motion-specific control word, speed reference, and position reference for controlling the drive.

- Motion-specific status word, actual speed, and actual position as status.

**Table 8: Telegram Layout**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Word 1</strong></th><th><strong>Word 2</strong></th><th><strong>Word 3 and 4</strong></th></tr>
<tr><td><strong>Input to drive</strong></td><td>Control word</td><td>Speed reference</td><td>Position reference</td></tr>
<tr><td><strong>Output from drive</strong></td><td>Status word</td><td>Actual speed</td><td>Actual position</td></tr>
</table>
</div>

Fieldbus reference is the default selection as the source for speed and position reference in the 5.5 Control Places parameters but the references can be ignored if the Control Places settings are modified.

### 2.4.2 iC Motion Profile Control and Status Words

The iC Motion profile control and status words are based on the iC speed profile, with the addition of the most used signals for positioning and synchronizing. The Motion-specific signals require the selection of the appropriate operating mode, see parameter 5.4.2.16 Operation Mode.

<span id="page-14"></span>

**Table 9: Control Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Preset position reference Bit 0</td><td rowspan="3">000 = Preset Position Ref. 1<br>001 = Preset Position Ref. 2<br>010 = Preset Position Ref. 3<br>011 = Preset Position Ref. 4<br>100 = Preset Position Ref. 5<br>101 = Preset Position Ref. 6<br>110 = Preset Position Ref. 7<br>111 = Preset Position Ref. 8</td></tr>
<tr><td>1</td><td>Preset position reference Bit 1</td></tr>
<tr><td>2</td><td>Preset position reference Bit 2</td></tr>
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

<span id="page-15"></span>

**Table 10: Status Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Control Ready</td><td>0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.</td></tr>
<tr><td>1</td><td>Drive Ready</td><td>0 = The device is not ready for operation. This status does not involve faults and warnings as they are indicated in their respective bits else-where.<br>1 = The device is ready for operation.</td></tr>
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
</table>
</div>

<span id="page-16"></span>

**Table 10: Status Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>12</td><td>Target position reached</td><td>0 = Target position is not reached.<br>1 = Target position is reached within the window defined by parameter 5.14.2.18 On-target Window around the position reference.</td></tr>
<tr><td>13</td><td>Superimposed target reached</td><td>0 = Superimposed movement is not completed.<br>1 = Superimposed movement is completed.</td></tr>
<tr><td>14</td><td>User-defined</td><td rowspan="2">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter in the appli-cation guide.</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

### 2.4.3 Speed Reference and Actual Speed

The speed values are represented by the N2 format, a 16-bit normalized value defined in the PROFIdrive profile. They are represented in percent of nominal motor speed.

##### PROFIdrive profile definition of N2

N2 is a linear normalized value. 0% corresponds to 0 (0x0), 100% corresponds to 2<sup>14</sup> (0x4000).

**Table 11: Range of N2 values**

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

### 2.4.4 Position Reference and Actual Position

Position values are expressed in 32-bit signed position units. The units are scaled by parameters 5.13.4.4 Position Unit Numerator and 5.13.4.5 Position Unit Denominator.

## 2.5 iC Active Front End Profile

### 2.5.1 Overview

The iC Active Front End profile is used in the iC7 series with the Active Front End application.

<span id="page-17"></span>

### 2.5.2 Control Word

**Table 12: iC Active Front End Profile Control Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Switch On Enabled</td><td>0: DC-link pre-charging, MCB closure, and running are prevented/inter-rupted. MCB is opened if closed.<br>1: DC-link pre-charging, MCB closure, and running are not prevented/in-terrupted. MCB is not opened if closed.</td></tr>
<tr><td>1</td><td>MCB Close Enabled</td><td>0: If pre-charging is completed, the MCB is not allowed to close. Running is also prevented or interrupted. MCB is opened if closed.<br>1: If pre-charging is completed, the MCB is allowed to close.</td></tr>
<tr><td>2</td><td>Quick Stop Inverse</td><td>0: Initiate quick stop.<br>1: Do not initiate quick stop.</td></tr>
<tr><td>3</td><td>Start</td><td>0: Stop the unit if it is running, or stop the pre-charging sequence if it is not completed.<br>1: Start running if already precharged. Otherwise initiate pre-charging and then start running.<br>Use the parameter Fieldbus Start Mode (5114) to configure whether a new start command is required after the unit has been stopped, or whether the unit starts running immediately after all stopping conditions (quick stop, faults, and so on) are cleared.</td></tr>
<tr><td>4</td><td>Pre-charge</td><td>0: Stop the DC-link pre-charging, if ongoing.<br>1: Start/continue the DC-link pre-charging.<br>Only used when the DC-link pre-charging is not controlled externally.</td></tr>
<tr><td>5</td><td>–</td><td>Reserved</td></tr>
<tr><td>6</td><td>–</td><td>Reserved</td></tr>
<tr><td>7</td><td>Fault Reset</td><td>0: Do not reset faults.<br>1: Reset active faults.<br>A rising edge (a transition from false to true) on this bit issues a fault reset request.</td></tr>
<tr><td>8</td><td>–</td><td>Reserved</td></tr>
<tr><td>9</td><td>–</td><td>Reserved</td></tr>
<tr><td>10</td><td>Data Valid</td><td>0: Ignore the current incoming process data values, instead use the last processed value when Data Valid bit was true.1:<br>Use the current incoming process data values.</td></tr>
<tr><td>11</td><td>Watchdog</td><td>Incoming fieldbus watchdog bit. used for monitoring the fieldbus connec-tion.</td></tr>
<tr><td>12</td><td>User-defined</td><td rowspan="4">These bits are reserved for application-specific advanced control. Select the value CTW bit x for any input parameter to use this signal for the acti-vation of a selected function. For more information, refer to the Parameter Descriptions chapter in the application guide.</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

<span id="page-18"></span>

### 2.5.3 Status Word

**Table 13: iC Active Front End Profile Status Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready to Switch On</td><td>0: The unit is not ready to run.<br>1: The unit is ready to run.<br>This bit indicates that the unit is ready to start the startup sequence, that is, pre-charging and/or MCB closure, if controlled by the application. There are no active faults and the Switch on Enabled bit is active.</td></tr>
<tr><td>1</td><td>Converter Ready</td><td>0: The unit is not ready to run.<br>1: The unit is ready to run.<br>When this bit is true, it indicates that the unit can be successfully started with the Start bit (bit 3) of the control word.</td></tr>
<tr><td>2</td><td>Running</td><td>0: The unit is not running (modulating).<br>1: The unit is running (modulating).</td></tr>
<tr><td>3</td><td>Fault</td><td>0: No faults active.<br>1: One or more faults active.</td></tr>
<tr><td>4</td><td>--</td><td>Reserved</td></tr>
<tr><td>5</td><td>Quick Stop Inverse</td><td>0: Quick stop is active.<br>1: Quick stop not active.</td></tr>
<tr><td>6</td><td>--</td><td>Reserved</td></tr>
<tr><td>7</td><td>Warning</td><td>0: No active warnings.<br>1: One or more warnings are active.</td></tr>
<tr><td>8</td><td>--</td><td>Reserved</td></tr>
<tr><td>9</td><td>Control by PLC</td><td>0: Fieldbus is not the active control place.<br>1: Fieldbus is the active control place.</td></tr>
<tr><td>10</td><td>--</td><td>Reserved</td></tr>
<tr><td>11</td><td>Run Enabled</td><td>0: Run enable from a dedicated input signal is missing.<br>1: Run enable from a dedicated input signal is present.<br>This bit indicates the state of parameter Run Enable Input (103)</td></tr>
<tr><td>12</td><td>--</td><td>Reserved</td></tr>
<tr><td>13</td><td>--</td><td>Reserved</td></tr>
<tr><td>14</td><td>--</td><td>Reserved</td></tr>
<tr><td>15</td><td>Watchdog</td><td>Outgoing fieldbus watchdog bit, mirroring control word bit Watchdog (bit 11).</td></tr>
</table>
</div>

## 2.6 CiA 402 Profile

### 2.6.1 Overview

Velocity mode is implemented according to the CiA 402 profile as defined in the CiA 402 standard and state machine diagram.

<span id="page-19"></span>

### 2.6.2 Control Word

**Table 14: Control Word Bits in CiA 402 – Velocity Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Switch On-Off</td><td>1 = On.<br>0 = Off.</td></tr>
<tr><td>1</td><td>Voltage Enable-Disable (coast)</td><td>1= No coast stop.<br>0 = Coast stop.</td></tr>
<tr><td>2</td><td>Quick stop</td><td>1= No quick stop.<br>0 = Quick stop.</td></tr>
<tr><td>3</td><td>Operation Enable-Disable</td><td>1 = Enable operation.<br>0 = Disable operation.</td></tr>
<tr><td>4</td><td>Ramp generator Enable-Disable</td><td>1 = Enable ramp generator (RFG).<br>0 = Reset ramp generator.</td></tr>
<tr><td>5</td><td>Ramp generator Lock-Unlock (freeze)</td><td>1 = Unfreeze ramp generator.<br>0= Freeze ramp generator. Freezes the present output frequency (in Hz).</td></tr>
<tr><td>6</td><td>Reference ramp Enable-Disable (setpoint)</td><td>1 = Enable setpoint.<br>0 = Disable setpoint.</td></tr>
<tr><td>7</td><td>Fault acknowledge (reset)</td><td>0 ⇒ 1 = Acknowledge faults. Acknowledging is edge triggered, when changing from logic 0 to logic 1.<br>0 = No function.</td></tr>
<tr><td>8</td><td>Halt (stop)</td><td>1 = Motor ramp stop.<br>0 = No function.</td></tr>
<tr><td>9</td><td>Reserved</td><td>Operation mode specific.</td></tr>
<tr><td>10</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
<tr><td>11</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
<tr><td>12</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
<tr><td>13</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
<tr><td>14</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
<tr><td>15</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
</table>
</div>

### 2.6.3 Status Word

**Table 15: Status Word Bits in CiA 402 – Velocity Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready to switch on</td><td>0= Not ready to switch on.<br>1= Ready to switch on.</td></tr>
<tr><td>1</td><td>Switched on (operational)</td><td>0 = Not ready to operate.<br>1 = Ready to operate.</td></tr>
<tr><td>2</td><td>Operation enabled</td><td>0 = Operation disabled.<br>1= Operation enabled.</td></tr>
</table>
</div>

<span id="page-20"></span>

**Table 15: Status Word Bits in CiA 402 – Velocity Mode -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Fault</td><td>0 = No fault.<br>1= Fault present.</td></tr>
<tr><td>4</td><td>Voltage Enabled-Disabled (coast)</td><td>0 = Coast stop activated.<br>1= Coast stop not activated.</td></tr>
<tr><td>5</td><td>Quick stop</td><td>0 = Quick stop activated.<br>1= Quick stop not activated.</td></tr>
<tr><td>6</td><td>Switching on Enabled-Disabled</td><td>0 = Switching on Disabled.<br>1 = Switching on Enabled.</td></tr>
<tr><td>7</td><td>Warning</td><td>0 = There are no warnings.<br>1= A warning has occurred.</td></tr>
<tr><td>8</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
<tr><td>9</td><td>Control Remote(bus)-Local</td><td>0 = The device does not react on commands from fieldbus, be-cause of one of the following reasons:<br>• HMI is in local mode.<br>• MyDrive® Insight has taken control.<br>• Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.</td></tr>
<tr><td>10</td><td>Target reached (speed=reference)</td><td>0 = The motor runs, but the current speed is different from the current speed reference, for example while the speed ramps up or down during start or stop.<br>1= The current motor speed matches the current speed reference within a given tolerance. The tolerance is product-specific.</td></tr>
<tr><td>11</td><td>Speed limit</td><td>0 = The output frequency is within the defined motor limits.<br>1 = The output frequency has exceeded the defined motor limits. The speed limits are set with the parameters:<br>• 5.8.3.1 Positive Speed Limit<br>• 5.8.3.2 Negative Speed Limit<br>• 5.8.3.3 Minimum Speed Limit</td></tr>
<tr><td>12</td><td>Reserved</td><td>Operation-mode specific.</td></tr>
<tr><td>13</td><td>Reserved</td><td>Operation-mode specific.</td></tr>
<tr><td>14</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
<tr><td>15</td><td>Manufacturer-specific (reserved)</td><td>Reserved for future use.</td></tr>
</table>
</div>

### 2.6.4 CiA 402 State Machine

In the CiA 402 control profile, the control bits perform different functions:

- Transition 0–3 and 6-7 perform the basic startup and power-down functions.

- Transition 4–5 and 11-12 perform application-oriented control.

- Transition 13–15 perform fault and fault acknowledge functions.

The general state diagram is defined in the CiA 402 standard.

<span id="page-21"></span>

Data objects CiA 402 control word and CiA 402 status word can be used to control the CiA 402 state machine of the drive and to read the state of the CiA 402 state machine of the drive. See descriptions in 2.6.2 <u>Control Word and 2.6.3 Status Word. The possible CiA 402 state</u> machine states and transitions are shown in Figure 1. The state of the CiA 402 state machine of the drive can be changed by writing the corresponding bits 0–3 and 7 to the CiA 402 Control Word data object. The needed bit values for each command are shown in Figure 1.

**Table 16: CiA 402 Control Word Commands**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Command</strong></th><th colspan="5"><strong>Control word bits</strong></th><th rowspan="2"><strong>Transitions</strong></th></tr>
<tr><td><strong>Bit 7</strong></td><td><strong>Bit 3</strong></td><td><strong>Bit 2</strong></td><td><strong>Bit 1</strong></td><td><strong>Bit 0</strong></td></tr>
<tr><td>Shutdown</td><td>0</td><td>X</td><td>1</td><td>1</td><td>0</td><td>2.6.8</td></tr>
<tr><td>Switch on</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td>3</td></tr>
<tr><td>Switch on + en-able operation</td><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>3 + 4<sup>(1)</sup></td></tr>
<tr><td>Disable voltage</td><td>0</td><td>X</td><td>X</td><td>0</td><td>X</td><td>7, 9, 10, 12</td></tr>
<tr><td>Quick stop</td><td>0</td><td>X</td><td>0</td><td>1</td><td>X</td><td>7, 10, 11</td></tr>
<tr><td>Disable opera-tion</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td><td>5</td></tr>
<tr><td>Enable operation</td><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>4, 16</td></tr>
<tr><td>Fault reset</td><td></td><td>X</td><td>X</td><td>X</td><td>X</td><td>15</td></tr>
</table>
</div>

_1) Automatic transition to Enable operation state after executing SWITCHED ON state functionality._

If CiA 402 mode is enabled, the state machine will always follow the state of the drive. However, the state machine is controllable via CiA 402 Control Word only if parameter 5.5.1.1 Active Control Place is set to Advanced Control or Fieldbus Control. The table below explains the actions taken in different state transitions and which event triggers which state transition. If the used drive/application does not support different stop bits in Fixed Control Word, the stop method will always be according to set stop function.

**Table 17: State Transition Events and Actions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Transition</strong></th><th><strong>Event(s)</strong></th><th><strong>Action(s)</strong></th><th><strong>Drive state</strong></th></tr>
<tr><td>0</td><td>Automatic transition after power-on or reset</td><td>Self-initialization is performed</td><td>–</td></tr>
<tr><td>1</td><td>Automatic transition after drive status is <strong>ready</strong>.</td><td>None</td><td>Start Interlock</td></tr>
<tr><td>2, 6</td><td>Shutdown command</td><td>None</td><td>Drive Off</td></tr>
<tr><td>3</td><td>Shutdown command</td><td>None</td><td>Drive Ready</td></tr>
<tr><td>4</td><td>Enable operation command</td><td>Drive function is enabled</td><td>Running Disabled Reference 0.0 rpm</td></tr>
<tr><td>5</td><td>Disable operation command</td><td>Drive function ramp stop</td><td>Stopping</td></tr>
<tr><td>7</td><td>Disable voltage or quick stop com-mand</td><td>None</td><td>Quick Stop/Drive Off</td></tr>
<tr><td>8</td><td>Shutdown command</td><td>Ramp stop</td><td>Stopping</td></tr>
<tr><td>9, 12</td><td>Disable voltage command</td><td>Coast stop</td><td>Start Interlock</td></tr>
<tr><td>10</td><td>Disable voltage command</td><td>None</td><td>Start Interlock</td></tr>
<tr><td>11</td><td>Quick stop command</td><td>Quick stop</td><td>Quick Stop</td></tr>
<tr><td>13</td><td>Fault signal</td><td>Go to fault state</td><td>Fault! Start Blocked</td></tr>
</table>
</div>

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
