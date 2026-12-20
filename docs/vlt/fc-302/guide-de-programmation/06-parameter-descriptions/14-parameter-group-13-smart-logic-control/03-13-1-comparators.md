# 6.14.3 13-1* Comparators

Comparators are used for comparing continuous variables (that is output frequency, output current, analog input, and so on) to fixed preset values.

<span id="page-425"></span>

![](../../_img/p0425-01.png){width=682px}

**Figure 83: Comparators**

There are digital values that are compared to fixed time values. See the explanation in parameter 13-10 Comparator Operand. Comparators are evaluated once in each scan interval. Use the result (true or false) directly. All parameters in this parameter group are array parameters with index 0–9. Select index 0 to program comparator 0, select index 1 to program comparator 1, and so on.

## 13-10 Comparator Operand

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Options [1] Reference % to [31] Counter B are variables which are compared based on their values. Options [50] FALSE to [186] Drive in auto mode are digital values (true/false) where the comparison is based on the amount of time during which they are set to true or false. See parameter 13-11 Comparator Operator.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|DISABLED|The comparator is disabled.|
|[1]|Reference %|The resulting remote reference in %.|
|[2]|Feedback %|[RPM] or [Hz], as set in parameter0-02 Motor Speed Unit.|
|[3]|Motor speed|[RPM] or [Hz], as set in parameter0-02 Motor Speed Unit.|
|[4]|Motor current||
|[5]|Motor torque||
|[6]|Motor power||
|[7]|Motor voltage||
|[8]|DC-link voltage||
|[9]|Motor thermal|The value is in %.|
|[10]|Drive thermal|The value is in %.|
|[11]|Heat sink temp.|The value is in %.|
|[12]|Analog input AI53|The value is in %.|
|[13]|Analog input AI54|The value is in %.|
|[14]|Analog input AIFB10|AIFB10 is internal 10 V supply.|
|[15]|Analog input AIS24V|AIS24V is a 24 V switch mode power supply.|
|[17]|Analog input AICCT|Value is in [°]. AICCT is control card temperature.|
|[18]|Pulse input FI29||

NOTE: This option is only available in FC 302. The value is in %.

![](../../_img/p0425-09.png){width=720px}

<span id="page-426"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[19]|Pulse input FI33|The value is in %.|
|[20]|Alarm number||
|||NOTE:With this selection, it is not possible to use < and > as<br>comparator operators.|
|||NOTE:Several alarms/warnings can be present at the same time.<br>As the alarm/warning numbers are not grouped in a predefined order,<br>defining a range is not relevant.<br>Shows the actual alarm number.|
|[21]|Warning number||
|||NOTE:With this selection, it is not possible to use < and > as<br>comparator operators.|
|||NOTE:Several alarms/warnings can be present at the same time.<br>As the alarm/warning numbers are not grouped in a predefined order,<br>defining a range is not relevant.|
|||Shows the actual warning number.|
|[22]|Analog input X30/11||
|[23]|Analog input X30/12||
|[30]|Counter A||
|[31]|Counter B||
|[32]|Process PID error|Value of the PID error (parameter18-90 Process PID Error).|
|[33]|Process PID Output|Value of the PID output (parameter18-91 Process PID Output).|
|[34]|Analog input X48/2||
|[35]|Temp input X48/4||
|[36]|Temp input X48/7||
|[37]|Temp input X48/10||
|[38]|Actual position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[39]|Safe opt. speed error||
|[43]|Analog input X49/1||
|[44]|Analog input X49/3||
|[45]|Analog input X49/5||
|[50]|FALSE|Use to enter the fixed value_False_in the comparator.|
|[51]|TRUE|Use to enter_True_in the comparator.|
|[52]|Control ready|The control board receives supply voltage.|
|[53]|Drive ready|The drive is ready for operation and applies a signal on the control<br>board.|
|[54]|Running|The motor runs.|

![](../../_img/p0426-02.png){width=701px}

