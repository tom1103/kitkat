# 6.14.2 13-0* SLC Settings

Use the SLC settings to activate, deactivate, and reset the smart logic control sequence. The logic functions and comparators are always running in the background, which opens for separate control of digital inputs and outputs.

## 13-00 SL Controller Mode

|**Default value:**|–|**Parameter type:**|Option, Array [4]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

An array with 4 elements [0]–[3] is shown in the display.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Disables the smart logic controller.|
|[1]|On|Enables the smart logic controller.|

## 13-01 Start Event

|**Default value:**|–|**Parameter type:**|Option, Array [4]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the boolean (true or false) input to activate smart logic control.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|False|Select the boolean (true or false) input to activate smart logic<br>control. Enters the fixed value_False_.|
|[1]|True|Enters the fixed value_True_.|
|[2]|Running|The motor runs.|
|[3]|In range|The motor runs within the programmed current and speed ranges<br>set in parameter4-50 Warning Current Lowto parameter4-53<br>Warning Speed High.|
|[4]|On reference|The motor runs on reference.|
|[5]|Torque limit|The torque limit set in parameter4-16 Torque Limit Motor Modeor<br>parameter4-17 Torque Limit Generator Modeis exceeded.|
|[6]|Current limit|The motor current limit set in parameter4-18 Current Limitis<br>exceeded.|

<span id="page-418"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[7]|Out of current range|The motor current is outside the range set in parameter4-18<br>Current Limit.|
|[8]|Below Ilow|The motor current is lower than set in parameter4-50 Warning<br>Current Low.|
|[9]|Above Ihigh|The motor current is higher than set in parameter4-51 Warning<br>Current High.|
|[10]|Out of speed range|The speed is outside the range set in parameter4-52 Warning<br>Speed Lowand parameter4-53 Warning Speed High.|
|[11]|Below speed low|The output speed is lower than the setting in parameter4-52<br>Warning Speed Low.|
|[12]|Above speed high|The output speed is higher than the setting in parameter4-53<br>Warning Speed High.|
|[13]|Out of feedb. range|The feedback is outside the range set in parameter4-56 Warning<br>Feedback Lowand parameter4-57 Warning Feedback High.|
|[14]|Below feedb. low|The feedback is below the limit set in parameter4-56 Warning<br>Feedback Low.|
|[15]|Above feedb. high|The feedback is above the limit set in parameter4-57 Warning<br>Feedback High.|
|[16]|Thermal warning|The thermal warning turns on when the temperature exceeds the<br>limit in the motor, the drive, the brake resistor, or the thermistor.|
|[17]|Mains out of range|The mains voltage is outside the specified voltage range.|
|[18]|Reversing|The output is high when the drive is running counterclockwise<br>(the logical product of the status bits running AND reverse).|
|[19]|Warning|A warning is active.|
|[20]|Alarm (trip)|A (trip) alarm is active.|
|[21]|Alarm (trip lock)|A (trip lock) alarm is active.|
|[22]|Comparator 0|Use the result of comparator 0.|
|[23]|Comparator 1|Use the result of comparator 1.|
|[24]|Comparator 2|Use the result of comparator 2.|
|[25]|Comparator 3|Use the result of comparator 3.|
|[26]|Logic rule 0|Use the result of logic rule 0.|
|[27]|Logic rule 1|Use the result of logic rule 1.|
|[28]|Logic rule 2|Use the result of logic rule 2.|
|[29]|Logic rule 3|Use the result of logic rule 3.|
|[33]|Digital input DI18|Use the result of digital input 18.|
|[34]|Digital input DI19|Use the result of digital input 19.|
|[35]|Digital input DI27|Use the result of digital input 27.|
|[36]|Digital input DI29||

NOTE: This option is only available in FC 302. Use the result of digital input 29.

![](../../_img/p0418-03.png){width=701px}

