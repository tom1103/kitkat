# 6.10.2 8-1* Ctrl. Word Settings

## 8-10 Control Word Profile

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For guidelines in selection of [0] FC profile and [1] PROFIdrive profile, refer to the productspecific design guide. For more guidelines in the selection of [1] PROFIdrive profile, refer to the Installation Guide for the installed fieldbus.

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[0]|FC profile||||
|[1]|PROFIdrive profile||||
|[3]|FC motion profile|Assigns motion-specific functions to various control and status<br>word bits. This option is available when [9] Positioning or [10]<br>Synchronization is selected in parameter 1-00 Configuration<br>Mode .|NOTE: This option is only available with software version 48.0X.||
|[5]|ODVA||||
|[7]|CANopen DSP 402||||
|[8]|MCO||||
|[22]|PROFIdrive v4_2 profile||||
|[24]|VIK-NAMUR||||

## 8-13 Configurable Status Word STW

|**Default value:**|–|**Parameter type:**||Option, Array [16]|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**||–|
|**Data type:**|Uint8|**Change during operation:**||True|

![](../../_img/p0315-08.png){width=720px}

<span id="page-316"></span>

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function|The input is always low.|
|[1]|Profile default|Dependent on the profile set in parameter8-10 Control Profile.|
|[2]|Alarm 68 Only|The input goes high whenever_Alarm 68 Safe Stop Activated_is<br>active and goes low whenever_Alarm 68 Safe Stop Activated_is not<br>active.|
|[3]|Trip excl Alarm 68||
|[4]|Position error|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>The position is outside its limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[5]|Position limit||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Positionfor the time set in parameter4-72 Position Error Timeout.|
|[6]|Touch on taret||
||g|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Target position is reached in touch probe position mode.|
|[7]|Touch activated||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|
|[8]|Touch sensor found||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|||The touch sensor has been detected.|
|[9]|Vir. master on ref||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|||The virtual master is running on the set reference.|
|[10]|T18DI status|The bit indicates the status of terminal 18. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[11]|T19DI status|The bit indicates the status of terminal 19. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[12]|T27DI status|The bit indicates the status of terminal 27. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[13]|T29DI status|The bit indicates the status of terminal 29. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|

![](../../_img/p0316-03.png){width=701px}

<span id="page-317"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[14]|T32DI status|The bit indicates the status of terminal 32. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[15]|T33DI status|The bit indicates the status of terminal 33. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[16]|T37DI status|The input goes high whenever T37 has 0 V and goes low<br>whenever T37 has 24 V.|
|[17]|X30/2 DI status||
|[18]|X30/3 DI status||
|[19]|X30/4 DI status||
|[20]|CTW timeout toggle inverse||
|[21]|Thermal warning|The thermal warning turns on wen the temperature exceeds the<br>limit in the motor, drive, brake resistor, or thermistor.|
|[22]|Execution distance extended||
|||NOTE:This This option is only available in FC 302 with IMC<br>software version 48.95 or newer.|
|||Indicates that the offset execution distance (set in parameter<br>17-95 Offset Execution Distance) has been extended due to<br>speed/ramp limitation.|
|[29]|Protection mode||
|[30]|Brake fault (IGBT)|Output logic I 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake<br>modules. Use the output/relay to cut out the main voltage from<br>the drive.|
|[40]|Out of ref range||
|[49]|Derate active||
|[54]|Running||
|[59]|On reference||
|[60]|Comparator 0|See parameter group13-1* Comparators. If comparator 0 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[61]|Comparator 1|See parameter group13-1* Comparators. If comparator 1 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[62]|Comparator 2|See parameter group13-1* Comparators. If comparator 2 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[63]|Comparator 3|See parameter group13-1* Comparators. If comparator 3 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[64]|Comparator 4|See parameter group13-1* Comparators. If comparator 4 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[65]|Comparator 5|See parameter group13-1* Comparators. If comparator 5 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[66]|Comparator 6|See parameter group13-1* Comparators. If comparator 6 is<br>evaluated as true, the output goes high. Otherwise, it is low.|

<span id="page-318"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

