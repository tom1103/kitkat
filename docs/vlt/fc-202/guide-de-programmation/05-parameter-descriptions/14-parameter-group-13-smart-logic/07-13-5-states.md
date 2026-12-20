# 5.14.7 13-5* States

## 13-51 SL Controller 1 Event

|**Default value:**|–|**Parameter type:**<br>Option, Array [20]|
|---|---|---|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|False|Select the boolean (true or false) input for the selected logic rule.<br>See parameter13-02 Stop Eventfor more information.|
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

<span id="page-318"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

![](../../_img/p0318-02.png){width=702px}

<span id="page-319"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||
|[78]|Digital input X30/4||
|[80]|No flow||
|[81]|Dry pump||
|[82]|End of curve||
|[83]|Broken belt||
|[90]|ECB drive mode||
|[91]|ECB bypass mode||
|[92]|ECB test mode||
|[93]|Emergency mode||
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Verifying flow||
|[103]|Relay 1||
|[104]|Relay 2||
|[105]|Relay 3||
|[106]|Relay 4||
|[107]|Relay 5||
|[108]|Relay 6||
|[109]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[111]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[112]|System on ref||
|[125]|Digital input X46/1||
|[126]|Digital input X46/3||
|[127]|Digital input X46/5||
|[128]|Digital input X46/7||
|[129]|Digital input X46/9||

<span id="page-320"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[130]|Digital input X46/11||
|[131]|Digital input X46/13||
|[140]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[141]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[142]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[143]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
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

## 13-52 SL Controller 1 Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-51 SL Controller 1 Event) is evaluated as true. The following actions are available:

<span id="page-321"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]|No action|No action is taken if the SLC event is evaluated as true.|
|[2]|Select set-up 1|Changes the active setup to setup 1.|
|[3]|Select set-up 2|Changes the active setup to setup 2.|
|[4]|Select set-up 3|Changes the active setup to setup 3.|
|[5]|Select set-up 4|Changes the active setup to setup 4. If the setup is changed, it<br>merges with other setup commands coming from either the<br>digital inputs or via fieldbus.|
|[10]|Select preset ref 0|Select preset reference 0.|
|[11]|Select preset ref 1|Select preset reference 1.|
|[12]|Select preset ref 2|Select preset reference 2.|
|[13]|Select preset ref 3|Select preset reference 3.|
|[14]|Select preset ref 4|Select preset reference 4.|
|[15]|Select preset ref 5|Select preset reference 5.|
|[16]|Select preset ref 6|Select preset reference 6.|
|[17]|Select preset ref 7|Select preset reference 7. If the active preset reference is changed,<br>it merges with other preset reference commands coming from<br>either digital inputs or via fieldbus.|
|[18]|Select ramp 1|The value is in %.|
|[19]|Select ramp 2|The value is in %.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|
|[24]|Stop|Issues a stop command to the drive.|
|[26]|DC brake|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Start timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Start timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Start timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|
|[32]|Set digital out A low|Any output with digital output 1 selected is low (off)|
|[33]|Set digital out B low|Any output with digital output 2 selected is low (off)|
|[34]|Set digital out C low|Any output with digital output 3 selected is low (off)|
|[35]|Set digital out D low|Any output with digital output 4 selected is low (off)|
|[36]|Set digital out E low|Any output with digital output 5 selected is low (off)|
|[37]|Set digital out F low|Any output with digital output 6 selected is low (off)|

