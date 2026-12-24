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

|**LED status**|**Description**|
|---|---|
|Green|OK state - the option is enabled or active.|
|Flashing green|Pending state - the option is pending. This state applies only to<br>DI1 and DI2 LEDs.|
|Yellow|Active state - the option is active.|
|Flashing red|Warning state - the option has encountered a warning state.|
|Red|Error state - the option has encountered an error.|
|Gray|Off state - the option is either disabled, offline, or inactive.|

**Table 16: LED Status Information**

|**LED**|**Status**|
|---|---|
|DI1|Status of digital input 1.|
|DI2|Status of digital input 2.|
|S37|Status of S37 safe output for terminal T37 on the drive.|
|STO|Status of Safe Torque Off.|
|SS1-A|Status of Safe Stop 1 A.|
|SS1-B|Status of Safe Stop 1 B.|
|SLS-A|Status of Safely Limited Speed A.|
|SLS-B|Status of Safely Limited Speed B.|
|SMS|Status of Safe Maximum Speed|
|Power cycle required|This LED lights up when the device requires a power cycle.|
|Yearly test needed|Test digital inputs once a year. A warning indicates when it is time<br>to perform the test.|
|Blank initial|If the LED lights up, the MCB 15x is in a blank initial state, that is,<br>in factory settings. When writing to the MCB 15x for the 1st time,<br>provide a new password.|
|Error|The MCB 15x has detected an error. The specific fault code is<br>shown in the fault code display below the error LED: For more<br>information regarding fault codes, refer to 13.3.3<br>Warnings and<br>Alarms<br>.|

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

|**Option**|**Description**|
|---|---|
|Measured speed source|This option defines the measured speed feedback source. The fol-<br>lowing options are available:<br>l<br>Safe plug-in for VLT® Safety Option MCB 15x Series - the<br>feedback source is the safe plug-in for MCB 15x.<br>l<br>None - no feedback source is used.<br>l<br>Factory setting: [Safe plug-in for MCB 15x].|
|Mounting type|This option defines where the encoder is mounted. The following<br>options are available:|
||l<br>Gear mounted - the encoder reading the speed is mounted on<br>a shaft using a gear system.<br>l<br>Motor shaft mounted - the encoder is mounted directly to the<br>motor shaft.|
||l<br>Sensorless - the drive is mounted with the VLT® Sensorless<br>Safety MCB 159 option. The encoder senses the motor speed<br>via back EMF.|

<span id="page-141"></span>

**Table 17: Options for General Speed Monitoring -** (continued)

|**Option**|**Description**|
|---|---|
|Gear ratio|This option defines the ratio between the motor shaft and the en-<br>coder speed.<br>Range: 0.0001 and 32.0000.<br>Factory setting: 1.0000.|
|VLT® Safety Option MCB 150 encoder resolution|This option defines the encoder resolution connected to the safe<br>plug-in for MCB 15x.<br>Range: 1 and 4096 PPR for HTL, and 1 and 1000 PPR for TTL.<br>Factory setting: 1024 PPR.|
|Encoder direction|This option provides the option to change the detected encoder<br>rotation direction without altering the wiring to the encoder itself.<br>The following options are available:<br>l<br>Clockwise - that is positive feedback when the encoder rotates<br>clockwise.<br>l<br>Counterclockwise - that is positive feedback when the encoder<br>rotates counterclockwise.<br>Factory setting: [Clockwise].|
|Feedback type|This option defines the feedback type. The following options are<br>available:<br>l<br>With direction info - the feedback provides direction<br>information, for example an encoder.<br>l<br>Without direction info - the feedback does not provide<br>direction information (proximity switch configuration).<br>Factory setting: [With direction info].|
|Feedback filter|This option defines the frequency used by the feedback filter for<br>low-resolution encoder or proximity switch if the resolution is low.<br>Range: 0.01–200 Hz (off).<br>Factory setting: [200 Hz (off)].|
|Zero speed timer|This option allows the speed to be below 120 RPM when SLS is ac-<br>tive before STO is engaged.<br>Range: 0 s and 10000 s.<br>Factory setting: [10].|

### 8.7.4.3.2 Safe Input

The _Safe Input_ tab details the input channel, settings, failure reaction, and reset functions that are mapped into the VLT® Safety Option MCB 15x Series.

<span id="page-142"></span>

![](../../_img/p0142-01.png){width=682px}

**Figure 159: Safe Input Configuration Tab**

The _Safe Input_ tab contains several sections and configuration possibilities.

