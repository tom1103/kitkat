# 5.7.3 5-3* Digital Outputs

Parameters for configuring the output functions for the output terminals. The 2 solid-state digital outputs are common for terminals 27 and 29. Set the I/O function for terminal 27 in parameter 5-01 Terminal 27 Mode and set the I/O function for terminal 29 in parameter 5-02 Terminal 29 Mode.

**NOTE:** These parameters cannot be adjusted while the motor is running.

## 5-30 Terminal 27 Digital Output

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function from the available digital output range.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation|Default for all digital outputs and relay outputs.|
|[1]|Control ready|The control board receives supply voltage.|
|[2]|Drive ready|The drive is ready for operation and applies a supply signal on the<br>control board.|
|[3]|Drive rdy/rem ctrl|The drive is ready for operation and is in auto-on mode.|
|[4]|Standby/no warning|The drive is ready for operation. No start or stop command has<br>been given (start/disable). There are no warnings.|
|[5]|Running|The motor is running.|
|[6]|Running/no warning|The output speed is higher than the speed set in parameter1-81<br>Min Speed for Function at Stop. The motor is running and there<br>are no warnings.|
|[8]|Run on ref/no warn|The motor runs at reference speed.|
|[9]|Alarm|An alarm activates the output. There are no warnings.|
|[10]|Alarm or warning|An alarm or warning activates the output.|
|[11]|At torque limit|The torque limit set in parameter4-16 Torque Limit Motor Mode<br>has been exceeded.|
|[12]|Out of current range|The motor current is outside the range set in parameter4-18<br>Current Limit.|
|[13]|Below current, low|The motor current is lower than the setting in parameter4-50<br>Warning Current Low.|
|[14]|Above current, high|The motor current is higher than the setting in parameter4-51<br>Warning Current High.|
|[15]|Out of speed range|The output speed is outside the ranges set in parameter4-52<br>Warning Speed Lowand parameter4-53 Warning Speed High.|
|[16]|Below speed, low|The output speed is lower than the setting in parameter4-52<br>Warning Speed Low.|

<span id="page-163"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[17]|Above speed, high|The output speed is higher than the setting in parameter4-53<br>Warning Speed High.|
|[18]|Out of feedb. range|Feedback is outside the ranges set in parameter4-56 Warning<br>Feedback Lowand parameter4-57 Warning Feedback High.|
|[19]|Below feedback, low|Feedback is below the limit set in parameter4-56 Warning<br>Feedback Low.|
|[20]|Above feedback, high|Feedback is above the limit set in parameter4-57 Warning<br>Feedback High.|
|[21]|Thermal warning|The thermal warning turns on when the temperature exceeds the<br>limit in the motor, the drive, the brake resistor, or the thermistor.|
|[25]|Reverse|Reversing. Logic 1 = relay activated, 24 V DC when the motor<br>rotates clockwise. Logic 0 = relay not activated, no signal, when<br>the motor rotates counterclockwise.|
|[26]|Bus OK|Active communication (no timeout) via the serial communication<br>port.|
|[27]|Torque limit & stop|Used in performing a coast stop and in torque limit condition. If<br>the drive has received a stop signal and is at the torque limit, the<br>signal is logic 0.|
|[28]|Brake, no brake war|The brake is ready for operation and there are no warnings.|
|[29]|Brake ready, no fault|The brake is ready for operation and there are no faults.|
|[30]|Brake fault (IGBT)|The output is logic 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake<br>modules. Use the output/relay to cut out the mains voltage from<br>the drive.|
|[33]|Safe stop active|Indicates that the Safe Torque Off on terminal 37 has been<br>activated.|
|[35]|External interlock|The external interlock function has been activated via 1 of the<br>digital inputs.|
|[40]|Out of ref range|Active when the actual speed is outside the settings in parameter<br>4-52 Warning Speed Lowand parameter4-53 Warning Speed<br>High.|
|[41]|Below reference, low|Active when the actual speed is below the speed reference<br>setting.|
|[42]|Above ref, high|Active when the actual speed is above the speed reference<br>setting.|
|[45]|Bus ctrl.|Controls the output via bus. The state of the output is set in<br>parameter5-90 Digital & Relay Bus Control. If a bus timeout<br>occurs, the output state is retained.|
|[46]|Bus ctrl, 1 if timeout|Controls the output via bus. The state of the output is set in<br>parameter5-90 Digital & Relay Bus Control. If a bus timeout<br>occurs, the output state is set high (on).|
|[47]|Bus ctrl, 0 if timeout|Controls the output via bus. The state of the output is set in<br>parameter5-90 Digital & Relay Bus Control. If a bus timeout<br>occurs, the output state is set low (off).|

