# 6.14.3 13-1* Comparators

Comparators are used for comparing continuous variables (that is output frequency, output current, analog input, and so on) to fixed preset values.

<span id="page-425"></span>

![](../../_img/p0425-01.png){width=682px}

**Figure 83: Comparators**

There are digital values that are compared to fixed time values. See the explanation in parameter 13-10 Comparator Operand. Comparators are evaluated once in each scan interval. Use the result (true or false) directly. All parameters in this parameter group are array parameters with index 0–9. Select index 0 to program comparator 0, select index 1 to program comparator 1, and so on.

## 13-10 Comparator Operand

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[19]</td><td>Pulse input FI33</td><td>The value is in %.</td></tr>
<tr><td>[20]</td><td>Alarm number</td><td>NOTE: With this selection, it is not possible to use &lt; and &gt; as comparator operators.<br>NOTE: Several alarms/warnings can be present at the same time. As the alarm/warning numbers are not grouped in a predefined order, defining a range is not relevant.<br>Shows the actual alarm number.</td></tr>
<tr><td>[21]</td><td>Warning number</td><td>NOTE: With this selection, it is not possible to use &lt; and &gt; as comparator operators.<br>NOTE: Several alarms/warnings can be present at the same time. As the alarm/warning numbers are not grouped in a predefined order, defining a range is not relevant.<br>Shows the actual warning number.</td></tr>
<tr><td>[22]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[23]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[30]</td><td>Counter A</td><td></td></tr>
<tr><td>[31]</td><td>Counter B</td><td></td></tr>
<tr><td>[32]</td><td>Process PID error</td><td>Value of the PID error (parameter 18-90 Process PID Error).</td></tr>
<tr><td>[33]</td><td>Process PID Output</td><td>Value of the PID output (parameter 18-91 Process PID Output).</td></tr>
<tr><td>[34]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[35]</td><td>Temp input X48/4</td><td></td></tr>
<tr><td>[36]</td><td>Temp input X48/7</td><td></td></tr>
<tr><td>[37]</td><td>Temp input X48/10</td><td></td></tr>
<tr><td>[38]</td><td>Actual position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.2X or newer.</td></tr>
<tr><td>[39]</td><td>Safe opt. speed error</td><td></td></tr>
<tr><td>[43]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[44]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[45]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[50]</td><td>FALSE</td><td>Use to enter the fixed value False in the comparator.</td></tr>
<tr><td>[51]</td><td>TRUE</td><td>Use to enter True in the comparator.</td></tr>
<tr><td>[52]</td><td>Control ready</td><td>The control board receives supply voltage.</td></tr>
<tr><td>[53]</td><td>Drive ready</td><td>The drive is ready for operation and applies a signal on the control board.</td></tr>
<tr><td>[54]</td><td>Running</td><td>The motor runs.</td></tr>
</table>
</div>

![](../../_img/p0426-02.png){width=701px}

