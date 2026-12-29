# 8.7.4 Safe Plug-in Interface

## 8.7.4.1 Overview of the Safe Plug-in Interface

The layout of the plug-in is divided into separate sections that are all described in more details in this chapter.

![](../../_img/p0137-06.png){width=682px}

**Figure 154: The Opening Tab of the Safe Plug-in for VLT® Safety Option MCB 15x Series Plug-in Interface (Operating in Offline Mode)**

The safe plug-in for the MCB 15x features tooltips for all plug-in interface components. Briefly hovering the mouse cursor over any interface component reveals a tooltip detailing the current option, LED, or tab header. Refer to these tooltips for quick and easy help information.

![](../../_img/p0137-09.png){width=682px}

**Figure 155: Tooltip Example**

<span id="page-138"></span>

## 8.7.4.2 Areas in the Safe Plug-in Interface

### 8.7.4.2.1 Information and Administration Ares

![](../../_img/p0138-03.png){width=622px}

**Figure 156: Safe Plug-in for VLT® Safety Option MCB 15x Series Information and Administration Area**

The information area at the top of the plug-in interface shows the current safe plug-in for MCB 15x profile name and notifies about pending changes.

Depending on the mode, further options are available in the information area.

- Offline mode: If a drive is connected, press _Write to drive_ and upload the configuration to the MCB 15x.

- Online mode: Two more selections are present in the Information area:

   - ¢ Administration

   - ¢ Change password

The _Notification_ icon is shown when there are changes pending for the drive that have not yet been written to it. This icon is shown at every configuration update. The icon is removed from the view only after a successful commissioning procedure.

### 8.7.4.2.2 LED Status Area

The left-hand side of the safe plug-in for the VLT® Safety Option MCB 15x Series contains the _Status_ pane. The _Status_ pane contains informative LED status icons that help to monitor the functionality and status of the safe plug-in for MCB 15x configuration entities.

![](../../_img/p0138-15.png){width=104px}

**Figure 157: LED Status Area**

NOTE: The LED icons are active only when the safe plug-in for MCB 15x is accessed in online network mode. When working in offline project mode, the LEDs remain inactive (gray).

<span id="page-139"></span>

**Table 15: LED Status Information**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED status</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Green</td><td>OK state - the option is enabled or active.</td></tr>
<tr><td>Flashing green</td><td>Pending state - the option is pending. This state applies only to DI1 and DI2 LEDs.</td></tr>
<tr><td>Yellow</td><td>Active state - the option is active.</td></tr>
<tr><td>Flashing red</td><td>Warning state - the option has encountered a warning state.</td></tr>
<tr><td>Red</td><td>Error state - the option has encountered an error.</td></tr>
<tr><td>Gray</td><td>Off state - the option is either disabled, offline, or inactive.</td></tr>
</table>
</div>

**Table 16: LED Status Information**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED</strong></th><th><strong>Status</strong></th></tr>
<tr><td>DI1</td><td>Status of digital input 1.</td></tr>
<tr><td>DI2</td><td>Status of digital input 2.</td></tr>
<tr><td>S37</td><td>Status of S37 safe output for terminal T37 on the drive.</td></tr>
<tr><td>STO</td><td>Status of Safe Torque Off.</td></tr>
<tr><td>SS1-A</td><td>Status of Safe Stop 1 A.</td></tr>
<tr><td>SS1-B</td><td>Status of Safe Stop 1 B.</td></tr>
<tr><td>SLS-A</td><td>Status of Safely Limited Speed A.</td></tr>
<tr><td>SLS-B</td><td>Status of Safely Limited Speed B.</td></tr>
<tr><td>SMS</td><td>Status of Safe Maximum Speed</td></tr>
<tr><td>Power cycle required</td><td>This LED lights up when the device requires a power cycle.</td></tr>
<tr><td>Yearly test needed</td><td>Test digital inputs once a year. A warning indicates when it is time to perform the test.</td></tr>
<tr><td>Blank initial</td><td>If the LED lights up, the MCB 15x is in a blank initial state, that is, in factory settings. When writing to the MCB 15x for the 1st time, provide a new password.</td></tr>
<tr><td>Error</td><td>The MCB 15x has detected an error. The specific fault code is shown in the fault code display below the error LED: For more information regarding fault codes, refer to 13.3.3 Warnings and Alarms.</td></tr>
</table>
</div>

### 8.7.4.2.3 Configuration Area

The configuration area contains dedicated sections/tabs for configuring the safety functions.

The sequence of tabs shows the order in which the settings should be configured.

The following sections detail the contents of the configuration tabs:

- General Speed Monitoring.

