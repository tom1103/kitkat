# 6.14.7 13-5* States

## 13-51 SL Controller Event

|**Default value:**|–|**Parameter type:**<br>Option, Array [20]|
|---|---|---|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|False|Select the boolean input (true or false) to define the smart logic<br>controller event. See parameter13-01 Start Event(options[0]<br>False–[61] Logic rule 5) and parameter13-02 Stop Event(options<br>[70] SL Time-out 3–[74] SL Time-out 7) for more information.|
|[1]|True||
|[2]|Running||
|[3]|In range||
|[4]|On reference||
|[5]|Torque limit||
|[6]|Current limit||
|[7]|Out of current range||
|[8]|Below I low||
|[9]|Above I high||
|[10]|Out of speed range||
|[11]|Below speed low||
|[12]|Above speed high||
|[13]|Out of feedb. range||
|[14]|Below feedb. low||
|[15]|Above feedb. high||

![](../../_img/p0455-05.png){width=720px}

<span id="page-456"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[16]|Thermal warning||
|[17]|Mains out of range||
|[18]|Reversing||
|[19]|Warning||
|[20]|Alarm (trip)||
|[21]|Alarm (trip lock)||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|||NOTE:This option is only available in FC 302.|
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||
|[42]|Auto-reset trip||
|[43]|OK key|[_OK_] is pressed. Only available on the graphical LCP.|
|[44]|Reset key|[_Reset_] is pressed. Only available on the graphical LCP.|
|[45]|Left key|[◄] is pressed. Only available on the graphical LCP.|
|[46]|Right key|[►] is pressed. Only available on the graphical LCP.|
|[47]|Up key|[▲] is pressed. Only available on the graphical LCP.|
|[48]|Down key|[▼] is pressed. Only available on the graphical LCP.|
|[50]|Comparator 4|Use the result of comparator 4.|
|[51]|Comparator 5|Use the result of comparator 5.|
|[60]|Logic rule 4|Use the result of logic rule 4.|

<span id="page-457"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[61]|Logic rule 5|Use the result of logic rule 5.|
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||
|[78]|Digital input X30/4||
|[79]|Digital input X46/1||
|[80]|Digital input X46/3||
|[81]|Digital input X46/5||
|[82]|Digital input X46/7||
|[83]|Digital input X46/9||
|[84]|Digital input X46/11||
|[85]|Digital input X46/13||
|[90]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[91]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[92]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[93]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Relay 1||
|[103]|Relay 2||

![](../../_img/p0457-02.png){width=720px}

<span id="page-458"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[104]|Relay 3|X47/VLT® Extended Relay Card MCB 113.|
|[105]|Relay 4|X47/VLT® Extended Relay Card MCB 113.|
|[106]|Relay 5|X47/VLT® Extended Relay Card MCB 113.|
|[107]|Relay 6|X47/VLT® Extended Relay Card MCB 113.|
|[108]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[109]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[212]|Emergency mode||
|[222]|Homing OK||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Homing is completed with the selected homing function<br>(parameter17-80 Homing Function).|
|[223]|On target||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Positioning is completed and the on target signal is sent when the<br>actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated|Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic rule 6||

![](../../_img/p0458-02.png){width=701px}

<span id="page-459"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[233]|Logic rule 7||
|[234]|Logic rule 8||
|[235]|Logic rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS flipflop 8||
|[239]|RS flipflop 9||
|[240]|SL digital output A||
|[241]|SL digital output B||
|[242]|SL digital output C||
|[243]|SL digital output D||
|[244]|SL digital output E||
|[245]|SL digital output F||

