# 5.2 Parameter Group 8- Communication and Options

## 5.2.1 8-0* General Settings

### 8-01 Control Site

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) The default value for VLT® AQUA Drive FC 202 and VLT® AutomationDrive FC 301/FC 302 is [0] Digital and ctrl. word._

The setting in this parameter overrides the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital and ctrl.word</td><td>Use both digital input and control word.</td></tr>
<tr><td>[1]</td><td>Digital only</td><td>Use digital inputs only.</td></tr>
<tr><td>[2]</td><td>Controlword only</td><td>Use control word only.</td></tr>
</table>
</div>

### 8-02 Control Word Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0037-15.png){width=720px}

<span id="page-38"></span>

#### Data type: Uint8 Change during operation: True

Select the source of the control word: 1 of 2 serial interfaces or 4 installed options. During initial power-up, the drive automatically sets this parameter to [3] Option A if it detects a valid fieldbus option installed in slot A. When the option is removed, the drive detects a configuration change, sets parameter 8-02 Control Word Source to default setting [1] FC RS485, and trips. If an option is installed after initial power-up, the setting of parameter 8-02 Control Word Source does not change, but the drive trips and shows: _Alarm 67, Option Changed_ . When retrofitting a bus option into a drive that did not have a bus option installed earlier, change the control to bus-based. This change is required for safety reasons to avoid an unintended change.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>Control via serial communication is disabled.</td></tr>
<tr><td>[1]</td><td>FC RS485</td><td>Control via RS-485 terminals 68/69 on the control card.</td></tr>
<tr><td>[2]</td><td>FC USB</td><td>Control via USB on the control card.</td></tr>
<tr><td>[3]</td><td>Option A</td><td>Control via option A.</td></tr>
<tr><td>[4]</td><td>Option B</td><td>Control via option B.</td></tr>
<tr><td>[5]</td><td>Option C0</td><td>Control via option C0.</td></tr>
<tr><td>[6]</td><td>Option C1</td><td>Control via option C1.</td></tr>
<tr><td>[30]</td><td>External Can</td><td>Internal</td></tr>
<tr><td>[35]</td><td>Option A fast</td><td>NOTE: This option is only available in FC 302.<br>Same as option [3] Option A. The reference is transferred faster and without jitter, which ensures more stability and dynamic control. Moreover, all other references are ignored, which means that the drive is controlled by the A-option reference only.</td></tr>
<tr><td>[37]</td><td>Option C0 fast</td><td>NOTE: This option is only available in FC 302.<br>Same as option [5] Option C0. The reference is transferred faster and without jitter, which ensures more stability and dynamic control. Moreover, all other references are ignored, which means that the drive is controlled by the C-option reference only.</td></tr>
</table>
</div>

### 8-03 Control Word Timeout Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 18000 s<sup>(1)(1)</sup></td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102, the range is 0.5–18000 s. For VLT® AQUA Drive FC 202 the range is 1–18000 s._

Enter the maximum time expected to pass between the reception of 2 consecutive telegrams. If this time is exceeded, it indicates that the serial communication has stopped. The function selected in parameter 8-04 Control Word Timeout Function is then carried out. A valid control word triggers the timeout counter.

### 8-04 Control Word Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0038-10.png){width=701px}

<span id="page-39"></span>

#### Data type:

|Uint8|
|---|

#### Change during operation:

|True|
|---|

_1) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the default value is [0] Off._

Select the timeout function. The timeout function activates when the control word is not updated within the time period specified in parameter 8-03 Control Word Timeout Time.

NOTE:

To change the setup after a timeout, configure as follows:

1. Set parameter 0-10 Active Set-up to [9] Multi setup.