<span id="page-143"></span>

**Table 18: Options for Safe Input**

|**Option**|**Description**|
|---|---|
|DI1 safe function|This option defines the safe function used by DI1. The following<br>options are available:<br>l<br>STO - Safe Torque Off is used as the safe functions by DI1.<br>l<br>SS1-A - Safe Stop 1 A is used as the safe function by DI1.<br>l<br>SS1-B - Safe Stop 1 B is used as the safe function by DI1.<br>l<br>SLS-A - Safely Limited Speed A is used as the safe function by<br>DI1.<br>l<br>SLS-B - Safely Limited Speed B is used as the safe function by<br>DI1.<br>l<br>Disabled - The DI1 safe function is disabled.<br>Factory setting: STO.|
|DI1 type|This option defines the DI type used. The following options are<br>available:<br>l<br>NCNC - NCNC type is used.<br>l<br>Antivalent - NO/NC (antivalent) type is used.<br>l<br>NC - 1 NC input type is used.|
|DI1 restart behavior|Restart of the MCB 15x configures the DI1 start behavior. The fol-<br>lowing options are available:<br>l<br>Manual - The restart is performed manually.<br>l<br>Automatic - The restart is performed automatically.<br>Factory setting: Manual.|
|DI2|This option defines the safety function used by DI2. The following<br>options are available:<br>l<br>STO - Safe Torque Off is used as the safe functions by DI2.<br>l<br>SS1-A - Safe Stop 1 A is used as the safe function by DI2.<br>l<br>SS1-B - Safe Stop 1 B is used as the safe function by DI2.<br>l<br>SLS-A - Safely Limited Speed A is used as the safe function by<br>DI2.<br>l<br>SLS-B - Safely Limited Speed B is used as the safe function by<br>DI2.<br>l<br>Disabled - The DI2 safe function is disabled.<br>Factory setting: STO.|
|DI2 type|The option defines the DI2 type used. The following options are<br>available:<br>l<br>NCNC - NCNC type is used.<br>l<br>Antivalent - NO/NC (antivalent) type is used.<br>l<br>NC - 1 NC input type is used.|
|DI2 restart behavior|This option defines the DI2 restart behavior. The following options<br>are available:<br>l<br>Manual – The restart is performed manually.<br>l<br>Automatic – The restart is performed automatically.<br>Factory setting: Manual.|

<span id="page-144"></span>

**Table 19: Options for Input Settings**

|**Option**|**Description**|
|---|---|
|DI1 discrepancy time|This option defines the time for the DI1 signal discrepancy.<br>Range: 0–5000 ms.<br>Factory setting: 10 ms.|
|DI1 stable signal time|This option defines the time for the DI1 signal to become stable.<br>Range: 0–5000 ms.<br>Factory setting: 10 ms.|
|DI2 discrepancy time|This option defines the time for the DI2 signal discrepancy.<br>Range: 0–5000 ms.<br>Factory setting: 10 ms.|
|DI2 stable signal time|This option defines the time for the DI2 signal to become stable.<br>Range 0–5000 ms.<br>Factory setting: 10 ms.|

**Table 20: Options for Failure Reaction**

|**Option**|**Description**|
|---|---|
|External failure reaction|This option defines the reaction that is executed if there is an ex-|
||ternal failure. The following options are available:|
||l<br>STO - STO is executed.|
||l<br>SS1-A - SS1-A is executed.|
||l<br>SS1-B - SS1-B is executed.|
||Factory setting: STO.|

**Table 21: Options for Reset Settings**

|**Option**|**Description**|
|---|---|
|Reset source|This option defines the source for the reset signal for the safe<br>plug-in for MCB 15x. The following options are available:|
||l<br>Drive Reset - The source is a drive reset.|
||l<br>Drive Safe Reset - The source is a safe drive reset.|
||l<br>Safe Option DI2_A - The source is MCB 15x DI2_A.<br>Factory setting: Drive Reset.|

### 8.7.4.3.3 Safe Stop 1

The _Safe Stop 1_ tab allows setting specific scenarios for safe stopping of the drive using designated conditions.

<span id="page-145"></span>

![](../../_img/p0145-02.png){width=620px}

**Figure 160: Safe Stop 1 Tab**

The _Safe Stop 1_ tab contains the following separated sections with the following configuration possibilities:

<span id="page-146"></span>

**Table 22: Options for SS1-A**