<span id="page-427"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[55]</td><td>Reversing</td><td>The output is active when the drive runs counterclockwise (the logical product of the status bits running AND reverse).</td></tr>
<tr><td>[56]</td><td>In range</td><td>The motor runs within the programmed current and speed ranges set in parameter 4-50 Warning Current Low to parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[60]</td><td>On reference</td><td>The motor runs on reference.</td></tr>
<tr><td>[61]</td><td>Below reference, low</td><td>The motor runs at a reference which is less than the value in parameter 4-54 Warning Reference Low.</td></tr>
<tr><td>[62]</td><td>Above ref, high</td><td>The motor runs at a reference which exceeds the value in parameter 4-55 Warning Reference High.</td></tr>
<tr><td>[65]</td><td>Torque limit</td><td>The torque exceeds the value in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.</td></tr>
<tr><td>[66]</td><td>Current limit</td><td>The motor current exceeds the value in parameter 4-18 Current Limit.</td></tr>
<tr><td>[67]</td><td>Out of current range</td><td>The motor current is outside the range set in parameter 4-18 Current Limit.</td></tr>
<tr><td>[68]</td><td>Below I low</td><td>The motor current is lower than the value in parameter 4-50 Warning Current Low.</td></tr>
<tr><td>[69]</td><td>Above I high</td><td>The motor current is higher than the value in parameter 4-51 Warning Current High.</td></tr>
<tr><td>[70]</td><td>Out of speed range</td><td>The speed is outside the range set in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[71]</td><td>Below speed low</td><td>The output speed is lower than the value in parameter 4-52 Warning Speed Low.</td></tr>
<tr><td>[72]</td><td>Above speed high</td><td>The output speed is higher than the value in parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[75]</td><td>Out of feedack range</td><td>The feedback is outside the range set in parameter 4-56 Warning Feedback Low and parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[76]</td><td>Below feedback low</td><td>The feedback is lower than the limit set in parameter 4-56 Warning Feedback Low.</td></tr>
<tr><td>[77]</td><td>Above feedback high</td><td>The feedback exceeds the limit set in parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[80]</td><td>Thermal warning</td><td>This operand becomes true when the drive detects any thermal warning, for instance when the temperature exceeds the limit in the motor, the drive, the brake resistor, or thermistor.</td></tr>
<tr><td>[82]</td><td>Mains out of range</td><td>The mains voltage is outside the specified voltage range.</td></tr>
<tr><td>[85]</td><td>Warning</td><td>If a warning is triggered, this operand gets the warning number.</td></tr>
<tr><td>[86]</td><td>Alarm (trip)</td><td>A trip alarm is active.</td></tr>
<tr><td>[87]</td><td>Alarm (trip lock)</td><td>A trip lock alarm is active.</td></tr>
<tr><td>[90]</td><td>Bus OK</td><td>Active communication (no timeout) via the serial communication port.</td></tr>
</table>
</div>

<span id="page-428"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[91]</td><td>Torque limit &amp; stop</td><td>If the drive has received a stop signal and is at the torque limit, the signal is logic 0.</td></tr>
<tr><td>[92]</td><td>Brake fault (IGBT)</td><td>The brake IGBT is short-circuited.</td></tr>
<tr><td>[93]</td><td>Mech. brake control</td><td>The mechanical brake is active.</td></tr>
<tr><td>[94]</td><td>Safe stop active</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[100]</td><td>Comparator 0</td><td>The result of comparator 0.</td></tr>
<tr><td>[101]</td><td>Comparator 1</td><td>The result of comparator 1.</td></tr>
<tr><td>[102]</td><td>Comparator 2</td><td>The result of comparator 2.</td></tr>
<tr><td>[103]</td><td>Comparator 3</td><td>The result of comparator 3.</td></tr>
<tr><td>[104]</td><td>Comparator 4</td><td>The result of comparator 4.</td></tr>
<tr><td>[105]</td><td>Comparator 5</td><td>The result of comparator 5.</td></tr>
<tr><td>[106]</td><td>Comparator 6</td><td>The result of comparator 6.</td></tr>
<tr><td>[107]</td><td>Comparator 7</td><td>The result of comparator 7.</td></tr>
<tr><td>[108]</td><td>Comparator 8</td><td>The result of comparator 8.</td></tr>
<tr><td>[109]</td><td>Comparator 9</td><td>The result of comparator 9.</td></tr>
<tr><td>[110]</td><td>Logic rule 0</td><td>The result of logic rule 0.</td></tr>
<tr><td>[111]</td><td>Logic rule 1</td><td>The result of logic rule 1.</td></tr>
<tr><td>[112]</td><td>Logic rule 2</td><td>The result of logic rule 2.</td></tr>
<tr><td>[113]</td><td>Logic rule 3</td><td>The result of logic rule 3.</td></tr>
<tr><td>[114]</td><td>Logic rule 4</td><td>The result of logic rule 4.</td></tr>
<tr><td>[115]</td><td>Logic rule 5</td><td>The result of logic rule 5.</td></tr>
<tr><td>[116]</td><td>Logic rule 6</td><td>The result of logic rule 6.</td></tr>
<tr><td>[117]</td><td>Logic rule 7</td><td>The result of logic rule 7.</td></tr>
<tr><td>[118]</td><td>Logic rule 8</td><td>The result of logic rule 8.</td></tr>
<tr><td>[119]</td><td>Logic rule 9</td><td>The result of logic rule 9.</td></tr>
<tr><td>[120]</td><td>SL time-out 0</td><td>The result of the SLC timer 0.</td></tr>
<tr><td>[121]</td><td>SL time-out 1</td><td>The result of the SLC timer 1.</td></tr>
<tr><td>[122]</td><td>SL time-out 2</td><td>The result of the SLC timer 2.</td></tr>
<tr><td>[123]</td><td>SL time-out 3</td><td>The result of the SLC timer 3.</td></tr>
<tr><td>[124]</td><td>SL time-out 4</td><td>The result of the SLC timer 4.</td></tr>
<tr><td>[125]</td><td>SL time-out 5</td><td>The result of the SLC timer 5.</td></tr>
<tr><td>[126]</td><td>SL time-out 6</td><td>The result of the SLC timer 6.</td></tr>
<tr><td>[127]</td><td>SL time-out 7</td><td>The result of the SLC timer 7.</td></tr>
<tr><td>[128]</td><td>SL time-out 8</td><td>The result of the SLC timer 8.</td></tr>
<tr><td>[129]</td><td>SL time-out 9</td><td>The result of the SLC timer 9.</td></tr>
<tr><td>[130]</td><td>Digital input DI18</td><td>Digital input 18 (high=true).</td></tr>
</table>
</div>

