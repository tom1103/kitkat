# 6.7.4 5-4* Relays

This parameter groups contains parameters for configuring the timing and the output functions for the relays.

## 5-40 Function Relay

|**Default value:**|–|**Parameter type:**|Option, Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select options to define the function of the relays. Relay 1 [0], relay 2 [1]. With VLT® Extended Relay Card MCB 113 installed: Relay 3 [2], Relay 4 [3], Relay 5 [4], Relay 6 [5]. With VLT® Relay Card MCB 105 installed: Relay 7 [6], relay 8 [7], Relay 9 [8].

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation|All digital and relay outputs are by default set to No Operation.|
|[1]|Control ready|The control card is ready.|
|[2]|Drive ready|The drive is ready to operate. Mains and control supplies are OK.|

![](../../_img/p0248-08.png){width=701px}

<span id="page-249"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3]|Drive rdy/rem ctrl|The drive is ready for operation and is in auto-on mode.|
|[4]|Enable/no warning|Ready for operation. No start or stop commands have been<br>applied (start/disable). No warnings are active.|
|[5]|Running|The motor is running, and shaft torque is present.|
|[6]|Running/no warning|Output speed is higher than the speed set in parameter1-81 Min<br>Speed for Function at Stop [RPM]. The motor runs and there are no<br>warnings.|
|[7]|Run in range/no warn|The motor runs within the programmed current and the speed<br>ranges set in parameter4-50 Warning Current Lowand parameter<br>4-53 Warning Speed High. No warnings.|
|[8]|Run on ref/no warn|The motor runs at reference speed. No warnings.|
|[9]|Alarm|An alarm activates the output. No warnings.|
|[10]|Alarm or warning|An alarm or a warning activates the output.|
|[11]|At torque limit|The torque limit set in parameter4-16 Torque Limit Motor Modeor<br>parameter4-17 Torque Limit Generator Modehas been exceeded.|
|[12]|Out of current range|The motor current is outside the range set in parameter4-18<br>Current Limit.|
|[13]|Below current, low|The motor current is lower than set in parameter4-50 Warning<br>Current Low.|
|[14]|Above current, high|The motor current is higher than set in parameter4-51 Warning<br>Current High.|
|[15]|Out of speed range|Output speed/frequency is outside the frequency range set in<br>parameter4-52 Warning Speed Lowand parameter4-53 Warning<br>Speed High.|
|[16]|Below speed, low|Output speed is lower than the setting in parameter4-52 Warning<br>Speed Low.|
|[17]|Above speed, high|Output speed is higher than the setting inparameter 4-53<br>Warning Speed High.|
|[18]|Out of feedb. range|Feedback is outside the range set in parameter4-56 Warning<br>Feedback Lowand parameter4-57 Warning Feedback High.|
|[19]|Below feedback, low|Feedback is below the limit set in parameter4-56 Warning<br>Feedback Low.|
|[20]|Above feedback, high|Feedback is above the limit set in parameter4-57 Warning<br>Feedback High.|
|[21]|Thermal warning|Thermal warning turns on when the temperature exceeds the<br>limit either in motor, drive, brake resistor, or connected thermistor.|
|[22]|Ready,no thermal W|The drive is ready for operation and there is no overtemperature<br>warning.|
|[23]|Remote,ready, no TW|The drive is ready for operation and is in auto-on mode. There is<br>no overtemperature warning.|
|[24]|Ready, Voltage OK|The drive is ready for operation and the mains voltage is within<br>the specified voltage range.|

![](../../_img/p0249-02.png){width=720px}

