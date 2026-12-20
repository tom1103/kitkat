# 5.2 Parameter Group 8- Communication and Options

## 5.2.1 8-0* General Settings

### 8-01 Control Site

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

### 8-02 Control Word Source

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0037-15.png){width=720px}

<span id="page-38"></span>

#### Data type: Uint8 Change during operation: True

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
|[35]|Option A fast|NOTE:This option is only available in FC 302.|
|||Same as option[3] Option A. The reference is transferred faster<br>and without jitter, which ensures more stability and dynamic<br>control. Moreover, all other references are ignored, which means<br>that the drive is controlled by the A-option reference only.|
|[37]|Option C0 fast||
|||NOTE:This option is only available in FC 302.|
|||Same as option[5] Option C0. The reference is transferred faster<br>and without jitter, which ensures more stability and dynamic<br>control. Moreover, all other references are ignored, which means<br>that the drive is controlled by the C-option reference only.|

### 8-03 Control Word Timeout Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.1 - 18000 s<sup>(1)(1)</sup>|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-1|
|**Data type:**|Uint32|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102, the range is 0.5–18000 s. For VLT® AQUA Drive FC 202 the range is 1–18000 s._

Enter the maximum time expected to pass between the reception of 2 consecutive telegrams. If this time is exceeded, it indicates that the serial communication has stopped. The function selected in parameter 8-04 Control Word Timeout Function is then carried out. A valid control word triggers the timeout counter.

### 8-04 Control Word Timeout Function

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Resumes control via fieldbus (fieldbus or standard), using the<br>most recent control word.|
|[1]|Freeze output|Freezes output frequency until communication resumes.|
|[2]|Stop|Stops with auto restart when communication resumes.|
|[3]|Jogging|Runs the motor at jog frequency until communication resumes.|
|[4]|Max. speed|Runs the motor at maximum frequency until communication<br>resumes.|
|[5]|Stop and trip|Stops the motor, then resets the drive to restart:<br>l<br>Via the fieldbus.<br>l<br>Via [_Reset_].|
|||l<br>Via a digital input.|
|[6]|Qstop and trip|Stops the motor with the quick stop ramp (parameter3-81 Quick<br>Stop Ramp Time). Perform a reset to restart the drive.|
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[7]|Select setup 1|Changes the setup after a control word timeout. If communication<br>resumes after a timeout, parameter8-05 End-of-Timeout Function<br>either resumes the setup used before the timeout, or retains the<br>setup endorsed by the timeout function.|
|[8]|Select setup 2|See[7] Select set-up 1.|
|[9]|Select setup 3|See[7] Select set-up 1.|
|[10]|Select setup 4|See[7] Select set-up 1.|
|[20]|N2 override release||
|||NOTE:This option is only available in FC 102 and FC 202.|
|[26]|Trip|Only available in FC 302 with VLT® Motion Controller Option MCO<br>302.|

<span id="page-40"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[27]|Forced stop and trip|NOTE:This option is only available in FC 102 and FC 202.|
|[30]|Warning only|NOTE:This option is only available in FC 102 and FC 202.|

### 8-05 End-of-Timeout Function

|**Default value:**|[1] Resume set-up|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action after receiving a valid control word following a timeout. This parameter is active only when parameter 8-04 Control Word Timeout Function is set to:

- [7] Setup 1

- [8] Setup 2

- [9] Setup 3

- [10] Setup 4

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Hold set-up|Retains the setup selected in parameter8-04 Control Word<br>Timeout Functionand shows a warning until parameter8-06 Reset<br>Control Word Timeouttoggles. Then the drive resumes its original|
|||setup.|
|[1]*|Resume setup|Resumes the setup that was active before the timeout.|

### 8-06 Reset Control Word Timeout

|**Default value:**|[0] Do not reset|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is active only when [0] Hold set-up has been selected in parameter 8-05 End-of-Timeout Function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Do not reset|Retains the setup specified in parameter8-04 Control Word<br>Timeout Function, following a control word timeout.|
|[1]|Do reset|Restores the drive to the original setup following a control word<br>timeout. The drive resets and then immediately reverts to the[0]<br>Do not resetsetting.|

## 5.2.2 8-1* Control Profile

### 8-10 Control Word Profile

|**Default value:**<br>–<sup>(1)(1)</sup>|**Parameter type:**<br>Option|
|---|---|

