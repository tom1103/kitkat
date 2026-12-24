# 5.1.1 8-0* General Settings

## 8-01 Control Site

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) The default value for VLT® AQUA Drive FC 202 and VLT® AutomationDrive FC 301/FC 302 is [0] Digital and ctrl. word._

The setting in this parameter overrides the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital and ctrl.word|Use both digital input and control word.|
|[1]|Digital only|Use digital inputs only.|
|[2]|Controlword only|Use control word only.|

## 8-02 Control Word Source

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the source of the control word: 1 of 2 serial interfaces or 4 installed options. During initial power-up, the drive automatically sets this parameter to [3] Option A if it detects a valid fieldbus option installed in slot A. When the option is removed, the drive detects a configuration change, sets parameter 8-02 Control Word Source to default setting [1] FC RS485, and trips. If an option is installed after initial power-up, the setting of parameter 8-02 Control Word Source does not change, but the drive trips and shows: _Alarm 67, Option Changed_ . When retrofitting a bus option into a drive that did not have a bus option installed earlier, change the control to bus-based. This change is required for safety reasons to avoid an unintended change.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None|Control via serial communication is disabled.|
|[1]|FC RS485|Control via RS-485 terminals 68/69 on the control card.|
|[2]|FC USB|Control via USB on the control card.|
|[3]|Option A|Control via option A.|
|[4]|Option B|Control via option B.|
|[5]|Option C0|Control via option C0.|
|[6]|Option C1|Control via option C1.|
|[30]|External Can|Internal|

<span id="page-43"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[35]|Option A fast|NOTE: This option is only available in FC 302.|
|||Same as option[3] Option A. The reference is transferred faster<br>and without jitter, which ensures more stability and dynamic<br>control. Moreover, all other references are ignored, which means<br>that the drive is controlled by the A-option reference only.|
|[37]|Option C0 fast|NOTE: This option is only available in FC 302.|
|||Same as option[5] Option C0. The reference is transferred faster<br>and without jitter, which ensures more stability and dynamic<br>control. Moreover, all other references are ignored, which means<br>that the drive is controlled by the C-option reference only.|

## 8-03 Control Word Timeout Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.1 - 18000 s<sup>(1)(1)</sup>|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102, the range is 0.5–18000 s. For VLT® AQUA Drive FC 202 the range is 1–18000 s._

Enter the maximum time expected to pass between the reception of 2 consecutive telegrams. If this time is exceeded, it indicates that the serial communication has stopped. The function selected in parameter 8-04 Control Word Timeout Function is then carried out. A valid control word triggers the timeout counter.

## 8-04 Control Word Timeout Function

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the default value is [0] Off._

Select the timeout function. The timeout function activates when the control word is not updated within the time period specified in parameter 8-03 Control Word Timeout Time.

### NOTE:

To change the setup after a timeout, configure as follows:

1. Set parameter 0-10 Active Set-up to [9] Multi setup.

2. Select the relevant link in parameter 0-12 This Set-up Linked to.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Resumes control via fieldbus (fieldbus or standard), using the|
|||most recent control word.|
|[1]|Freeze output|Freezes output frequency until communication resumes.|
|[2]|Stop|Stops with auto restart when communication resumes.|
|[3]|Jogging|Runs the motor at jog frequency until communication resumes.|

![](../../_img/p0043-15.png){width=720px}

<span id="page-44"></span>

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[4]|Max. speed|Runs the motor at maximum frequency until communication<br>resumes.|||
|[5]|Stop and trip|Stops the motor, then resets the drive to restart:<br>l<br>l<br>l|Via the fieldbus.<br>Via [ Reset ].<br>Via a digital input.||
|[6]|Qstop and trip|version 48.1X or newer.<br>Stops the motor with the quick stop ramp (parameter 3-81 Quick<br>Stop Ramp Time ). Perform a reset to restart the drive.|NOTE: This option is only available in FC 302 with IMC software||
|[7]|Select setup 1|Changes the setup after a control word timeout. If communication<br>resumes after a timeout, parameter 8-05 End-of-Timeout Function<br>either resumes the setup used before the timeout, or retains the<br>setup endorsed by the timeout function.|||
|[8]|Select setup 2|See [7] Select set-up 1 .|||
|[9]|Select setup 3|See [7] Select set-up 1 .|||
|[10]|Select setup 4|See [7] Select set-up 1 .|||
|[16]|Activate emcy mode|This option automatically triggers fire mode/emergency mode on<br>communication loss and returns to normal when communication<br>resumes.|||
|[20]|N2 override release||NOTE: This option is only available in FC 102 and FC 202.||
|[26]|Trip|Controller Option MCO 302.|NOTE: This option is only available in FC 302 with VLT® Motion||
|[27]|Forced stop and trip||NOTE: This option is only available in FC 102 and FC 202.||
|[30]|Warning only||NOTE: This option is only available in FC 102 and FC 202.||

## 8-05 End-of-Timeout Function

|**Default value:**|[1] Resume set-up|**Parameter type:**||Option|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**||–|
|**Data type:**|Uint8|**Change during operation:**||True|

Select the action after receiving a valid control word following a timeout. This parameter is active only when parameter 8-04 Control Word Timeout Function is set to:

- [7] Setup 1

- [8] Setup 2

- [9] Setup 3

- [10] Setup 4

<span id="page-45"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Hold set-up|Retains the setup selected in parameter8-04 Control Word<br>Timeout Functionand shows a warning until parameter8-06 Reset<br>Control Word Timeouttoggles. Then the drive resumes its original|
|||setup.|
|[1]*|Resume setup|Resumes the setup that was active before the timeout.|

## 8-06 Reset Control Word Timeout

|**Default value:**|[0] Do not reset|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is active only when [0] Hold set-up has been selected in parameter 8-05 End-of-Timeout Function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Do not reset|Retains the setup specified in parameter8-04 Control Word<br>Timeout Function, following a control word timeout.|
|[1]|Do reset|Restores the drive to the original setup following a control word<br>timeout. The drive resets and then immediately reverts to the[0]<br>Do not resetsetting.|

## 8-07 Diagnosis Trigger

|**Default value:**|[0] Disable|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter has no function for DeviceNet.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disable||
|[1]|Trigger on alarms||
|[2]|Trigger alarm/warn.||

## 8-08 Readout Filtering

|**Default value:**|–|**Parameter type:**|Option, Array [1]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this function if the speed feedback value readouts on the fieldbus fluctuate. Select [1] Motor Data LP-Filter if the function is required. A power cycle is required for changes to take effect.

<span id="page-46"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Motor data Std-Filt.|Normal fieldbus readouts.|
|[1]|Motor data LP-Filter|Filtered fieldbus readouts of the following parameters:<br>l<br>Parameter16-10 Power [kW]|
|||l<br>Parameter16-11 Power [hp]<br>l<br>Parameter16-12 Motor Voltage|
|||l<br>Parameter16-14 Motor current|
|||l<br>Parameter16-16 Torque [Nm]|
|||l<br>Parameter16-17 Speed [RPM]|
|||l<br>Parameter16-22 Torque [%]|
|||l<br>Parameter16-25 Torque [Nm] High|

## 8-09 Communication Charset

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only valid for VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

Select the communication character set to be supported.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|ISO 8859-1||
|[1]|ANSI X3.4||
|[2]|UTF-8||
