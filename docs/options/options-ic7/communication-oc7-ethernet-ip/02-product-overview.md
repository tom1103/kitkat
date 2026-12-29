# 2 Product Overview

## 2.1 EtherNet/IP Features and Technical Data

Fieldbus options for iC7 are integrated in the control board. Fieldbuses are enabled on communication interfaces X1 and X2 only. Modbus TCP is offered as standard, and other protocols such as PROFINET RT, and EtherNet/IP can be selected in the configurator when ordering a drive, or alternatively, they can be activated later by a proof-of-purchase token.

**Table 3: EtherNet/IP Model Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Model code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>+BAIP</td><td>EtherNet/IP OS7IP</td></tr>
</table>
</div>

EtherNet/IP is an Ethernet-based automation standard that adapts the Common Industrial Protocol (CIP) to standard Ethernet technology. The EtherNet/IP and CIP technologies are managed by the ODVA organization.

The EtherNet/IP interface is designed to communicate with any system complying with the CIP EtherNet/IP standard. EtherNet/IP provides users with network tools to deploy standard Ethernet technology for manufacturing applications while enabling internet and enterprise connectivity.

**Table 4: EtherNet/IP Features**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Feature</strong></th><th><strong>Technical data</strong></th></tr>
<tr><td colspan="2">Minimum packet rate supported</td><td>1 ms</td></tr>
<tr><td rowspan="3">Connections</td><td>Class 1</td><td>I/O connection using TCP transport.<br>The EtherNet/IP interface supports maximum 1 Class-1 connec-tions, but several listen-only connections can be established if multicast is selected as the transport type.</td></tr>
<tr><td>Class 3</td><td>Cyclic connection using UDP transport.<br>Maximum 6 Class-3 connections are supported.</td></tr>
<tr><td>UCMM</td><td>Acyclic connection using TCP transport.<br>This type of connection is used for explicit messaging.</td></tr>
<tr><td rowspan="2">Network management</td><td>DLR</td><td>Device Level Ring<br>Protocol for detecting and recovering from faults in ring-based networks.</td></tr>
<tr><td>SNMP</td><td>Simple Network Management Protocol</td></tr>
</table>
</div>

## 2.2 Communication Profiles and Objects

The iC7 series supports several communication profiles and mandatory objects. The supported profiles depend on the application software installed.

The fieldbus profile can be selected from the PLC configuration tool via a Profile Selector Assembly.

Communication profiles are selected in parameter Fieldbus Profile (1301).

**Table 5: Communication Profiles and Supported Applications for iC7-Automation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Profile</strong></th><th colspan="3"><strong>Application software</strong></th></tr>
<tr><td><strong>Industry</strong></td><td><strong>Motion</strong></td><td><strong>Active Front End</strong></td></tr>
<tr><td>iC Speed</td><td>X</td><td>X</td><td>–</td></tr>
<tr><td>iC Motion</td><td>–</td><td>X</td><td>–</td></tr>
</table>
</div>

<span id="page-10"></span>

**Table 5: Communication Profiles and Supported Applications for iC7-Automation -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Profile</strong></th><th colspan="3"><strong>Application software</strong></th></tr>
<tr><td><strong>Industry</strong></td><td><strong>Motion</strong></td><td><strong>Active Front End</strong></td></tr>
<tr><td>iC Active Front End</td><td>–</td><td>–</td><td>X</td></tr>
<tr><td>PROFIdrive Standard Telegram</td><td>X</td><td>X</td><td>–</td></tr>
</table>
</div>

## 2.3 iC Speed

### 2.3.1 Overview

The iC Speed profile is used with the iC7 series motor applications. The iC Speed profile differs from the PROFIdrive profile, because it does not have a state machine. It is only controlled by the actual state 1/0 of the control bits, not the sequence in which they are manipulated.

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
</table>
</div>

<span id="page-11"></span>

**Table 6: iC Speed Profile Control Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Data valid</td><td>0: Ignore the current process data. This is linked to the submodule where the CTW is present. If signals are to be covered, the CTW/STW profile (for example, the iC Speed profile) must be part of the signals list.<br>1: Use process data (controlled by PLC).<br>Use the previously processed data when the data valid bit was true (no control by PLC).</td></tr>
<tr><td>11</td><td>Reserved</td><td>Reserved for future use.</td></tr>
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
</table>
</div>