<span id="page-427"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[55]|Reversing|The output is active when the drive runs counterclockwise (the<br>logical product of the status bits running AND reverse).|
|[56]|In range|The motor runs within the programmed current and speed ranges<br>set in parameter4-50 Warning Current Lowto parameter4-53<br>Warning Speed High.|
|[60]|On reference|The motor runs on reference.|
|[61]|Below reference, low|The motor runs at a reference which is less than the value in<br>parameter4-54 Warning Reference Low.|
|[62]|Above ref, high|The motor runs at a reference which exceeds the value in<br>parameter4-55 Warning Reference High.|
|[65]|Torque limit|The torque exceeds the value in parameter4-16 Torque Limit<br>Motor Modeor parameter4-17 Torque Limit Generator Mode.|
|[66]|Current limit|The motor current exceeds the value in parameter4-18 Current<br>Limit.|
|[67]|Out of current range|The motor current is outside the range set in parameter4-18<br>Current Limit.|
|[68]|Below I low|The motor current is lower than the value in parameter4-50<br>Warning Current Low.|
|[69]|Above I high|The motor current is higher than the value in parameter4-51<br>Warning Current High.|
|[70]|Out of speed range|The speed is outside the range set in parameter4-52 Warning<br>Speed Lowand parameter4-53 Warning Speed High.|
|[71]|Below speed low|The output speed is lower than the value in parameter4-52<br>Warning Speed Low.|
|[72]|Above speed high|The output speed is higher than the value in parameter4-53<br>Warning Speed High.|
|[75]|Out of feedack range|The feedback is outside the range set in parameter4-56 Warning<br>Feedback Lowand parameter4-57 Warning Feedback High.|
|[76]|Below feedback low|The feedback is lower than the limit set in parameter4-56<br>Warning Feedback Low.|
|[77]|Above feedback high|The feedback exceeds the limit set in parameter4-57 Warning<br>Feedback High.|
|[80]|Thermal warning|This operand becomes true when the drive detects any thermal<br>warning, for instance when the temperature exceeds the limit in<br>the motor, the drive, the brake resistor, or thermistor.|
|[82]|Mains out of range|The mains voltage is outside the specified voltage range.|
|[85]|Warning|If a warning is triggered, this operand gets the warning number.|
|[86]|Alarm (trip)|A trip alarm is active.|
|[87]|Alarm (trip lock)|A trip lock alarm is active.|
|[90]|Bus OK|Active communication (no timeout) via the serial communication<br>port.|

<span id="page-428"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[91]|Torque limit & stop|If the drive has received a stop signal and is at the torque limit, the<br>signal is logic 0.|
|[92]|Brake fault (IGBT)|The brake IGBT is short-circuited.|
|[93]|Mech. brake control|The mechanical brake is active.|
|[94]|Safe stop active||
|||NOTE:This option is only available in FC 302.|
|[100]|Comparator 0|The result of comparator 0.|
|[101]|Comparator 1|The result of comparator 1.|
|[102]|Comparator 2|The result of comparator 2.|
|[103]|Comparator 3|The result of comparator 3.|
|[104]|Comparator 4|The result of comparator 4.|
|[105]|Comparator 5|The result of comparator 5.|
|[106]|Comparator 6|The result of comparator 6.|
|[107]|Comparator 7|The result of comparator 7.|
|[108]|Comparator 8|The result of comparator 8.|
|[109]|Comparator 9|The result of comparator 9.|
|[110]|Logic rule 0|The result of logic rule 0.|
|[111]|Logic rule 1|The result of logic rule 1.|
|[112]|Logic rule 2|The result of logic rule 2.|
|[113]|Logic rule 3|The result of logic rule 3.|
|[114]|Logic rule 4|The result of logic rule 4.|
|[115]|Logic rule 5|The result of logic rule 5.|
|[116]|Logic rule 6|The result of logic rule 6.|
|[117]|Logic rule 7|The result of logic rule 7.|
|[118]|Logic rule 8|The result of logic rule 8.|
|[119]|Logic rule 9|The result of logic rule 9.|
|[120]|SL time-out 0|The result of the SLC timer 0.|
|[121]|SL time-out 1|The result of the SLC timer 1.|
|[122]|SL time-out 2|The result of the SLC timer 2.|
|[123]|SL time-out 3|The result of the SLC timer 3.|
|[124]|SL time-out 4|The result of the SLC timer 4.|
|[125]|SL time-out 5|The result of the SLC timer 5.|
|[126]|SL time-out 6|The result of the SLC timer 6.|
|[127]|SL time-out 7|The result of the SLC timer 7.|
|[128]|SL time-out 8|The result of the SLC timer 8.|
|[129]|SL time-out 9|The result of the SLC timer 9.|
|[130]|Digital input DI18|Digital input 18 (high=true).|

![](../../_img/p0428-02.png){width=701px}