|**Option**|**Description**||
|---|---|---|
|Type|This option defines the type for th<br>are available:<br>l<br>Delay - a delay is used to stop<br>l<br>Ramp - a ramp is used to stop<br>Factory setting: Delay.|e safe stopping configuration. The following options<br>the drive safely.<br>the drive safely.|
|Type: Delay|The following configuration options are available when the type is set to delay:||
||Delay time|This option defines the amount of time that<br>is used by the SS1 delay function to ramp<br>the speed down to 0 RPM.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.|
||Ramp profile|This option defines the ramp profile set-<br>ting. The following options are available:<br>l<br>Linear - a linear ramp is used for the<br>delay.|
|||l<br>S-ramp const. time - a constant time<br>ramp is used to stop the drive safely.<br>Factory setting: Linear.|
||Delta time|This option defines the buffer time that is<br>added to the delay time before activating<br>STO.<br>Range: 0–99%.|
||S-ramp Ratio start|This option is configurable only when S-<br>ramp constant time is selected as the ramp<br>profile. This option defines the proportion<br>of the total ramp-down time where the de-<br>celeration torque increases. The greater the<br>percentage value, the greater the jerk com-<br>pensation achieved, and thus the lower the<br>torque jerks in the application.<br>Range: 1–50%.<br>Factory setting: 50%.|
||S-ramp Ratio end|This option is configurable only when S-<br>ramp constant time is selected as the ramp<br>profile. This option defines the proportion<br>of the total ramp-down time where the de-<br>celeration torque increases. The greater the<br>percentage value, the greater the jerk com-<br>pensation achieved, and thus the lower the<br>torque jerks in the application.|
|||Range: 1–50%.|
|||Factory setting: 50%.|

<span id="page-147"></span>

**Table 22: Options for SS1-A -** (continued)

|**Option**|**Description**||
|---|---|---|
|Type: Ramp|The following configuration options are available when the type is set to ramp:||
||Ramping set-up|This option defines the ramping setup<br>used. The following options are available:<br>l<br>Slope - a sloping ramp is used.<br>l<br>Time - a time ramp is used.|
||Deceleration rate|This option is configurable only when slope<br>is selected for the ramping setup. This op-<br>tion defines the deceleration rate for the<br>SS1 slope-based ramp style.<br>Range: 1–30000 RPM/s.<br>Factory setting: 1500 RPM/s.|
||Ramp time|This option is configurable only when time<br>is selected for the ramping setup. It defines<br>the time after which the safe plug-in for<br>VLT® Safety Option MCB 15x Series engages<br>the STO.|
||Delta V|This option defines the tolerance between<br>the calculated speed and the actual speed<br>that the safe plug-in for MCB 15x allows.<br>Range: 1–10000 RPM.<br>Factory setting: 120 RPM.|
||Zero speed|This option defines the speed at which the<br>safe plug-in for MCB 15x engages the STO.<br>Range: 1–600 RPM.|
|||Factory setting: 10 RPM.|

<span id="page-148"></span>

**Table 23: Options for SS1-B**

|**Option**|**Description**||
|---|---|---|
|Type|This option defines the type for th<br>are available:<br>l<br>Delay - a delay is used to stop<br>l<br>Ramp - a ramp is used to stop<br>Factory setting: Delay.|e safe stopping configuration. The following options<br>the drive safely.<br>the drive safely.|
|Type: Delay|The following configuration options are available when the type is set to delay:||
||Delay time|This option defines the amount of time that<br>is used by the SS1 delay function to ramp<br>the speed down to 0 RPM.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.|
||Ramp profile|This option defines the ramp profile set-<br>ting. The following options are available:<br>l<br>Linear - a linear ramp is used for the<br>delay.|
|||l<br>S-ramp const. time - a constant time<br>ramp is used to stop the drive safely.<br>Factory setting: Linear.|
||Delta time|This option defines the buffer time that is<br>added to the delay time before activating<br>STO.<br>Range: 0–99%.|
||S-ramp Ratio start|This option is configurable only when S-<br>ramp constant time is selected as the ramp<br>profile. This option defines the proportion<br>of the total ramp-down time where the de-<br>celeration torque increases. The greater the<br>percentage value, the greater the jerk com-<br>pensation achieved, and thus the lower the<br>torque jerks in the application.<br>Range: 1–50%.<br>Factory setting: 50%.|
||S-ramp Ratio end|This option is configurable only when S-<br>ramp constant time is selected as the ramp<br>profile. This option defines the proportion<br>of the total ramp-down time where the de-<br>celeration torque increases. The greater the<br>percentage value, the greater the jerk com-<br>pensation achieved, and thus the lower the<br>torque jerks in the application.|
|||Range: 1–50%.|
|||Factory setting: 50%.|

