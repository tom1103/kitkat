# 6.14.6 13-4* Logic Rules

Combine up to 3 boolean inputs (true/false inputs) from timers, comparators, digital inputs, status bits, and events using the logical operators AND, OR, and NOT. Select boolean inputs for the calculation in parameter 13-40 Logic Rule Boolean 1, parameter 13-42 Logic Rule Boolean 2, and parameter 13-44 Logic Rule Boolean 3. Define the operators used to logically combine the selected inputs in parameter 13-41 Logic Rule Operator 1 and parameter 13-43 Logic Rule Operator 2.

![](../../_img/p0441-09.png){width=682px}

**Figure 86: Logic Rules**

## Priority of calculation

The results of parameter 13-40 Logic Rule Boolean 1, parameter 13-41 Logic Rule Operator 1, and parameter 13-42 Logic Rule Boolean 2 are calculated first. The outcome (true/false) of this calculation is combined with the settings of parameter 13-43 Logic Rule Operator 2 and parameter 13-44 Logic Rule Boolean 3, yielding the final result (true/false) of the logic rule.

## 13-40 Logic Rule Boolean 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-442"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Select the 1st boolean (true or false) input for the selected logic rule. See parameter 13-01 Start Event and parameter 13-02 Stop Event for more information.</td></tr>
<tr><td>[1]</td><td>True</td><td></td></tr>
<tr><td>[2]</td><td>Running</td><td></td></tr>
<tr><td>[3]</td><td>In range</td><td></td></tr>
<tr><td>[4]</td><td>On reference</td><td></td></tr>
<tr><td>[5]</td><td>Torque limit</td><td></td></tr>
<tr><td>[6]</td><td>Current limit</td><td></td></tr>
<tr><td>[7]</td><td>Out of current range</td><td></td></tr>
<tr><td>[8]</td><td>Below I low</td><td></td></tr>
<tr><td>[9]</td><td>Above I high</td><td></td></tr>
<tr><td>[10]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[11]</td><td>Below speed low</td><td></td></tr>
<tr><td>[12]</td><td>Above speed high</td><td></td></tr>
<tr><td>[13]</td><td>Out of feedb. range</td><td></td></tr>
<tr><td>[14]</td><td>Below feedb. low</td><td></td></tr>
<tr><td>[15]</td><td>Above feedb. high</td><td></td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td></td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td></td></tr>
<tr><td>[18]</td><td>Reversing</td><td></td></tr>
<tr><td>[19]</td><td>Warning</td><td></td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td></td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td></td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td></td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td></td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td></td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td></td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td></td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td></td></tr>
<tr><td>[30]</td><td>SL time-out 0</td><td></td></tr>
<tr><td>[31]</td><td>SL time-out 1</td><td></td></tr>
<tr><td>[32]</td><td>SL time-out 2</td><td></td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td></td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td></td></tr>
</table>
</div>

![](../../_img/p0442-02.png){width=701px}

<span id="page-443"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td></td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td></td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td></td></tr>
<tr><td>[39]</td><td>Start command</td><td></td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td></td></tr>
<tr><td>[41]</td><td>Reset trip</td><td></td></tr>
<tr><td>[42]</td><td>Auto-reset trip</td><td></td></tr>
<tr><td>[43]</td><td>OK key</td><td>[OK] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[44]</td><td>Reset key</td><td>[Reset] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[45]</td><td>Left key</td><td>[◄] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[46]</td><td>Right key</td><td>[►] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[47]</td><td>Up key</td><td>[▲] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[48]</td><td>Down key</td><td>[▼] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Use the result of comparator 4.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Use the result of comparator 5.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Use the result of logic rule 4.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Use the result of logic rule 5.</td></tr>
<tr><td>[70]</td><td>SL time-out 3</td><td></td></tr>
<tr><td>[71]</td><td>SL time-out 4</td><td></td></tr>
<tr><td>[72]</td><td>SL time-out 5</td><td></td></tr>
<tr><td>[73]</td><td>SL time-out 6</td><td></td></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td></td></tr>
<tr><td>[75]</td><td>Start command given</td><td></td></tr>
<tr><td>[76]</td><td>Digital input X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Digital input X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Digital input X30/4</td><td></td></tr>
<tr><td>[79]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[80]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[81]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[82]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[83]</td><td>Digital input X46/9</td><td></td></tr>
<tr><td>[84]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[85]</td><td>Digital input X46/13</td><td></td></tr>
</table>
</div>