<span id="page-322"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[38]|Set digital out A high|Any output with digital output 1 selected is high (closed).|
|[39]|Set digital out B high|Any output with digital output 2 selected is high (closed).|
|[40]|Set digital out C high|Any output with digital output 3 selected is high (closed).|
|[41]|Set digital out D high|Any output with digital output 4 selected is high (closed).|
|[42]|Set digital out E high|Any output with digital output 5 selected is high (closed).|
|[43]|Set digital out F high|Any output with digital output 6 selected is high (closed).|
|[60]|Reset counter A|Resets counter A to 0.|
|[61]|Reset counter B|Resets counter B to 0.|
|[62]|Counter A (up)|The motor runs at a reference which exceeds the value in<br>parameter4-55 Warning Reference High.|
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
|[80]|Sleep mode|Starts the sleep mode.|
|[90]|Set ECB bypass mode||
|[91]|Set ECB drive mode||
|[100]|Reset alarms||
|[101]|Reset flow totalized volume counter||
|[102]|Reset flow actual volume counter||

## 13-53 SL Controller 2 Event

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-323"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|False|Select the boolean (true or false) input for the selected logic rule.<br>See parameter13-02 Stop Eventfor more information.|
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
|[35]|Digital input DI27||

<span id="page-324"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[36]|Digital input DI29||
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
|[80]|No flow||
|[81]|Dry pump||
|[82]|End of curve||
|[83]|Broken belt||
|[90]|ECB drive mode||
|[91]|ECB bypass mode||
|[92]|ECB test mode||
|[93]|Emergency mode||
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|

<span id="page-325"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Verifying flow||
|[103]|Relay 1||
|[104]|Relay 2||
|[105]|Relay 3||
|[106]|Relay 4||
|[107]|Relay 5||
|[108]|Relay 6||
|[109]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[111]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[112]|System on ref||
|[125]|Digital input X46/1||
|[126]|Digital input X46/3||
|[127]|Digital input X46/5||
|[128]|Digital input X46/7||
|[129]|Digital input X46/9||
|[130]|Digital input X46/11||
|[131]|Digital input X46/13||
|[140]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[141]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[142]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[143]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||

<span id="page-326"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

![](../../_img/p0326-02.png){width=362px}

#### 13-54 SL Controller 2 Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-53 SL Controller 2 Event) is evaluated as true. The following actions are available:

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]|No action|No action is taken if the SLC event is evaluated as true.|
|[2]|Select set-up 1|Changes the active setup to setup 1.|
|[3]|Select set-up 2|Changes the active setup to setup 2.|
|[4]|Select set-up 3|Changes the active setup to setup 3.|
|[5]|Select set-up 4|Changes the active setup to setup 4. If the setup is changed, it<br>merges with other setup commands coming from either the<br>digital inputs or via fieldbus.|
|[10]|Select preset ref 0|Select preset reference 0.|
|[11]|Select preset ref 1|Select preset reference 1.|
|[12]|Select preset ref 2|Select preset reference 2.|
|[13]|Select preset ref 3|Select preset reference 3.|
|[14]|Select preset ref 4|Select preset reference 4.|
|[15]|Select preset ref 5|Select preset reference 5.|
|[16]|Select preset ref 6|Select preset reference 6.|

<span id="page-327"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[17]|Select preset ref 7|Select preset reference 7. If the active preset reference is changed,<br>it merges with other preset reference commands coming from<br>either digital inputs or via fieldbus.|
|[18]|Select ramp 1|The value is in %.|
|[19]|Select ramp 2|The value is in %.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|
|[24]|Stop|Issues a stop command to the drive.|
|[26]|DC brake|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Start timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Start timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Start timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|
|[32]|Set digital out A low|Any output with digital output 1 selected is low (off)|
|[33]|Set digital out B low|Any output with digital output 2 selected is low (off)|
|[34]|Set digital out C low|Any output with digital output 3 selected is low (off)|
|[35]|Set digital out D low|Any output with digital output 4 selected is low (off)|
|[36]|Set digital out E low|Any output with digital output 5 selected is low (off)|
|[37]|Set digital out F low|Any output with digital output 6 selected is low (off)|
|[38]|Set digital out A high|Any output with digital output 1 selected is high (closed).|
|[39]|Set digital out B high|Any output with digital output 2 selected is high (closed).|
|[40]|Set digital out C high|Any output with digital output 3 selected is high (closed).|
|[41]|Set digital out D high|Any output with digital output 4 selected is high (closed).|
|[42]|Set digital out E high|Any output with digital output 5 selected is high (closed).|
|[43]|Set digital out F high|Any output with digital output 6 selected is high (closed).|
|[60]|Reset counter A|Resets counter A to 0.|
|[61]|Reset counter B|Resets counter B to 0.|
|[62]|Counter A (up)|The motor runs at a reference which exceeds the value in<br>parameter4-55 Warning Reference High.|
|[63]|Counter A (down)||
|[64]|Counter B (up)||
|[65]|Counter B (down)||
|[70]|Start timer 3|Starts timer 3, see parameter13-20 SL Controller Timerfor further<br>description.|

