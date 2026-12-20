# 6.7.3 5-3* Digital Outputs

NOTE:

The following parameter is only available in FC 302:

l Parameter 5-31 Terminal 29 Digital Output

The 2 solid-state digital outputs are common for terminals 27 and 29. Set the I/O function for terminal 27 in parameter 5-01 Terminal 27 Mode, and set the I/O function for terminal 29 in parameter 5-02 Terminal 29 Mode.

NOTE: These parameters cannot be adjusted while the motor is running.

<span id="page-232"></span>

**Table 33: Digital Outputs, Function Descriptions - 1**

|**Option**||**Function**|
|---|---|---|
|[0]|No operation|Default for all digital outputs and relay outputs.|
|[1]|Control ready|The control card is ready.|
|[2]|Drive ready|The drive is ready for operation and applies a supply signal on the<br>control card.|
|[3]|Drive rdy/rem ctrl|The drive is ready for operation and is in auto-on mode.|
|[4]|Enable/no warning|Ready for operation. No start or stop command has been given<br>(start/disable). No warnings are active.|
|[5]|Running|The motor runs, and shaft torque is present.|
|[6]|Running/no warning|The output speed is higher than the speed set in parameter1-81<br>Min Speed for Function at Stop [RPM]. The motor runs and there<br>are no warnings.|
|[7]|Run in range/no warn|The motor runs within the programmed current and speed ranges<br>set in parameter4-50 Warning Current Lowto parameter4-53<br>Warning Speed High. There are no warnings.|
|[8]|Run on ref/no warn|The motor runs at reference speed. There are no warnings.|
|[9]|Alarm|An alarm activates the output. There are no warnings.|
|[10]|Alarm or warning|An alarm or warning activates the output.|
|[11]|At torque limit|The torque limit set in parameter4-16 Torque Limit Motor Modeor<br>parameter4-17 Torque Limit Generator Modehas been exceeded.|
|[12]|Out of current range|The motor current is outside the range set in parameter4-18<br>Current Limit.|
|[13]|Below current, low|The motor current is lower than set in parameter4-50 Warning<br>Curent Low.|
|[14]|Above current, high|The motor current is higher than set in parameter4-51 Warning<br>Current High.|
|[15]|Out of speed range|The output frequency is outside the frequency range set in pa-<br>rameter4-52 Warning Speed Lowand parameter4-53 Warning<br>Speed High.|
|[16]|Below speed, low|Output speed is lower than the setting in parameter4-52 Warning<br>Speed Low.|
|[17]|Above speed, high|The output speed is higher than the setting inparameter 4-53<br>Warning Speed High.|
|[18]|Out of feedb. range|Feedback is below the limit set in parameter4-56 Warning<br>Feedback Lowand parameter4-57 Warning Feedback High.|
|[19]|Below feedback, low|Feedback is below the limit set in parameter4-56 Warning<br>Feedback Low.|
|[20]|Above feedback, high|Feedback is above the limit set in parameter4-57 Warning<br>Feedback High.|
|[21]|Thermal warning|The thermal warning turns on when the temperature exceeds the<br>limit in the motor, the drive, the brake resistor, or the thermistor.|
|[22]|Ready, no thermal W|The drive is ready for operation, and there is no overtemperature<br>warning.|

<span id="page-233"></span>