<span id="page-444"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[90]|ATEX ETR cur. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[91]|ATEX ETR cur. alarm|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[92]|ATEX ETR freq. warning|Available if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[93]|ATEX ETR freq. alarm|Available if parameter1-90 Motor Thermal Protectionis set to<br>[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[94]|RS Flipflop 0|See parameter group13-1* Comparators.|
|[95]|RS Flipflop 1|See parameter group13-1* Comparators.|
|[96]|RS Flipflop 2|See parameter group13-1* Comparators.|
|[97]|RS Flipflop 3|See parameter group13-1* Comparators.|
|[98]|RS Flipflop 4|See parameter group13-1* Comparators.|
|[99]|RS Flipflop 5|See parameter group13-1* Comparators.|
|[100]|RS Flipflop 6|See parameter group13-1* Comparators.|
|[101]|RS Flipflop 7|See parameter group13-1* Comparators.|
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

NOTE: This option is only available with software version 48.2X or newer. Homing is completed with the selected homing function (parameter 17-80 Homing Function).

<span id="page-445"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Positioning is completed and the on target signal is sent when the actual position is within parameter 3-05 On Reference Window for the duration of parameter 3-09 On Target Time and the actual speed does not exceed parameter 3-05 On Reference Window.</td></tr>
<tr><td>[224]</td><td>Position error</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position Error for the time set in parameter 4-72 Position Error Timeout.</td></tr>
<tr><td>[225]</td><td>Position limit</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>The position is outside the limits set in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic rule 7</td><td></td></tr>
<tr><td>[234]</td><td>Logic rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic rule 9</td><td></td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
<tr><td>[238]</td><td>RS flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[241]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[242]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[243]</td><td>SL digital output D</td><td></td></tr>
</table>
</div>

<span id="page-446"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>

## 13-41 Logic Rule Operator 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the 1st logical operator to use on the boolean inputs from parameter 13-40 Logic Rule Boolean 1 and parameter 13-42 Logic Rule Boolean 2. Parameter numbers in square brackets stand for the boolean inputs of parameters in parameter group 13-** Smart Logic Control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DISABLED</td><td>Ignores<br>• Parameter 13-42 Logic Rule Boolean 2.<br>• Parameter 13-43 Logic Rule Operator 2.<br>• Parameter 13-44 Logic Rule Boolean 3.</td></tr>
<tr><td>[1]</td><td>AND</td><td>Evaluates the expression [13-40] AND [13-42].</td></tr>
<tr><td>[2]</td><td>OR</td><td>Evaluates the expression [13-40] OR [13-42].</td></tr>
<tr><td>[3]</td><td>AND NOT</td><td>Evaluates the expression [13-40] AND NOT [13-42].</td></tr>
<tr><td>[4]</td><td>OR NOT</td><td>Evaluates the expression [13-40] OR NOT [13-42].</td></tr>
<tr><td>[5]</td><td>NOT AND</td><td>Evaluates the expression NOT [13-40] AND [13-42].</td></tr>
<tr><td>[6]</td><td>NOT OR</td><td>Evaluates the expression NOT [13-40] OR [13-42].</td></tr>
<tr><td>[7]</td><td>NOT AND NOT</td><td>Evaluates the expression NOT [13-40] AND NOT [13-42].</td></tr>
<tr><td>[8]</td><td>NOT OR NOT</td><td>Evaluates the expression NOT [13-40] OR NOT [13-42].</td></tr>
</table>
</div>

## 13-42 Logic Rule Boolean 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Select the 2nd boolean (true or false) input for the selected logic rule. See parameter 13-01 Start Event and parameter 13-02 Stop Event for more information.</td></tr>
<tr><td>[1]</td><td>True</td><td></td></tr>
<tr><td>[2]</td><td>Running</td><td></td></tr>
<tr><td>[3]</td><td>In range</td><td></td></tr>
<tr><td>[4]</td><td>On reference</td><td></td></tr>
<tr><td>[5]</td><td>Torque limit</td><td></td></tr>
</table>
</div>

![](../../_img/p0446-08.png){width=701px}

<span id="page-447"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Current limit</td><td></td></tr>
<tr><td>[7]</td><td>Out of current range</td><td></td></tr>
<tr><td>[8]</td><td>Below I low</td><td></td></tr>
<tr><td>[9]</td><td>Above I high</td><td></td></tr>
<tr><td>[10]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[11]</td><td>Below speed low</td><td></td></tr>
<tr><td>[12]</td><td>Above speed high</td><td></td></tr>
<tr><td>[13]</td><td>Out of feedb. range</td><td></td></tr>
<tr><td>[14]</td><td>Below feedb. low</td><td></td></tr>
<tr><td>[15]</td><td>Above feedb. high</td><td></td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td></td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td></td></tr>
<tr><td>[18]</td><td>Reversing</td><td></td></tr>
<tr><td>[19]</td><td>Warning</td><td></td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td></td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td></td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td></td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td></td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td></td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td></td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td></td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td></td></tr>
<tr><td>[30]</td><td>SL time-out 0</td><td></td></tr>
<tr><td>[31]</td><td>SL time-out 1</td><td></td></tr>
<tr><td>[32]</td><td>SL time-out 2</td><td></td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td></td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td></td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td></td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td></td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td></td></tr>
<tr><td>[39]</td><td>Start command</td><td></td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td></td></tr>
<tr><td>[41]</td><td>Reset trip</td><td></td></tr>
</table>
</div>

<span id="page-448"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[42]</td><td>Auto-reset trip</td><td></td></tr>
<tr><td>[43]</td><td>OK key</td><td>[OK] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[44]</td><td>Reset key</td><td>[Reset] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[45]</td><td>Left key</td><td>[◄] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[46]</td><td>Right key</td><td>[►] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[47]</td><td>Up key</td><td>[▲] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[48]</td><td>Down key</td><td>[▼] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Use the result of comparator 4.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Use the result of comparator 5.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Use the result of logic rule 4.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Use the result of logic rule 5.</td></tr>
<tr><td>[70]</td><td>SL time-out 3</td><td></td></tr>
<tr><td>[71]</td><td>SL time-out 4</td><td></td></tr>
<tr><td>[72]</td><td>SL time-out 5</td><td></td></tr>
<tr><td>[73]</td><td>SL time-out 6</td><td></td></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td></td></tr>
<tr><td>[75]</td><td>Start command given</td><td></td></tr>
<tr><td>[76]</td><td>Digital input X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Digital input X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Digital input X30/4</td><td></td></tr>
<tr><td>[79]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[80]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[81]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[82]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[83]</td><td>Digital input X46/9</td><td></td></tr>
<tr><td>[84]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[85]</td><td>Digital input X46/13</td><td></td></tr>
<tr><td>[90]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[91]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[92]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[93]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
</table>
</div>

![](../../_img/p0448-02.png){width=701px}

<span id="page-449"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[102]</td><td>Relay 1</td><td></td></tr>
<tr><td>[103]</td><td>Relay 2</td><td></td></tr>
<tr><td>[104]</td><td>Relay 3</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[105]</td><td>Relay 4</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[106]</td><td>Relay 5</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[107]</td><td>Relay 6</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[108]</td><td>Relay 7</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[109]</td><td>Relay 8</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[110]</td><td>Relay 9</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[212]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Homing is completed with the selected homing function (parameter 17-80 Homing Function).</td></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Positioning is completed and the on target signal is sent when the actual position is within parameter 3-05 On Reference Window for the duration of parameter 3-09 On Target Time and the actual speed does not exceed parameter 3-05 On Reference Window.</td></tr>
<tr><td>[224]</td><td>Position error</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position Error for the time set in parameter 4-72 Position Error Timeout.</td></tr>
<tr><td>[225]</td><td>Position limit</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>The position is outside the limits set in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
</table>
</div>

![](../../_img/p0449-02.png){width=720px}

<span id="page-450"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic rule 7</td><td></td></tr>
<tr><td>[234]</td><td>Logic rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic rule 9</td><td></td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
<tr><td>[238]</td><td>RS flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[241]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[242]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[243]</td><td>SL digital output D</td><td></td></tr>
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>

## 13-43 Logic Rule Operator 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the 2nd logical operator to be used on the boolean input calculated in:

- Parameter 13-40 Logic Rule Boolean 1.

- Parameter 13-41 Logic Rule Operator 1.

- Parameter 13-42 Logic Rule Boolean 2.

- [13-44] signifies the boolean input of parameter 13-44 Logic Rule Boolean 3. [13-40/13-42] signifies the boolean input calculated in:

- Parameter 13-40 Logic Rule Boolean 1.

- Parameter 13-41 Logic Rule Operator 1.

- Parameter 13-42 Logic Rule Boolean 2.

<span id="page-451"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DISABLED</td><td></td></tr>
<tr><td>[1]</td><td>AND</td><td></td></tr>
<tr><td>[2]</td><td>OR</td><td></td></tr>
<tr><td>[3]</td><td>AND NOT</td><td></td></tr>
<tr><td>[4]</td><td>OR NOT</td><td></td></tr>
<tr><td>[5]</td><td>NOT AND</td><td></td></tr>
<tr><td>[6]</td><td>NOT OR</td><td></td></tr>
<tr><td>[7]</td><td>NOT AND NOT</td><td></td></tr>
<tr><td>[8]</td><td>NOT OR NOT</td><td></td></tr>
</table>
</div>

## 13-44 Logic Rule Boolean 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Converison index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Select the 3rd boolean (true or false) input for the selected logic rule. See parameter 13-01 Start Event (options [0] False–[61] Logic rule 5) and parameter 13-02 Stop Event (options [70] SL Time-out 3–[75] Start command given) for more information.</td></tr>
<tr><td>[1]</td><td>True</td><td></td></tr>
<tr><td>[2]</td><td>Running</td><td></td></tr>
<tr><td>[3]</td><td>In range</td><td></td></tr>
<tr><td>[4]</td><td>On reference</td><td></td></tr>
<tr><td>[5]</td><td>Torque limit</td><td></td></tr>
<tr><td>[6]</td><td>Current limit</td><td></td></tr>
<tr><td>[7]</td><td>Out of current range</td><td></td></tr>
<tr><td>[8]</td><td>Below I low</td><td></td></tr>
<tr><td>[9]</td><td>Above I high</td><td></td></tr>
<tr><td>[10]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[11]</td><td>Below speed low</td><td></td></tr>
<tr><td>[12]</td><td>Above speed high</td><td></td></tr>
<tr><td>[13]</td><td>Out of feedb. range</td><td></td></tr>
<tr><td>[14]</td><td>Below feedb. low</td><td></td></tr>
<tr><td>[15]</td><td>Above feedb. high</td><td></td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td></td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td></td></tr>
<tr><td>[18]</td><td>Reversing</td><td></td></tr>
</table>
</div>

![](../../_img/p0451-04.png){width=720px}

<span id="page-452"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[19]</td><td>Warning</td><td></td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td></td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td></td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td></td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td></td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td></td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td></td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td></td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td></td></tr>
<tr><td>[30]</td><td>SL time-out 0</td><td></td></tr>
<tr><td>[31]</td><td>SL time-out 1</td><td></td></tr>
<tr><td>[32]</td><td>SL time-out 2</td><td></td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td></td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td></td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td></td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td></td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td></td></tr>
<tr><td>[39]</td><td>Start command</td><td></td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td></td></tr>
<tr><td>[41]</td><td>Reset trip</td><td></td></tr>
<tr><td>[42]</td><td>Auto-reset trip</td><td></td></tr>
<tr><td>[43]</td><td>OK key</td><td>[OK] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[44]</td><td>Reset key</td><td>[Reset] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[45]</td><td>Left key</td><td>[◄] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[46]</td><td>Right key</td><td>[►] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[47]</td><td>Up key</td><td>[▲] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[48]</td><td>Down key</td><td>[▼] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Use the result of comparator 4.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Use the result of comparator 5.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Use the result of logic rule 4.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Use the result of logic rule 5.</td></tr>
<tr><td>[70]</td><td>SL time-out 3</td><td></td></tr>
<tr><td>[71]</td><td>SL time-out 4</td><td></td></tr>
</table>
</div>

<span id="page-453"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[72]</td><td>SL time-out 5</td><td></td></tr>
<tr><td>[73]</td><td>SL time-out 6</td><td></td></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td></td></tr>
<tr><td>[75]</td><td>Start command given</td><td></td></tr>
<tr><td>[76]</td><td>Digital input X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Digital input X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Digital input X30/4</td><td></td></tr>
<tr><td>[79]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[80]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[81]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[82]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[83]</td><td>Digital input X46/9</td><td></td></tr>
<tr><td>[84]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[85]</td><td>Digital input X46/13</td><td></td></tr>
<tr><td>[90]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[91]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[92]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[93]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[102]</td><td>Relay 1</td><td></td></tr>
<tr><td>[103]</td><td>Relay 2</td><td></td></tr>
<tr><td>[104]</td><td>Relay 3</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[105]</td><td>Relay 4</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[106]</td><td>Relay 5</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
</table>
</div>

![](../../_img/p0453-02.png){width=720px}

<span id="page-454"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[107]</td><td>Relay 6</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[108]</td><td>Relay 7</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[109]</td><td>Relay 8</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[110]</td><td>Relay 9</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[212]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Homing is completed with the selected homing function (parameter 17-80 Homing Function).</td></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Positioning is completed and the on target signal is sent when the actual position is within parameter 3-05 On Reference Window for the duration of parameter 3-09 On Target Time and the actual speed does not exceed parameter 3-05 On Reference Window.</td></tr>
<tr><td>[224]</td><td>Position error</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position Error for the time set in parameter 4-72 Position Error Timeout.</td></tr>
<tr><td>[225]</td><td>Position limit</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>The position is outside the limits set in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic rule 7</td><td></td></tr>
<tr><td>[234]</td><td>Logic rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic rule 9</td><td></td></tr>
</table>
</div>

![](../../_img/p0454-02.png){width=701px}

<span id="page-455"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
<tr><td>[238]</td><td>RS flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[241]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[242]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[243]</td><td>SL digital output D</td><td></td></tr>
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>