<span id="page-164"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[51]|MCO controlled|Active when a VLT® Advanced Cascade Controller MCO 102 or VLT®<br>Motion Control MCO 305 is connected. The output is controlled<br>from the option.|
|[55]|Pulse output||
|[59]|Remote,enable,no TW||
|[60]|Comparator 0|See parameter group13-1* Comparators. If comparator 0 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[61]|Comparator 1|See parameter group13-1* Comparators. If comparator 1 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[62]|Comparator 2|See parameter group13-1* Comparators. If comparator 2 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[63]|Comparator 3|See parameter group13-1* Comparators. If comparator 3 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[64]|Comparator 4|See parameter group13-1* Comparators. If comparator 4 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[65]|Comparator 5|See parameter group13-1* Comparators. If comparator 5 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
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

<span id="page-165"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[79]|Logic rule 9|See parameter group13-4* Logic Rules. If logic rule 9 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[80]|SL digital output A|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[38] Set digital out A highis<br>executed. The output goes low whenever the smart logic action<br>[32] Set digital out A lowis executed.|
|[81]|SL digital output B|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[39] Set digital out B highis<br>executed. The output goes low whenever the smart logic action<br>[33] Set digital out B lowis executed.|
|[82]|SL digital output C|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[40] Set digital out C highis<br>executed. The output goes low whenever the smart logic action<br>[34] Set digital out C lowis executed.|
|[83]|SL digital output D|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[41] Set digital out D highis<br>executed. The output goes low whenever the smart logic action<br>[35] Set digital out D lowis executed.|
|[84]|SL digital output E|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[42] Set digital out E highis<br>executed. The output goes low whenever the smart logic action<br>[36] Set digital out E lowis executed.|
|[85]|SL digital output F|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[43] Set digital out F highis<br>executed. The output goes low whenever the smart logic action<br>[37] Set digital out F lowis executed.|
|[90]|kWh counter pulse|Creates a pulse on the digital output every time the drive uses<br>1 kWh.|
|[120]|System on ref||
|[150]|CBM warning||
|[151]|ATEX ETR cur. alarm|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_Alarm 164 ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[152]|ATEX ETR freq. alarm|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_Alarm 166 ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[153]|ATEX ETR cur. warning|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_Alarm 163 ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[154]|ATEX ETR freq. warning|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_Alarm 165 ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[155]|Verifying flow||
|[160]|No alarm|The output is high when no alarm is present.|

<span id="page-166"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[161]|Running reverse|The output is high when the drive is running counterclockwise<br>(the logical product of the status bits running AND reverse).|
|[164]|Local ref active, not OFF||
|[165]|Local ref active|The output is high when parameter3-13 Reference Site=[2] Local<br>or when parameter3-13 Reference Site=[0] Linked to hand auto<br>at the same time as the LCP is in hand-on mode.|
|[166]|Remote ref active|The output is high when parameter3-13 Reference Siteis set to<br>[1] Remoteor[0] Linked to hand/autowhile the LCP is in auto-on<br>mode.|
|[167]|Start command activ||
|||**NOTE:**All inverse stop/coast commands must be inactive.<br>The output is high when there is an active start command, for<br>example auto on, and a start command via digital input or bus is<br>active, or [_Hand On_].|
|[168]|Hand mode|The output is high when the drive is in hand-on mode (as<br>indicated by the indicator light above [_Hand On_]).|
|[169]|Auto mode|The output is high when the drive is in auto-on mode (as indicated<br>by the indicator light above [_Auto On_]).|
|[173]|10Wh counter pulse||
|[178]|RS Flipflops 8||
|[179]|RS flipflops 9||
|[180]|Clock fault|The clock function has been reset to default (2000-01-01) because<br>of a power failure.|
|[181]|Prev. Maintenance|One or more preventive maintenance events programmed in<br>parameter23-10 Maintenance Itemhas passed the time for the<br>specified action in parameter23-11 Maintenance Action.|
|[182]|Deragging|Deragging is active.|
|[183]|Pre/post lube||
|[188]|AHF Capacitor Connect|See parameter5-80 AHF Cap Reconnect Delay.|
|[189]|External Fan Control|External fan control is active.|
|[190]|No-flow|A no-flow situation or minimum speed situation has been<br>detected if enabled in parameter22-21 Low Power Detection.|
|[191]|Dry pump|A dry-pump condition has been detected. Enable this function in<br>parameter22-26 Dry Pump Function.|
|[192]|End of curve|Active when an end-of-curve condition is present.|
|[193]|Sleep mode|The drive/system has entered sleep mode. See parameter group<br>22-4* Sleep Mode.|
|[194]|Broken belt|A broken-belt condition has been detected. Enable this function in<br>parameter22-60 Broken Belt Function.|

