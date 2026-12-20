# 6.2.10 0-9* Varia

## 0-91 Integrity Check at Power-up

|**Default value:**|[0] No check|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter controls the behavior of the boot time integrity check of installed software. The boot loader checks the integrity of the application firmware before loading and executing, both AOC and DTM. If the integrity check fails for AOC, the boot process is stopped. On the next power-up, the drive will try to execute Testmonitor instead. Testmonitor mode can be used to flash another software. However, if the integrity check also fails for Testmonitor, the control card cannot be recovered on the field and must be replaced.

The integrity of the _Security Configuration File_ (SCF) is always checked on every power-up and on every update of the file. If this parameter is set to [2] Always, the integrity of the SCF is checked before being loaded.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No check|There is no boot time integrity check of the firmware. However, a<br>check of the SCF takes place.|
|[1]|After firmware update|The integrity of the firmware is only checked once on the next<br>power-up after a software update.|
|[2]|Always|The integrity of software and the SCF is checked at every power-<br>up. Depending on the size of the software and SCF, the integrity<br>check may delay the start-up time by 2–3 s.|

## 0-92 Checksum (SHA256)

|**Default value:**<br>0|**Parameter type:**|Readout, Array [7]|
|---|---|---|

<span id="page-75"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|VisStr[64]|**Change during operation:**|False|

This is a readout parameter for integrity hash values (256-bit value produced by SHA-2 algorithm represented as 64 hexadecimal symbols). Each index shows a calculated hash of an installed application firmware or stored file that is a fundamental corner stone maintaining the integrity and security of the device.

Index values correspond to the following:

- [0] Checksum of the installed Application Oriented Controller (AOC) software.

- [1] Checksum of the _Security Configuration File_ , 0 if the security file is not uploaded to the drive, or it is not in use/invalid.

- [2] 0, reserved.

- [3] Checksum of the installed Testmonitor software.

- [4] Always 0, reserved.

- [5] B-option FW.

- [6] C-option FW.

## 0-93 Session Timeout (in Seconds)

|**Default value:**|300 s|**Parameter type:**|Range, 30 - 3000000|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Set for how many seconds a session of a logged-in user is kept active after a period of inactivity. Inactivity is measured differently for different access ports. For the LCP, a user is defined as inactive if no keys are pressed. Serial or network communication is inactive if no requests are sent to the drive.

## 0-94 Max Login Attempts

|**Default value:**|5|**Parameter type:**|Range, 1 - 255|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Set the number of failed login attempts that are allowed on a given interface before a rate-limited cool-down is activated on that interface. When an interface is in cool-down for the 1st time, no user sessions can be started on that access port for 30 s. Following authentication failures on the channel will increase the cool-down time geometrically until reaching a sealing limit of approximately 8 minutes. During the cool-down time, all user log-on actions will fail. This is a measure to protect the drive from brute force attacks using the hardware of the unit. To avoid a denial of service attack, a cool-down can be ended prematurely on a given interface if an authorized person logs in on another channel and changes the value of this parameter.

Changing the value of this parameter resets all the cool-down timers for all the interfaces.

The factory setting is 5 failed attempts before cool-down is activated. If the cool-down behavior is not acceptable, set the parameter to a maximum value of 255.

## 0-95 Warning LED Blinking

|**Default value:**|[0] Constant on|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../../_img/p0075-21.png){width=720px}

<span id="page-76"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Constant on||
|[1]|Blinking|Use[1] Blinkingto identify a drive when many drives are mounted|
|||together.|
