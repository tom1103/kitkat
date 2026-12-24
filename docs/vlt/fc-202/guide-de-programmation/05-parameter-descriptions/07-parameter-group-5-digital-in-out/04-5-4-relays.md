# 5.7.4 5-4* Relays

Parameters for configuring the timing and the output functions for the relays.

## 5-40 Function Relays

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select options to define the function of the relays. The selection of each mechanical relay is realized in an array parameter.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation|All digital and relay outputs are by default set to No|
|||Operation.|
|[1]|Control ready|The control card is ready.|

<span id="page-170"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Drive ready|The drive is ready to operate. Mains and control<br>supplies are OK.|
|[3]|Drive rdy/rem ctrl|The drive is ready for operation and is in auto-on<br>mode.|
|[4]|Standby/no warning|The drive is ready for operation. No start or stop<br>command is given (start/disable). There are no<br>warnings.|
|[5]|Running|The motor is running, and shaft torque is present.|
|[6]|Running/no warning|Output speed is higher than the speed set in<br>parameter1-81 Min Speed for Function at Stop<br>[RPM]. The motor runs and there are no warnings.|
|[8]|Run on ref/no warn|The motor runs at reference speed. No warnings.|
|[9]|Alarm|An alarm activates the output. No warnings.|
|[10]|Alarm or warning|An alarm or a warning activates the output.|
|[11]|At torque limit|The torque limit set in parameter4-16 Torque<br>Limit Motor Modeor parameter4-17 Torque Limit<br>Generator Modehas been exceeded.|
|[12]|Out of current range|The motor current is outside the range set in<br>parameter4-18 Current Limit.|
|[13]|Below current, low|The motor current is lower than set in parameter<br>4-50 Warning Current Low.|
|[14]|Above current, high|The motor current is higher than set in parameter<br>4-51 Warning Current High.|
|[15]|Out of speed range|Output speed/frequency is outside the frequency<br>range set in parameter4-52 Warning Speed Lowand<br>parameter4-53 Warning Speed High.|
|[16]|Below speed, low|Output speed is lower than the setting in parameter<br>4-52 Warning Speed Low.|
|[17]|Above speed, high|Output speed is higher than the setting in<br>parameter4-53 Warning Speed High.|
|[18]|Out of feedb. range|Feedback is outside the range set in parameter<br>4-56 Warning Feedback Lowand parameter4-57<br>Warning Feedback High.|
|[19]|Below feedback, low|Feedback is below the limit set in parameter4-56<br>Warning Feedback Low.|
|[20]|Above feedback, high|Feedback is above the limit set in parameter4-57<br>Warning Feedback High.|
|[21]|Thermal warning|Thermal warning turns on when the temperature<br>exceeds the limit either in motor, drive, brake<br>resistor, or connected thermistor.|
|[25]|Reverse|The motor runs (or is ready to run) clockwise when<br>logic = 0 and counterclockwise when logic = 1. The<br>output changes as soon as the reversing signal is<br>applied.|

<span id="page-171"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[26]|Bus OK|Active communication (no timeout) via the serial<br>communication port.|
|[27]|Torque limit & stop|Use for performing a coasted stop in a torque limit<br>condition. If the drive has received a stop signal and<br>is in torque limit, the signal is logic 0.|
|[28]|Brake, no brake war|Brake is active and there are no warnings.|
|[29]|Brake ready, no fault|Brake is ready for operation and there are no faults.|
|[30]|Brake fault (IGBT)|Output is logic 1 when the brake IGBT is short-<br>circuited. Use this function to protect the drive if<br>there is a fault on the brake module. Use the digital<br>output/relay to cut out the main voltage from the<br>drive.|
|[33]|Safe stop active|Indicates that the Safe Torque Off on terminal 37 has<br>been activated.|
|[35]|External interlock|The external interlock function has been activated<br>via 1 of the digital inputs.|
|[36]|Control word bit 11|Activate relay 1 by control word from fieldbus.<br>No other functional impact in the drive. Typical<br>application: Controlling auxiliary device from<br>fieldbus. The function is valid when[0] FC profilein<br>parameter8-10 Control Word Profileis selected.|
|[37]|Control word bit 12|Activate relay 2 by control word from fieldbus.<br>No other functional impact in the drive. Typical<br>application: Controlling auxiliary device from<br>fieldbus. The function is valid when[0] FC profilein<br>parameter8-10 Control Word Profileis selected.|
|[40]|Out of ref range|Active when the actual speed is outside the settings<br>in parameter4-52 Warning Speed Lowto parameter<br>4-55 Warning Reference High.|
|[41]|Below reference, low|Active when the actual speed is below speed<br>reference setting.|
|[42]|Above ref, high|Active when actual speed is above speed reference<br>setting.|
|[45]|Bus ctrl.|Controls digital output/relay via bus. The state of the<br>output is set in parameter5-90 Digital and Relay Bus<br>Control. The output state is retained in the event of a<br>bus timeout.|
|[46]|Bus ctrl, 1 if timeout|Controls output via bus. The state of the output is<br>set in parameter5-90 Digital and Relay Bus Control.<br>If a bus timeout occurs, the output state is set high<br>(on).|
|[47]|Bus ctrl, 0 if timeout|Controls output via bus. The state of the output is<br>set in parameter5-90 Digital and Relay Bus Control.<br>If a bus timeout occurs, the output state is set low<br>(off).|