- Safe Input.

- Safe Stop 1.

- Safely Limited Speed.

- Safe Maximum Speed

<span id="page-140"></span>

The last tab, _Parameters_ , contains a table layout of all configuration options, intended for advanced users.

## 8.7.4.3 Tabs in the Safe Plug-in Interface

### 8.7.4.3.1 General Speed Monitoring

The _General Speed Monitoring_ tab contains primary and general information regarding the encoder/proximity switch feedback setup details.

![](../../_img/p0140-05.png){width=682px}

**Figure 158: Speed Monitoring Configuration Tab**

The left side of the tab contains the following configuration options:

**Table 17: Options for General Speed Monitoring**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Measured speed source</td><td>This option defines the measured speed feedback source. The fol-lowing options are available:<br>• Safe plug-in for VLT® Safety Option MCB 15x Series - the feedback source is the safe plug-in for MCB 15x.<br>• None - no feedback source is used.<br>• Factory setting: [Safe plug-in for MCB 15x].</td></tr>
<tr><td>Mounting type</td><td>This option defines where the encoder is mounted. The following options are available:<br>• Gear mounted - the encoder reading the speed is mounted on a shaft using a gear system.<br>• Motor shaft mounted - the encoder is mounted directly to the motor shaft.<br>• Sensorless - the drive is mounted with the VLT® Sensorless Safety MCB 159 option. The encoder senses the motor speed via back EMF.</td></tr>
</table>
</div>

<span id="page-141"></span>

**Table 17: Options for General Speed Monitoring -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Gear ratio</td><td>This option defines the ratio between the motor shaft and the en-coder speed.<br>Range: 0.0001 and 32.0000.<br>Factory setting: 1.0000.</td></tr>
<tr><td>VLT® Safety Option MCB 150 encoder resolution</td><td>This option defines the encoder resolution connected to the safe plug-in for MCB 15x.<br>Range: 1 and 4096 PPR for HTL, and 1 and 1000 PPR for TTL. Factory setting: 1024 PPR.</td></tr>
<tr><td>Encoder direction</td><td>This option provides the option to change the detected encoder rotation direction without altering the wiring to the encoder itself. The following options are available:<br>• Clockwise - that is positive feedback when the encoder rotates clockwise.<br>• Counterclockwise - that is positive feedback when the encoder rotates counterclockwise.<br>Factory setting: [Clockwise].</td></tr>
<tr><td>Feedback type</td><td>This option defines the feedback type. The following options are available:<br>• With direction info - the feedback provides direction information, for example an encoder.<br>• Without direction info - the feedback does not provide direction information (proximity switch configuration). Factory setting: [With direction info].</td></tr>
<tr><td>Feedback filter</td><td>This option defines the frequency used by the feedback filter for low-resolution encoder or proximity switch if the resolution is low. Range: 0.01–200 Hz (off).<br>Factory setting: [200 Hz (off)].</td></tr>
<tr><td>Zero speed timer</td><td>This option allows the speed to be below 120 RPM when SLS is ac-tive before STO is engaged.<br>Range: 0 s and 10000 s.<br>Factory setting: [10].</td></tr>
</table>
</div>

### 8.7.4.3.2 Safe Input

The _Safe Input_ tab details the input channel, settings, failure reaction, and reset functions that are mapped into the VLT® Safety Option MCB 15x Series.

<span id="page-142"></span>

![](../../_img/p0142-01.png){width=682px}

**Figure 159: Safe Input Configuration Tab**

The _Safe Input_ tab contains several sections and configuration possibilities.

<span id="page-143"></span>