<span id="page-41"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the default value is [0] FC profile._

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For guidelines in selection of [0] FC profile and [1] PROFIdrive profile, refer to the productspecific design guide. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|FC profile||
|[1]|PROFIdrive profile||
|[3]|FC motion profile|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X.|
|||Assigns motion-specific functions to various control and status<br>word bits. This option is available when[9] Positioningor[10]<br>Synchronizationis selected in parameter1-00 Configuration<br>Mode.|
|[5]|ODVA|Available only with VLT® DeviceNet MCA 104 and VLT® EtherNet/IP<br>MCA 121.|
|[7]|CANopen DSP 402||
|[8]|MCO||
|||NOTE:Only available in FC 302 with VLT® Motion Controller Option<br>MCO 302.|
|[22]|PROFIdrive v4_2 profile||
|[23]|Advanced MCO STW|NOTE:Only available in FC 302 with VLT® Motion Controller Option<br>MCO 302.|
|[24]|VIK-NAMUR||
|||NOTE:Only available in FC 202 and FC 302.|

### 8-13 Configurable Status Word STW

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option, Array [16]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202, the default value is [1] Profile default._

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

<span id="page-42"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function|The input is always low.|
|[1]|Profile default|Dependent on the profile set in parameter8-10 Control Profile.|
|[2]|Alarm 68 Only|The input goes high whenever_Alarm 68 Safe Stop Activated_is<br>active and goes low whenever_Alarm 68 Safe Stop Activated_is not<br>active.|
|[3]|Trip excl Alarm 68||
|[4]|Position error||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||The position is outside its limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[5]|Position limit||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Positionfor the time set in parameter4-72 Position Error Timeout.|
|[6]|Touch on target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Target position is reached in touch probe position mode.|
|[7]|Th titd||
||ouc acvae|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|
|[8]|Touch sensor found||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|||The touch sensor has been detected.|
|[9]|Vir master on ref||
||.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|||The virtual master is running on the set reference.|
|[10]|T18DI status|The bit indicates the status of terminal 18. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[11]|T19DI status|The bit indicates the status of terminal 19. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[12]|T27DI status|The bit indicates the status of terminal 27. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[13]|T29DI status|The bit indicates the status of terminal 29. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[14]|T32DI status|The bit indicates the status of terminal 32. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|

<span id="page-43"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[15]|T33DI status|The bit indicates the status of terminal 33. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[16]|T37DI status|The input goes high whenever T37 has 0 V and goes low<br>whenever T37 has 24 V.|
|[17]|X30/2 DI status||
|[18]|X30/3 DI status||
|[19]|X30/4 DI status||
|[20]|CTW timeout toggle inverse|NOTE:This option is only available in FC 202 and FC 302.|
|[21]|Thermal warning|The thermal warning turns on when the temperature exceeds the<br>limit in the motor, drive, brake resistor, or thermistor.|
|[22]|Execution distance extended||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.9X or newer.|
|||Indicates that the offset execution distance (set in parameter<br>17-95 Offset Execution Distance) has been extended due to<br>speed/ramp limitation.|
|[29]|Protection mode||
|||NOTE:This option is only available in FC 302.|
|[30]|Brake fault (IGBT)|Output logic is 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake<br>modules. Use the output/relay to cut out the main voltage from<br>the drive.|
|[40]|Out of ref range||
|[49]|Derate active||
|||NOTE:This option is only available in FC 102 and FC 301/FC 302.|
|[54]|Running||
|[59]|On reference||
|[60]|Comparator 0|See parameter group13-1* Comparators. If comparator 0 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[61]|Comparator 1|See parameter group13-1* Comparators. If comparator 1 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[62]|Comparator 2|See parameter group13-1* Comparators. If comparator 2 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[63]|Comparator 3|See parameter group13-1* Comparators. If comparator 3 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[64]|Comparator 4|See parameter group13-1* Comparators. If comparator 4 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[65]|Comparator 5|See parameter group13-1* Comparators. If comparator 5 is<br>evaluated as true, the output goes high. Otherwise, it is low.|