<span id="page-12"></span>

**Table 7: iC Speed Profile Status Word Bits -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>9</td><td>Bus control/Local operation</td><td>0 = The device does not react on commands from the fieldbus, for 1 of the following reasons:<br>• CTW bit 10 = 0.<br>• HMI is in local mode.<br>• MyDrive® Insight has taken control.<br>• Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.</td></tr>
<tr><td>10</td><td>Frequency limit</td><td>0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group 5.8.3 Speed Limits and Monitors.</td></tr>
<tr><td>11</td><td>Operation</td><td>0 = There are no active start requests, and the process does not run. The motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any time.</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>13</td><td>Reserved</td><td>Reserved.</td></tr>
<tr><td>14</td><td>User-defined</td><td rowspan="2">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter in the appli-cation guide.</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

## 2.4 iC Motion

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

<span id="page-13"></span>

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

<span id="page-14"></span>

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

<span id="page-15"></span>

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

## 2.5 iC Active Front End

### 2.5.1 Overview

The iC Active Front End profile is used in the iC7 series with the Active Front End application.

<span id="page-16"></span>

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

<span id="page-17"></span>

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

## 2.6 PROFIdrive Application Class 1

### 2.6.1 Overview

Standard telegram 1 is implemented according to PROFIdrive Application Class 1 profile as defined in the PROFIdrive standard and state machine diagram. It can be used with iC7 series motor applications.

<span id="page-18"></span>

### 2.6.2 Control Word

**Table 14: Control Word Bits in PROFIdrive Standard Telegram 1**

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
<tr><td>12</td><td>User-defined</td><td rowspan="4">These bits are reserved for application-specific advanced control. For more information, refer to the Parameter Descriptions chapter in the appli-cation guide.</td></tr>
<tr><td>13</td><td>User-defined</td></tr>
<tr><td>14</td><td>User-defined</td></tr>
<tr><td>15</td><td>User-defined</td></tr>
</table>
</div>

_1) Acknowledging is edge-triggered, when changing from logic 0 to logic 1._

<span id="page-19"></span>

### 2.6.3 Status Word

**Table 15: Status Word Bits in PROFIdrive Standard Telegram 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Ready to switch on</td><td>0: Not ready to switch on.<br>1: Ready to switch on.</td></tr>
<tr><td>1</td><td>Ready to operate</td><td>0: Not ready to operate.<br>1: Ready to operate.</td></tr>
<tr><td>2</td><td>Operation enabled</td><td>0: Operation disabled.<br>1: Operation enabled.</td></tr>
<tr><td>3</td><td>Operation fault</td><td>0: No fault.<br>1: Fault present.</td></tr>
<tr><td>4</td><td>Coast stop</td><td>0: Coast stop activated (OFF2).<br>1: Coast stop not activated (No OFF2).</td></tr>
<tr><td>5</td><td>Quick stop</td><td>0: Quick stop activated (OFF3).<br>1: Quick stop not activated (No OFF3).</td></tr>
<tr><td>6</td><td>Switching on inhibited</td><td>0: Switching on not inhibited.<br>1: Switching on inhibited.</td></tr>
<tr><td>7</td><td>Warning</td><td>0: There are no warnings.<br>1: A warning has occurred.</td></tr>
<tr><td>8</td><td>Speed error within/out of tolerance range</td><td>0: The motor runs, but the present speed is more than 1% different from the reference. It could, for example, be the case while the speed ramps up/down during start/stop.<br>1: The present motor speed matches the present speed reference within 1% of motor nominal speed.</td></tr>
<tr><td>9</td><td>Fieldbus control active/inactive</td><td>0: The device does not react on commands from fieldbus.<sup>(1)</sup><br>1: The device is controlled and reacting to I/O and process data.</td></tr>
<tr><td>10</td><td>Speed reached/Speed not reached</td><td>0: The actual speed is below the comparison value set with parameter Limit Supervision 1 Threshold (5253).<br>1: The actual speed is above the comparison value set with parameter Limit Supervision 1 Threshold (5253).</td></tr>
<tr><td>11</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>12</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>13</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>14</td><td>Reserved</td><td>Reserved</td></tr>
<tr><td>15</td><td>Reserved</td><td>Reserved</td></tr>
</table>
</div>