<span id="page-172"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[51]|MCO controlled||
|[59]|Remote, enable, no TW||
|[60]|Comparator 0|See parameter group13-1* Comparators. If<br>comparator 0 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[61]|Comparator 1|See parameter group13-1* Comparators. If<br>comparator 1 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[62]|Comparator 2|See parameter group13-1* Comparators. If<br>comparator 2 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[63]|Comparator 3|See parameter group13-1* Comparators. If<br>comparator 3 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[64]|Comparator 4|See parameter group13-1* Comparators. If<br>comparator 4 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[65]|Comparator 5|See parameter group13-1* Comparators. If<br>comparator 5 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[66]|Comparator 6|See parameter group13-1* Comparators. If<br>comparator 6 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[67]|Comparator 7|See parameter group13-1* Comparators. If<br>comparator 7 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[68]|Comparator 8|See parameter group13-1* Comparators. If<br>comparator 8 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[69]|Comparator 9|See parameter group13-1* Comparators. If<br>comparator 9 in SLC is true, the output goes high.<br>Otherwise, it is low.|
|[70]|Logic rule 0|See parameter group13-4* Logic Rules. If logic rule<br>0 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[71]|Logic rule 1|See parameter group13-4* Logic Rules. If logic rule<br>1 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[72]|Logic rule 2|See parameter group13-4* Logic Rules. If logic rule<br>2 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[73]|Logic rule 3|See parameter group13-4* Logic Rules. If logic rule<br>3 in SLC is true, the output goes high. Otherwise, it is<br>low.|

![](../../_img/p0172-02.png){width=702px}

<span id="page-173"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[74]|Logic rule 4|See parameter group13-4* Logic Rules. If logic rule<br>4 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[75]|Logic rule 5|See parameter group13-4* Logic Rules. If logic rule<br>5 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[76]|Logic rule 6|See parameter group13-4* Logic Rules. If logic rule<br>6 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[77]|Logic rule 7|See parameter group13-4* Logic Rules. If logic rule<br>7 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[78]|Logic rule 8|See parameter group13-4* Logic Rules. If logic rule<br>8 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[79]|Logic rule 9|See parameter group13-4* Logic Rules. If logic rule<br>9 in SLC is true, the output goes high. Otherwise, it is<br>low.|
|[80]|SL digital output A|See parameter13-52 SL Controller Action. Output<br>A is low on smart logic action[32] Set digital out A<br>low. Output A is high on smart logic action[38] Set<br>digital out A high.|
|[81]|SL digital output B|See parameter13-52 SL Controller Action. Output B<br>is low on smart logic action[33] Set digital out B low.<br>Output B is high on smart logic action[39] Set digital<br>out B high.|
|[82]|SL digital output C|See parameter13-52 SL Controller Action. Output<br>C is low on smart logic action[34] Set digital out C<br>low. Output C is high on smart logic action[40] Set<br>digital out C high.|
|[83]|SL digital output D|See parameter13-52 SL Controller Action. Output<br>D is low on smart logic action[35] Set digital out D<br>low. Output D is high on smart logic action[41] Set<br>digital out D high.|
|[84]|SL digital output E|See parameter13-52 SL Controller Action. Output E<br>is low on smart logic action[36] Set digital out E low.<br>Output E is high on smart logic action[42] Set digital<br>out E high.|
|[85]|SL digital output F|See parameter13-52 SL Controller Action. Output F<br>is low on smart logic action[37] Set digital out F low.<br>Output F is high on smart logic action[43] Set digital<br>out F high.|
|[150]|CBM warning||