<span id="page-44"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[66]|Comparator 6|See parameter group13-1* Comparators. If comparator 6 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[67]|Comparator 7|See parameter group13-1* Comparators. If comparator 7 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[68]|Comparator 8|See parameter group13-1* Comparators. If comparator 8 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[69]|Comparator 9|See parameter group13-1* Comparators. If comparator 9 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[70]|Logic rule 0|See parameter group13-4* Logic Rules. If logic rule 0 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[71]|Logic rule 1|See parameter group13-4* Logic Rules. If logic rule 1 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[72]|Logic rule 2|See parameter group13-4* Logic Rules. If logic rule 2 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[73]|Logic rule 3|See parameter group13-4* Logic Rules. If logic rule 3 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[74]|Logic rule 4|See parameter group13-4* Logic Rules. If logic rule 4 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[75]|Logic rule 5|See parameter group13-4* Logic Rules. If logic rule 5 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[76]|Logic rule 6|See parameter group13-4* Logic Rules. If logic rule 6 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[77]|Logic rule 7|See parameter group13-4* Logic Rules. If logic rule 7 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[78]|Logic rule 8|See parameter group13-4* Logic Rules. If logic rule 8 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[79]|Logic rule 9|See parameter group13-4* Logic Rules. If logic rule 9 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[80]|SL digital out A|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[38] Set digital out A highis<br>executed. The output goes low whenever the smart logic action<br>[32] Set digital out A lowis executed.|
|[81]|SL digital out B|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[39] Set digital out B highis<br>executed. The output goes low whenever the smart logic action<br>[33] Set digital out B lowis executed.|
|[82]|SL digital out C|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[40] Set digital out C highis<br>executed. The output goes low whenever the smart logic action<br>[34] Set digital out C lowis executed.|
|[83]|SL digital out D|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[41] Set digital out D highis<br>executed. The output goes low whenever the smart logic action<br>[35] Set digital out D lowis executed.|

![](../_img/p0044-02.png){width=701px}

<span id="page-45"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[84]|SL digital out E|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[42] Set digital out E highis<br>executed. The output goes low whenever the smart logic action<br>[36] Set digital out E lowis executed.|
|[85]|SL digital out F|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[43] Set digital out F highis<br>executed. The output goes low whenever the smart logic action<br>[37] Set digital out F lowis executed.|
|[86]|ATEX ETR cur. alarm||
|[87]|ATEX ETR freq. alarm||
|[88]|ATEX ETR cur. warning||
|[89]|ATEX ETR freq. warning||
|[90]|Safe function active||
|||NOTE:This option is only available in FC 302.|
|[91]|Safe opt. reset. req.|NOTE:This option is only available in FC 302.|
|[92]|IGBT-cooling||
|||NOTE:This option is only available in FC 301/FC 302.|
|[96]|Reverse after ramp|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|||Indicates if the direction of rotation should be reversed. Depends<br>on whether the speed reference is positive or negative after the<br>ramp specified in parameter16-48 Speed Ref. After Ramp [RPM].|
|[121]|Cavitation||
|[122]|Cavitation S2||
|[123]|Cavitation thld at max/min||
|[181]|Prev. maintenance||
|[190]|No-flow||
|||NOTE:This option in only available in FC 102 and FC 202.|
|[191]|Dry pump||
|||NOTE:This option in only available in FC 102 and FC 202.|
|[192]|End of curve||
|||NOTE:This option in only available in FC 102 and FC 202.|
|[193]|Sleep mode||
|||NOTE:This option in only available in FC 102 and FC 202.|
|[194]|Broken belt||
|||NOTE:This option in only available in FC 102 and FC 202.|

<span id="page-46"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[196]|Fire mode/Emcy mode is active|The drive is operating in emergency mode. See parameter group<br>24-0* Fire Mode/24-0* Emergency Mode.|
|[197]|Fire mode/Emcy mode was active|The drive has been operating in fire mode/emergency mode.|
|[198]|Fire mode/Emcy mode limits|During fire mode/emergency mode operation, 1 of the critical<br>alarms has been activated and suppressed by fire mode/<br>emergency mode. This may lead to reduced drive performance<br>and expected operation lifetime before service is required.|
|[200]|User defined alerts||
|[210]|Pos. set acknowledge||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.9X or newer.|
|||Acknowledge activation of the set target position.|
|[231]|In power lim. mot.|NOTE:This option is only available in FC 302.|
|||See parameter group4-8* Power Limit. Use this option in motor<br>mode only.|
|[232]|In power lim. gen.||
|||NOTE:This option is only available in FC 302.|
|||See parameter group4-8* Power Limit. Use this option in<br>generating mode only.|
|[233]|In power limit|NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in both<br>motor and generating modes.|
|[234]|Fire m./Emcy m. OPR unexpected|Fire mode/emergency mode is not operating as expected, for<br>example, live zero monitoring on an analog input is activated.|
|[254]|Testing fire mode/emcy mode|Fire mode/emergency mode was activated in a special test mode<br>where the drive stops on all alarms.|

### 8-14 Configurable Control Word CTW