<span id="page-328"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[71]|Start timer 4|Starts timer 4, see parameter13-20 SL Controller Timerfor further<br>description.|
|[72]|Start timer 5|Starts timer 5, see parameter13-20 SL Controller Timerfor further<br>description.|
|[73]|Start timer 6|Starts timer 6, see parameter13-20 SL Controller Timerfor further<br>description.|
|[74]|Start timer 7|Starts timer 7, see parameter13-20 SL Controller Timerfor further<br>description.|
|[75]|Start timer 8|Starts timer 8, see parameter13-20 SL Controller Timerfor further<br>description.|
|[76]|Start timer 9|Starts timer 9, see parameter13-20 SL Controller Timerfor further<br>description.|
|[80]|Sleep mode|Starts the sleep mode.|
|[90]|Set ECB bypass mode||
|[91]|Set ECB drive mode||
|[100]|Reset alarms||
|[101]|Reset flow totalized volume counter||
|[102]|Reset flow actual volume counter||

#### 13-55 SL Controller 3 Event

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|False|Select the boolean (true or fals<br>See parameter13-02 Stop Even|e) input for the selected logic rule.<br>tfor more information.|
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

<span id="page-329"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||
|[42]|Auto-reset trip||
|[43]|OK key|[_OK_] is pressed. Only available on the graphical LCP|
|[44]|Reset key|[_Reset_] is pressed. Only available on the graphical L|
|[45]|Left key|[◄] is pressed. Only available on the graphical LCP.|
|[46]|Right key|[►] is pressed. Only available on the graphical LCP.|
|[47]|Up key|[▲] is pressed. Only available on the graphical LCP.|
|[48]|Down key|[▼] is pressed. Only available on the graphical LCP.|
|[50]|Comparator 4|Use the result of comparator 4.|
|[51]|Comparator 5|Use the result of comparator 5.|

[ _OK_ ] is pressed. Only available on the graphical LCP.

- [ _Reset_ ] is pressed. Only available on the graphical LCP.

<span id="page-330"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[80]|No flow||
|[81]|Dry pump||
|[82]|End of curve||
|[83]|Broken belt||
|[90]|ECB drive mode||
|[91]|ECB bypass mode||
|[92]|ECB test mode||
|[93]|Emergency mode||
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Verifying flow||
|[103]|Relay 1||
|[104]|Relay 2||
|[105]|Relay 3||
|[106]|Relay 4||
|[107]|Relay 5||
|[108]|Relay 6||
|[109]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[111]|Relay 9|X34/VLT® Relay Card MCB 105.|

<span id="page-331"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[112]|System on ref||
|[125]|Digital input X46/1||
|[126]|Digital input X46/3||
|[127]|Digital input X46/5||
|[128]|Digital input X46/7||
|[129]|Digital input X46/9||
|[130]|Digital input X46/11||
|[131]|Digital input X46/13||
|[140]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[141]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[142]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[143]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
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

<span id="page-332"></span>