![](../../_img/p0428-02.png){width=701px}

<span id="page-429"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[131]</td><td>Digital input DI19</td><td>Digital input 19 (high=true).</td></tr>
<tr><td>[132]</td><td>Digital input DI27</td><td>Digital input 27 (high=true).</td></tr>
<tr><td>[133]</td><td>Digital input DI29</td><td>Digital input 29 (high=true)</td></tr>
<tr><td>[134]</td><td>Digital input DI32</td><td>Digital input 32 (high=true).</td></tr>
<tr><td>[135]</td><td>Digital input DI33</td><td>Digital input 33 (high=true).</td></tr>
<tr><td>[136]</td><td>RS flipflop 0</td><td></td></tr>
<tr><td>[137]</td><td>RS flipflop 1</td><td></td></tr>
<tr><td>[138]</td><td>RS flipflop 2</td><td></td></tr>
<tr><td>[139]</td><td>RS flipflop 3</td><td></td></tr>
<tr><td>[140]</td><td>RS flipflop 4</td><td></td></tr>
<tr><td>[141]</td><td>RS flipflop 5</td><td></td></tr>
<tr><td>[142]</td><td>RS flipflop 6</td><td></td></tr>
<tr><td>[143]</td><td>RS flipflop 7</td><td></td></tr>
<tr><td>[144]</td><td>RS flipflop 8</td><td></td></tr>
<tr><td>[145]</td><td>RS flipflop 9</td><td></td></tr>
<tr><td>[150]</td><td>SL digital output A</td><td>Use the result of the SLC output A.</td></tr>
<tr><td>[151]</td><td>SL digital output B</td><td>Use the result of the SLC output B.</td></tr>
<tr><td>[152]</td><td>SL digital output C</td><td>Use the result of the SLC output C.</td></tr>
<tr><td>[153]</td><td>SL digital output D</td><td>Use the result of the SLC output D.</td></tr>
<tr><td>[154]</td><td>SL digital output E</td><td>Use the result of the SLC output E.</td></tr>
<tr><td>[155]</td><td>SL digital output F</td><td>Use the result of the SLC output F.</td></tr>
<tr><td>[160]</td><td>Relay 1</td><td>Relay 1 is active.</td></tr>
<tr><td>[161]</td><td>Relay 2</td><td>Relay 2 is active.</td></tr>
<tr><td>[162]</td><td>Relay 3</td><td></td></tr>
<tr><td>[163]</td><td>Relay 4</td><td></td></tr>
<tr><td>[164]</td><td>Relay 5</td><td></td></tr>
<tr><td>[165]</td><td>Relay 6</td><td></td></tr>
<tr><td>[166]</td><td>Relay 7</td><td></td></tr>
<tr><td>[167]</td><td>Relay 8</td><td></td></tr>
<tr><td>[168]</td><td>Relay 9</td><td></td></tr>
<tr><td>[180]</td><td>Local reference active</td><td>Active when parameter 3-13 Reference Site is [2] Local or when parameter 3-13 Reference Site is [0] Linked to hand/auto, at the same time as the LCP is in hand-on mode.</td></tr>
<tr><td>[181]</td><td>Remote reference active</td><td>Active when parameter 3-13 Reference Site is [1] Remote or [0] Linked to hand/auto, while the LCP is in auto-on mode.</td></tr>
<tr><td>[182]</td><td>Start command</td><td>Active when there is an active start command and no stop command.</td></tr>
</table>
</div>