|**Option**||**Function**|
|---|---|---|
|[23]|Remote, ready, no TW|The drive is ready for operation and is in auto-on mode. There is<br>no overtemperature warning.|
|[24]|Ready, voltage OK|The drive is ready for operation and the mains voltage is within<br>the specified voltage range.|
|[25]|Reverse|The motor runs (or is ready to run) clockwise when logic = 0 and<br>runs counterclockwise when logic = 1. The output changes when<br>the reversing signal is applied.|
|[26]|Bus OK|Active communication (no timeout) via the serial communication<br>port.|
|[27]|Torque limit & stop|Used for coast stop and in torque limit conditions. If the drive has<br>received a stop signal and is at the torque limit, the signal is logic<br>0.|
|[28]|Brake, no brake war|Brake is active, and there are no warnings.|
|[29]|Brake ready, no fault|Brake is ready for operation and there are no faults.|
|[30]|Brake fault (IGBT)|Output is logic 1 when the brake IGBT is short-circuited. Use this<br>function to protect the drive if there is a fault on the brake mod-<br>ules. To cut out the main voltage from the drive, use the out-<br>put/relay.|
|[31]|Relay 123|Relay is activated when[0] Control Wordis selected in parameter<br>group8-** Communications and Options.|
|[32]|Mech brake ctrl|Enables control of an external mechanical brake. For more infor-<br>mation on mechanical brake control, refer to the drive-specific de-<br>sign guide.|
|[33]|Safe stop active|Indicates that the Safe Torque Off on terminal 37 is activated.|
|[35]|External interlock|The external interlock has been activated via 1 of the digital in-<br>puts.|
|[38]|Motor feedback error||
|[39]|Tracking Error||
|[40]|Out of ref range|Active when the actual speed is outside settings in parameter4-52<br>Warning Speed Lowand in parameter4-55 Warning Reference<br>High.|
|[41]|Below reference, low|Active when the actual speed is below speed reference setting.|
|[42]|Above ref, high|Active when the actual speed is above speed reference setting.|
|[43]|Extended PID limit||
|[45]|Bus ctrl.|Controls output via bus. The state of the output is set in parame-<br>ter5-90 Digital & Relay Bus Control. If a bus timeout occurs, the<br>output state is retained.|
|[46]|Bus ctrl, 1 if timeout|Controls output via bus. The state of the output is set in parame-<br>ter5-90 Digital & Relay Bus Control. If a bus timeout occurs, the<br>output state is set high (on).|

<span id="page-234"></span>

|**Option**||**Function**|
|---|---|---|
|[47]|Bus ctrl, 0 if timeout|Controls output via bus. The state of the output is set in parame-<br>ter5-90 Digital & Relay Bus Control. If a bus timeout occurs, the<br>output state is set low (off).|
|[50]|On reference|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Active when a VLT® Advanced Cascade Controller MCO 102 or VLT®<br>Motion Control MCO 305 is connected. The output is controlled<br>from the option.|
|[51]|MCO controlled|Active when a VLT® Advanced Cascade Controller MCO 102 or VLT®<br>Motion Control MCO 305 is connected. The output is controlled<br>from the option.|
|[54]|24V encoder sim|Digital outputs 27 and 29 simulate a single-signal HTL encoder.<br>Select source for the signal generation in parameter5-78 Term<br>27/29 Encoder Sim.|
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

<span id="page-235"></span>

|**Option**||**Function**|
|---|---|---|
|[73]|Logic rule 3|See parameter group13-4* Logic Rules. If logic rule 3 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[74]|Logic rule 4|See parameter group13-4* Logic Rules. If logic rule 4 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[75]|Logic rule 5|See parameter group13-4* Logic Rules. If logic rule 5 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[76]|Logic rule 6|See parameter group13-4* Logic Rules. If logic rule 6 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[77]|Logic rule 7|See parameter group13-4* Logic Rules. If logic rule 7 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[78]|Logic rule 8|See parameter group13-4* Logic Rules. If logic rule 8 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[79]|Logic rule 9|See parameter group13-4* Logic Rules. If logic rule 9 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[80]|SL digital output A|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[38] Set dig. out. A highis exe-<br>cuted. The output goes low whenever the smart logic action[32]<br>Set dig. out. A lowis executed.|
|[81]|SL digital output B|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[39] Set dig. out. B highis exe-<br>cuted. The output goes low whenever the smart logic action[33]<br>Set dig. out. B lowis executed.|
|[82]|SL digital output C|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[40] Set dig. out. C highis exe-<br>cuted. The output goes low whenever the smart logic action[34]<br>Set dig. out. C lowis executed.|
|[83]|SL digital output D|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[41] Set dig. out. D highis exe-<br>cuted. The output goes low whenever the smart logic action[35]<br>Set dig. out. D lowis executed.|
|[84]|SL digital output E|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[42] Set dig. out. E highis exe-<br>cuted. The output goes low whenever the smart logic action[36]<br>Set dig. out. E lowis executed.|
|[85]|SL digital output F|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[43] Set dig. out. F highis exe-<br>cuted. The output goes low whenever the smart logic action[37]<br>Set dig. out. F lowis executed.|
|[90]|kWh counter pulse|Sends a pulse (200 ms pulse width) to the output terminal when-<br>ever kWh counter changes (parameter15-02 kWh Counter).|
|[96]|Reverse after ramp|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|