#### 13-56 SL Controller 3 Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-55 SL Controller 3 Event) is evaluated as true. The following actions are available:

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]|No action|No action is taken if the SLC event is evaluated as true.|
|[2]|Select set-up 1|Changes the active setup to setup 1.|
|[3]|Select set-up 2|Changes the active setup to setup 2.|
|[4]|Select set-up 3|Changes the active setup to setup 3.|
|[5]|Select set-up 4|Changes the active setup to setup 4. If the setup is changed, it<br>merges with other setup commands coming from either the<br>digital inputs or via fieldbus.|
|[10]|Select preset ref 0|Select preset reference 0.|
|[11]|Select preset ref 1|Select preset reference 1.|
|[12]|Select preset ref 2|Select preset reference 2.|
|[13]|Select preset ref 3|Select preset reference 3.|
|[14]|Select preset ref 4|Select preset reference 4.|
|[15]|Select preset ref 5|Select preset reference 5.|
|[16]|Select preset ref 6|Select preset reference 6.|
|[17]|Select preset ref 7|Select preset reference 7. If the active preset reference is changed,<br>it merges with other preset reference commands coming from<br>either digital inputs or via fieldbus.|
|[18]|Select ramp 1|The value is in %.|
|[19]|Select ramp 2|The value is in %.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|
|[24]|Stop|Issues a stop command to the drive.|
|[26]|DC brake|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Start timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Start timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Start timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|

<span id="page-333"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[32]|Set digital out A low|Any output with digital output 1 selected is low (off)|
|[33]|Set digital out B low|Any output with digital output 2 selected is low (off)|
|[34]|Set digital out C low|Any output with digital output 3 selected is low (off)|
|[35]|Set digital out D low|Any output with digital output 4 selected is low (off)|
|[36]|Set digital out E low|Any output with digital output 5 selected is low (off)|
|[37]|Set digital out F low|Any output with digital output 6 selected is low (off)|
|[38]|Set digital out A high|Any output with digital output 1 selected is high (closed).|
|[39]|Set digital out B high|Any output with digital output 2 selected is high (closed).|
|[40]|Set digital out C high|Any output with digital output 3 selected is high (closed).|
|[41]|Set digital out D high|Any output with digital output 4 selected is high (closed).|
|[42]|Set digital out E high|Any output with digital output 5 selected is high (closed).|
|[43]|Set digital out F high|Any output with digital output 6 selected is high (closed).|
|[60]|Reset counter A|Resets counter A to 0.|
|[61]|Reset counter B|Resets counter B to 0.|
|[62]|Counter A (up)|The motor runs at a reference which exceeds the value in<br>parameter4-55 Warning Reference High.|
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
|[80]|Sleep mode|Starts the sleep mode.|
|[90]|Set ECB bypass mode||
|[91]|Set ECB drive mode||
|[100]|Reset alarms||
|[101]|Reset flow totalized volume counter||
|[102]|Reset flow actual volume counter||

<span id="page-334"></span>

#### 13-57 SL Controller 4 Event

|**Default value:**|–|**Parameter type:**<br>Option, Array [20]|
|---|---|---|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|False|Select the boolean (true or false) input for the selected logic rule.<br>See parameter13-02 Stop Eventfor more information.|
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

![](../../_img/p0334-03.png){width=702px}

<span id="page-335"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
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
|[80]|No flow||
|[81]|Dry pump||
|[82]|End of curve||
|[83]|Broken belt||
|[90]|ECB drive mode||
|[91]|ECB bypass mode||

<span id="page-336"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[92]|ECB test mode||
|[93]|Emergency mode||
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[102]|Verifying flow||
|[103]|Relay 1||
|[104]|Relay 2||
|[105]|Relay 3||
|[106]|Relay 4||
|[107]|Relay 5||
|[108]|Relay 6||
|[109]|Relay 7|X34/VLT® Relay Card MCB 105.|
|[110]|Relay 8|X34/VLT® Relay Card MCB 105.|
|[111]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[112]|System on ref||
|[125]|Digital input X46/1||
|[126]|Digital input X46/3||
|[127]|Digital input X46/5||
|[128]|Digital input X46/7||
|[129]|Digital input X46/9||
|[130]|Digital input X46/11||
|[131]|Digital input X46/13||
|[140]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[141]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[142]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|