<span id="page-430"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[183]</td><td>Drive stopped</td><td>A stop command (jog, stop, qstop, coast) is issued – and not from the SLC itself.</td></tr>
<tr><td>[185]</td><td>Drive in hand mode</td><td>Active when the drive is in hand-on mode.</td></tr>
<tr><td>[186]</td><td>Drive in auto mode</td><td>Active when the drive is in auto-on mode.</td></tr>
<tr><td>[187]</td><td>Start command given</td><td></td></tr>
<tr><td>[190]</td><td>Digital input X30/2</td><td></td></tr>
<tr><td>[191]</td><td>Digital input X30/3</td><td></td></tr>
<tr><td>[192]</td><td>Digital input X30/4</td><td></td></tr>
<tr><td>[193]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[194]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[195]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[196]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[197]</td><td>Digital input X46/9</td><td></td></tr>
<tr><td>[198]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[199]</td><td>Digital input X46/13</td><td></td></tr>
<tr><td>[212]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is only available with software version 48.2X<br>and newer.<br>Homing is completed with the selected homing function (parameter 17-80 Homing Function).</td></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available with software version 48.2X<br>and newer.<br>Positioning is completed and the on-target signal is sent when the actual position is within parameter 3-05 On Reference Window for the duration of parameter 3-09 On Target Time and the actual speed does not exceed parameter 3-05 On Reference Window.</td></tr>
<tr><td>[224]</td><td>Position error</td><td>NOTE: This option is only available with software version 48.2X<br>and newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position Error for the time set in parameter 4-72 Position Error Timeout.</td></tr>
<tr><td>[225]</td><td>Position limit</td><td>NOTE: This option is only available with software version 48.2X<br>and newer.<br>The position is outside the limits set in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
</table>
</div>

<span id="page-431"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available with software version 48.2X<br>and newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>NOTE: This option is only available with software version 48.2X<br>and newer.<br>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[249]</td><td>Therm. sensor temp.</td><td></td></tr>
</table>
</div>

## 13-11 Comparator Operator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the operator to be used in the comparison. This is an array parameter containing comparator operators 0–5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>&lt;</td><td>NOTE: If [20] Alarm number or [21] Warning number is selected in parameter 13-10 Comparator Operand, [0] &lt; cannot be selected in this parameter.<br>The result of the evaluation is true when the variable selected in parameter 13-10 Comparator Operand is smaller than the fixed value in parameter 13-12 Comparator Value. The result is false if the variable selected in parameter 13-10 Comparator Operand<br>is greater than the fixed value in parameter 13-12 Comparator Value.</td></tr>
<tr><td>[1]</td><td>≂ (equal)</td><td>The result of the evaluation is true when the variable selected in parameter 13-10 Comparator Operand is approximately equal to the fixed value in parameter 13-12 Comparator Value.</td></tr>
<tr><td>[2]</td><td>&gt;</td><td>NOTE: If [20] Alarm number or [21] Warning number is selected in parameter 13-10 Comparator Operand, [2] &gt; cannot be selected in this parameter.<br>Inverse logic of option [0] &lt;.</td></tr>
<tr><td>[5]</td><td>TRUE longer than..</td><td></td></tr>
<tr><td>[6]</td><td>FALSE longerthan..</td><td></td></tr>
<tr><td>[7]</td><td>TRUE shorter than..</td><td></td></tr>
<tr><td>[8]</td><td>FALSE shorter than..</td><td></td></tr>
</table>
</div>

## 13-12 Comparator Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
</table>
</div>

<span id="page-432"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the trigger level for the variable that is monitored by this comparator. This is an array parameter containing comparator values 0–9.
