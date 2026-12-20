# 5.14.2 13-0* SLC Settings

Use the SLC settings to activate, deactivate, and reset the smart logic control sequence. The logic functions and comparators are always running in the background, which opens for separate control of digital inputs and outputs.

## 13-00 SL Controller Mode

|**Default value:**|–|**Parameter type:**<br>Option, Array [4]|
|---|---|---|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|n array with 4 eleme<br>**Option**|nts [0]–[3] is shown in the display.<br>**Name**|**Description**|
|[0]|Off|Disables the smart logic controller.|
|[1]|On|Enables the smart logic controller.|
|**3-01 Start Event**<br>**Default value:**|–|**Parameter type:**<br>Option, Array [4]|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

An array with 4 elements [0]–[3] is shown in the display.

## 13-01 Start Event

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

<span id="page-283"></span>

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
|[36]|Digital input DI29|Use the result of digital input 29.|
|[37]|Digital input DI32|Use the result of digital input 32.|
|[38]|Digital input DI33|Use the result of digital input 33.|

<span id="page-284"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[39]|Start command|A start command is issued. This is the default option.|
|[40]|Drive stopped|A stop command (jog, stop, quick stop, coast) is issued - and not<br>from SLC itself.|
|[41]|Reset trip|A reset is issued.|
|[42]|Auto-reset trip|An auto reset is performed.|
|[43]|OK key|[OK] is pressed. Only available on the graphical LCP.|
|[44]|Reset key|[Reset] is pressed. Only available on the graphical LCP.|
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
|[125]|Digital input X46/1||
|[126]|Digital input X46/3||
|[127]|Digital input X46/5||
|[128]|Digital input X46/7||
|[129]|Digital input X46/9||
|[130]|Digital input X46/11||

<span id="page-285"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[131]|Digital input X46/13||
|[228]|Comparator 6|Use the result of comparator 6.|
|[229]|Comparator 7|Use the result of comparator 7.|
|[230]|Comparator 8|Use the result of comparator 8.|
|[231]|Comparator 9|Use the result of comparator 9.|
|[232]|Logic rule 6|Use the result of logic rule 6.|
|[233]|Logic rule 7|Use the result of logic rule 7.|
|[234]|Logic rule 8|Use the result of logic rule 8.|
|[235]|Logic rule 9|Use the result of logic rule 9.|
|[238]|RS flipflop 8|See parameter group13-1* Comparators.|
|[239]|RS flipflop 9|See parameter group13-1* Comparators.|
|**3-02 Stop Event**<br>**Default value:**|–|**Parameter type:**<br>Option, Array [4]|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

## 13-02 Stop Event

Select the boolean (true or false) input to deactivate smart logic control.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|False|Enter the fixed value of false in the logic rule.|
|[1]|True|Enter the fixed value of true in the logic rule.|
|[2]|Running|See parameter group5-3* Digital Outputsfor further description.|
|[3]|In range|See parameter group5-3* Digital Outputsfor further description.|
|[4]|On reference|See parameter group5-3* Digital Outputsfor further description.|
|[5]|Torque limit|See parameter group5-3* Digital Outputsfor further description.|
|[6]|Current limit|See parameter group5-3* Digital Outputsfor further description.|
|[7]|Out of current range|See parameter group5-3* Digital Outputsfor further description.|
|[8]|Below Ilow|See parameter group5-3* Digital Outputsfor further description.|
|[9]|Above Ihigh|See parameter group5-3* Digital Outputsfor further description.|
|[10]|Out of speed range||
|[11]|Below speed low|See parameter group5-3* Digital Outputsfor further description.|
|[12]|Above speed high|See parameter group5-3* Digital Outputsfor further description.|
|[13]|Out of feedb. range|See parameter group5-3* Digital Outputsfor further description.|
|[14]|Below feedb. low|See parameter group5-3* Digital Outputsfor further description.|
|[15]|Above feedb. high|See parameter group5-3* Digital Outputsfor further description.|
|[16]|Thermal warning|See parameter group5-3* Digital Outputsfor further description.|
|[17]|Mains out of range|See parameter group5-3* Digital Outputsfor further description.|