|**Default value:**|[1] Profile default|**Parameter type:**|Option, Array [16]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None|The drive ignores the information in this bit.|
|[1]*|Profile default|Dependent on the profile set in parameter8-10 Control Profile.|
|[2]|CTW valid, active low|If set to 1, the drive ignores the remaining bits of the control word.|

<span id="page-47"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3]|Safe option reset||
|||NOTE:This option is only available in FC 302.<br>This function is only available in bits 12–15 of the control word if<br>a safety option is mounted in the drive. The reset is executed on<br>a 0⇒1 transition and resets the safety option as set in parameter<br>42-24 Restart behavior.|
|[4]|PID error inverse||
|||NOTE:This option is only available in FC 301/FC 302.<br>Inverts the resulting error from the process PID controller.<br>Available only if parameter1-00 Configuration Modeis set to[6]<br>Surface Winder,[7] Extended PID Speed OL, or[8] Extended PID<br>Speed CL.|
|[5]|PID reset I part|NOTE:This option is only available in FC 301/FC 302.|
|||Resets the I-part of the process PID controller. Equivalent<br>to parameter7-40 Process PID I-part Reset. Available only if<br>parameter 1-00 Configuration Modeis set to[6] Surface Winder,<br>[7] Extended PID Speed OL, or[8] Extended PID Speed CL.|
|[6]|PID enable||
|||NOTE:This option is only available in FC 301/FC 302.<br>Enables the extended process PID controller. Equivalent to<br>parameter7-50 Process PID Extended PID. Available only if<br>parameter1-00 Configuration Modeis set to[6] Surface Winder,<br>[7] Extended PID Speed OL, or[8] Extended PID Speed CL.|
|[7]|External interlock||
|[10]|Bit 10 = 0>CTW timeout||
|[11]|Start homing|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Starts the homing function selected in parameter17-80 Homing<br>Function. Must remain high until homing is done, otherwise<br>homing is aborted.|
|[12]|Activate touch||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Activates monitoring of the touch sensor input.|
|[13]|Sync. to pos mode||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Select positioning in synchronization mode.|
|[14]|Ramp 2||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Select between ramp 1 (parameter group3-4* Ramp 1) and ramp<br>2 (parameter group3-5* Ramp 2).|

![](../_img/p0047-02.png){width=720px}

<span id="page-48"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[15]|Relay 1|Control relay 1.|
|[16]|Relay 2|Control relay 2.|
|[17]|Speed mode||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Select the speed mode when[9] Positioningor[10]<br>Synchronizationis selected in parameter1-00 Configuration<br>Mode. Speed reference is set by reference resource 1 or fieldbus<br>REF1 relative to parameter3-03 Maximum Reference.|
|[18]|Enable vir. master||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Enable the signal for the virtual master function. The option is<br>applicable when[10] Synchronizationis selected in parameter<br>1-00 Configuration Mode.|
|[19]|Enable mast. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Activates the master offset selected in parameter3-26 Master<br>Offsetwhen parameter17-93 Master Offset Selectionhas a<br>selection from[1] Absoluteto[5] Relative Touch Sensor.|
|[20]|Control word toggle command|Changes the sign of the set target position. For example, if the set<br>target is 1000, the activation of this option changes the value to<br>-1000.|
|[21]|Target inverse||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|||Changes the sign of the set target position. For example, if the set<br>target is 1000, the activation of this option changes the value to<br>-1000.|
|[22]|Digital out 27||
|[23]|Digital out 29||
|[24]|Digital out X30/6||
|[25]|Digital out X30/7||
|[26]|Home sensor||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|||NOTE:Accuracy of the home position depends on the delay in<br>transferring the signals.<br>The home sensor is connected via fieldbus master.|

<span id="page-49"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[27]|Touch sensor||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|||NOTE:Accuracy of the home position depends on the delay in<br>transferring the signals.|
|||The touch sensor is connected via fieldbus master.|
|[28]|Position vir. master||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.<br>Activates position-controlled virtual master when[9] Positioning<br>or[10] Synchronizationis selected in parameter1-00<br>Configuration Mode. When the option is selected, the following<br>occurs:|
|||l<br>Target position is set by Fieldbus Pos Ref or preset target is as<br>defined in parameter3-20 Preset Target.<br>l<br>Speed is set relative to parameter3-27 Virtual Master Max Ref<br>by the source selected in parameter3-15 Reference Resource 1<br>or fieldbus REF1.<br>l<br>Acceleration and deceleration are set as defined in parameter<br>group3-6* Ramp 3.|
|[29]|Set master home||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|||Sets the actual master position as defined in parameter17-88<br>Master Home Position.|
|[30]|Set vir mas pos to actual||
||. . .|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|||Bit for setting the virtual master position = the actual follower<br>position. This is needed for setting the correct starting position<br>for position-controlled virtual master ensuring that the virtual<br>master ensuring that the virtual master position is aligned with<br>the physical position of the follower.|
|[31]|Activate CAM table||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|||Signal for activating a new CAM table while running with<br>bumpless transfer.|
|[32]|Halt||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[33]|Bit 10 = 0 > CTW TO always||