<span id="page-236"></span>

|**Option**||**Function**|
|---|---|---|
|[98]|Virtual master dir.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|||A virtual master signal that controls the rotation direction of fol-<br>lowers.|
|[100]|Digi. CAM switch A|NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 or newer.|
|[101]|Digi. CAM sw. A inv|NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 or newer.|
|[102]|Digi. CAM switch B|NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 or newer.|
|[103]|Digi. CAM sw. B inv|NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 or newer.|
|[120]|Local ref active|Output is high when parameter3-13 Reference Site=[2] Local.|

### Table 34: Local Reference Active

|**Reference site set in parameter**3-13|**Local reference active [120]**|**Remote reference active [121]**|
|---|---|---|
|Reference Site|||
|Reference site: Local parameter3-13|1|0|
|Reference Site|||
|Reference site: Remote parameter3-13|0|1|
|Reference Site|||
|Reference site: Linked to Hand/ Auto|–|–|
|Hand|1|0|
|Hand⇒off|1|0|
|Auto⇒off|0|0|
|Auto|0|1|

**Table 35: 5-30 Digital Outputs - 2**

|**Option**||**Function**|
|---|---|---|
|[121]|Remote ref active|Output is high when parameter3-13 Reference Site=[1] Remote<br>or[0] Linked to hand/autowhile the LCP is in auto-on mode. See<br>Table<br>34<br>.|
|[122]|No alarm|Output is high when no alarm is present.|
|[123]|Start command active|Output is high when there is an active start command (that is via|
|||digital input bus connection, hand-on, or auto-on), and no stop or|
|||start command is active.|

<span id="page-237"></span>

|**Option**||**Function**|
|---|---|---|
|[124]|Running reverse|Output is high when the drive runs counterclockwise (the logical<br>product of the status bits running AND reverse).|
|[125]|Drive in hand mode|Output is high when the drive is in hand-on mode (as indicated by<br>the LED light above [Hand On]).|
|[126]|Drive in auto mode|Output is high when the drive is in auto-on mode (as indicated by<br>the LED light above [Auto On]).|
|[150]|CBM warning||
|[151]|ATEX ETR cur. alarm|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_Alarm 164 ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[152]|ATEX ETR freq. alarm|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_Alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[153]|ATEX ETR cur. warning|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_Alarm 163 ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[154]|ATEX ETR freq. warning|Selectable if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_Warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[173]|10Wh counter pulse||
|[178]|RS Flipflop 8||
|[179]|RS Flipflop 9||
|[180]|Clock fault|The clock fault has been reset to default (2000-01-01) because of a<br>power failure.|
|[181]|Prev. maintenance|One or more preventive maintenance events programmed in pa-<br>rameter23-10 Maintenance Itemhas passed the time for the spec-<br>ified action in parameter23-11 Maintenance Action.|
|[188]|AHF capacitor connect|The capacitors are turned on at 20% (hysteresis of 50% gives an<br>interval of 10–30%). The capacitors are disconnected below 10%.<br>The off delay is 10 s and restarts if the nominal power goes above<br>10% during the delay. Parameter5-80 AHF Cap Reconnect Delayis<br>used to guarantee a minimum off time for the capacitors.|
|[189]|External fan control|The internal logics for the internal fan control is transferred to this<br>output to make it possible to control an external fan (relevant for<br>hp duct cooling).|
|[190]|Safe function active||
|[191]|Safe opt. reset req.||
|[192]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[193]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[194]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[195]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[196]|RS Flipflop 4|See parameter group13-1* Comparators.|

<span id="page-238"></span>