<span id="page-319"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[84]|SL digital out E|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[42] Set digital out E highis<br>executed. The output goes low whenever the smart logic action<br>[36] Set digital out E lowis executed.|
|[85]|SL digital out F|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[43] Set digital out F highis<br>executed. The output goes low whenever the smart logic action<br>[37] Set digital out F lowis executed.|
|[86]|ATEX ETR cur. alarm||
|[87]|ATEX ETR freq. alarm||
|[88]|ATEX ETR cur. warning||
|[89]|ATEX ETR freq. warning||
|[90]|Safe function active||
|[91]|Safe opt. reset. req.||
|[92]|IGBT-cooling||
|[96]|Reverse after ramp||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|||Indicates if the direction of rotation should be reversed. Depends<br>on whether the speed reference is positive or negative after the|
|||ramp specified in parameter16-48 Speed Ref. After Ramp [RPM].|
|[100]|Sensor 1 S2||
|[101]|Sensor 2 S2||
|[102]|Sensor 3 S2||
|[103]|Sensor 4 S2||
|[104]|Sensor 1||
|[105]|Sensor 2||
|[106]|Sensor 3||
|[107]|Sensor 4||
|[108]|Sensor 1 thld at max/min||
|[109]|Sensor 2 thld at max/min||
|[110]|Sensor 3 thld at max/min||
|[111]|Sensor 4 thld at max/min||
|[112]|Stator fault||
|[113]|Stator fault 2||
|[114]|Stator fault thld||
|[115]|Load envelope||
|[116]|Load envelope 2||
|[117]|Load envelope low||
|[118]|Load envelope 2 low||

<span id="page-320"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[119]|Load envelope thld||
|[120]|Baseline run active||
|[121]|Cavitation||
|[122]|Cavitation S2||
|[123]|Cavitation thld at max/min||
|[181]|Prev. maintenance||
|[196]|Emcy mode is active|The drive is operating in emergency mode. See parameter group<br>24-0* Emergency Mode.|
|[197]|Emcy mode was active|The drive has been operating in emergency mode.|
|[198]|Emcy mode limits|During emergency mode operation, 1 of the critical alarms has<br>been activated and suppressed by emergency mode. This may<br>lead to reduced drive performance and expected operation<br>lifetime before service is required.|
|[200]|User defined alerts||
|[210]|Pos. set acknowledge||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.9X or newer.|
|||Acknowledge activation of the set target position.|
|[231]|In power lim. mot.||
|||NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in motor<br>mode only.|
|[232]|In power lim. gen.||
|||NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in<br>generating mode only.|
|[233]|In power limit||
|||NOTE:This option is only available in FC 302.|
|||See parameter group4-8* Power Limit. Use this option in both<br>motor and generating modes.|
|[234]|Emcy m. OPR unexpected|Emergency mode is not operating as expected, for example, live<br>zero monitoring on an analog input is activated.|
|[254]|Testing emcy mode|Emergency mode was activated in a special test mode where the<br>drive stops on all alarms.|

8-14 Configurable Control Word CTW

|**Default value:**|[1] Profile default|**Parameter type:**|Option, Array [16]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

<span id="page-321"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None|The drive ignores the information in this bit.|
|[1]*|Profile default|Dependent on the profile set in parameter8-10 Control Profile.|
|[2]|CTW valid, active low|If set to 1, the drive ignores the remaining bits of the control word.|
|[3]|Safe option reset|This function is only available in bits 12–15 of the control word if<br>a safety option is mounted in the drive. The reset is executed on<br>a 0⇒1 transition and resets the safety option as set in parameter<br>42-24 Restart behavior.|
|[4]|PID error inverse|Inverts the resulting error from the process PID controller.<br>Available only if parameter1-00 Configuration Modeis set to[6]<br>Surface Winder,[7] Extended PID Speed OL, or[8] Extended PID<br>Speed CL.|
|[5]|PID reset I part|Resets the I-part of the process PID controller. Equivalent<br>to parameter7-40 Process PID I-part Reset. Available only if<br>parameter 1-00 Configuration Modeis set to[6] Surface Winder,<br>[7] Extended PID Speed OL, or[8] Extended PID Speed CL.|
|[6]|PID enable|Enables the extended process PID controller. Equivalent to<br>parameter7-50 Process PID Extended PID. Available only if<br>parameter1-00 Configuration Modeis set to[6] Surface Winder,<br>[7] Extended PID Speed OL, or[8] Extended PID Speed CL.|
|[7]|External interlock||
|[10]|Bit 10 = 0>CTW timeout||
|[11]|Start homing||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Starts the homing function selected in parameter17-80 Homing<br>Function. Must remain high until homing is done, otherwise<br>homing is aborted.|
|[12]|Activate touch||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Activates monitoring of the touch sensor input.|
|[13]|Sync. to pos mode||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Select positioning in synchronization mode.|
|[14]|Ramp 2||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Select between ramp 1 (parameter group3-4* Ramp 1) and ramp<br>2 (parameter group3-5* Ramp 2).|
|[15]|Relay 1|Control relay 1.|
|[16]|Relay 2|Control relay 1.|