<span id="page-250"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[25]|Reverse|The motor runs (or is ready to run) clockwise when logic = 0 and<br>counterclockwise when logic = 1. The output changes as soon as<br>the reversing signal is applied.|
|[26]|Bus OK|Active communication (no timeout) via the serial communication<br>port.|
|[27]|Torque limit & stop|Use for performing a coasted stop in a torque limit condition.<br>If the drive has received a stop signal and is in torque limit, the<br>signal is logic 0.|
|[28]|Brake, no brake war|Brake is active and there are no warnings.|
|[29]|Brake ready, no fault|Brake is ready for operation and there are no faults.|
|[30]|Brake fault (IGBT)|Output is logic 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake<br>module. Use the digital output/relay to cut out the main voltage<br>from the drive.|
|[31]|Relay 123|Digital output/relay is activated when[0] Control Wordis selected<br>in parameter group8-** Comm. and Options.|
|[32]|Mech brake ctrl|Selection of mechanical brake control. When selected parameters<br>in parameter group2-2* Mechanical Brakeare active. The output<br>must be reinforced to carry the current for the coil in the brake.<br>Usually solved by connecting an external relay to the selected<br>digital output.|
|[33]|Safe stop active|Indicates that the Safe Torque Off on terminal 37 has been<br>activated.|
|||NOTE:This option is only available in FC 302.|
|[35]|External interlock||
|[36]|Control word bit 11|Activate relay 1 by control word from fieldbus. No other functional<br>impact in the drive. Typical application: Controlling auxiliary<br>device from fieldbus. The function is valid when[0] FC profilein<br>parameter8-10 Control Word Profileis selected.|
|[37]|Control word bit 12||
|||NOTE:This option is only available in FC 302.<br>Activate relay 2 by control word from fieldbus. No other functional<br>impact in the drive. Typical application: Controlling auxiliary<br>device from fieldbus. The function is valid when[0] FC profilein<br>parameter8-10 Control Word Profileis selected.|
|[38]|Motor feedback error|Failure in the speed feedback loop from motor running in closed<br>loop. The output can eventually be used to prepare switching the<br>drive in open loop in an emergency case.|
|[39]|Tracking error|When the difference between calculated speed and actual speed<br>in parameter4-35 Tracking Erroris larger than selected, the digital<br>output/relay is active.|
|[40]|Out of ref range|Active when the actual speed is outside the settings in parameter<br>4-52 Warning Speed Lowto parameter4-55 Warning Reference<br>High.|

<span id="page-251"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[41]|Below reference, low|Active when the actual speed is below speed reference setting.|
|[42]|Above ref, high|Active when actual speed is above speed reference setting.|
|[43]|Extended PID Limit||
|[45]|Bus ctrl.|Controls digital output/relay via bus. The state of the output is set<br>in parameter5-90 Digital & Relay Bus Control. The output state is<br>retained in the event of bus timeout.|
|[46]|Bus ctrl, 1 if timeout|Controls output via bus. The state of the output is set in parameter<br>5-90 Digital & Relay Bus Control. If a bus timeout occurs, the<br>output state is set high (on).|
|[47]|Bus ctrl, 0 if timeout|Controls output via bus. The state of the output is set in parameter<br>parameter5-90 Digital & Relay Bus Control. If a bus timeout<br>occurs, the output state is set low (off).|
|[50]|On reference||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X.|
|[51]|MCO controlled||
|[59]|Remote, enable, no TW||
|[60]|Comparator 0|See parameter group13-1* Comparators. If comparator 0 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[61]|Comparator 1|See parameter group13-1* Comparators. If comparator 1 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[62]|Comparator 2|See parameter group13-1* Comparators. If comparator 2 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[63]|Comparator 3|See parameter group13-1* Comparators. If comparator 3 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[64]|Comparator 4|See parameter group13-1* Comparators. If comparator 4 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[65]|Comparator 5|See parameter group13-1* Comparators. If comparator 5 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[66]|Comparator 6|See parameter group13-1* Comparators. If comparator 6 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[67]|Comparator 7|See parameter group13-1* Comparators. If comparator 7 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[68]|Comparator 8|See parameter group13-1* Comparators. If comparator 8 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[69]|Comparator 9|See parameter group13-1* Comparators. If comparator 9 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[70]|Logic rule 0|See parameter group13-4* Logic Rules. If logic rule 0 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[71]|Logic rule 1|See parameter group13-4* Logic Rules. If logic rule 1 in SLC is<br>true, the output goes high. Otherwise, it is low.|