<span id="page-167"></span>

![](../../_img/p0167-01.png){width=703px}

*Figure 57: Bypass Valve Control Principle*

<span id="page-168"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[201]|Pump 1 running|One or more of the pumps controlled by the cascade controller<br>are running. The function also depends on the setting in<br>parameter25-05 Fixed Lead Pump. If set to[0] No, Pump 1 refers<br>to the pump controlled by relay1, and so on. If set to[1] Yes, Pump<br>1 refers to the pump controlled by the drive only (without any of<br>the built-in relays involved) and Pump 2 to the pump controlled<br>by relay1.|
|[202]|Pump 2 running|See[201] Pump 1 running.|
|[203]|Pump 3 running|See[201] Pump 1 running.|
|[204]|Pump 4 running|See[201] Pump 1 running.|
|[205]|Pump 5 running|See[201] Pump 1 running.|
|[206]|Pump 6 running|See[201] Pump 1 running.|
|[207]|Pump 7 running|See[201] Pump 1 running.|
|[208]|Pump 8 running|See[201] Pump 1 running.|
|[209]|Pump 9 running|See[201] Pump 1 running.|
|[236]|Ext. CL 1 on ref||
|[237]|Ext. CL 2 on ref||
|[238]|Ext. CL 3 on ref||
|[240]|RS flipflop 0|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[241]|RS flipflop 1|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[242]|RS flipflop 2|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[243]|RS flipflop 3|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[244]|RS flipflop 4|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[245]|RS flipflop 5|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[246]|RS flipflop 6|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[247]|RS flipflop 7|See parameter13-15 RS-FF Operand Sand parameter13-16 RS-FF<br>Operand R.|
|[249]|Emcy m. OPR unexpected|Emergency mode input or safe stop is not operating as expected,<br>for example, live zero monitoring on an analog input is activated.|
|[250]|Emcy mode limits|During emergency mode operation, 1 of the critical alarms has<br>been activated and suppressed by emergency mode. This may<br>lead to reduced drive performance and expected operation<br>lifetime before service is required.|
|[254]|Testing emcy mode|Emergency mode is activated in a special test mode where the<br>drive stops on all alarms.|

<span id="page-169"></span>

**Table 31: Pumps Controlled by the Cascade Controller**

|**Setting in parameter group**5-3* Digital|**Setting in parameter**25-05 Fixed|Lead Pump|
|---|---|---|
|Outputs|||
||[0] No|[1] Yes|
|[201] Pump 1 running|Controlled by relay1|Controlled by drive|
|[202] Pump 2 running|Controlled by relay2|Controlled by relay1|
|[203] Pump 3 running|–|Controlled by relay2|

## 5-31 Terminal 29 Digital Output

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The options for this parameter are the same as those listed for parameter 5-30 Terminal 27 Digital Output.

## 5-32 Term X30/6 Digi Out (MCB 101)

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is active when option module VLT® General Purpose I/O MCB 101 is mounted in the drive. The options for this parameter are the same as those listed for parameter 5-30 Terminal 27 Digital Output.

## 5-33 Term X30/7 Digi Out (MCB 101)

|**Default value:**|Size related|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is active when option module VLT® General Purpose I/O MCB 101 is mounted in the drive. The options for this parameter are the same as those listed for parameter 5-30 Terminal 27 Digital Output.