|**Option**||**Function**|
|---|---|---|
|[197]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[198]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[199]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[210]|Pos. set. acknowledge||
|[221]|IGBT cooling|Use this option for handling the overcurrent trips. When the drive<br>detects an overcurrent condition, it shows_alarm 13, Overcurrent_<br>and triggers a reset. If the overcurrent condition occurs for the 3rd<br>time in a row, the drive shows_alarm 13, Overcurrent_and initiates a<br>3-minute delay before the next reset.|
|[222]|Homing OK|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Homing is completed with the selected homing function in para-<br>meter17-80 Homing Function.|
|[223]|On target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Positioning is completed and the on-target signal is sent when<br>the actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position limit|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position error||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>The target position is reached in touch probe position mode.|
|[227]|Touch activated||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|

<span id="page-239"></span>

|**Option**||**Function**|
|---|---|---|
|[228]|Touch sensor found||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||The touch sensor has been detected.|
|[229]|Vir. master on ref.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.<br>The virtual master is running on the set reference.|
|[231]|In power lim. mot.||
|[232]|In power lim. gen.||
|[233]|In power limit||
|[234]|PE power off||
|[246]|Emcy mode was act.|The drive has been operating in emergency mode.|
|[247]|Emergency mode|The drive is operating in emergency mode. See parameter group<br>24-0* Emergency Mode.|
|[249]|Emcy m. OPR unexpected|Emergency mode input or safe stop is not operating as expected,<br>for example, live zero monitoring on an analog input is activated.|
|[250]|Emcy mode limits|During emergency mode operation, 1 of the critical alarms has<br>been activated and suppressed by emergency mode. This may<br>lead to reduced drive performance and expected operation life-<br>time before service is required.|
|[254]|Testing emcy mode|Emergency mode is activated in a special test mode where the<br>drive stops on all alarms.|

## 5-30 Terminal 27 Digital Output

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function from the available digital output range and the additional options [60] Counter A (up), [61] Counter A (down), [63] Counter B (up), and [64] Counter B (down). Counters are used in smart logic control functions. All functions are described in Table 33 and <u>Table 35.</u>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation||
|[1]|Control ready||
|[2]|Drive ready||
|[3]|Coast and reset inv||
|[4]|Enable/no warning||
|[5]|Running||
|[6]|Running/no warning||

![](../../_img/p0239-07.png){width=720px}

<span id="page-240"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[7]|Run in range/no warn||
|[8]|Run on ref/no warn||
|[9]|Alarm||
|[10]|Alarm or warning||
|[11]|At torque limit||
|[12]|Out of current range||
|[13]|Below current, low||
|[14]|Above current, high||
|[15]|Out of speed range||
|[16]|Below speed, low||
|[17]|Above speed, high||
|[18]|Out of feedb. range||
|[19]|Below feedback, low||
|[20]|Above feedback, high||
|[21]|Thermal warning||
|[22]|Ready,no thermal W||
|[23]|Remote,ready, no TW||
|[24]|Ready, Voltage OK||
|[25]|Reverse||
|[26]|Bus OK||
|[27]|Torque limit & stop||
|[28]|Brake, no brake war||
|[29]|Brake ready, no fault||
|[30]|Brake fault (IGBT)||
|[31]|Relay 123||
|[32]|Mech brake ctrl||
|[33]|Safe stop active||
|[35]|External interlock||
|[38]|Motor feedback error||
|[39]|Tracking error||
|[40]|Out of ref range||
|[41]|Below reference, low||
|[42]|Above ref, high||
|[43]|Extended PID Limit||
|[45]|Bus ctrl.||
|[46]|Bus ctrl, 1 if timeout||
|[47]|Bus ctrl, 0 if timeout||