<span id="page-149"></span>

**Table 23: Options for SS1-B -** (continued)

|**Option**|**Description**||
|---|---|---|
|Type: Ramp|The following configuration options are available when the type is set to ramp:||
||Ramping set-up|This option defines the ramping setup<br>used. The following options are available:<br>l<br>Slope - a sloping ramp is used.<br>l<br>Time - a time ramp is used.|
||Deceleration rate|This option is configurable only when slope<br>is selected for the ramping setup. This op-<br>tion defines the deceleration rate for the<br>SS1 slope-based ramp style.<br>Range: 1–30000 RPM/s.<br>Factory setting: 1500 RPM/s.|
||Ramp time|This option is configurable only when time<br>is selected for the ramping setup. It defines<br>the time after which the safe plug-in for<br>VLT® Safety Option MCB 15x Series engages<br>the STO.|
||Delta V|This option defines the tolerance between<br>the calculated speed and the actual speed<br>that the safe plug-in for MCB 15x allows.<br>Range: 1–10000 RPM.<br>Factory setting: 120 RPM.|
||Zero speed|This option defines the speed at which safe<br>plug-in for MCB 15x engages the STO.<br>Range: 1–600 RPM.|
|||Factory setting: 10 RPM.|

### 8.7.4.3.4 Safely Limited Speed

The _Safely Limited Speed_ tab allows setting specific scenarios for safely limited speeds of the drives using designated conditions.

<span id="page-150"></span>

![](../../_img/p0150-01.png){width=682px}

**Figure 161: Safely Limited Speed Tab**

The safely limited speed contains the following separated sections with the following configuration possibilities:

**Table 24: Options for SLS-A**

|**Option**|**Description**|
|---|---|
|SLS setup|This option defines the type of the safely limited speed setup. The<br>following options are available:<br>l<br>SLS without ramp.<br>l<br>SLS with ramp.|
|Ramp-down time|This option is configurable only when the SLS with ramp is se-<br>lected in the SLS setup. It defines the ramp-down time for start<br>ramp.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.|
|Cut Off Speed|This option defines the speed at which the fail-safe reaction is acti-<br>vated. This setting should equal the value of the speed limit para-<br>meter plus tolerance.<br>Range: 1–10000 RPM.|

<span id="page-151"></span>

**Table 24: Options for SLS-A -** (continued)

|**Option**|**Description**|
|---|---|
|Speed Limit|This option defines the maximum allowed speed when the SLS<br>function is engaged. This is a speed unit measured in RPM.|
|Fail Safe Reaction|This option defines the safety function that is engaged when the<br>maximum speed is exceeded. The following options are available:|
||l<br>STO - Safe Torque Off is used.|
||l<br>SS1-A - Safe Stop 1-A is used.|
||l<br>SS1-B - Safe Stop 1-B is used.|

**Table 25: Options for SLS-B**

|**Option**|**Description**|
|---|---|
|SLS Setup|This option defines the type of the safely limited speed setup. The<br>following options are available:<br>l<br>SLS without ramp.<br>l<br>SLS with ramp.|
|Ramp-down time|This option is configurable only when the SLS with ramp is se-<br>lected in the SLS Setup. It defines the ramp-down time for start<br>ramp.<br>Range: 0.1–3600 s.<br>Factory setting: 1 s.|
|Cut Off Speed|This option defines the speed at which the fail-safe reaction is acti-<br>vated. This setting should equal the value of the speed limit para-<br>meter plus tolerance.<br>Range: 1–10000 RPM.|
|Speed Limit|This option defines the maximum allowed speed when the SLS<br>function is engaged. This is a speed unit measured in RPM.|
|Fail Safe Reaction|This option defines the safety function that is engaged when the<br>maximum speed is exceeded. The following options are available:<br>l<br>STO - Safe Torque Off is used.<br>l<br>SS1-A - Safe Stop 1-A is used.<br>l<br>SS1-B - Safe Stop 1-B is used.|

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

|**Option**|**Description**|
|---|---|
|SMS enable|The setting of this option selects whether or not the SMS function|
||is enabled:|
||l<br>Inactive - the SMS function is not enabled.|
||l<br>Active - the SMS function is enabled.|
|SMS Cut off Speed|Set at which RPM the SMS function should cut off the drive.|