<span id="page-322"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[17]|Speed mode||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||Select the speed mode when[9] Positioningor[10]<br>Synchronizationis selected in parameter1-00 Configuration<br>Mode. Speed reference is set by reference resource 1 or fieldbus<br>REF1 relative to parameter3-03 Maximum Reference.|
|[18]|Enable vir. master||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.<br>Enable the signal for the virtual master function. The option is<br>applicable when[10] Synchronizationis selected in parameter<br>1-00 Configuration Mode.|
|[19]|Enable mast. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.<br>Activates the master offset selected in parameter3-26 Master<br>Offsetwhen parameter17-93 Master Offset Selectionhas a<br>selection from[1] Absoluteto[5] Relative Touch Sensor.|
|[20]|Control word toggle command|Changes the sign of the set target position. For example, if the set<br>target is 1000, the activation of this option changes the value to<br>-1000.|
|[21]|Target inverse||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.<br>Changes the sign of the set target position. For example, if the set<br>target is 1000, the activation of this option changes the value to<br>-1000.|
|[22]|Digital out 27||
|[23]|Digital out 29||
|[24]|Digital out X30/6||
|[25]|Digital out X30/7||
|[26]|Home sensor||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|||NOTE:Accuracy of the home position depends on the delay in<br>transferring the signals.<br>The home sensor is connected via fieldbus master.|

<span id="page-323"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[27]|Touch sensor||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|||NOTE:Accuracy of the home position depends on the delay in<br>transferring the signals.|
|||The touch sensor is connected via fieldbus master.|
|[28]|Position vir. master||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.<br>Activates position-controlled virtual master when[9] Positioning<br>or[10] Synchronizationis selected in parameter1-00<br>Configuration Mode. When the option is selected, the following<br>occurs:|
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

<span id="page-324"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[34]|Activate CAM cycles||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|||Activates the number of CAM cycles set in parameter17-97<br>Number of CAM Cycles.|
|[78]|Reset preventive maintenance word||
|[94]|Light load detection|Use this option to ensure drive runs in the direction which<br>requires least energy (UPS capacity), during an emergency.|
|[95]|Evacuation mode|Use this function to operate the drive at reduced DC voltage for<br>evacuating people in case of power failure.|
|[189]|Emergency mode||
|[190]|Emcy mode ref bit 0|Enables a choice between 1 of the 8 preset references.|
|[191]|Emcy mode ref bit 1|Enables a choice between 1 of the 8 preset references.|
|[192]|Emcy mode ref bit 2|Enables a choice between 1 of the 8 preset references.|
|[195]|Test emcy mode|Emergency mode is activated in a special test mode where the<br>drive stops on all alarms.|
|[231]|Power limit mot.||
|||NOTE:This option is only available in FC 302.|
|||See parameter group4-8* Power Limit. Use this option in the<br>motor mode only.|
|[232]|Power limit gen.||
|||NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in the<br>generating mode only.|
|[233]|Power limit both||
|||NOTE:This option is only available in FC 302.<br>See parameter group4-8* Power Limit. Use this option in both the<br>motor and the generating modes.|
|[234]|Light load+evacuation||
|||NOTE:This option is only available in FC 302.<br>Use this option to ensure that the drive runs in the direction which<br>requires least energy (UPS capacity), during an emergency and to<br>operate the drive at reduced DC-voltage for evacuating people in<br>case of power failure.|
|[235]|Setup bit 0||
|[236]|Setup bit 1||

8-17 Configurable Alarm and Warningword

|**Default value:**|–|**Parameter type:**|Option, Array [16]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-325"></span>

The configurable alarm and warning word has 16 bits (0–15). Each of those bits can be configured to any of the following options.