## 13-52 SL Controller Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-51 SL Controller 1 Event) is evaluated as true.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DISABLED||
|[1]|No action||
|[2]|Select set-up 1|Changes the active setup (parameter0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[3]|Select set-up 2|Changes the active setup (parameter0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[4]|Select set-up 3|Changes the active setup (parameter0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[5]|Select set-up 4|Changes the active setup (parameter0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[10]|Select preset ref 0|Selects preset reference 0. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|

<span id="page-460"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[11]|Select preset ref 1|Selects preset reference 1. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[12]|Select preset ref 2|Selects preset reference 2. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[13]|Select preset ref 3|Selects preset reference 3. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[14]|Select preset ref 4|Selects preset reference 4. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[15]|Select preset ref 5|Selects preset reference 5. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[16]|Select preset ref 6|Selects preset reference 6. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[17]|Select preset ref 7|Selects preset reference 7. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[18]|Select ramp 1|Selects ramp 1.|
|[19]|Select ramp 2|Selects ramp 2.|
|[20]|Select ramp 3|Selects ramp 3.|
|[21]|Select ramp 4|Selects ramp 4.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|
|[24]|Stop|Issues a stop command to the drive.|
|[25]|Qstop|Issues a quick stop command to the drive.|
|[26]|Dcstop|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Starts timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Starts timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Starts timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|
|[32]|Set digital out A low|Any output with smart logic output A is low.|
|[33]|Set digital out B low|Any output with smart logic output B is low.|
|[34]|Set digital out C low|Any output with smart logic output C is low.|

![](../../_img/p0460-02.png){width=701px}

<span id="page-461"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[35]|Set digital out D low|Any output with smart logic output D is low.|
|[36]|Set digital out E low|Any output with smart logic output E is low.|
|[37]|Set digital out F low|Any output with smart logic output F is low.|
|[38]|Set digital out A high|Any output with smart logic output A is high.|
|[39]|Set digital out B high|Any output with smart logic output B is high.|
|[40]|Set digital out C high|Any output with smart logic output C is high.|
|[41]|Set digital out D high|Any output with smart logic output D is high.|
|[42]|Set digital out E high|Any output with smart logic output E is high.|
|[43]|Set digital out F high|Any output with smart logic output F is high.|
|[60]|Reset Counter A|Resets counter A to 0.|
|[61]|Reset Counter B|Resets counter B to 0.|
|[62]|Counter A (up)||
|[63]|Counter A (down)||
|[64]|Counter B (up)||
|[65]|Counter B (down)||
|[70]|Start timer 3|Starts timer 3, see parameter13-20 SL Controller Timerfor further<br>description.|
|[71]|Start timer 4|Starts timer 4, see parameter13-20 SL Controller Timerfor further<br>description.|
|[72]|Start timer 5|Starts timer 5, see parameter13-20 SL Controller Timerfor further<br>description.|
|[73]|Start timer 6|Starts timer 6, see parameter13-20 SL Controller Timerfor further<br>description.|
|[74]|Start timer 7|Starts timer 7, see parameter13-20 SL Controller Timerfor further<br>description.|
|[75]|Start timer 8|Starts timer 8, see parameter13-20 SL Controller Timerfor further<br>description.|
|[76]|Start timer 9|Starts timer *, see parameter13-20 SL Controller Timerfor further<br>description.|
|[100]|Reset alarms||
|[120]|Start homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the homing mode and starts the homing function<br>selected in parameter17-80 Homing Function. Must remain active<br>until the homing is completed otherwise the homing is aborted.|
|[121]|Stop homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the homing mode, an active homing function is<br>aborted if the homing is not completed.|

![](../../_img/p0461-02.png){width=720px}

<span id="page-462"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[122]|Enable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Sets the enable reference mode.|
|[123]|Disable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Disables the enable reference mode.|
|[124]|Relative position|NOTE:This option is available only with software version 48.20<br>and newer.<br>Selects the relative position mode instead of the absolute position<br>mode.|
|[125]|Absolute position||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>Selects the absolute position mode instead of the relative position<br>mode.|
|[126]|Activate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the touch probe positioning mode.|
|[127]|Deactivate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the touch probe positioning mode.|
|[128]|Target inverse||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Changes the sign of the active target position value.|
|[129]|Target||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||The active target position is not changed.|
|[130]|Act speed mode||
||.|NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the speed mode when option[9] Positioningor option<br>[10] Synchronizationis selected in parameter1-00 Configuration<br>Mode.|
|[131]|Deact. speed mode||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>Deactivates the speed mode and activates the option selected in<br>parameter1-00 Configuration Mode.|

![](../../_img/p0462-02.png){width=701px}

<span id="page-463"></span>

## 13-53 SL Controller 2 Event

|**Default value:**|–|**Parameter type:**<br>Option, Array [20]|
|---|---|---|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|False|Select the boolean input (true or false) to define the smart logic<br>controller event. See parameter13-01 Start Event(options[0]<br>False–[61] Logic rule 5) and parameter13-02 Stop Event(options<br>[70] SL Time-out 3–[74] SL Time-out 7) for more information.|
|[1]|True||
|[2]|Running||
|[3]|In range||
|[4]|On reference||
|[5]|Torque limit||
|[6]|Current limit||
|[7]|Out of current range||
|[8]|Below I low||
|[9]|Above I high||
|[10]|Out of speed range||
|[11]|Below speed low||
|[12]|Above speed high||
|[13]|Out of feedb. range||
|[14]|Below feedb. low||
|[15]|Above feedb. high||
|[16]|Thermal warning||
|[17]|Mains out of range||
|[18]|Reversing||
|[19]|Warning||
|[20]|Alarm (trip)||
|[21]|Alarm (trip lock)||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||

![](../../_img/p0463-03.png){width=720px}

<span id="page-464"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|||NOTE:This option is only available in FC 302.|
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||
|[42]|Auto-reset trip||
|[43]|OK key|[_OK_] is pressed. Only available on the graphical LCP.|
|[44]|Reset key|[_Reset_] is pressed. Only available on the graphical LCP.|
|[45]|Left key|[◄] is pressed. Only available on the graphical LCP.|
|[46]|Right key|[►] is pressed. Only available on the graphical LCP.|
|[47]|Up key|[▲] is pressed. Only available on the graphical LCP.|
|[48]|Down key|[▼] is pressed. Only available on the graphical LCP.|
|[50]|Comparator 4|Use the result of comparator 4.|
|[51]|Comparator 5|Use the result of comparator 5.|
|[60]|Logic rule 4|Use the result of logic rule 4.|
|[61]|Logic rule 5|Use the result of logic rule 5.|
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||
|[78]|Digital input X30/4||
|[79]|Digital input X46/1||
|[80]|Digital input X46/3||
|[81]|Digital input X46/5||
|[82]|Digital input X46/7||

<span id="page-465"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[83]|Digital input X46/9||
|[84]|Digital input X46/11||
|[85]|Digital input X46/13||
|[90]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[91]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[92]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[93]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Relay 1||
|[103]|Relay 2||
|[104]|Relay 3|X47/VLT® Extended Relay Card MCB 113.|
|[105]|Relay 4|X47/VLT® Extended Relay Card MCB 113.|
|[106]|Relay 5|X47/VLT® Extended Relay Card MCB 113.|
|[107]|Relay 6|X47/VLT® Extended Relay Card MCB 113.|
|[108]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[109]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[212]|Emergency mode||
|[222]|Homing OK||

|NOTE:This option is only available with software version 48.2X or|
|---|
|newer.|
|Homing is completed with the selected homing function|
|(parameter17-80 Homing Function).|

<span id="page-466"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[223]|On target||
|||NOTE:This option is only available with software version 48.2X or<br>newer.<br>Positioning is completed and the on target signal is sent when the<br>actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on taret||
||g|NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated|Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic rule 6||
|[233]|Logic rule 7||
|[234]|Logic rule 8||
|[235]|Logic rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS flipflop 8||
|[239]|RS flipflop 9||
|[240]|SL digital output A||
|[241]|SL digital output B||
|[242]|SL digital output C||
|[243]|SL digital output D||

<span id="page-467"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[244]|SL digital output E||
|[245]|SL digital output F||

13-54 SL Controller 2 Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-53 SL Controller 2 Event) is evaluated as true.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DISABLED||
|[1]|No action||
|[2]|Select set-up 1|Changes the active setup (parameter0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[3]|Select set-up 2|Changes the active setup (parameter0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[4]|Select set-up 3|Changes the active setup (parameter0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[5]|Select set-up 4|Changes the active setup (parameter0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[10]|Select preset ref 0|Selects preset reference 0. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[11]|Select preset ref 1|Selects preset reference 1. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[12]|Select preset ref 2|Selects preset reference 2. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[13]|Select preset ref 3|Selects preset reference 3. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[14]|Select preset ref 4|Selects preset reference 4. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[15]|Select preset ref 5|Selects preset reference 5. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|

![](../../_img/p0467-06.png){width=720px}

<span id="page-468"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[16]|Select preset ref 6|Selects preset reference 6. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[17]|Select preset ref 7|Selects preset reference 7. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[18]|Select ramp 1|Selects ramp 1.|
|[19]|Select ramp 2|Selects ramp 2.|
|[20]|Select ramp 3|Selects ramp 3.|
|[21]|Select ramp 4|Selects ramp 4.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|
|[24]|Stop|Issues a stop command to the drive.|
|[25]|Qstop|Issues a quick stop command to the drive.|
|[26]|Dcstop|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Starts timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Starts timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Starts timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|
|[32]|Set digital out A low|Any output with smart logic output A is low.|
|[33]|Set digital out B low|Any output with smart logic output B is low.|
|[34]|Set digital out C low|Any output with smart logic output C is low.|
|[35]|Set digital out D low|Any output with smart logic output D is low.|
|[36]|Set digital out E low|Any output with smart logic output E is low.|
|[37]|Set digital out F low|Any output with smart logic output F is low.|
|[38]|Set digital out A high|Any output with smart logic output A is high.|
|[39]|Set digital out B high|Any output with smart logic output B is high.|
|[40]|Set digital out C high|Any output with smart logic output C is high.|
|[41]|Set digital out D high|Any output with smart logic output D is high.|
|[42]|Set digital out E high|Any output with smart logic output E is high.|
|[43]|Set digital out F high|Any output with smart logic output F is high.|
|[60]|Reset Counter A|Resets counter A to 0.|
|[61]|Reset Counter B|Resets counter B to 0.|
|[62]|Counter A (up)||

![](../../_img/p0468-02.png){width=701px}

<span id="page-469"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[63]|Counter A (down)||
|[64]|Counter B (up)||
|[65]|Counter B (down)||
|[70]|Start timer 3|Starts timer 3, see parameter13-20 SL Controller Timerfor further<br>description.|
|[71]|Start timer 4|Starts timer 4, see parameter13-20 SL Controller Timerfor further<br>description.|
|[72]|Start timer 5|Starts timer 5, see parameter13-20 SL Controller Timerfor further<br>description.|
|[73]|Start timer 6|Starts timer 6, see parameter13-20 SL Controller Timerfor further<br>description.|
|[74]|Start timer 7|Starts timer 7, see parameter13-20 SL Controller Timerfor further<br>description.|
|[75]|Start timer 8|Starts timer 8, see parameter13-20 SL Controller Timerfor further<br>description.|
|[76]|Start timer 9|Starts timer 9, see parameter13-20 SL Controller Timerfor further<br>description.|
|[100]|Reset alarms||
|[120]|Start homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the homing mode and starts the homing function<br>selected in parameter17-80 Homing Function. Must remain active<br>until the homing is completed otherwise the homing is aborted.|
|[121]|Stop homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the homing mode, an active homing function is<br>aborted if the homing is not completed.|
|[122]|Enable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Sets the enable reference mode.|
|[123]|Disable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Disables the enable reference mode.|
|[124]|Relative position||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Selects the relative position mode instead of the absolute position<br>mode.|

<span id="page-470"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[125]|Absolute position||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>Selects the absolute position mode instead of the relative position<br>mode.|
|[126]|Activate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the touch probe positioning mode.|
|[127]|Deactivate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the touch probe positioning mode.|
|[128]|Target inverse||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Changes the sign of the active target position value.|
|[129]|Target||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||The active target position is not changed.|
|[130]|Act. speed mode||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>Activates the speed mode when option[9] Positioningor option<br>[10] Synchronizationis selected in parameter1-00 Configuration<br>Mode.|
|[131]|Deact. speed mode||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>Deactivates the speed mode and activates the option selected in<br>parameter1-00 Configuration Mode.|
|3-55 SL Controll<br>**Default value:**|er 3 Event<br>–|**Parameter type:**<br>Option, Array [20]|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]<br>[1]|False<br>True|Select the boolean input (true or false) to define the smart logic<br>controller event. See parameter13-01 Start Event(options[0]<br>False–[61] Logic rule 5) and parameter13-02 Stop Event(options<br>[70] SL Time-out 3–[74] SL Time-out 7) for more information.|

## 13-55 SL Controller 3 Event

![](../../_img/p0470-03.png){width=701px}

<span id="page-471"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Running||
|[3]|In range||
|[4]|On reference||
|[5]|Torque limit||
|[6]|Current limit||
|[7]|Out of current range||
|[8]|Below I low||
|[9]|Above I high||
|[10]|Out of speed range||
|[11]|Below speed low||
|[12]|Above speed high||
|[13]|Out of feedb. range||
|[14]|Below feedb. low||
|[15]|Above feedb. high||
|[16]|Thermal warning||
|[17]|Mains out of range||
|[18]|Reversing||
|[19]|Warning||
|[20]|Alarm (trip)||
|[21]|Alarm (trip lock)||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|[37]|Digital input DI32||
|[38]|Digital input DI33||

<span id="page-472"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||
|[42]|Auto-reset trip||
|[43]|OK key|[_OK_] is pressed. Only available on the graphical LCP.|
|[44]|Reset key|[_Reset_] is pressed. Only available on the graphical LCP.|
|[45]|Left key|[◄] is pressed. Only available on the graphical LCP.|
|[46]|Right key|[►] is pressed. Only available on the graphical LCP.|
|[47]|Up key|[▲] is pressed. Only available on the graphical LCP.|
|[48]|Down key|[▼] is pressed. Only available on the graphical LCP.|
|[50]|Comparator 4|Use the result of comparator 4.|
|[51]|Comparator 5|Use the result of comparator 5.|
|[60]|Logic rule 4|Use the result of logic rule 4.|
|[61]|Logic rule 5|Use the result of logic rule 5.|
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||
|[78]|Digital input X30/4||
|[79]|Digital input X46/1||
|[80]|Digital input X46/3||
|[81]|Digital input X46/5||
|[82]|Digital input X46/7||
|[83]|Digital input X46/9||
|[84]|Digital input X46/11||
|[85]|Digital input X46/13||
|[90]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[91]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|

<span id="page-473"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[92]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[93]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Relay 1||
|[103]|Relay 2||
|[104]|Relay 3|X47/VLT® Extended Relay Card MCB 113.|
|[105]|Relay 4|X47/VLT® Extended Relay Card MCB 113.|
|[106]|Relay 5|X47/VLT® Extended Relay Card MCB 113.|
|[107]|Relay 6|X47/VLT® Extended Relay Card MCB 113.|
|[108]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[109]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[212]|Emergency mode||
|[222]|Homing OK||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Homing is completed with the selected homing function<br>(parameter17-80 Homing Function).|
|[223]|On target||
|||NOTE:This option is only available with software version 48.2X or<br>newer.<br>Positioning is completed and the on target signal is sent when the<br>actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error|NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|

<span id="page-474"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X or<br>newer.<br>The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated|Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic rule 6||
|[233]|Logic rule 7||
|[234]|Logic rule 8||
|[235]|Logic rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS flipflop 8||
|[239]|RS flipflop 9||
|[240]|SL digital output A||
|[241]|SL digital output B||
|[242]|SL digital output C||
|[243]|SL digital output D||
|[244]|SL digital output E||
|[245]|SL digital output F||

## 13-56 SL Controller 3 Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-55 SL Controller 3 Event) is evaluated as true.

<span id="page-475"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DISABLED||
|[1]|No action||
|[2]|Select set-up 1|Changes the active setup (parameter0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[3]|Select set-up 2|Changes the active setup (parameter0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[4]|Select set-up 3|Changes the active setup (parameter0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[5]|Select set-up 4|Changes the active setup (parameter0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[10]|Select preset ref 0|Selects preset reference 0. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[11]|Select preset ref 1|Selects preset reference 1. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[12]|Select preset ref 2|Selects preset reference 2. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[13]|Select preset ref 3|Selects preset reference 3. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[14]|Select preset ref 4|Selects preset reference 4. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[15]|Select preset ref 5|Selects preset reference 5. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[16]|Select preset ref 6|Selects preset reference 6. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[17]|Select preset ref 7|Selects preset reference 7. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[18]|Select ramp 1|Selects ramp 1.|
|[19]|Select ramp 2|Selects ramp 2.|
|[20]|Select ramp 3|Selects ramp 3.|
|[21]|Select ramp 4|Selects ramp 4.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|

<span id="page-476"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[24]|Stop|Issues a stop command to the drive.|
|[25]|Qstop|Issues a quick stop command to the drive.|
|[26]|Dcstop|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Starts timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Starts timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Starts timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|
|[32]|Set digital out A low|Any output with smart logic output A is low.|
|[33]|Set digital out B low|Any output with smart logic output B is low.|
|[34]|Set digital out C low|Any output with smart logic output C is low.|
|[35]|Set digital out D low|Any output with smart logic output D is low.|
|[36]|Set digital out E low|Any output with smart logic output E is low.|
|[37]|Set digital out F low|Any output with smart logic output F is low.|
|[38]|Set digital out A high|Any output with smart logic output A is high.|
|[39]|Set digital out B high|Any output with smart logic output B is high.|
|[40]|Set digital out C high|Any output with smart logic output C is high.|
|[41]|Set digital out D high|Any output with smart logic output D is high.|
|[42]|Set digital out E high|Any output with smart logic output E is high.|
|[43]|Set digital out F high|Any output with smart logic output F is high.|
|[60]|Reset Counter A|Resets counter A to 0.|
|[61]|Reset Counter B|Resets counter B to 0.|
|[62]|Counter A (up)||
|[63]|Counter A (down)||
|[64]|Counter B (up)||
|[65]|Counter B (down)||
|[70]|Start timer 3|Starts timer 3, see parameter13-20 SL Controller Timerfor further<br>description.|
|[71]|Start timer 4|Starts timer 4, see parameter13-20 SL Controller Timerfor further<br>description.|
|[72]|Start timer 5|Starts timer 5, see parameter13-20 SL Controller Timerfor further<br>description.|
|[73]|Start timer 6|Starts timer 6, see parameter13-20 SL Controller Timerfor further<br>description.|

<span id="page-477"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[74]|Start timer 7|Starts timer 7, see parameter13-20 SL Controller Timerfor further<br>description.|
|[75]|Start timer 8|Starts timer 8, see parameter13-20 SL Controller Timerfor further<br>description.|
|[76]|Start timer 9|Starts timer 9, see parameter13-20 SL Controller Timerfor further<br>description.|
|[100]|Reset alarms||
|[120]|Start homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the homing mode and starts the homing function<br>selected in parameter17-80 Homing Function. Must remain active<br>until the homing is completed otherwise the homing is aborted.|
|[121]|Stop homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the homing mode, an active homing function is<br>aborted if the homing is not completed.|
|[122]|Enable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Sets the enable reference mode.|
|[123]|Disable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Disables the enable reference mode.|
|[124]|Relative position||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Selects the relative position mode instead of the absolute position<br>mode.|
|[125]|Absolute position||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Selects the absolute position mode instead of the relative position<br>mode.|
|[126]|Activate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the touch probe positioning mode.|
|[127]|Deactivate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>Deactivates the touch probe positioning mode.|

![](../../_img/p0477-02.png){width=720px}

<span id="page-478"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[128]|Target inverse||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Changes the sign of the active target position value.|
|[129]|Target||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>The active target position is not changed.|
|[130]|Act. speed mode||
|||NOTE:This option is available only with software version 48.20<br>and newer.<br>Activates the speed mode when option[9] Positioningor option<br>[10] Synchronizationis selected in parameter1-00 Configuration<br>Mode.|
|[131]|Deact. speed mode||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|3-57 SL Controll|er 4 Event|Deactivates the speed mode and activates the option selected in<br>parameter1-00 Configuration Mode.|
|**Default value:**|–|**Parameter type:**<br>Option, Array [20]|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|False|Select the boolean input (true or false) to define the smart logic<br>controller event. See parameter13-01 Start Event(options[0]<br>False–[61] Logic rule 5) and parameter13-02 Stop Event(options<br>[70] SL Time-out 3–[74] SL Time-out 7) for more information.|
|[1]|True||
|[2]|Running||
|[3]|In range||
|[4]|On reference||
|[5]|Torque limit||
|[6]|Current limit||
|[7]|Out of current range||
|[8]|Below I low||
|[9]|Above I high||
|[10]|Out of speed range||
|[11]|Below speed low||

#### 13-57 SL Controller 4 Event

![](../../_img/p0478-03.png){width=701px}

<span id="page-479"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[12]|Above speed high||
|[13]|Out of feedb. range||
|[14]|Below feedb. low||
|[15]|Above feedb. high||
|[16]|Thermal warning||
|[17]|Mains out of range||
|[18]|Reversing||
|[19]|Warning||
|[20]|Alarm (trip)||
|[21]|Alarm (trip lock)||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|||NOTE:This option is only available in FC 302.|
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||
|[42]|Auto-reset trip||
|[43]|OK key|[_OK_] is pressed. Only available on the graphical LCP.|
|[44]|Reset key|[_Reset_] is pressed. Only available on the graphical LCP.|
|[45]|Left key|[◄] is pressed. Only available on the graphical LCP.|
|[46]|Right key|[►] is pressed. Only available on the graphical LCP.|
|[47]|Up key|[▲] is pressed. Only available on the graphical LCP.|

<span id="page-480"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[48]|Down key|[▼] is pressed. Only available on the graphical LCP.|
|[50]|Comparator 4|Use the result of comparator 4.|
|[51]|Comparator 5|Use the result of comparator 5.|
|[60]|Logic rule 4|Use the result of logic rule 4.|
|[61]|Logic rule 5|Use the result of logic rule 5.|
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||
|[78]|Digital input X30/4||
|[79]|Digital input X46/1||
|[80]|Digital input X46/3||
|[81]|Digital input X46/5||
|[82]|Digital input X46/7||
|[83]|Digital input X46/9||
|[84]|Digital input X46/11||
|[85]|Digital input X46/13||
|[90]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protecti<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164,_<br>_cur.lim.alarm_is active, the output is 1.|
|[91]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protecti<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166,_<br>_freq.lim.alarm_is active, the output is 1.|
|[92]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protecti|

Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _alarm 164, ATEX ETR cur.lim.alarm_ is active, the output is 1.

[91] ATEX ETR cur. alarm Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _alarm 166, ATEX ETR freq.lim.alarm_ is active, the output is 1. [92] ATEX ETR freq. warning Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _alarm 163, ATEX ETR cur.lim.warning_ is active, the output is 1. [93] ATEX ETR freq. alarm Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _warning 165, ATEX ETR freq.lim.warning_ is active, the output is 1. [94] RS Flipflop 0 See parameter group 13-1* Comparators. [95] RS Flipflop 1 See parameter group 13-1* Comparators. [96] RS Flipflop 2 See parameter group 13-1* Comparators. [97] RS Flipflop 3 See parameter group 13-1* Comparators. [98] RS Flipflop 4 See parameter group 13-1* Comparators. [99] RS Flipflop 5 See parameter group 13-1* Comparators.

![](../../_img/p0480-04.png){width=701px}

<span id="page-481"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Relay 1||
|[103]|Relay 2||
|[104]|Relay 3|X47/VLT® Extended Relay Card MCB 113.|
|[105]|Relay 4|X47/VLT® Extended Relay Card MCB 113.|
|[106]|Relay 5|X47/VLT® Extended Relay Card MCB 113.|
|[107]|Relay 6|X47/VLT® Extended Relay Card MCB 113.|
|[108]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[109]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[212]|Emergency mode||
|[222]|Homing OK||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Homing is completed with the selected homing function<br>(parameter17-80 Homing Function).|
|[223]|On target||
|||NOTE:This option is only available with software version 48.2X or<br>newer.<br>Positioning is completed and the on target signal is sent when the<br>actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target||
|||NOTE:This option is only available with software version 48.2X or<br>newer|
|||.<br>Target position is reached in touch probe position mode.|
|[227]|Touch activated|Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|
|[228]|Comparator 6||

![](../../_img/p0481-02.png){width=720px}

<span id="page-482"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic rule 6||
|[233]|Logic rule 7||
|[234]|Logic rule 8||
|[235]|Logic rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS flipflop 8||
|[239]|RS flipflop 9||
|[240]|SL digital output A||
|[241]|SL digital output B||
|[242]|SL digital output C||
|[243]|SL digital output D||
|[244]|SL digital output E||
|[245]|SL digital output F||

#### 13-58 SL Controller 4 Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-57 SL Controller 4 Event) is evaluated as true.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DISABLED||
|[1]|No action||
|[2]|Select set-up 1|Changes the active setup (parameter0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[3]|Select set-up 2|Changes the active setup (parameter0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[4]|Select set-up 3|Changes the active setup (parameter0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|
|[5]|Select set-up 4|Changes the active setup (parameter0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands<br>coming from either the digital inputs or via a fieldbus.|

<span id="page-483"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[10]|Select preset ref 0|Selects preset reference 0. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[11]|Select preset ref 1|Selects preset reference 1. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[12]|Select preset ref 2|Selects preset reference 2. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[13]|Select preset ref 3|Selects preset reference 3. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[14]|Select preset ref 4|Selects preset reference 4. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[15]|Select preset ref 5|Selects preset reference 5. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[16]|Select preset ref 6|Selects preset reference 6. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[17]|Select preset ref 7|Selects preset reference 7. If the active preset reference is<br>changed, it merges with other preset reference commands<br>coming from either the digital inputs or via a fieldbus.|
|[18]|Select ramp 1|Selects ramp 1.|
|[19]|Select ramp 2|Selects ramp 2.|
|[20]|Select ramp 3|Selects ramp 3.|
|[21]|Select ramp 4|Selects ramp 4.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|
|[24]|Stop|Issues a stop command to the drive.|
|[25]|Qstop|Issues a quick stop command to the drive.|
|[26]|Dcstop|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Starts timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Starts timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Starts timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|

![](../../_img/p0483-02.png){width=720px}

<span id="page-484"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[32]|Set digital out A low|Any output with smart logic output A is low.|
|[33]|Set digital out B low|Any output with smart logic output B is low.|
|[34]|Set digital out C low|Any output with smart logic output C is low.|
|[35]|Set digital out D low|Any output with smart logic output D is low.|
|[36]|Set digital out E low|Any output with smart logic output E is low.|
|[37]|Set digital out F low|Any output with smart logic output F is low.|
|[38]|Set digital out A high|Any output with smart logic output A is high.|
|[39]|Set digital out B high|Any output with smart logic output B is high.|
|[40]|Set digital out C high|Any output with smart logic output C is high.|
|[41]|Set digital out D high|Any output with smart logic output D is high.|
|[42]|Set digital out E high|Any output with smart logic output E is high.|
|[43]|Set digital out F high|Any output with smart logic output F is high.|
|[60]|Reset Counter A|Resets counter A to 0.|
|[61]|Reset Counter B|Resets counter B to 0.|
|[62]|Counter A (up)||
|[63]|Counter A (down)||
|[64]|Counter B (up)||
|[65]|Counter B (down)||
|[70]|Start timer 3|Starts timer 3, see parameter13-20 SL Controller Timerfor further<br>description.|
|[71]|Start timer 4|Starts timer 4, see parameter13-20 SL Controller Timerfor further<br>description.|
|[72]|Start timer 5|Starts timer 5, see parameter13-20 SL Controller Timerfor further<br>description.|
|[73]|Start timer 6|Starts timer 6, see parameter13-20 SL Controller Timerfor further<br>description.|
|[74]|Start timer 7|Starts timer 7, see parameter13-20 SL Controller Timerfor further<br>description.|
|[75]|Start timer 8|Starts timer 8, see parameter13-20 SL Controller Timerfor further<br>description.|
|[76]|Start timer 9|Starts timer 9, see parameter13-20 SL Controller Timerfor further<br>description.|
|[100]|Reset alarms||
|[120]|Start homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the homing mode and starts the homing function<br>selected in parameter17-80 Homing Function. Must remain active<br>until the homing is completed otherwise the homing is aborted.|

<span id="page-485"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[121]|Stop homing||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the homing mode, an active homing function is<br>aborted if the homing is not completed.|
|[122]|Enable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Sets the enable reference mode.|
|[123]|Disable reference||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Disables the enable reference mode.|
|[124]|Relative position||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Selects the relative position mode instead of the absolute position<br>mode.|
|[125]|Absolute position||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Selects the absolute position mode instead of the relative position<br>mode.|
|[126]|Activate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the touch probe positioning mode.|
|[127]|Deactivate touch||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the touch probe positioning mode.|
|[128]|Target inverse||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||Changes the sign of the active target position value.|
|[129]|Target||
|||NOTE:This option is available only with software version 48.20<br>and newer.|
|||The active target position is not changed.|

<span id="page-486"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[130]|Act. speed mode|NOTE:This option is available only with software version 48.20<br>and newer.|
|||Activates the speed mode when option[9] Positioningor option<br>[10] Synchronizationis selected in parameter1-00 Configuration<br>Mode.|
|[131]|Deact. speed mode|NOTE:This option is available only with software version 48.20<br>and newer.|
|||Deactivates the speed mode and activates the option selected in<br>parameter1-00 Configuration Mode.|