<span id="page-241"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[50]|On reference||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[51]|MCO controlled||
|[54]|24V Encoder Sim||
|[55]|Pulse output||
|[59]|Actual position 4–20mA||
|[60]|Comparator 0||
|[61]|Comparator 1||
|[62]|Comparator 2||
|[63]|Comparator 3||
|[64]|Comparator 4||
|[65]|Comparator 5||
|[66]|Comparator 6||
|[67]|Comparator 7||
|[68]|Comparator 8||
|[69]|Comparator 9||
|[70]|Logic rule 0||
|[71]|Logic rule 1||
|[72]|Logic rule 2||
|[73]|Logic rule 3||
|[74]|Logic rule 4||
|[75]|Logic rule 5||
|[76]|Logic rule 6||
|[77]|Logic rule 7||
|[78]|Logic rule 8||
|[79]|Logic rule 9||
|[80]|SL digital output A||
|[81]|SL digital output B||
|[82]|SL digital output C||
|[83]|SL digital output D||
|[84]|SL digital output E||
|[85]|SL digital output F||
|[90]|kWh counter pulse||
|[96]|Reverse after ramp||

![](../../_img/p0241-03.png){width=720px}

<span id="page-242"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[98]|Virtual master dir||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[100]|Digi. CAM switch A||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 and newer.|
|||Digital CAM switch A. See parameter group24-5* Digi. CAM<br>Switch Afor more details.|
|[101]|Digi. CAM sw. A inv.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 and newer.|
|||Digital CAM switch A inverted. See parameter group24-5* Digi.<br>CAM Switch Afor more details.|
|[102]|Digi CAM switch B||
||.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 and newer.|
|||Digital CAM switch B. See parameter group24-6* Digi. CAM Switch|
|||Bfor more details.|
|[103]|Digi. CAM sw B inv.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.95 or newer.|
|||Digital CAM switch B inverted. See parameter group24-6* Digi.<br>CAM Switch Bfor more details.|
|[120]|Local ref active||
|[121]|Remote ref active||
|[122]|No alarm||
|[123]|Start command activ||
|[124]|Running reverse||
|[125]|Drive in hand mode||
|[126]|Drive in auto mode||
|[150]|CBM warning||
|||NOTE:This option is only available in FC 302.|
|[151]|ATEX ETR cur. alarm||
|[152]|ATEX ETR freq. alarm||
|[153]|ATEX ETR cur. warning||
|[154]|ATEX ETR freq. warning||
|[173]|10Wh counter pulse||
|[178]|RS Flipflops 8||
|[179]|RS flipflops 9||
|[180]|Clock fault||
|[181]|Prev. Maintenance||

<span id="page-243"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control||
|[190]|Safe Function active||
|[191]|Safe Opt. Reset req.||
|[192]|RS Flipflop 0||
|[193]|RS Flipflop 1||
|[194]|RS Flipflop 2||
|[195]|RS Flipflop 3||
|[196]|RS Flipflop 4||
|[197]|RS Flipflop 5||
|[198]|RS Flipflop 6||
|[199]|RS Flipflop 7||
|[210]|Pos. set. acknowledge||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[221]|IGBT-cooling||
|[222]|Homing OK||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[223]|On target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[224]|Position limit|NOTE:This option is only available in software version 48.0X or<br>newer.|
|[225]|Position error||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[226]|Touch on target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[227]|Touch activated||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[228]|Touch sensor found|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|

<span id="page-244"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[229]|Vir. master on ref.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[231]|In Power Lim. Mot.||
|[232]|In Power Lim. Gen.||
|[233]|In Power Limit||
|[234]|PE power off||
|[246]|Emcy mode was act.||
|[247]|Emergency mode||
|[249]|Emcy m. OPR unexpected||
|[250]|Emcy mode limits||
|[254]|Testing emcy mode||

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
|**Option**|**Name**|**Description**||
|[0]|No operation|||
|[1]|Control ready|||
|[2]|Drive ready|||
|[3]|Coast and reset inv|||
|[4]|Enable/no warning|||

![](../../_img/p0244-10.png){width=701px}