|**Option**|**Name**<br>**Description**|
|---|---|
|[0]|Off|
|[1]|10 Volts low warning|
|[2]|Live zero warning|
|[3]|No motor warning|
|[4]|Mains phase loss warning|
|[5]|DC link voltage high warning|
|[6]|DC link voltage low warning|
|[7]|DC overvoltage warning|
|[8]|DC undervoltage warning|
|[9]|Inverter overloaded warning|
|[10]|Motor ETR overtemp warning|
|[11]|Motor thermistor overtemp warning|
|[12]|Torque limit warning|
|[13]|Over current warning|
|[14]|Earth fault warning|
|[17]|Controlword timeout warning|
|[19]|Discharge temp high warning|
|[22]|Hoist mech brake warning|
|[23]|Internal fans warning|
|[24]|External fans warning|
|[25]|Brake resistor short circuit warning|
|[26]|Brake powerlimit warning|
|[27]|Brake chopper short circuit warning|
|[28]|Brake check warning|
|[29]|Heatsink temperature warning|
|[30]|Motor phase U warning|
|[31]|Motor phase V warning|
|[32]|Motor phase W warning|
|[34]|Fieldbus communication warning|
|[36]|Mains failure warning|
|[40]|T27 overload warning|
|[41]|T29 overload warning|
|[45]|Earth fault 2 warning|
|[47]|24V supply low warning|
|[58]|AMA internal fault warning|
|[59]|Current limit warning|

![](../../_img/p0325-03.png){width=720px}

<span id="page-326"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[60]|External interlock warning||
|[61]|Feedback error warning||
|[62]|Frequency max warning||
|[64]|Voltage limit warning||
|[65]|Controlboard overtemp warning||
|[66]|Heatsink temp low warning||
|[68]|Safe stop warning||
|[73]|Safe stop autorestart warning||
|[76]|Power unit setup warning||
|[77]|Reduced powermode warning||
|[78]|Tracking error warning||
|[89]|Mech brake sliding warning||
|[163]|ATEX ETR cur limit warning||
|[165]|ATEX ETR freq limit warning||
|[10002]|Live zero error alarm||
|[10003]|No motor alarm||
|[10004]|Mains phase loss alarm||
|[10007]|DC overvoltage alarm||
|[10008]|DC undervoltage alarm||
|[10009]|Inverter overload alarm||
|[10010]|ETR overtemperature alarm||
|[10011]|Thermistor overtemp alarm||
|[10012]|Torque limit alarm||
|[10013]|Overcurrent alarm||
|[10014]|Earth fault alarm||
|[10016]|Short circuit alarm||
|[10017]|CTW timeout alarm||
|[10022]|Hoist brake alarm||
|[10026]|Brake powerlimit alarm||
|[10027]|Brakechopper shortcircuit alarm||
|[10028]|Brake check alarm||
|[10029]|Heatsink temp alarm||
|[10030]|Phase U missing alarm||
|[10031]|Phase V missing alarm||
|[10032]|Phase W missing alarm||
|[10033]|Inrush fault alarm||
|[10034]|Fieldbus com fault alarm||

<span id="page-327"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[10035]|Option fault alarm||
|[10036]|Mains failure alarm||
|[10037]|Phase imbalance alarm||
|[10038]|Internal fault||
|[10039]|Heatsink sensor alarm||
|[10045]|Earth fault 2 alarm||
|[10046]|Powercard supply alarm||
|[10047]|24V supply alarm||
|[10048]|1.8V supply low alarm||
|[10049]|Speed limit alarm||
|[10060]|Ext interlock alarm||
|[10061]|Feedback error alarm||
|[10063]|Mech brake low alarm||
|[10065]|Controlboard overtemp alarm||
|[10067]|Option config changed alarm||
|[10068]|Safe stop alarm||
|[10069]|Powercard temp alarm||
|[10073]|Safestop auto restart alarm||
|[10074]|PTC thermistor alarm||
|[10075]|Illegal profile alarm||
|[10078]|Tracking error alarm||
|[10079]|Illegal PS config alarm||
|[10081]|CSIV corrupt alarm||
|[10082]|CSIV param error alarm||
|[10084]|No safety option alarm||
|[10090]|Feedback monitor alarm||
|[10091]|AI54 settings alarm||
|[10129]|I2C comm failure||
|[10164]|ATEX ETR current lim alarm||
|[10166]|ATEX ETR freq limit alarm||
|[10201]|Misc. alarm||

## 8-18 Add Fieldbus ref. to Reference

|**Default value:**|[1] Yes|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|Yes|

<span id="page-328"></span>

This parameter specifies whether to use the fieldbus reference in reference calculations.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No|The fieldbus reference is ignored, and only the fieldbus control|
|||word is used for reference calculations.|
|[1]*|Yes|The fieldbus reference is used for reference calculations.|

## 8-19 Product Code

|**Default value:**|Size related|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Select 0 to read out the actual fieldbus product code according to the mounted fieldbus option. Select 1 to read out the actual vendor ID.