<span id="page-337"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[143]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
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

#### 13-58 SL Controller 4 Action

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-57 SL Controller 4 Event) is evaluated as true. The following actions are available:

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]|No action|No action is taken if the SLC event is evaluated as true.|
|[2]|Select set-up 1|Changes the active setup to setup 1.|
|[3]|Select set-up 2|Changes the active setup to setup 2.|
|[4]|Select set-up 3|Changes the active setup to setup 3.|
|[5]|Select set-up 4|Changes the active setup to setup 4. If the setup is changed, it<br>merges with other setup commands coming from either the<br>digital inputs or via fieldbus.|
|[10]|Select preset ref 0|Select preset reference 0.|

<span id="page-338"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[11]|Select preset ref 1|Select preset reference 1.|
|[12]|Select preset ref 2|Select preset reference 2.|
|[13]|Select preset ref 3|Select preset reference 3.|
|[14]|Select preset ref 4|Select preset reference 4.|
|[15]|Select preset ref 5|Select preset reference 5.|
|[16]|Select preset ref 6|Select preset reference 6.|
|[17]|Select preset ref 7|Select preset reference 7. If the active preset reference is changed,<br>it merges with other preset reference commands coming from<br>either digital inputs or via fieldbus.|
|[18]|Select ramp 1|The value is in %.|
|[19]|Select ramp 2|The value is in %.|
|[22]|Run|Issues a start command to the drive.|
|[23]|Run reverse|Issues a start reverse command to the drive.|
|[24]|Stop|Issues a stop command to the drive.|
|[26]|DC brake|Issues a DC stop command to the drive.|
|[27]|Coast|The drive coasts immediately. All stop commands including the<br>coast command stop the SLC.|
|[28]|Freeze output|Freezes the output frequency of the drive.|
|[29]|Start timer 0|Start timer 0, see parameter13-20 SL Controller Timerfor further<br>description.|
|[30]|Start timer 1|Start timer 1, see parameter13-20 SL Controller Timerfor further<br>description.|
|[31]|Start timer 2|Start timer 2, see parameter13-20 SL Controller Timerfor further<br>description.|
|[32]|Set digital out A low|Any output with digital output 1 selected is low (off)|
|[33]|Set digital out B low|Any output with digital output 2 selected is low (off)|
|[34]|Set digital out C low|Any output with digital output 3 selected is low (off)|
|[35]|Set digital out D low|Any output with digital output 4 selected is low (off)|
|[36]|Set digital out E low|Any output with digital output 5 selected is low (off)|
|[37]|Set digital out F low|Any output with digital output 6 selected is low (off)|
|[38]|Set digital out A high|Any output with digital output 1 selected is high (closed).|
|[39]|Set digital out B high|Any output with digital output 2 selected is high (closed).|
|[40]|Set digital out C high|Any output with digital output 3 selected is high (closed).|
|[41]|Set digital out D high|Any output with digital output 4 selected is high (closed).|
|[42]|Set digital out E high|Any output with digital output 5 selected is high (closed).|
|[43]|Set digital out F high|Any output with digital output 6 selected is high (closed).|
|[60]|Reset counter A|Resets counter A to 0.|
|[61]|Reset counter B|Resets counter B to 0.|

![](../../_img/p0338-02.png){width=701px}

<span id="page-339"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[62]|Counter A (up)|The motor runs at a reference which exceeds the value in<br>parameter4-55 Warning Reference High.|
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
|[80]|Sleep mode|Starts the sleep mode.|
|[90]|Set ECB bypass mode||
|[91]|Set ECB drive mode||
|[100]|Reset alarms||
|[101]|Reset flow totalized volume counter||
|[102]|Reset flow actual volume counter||