**Table 18: Options for Safe Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Table 18: Options for Safe Input</strong></th><th></th></tr>
<tr><td><strong>Option</strong></td><td><strong>Description</strong></td></tr>
<tr><td>DI1 safe function</td><td>This option defines the safe function used by DI1. The following options are available:<br>• STO - Safe Torque Off is used as the safe functions by DI1.<br>• SS1-A - Safe Stop 1 A is used as the safe function by DI1.<br>• SS1-B - Safe Stop 1 B is used as the safe function by DI1.<br>• SLS-A - Safely Limited Speed A is used as the safe function by DI1.<br>• SLS-B - Safely Limited Speed B is used as the safe function by DI1.<br>• Disabled - The DI1 safe function is disabled.<br>Factory setting: STO.</td></tr>
<tr><td>DI1 type</td><td>This option defines the DI type used. The following options are available:<br>• NCNC - NCNC type is used.<br>• Antivalent - NO/NC (antivalent) type is used.<br>• NC - 1 NC input type is used.</td></tr>
<tr><td>DI1 restart behavior</td><td>Restart of the MCB 15x configures the DI1 start behavior. The fol-lowing options are available:<br>• Manual - The restart is performed manually.<br>• Automatic - The restart is performed automatically.<br>Factory setting: Manual.</td></tr>
<tr><td>DI2</td><td>This option defines the safety function used by DI2. The following options are available:<br>• STO - Safe Torque Off is used as the safe functions by DI2.<br>• SS1-A - Safe Stop 1 A is used as the safe function by DI2.<br>• SS1-B - Safe Stop 1 B is used as the safe function by DI2.<br>• SLS-A - Safely Limited Speed A is used as the safe function by DI2.<br>• SLS-B - Safely Limited Speed B is used as the safe function by DI2.<br>• Disabled - The DI2 safe function is disabled.<br>Factory setting: STO.</td></tr>
<tr><td>DI2 type</td><td>The option defines the DI2 type used. The following options are available:<br>• NCNC - NCNC type is used.<br>• Antivalent - NO/NC (antivalent) type is used.<br>• NC - 1 NC input type is used.</td></tr>
<tr><td>DI2 restart behavior</td><td>This option defines the DI2 restart behavior. The following options are available:<br>• Manual – The restart is performed manually.<br>• Automatic – The restart is performed automatically.<br>Factory setting: Manual.</td></tr>
</table>
</div>

<span id="page-144"></span>

**Table 19: Options for Input Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>DI1 discrepancy time</td><td>This option defines the time for the DI1 signal discrepancy.<br>Range: 0–5000 ms.<br>Factory setting: 10 ms.</td></tr>
<tr><td>DI1 stable signal time</td><td>This option defines the time for the DI1 signal to become stable. Range: 0–5000 ms.<br>Factory setting: 10 ms.</td></tr>
<tr><td>DI2 discrepancy time</td><td>This option defines the time for the DI2 signal discrepancy.<br>Range: 0–5000 ms.<br>Factory setting: 10 ms.</td></tr>
<tr><td>DI2 stable signal time</td><td>This option defines the time for the DI2 signal to become stable. Range 0–5000 ms.<br>Factory setting: 10 ms.</td></tr>
</table>
</div>

**Table 20: Options for Failure Reaction**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>External failure reaction</td><td>This option defines the reaction that is executed if there is an ex-ternal failure. The following options are available:<br>• STO - STO is executed.<br>• SS1-A - SS1-A is executed.<br>• SS1-B - SS1-B is executed.<br>Factory setting: STO.</td></tr>
</table>
</div>

**Table 21: Options for Reset Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Reset source</td><td>This option defines the source for the reset signal for the safe plug-in for MCB 15x. The following options are available:<br>• Drive Reset - The source is a drive reset.<br>• Drive Safe Reset - The source is a safe drive reset.<br>• Safe Option DI2_A - The source is MCB 15x DI2_A.<br>Factory setting: Drive Reset.</td></tr>
</table>
</div>

### 8.7.4.3.3 Safe Stop 1

The _Safe Stop 1_ tab allows setting specific scenarios for safe stopping of the drive using designated conditions.

<span id="page-145"></span>

![](../../_img/p0145-02.png){width=620px}

**Figure 160: Safe Stop 1 Tab**

The _Safe Stop 1_ tab contains the following separated sections with the following configuration possibilities:

<span id="page-146"></span>

**Table 22: Options for SS1-A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th colspan="2"><strong>Description</strong></th></tr>
<tr><td>Type</td><td colspan="2">This option defines the type for the safe stopping configuration. The following options are available:<br>• Delay - a delay is used to stop the drive safely.<br>• Ramp - a ramp is used to stop the drive safely.<br>Factory setting: Delay.</td></tr>
<tr><td rowspan="6">Type: Delay</td><td colspan="2">The following configuration options are available when the type is set to delay:</td></tr>
<tr><td>Delay time</td><td>This option defines the amount of time that is used by the SS1 delay function to ramp the speed down to 0 RPM.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.</td></tr>
<tr><td>Ramp profile</td><td>This option defines the ramp profile set-ting. The following options are available:<br>• Linear - a linear ramp is used for the delay.<br>• S-ramp const. time - a constant time ramp is used to stop the drive safely. Factory setting: Linear.</td></tr>
<tr><td>Delta time</td><td>This option defines the buffer time that is added to the delay time before activating STO.<br>Range: 0–99%.</td></tr>
<tr><td>S-ramp Ratio start</td><td>This option is configurable only when S-ramp constant time is selected as the ramp profile. This option defines the proportion of the total ramp-down time where the de-celeration torque increases. The greater the percentage value, the greater the jerk com-pensation achieved, and thus the lower the torque jerks in the application.<br>Range: 1–50%.<br>Factory setting: 50%.</td></tr>
<tr><td>S-ramp Ratio end</td><td>This option is configurable only when S-ramp constant time is selected as the ramp profile. This option defines the proportion of the total ramp-down time where the de-celeration torque increases. The greater the percentage value, the greater the jerk com-pensation achieved, and thus the lower the torque jerks in the application.<br>Range: 1–50%.<br>Factory setting: 50%.</td></tr>
</table>
</div>

