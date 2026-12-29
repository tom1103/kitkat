# 6.2.10 0-9* Varia

## 0-91 Integrity Check at Power-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No check</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter controls the behavior of the boot time integrity check of installed software. The boot loader checks the integrity of the application firmware before loading and executing, both AOC and DTM. If the integrity check fails for AOC, the boot process is stopped. On the next power-up, the drive will try to execute Testmonitor instead. Testmonitor mode can be used to flash another software. However, if the integrity check also fails for Testmonitor, the control card cannot be recovered on the field and must be replaced.

The integrity of the _Security Configuration File_ (SCF) is always checked on every power-up and on every update of the file. If this parameter is set to [2] Always, the integrity of the SCF is checked before being loaded.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No check</td><td>There is no boot time integrity check of the firmware. However, a check of the SCF takes place.</td></tr>
<tr><td>[1]</td><td>After firmware update</td><td>The integrity of the firmware is only checked once on the next power-up after a software update.</td></tr>
<tr><td>[2]</td><td>Always</td><td>The integrity of software and the SCF is checked at every power-up. Depending on the size of the software and SCF, the integrity check may delay the start-up time by 2–3 s.</td></tr>
</table>
</div>

## 0-92 Checksum (SHA256)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [7]</td></tr>
</table>
</div>

<span id="page-75"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[64]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>300 s</td><td><strong>Parameter type:</strong></td><td>Range, 30 - 3000000</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set for how many seconds a session of a logged-in user is kept active after a period of inactivity. Inactivity is measured differently for different access ports. For the LCP, a user is defined as inactive if no keys are pressed. Serial or network communication is inactive if no requests are sent to the drive.

## 0-94 Max Login Attempts

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 255</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the number of failed login attempts that are allowed on a given interface before a rate-limited cool-down is activated on that interface. When an interface is in cool-down for the 1st time, no user sessions can be started on that access port for 30 s. Following authentication failures on the channel will increase the cool-down time geometrically until reaching a sealing limit of approximately 8 minutes. During the cool-down time, all user log-on actions will fail. This is a measure to protect the drive from brute force attacks using the hardware of the unit. To avoid a denial of service attack, a cool-down can be ended prematurely on a given interface if an authorized person logs in on another channel and changes the value of this parameter.

Changing the value of this parameter resets all the cool-down timers for all the interfaces.

The factory setting is 5 failed attempts before cool-down is activated. If the cool-down behavior is not acceptable, set the parameter to a maximum value of 255.

## 0-95 Warning LED Blinking

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Constant on</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0075-21.png){width=720px}

<span id="page-76"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Constant on</td><td></td></tr>
<tr><td>[1]</td><td>Blinking</td><td>Use [1] Blinking to identify a drive when many drives are mounted together.</td></tr>
</table>
</div>
