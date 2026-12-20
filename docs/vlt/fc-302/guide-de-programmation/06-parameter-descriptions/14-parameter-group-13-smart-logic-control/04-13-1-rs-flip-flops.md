# 6.14.4 13-1* RS Flip Flops

The reset/set flip flops hold the signal until set/reset.

![](../../_img/p0432-05.png){width=682px}

**Figure 84: Reset/Set Flip Flops**

Two parameters are used and the output can be used in the logic rules and as events.

![](../../_img/p0432-08.png){width=682px}

**Figure 85: Flip Flop Outputs**

The 2 operators can be selected from a long list. As a special case, the same digital input can be used as both set and reset, making it possible to use the same digital input as start/stop. The following settings can be used to set up the same digital input (for example, DI32) as start/stop.

**Table 47: Operators**

|**Parameter**|**Setting**|**Notes**|
|---|---|---|
|Parameter13-00 SL Controller Mode|[1] On|–|
|Parameter13-01 Start Event[0]|_True_|–|
|Parameter13-02 Stop Event[0]|_False_|–|
|Parameter13-40 Logic Rule Boolean 1[0]|[37] Digital input DI32|–|
|Parameter13-42 Logic Rule Boolean 2[0]|[2] Running|–|
|Parameter13-41 Logic Rule Operator 1[0]|[3] AND NOT|–|
|Parameter13-40 Logic Rule Boolean 1[1]|[37] Digital input DI32|–|
|Parameter13-42 Logic Rule Boolean 2[1]|[2] Running|–|
|Parameter13-41 Logic Rule Operator 1[1]|[1] AND|–|

<span id="page-433"></span>

**Table 47: Operators -** (continued)

|**Parameter**|**Setting**|**Notes**|
|---|---|---|
|Parameter13-15 RS-FF Operand S[0]|[26] Logic rule 0|Output from parameter13-41 Logic Rule<br>Operator 1[0].|
|Parameter13-16 RS-FF Operand R[0]|[27] Logic rule 1|Output from parameter13-41 Logic Rule<br>Operator 1[1].|
|Parameter13-51 SL Controller 1 Event[0]|[94] RS Flipflop 0|Output from parameter13-15 RSFF<br>Operand Sand parameter13-16 RSFF<br>Operand R.|
|Parameter13-52 SL Controller 1 Action[0]|[22] Run|–|
|Parameter13-51 SL Controller 1 Event[1]|[27] Logic rule 1|–|
|Parameter13-52 SL Controller 1 Action[1]|[24] Stop|–|

13-15 RS-FF Operand S

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|False|||
|[1]|True|||
|[2]|Running|||
|[3]|In range|||
|[4]|On reference|||
|[5]|Torque limit|||
|[6]|Current limit|||
|[7]|Out of current range|||
|[8]|Below I low|||
|[9]|Above I high|||
|[10]|Out of speed range|||
|[11]|Below speed low|||
|[12]|Above speed high|||
|[13]|Out of feedb. range|||
|[14]|Below feedb. low|||
|[15]|Above feedb. high|||
|[16]|Thermal warning|||
|[17]|Mains out of range|||

![](../../_img/p0433-05.png){width=720px}

<span id="page-434"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[50]|Comparator 4||
|[51]|Comparator 5||
|[60]|Logic rule 4||
|[61]|Logic rule 5||
|[70]|SL time-out 3||

<span id="page-435"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||
|[78]|Digital input X30/4||
|[79]|Digital input 46/1||
|[80]|Digital input 46/3||
|[81]|Digital input 46/5||
|[82]|Digital input 46/7||
|[83]|Digital input 46/9||
|[84]|Digital input 46/11||
|[85]|Digital input X46/13||
|[90]|ATEX ETR cur. warning||
|[91]|ATEX ETR cur. alarm||
|[92]|ATEX ETR freq. warning||
|[93]|ATEX ETR freq. alarm||
|[94]|RS Flipflop 0||
|[95]|RS Flipflop 1||
|[96]|RS Flipflop 2||
|[97]|RS Flipflop 3||
|[98]|RS Flipflop 4||
|[99]|RS Flipflop 5||
|[100]|RS Flipflop 6||
|[101]|RS Flipflop 7||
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

<span id="page-436"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[222]|Homing OK||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Homing is completed with the selected homing function<br>(parameter17-80 Homing Function).|
|[223]|On target||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Positioning is completed and the on-target signal is sent when<br>the actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set inparameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated|Touch probe positioning active. The drive monitors the touch|
|||probe sensor input.|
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

![](../../_img/p0436-02.png){width=701px}

<span id="page-437"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[241]|SL digital output B||
|[242]|SL digital output C||
|[243]|SL digital output D||
|[244]|SL digital output E||
|[245]|SL digital output F||
|13-16 RS-FF Operand R|||

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|False|||
|[1]|True|||
|[2]|Running|||
|[3]|In range|||
|[4]|On reference|||
|[5]|Torque limit|||
|[6]|Current limit|||
|[7]|Out of current range|||
|[8]|Below I low|||
|[9]|Above I high|||
|[10]|Out of speed range|||
|[11]|Below speed low|||
|[12]|Above speed high|||
|[13]|Out of feedb. range|||
|[14]|Below feedb. low|||
|[15]|Above feedb. high|||
|[16]|Thermal warning|||
|[17]|Mains out of range|||
|[18]|Reversing|||
|[19]|Warning|||
|[20]|Alarm (trip)|||
|[21]|Alarm (trip lock)|||
|[22]|Comparator 0|||
|[23]|Comparator 1|||
|[24]|Comparator 2|||

![](../../_img/p0437-03.png){width=720px}

<span id="page-438"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[50]|Comparator 4||
|[51]|Comparator 5||
|[60]|Logic rule 4||
|[61]|Logic rule 5||
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||

<span id="page-439"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[78]|Digital input X30/4||
|[79]|Digital input 46/1||
|[80]|Digital input 46/3||
|[81]|Digital input 46/5||
|[82]|Digital input 46/7||
|[83]|Digital input 46/9||
|[84]|Digital input 46/11||
|[85]|Digital input X46/13||
|[90]|ATEX ETR cur. warning||
|[91]|ATEX ETR cur. alarm||
|[92]|ATEX ETR freq. warning||
|[93]|ATEX ETR freq. alarm||
|[94]|RS Flipflop 0||
|[95]|RS Flipflop 1||
|[96]|RS Flipflop 2||
|[97]|RS Flipflop 3||
|[98]|RS Flipflop 4||
|[99]|RS Flipflop 5||
|[100]|RS Flipflop 6||
|[101]|RS Flipflop 7||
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

NOTE: This option is only available with software version 48.2X and newer. Homing is completed with the selected homing function (parameter 17-80 Homing Function).

<span id="page-440"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[223]|On target||
|||NOTE:This option is only available with software version 48.2X<br>and newer.<br>Positioning is completed and the on-target signal is sent when<br>the actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X<br>and newer.<br>The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Touch probe positioning active. The drive monitors the touch|
|||probe sensor input.|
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

![](../../_img/p0440-02.png){width=701px}

<span id="page-441"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[243]|SL digital output D||
|[244]|SL digital output E||
|[245]|SL digital output F||