<span id="page-147"></span>

**Table 22: Options for SS1-A -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th colspan="2"><strong>Description</strong></th></tr>
<tr><td rowspan="6">Type: Ramp</td><td colspan="2">The following configuration options are available when the type is set to ramp:</td></tr>
<tr><td>Ramping set-up</td><td>This option defines the ramping setup used. The following options are available:<br>• Slope - a sloping ramp is used.<br>• Time - a time ramp is used.</td></tr>
<tr><td>Deceleration rate</td><td>This option is configurable only when slope is selected for the ramping setup. This op-tion defines the deceleration rate for the SS1 slope-based ramp style.<br>Range: 1–30000 RPM/s.<br>Factory setting: 1500 RPM/s.</td></tr>
<tr><td>Ramp time</td><td>This option is configurable only when time is selected for the ramping setup. It defines the time after which the safe plug-in for VLT® Safety Option MCB 15x Series engages the STO.</td></tr>
<tr><td>Delta V</td><td>This option defines the tolerance between the calculated speed and the actual speed that the safe plug-in for MCB 15x allows. Range: 1–10000 RPM.<br>Factory setting: 120 RPM.</td></tr>
<tr><td>Zero speed</td><td>This option defines the speed at which the safe plug-in for MCB 15x engages the STO. Range: 1–600 RPM.<br>Factory setting: 10 RPM.</td></tr>
</table>
</div>

<span id="page-148"></span>

**Table 23: Options for SS1-B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th colspan="2"><strong>Description</strong></th></tr>
<tr><td>Type</td><td colspan="2">This option defines the type for the safe stopping configuration. The following options are available:<br>• Delay - a delay is used to stop the drive safely.<br>• Ramp - a ramp is used to stop the drive safely.<br>Factory setting: Delay.</td></tr>
<tr><td rowspan="6">Type: Delay</td><td colspan="2">The following configuration options are available when the type is set to delay:</td></tr>
<tr><td>Delay time</td><td>This option defines the amount of time that is used by the SS1 delay function to ramp the speed down to 0 RPM.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.</td></tr>
<tr><td>Ramp profile</td><td>This option defines the ramp profile set-ting. The following options are available:<br>• Linear - a linear ramp is used for the delay.<br>• S-ramp const. time - a constant time ramp is used to stop the drive safely. Factory setting: Linear.</td></tr>
<tr><td>Delta time</td><td>This option defines the buffer time that is added to the delay time before activating STO.<br>Range: 0–99%.</td></tr>
<tr><td>S-ramp Ratio start</td><td>This option is configurable only when S-ramp constant time is selected as the ramp profile. This option defines the proportion of the total ramp-down time where the de-celeration torque increases. The greater the percentage value, the greater the jerk com-pensation achieved, and thus the lower the torque jerks in the application.<br>Range: 1–50%.<br>Factory setting: 50%.</td></tr>
<tr><td>S-ramp Ratio end</td><td>This option is configurable only when S-ramp constant time is selected as the ramp profile. This option defines the proportion of the total ramp-down time where the de-celeration torque increases. The greater the percentage value, the greater the jerk com-pensation achieved, and thus the lower the torque jerks in the application.<br>Range: 1–50%.<br>Factory setting: 50%.</td></tr>
</table>
</div>

<span id="page-149"></span>

**Table 23: Options for SS1-B -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th colspan="2"><strong>Description</strong></th></tr>
<tr><td rowspan="6">Type: Ramp</td><td colspan="2">The following configuration options are available when the type is set to ramp:</td></tr>
<tr><td>Ramping set-up</td><td>This option defines the ramping setup used. The following options are available:<br>• Slope - a sloping ramp is used.<br>• Time - a time ramp is used.</td></tr>
<tr><td>Deceleration rate</td><td>This option is configurable only when slope is selected for the ramping setup. This op-tion defines the deceleration rate for the SS1 slope-based ramp style.<br>Range: 1–30000 RPM/s.<br>Factory setting: 1500 RPM/s.</td></tr>
<tr><td>Ramp time</td><td>This option is configurable only when time is selected for the ramping setup. It defines the time after which the safe plug-in for VLT® Safety Option MCB 15x Series engages the STO.</td></tr>
<tr><td>Delta V</td><td>This option defines the tolerance between the calculated speed and the actual speed that the safe plug-in for MCB 15x allows. Range: 1–10000 RPM.<br>Factory setting: 120 RPM.</td></tr>
<tr><td>Zero speed</td><td>This option defines the speed at which safe plug-in for MCB 15x engages the STO. Range: 1–600 RPM.<br>Factory setting: 10 RPM.</td></tr>
</table>
</div>