2. Select the relevant link in parameter 0-12 This Set-up Linked to.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Resumes control via fieldbus (fieldbus or standard), using the most recent control word.</td></tr>
<tr><td>[1]</td><td>Freeze output</td><td>Freezes output frequency until communication resumes.</td></tr>
<tr><td>[2]</td><td>Stop</td><td>Stops with auto restart when communication resumes.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Runs the motor at jog frequency until communication resumes.</td></tr>
<tr><td>[4]</td><td>Max. speed</td><td>Runs the motor at maximum frequency until communication resumes.</td></tr>
<tr><td>[5]</td><td>Stop and trip</td><td>Stops the motor, then resets the drive to restart:<br>• Via the fieldbus.<br>• Via [Reset].<br>• Via a digital input.</td></tr>
<tr><td>[6]</td><td>Qstop and trip</td><td>Stops the motor with the quick stop ramp (parameter 3-81 Quick Stop Ramp Time). Perform a reset to restart the drive.<br>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[7]</td><td>Select setup 1</td><td>Changes the setup after a control word timeout. If communication resumes after a timeout, parameter 8-05 End-of-Timeout Function either resumes the setup used before the timeout, or retains the setup endorsed by the timeout function.</td></tr>
<tr><td>[8]</td><td>Select setup 2</td><td>See [7] Select set-up 1.</td></tr>
<tr><td>[9]</td><td>Select setup 3</td><td>See [7] Select set-up 1.</td></tr>
<tr><td>[10]</td><td>Select setup 4</td><td>See [7] Select set-up 1.</td></tr>
<tr><td>[20]</td><td>N2 override release</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[26]</td><td>Trip</td><td>Only available in FC 302 with VLT® Motion Controller Option MCO 302.</td></tr>
</table>
</div>

<span id="page-40"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[27]</td><td>Forced stop and trip</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[30]</td><td>Warning only</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
</table>
</div>

### 8-05 End-of-Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Resume set-up</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action after receiving a valid control word following a timeout. This parameter is active only when parameter 8-04 Control Word Timeout Function is set to:

- [7] Setup 1

- [8] Setup 2

- [9] Setup 3

- [10] Setup 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Hold set-up</td><td>Retains the setup selected in parameter 8-04 Control Word Timeout Function and shows a warning until parameter 8-06 Reset Control Word Timeout toggles. Then the drive resumes its original setup.</td></tr>
<tr><td>[1]*</td><td>Resume setup</td><td>Resumes the setup that was active before the timeout.</td></tr>
</table>
</div>

### 8-06 Reset Control Word Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is active only when [0] Hold set-up has been selected in parameter 8-05 End-of-Timeout Function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>Retains the setup specified in parameter 8-04 Control Word Timeout Function, following a control word timeout.</td></tr>
<tr><td>[1]</td><td>Do reset</td><td>Restores the drive to the original setup following a control word timeout. The drive resets and then immediately reverts to the [0] Do not reset setting.</td></tr>
</table>
</div>

## 5.2.2 8-1* Control Profile