<span id="page-252"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[72]|Logic rule 2|See parameter group13-4* Logic Rules. If logic rule 2 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[73]|Logic rule 3|See parameter group13-4* Logic Rules. If logic rule 3 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[74]|Logic rule 4|See parameter group13-4* Logic Rules. If logic rule 4 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[75]|Logic rule 5|See parameter group13-4* Logic Rules. If logic rule 5 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[76]|Logic rule 6|See parameter group13-4* Logic Rules. If logic rule 6 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[77]|Logic rule 7|See parameter group13-4* Logic Rules. If logic rule 7 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[78]|Logic rule 8|See parameter group13-4* Logic Rules. If logic rule 8 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[79]|Logic rule 9|See parameter group13-4* Logic Rules. If logic rule 9 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[80]|SL digital output A|See parameter_13-52 SL Controller Action_. Output A is low on smart<br>logic action_[32] Set digital out A low_. Output A is high on smart<br>logic action_[38] Set digital out A high_.|
|[81]|SL digital output B|See parameter_13-52 SL Controller Action_. Output B is low on smart<br>logic action_[33] Set digital out B low_. Output B is high on smart<br>logic action_[39] Set digital out B high_.|
|[82]|SL digital output C|See parameter_13-52 SL Controller Action_. Output C is low on smart<br>logic action_[34] Set digital out C low_. Output C is high on smart<br>logic action_[40] Set digital out C high_.|
|[83]|SL digital output D|See parameter_13-52 SL Controller Action_. Output D is low on smart<br>logic action_[35] Set digital out D low_. Output D is high on smart<br>logic action_[41] Set digital out D high_.|
|[84]|SL digital output E|See parameter_13-52 SL Controller Action_. Output E is low on smart<br>logic action_[36] Set digital out E low_. Output E is high on smart<br>logic action_[42] Set digital out E high_.|
|[85]|SL digital output F|See parameter_13-52 SL Controller Action_. Output F is low on smart<br>logic action_[37] Set digital out F low_. Output F is high on smart<br>logic action_[43] Set digital out F high_.|
|[96]|Reverse after ramp|NOTE:This option is only available with software version 48.1X or<br>newer.|
|||See the description in parameter group5-3* Digital Outputs.|

<span id="page-253"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[98]|Virtual master dir.|NOTE:This option is only available with software version 48.1X or|
|||newer.|
|||See the description in parameter group5-3* Digital Outputs.|
|[120]|Local ref active|Output is high when parameter3-13 Reference Site=[2] Localor|
|||when parameter3-13 Reference Site=[0] Linkedto hand auto at|
|||the same time as the LCP is in hand-on mode.|

**Table 36: Local Reference Active**