<span id="page-174"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[151]|ATEX ETR cur. alarm|Selectable if parameter1-90 Motor Thermal<br>Protectionis set to[20] ATEX ETRor[21] Advanced<br>ETR. If_alarm 164, ATEX ETR cur.lim.alarm_is active, the<br>output is 1.|
|[152]|ATEX ETR freq. alarm|Selectable if parameter1-90 Motor Thermal<br>Protectionis set to[20] ATEX ETRor[21] Advanced<br>ETR. If_alarm 166, ATEX ETR freq.lim.alarm_is active,<br>the output is 1.|
|[153]|ATEX ETR cur. warning|Selectable if parameter1-90 Motor Thermal<br>Protectionis set to[20] ATEX ETRor[21] Advanced<br>ETR. If_alarm 163, ATEX ETR cur.lim.warning_is active,<br>the output is 1.|
|[154]|ATEX ETR freq. warning|Selectable if parameter1-90 Motor Thermal<br>Protectionis set to[20] ATEX ETRor[21] Advanced<br>ETR. If_warning 165, ATEX ETR freq.lim.warning_is<br>active, the output is 1.|
|[155]|Verifying flow||
|[160]|No alarm|The output is high when no alarm is present.|
|[161]|Running reverse|The output is high when the drive is running<br>counterclockwise (the logical product of the status<br>bits running AND reverse).|
|[164]|Local ref active, not OFF||
|[165]|Local ref active|The output is high when parameter3-13 Reference<br>Siteis set to[2] Localor when parameter3-13<br>Reference Siteis set to[0] Linked to hand/autoat the<br>same time as the LCP is in hand-on mode.|
|[166]|Remote ref active|The output is high when parameter3-13 Reference<br>Siteis set to[1] Remoteor[0] Linked to hand/auto<br>while the LCP is in auto-on mode.|
|[167]|Start command activ|The output is high when there is an active start<br>command (via digital input, bus connection, [_Hand_<br>_On_], or [_Auto On_]), and no stop command is active.|
|[168]|Hand/Off|The output is high when the drive is in hand-on<br>mode (as indicated by the LED light above [_Hand_<br>_On_]).|
|[169]|Auto mode|The output is high when the drive is in auto-on<br>mode (as indicated by the LED light above [_Auto_<br>_On_]).|
|[173]|10Wh counter pulse||
|[178]|RS flipflop 8||
|[179]|RS flipflop 9||
|[180]|Clock fault|The clock function has been reset to default<br>(2000-01-01) because of a power failure.|

<span id="page-175"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[181]|Prev. maintenance|One or more of the preventive maintenance events|
|||programmed in parameter23-10 Maintenance<br>Itemhas passed the time for the specified action in<br>parameter23-22 Maintenance Action.|
|[183]|Pre/post lube||
|[188]|AHF capacitor connect||
|[189]|External fan control|The internal logics for internal fan control is<br>transferred to this output to make it possible to<br>control an external fan (relevant for hp duct cooling).|
|[190]|No-flow||
|[191]|Dry pump||
|[192]|End of curve||
|[193]|Sleep mode|The drive/system has entered sleep mode. See<br>parameter group22-4* Sleep Mode.|
|[194]|Broken belt|A broken-belt condition has been detected. Enable<br>this function in parameter22-60 Broken Belt<br>Function.|
|[195]|Bypass valve control||
|[196]|Fire mode|The drive operates in fire mode. See parameter<br>group24-0* Fire Mode.|
|[197]|Fire mode was act.|The drive has been operating in fire mode. In<br>software version 7.2X, this output is only active 1<br>min after fire mode is stopped. See parameter group<br>24-0* Fire Mode.|
|[198]|Drive bypass|To be used as signal for activating an external<br>electromechanical bypass, switching the motor<br>direct on line. See parameter group24-1* Drive<br>Bypass.|
|||**NOTICE**|
|||**LOSS OF CERTIFICATION**|
|||If enabling the drive bypass function, the<br>drive is no longer certified for using the Safe<br>Torque Off in versions where included.|
|[199]|Pipe filling||
|[211]|Cascade pump 1||
|[212]|Cascade pump 2||
|[213]|Cascade pump 3||
|[214]|Cascade pump 4||
|[215]|Cascade pump 5||
|[216]|Cascade pump 6||
|[217]|Cascade pump 7||

<span id="page-176"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[218]|Cascade pump 8||
|[219]|Cascade pump 9||
|[230]|Ext. cascade ctrl||
|[236]|Ext. CL 1 on ref||
|[237]|Ext. CL 2 on ref||
|[238]|Ext. CL 3 on ref||
|[240]|RS flipflop 0|See parame|
|[241]|RS flipflop 1|See parame|
|[242]|RS flipflop 2|See parame|
|[243]|RS flipflop 3|See parame|
|[244]|RS flipflop 4|See parame|
|[245]|RS flipflop 5|See parame|
|[246]|RS flipflop 6|See parame|
|[247]|RS flipflop 7|See parame|

See parameter group 13-1* Comparators. See parameter group 13-1* Comparators. See parameter group 13-1* Comparators. See parameter group 13-1* Comparators. See parameter group 13-1* Comparators. See parameter group 13-1* Comparators. See parameter group 13-1* Comparators. See parameter group 13-1* Comparators.

### 5-41 On Delay, Relay

![](../../_img/p0176-04.png){width=703px}

Enter the delay of the relay cut-in time. Select 1 of 2 internal mechanical relays in an array function. See parameter 5-40 Function Relay for details.

![](../../_img/p0176-06.png){width=683px}

**Figure 58: On Delay, Relay**

### 5-42 Off Delay, Relay

|**Default value:**|0.01 s|**Parameter type:**|Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../../_img/p0176-10.png){width=701px}

<span id="page-177"></span>

Enter the delay of the relay cutout time. Select 1 of 2 internal mechanical relays in an array function. See parameter 5-40 Function Relay for details. If the selected event condition changes before a delay timer expires, the relay output is unaffected.

![](../../_img/p0177-02.png){width=682px}

**Figure 59: Off Delay, Relay**

If the selected event condition changes before the on delay or off delay timer expires, the relay output is unaffected.