### 8-10 Control Word Profile

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-41"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the default value is [0] FC profile._

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For guidelines in selection of [0] FC profile and [1] PROFIdrive profile, refer to the productspecific design guide. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>FC profile</td><td></td></tr>
<tr><td>[1]</td><td>PROFIdrive profile</td><td></td></tr>
<tr><td>[3]</td><td>FC motion profile</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X.<br>Assigns motion-specific functions to various control and status word bits. This option is available when [9] Positioning or [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[5]</td><td>ODVA</td><td>Available only with VLT® DeviceNet MCA 104 and VLT® EtherNet/IP MCA 121.</td></tr>
<tr><td>[7]</td><td>CANopen DSP 402</td><td></td></tr>
<tr><td>[8]</td><td>MCO</td><td>NOTE: Only available in FC 302 with VLT® Motion Controller Option MCO 302.</td></tr>
<tr><td>[22]</td><td>PROFIdrive v4_2 profile</td><td></td></tr>
<tr><td>[23]</td><td>Advanced MCO STW</td><td>NOTE: Only available in FC 302 with VLT® Motion Controller Option MCO 302.</td></tr>
<tr><td>[24]</td><td>VIK-NAMUR</td><td>NOTE: Only available in FC 202 and FC 302.</td></tr>
</table>
</div>

### 8-13 Configurable Status Word STW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option, Array [16]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the default value is [1] Profile default._

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

<span id="page-42"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No function</td><td>The input is always low.</td></tr>
<tr><td>[1]</td><td>Profile default</td><td>Dependent on the profile set in parameter 8-10 Control Profile.</td></tr>
<tr><td>[2]</td><td>Alarm 68 Only</td><td>The input goes high whenever Alarm 68 Safe Stop Activated is active and goes low whenever Alarm 68 Safe Stop Activated is not active.</td></tr>
<tr><td>[3]</td><td>Trip excl Alarm 68</td><td></td></tr>
<tr><td>[4]</td><td>Position error</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>The position is outside its limits set in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
<tr><td>[5]</td><td>Position limit</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position for the time set in parameter 4-72 Position Error Timeout.</td></tr>
<tr><td>[6]</td><td>Touch on target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[7]</td><td>Touch activated</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[8]</td><td>Touch sensor found</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.<br>The touch sensor has been detected.</td></tr>
<tr><td>[9]</td><td>Vir. master on ref</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.<br>The virtual master is running on the set reference.</td></tr>
<tr><td>[10]</td><td>T18DI status</td><td>The bit indicates the status of terminal 18. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[11]</td><td>T19DI status</td><td>The bit indicates the status of terminal 19. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[12]</td><td>T27DI status</td><td>The bit indicates the status of terminal 27. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[13]</td><td>T29DI status</td><td>The bit indicates the status of terminal 29. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[14]</td><td>T32DI status</td><td>The bit indicates the status of terminal 32. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
</table>
</div>

<span id="page-43"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[15]</td><td>T33DI status</td><td>The bit indicates the status of terminal 33. 0 indicates that the terminal is low. 1 indicates that the terminal is high.</td></tr>
<tr><td>[16]</td><td>T37DI status</td><td>The input goes high whenever T37 has 0 V and goes low whenever T37 has 24 V.</td></tr>
<tr><td>[17]</td><td>X30/2 DI status</td><td></td></tr>
<tr><td>[18]</td><td>X30/3 DI status</td><td></td></tr>
<tr><td>[19]</td><td>X30/4 DI status</td><td></td></tr>
<tr><td>[20]</td><td>CTW timeout toggle inverse</td><td>NOTE: This option is only available in FC 202 and FC 302.</td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td>The thermal warning turns on when the temperature exceeds the limit in the motor, drive, brake resistor, or thermistor.</td></tr>
<tr><td>[22]</td><td>Execution distance extended</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.9X or newer.<br>Indicates that the offset execution distance (set in parameter 17-95 Offset Execution Distance) has been extended due to speed/ramp limitation.</td></tr>
<tr><td>[29]</td><td>Protection mode</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td>Output logic is 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake modules. Use the output/relay to cut out the main voltage from the drive.</td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td></td></tr>
<tr><td>[49]</td><td>Derate active</td><td>NOTE: This option is only available in FC 102 and FC 301/FC 302.</td></tr>
<tr><td>[54]</td><td>Running</td><td></td></tr>
<tr><td>[59]</td><td>On reference</td><td></td></tr>
<tr><td>[60]</td><td>Comparator 0</td><td>See parameter group 13-1* Comparators. If comparator 0 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[61]</td><td>Comparator 1</td><td>See parameter group 13-1* Comparators. If comparator 1 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[62]</td><td>Comparator 2</td><td>See parameter group 13-1* Comparators. If comparator 2 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[63]</td><td>Comparator 3</td><td>See parameter group 13-1* Comparators. If comparator 3 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[64]</td><td>Comparator 4</td><td>See parameter group 13-1* Comparators. If comparator 4 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[65]</td><td>Comparator 5</td><td>See parameter group 13-1* Comparators. If comparator 5 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
</table>
</div>

<span id="page-44"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[66]</td><td>Comparator 6</td><td>See parameter group 13-1* Comparators. If comparator 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td>See parameter group 13-1* Comparators. If comparator 7 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td>See parameter group 13-1* Comparators. If comparator 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td>See parameter group 13-1* Comparators. If comparator 9 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[70]</td><td>Logic rule 0</td><td>See parameter group 13-4* Logic Rules. If logic rule 0 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[71]</td><td>Logic rule 1</td><td>See parameter group 13-4* Logic Rules. If logic rule 1 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td>See parameter group 13-4* Logic Rules. If logic rule 2 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td>See parameter group 13-4* Logic Rules. If logic rule 3 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td>See parameter group 13-4* Logic Rules. If logic rule 4 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td>See parameter group 13-4* Logic Rules. If logic rule 5 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[76]</td><td>Logic rule 6</td><td>See parameter group 13-4* Logic Rules. If logic rule 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[77]</td><td>Logic rule 7</td><td>See parameter group 13-4* Logic Rules. If logic rule 7 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[78]</td><td>Logic rule 8</td><td>See parameter group 13-4* Logic Rules. If logic rule 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[79]</td><td>Logic rule 9</td><td>See parameter group 13-4* Logic Rules. If logic rule 9 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[80]</td><td>SL digital out A</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [38] Set digital out A high is executed. The output goes low whenever the smart logic action [32] Set digital out A low is executed.</td></tr>
<tr><td>[81]</td><td>SL digital out B</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [39] Set digital out B high is executed. The output goes low whenever the smart logic action [33] Set digital out B low is executed.</td></tr>
<tr><td>[82]</td><td>SL digital out C</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [40] Set digital out C high is executed. The output goes low whenever the smart logic action [34] Set digital out C low is executed.</td></tr>
<tr><td>[83]</td><td>SL digital out D</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [41] Set digital out D high is executed. The output goes low whenever the smart logic action [35] Set digital out D low is executed.</td></tr>
</table>
</div>

![](../_img/p0044-02.png){width=701px}

<span id="page-45"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[84]</td><td>SL digital out E</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [42] Set digital out E high is executed. The output goes low whenever the smart logic action [36] Set digital out E low is executed.</td></tr>
<tr><td>[85]</td><td>SL digital out F</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [43] Set digital out F high is executed. The output goes low whenever the smart logic action [37] Set digital out F low is executed.</td></tr>
<tr><td>[86]</td><td>ATEX ETR cur. alarm</td><td></td></tr>
<tr><td>[87]</td><td>ATEX ETR freq. alarm</td><td></td></tr>
<tr><td>[88]</td><td>ATEX ETR cur. warning</td><td></td></tr>
<tr><td>[89]</td><td>ATEX ETR freq. warning</td><td></td></tr>
<tr><td>[90]</td><td>Safe function active</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[91]</td><td>Safe opt. reset. req.</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[92]</td><td>IGBT-cooling</td><td>NOTE: This option is only available in FC 301/FC 302.</td></tr>
<tr><td>[96]</td><td>Reverse after ramp</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.<br>Indicates if the direction of rotation should be reversed. Depends on whether the speed reference is positive or negative after the ramp specified in parameter 16-48 Speed Ref. After Ramp [RPM].</td></tr>
<tr><td>[121]</td><td>Cavitation</td><td></td></tr>
<tr><td>[122]</td><td>Cavitation S2</td><td></td></tr>
<tr><td>[123]</td><td>Cavitation thld at max/min</td><td></td></tr>
<tr><td>[181]</td><td>Prev. maintenance</td><td></td></tr>
<tr><td>[190]</td><td>No-flow</td><td>NOTE: This option in only available in FC 102 and FC 202.</td></tr>
<tr><td>[191]</td><td>Dry pump</td><td>NOTE: This option in only available in FC 102 and FC 202.</td></tr>
<tr><td>[192]</td><td>End of curve</td><td>NOTE: This option in only available in FC 102 and FC 202.</td></tr>
<tr><td>[193]</td><td>Sleep mode</td><td>NOTE: This option in only available in FC 102 and FC 202.</td></tr>
<tr><td>[194]</td><td>Broken belt</td><td>NOTE: This option in only available in FC 102 and FC 202.</td></tr>
</table>
</div>

<span id="page-46"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[196]</td><td>Fire mode/Emcy mode is active</td><td>The drive is operating in emergency mode. See parameter group 24-0* Fire Mode/24-0* Emergency Mode.</td></tr>
<tr><td>[197]</td><td>Fire mode/Emcy mode was active</td><td>The drive has been operating in fire mode/emergency mode.</td></tr>
<tr><td>[198]</td><td>Fire mode/Emcy mode limits</td><td>During fire mode/emergency mode operation, 1 of the critical alarms has been activated and suppressed by fire mode/emergency mode. This may lead to reduced drive performance and expected operation lifetime before service is required.</td></tr>
<tr><td>[200]</td><td>User defined alerts</td><td></td></tr>
<tr><td>[210]</td><td>Pos. set acknowledge</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.9X or newer.<br>Acknowledge activation of the set target position.</td></tr>
<tr><td>[231]</td><td>In power lim. mot.</td><td>NOTE: This option is only available in FC 302.<br>See parameter group 4-8* Power Limit. Use this option in motor mode only.</td></tr>
<tr><td>[232]</td><td>In power lim. gen.</td><td>NOTE: This option is only available in FC 302.<br>See parameter group 4-8* Power Limit. Use this option in generating mode only.</td></tr>
<tr><td>[233]</td><td>In power limit</td><td>NOTE: This option is only available in FC 302.<br>See parameter group 4-8* Power Limit. Use this option in both motor and generating modes.</td></tr>
<tr><td>[234]</td><td>Fire m./Emcy m. OPR unexpected</td><td>Fire mode/emergency mode is not operating as expected, for example, live zero monitoring on an analog input is activated.</td></tr>
<tr><td>[254]</td><td>Testing fire mode/emcy mode</td><td>Fire mode/emergency mode was activated in a special test mode where the drive stops on all alarms.</td></tr>
</table>
</div>

### 8-14 Configurable Control Word CTW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Profile default</td><td><strong>Parameter type:</strong></td><td>Option, Array [16]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>The drive ignores the information in this bit.</td></tr>
<tr><td>[1]*</td><td>Profile default</td><td>Dependent on the profile set in parameter 8-10 Control Profile.</td></tr>
<tr><td>[2]</td><td>CTW valid, active low</td><td>If set to 1, the drive ignores the remaining bits of the control word.</td></tr>
</table>
</div>

<span id="page-47"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Safe option reset</td><td>NOTE: This option is only available in FC 302.<br>This function is only available in bits 12–15 of the control word if a safety option is mounted in the drive. The reset is executed on a 0⇒1 transition and resets the safety option as set in parameter 42-24 Restart behavior.</td></tr>
<tr><td>[4]</td><td>PID error inverse</td><td>NOTE: This option is only available in FC 301/FC 302.<br>Inverts the resulting error from the process PID controller. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[5]</td><td>PID reset I part</td><td>NOTE: This option is only available in FC 301/FC 302.<br>Resets the I-part of the process PID controller. Equivalent<br>to parameter 7-40 Process PID I-part Reset. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[6]</td><td>PID enable</td><td>NOTE: This option is only available in FC 301/FC 302.<br>Enables the extended process PID controller. Equivalent to parameter 7-50 Process PID Extended PID. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[7]</td><td>External interlock</td><td></td></tr>
<tr><td>[10]</td><td>Bit 10 = 0&gt;CTW timeout</td><td></td></tr>
<tr><td>[11]</td><td>Start homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Starts the homing function selected in parameter 17-80 Homing Function. Must remain high until homing is done, otherwise homing is aborted.</td></tr>
<tr><td>[12]</td><td>Activate touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Activates monitoring of the touch sensor input.</td></tr>
<tr><td>[13]</td><td>Sync. to pos mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Select positioning in synchronization mode.</td></tr>
<tr><td>[14]</td><td>Ramp 2</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Select between ramp 1 (parameter group 3-4* Ramp 1) and ramp 2 (parameter group 3-5* Ramp 2).</td></tr>
</table>
</div>

![](../_img/p0047-02.png){width=720px}

<span id="page-48"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[15]</td><td>Relay 1</td><td>Control relay 1.</td></tr>
<tr><td>[16]</td><td>Relay 2</td><td>Control relay 2.</td></tr>
<tr><td>[17]</td><td>Speed mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Select the speed mode when [9] Positioning or [10] Synchronization is selected in parameter 1-00 Configuration Mode. Speed reference is set by reference resource 1 or fieldbus REF1 relative to parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[18]</td><td>Enable vir. master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Enable the signal for the virtual master function. The option is applicable when [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[19]</td><td>Enable mast. offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Activates the master offset selected in parameter 3-26 Master Offset when parameter 17-93 Master Offset Selection has a selection from [1] Absolute to [5] Relative Touch Sensor.</td></tr>
<tr><td>[20]</td><td>Control word toggle command</td><td>Changes the sign of the set target position. For example, if the set target is 1000, the activation of this option changes the value to -1000.</td></tr>
<tr><td>[21]</td><td>Target inverse</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.<br>Changes the sign of the set target position. For example, if the set target is 1000, the activation of this option changes the value to -1000.</td></tr>
<tr><td>[22]</td><td>Digital out 27</td><td></td></tr>
<tr><td>[23]</td><td>Digital out 29</td><td></td></tr>
<tr><td>[24]</td><td>Digital out X30/6</td><td></td></tr>
<tr><td>[25]</td><td>Digital out X30/7</td><td></td></tr>
<tr><td>[26]</td><td>Home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.<br>NOTE: Accuracy of the home position depends on the delay in transferring the signals.<br>The home sensor is connected via fieldbus master.</td></tr>
</table>
</div>

<span id="page-49"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[27]</td><td>Touch sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.<br>NOTE: Accuracy of the home position depends on the delay in transferring the signals.<br>The touch sensor is connected via fieldbus master.</td></tr>
<tr><td>[28]</td><td>Position vir. master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Activates position-controlled virtual master when [9] Positioning or [10] Synchronization is selected in parameter 1-00 Configuration Mode. When the option is selected, the following occurs:<br>• Target position is set by Fieldbus Pos Ref or preset target is as defined in parameter 3-20 Preset Target.<br>• Speed is set relative to parameter 3-27 Virtual Master Max Ref by the source selected in parameter 3-15 Reference Resource 1 or fieldbus REF1.<br>• Acceleration and deceleration are set as defined in parameter group 3-6* Ramp 3.</td></tr>
<tr><td>[29]</td><td>Set master home</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Sets the actual master position as defined in parameter 17-88 Master Home Position.</td></tr>
<tr><td>[30]</td><td>Set vir. mas. pos. to actual</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.<br>Bit for setting the virtual master position = the actual follower position. This is needed for setting the correct starting position for position-controlled virtual master ensuring that the virtual master ensuring that the virtual master position is aligned with the physical position of the follower.</td></tr>
<tr><td>[31]</td><td>Activate CAM table</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.<br>Signal for activating a new CAM table while running with bumpless transfer.</td></tr>
<tr><td>[32]</td><td>Halt</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[33]</td><td>Bit 10 = 0 &gt; CTW TO always</td><td></td></tr>
</table>
</div>

<span id="page-50"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[34]</td><td>Activate CAM cycles</td><td>NOTE: This option is only available with IMC software version<br>48.96 or newer.<br>Activates the number of CAM cycles set in parameter 17-97 Number of CAM Cycles.</td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td>NOTE: This option is only available in FC 102 and FC 302.</td></tr>
<tr><td>[78]</td><td>Reset preventive maintenance word</td><td></td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td>NOTE: This option is only available in FC 202.</td></tr>
<tr><td>[86]</td><td>Flow confirmation</td><td>NOTE: This option is only available in FC 202.</td></tr>
<tr><td>[94]</td><td>Light load detection</td><td>NOTE: This option is only available in FC 302.<br>Use this option to ensure drive runs in the direction which requires least energy (UPS capacity), during an emergency.</td></tr>
<tr><td>[95]</td><td>Evacuation mode</td><td>NOTE: This option is only available in FC 302.<br>Use this function to operate the drive at reduced DC voltage for evacuating people in case of power failure.</td></tr>
<tr><td>[189]</td><td>Fire mode/emergency mode</td><td></td></tr>
<tr><td>[190]</td><td>Fire mode/emcy mode ref bit 0</td><td>Enables a choice between 1 of the 8 preset references.</td></tr>
<tr><td>[191]</td><td>Fire mode/emcy mode ref bit 1</td><td>Enables a choice between 1 of the 8 preset references.</td></tr>
<tr><td>[192]</td><td>Fire mode/emcy mode ref bit 2</td><td>Enables a choice between 1 of the 8 preset references.</td></tr>
<tr><td>[195]</td><td>Test fire mode/emcy mode</td><td>Fire mode/emergency mode is activated in a special test mode where the drive stops on all alarms.</td></tr>
<tr><td>[231]</td><td>Power limit mot.</td><td>NOTE: This option is only available in FC 302.<br>See parameter group 4-8* Power Limit. Use this option in the motor mode only.</td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td>NOTE: This option is only available in FC 302.<br>See parameter group 4-8* Power Limit. Use this option in the generating mode only.</td></tr>
<tr><td>[233]</td><td>Power limit both</td><td>NOTE: This option is only available in FC 302.<br>See parameter group 4-8* Power Limit. Use this option in both the motor and the generating modes.</td></tr>
</table>
</div>

<span id="page-51"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[234]</td><td>Light load+evacuation</td><td>NOTE: This option is only available in FC 302.<br>Use this option to ensure that the drive runs in the direction which requires least energy (UPS capacity), during an emergency and to operate the drive at reduced DC-voltage for evacuating people in case of power failure.</td></tr>
<tr><td>[235]</td><td>Setup bit 0</td><td></td></tr>
<tr><td>[236]</td><td>Setup bit 1</td><td></td></tr>
</table>
</div>

### 8-19 Product Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select 0 to read out the actual fieldbus product code according to the mounted fieldbus option. Select 1 to read out the actual vendor ID.

## 5.2.3 8-5* Digital/Bus

### 8-50 Coasting Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the coasting function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the coasting function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the coasting function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the coasting function.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the coasting function.</td></tr>
</table>
</div>

### 8-51 Quick Stop Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102 and VLT® AutomationDrive FC 301/FC 302, the default value is [3] Logic OR._

Select the control of the quick stop function via the terminals and/or via the bus.

<span id="page-52"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td></td></tr>
<tr><td>[1]</td><td>Bus</td><td></td></tr>
<tr><td>[2]</td><td>Logic AND</td><td></td></tr>
<tr><td>[3]</td><td>Logic OR</td><td></td></tr>
<tr><td>[4]</td><td>Disabled</td><td>NOTE: This option is only available in FC 202.<br>The quick stop function is disabled.</td></tr>
</table>
</div>

### 8-52 DC Brake Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select control of the DC brake via the terminals (digital input) and/or via the fieldbus.

NOTE: When parameter 1-10 Motor Construction is set to [1] PM non-salient SPM, only selection [0] Digital input is available.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activate a start command via a digital input.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activate a start command via a serial communication port or fieldbus option.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activate a start command via the fieldbus/serial communication port and also via 1 of the digital inputs.</td></tr>
<tr><td>[3]</td><td>Logic OR</td><td>Activate a start command via the fieldbus/serial communication port or via 1 of the digital inputs.</td></tr>
</table>
</div>

### 8-53 Start Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the start function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the start function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the start function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the start function.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the start function.</td></tr>
</table>
</div>

<span id="page-53"></span>

### 8-54 Reversing Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the reversing function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the reversing function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the reversing function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the reversing function.</td></tr>
<tr><td>[3]</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the reversing function.</td></tr>
</table>
</div>

### 8-55 Set-up Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the setup selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the setup selection.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the setup selection.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the setup selection.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the setup selection.</td></tr>
</table>
</div>

### 8-56 Preset Reference Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the preset reference selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the preset reference selection.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the preset reference selection.</td></tr>
</table>
</div>

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the preset reference selection.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the preset reference selection.</td></tr>
</table>
</div>