<span id="page-245"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[5]|Running||
|[6]|Running/no warning||
|[7]|Run in range/no warn||
|[8]|Run on ref/no warn||
|[9]|Alarm||
|[10]|Alarm or warning||
|[11]|At torque limit||
|[12]|Out of current range||
|[13]|Below current, low||
|[14]|Above current, high||
|[15]|Out of speed range||
|[16]|Below speed, low||
|[17]|Above speed, high||
|[18]|Out of feedb. range||
|[19]|Below feedback, low||
|[20]|Above feedback, high||
|[21]|Thermal warning||
|[22]|Ready,no thermal W||
|[23]|Remote,ready, no TW||
|[24]|Ready, Voltage OK||
|[25]|Reverse||
|[26]|Bus OK||
|[27]|Torque limit & stop||
|[28]|Brake, no brake war||
|[29]|Brake ready, no fault||
|[30]|Brake fault (IGBT)||
|[31]|Relay 123||
|[32]|Mech brake ctrl||
|[33]|Safe stop active||
|[35]|External interlock||
|[38]|Motor feedback error||
|[39]|Tracking error||
|[40]|Out of ref range||
|[41]|Below reference, low||
|[42]|Above ref, high||
|[43]|Extended PID Limit||
|[45]|Bus ctrl.||

<span id="page-246"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[46]|Bus ctrl, 1 if timeout||
|[47]|Bus ctrl, 0 if timeout||
|[50]|On reference||
|||NOTE:This option is only available in FC 302 with IMC software<br>48.0X or newer.|
|[51]|MCO controlled||
|[59]|Actual position 4–20mA||
|[60]|Comparator 0||
|[61]|Comparator 1||
|[62]|Comparator 2||
|[63]|Comparator 3||
|[64]|Comparator 4||
|[65]|Comparator 5||
|[66]|Comparator 6||
|[67]|Comparator 7||
|[68]|Comparator 8||
|[69]|Comparator 9||
|[70]|Logic rule 0||
|[71]|Logic rule 1||
|[72]|Logic rule 2||
|[73]|Logic rule 3||
|[74]|Logic rule 4||
|[75]|Logic rule 5||
|[76]|Logic rule 6||
|[77]|Logic rule 7||
|[78]|Logic rule 8||
|[79]|Logic rule 9||
|[80]|SL digital output A||
|[81]|SL digital output B||
|[82]|SL digital output C||
|[83]|SL digital output D||
|[84]|SL digital output E||
|[85]|SL digital output F||
|[90]|kWh counter pulse||
|[96]|Reverse after ramp||

NOTE: This option is only available in FC 302 with IMC software 48.1X or newer.

![](../../_img/p0246-03.png){width=701px}

<span id="page-247"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[98]|Virtual master dir||
|||NOTE:This option is only available in FC 302 with IMC software<br>48.1X or newer.|
|[120]|Local ref active||
|[121]|Remote ref active||
|[122]|No alarm||
|[123]|Start command activ||
|[124]|Running reverse||
|[125]|Drive in hand mode||
|[126]|Drive in auto mode||
|[150]|CBM warning||
|||NOTE:This option is only available in FC 302.|
|[151]|ATEX ETR cur. alarm||
|[152]|ATEX ETR freq. alarm||
|[153]|ATEX ETR cur. warning||
|[154]|ATEX ETR freq. warning||
|[173]|10Wh counter pulse||
|[180]|Clock fault||
|[181]|Prev. Maintenance||
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control||
|[190]|Safe Function active||
|[191]|Safe Opt. Reset req.||
|[192]|RS Flipflop 0||
|[193]|RS Flipflop 1||
|[194]|RS Flipflop 2||
|[195]|RS Flipflop 3||
|[196]|RS Flipflop 4||
|[197]|RS Flipflop 5||
|[198]|RS Flipflop 6||
|[199]|RS Flipflop 7||
|[221]|IGBT-cooling||
|[222]|Homing OK||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|

<span id="page-248"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[223]|On target||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[224]|Position limit|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[225]|Position error|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[226]|Touch on target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[227]|Touch activated|NOTE:This option is only available in FC 302 with software version<br>48.0X or newer.|
|[231]|In Power Lim. Mot.||
|[232]|In Power Lim. Gen.||
|[233]|In Power Limit||
|[234]|PE power off||
|[246]|Emcy mode was act.||
|[247]|Emergency mode||
|[249]|Emcy m. OPR unexpected||
|[250]|Emcy mode limits||
|[254]|Testing emcy mode||
