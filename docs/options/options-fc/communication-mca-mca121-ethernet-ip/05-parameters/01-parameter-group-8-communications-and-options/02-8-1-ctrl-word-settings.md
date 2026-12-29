# 5.1.2 8-1* Ctrl. Word Settings

## 8-10 Control Word Profile

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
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
</table>
</div>

<span id="page-47"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>FC motion profile</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X.<br>Assigns motion-specific functions to various control and status word bits. This option is available when [9] Positioning or [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[5]</td><td>ODVA</td><td>NOTE: This option is only available with VLT® DeviceNet MCA 104 and VLT® EtherNet/IP MCA 121.</td></tr>
<tr><td>[7]</td><td>CANopen DSP 402</td><td></td></tr>
<tr><td>[8]</td><td>MCO</td><td>NOTE: This option is only available in FC 302 with VLT® Motion Controller Option MCO 302.</td></tr>
<tr><td>[22]</td><td>PROFIdrive v4_2 profile</td><td></td></tr>
<tr><td>[23]</td><td>Advanced MCO STW</td><td>NOTE: This option is only available in FC 302 with VLT® Motion Controller Option MCO 302.</td></tr>
<tr><td>[24]</td><td>VIK-NAMUR</td><td>NOTE: This option is only available in FC 202 and FC 302.</td></tr>
</table>
</div>

## 8-11 Initial Comm. for CTW TO

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Required</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available for VLT® AQUA Drive FC 202 and VLT® AutomationDrive FC 301/FC 302.

Specify whether initial communication is required for triggering control word timeout or whether no communication is required.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Required</td><td>Initial communication is required for triggering a control word timeout.</td></tr>
<tr><td>[1]</td><td>Without communication</td><td>No initial communication is required for triggering a control word timeout.</td></tr>
</table>
</div>

## 8-13 Configurable Status Word STW

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option, Array [16]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the default value is [1] Profile default._

<span id="page-48"></span>

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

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

![](../../_img/p0048-03.png){width=701px}

<span id="page-49"></span>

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
<tr><td>[66]</td><td>Comparator 6</td><td>See parameter group 13-1* Comparators. If comparator 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
</table>
</div>

![](../../_img/p0049-02.png){width=720px}

<span id="page-50"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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

<span id="page-51"></span>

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
<tr><td>[196]</td><td>Fire mode/Emcy mode is active</td><td>The drive is operating in emergency mode. See parameter group 24-0* Fire Mode/24-0* Emergency Mode.</td></tr>
<tr><td>[197]</td><td>Fire mode/Emcy mode was active</td><td>The drive has been operating in fire mode/emergency mode.</td></tr>
</table>
</div>

![](../../_img/p0051-02.png){width=720px}

<span id="page-52"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[198]|Fire mode/Emcy mode limits|During fire mode/emergency mode operation, 1 of the critical<br>alarms has been activated and suppressed by fire mode/<br>emergency mode. This may lead to reduced drive performance<br>and expected operation lifetime before service is required.|
|[200]|User defined alerts||
|[210]|Pos. set acknowledge|NOTE: This option is only available in FC 302 with IMC software<br>version 48.9X or newer.|
|||Acknowledge activation of the set target position.|
|[231]|In power lim. mot.||
|||NOTE: This option is only available in FC 302.|
|||See parameter group4-8* Power Limit. Use this option in motor<br>mode only.|
|[232]|In power lim. gen.||
|||NOTE: This option is only available in FC 302.|
|||See parameter group4-8* Power Limit. Use this option in<br>generating mode only.|
|[233]|In power limit||
|||NOTE: This option is only available in FC 302.|
|||See parameter group4-8* Power Limit. Use this option in both<br>motor and generating modes.|
|[234]|Fire m./Emcy m. OPR unexpected|Fire mode/emergency mode is not operating as expected, for<br>example, live zero monitoring on an analog input is activated.|
|[254]|Testing fire mode/emcy mode|Fire mode/emergency mode was activated in a special test mode<br>where the drive stops on all alarms.|
|8-14 Configurable Control Word CTW|||
|**Default value:**|[1] Profile default|**Parameter type:**<br>Option, Array [16]|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>The drive ignores the information in this bit.</td></tr>
<tr><td>[1]*</td><td>Profile default</td><td>Dependent on the profile set in parameter 8-10 Control Profile.</td></tr>
<tr><td>[2]</td><td>CTW valid, active low</td><td>If set to 1, the drive ignores the remaining bits of the control word.</td></tr>
<tr><td>[3]</td><td>Safe option reset</td><td>NOTE: This option is only available in FC 302.<br>This function is only available in bits 12–15 of the control word if a safety option is mounted in the drive. The reset is executed on a 0⇒1 transition and resets the safety option as set in parameter 42-24 Restart behavior.</td></tr>
</table>
</div>

<span id="page-53"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>PID error inverse</td><td>NOTE: This option is only available in FC 301/FC 302.<br>Inverts the resulting error from the process PID controller. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[5]</td><td>PID reset I part</td><td>NOTE: This option is only available in FC 301/FC 302.<br>Resets the I-part of the process PID controller. Equivalent<br>to parameter 7-40 Process PID I-part Reset. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[6]</td><td>PID enable</td><td>NOTE: This option is only available in FC 301/FC 302.<br>Enables the extended process PID controller. Equivalent to parameter 7-50 Process PID Extended PID. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[7]</td><td>External interlock</td><td></td></tr>
<tr><td>[10]</td><td>Bit 10 = 0&gt;CTW timeout</td><td></td></tr>
<tr><td>[11]</td><td>Start homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Starts the homing function selected in parameter 17-80 Homing Function. Must remain high until homing is done, otherwise homing is aborted.</td></tr>
<tr><td>[12]</td><td>Activate touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Activates monitoring of the touch sensor input.</td></tr>
<tr><td>[13]</td><td>Sync. to pos mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Select positioning in synchronization mode.</td></tr>
<tr><td>[14]</td><td>Ramp 2</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Select between ramp 1 (parameter group 3-4* Ramp 1) and ramp 2 (parameter group 3-5* Ramp 2).</td></tr>
<tr><td>[15]</td><td>Relay 1</td><td>Control relay 1.</td></tr>
<tr><td>[16]</td><td>Relay 2</td><td>Control relay 2.</td></tr>
</table>
</div>

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[27]</td><td>Touch sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.<br>NOTE: Accuracy of the home position depends on the delay in transferring the signals.<br>The touch sensor is connected via fieldbus master.</td></tr>
</table>
</div>

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[28]</td><td>Position vir. master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Activates position-controlled virtual master when [9] Positioning or [10] Synchronization is selected in parameter 1-00 Configuration Mode. When the option is selected, the following occurs:<br>• Target position is set by Fieldbus Pos Ref or preset target is as defined in parameter 3-20 Preset Target.<br>• Speed is set relative to parameter 3-27 Virtual Master Max Ref by the source selected in parameter 3-15 Reference Resource 1 or fieldbus REF1.<br>• Acceleration and deceleration are set as defined in parameter group 3-6* Ramp 3.</td></tr>
<tr><td>[29]</td><td>Set master home</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Sets the actual master position as defined in parameter 17-88 Master Home Position.</td></tr>
<tr><td>[30]</td><td>Set vir. mas. pos. to actual</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.<br>Bit for setting the virtual master position = the actual follower position. This is needed for setting the correct starting position for position-controlled virtual master ensuring that the virtual master ensuring that the virtual master position is aligned with the physical position of the follower.</td></tr>
<tr><td>[31]</td><td>Activate CAM table</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.<br>Signal for activating a new CAM table while running with bumpless transfer.</td></tr>
<tr><td>[32]</td><td>Halt</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[33]</td><td>Bit 10 = 0 &gt; CTW TO always</td><td></td></tr>
<tr><td>[34]</td><td>Activate CAM cycles</td><td>NOTE: This option is only available with IMC software version 48.96 or newer.<br>Activates the number of CAM cycles set in parameter 17-97 Number of CAM Cycles.</td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td>NOTE: This option is only available in FC 102 and FC 302.</td></tr>
<tr><td>[78]</td><td>Reset preventive maintenance word</td><td></td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td>NOTE: This option is only available in FC 202.</td></tr>
</table>
</div>

<span id="page-56"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[234]</td><td>Light load+evacuation</td><td>NOTE: This option is only available in FC 302.<br>Use this option to ensure that the drive runs in the direction which requires least energy (UPS capacity), during an emergency and to operate the drive at reduced DC-voltage for evacuating people in case of power failure.</td></tr>
<tr><td>[235]</td><td>Setup bit 0</td><td></td></tr>
<tr><td>[236]</td><td>Setup bit 1</td><td></td></tr>
</table>
</div>

8-17 Configurable Alarm and Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [16]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-57"></span>

NOTE: This parameter is only valid for VLT® AQUA Drive FC 202 and VLT® AuotmationDrive FC 301/FC 302.

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>10 Volts low warning</td><td></td></tr>
<tr><td>[2]</td><td>Live zero warning</td><td></td></tr>
<tr><td>[3]</td><td>No motor warning</td><td></td></tr>
<tr><td>[4]</td><td>Mains phase loss warning</td><td></td></tr>
<tr><td>[5]</td><td>DC link voltage high warning</td><td></td></tr>
<tr><td>[6]</td><td>DC link voltage low warning</td><td></td></tr>
<tr><td>[7]</td><td>DC overvoltage warning</td><td></td></tr>
<tr><td>[8]</td><td>DC undervoltage warning</td><td></td></tr>
<tr><td>[9]</td><td>Inverter overloaded warning</td><td></td></tr>
<tr><td>[10]</td><td>Motor ETR overtemp warning</td><td></td></tr>
<tr><td>[11]</td><td>Motor thermistor overtemp warning</td><td></td></tr>
<tr><td>[12]</td><td>Torque limit warning</td><td></td></tr>
<tr><td>[13]</td><td>Over current warning</td><td></td></tr>
<tr><td>[14]</td><td>Earth fault warning</td><td></td></tr>
<tr><td>[17]</td><td>Controlword timeout warning</td><td></td></tr>
<tr><td>[19]</td><td>Discharge temp high warning</td><td></td></tr>
<tr><td>[22]</td><td>Hoist mech brake warning</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
<tr><td>[23]</td><td>Internal fans warning</td><td></td></tr>
<tr><td>[24]</td><td>External fans warning</td><td></td></tr>
<tr><td>[25]</td><td>Brake resistor short circuit warning</td><td></td></tr>
<tr><td>[26]</td><td>Brake powerlimit warning</td><td></td></tr>
<tr><td>[27]</td><td>Brake chopper short circuit warning</td><td></td></tr>
<tr><td>[28]</td><td>Brake check warning</td><td></td></tr>
<tr><td>[29]</td><td>Heatsink temperature warning</td><td></td></tr>
<tr><td>[30]</td><td>Motor phase U warning</td><td></td></tr>
<tr><td>[31]</td><td>Motor phase V warning</td><td></td></tr>
<tr><td>[32]</td><td>Motor phase W warning</td><td></td></tr>
<tr><td>[34]</td><td>Fieldbus communication warning</td><td></td></tr>
<tr><td>[36]</td><td>Mains failure warning</td><td></td></tr>
<tr><td>[40]</td><td>T27 overload warning</td><td></td></tr>
</table>
</div>

![](../../_img/p0057-04.png){width=720px}

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[41]</td><td>T29 overload warning</td><td></td></tr>
<tr><td>[45]</td><td>Earth fault 2 warning</td><td></td></tr>
<tr><td>[47]</td><td>24V supply low warning</td><td></td></tr>
<tr><td>[58]</td><td>AMA internal fault warning</td><td></td></tr>
<tr><td>[59]</td><td>Current limit warning</td><td></td></tr>
<tr><td>[60]</td><td>External interlock warning</td><td></td></tr>
<tr><td>[61]</td><td>Feedback error warning</td><td></td></tr>
<tr><td>[62]</td><td>Frequency max warning</td><td></td></tr>
<tr><td>[64]</td><td>Voltage limit warning</td><td></td></tr>
<tr><td>[65]</td><td>Controlboard overtemp warning</td><td></td></tr>
<tr><td>[66]</td><td>Heatsink temp low warning</td><td></td></tr>
<tr><td>[68]</td><td>Safe stop warning</td><td></td></tr>
<tr><td>[73]</td><td>Safe stop autorestart warning</td><td></td></tr>
<tr><td>[76]</td><td>Power unit setup warning</td><td></td></tr>
<tr><td>[77]</td><td>Reduced powermode warning</td><td></td></tr>
<tr><td>[78]</td><td>Tracking error warning</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
<tr><td>[89]</td><td>Mech brake sliding warning</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
<tr><td>[163]</td><td>ATEX ETR cur limit warning</td><td></td></tr>
<tr><td>[165]</td><td>ATEX ETR freq limit warning</td><td></td></tr>
<tr><td>[10002]</td><td>Live zero error alarm</td><td></td></tr>
<tr><td>[10003]</td><td>No motor alarm</td><td></td></tr>
<tr><td>[10004]</td><td>Mains phase loss alarm</td><td></td></tr>
<tr><td>[10007]</td><td>DC overvoltage alarm</td><td></td></tr>
<tr><td>[10008]</td><td>DC undervoltage alarm</td><td></td></tr>
<tr><td>[10009]</td><td>Inverter overload alarm</td><td></td></tr>
<tr><td>[10010]</td><td>ETR overtemperature alarm</td><td></td></tr>
<tr><td>[10011]</td><td>Thermistor overtemp alarm</td><td></td></tr>
<tr><td>[10012]</td><td>Torque limit alarm</td><td></td></tr>
<tr><td>[10013]</td><td>Overcurrent alarm</td><td></td></tr>
<tr><td>[10014]</td><td>Earth fault alarm</td><td></td></tr>
<tr><td>[10016]</td><td>Short circuit alarm</td><td></td></tr>
<tr><td>[10017]</td><td>CTW timeout alarm</td><td></td></tr>
</table>
</div>

<span id="page-59"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[100222]</td><td>Hoist brake alarm</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
<tr><td>[10026]</td><td>Brake powerlimit alarm</td><td></td></tr>
<tr><td>[10027]</td><td>Brakechopper shortcircuit alarm</td><td></td></tr>
<tr><td>[10028]</td><td>Brake check alarm</td><td></td></tr>
<tr><td>[10029]</td><td>Heatsink temp alarm</td><td></td></tr>
<tr><td>[10030]</td><td>Phase U missing alarm</td><td></td></tr>
<tr><td>[10031]</td><td>Phase V missing alarm</td><td></td></tr>
<tr><td>[10032]</td><td>Phase W missing alarm</td><td></td></tr>
<tr><td>[10033]</td><td>Inrush fault alarm</td><td></td></tr>
<tr><td>[10034]</td><td>Fieldbus com faul alarm</td><td></td></tr>
<tr><td>[10035]</td><td>Option fault alarm</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
<tr><td>[10036]</td><td>Mains failure alarm</td><td></td></tr>
<tr><td>[10037]</td><td>Phase imbalance alarm</td><td></td></tr>
<tr><td>[10038]</td><td>Internal fault</td><td></td></tr>
<tr><td>[10039]</td><td>Heatsink sensor alarm</td><td></td></tr>
<tr><td>[10045]</td><td>Earth fault 2 alarm</td><td></td></tr>
<tr><td>[10046]</td><td>Powercard supply alarm</td><td></td></tr>
<tr><td>[10047]</td><td>24V supply low alarm</td><td></td></tr>
<tr><td>[10048]</td><td>1.8V supply low alarm</td><td></td></tr>
<tr><td>[10049]</td><td>Speed limit alarm</td><td></td></tr>
<tr><td>[10060]</td><td>Ext interlock alarm</td><td></td></tr>
<tr><td>[10061]</td><td>Feedback error alarm</td><td></td></tr>
<tr><td>[10063]</td><td>Mech brake low alarm</td><td></td></tr>
<tr><td>[10065]</td><td>Controlboard overtemp alarm</td><td></td></tr>
<tr><td>[10067]</td><td>Option config changed alarm</td><td></td></tr>
<tr><td>[10068]</td><td>Safe stop alarm</td><td></td></tr>
<tr><td>[10069]</td><td>Power card temp alarm</td><td></td></tr>
<tr><td>[10073]</td><td>Safestop auto restart alarm</td><td></td></tr>
<tr><td>[10074]</td><td>PTC thermistor alarm</td><td></td></tr>
<tr><td>[10075]</td><td>Illegal profile alarm</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
<tr><td>[10078]</td><td>Tracking error alarm</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
</table>
</div>

![](../../_img/p0059-02.png){width=720px}

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10079]</td><td>Illegal PS config alarm</td><td></td></tr>
<tr><td>[10081]</td><td>CSIV corrupt alarm</td><td></td></tr>
<tr><td>[10082]</td><td>CSIV param error alarm</td><td></td></tr>
<tr><td>[10084]</td><td>No safety option alarm</td><td></td></tr>
<tr><td>[10090]</td><td>Feedback monitor alarm</td><td></td></tr>
<tr><td>[10091]</td><td>AI54 settings alarm</td><td></td></tr>
<tr><td>[10164]</td><td>ATEX ETR current lim alarm</td><td></td></tr>
<tr><td>[10166]</td><td>ATEX ETR freq limit alarm</td><td></td></tr>
<tr><td>[10201]</td><td>Misc. alarm</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 301/FC 302.</td></tr>
</table>
</div>

## 8-18 Add Fieldbus ref. to Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Yes</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>Yes</td></tr>
</table>
</div>

This parameter specifies whether to use the fieldbus reference in reference calculations.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No</td><td>The fieldbus reference is ignored, and only the fieldbus control word is used for reference calculations.</td></tr>
<tr><td>[1]*</td><td>Yes</td><td>The fieldbus reference is used for reference calculations.</td></tr>
</table>
</div>

## 8-19 Product Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select 0 to read out the actual fieldbus product code according to the mounted fieldbus option. Select 1 to read out the actual vendor ID.