<span id="page-419"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[37]|Digital input DI32|Use the result of digital input 32.|
|[38]|Digital input DI33|Use the result of digital input 33.|
|[39]|Start command|A start command is issued. This is the default option.|
|[40]|Drive stopped|A stop command (jog, stop, quick stop, coast) is issued - and not<br>from SLC itself.|
|[41]|Reset trip|A reset is issued.|
|[42]|Auto-reset trip|An auto reset is performed.|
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
|[76]|Digital input X30/2|Use the value of X30/2 (VLT® General Purpose I/O MCB 101).|
|[77]|Digital input X30/3|Use the value of X30/3 (VLT® General Purpose I/O MCB 101).|
|[78]|Digital input X30/4|Use the value of X30/4 (VLT® General Purpose I/O MCB 101).|
|[79]|Digital input X46/1|Use the value of X46/1 (VLT® Extended Relay Card MCB 113).|
|[80]|Digital input X46/3|Use the value of X46/3 (VLT® Extended Relay Card MCB 113).|
|[81]|Digital input X46/5|Use the value of X46/5 (VLT® Extended Relay Card MCB 113).|
|[82]|Digital input X46/7|Use the value of X46/7 (VLT® Extended Relay Card MCB 113).|
|[83]|Digital input X46/9|Use the value of X46/9 (VLT® Extended Relay Card MCB 113).|
|[84]|Digital input X46/11|Use the value of X46/11 (VLT® Extended Relay Card MCB 113).|
|[85]|Digital input X46/13|Use the value of X46/13 (VLT® Extended Relay Card MCB 113).|
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[212]|Emergency mode||

<span id="page-420"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[222]|Homing OK||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X.|
|[223]|On target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X.|
|[224]|Position error|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X.|
|[225]|Position limit||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X.|
|[226]|Touch on target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X.|
|[227]|Touch activated.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X.|
|[228]|Comparator 6|Use the result of comparator 6.|
|[229]|Comparator 7|Use the result of comparator 7.|
|[230]|Comparator 8|Use the result of comparator 8.|
|[231]|Comparator 9|Use the result of comparator 9.|
|[232]|Logic rule 6|Use the result of logic rule 6.|
|[233]|Logic rule 7|Use the result of logic rule 7.|
|[234]|Logic rule 8|Use the result of logic rule 8.|
|[235]|Logic rule 9|Use the result of logic rule 9.|
|[238]|RS flipflop 8|See parameter group13-1* Comparators.|
|[239]<br>3-02 Stop Event|RS flipflop 9|See parameter group13-1* Comparators.|
|**Default value:**|–|**Parameter type:**<br>Option, Array [4]|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|elect the boolean (tr<br>**Option**|ue or false) input to deactivate sm<br>**Name**|art logic control.<br>**Description**|
|[0]<br>[1]|False<br>True|For descriptions of options[0] False–[61] Logic rule 5, see<br>parameter13-01 Start Event.|

## 13-02 Stop Event

Select the boolean (true or false) input to deactivate smart logic control.

![](../../_img/p0420-04.png){width=701px}

<span id="page-421"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Running||
|[3]|In range||
|[4]|On reference||
|[5]|Torque limit||
|[6]|Current limit||
|[7]|Out of current range||
|[8]|Below Ilow||
|[9]|Above Ihigh||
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
|[32]|SL timeout 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|[37]|Digital input DI32|NOTE:|

NOTE: This option is only available in FC 302.

<span id="page-422"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[38]|Digital input DI33||
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||
|[42]|Auto-reset trip||
|[43]|OK key||
|[44]|Reset key||
|[45]|Left key||
|[46]|Right key||
|[47]|Up key||
|[48]|Down key||
|[50]|Comparator 4||
|[51]|Comparator 5||
|[60]|Logic rule 4||
|[61]|Logic rule 5||
|[70]|SL time-out 3|Smart logic controller time 3 is timed out.|
|[71]|SL time-out 4|Smart logic controller time 4 is timed out.|
|[72]|SL time-out 5|Smart logic controller time 5 is timed out.|
|[73]|SL time-out 6|Smart logic controller time 6 is timed out.|
|[74]|SL time-out 7|Smart logic controller time 7 is timed out.|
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
|[90]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If the_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[91]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|

<span id="page-423"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[92]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[93]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[94]|RS flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS flipflop 7|See parameter group13-1* Comparators.|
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
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[223]|On target||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[224]|Position error||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[225]|Position limit|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[226]|Touch on target||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|

![](../../_img/p0423-02.png){width=720px}

<span id="page-424"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[227]|Touch activated||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comarator 8||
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

## 13-03 Reset SLC

|**Default value:**|[0] Do not reset SLC|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Do not reset SLC|Retain programmed settings in parameter group13-** Smart|
|||Logic.|
|[1]|Reset SLC|Reset all parameters in parameter group13-** Smart Logic.|