### 8.7.4.3.4 Safely Limited Speed

The _Safely Limited Speed_ tab allows setting specific scenarios for safely limited speeds of the drives using designated conditions.

<span id="page-150"></span>

![](../../_img/p0150-01.png){width=682px}

**Figure 161: Safely Limited Speed Tab**

The safely limited speed contains the following separated sections with the following configuration possibilities:

**Table 24: Options for SLS-A**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>SLS setup</td><td>This option defines the type of the safely limited speed setup. The following options are available:<br>• SLS without ramp.<br>• SLS with ramp.</td></tr>
<tr><td>Ramp-down time</td><td>This option is configurable only when the SLS with ramp is se-lected in the SLS setup. It defines the ramp-down time for start ramp.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.</td></tr>
<tr><td>Cut Off Speed</td><td>This option defines the speed at which the fail-safe reaction is acti-vated. This setting should equal the value of the speed limit para-meter plus tolerance.<br>Range: 1–10000 RPM.</td></tr>
</table>
</div>

<span id="page-151"></span>

**Table 24: Options for SLS-A -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Speed Limit</td><td>This option defines the maximum allowed speed when the SLS function is engaged. This is a speed unit measured in RPM.</td></tr>
<tr><td>Fail Safe Reaction</td><td>This option defines the safety function that is engaged when the maximum speed is exceeded. The following options are available:<br>• STO - Safe Torque Off is used.<br>• SS1-A - Safe Stop 1-A is used.<br>• SS1-B - Safe Stop 1-B is used.</td></tr>
</table>
</div>

**Table 25: Options for SLS-B**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>SLS Setup</td><td>This option defines the type of the safely limited speed setup. The following options are available:<br>• SLS without ramp.<br>• SLS with ramp.</td></tr>
<tr><td>Ramp-down time</td><td>This option is configurable only when the SLS with ramp is se-lected in the SLS Setup. It defines the ramp-down time for start ramp.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.</td></tr>
<tr><td>Cut Off Speed</td><td>This option defines the speed at which the fail-safe reaction is acti-vated. This setting should equal the value of the speed limit para-meter plus tolerance.<br>Range: 1–10000 RPM.</td></tr>
<tr><td>Speed Limit</td><td>This option defines the maximum allowed speed when the SLS function is engaged. This is a speed unit measured in RPM.</td></tr>
<tr><td>Fail Safe Reaction</td><td>This option defines the safety function that is engaged when the maximum speed is exceeded. The following options are available:<br>• STO - Safe Torque Off is used.<br>• SS1-A - Safe Stop 1-A is used.<br>• SS1-B - Safe Stop 1-B is used.</td></tr>
</table>
</div>

### 8.7.4.3.5 Safe Maximum Speed - SMS

NOTE: The SMS function is only available in drives with software version 8.31 or newer.

<span id="page-152"></span>

![](../../_img/p0152-01.png){width=682px}

**Figure 162: Identification of Drive Software Version**

If a VLT® AutomationDrive FC 302 has the VLT® Sensorless Safety MCB 159 option installed, the Safe Maximum Speed function is available. The MCB 159 offers safe-speed monitoring and prevents continuously exceeding a defined speed value.

Use the SMS function to monitor machine speed. When the maximum allowed speed is exceeded, STO is activated as fail-safe reaction. In the _Safe Maximum Speed_ tab, it is possible to enable or disable the SMS function and to set the cut off speed in RPM.

<span id="page-153"></span>

![](../../_img/p0153-01.png){width=682px}

**Figure 163: Safe Maximum Speed Configuration Tab**

**Table 26: Options for Safe Maximum Speed**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Description</strong></th></tr>
<tr><td>SMS enable</td><td>The setting of this option selects whether or not the SMS function is enabled:<br>• Inactive - the SMS function is not enabled.<br>• Active - the SMS function is enabled.</td></tr>
<tr><td>SMS Cut off Speed</td><td>Set at which RPM the SMS function should cut off the drive.</td></tr>
</table>
</div>