|**Reference site s**<br>**erence Site**|**et in parameter 3-13 Ref-**|**Local refere**|**nce active [120]**|**Remote reference active [121]**|
|---|---|---|---|---|
|Reference site: L<br>Reference Site[2]|ocal parameter3-13<br>Local|1||0|
|Reference site: R<br>Reference Site[1]|emote parameter3-13<br>Remote|0||1|
|Reference site: Li|nked to Hand/ Auto||||
|Hand||1||0|
|Hand⇒off||1||0|
|Auto⇒off||0||0|
|Auto||0||1|
|**Option**|**Name**||**Description**||
|[121]|Remote ref active||Output is high wh<br>or[0] Linked to ha|en parameter3-13 Reference Site=[1] Remote<br>nd/auto while the LCP.|
|[122]|No alarm||Output is high wh|en no alarm is present.|
|[123]|Start command active||Output is high wh<br>input, bus connec<br>been the last com|en the start command is high (that is via digital<br>tion, [_Hand On_], or [_Auto On_]), and a stop has<br>mand.|
|[124]|Running reverse||Output is high wh<br>logical product of|en the drive is running counterclockwise (the<br>the status bits running AND reverse).|
|[125]|Drive in hand mode||Output is high wh<br>the LED light abo|en the drive is in hand-on mode (as indicated by<br>ve [_Hand On_]).|
|[126]|Drive in auto mode||Output is high wh<br>LED light on abov|en the drive is in auto-on mode (as indicated by<br>e [_Auto On_]).|
|[150]|CBM warning||NOTE:This o|ption is only available in FC 302.|
|[151]|ATEX ETR cur. alarm||Selectable if para<br>to[20] ATEX ETRo<br>_cur.lim.alarm_is ac|meter1-90 Motor Thermal Protectionis set<br>r[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>tive, the output is 1.|
|[152]|ATEX ETR freq. alarm||Selectable if para<br>to[20] ATEX ETRo<br>_freq.lim.alarm_is a|meter1-90 Motor Thermal Protectionis set<br>r[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>ctive, the output is 1.|

![](../../_img/p0253-04.png){width=720px}

<span id="page-254"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[153]|ATEX ETR cur. warning|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[154]|ATEX ETR freq. warning|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[173]|10Wh counter pulse||
|[178]|RS Flipflop 8|See parameter group13-1* Comparators.|
|[179]|RS Flipflop 9|See parameter group13-1* Comparators.|
|[180]|Clock fault|The clock function has been reset to default (2000-01-01) because<br>of a power failure.|
|[181]|Prev. Maintenance|One or more of the preventive maintenance events programmed<br>in parameter23-10 Maintenance Itemhas passed the time for the<br>specified action in parameter23-22 Maintenance Action.|
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control|The internal logics for the internal fan control is transferred to this<br>output to make it possible to control an external fan (relevant for<br>hp duct cooling).|
|[190]|Safe Function active||
|[191]|Safe Opt. Reset req.||
|[192]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[193]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[194]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[195]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[196]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[197]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[198]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[199]|RS Flipflop 7|See parameter group13-1* Comparators.|
|[210]|Pos. set. acknowledge||
|||NOTE:This option is available only with software version 48.8X or<br>newer.|
|[221]|IGBT-cooling|Use this option for handling the overcurrent trips. When the drive<br>detects an overcurrent condition, it shows_alarm 13, Overcurrent_<br>and triggers a reset. If the overcurrent condition occurs 3 times<br>in a row, the drive shows_alarm 13, Overcurrent_and initiates a 3<br>minute delay before the next reset.|
|[222]|Homing OK||
|||NOTE:This option is available only with software version 48.0X or<br>newer.|
|||Homing is completed with the selected homing function<br>(parameter17-80 Homing Function).|

<span id="page-255"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[223]|On target||
|||NOTE:This option is available only with software version 48.0X or<br>newer.|
|||Positioning is completed and the on target signal is sent when the<br>actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position limit|NOTE:This option is available only with software version 48.0X or<br>newer.<br>The position error exceeds the value inparameter 4-71 Maximum<br>Position Errorfor the time set inparameter 4-72 Position Error<br>Timeout.|
|[225]|Position error|NOTE:This option is available only with software version 48.0X or<br>newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|
|[226]|Touch on target|NOTE:This option is available only with software version 48.0X or<br>newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated||
|||NOTE:This option is available only with software version 48.0X or<br>newer.<br>Touch probe positioning active. The drive monitors the touch<br>probe sensor input.|
|[228]|Touch sensor found||
|||NOTE:This option is available only with software version 48.5X or<br>newer.|
|||The touch sensor has been detected.|
|[229]|Vir master on ref||
||.   .|NOTE:This option is available only with software version 48.7X or<br>newer.|
|||The virtual master is running on the set reference.|
|[231]|In power lim. mot.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[232]|In power lim. gen.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[233]|In power limit|NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|

![](../../_img/p0255-02.png){width=720px}

<span id="page-256"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[234]|PE power off||
|[246]|Emcy mode was act.|The drive has been operating in emergency mode.|
|[247]|Emergency mode|The drive is operating in emergency mode. See parameter group<br>24-0* Emergency Mode.|
|[249]|Emcy m. OPR unexptected|Emergency mode is not operating as expected, for example, live<br>zero monitoring on an analog input is activated.|
|[250]|Emcy mode limits|During emergency mode operation, 1 of the critical alarms has<br>been activated and suppressed by emergency mode. This may<br>lead to reduced drive performance and expected lifetime before<br>service is required.|
|[254]|Testing emcy mode|Emergency mode was activated in a special test mode where the<br>drive stops on all alarms.|

### 5-41 On Delay, Relay

|**Default value:**|0.01 s|**Parameter type:**|Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the delay of the relay cut-in time. Select 1 of 2 internal mechanical relays in an array function. See parameter 5-40 Function Relay for details.

![](../../_img/p0256-05.png){width=682px}

**Figure 67: On Delay, Relay**

### 5-42 Off Delay, Relay

|**Default value:**|0.01 s|**Parameter type:**|Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the delay of the relay cutout time. Select 1 of 2 internal mechanical relays in an array function. See parameter 5-40 Function Relay for details. If the selected event condition changes before a delay timer expires, the relay output is unaffected.

<span id="page-257"></span>

![](../../_img/p0257-01.png){width=682px}

**Figure 68: Off Delay, Relay**
