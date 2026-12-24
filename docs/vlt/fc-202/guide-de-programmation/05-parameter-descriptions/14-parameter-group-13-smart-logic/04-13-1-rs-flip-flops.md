# 5.14.4 13-1* RS Flip Flops

The reset/set flip flops hold the signal until set/reset.

![](../../_img/p0296-06.png){width=683px}

**Figure 76: Reset/Set Flip Flops**

Two parameters are used and the output can be used in the logic rules and as events.

![](../../_img/p0296-09.png){width=683px}

**Figure 77: Flip Flop Outputs**

The 2 operators can be selected from a long list. As a special case, the same digital input can be used as both set and reset, making it possible to use the same digital input as start/stop. The following settings can be used to set up the same digital input (for example, DI32) as start/stop.

**Table 40: Operators**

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

<span id="page-297"></span>

**Table 40: Operators - (continued)**

|**Parameter**|**Setting**|**Notes**|
|---|---|---|
|Parameter13-41 Logic Rule Operator 1[1]|[1] AND|–|
|Parameter13-15 RS-FF Operand S[0]|[26] Logic rule 0|Output from parameter13-41 Logic Rule<br>Operator 1[0].|
|Parameter13-16 RS-FF Operand R[0]|[27] Logic rule 1|Output from parameter13-41 Logic Rule<br>Operator 1[1].|
|Parameter13-51 SL Controller 1 Event[0]|[94] RS Flipflop 0|Output from parameter13-15 RSFF<br>Operand Sand parameter13-16 RSFF<br>Operand R.|
|Parameter13-52 SL Controller 1 Action[0]|[22] Run|–|
|Parameter13-51 SL Controller 1 Event[1]|[27] Logic rule 1|–|
|Parameter13-52 SL Controller 1 Action[1]|[24] Stop|–|

## 13-15 RS-FF Operand S

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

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

<span id="page-298"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[16]|Thermal warning|See parameter group5-3* Digital Outputsfor further description.|
|[17]|Mains out of range|See parameter group5-3* Digital Outputsfor further description.|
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
|[41]|Reset trip|This event is true if the drive is tripped (but not trip locked) and<br>[_Reset_] is pressed.|
|[42]|Auto-reset trip|This event is true if the drive is tripped (but not trip locked) and an<br>automatic reset is issued.|
|[43]|OK key|This event is true if [_OK_] is pressed.|
|[44]|Reset key|This event is true if [_Reset_] is pressed.|
|[45]|Left key|This event is true if [◄] is pressed.|
|[46]|Right key|The event is true if [►] is pressed.|
|[47]|Up key|The event is true if [▲] is pressed.|
|[48]|Down key|The event is true if [▼] is pressed.|
|[50]|Comparator 4|Use the result of comparator 4 in the logic rule.|

<span id="page-299"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[51]|Comparator 5|Use the result of comparator 5 in the logic rule.|
|[60]|Logic rule 4|Use the result of logic rule 4 in the logic rule.|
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

<span id="page-300"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[111]|Relay 9|X34/VLT® Relay Card MCB 105.|
|[112]|System on ref||
|[125]|Digital input x46/1||
|[126]|Digital input x46/3||
|[127]|Digital input x46/5||
|[128]|Digital input x46/7||
|[129]|Digital input x46/9||
|[130]|Digital input x46/11||
|[131]|Digital input x46/13||
|[140]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If the_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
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

<span id="page-301"></span>

## 13-16 RS-FF Operand R

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the boolean (true or false) input to deactivate smart logic control. The Operand R inputs have priority over the Operand S inputs.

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

<span id="page-302"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[31]|SL time-out 1|Use the result of timer 1 in the logic rule.|
|[32]|SL timeout 2|Use the result of timer 2 in the logic rule.|
|[33]|Digital input DI18|Use the value of DI18 in the logic rule (high=true).|
|[34]|Digital input DI19|Use the value of DI19 in the logic rule (high=true).|
|[35]|Digital input DI27|Use the value of DI27 in the logic rule (high=true).|
|[36]|Digital input DI29|Use the value of DI29 in the logic rule (high=true).|
|[37]|Digital input DI32|Use the value of DI32 in the logic rule (high=true).|
|[38]|Digital input DI33|Use the value of DI33 in the logic rule (high=true).|
|[39]|Start command|This event is true if the drive is started (either via digital input,<br>fieldbus, or other).|
|[40]|Drive stopped|This event is true if the drive is stopped or coasted (either via<br>digital input, fieldbus, or other).|
|[41]|Reset trip|This event is true if the drive is tripped (but not trip locked) and<br>[_Reset_] is pressed.|
|[42]|Auto-reset trip|This event is true if the drive is tripped (but not trip locked) and an<br>automatic reset is issued.|
|[43]|OK key|This event is true if [_OK_] is pressed.|
|[44]|Reset key|This event is true if [_Reset_] is pressed.|
|[45]|Left key|This event is true if [◄] is pressed.|
|[46]|Right key|The event is true if [►] is pressed.|
|[47]|Up key|The event is true if [▲] is pressed.|
|[48]|Down key|The event is true if [▼] is pressed.|
|[50]|Comparator 4|Use the result of comparator 4 in the logic rule.|
|[51]|Comparator 5|Use the result of comparator 5 in the logic rule.|
|[60]|Logic rule 4|Use the result of logic rule 4 in the logic rule.|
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

![](../../_img/p0302-02.png){width=701px}

<span id="page-303"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[125]|Digital input x46/1||
|[126]|Digital input x46/3||
|[127]|Digital input x46/5||
|[128]|Digital input x46/7||
|[129]|Digital input x46/9||
|]130]|Digital input x46/11||
|[131]|Digital input x46/13||
|[140]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If the_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[141]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|

<span id="page-304"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