<span id="page-429"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[131]|Digital input DI19|Digital input 19 (high=true).|
|[132]|Digital input DI27|Digital input 27 (high=true).|
|[133]|Digital input DI29|Digital input 29 (high=true)|
|[134]|Digital input DI32|Digital input 32 (high=true).|
|[135]|Digital input DI33|Digital input 33 (high=true).|
|[136]|RS flipflop 0||
|[137]|RS flipflop 1||
|[138]|RS flipflop 2||
|[139]|RS flipflop 3||
|[140]|RS flipflop 4||
|[141]|RS flipflop 5||
|[142]|RS flipflop 6||
|[143]|RS flipflop 7||
|[144]|RS flipflop 8||
|[145]|RS flipflop 9||
|[150]|SL digital output A|Use the result of the SLC output A.|
|[151]|SL digital output B|Use the result of the SLC output B.|
|[152]|SL digital output C|Use the result of the SLC output C.|
|[153]|SL digital output D|Use the result of the SLC output D.|
|[154]|SL digital output E|Use the result of the SLC output E.|
|[155]|SL digital output F|Use the result of the SLC output F.|
|[160]|Relay 1|Relay 1 is active.|
|[161]|Relay 2|Relay 2 is active.|
|[162]|Relay 3||
|[163]|Relay 4||
|[164]|Relay 5||
|[165]|Relay 6||
|[166]|Relay 7||
|[167]|Relay 8||
|[168]|Relay 9||
|[180]|Local reference active|Active when parameter3-13 Reference Siteis[2] Localor when<br>parameter 3-13 Reference Siteis[0] Linked to hand/auto, at the<br>same time as the LCP is in hand-on mode.|
|[181]|Remote reference active|Active when parameter3-13 Reference Siteis[1] Remoteor[0]<br>Linked to hand/auto, while the LCP is in auto-on mode.|
|[182]|Start command|Active when there is an active start command and no stop<br>command.|

<span id="page-430"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[183]|Drive stopped|A stop command (jog, stop, qstop, coast) is issued – and not from<br>the SLC itself.|
|[185]|Drive in hand mode|Active when the drive is in hand-on mode.|
|[186]|Drive in auto mode|Active when the drive is in auto-on mode.|
|[187]|Start command given||
|[190]|Digital input X30/2||
|[191]|Digital input X30/3||
|[192]|Digital input X30/4||
|[193]|Digital input X46/1||
|[194]|Digital input X46/3||
|[195]|Digital input X46/5||
|[196]|Digital input X46/7||
|[197]|Digital input X46/9||
|[198]|Digital input X46/11||
|[199]|Digital input X46/13||
|[212]|Emergency mode||
|[222]|Homing OK||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Homing is completed with the selected homing function<br>(parameter17-80 Homing Function).|
|[223]|On target||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Positioning is completed and the on-target signal is sent when<br>the actual position is within parameter3-05 On Reference Window<br>for the duration of parameter3-09 On Target Timeand the actual<br>speed does not exceed parameter3-05 On Reference Window.|
|[224]|Position error||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||The position error exceeds the value in parameter4-71 Maximum<br>Position Errorfor the time set in parameter4-72 Position Error<br>Timeout.|
|[225]|Position limit||
|||NOTE:This option is only available with software version 48.2X<br>and newer.|
|||The position is outside the limits set in parameter3-06 Minimum<br>Positionand parameter3-07 Maximum Position.|

<span id="page-431"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[226]|Touch on target|NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Target position is reached in touch probe position mode.|
|[227]|Touch activated|NOTE:This option is only available with software version 48.2X<br>and newer.|
|||Touch probe positioning is active. The drive monitors the touch<br>probe sensor input.|
|[249]|Therm. sensor temp.||

## 13-11 Comparator Operator

|**Default value:**|–|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the operator to be used in the comparison. This is an array parameter containing comparator operators 0–5.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|<||
|||NOTE:If[20] Alarm numberor[21] Warning numberis selected in<br>parameter13-10 Comparator Operand,[0] <cannot be selected in this<br>parameter.|
|||The result of the evaluation is true when the variable selected in<br>parameter13-10 Comparator Operandis smaller than the fixed<br>value in parameter13-12 Comparator Value. The result is false if<br>the variable selected in parameter13-10 Comparator Operand<br>is greater than the fixed value in parameter13-12 Comparator<br>Value.|
|[1]|≂(equal)|The result of the evaluation is true when the variable selected in<br>parameter13-10 Comparator Operandis approximately equal to<br>the fixed value in parameter13-12 Comparator Value.|
|[2]|>||
|||NOTE:If[20] Alarm numberor[21] Warning numberis selected in<br>parameter13-10 Comparator Operand,[2] >cannot be selected in this<br>parameter.|
|||Inverse logic of option[0] <.|
|[5]|TRUE longer than..||
|[6]|FALSE longerthan..||
|[7]|TRUE shorter than..||
|[8]|FALSE shorter than..||

## 13-12 Comparator Value

|**Default value:**|Size related|**Parameter type:**<br>Array [10]|
|---|---|---|

<span id="page-432"></span>

|**Setup:**|2 setups|**Conversion index:**|-3|
|---|---|---|---|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the trigger level for the variable that is monitored by this comparator. This is an array parameter containing comparator values 0–9.