_1) The reason why the device does not react to commands can be:_

• . _Fieldbus is not the active control place._

• . _Fieldbus signals are not configured to be part of the Advanced Control Place._

### 2.6.4 PROFIdrive State Machine

In the PROFIdrive control profile, the control bits perform different functions:

- 0–3 perform the basic startup and power-down functions.

- 4–10 perform application-oriented control.

<span id="page-20"></span>

- 12–15 can be configured for different purposes.

See <u>Figure 1</u> for the basic state transition diagram, where control bits 0–3 control the transitions and the corresponding status bit indicates the actual state. The black dots indicate the priority of the control signals. Fewer dots indicate lower priority, and more dots indicate higher priority.

The general state diagram is defined in the PROFIdrive standard.

![](_img/p0020-04.png){width=682px}

**Figure 1: General State Diagram**

## 2.7 Network Topologies

### 2.7.1 Overview

Communication interface X1/X2 is used for fieldbus connection.

The communication interface in the iC7 drives and power converters has 2 Ethernet ports (X1 and X2) and an embedded switch with 2 Ethernet RJ45 connectors. It has 1 MAC and IP address, and is considered a single device in the network. The communication interface supports 3 network topologies:

- Line topology

- Star topology

- Ring topology

### 2.7.2 Line Topology

In many applications, line topology enables simpler cabling and the use of fewer Ethernet switches. Observe network performance and the number of devices in a line topology. Too many devices in a line may exceed network update time limits.

<span id="page-21"></span>

**NOTICE**

![](_img/p0021-02.png){width=700px}

NOTE: Using tools such as MyDrive® Insight may influence system performance in a line topology.

![](_img/p0021-04.png){width=682px}

**Figure 2: Example of Line Topology**

**NOTICE**

Installing drives or power converters of different current ratings in line topology may result in unwanted fieldbus timeout messages in the event log.

- Mount the drives or power converters with the longest discharge time first in the line topology. In normal operation, the drives or power converters with bigger current ratings have a longer discharge time.

### 2.7.3 Star Topology

In a star network, all devices are connected to the same switch or switches. Star topology reduces the damage caused by a single cable failure. In a star topology, a single cable failure affects a single device instead of all devices in the network. In many applications, this topology enables simpler cabling depending on the location and distance of the device.

<span id="page-22"></span>

![](_img/p0022-01.png){width=682px}

**Figure 3: Example of Star Topology**

### 2.7.4 Ring Topology

Ring topology enables the same simpler cabling and reduced cabling costs as line topology, but also reduces the damage caused by a single cable failure in a similar manner as star topology.

**NOTICE**

When ring topology is used, take precautions to avoid timeout in the PLC when more than 8 drives or power converters are installed in series. Each drive or power converter in the network adds a small delay to the communication due to the built-in Ethernet switch. When the update time is too short, the delay can lead to a timeout in the PLC.

l Set the update time as shown in the table. The numbers given are typical values and can vary from installation to installation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number of units connected in series</strong></th><th><strong>Minimum update time [ms]</strong></th></tr>
<tr><td>&lt;8</td><td>2</td></tr>
<tr><td>8–16</td><td>4</td></tr>
<tr><td>16–32</td><td>8</td></tr>
<tr><td>33–50</td><td>16</td></tr>
<tr><td>&gt;50</td><td>Not recommended</td></tr>
</table>
</div>

The ring topology protocol depends on the protocol in use.

For EtherNet/IP, the device level ring (DLR) is used. A DLR network consists of an active ring supervisor and any number of ring nodes. The iC7 drive acts as a ring node with its 2 Ethernet ports X1/X2. The ring supervisor is typically a PLC and it is responsible for generating a beacon at regular intervals. The DLR protocol contains several fault detection and ring recovery mechanisms. The ring supervisor can block traffic on 1 port to avoid loops, faults are detected when beacon traffic is interrupted, and/or link/ node failure is detected by adjacent nodes. Any DLR-related settings are handled via the ring supervisor.

<span id="page-23"></span>

IMPORTANT: Do not use non-DLR compliant devices throughout the DLR domain.

![](_img/p0023-02.png){width=682px}

**Figure 4: Example of Ring Topology**

<span id="page-24"></span>
