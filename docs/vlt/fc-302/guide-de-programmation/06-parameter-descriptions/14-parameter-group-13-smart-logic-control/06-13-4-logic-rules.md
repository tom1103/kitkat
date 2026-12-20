# 6.14.6 13-4* Logic Rules

Combine up to 3 boolean inputs (true/false inputs) from timers, comparators, digital inputs, status bits, and events using the logical operators AND, OR, and NOT. Select boolean inputs for the calculation in parameter 13-40 Logic Rule Boolean 1, parameter 13-42 Logic Rule Boolean 2, and parameter 13-44 Logic Rule Boolean 3. Define the operators used to logically combine the selected inputs in parameter 13-41 Logic Rule Operator 1 and parameter 13-43 Logic Rule Operator 2.

![](../../_img/p0441-09.png){width=682px}

**Figure 86: Logic Rules**

## Priority of calculation

The results of parameter 13-40 Logic Rule Boolean 1, parameter 13-41 Logic Rule Operator 1, and parameter 13-42 Logic Rule Boolean 2 are calculated first. The outcome (true/false) of this calculation is combined with the settings of parameter 13-43 Logic Rule Operator 2 and parameter 13-44 Logic Rule Boolean 3, yielding the final result (true/false) of the logic rule.

## 13-40 Logic Rule Boolean 1

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-442"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|False|Select the 1st boolean (true or false) input for the selected logic<br>rule. See parameter13-01 Start Eventand parameter13-02 Stop|
|||Eventfor more information.|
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
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||

![](../../_img/p0442-02.png){width=701px}

<span id="page-443"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[83]|Digital input X46/9||
|[84]|Digital input X46/11||
|[85]|Digital input X46/13||

<span id="page-444"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

NOTE: This option is only available with software version 48.2X or newer. Homing is completed with the selected homing function (parameter 17-80 Homing Function).

<span id="page-445"></span>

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

<span id="page-446"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[244]|SL digital output E||
|[245]|SL digital output F||

## 13-41 Logic Rule Operator 1

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the 1st logical operator to use on the boolean inputs from parameter 13-40 Logic Rule Boolean 1 and parameter 13-42 Logic Rule Boolean 2. Parameter numbers in square brackets stand for the boolean inputs of parameters in parameter group 13-** Smart Logic Control.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DISABLED|Ignores|
|||l<br>Parameter13-42 Logic Rule Boolean 2.<br>l<br>Parameter13-43 Logic Rule Operator 2.|
|||l<br>Parameter13-44 Logic Rule Boolean 3.|
|[1]|AND|Evaluates the expression [13-40] AND [13-42].|
|[2]|OR|Evaluates the expression [13-40] OR [13-42].|
|[3]|AND NOT|Evaluates the expression [13-40] AND NOT [13-42].|
|[4]|OR NOT|Evaluates the expression [13-40] OR NOT [13-42].|
|[5]|NOT AND|Evaluates the expression NOT [13-40] AND [13-42].|
|[6]|NOT OR|Evaluates the expression NOT [13-40] OR [13-42].|
|[7]|NOT AND NOT|Evaluates the expression NOT [13-40] AND NOT [13-42].|
|[8]|NOT OR NOT|Evaluates the expression NOT [13-40] OR NOT [13-42].|

## 13-42 Logic Rule Boolean 2

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|False|Select the 2nd boolean (true o<br>rule. See parameter13-01 Star<br>Eventfor more information.|r false) input for the selected logic<br>t Eventand parameter13-02 Stop|
|[1]|True|||
|[2]|Running|||
|[3]|In range|||
|[4]|On reference|||
|[5]|Torque limit|||

![](../../_img/p0446-08.png){width=701px}

<span id="page-447"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|||NOTE:This option is only available in FC 302.|
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||

<span id="page-448"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[92]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[93]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|

![](../../_img/p0448-02.png){width=701px}

<span id="page-449"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[223]|On target|NOTE:This option is only available with software version 48.2X or<br>newer.<br>Positioning is completed and the on target signal is sent when the<br>actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X or<br>newer.<br>The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|

![](../../_img/p0449-02.png){width=720px}

<span id="page-450"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

## 13-43 Logic Rule Operator 2

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the 2nd logical operator to be used on the boolean input calculated in:

- Parameter 13-40 Logic Rule Boolean 1.

- Parameter 13-41 Logic Rule Operator 1.

- Parameter 13-42 Logic Rule Boolean 2.

- [13-44] signifies the boolean input of parameter 13-44 Logic Rule Boolean 3. [13-40/13-42] signifies the boolean input calculated in:

- Parameter 13-40 Logic Rule Boolean 1.

- Parameter 13-41 Logic Rule Operator 1.

- Parameter 13-42 Logic Rule Boolean 2.

<span id="page-451"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DISABLED||
|[1]|AND||
|[2]|OR||
|[3]|AND NOT||
|[4]|OR NOT||
|[5]|NOT AND||
|[6]|NOT OR||
|[7]|NOT AND NOT||
|[8]|NOT OR NOT||

## 13-44 Logic Rule Boolean 3

|**Default value:**|–|**Parameter type:**<br>Option, Array [10]|
|---|---|---|
|**Setup:**|2 setups|**Converison index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|False|Select the 3rd boolean (true or false) input for the selected logic<br>rule. See parameter13-01 Start Event(options[0] False–[61] Logic<br>rule 5) and parameter13-02 Stop Event(options[70] SL Time-out<br>3–[75] Start command given) for more information.|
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

![](../../_img/p0451-04.png){width=720px}

<span id="page-452"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[36]|Digital input DI29|NOTE:This option is only available in FC 302.|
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

<span id="page-453"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[104]|Relay 3|X47/VLT® Extended Relay Card MCB 113.|
|[105]|Relay 4|X47/VLT® Extended Relay Card MCB 113.|
|[106]|Relay 5|X47/VLT® Extended Relay Card MCB 113.|

![](../../_img/p0453-02.png){width=720px}

<span id="page-454"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|||Positioning is completed and the on target signal is sent when the<br>actual position is within parameter 3-05On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target||
|||NOTE:This option is only available with software version 48.2X or<br>newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated|Touch probe positioning is active. The drive monitors the touch|
|||probe sensor input.|
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic rule 6||
|[233]|Logic rule 7||
|[234]|Logic rule 8||
|[235]|Logic rule 9||

![](../../_img/p0454-02.png){width=701px}

<span id="page-455"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