<span id="page-50"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[34]|Activate CAM cycles||
|||NOTE:This option is only available with IMC software version<br>48.96 or newer.<br>Activates the number of CAM cycles set in parameter17-97<br>Number of CAM Cycles.|
|[66]|Sleep mode||
|||NOTE:This option is only available in FC 102 and FC 302.|
|[78]|Reset preventive maintenance word||
|[85]|Latched pump derag|NOTE:This option is only available in FC 202.|
|[86]|Flow confirmation||
|||NOTE:This option is only available in FC 202.|
|[94]|Light load detection||
|||NOTE:This option is only available in FC 302.|
|||Use this option to ensure drive runs in the direction which<br>requires least energy (UPS capacity), during an emergency.|
|[95]|Evacuation mode||
|||NOTE:This option is only available in FC 302.<br>Use this function to operate the drive at reduced DC voltage for<br>evacuating people in case of power failure.|
|[189]|Fire mode/emergency mode||
|[190]|Fire mode/emcy mode ref bit 0|Enables a choice between 1 of the 8 preset references.|
|[191]|Fire mode/emcy mode ref bit 1|Enables a choice between 1 of the 8 preset references.|
|[192]|Fire mode/emcy mode ref bit 2|Enables a choice between 1 of the 8 preset references.|
|[195]|Test fire mode/emcy mode|Fire mode/emergency mode is activated in a special test mode<br>where the drive stops on all alarms.|
|[231]|Power limit mot.|NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in the<br>motor mode only.|
|[232]|Power limit gen.||
|||NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in the<br>generating mode only.|
|[233]|Power limit both||
|||NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in both the<br>motor and the generating modes.|

<span id="page-51"></span>

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[234]|Light load+evacuation|Use this option to ensure that the drive runs in the direction which<br>requires least energy (UPS capacity), during an emergency and to<br>operate the drive at reduced DC-voltage for evacuating people in<br>case of power failure.|NOTE: This option is only available in FC 302.||
|[235]|Setup bit 0||||
|[236]|Setup bit 1||||

### 8-19 Product Code

|**Default value:**|Size related|**Parameter type:**||Array [2]|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**||0|
|**Data type:**|Uint32|**Change during operation:**||True|

Select 0 to read out the actual fieldbus product code according to the mounted fieldbus option. Select 1 to read out the actual vendor ID.

## 5.2.3 8-5* Digital/Bus

### 8-50 Coasting Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the coasting function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the coasting function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the coasting<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the coasting function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the coasting function.|

### 8-51 Quick Stop Select

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102 and VLT® AutomationDrive FC 301/FC 302, the default value is [3] Logic OR._

Select the control of the quick stop function via the terminals and/or via the bus.

<span id="page-52"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input||
|[1]|Bus||
|[2]|Logic AND||
|[3]|Logic OR||
|[4]|Disabled|NOTE:This option is only available in FC 202.|
|||The quick stop function is disabled.|

### 8-52 DC Brake Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select control of the DC brake via the terminals (digital input) and/or via the fieldbus.

NOTE: When parameter 1-10 Motor Construction is set to [1] PM non-salient SPM, only selection [0] Digital input is available.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|Activate a start command via a digital input.|
|[1]|Bus|Activate a start command via a serial communication port or|
|||fieldbus option.|
|[2]|Logic AND|Activate a start command via the fieldbus/serial communication|
|||port and also via 1 of the digital inputs.|
|[3]|Logic OR|Activate a start command via the fieldbus/serial communication|
|||port or via 1 of the digital inputs.|

### 8-53 Start Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the start function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the start function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the start<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the start function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the start function.|

<span id="page-53"></span>

### 8-54 Reversing Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the reversing function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the reversing function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the reversing<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the reversing function.|
|[3]|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the reversing function.|

### 8-55 Set-up Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the setup selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the setup selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the setup<br>selection.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the setup selection.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the setup selection.|

### 8-56 Preset Reference Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the preset reference selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the preset reference selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the preset<br>reference selection.|

<span id="page-54"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the preset reference selection.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers|
|||the preset reference selection.|