<span id="page-286"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[18]|Reversing|See parameter group5-3* Digital Outputsfor further description.|
|[19]|Warning|See parameter group5-3* Digital Outputsfor further description.|
|[20]|Alarm (trip)|See parameter group5-3* Digital Outputsfor further description.|
|[21]|Alarm (trip lock)|See parameter group5-3* Digital Outputsfor further description.|
|[22]|Comparator 0|Use the result of comparator 0 in the logic rule.|
|[23]|Comparator 1|Use the result of comparator 1 in the logic rule.|
|[24]|Comparator 2|Use the result of comparator 2 in the logic rule.|
|[25]|Comparator 3|Use the result of comparator 3 in the logic rule.|
|[26]|Logic rule 0|Use the result of logic rule 0 in the logic rule.|
|[27]|Logic rule 1|Use the result of logic rule 1 in the logic rule.|
|[28]|Logic rule 2|Use the result of logic rule 2 in the logic rule.|
|[29]|Logic rule 3|Use the result of logic rule 3 in the logic rule.|
|[30]|SL time-out 0|Use the result of timer 0 in the logic rule.|
|[31]|SL time-out 1|Use the result of timer 1 in the logic rule.|
|[32]|SL timeout 2|Use the result of timer 2 in the logic rule.|
|[33]|Digital input DI18|Use the value of DI18 in the logic rule (high=true).|
|[34]|Digital input DI19|Use the value of DI19 in the logic rule (high=true).|
|[35]|Digital input DI27|Use the value of DI27 in the logic rule (high=true).|
|[36]|Digital input DI29|Use the value of DI29 in the logic rule (high=true).|
|[37]|Digital input DI32|Use the value of DI32 in the logic rule (high=true).|
|[38]|Digital input DI33|Use the value of DI33 in the logic rule (high=true).|
|[39]|Start command|This event is true if the drive is started (either via digital input,<br>fieldbus, or other).|
|[40]|Drive stopped|This event is true if the drive is stopped or coasted (either via digial<br>input, fieldbus, or other).|
|[41]|Reset trip|This event is true if the drive is tripped (but not trip locked) and<br>[Reset] is pressed.|
|[42]|Auto-reset trip|This event is true if the drive is tripped (but not trip locked) and an<br>automatic reset is issued.|
|[43]|OK key|This event is true if [OK] is pressed.|
|[44]|Reset key|This event is true if [Reset] is pressed.|
|[45]|Left key|This event is true [◄]|
|[46]|Right key|[►]|
|[47]|Up key|[▲]|
|[48]|Down key|[▼]|
|[50]|Comparator 4|Use the result of comparator 4 in the logic rule.|
|[51]|Comparator 5|Use the result of comparator 5 in the logic rule.|
|[60]|Logic rule 4|Use the result of logic rule 4 in the logic rule.|

<span id="page-287"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[61]|Logic rule 5|Use the result of logic rule 5 in the logic rule.|
|[70]|SL time-out 3|Smart logic controller time 3 is timed out.|
|[71]|SL time-out 4|Smart logic controller time 4 is timed out.|
|[72]|SL time-out 5|Smart logic controller time 5 is timed out.|
|[73]|SL time-out 6|Smart logic controller time 6 is timed out.|
|[74]|SL time-out 7|Smart logic controller time 7 is timed out.|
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
|[94]|RS flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS flipflop 7|See parameter group13-1* Comparators.|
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

<span id="page-288"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[228]|Comparator 6|Use the result of comparator 6 in the logic rule.|
|[229]|Comparator 7|Use the result of comparator 7 in the logic rule.|
|[230]|Comparator 8|Use the result of comparator 8 in the logic rule.|
|[231]|Comparator 9|Use the result of comparator 9 in the logic rule.|
|[232]|Logic rule 6|Use the result of logic rule 6 in the logic rule.|
|[233]|Logic rule 7|Use the result of logic rule 7 in the logic rule.|
|[234]|Logic rule 8|Use the result of logic rule 8 in the logic rule.|
|[235]|Logic rule 9|Use the result of logic rule 9 in the logic rule.|
|[236]|SL time-out 8|Smart logic controller time 8 is timed out.|
|[237]|SL time-out 9|Smart logic controller time 9 is timed out.|
|[238]|RS flipflop 8|See parameter group13-1* Comparators.|
|[239]|RS flipflop 9|See parameter group13-1* Comparators.|
|[240]|SL digital output A||
|[241]|SL digital output B||
|[242]|SL digital output C||
|[243]|SL digital output D||
|[244]|SL digital output E||
|[245]|SL digital output F||

<span id="page-289"></span>

## 13-03 Reset SLC

|**Default value:**|[0] Do not reset SLC|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Do not reset SLC|Retain programmed settings in parameter group13-** Smart|
|||Logic.|
|[1]|Reset SLC|Reset all parameters in parameter group13-** Smart Logic.|
