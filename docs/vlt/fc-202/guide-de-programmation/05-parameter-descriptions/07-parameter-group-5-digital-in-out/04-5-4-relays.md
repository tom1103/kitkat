# 5.7.4 5-4* Relays

Parameters for configuring the timing and the output functions for the relays.

## 5-40 Function Relays

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select options to define the function of the relays. The selection of each mechanical relay is realized in an array parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>All digital and relay outputs are by default set to No Operation.</td></tr>
<tr><td>[1]</td><td>Control ready</td><td>The control card is ready.</td></tr>
</table>
</div>

<span id="page-170"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Drive ready</td><td>The drive is ready to operate. Mains and control supplies are OK.</td></tr>
<tr><td>[3]</td><td>Drive rdy/rem ctrl</td><td>The drive is ready for operation and is in auto-on mode.</td></tr>
<tr><td>[4]</td><td>Standby/no warning</td><td>The drive is ready for operation. No start or stop command is given (start/disable). There are no warnings.</td></tr>
<tr><td>[5]</td><td>Running</td><td>The motor is running, and shaft torque is present.</td></tr>
<tr><td>[6]</td><td>Running/no warning</td><td>Output speed is higher than the speed set in parameter 1-81 Min Speed for Function at Stop [RPM]. The motor runs and there are no warnings.</td></tr>
<tr><td>[8]</td><td>Run on ref/no warn</td><td>The motor runs at reference speed. No warnings.</td></tr>
<tr><td>[9]</td><td>Alarm</td><td>An alarm activates the output. No warnings.</td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td>An alarm or a warning activates the output.</td></tr>
<tr><td>[11]</td><td>At torque limit</td><td>The torque limit set in parameter 4-16 Torque<br>Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode has been exceeded.</td></tr>
<tr><td>[12]</td><td>Out of current range</td><td>The motor current is outside the range set in parameter 4-18 Current Limit.</td></tr>
<tr><td>[13]</td><td>Below current, low</td><td>The motor current is lower than set in parameter 4-50 Warning Current Low.</td></tr>
<tr><td>[14]</td><td>Above current, high</td><td>The motor current is higher than set in parameter 4-51 Warning Current High.</td></tr>
<tr><td>[15]</td><td>Out of speed range</td><td>Output speed/frequency is outside the frequency range set in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[16]</td><td>Below speed, low</td><td>Output speed is lower than the setting in parameter 4-52 Warning Speed Low.</td></tr>
<tr><td>[17]</td><td>Above speed, high</td><td>Output speed is higher than the setting in parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[18]</td><td>Out of feedb. range</td><td>Feedback is outside the range set in parameter 4-56 Warning Feedback Low and parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[19]</td><td>Below feedback, low</td><td>Feedback is below the limit set in parameter 4-56 Warning Feedback Low.</td></tr>
<tr><td>[20]</td><td>Above feedback, high</td><td>Feedback is above the limit set in parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td>Thermal warning turns on when the temperature exceeds the limit either in motor, drive, brake resistor, or connected thermistor.</td></tr>
<tr><td>[25]</td><td>Reverse</td><td>The motor runs (or is ready to run) clockwise when logic = 0 and counterclockwise when logic = 1. The output changes as soon as the reversing signal is applied.</td></tr>
</table>
</div>

<span id="page-171"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[26]</td><td>Bus OK</td><td>Active communication (no timeout) via the serial communication port.</td></tr>
<tr><td>[27]</td><td>Torque limit &amp; stop</td><td>Use for performing a coasted stop in a torque limit condition. If the drive has received a stop signal and is in torque limit, the signal is logic 0.</td></tr>
<tr><td>[28]</td><td>Brake, no brake war</td><td>Brake is active and there are no warnings.</td></tr>
<tr><td>[29]</td><td>Brake ready, no fault</td><td>Brake is ready for operation and there are no faults.</td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td>Output is logic 1 when the brake IGBT is short-circuited. Use this function to protect the drive if there is a fault on the brake module. Use the digital output/relay to cut out the main voltage from the drive.</td></tr>
<tr><td>[33]</td><td>Safe stop active</td><td>Indicates that the Safe Torque Off on terminal 37 has been activated.</td></tr>
<tr><td>[35]</td><td>External interlock</td><td>The external interlock function has been activated via 1 of the digital inputs.</td></tr>
<tr><td>[36]</td><td>Control word bit 11</td><td>Activate relay 1 by control word from fieldbus.<br>No other functional impact in the drive. Typical application: Controlling auxiliary device from fieldbus. The function is valid when [0] FC profile in parameter 8-10 Control Word Profile is selected.</td></tr>
<tr><td>[37]</td><td>Control word bit 12</td><td>Activate relay 2 by control word from fieldbus.<br>No other functional impact in the drive. Typical application: Controlling auxiliary device from fieldbus. The function is valid when [0] FC profile in parameter 8-10 Control Word Profile is selected.</td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td>Active when the actual speed is outside the settings in parameter 4-52 Warning Speed Low to parameter 4-55 Warning Reference High.</td></tr>
<tr><td>[41]</td><td>Below reference, low</td><td>Active when the actual speed is below speed reference setting.</td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td>Active when actual speed is above speed reference setting.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Controls digital output/relay via bus. The state of the output is set in parameter 5-90 Digital and Relay Bus Control. The output state is retained in the event of a bus timeout.</td></tr>
<tr><td>[46]</td><td>Bus ctrl, 1 if timeout</td><td>Controls output via bus. The state of the output is set in parameter 5-90 Digital and Relay Bus Control. If a bus timeout occurs, the output state is set high (on).</td></tr>
<tr><td>[47]</td><td>Bus ctrl, 0 if timeout</td><td>Controls output via bus. The state of the output is set in parameter 5-90 Digital and Relay Bus Control. If a bus timeout occurs, the output state is set low (off).</td></tr>
</table>
</div>

<span id="page-172"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[51]</td><td>MCO controlled</td><td></td></tr>
<tr><td>[59]</td><td>Remote, enable, no TW</td><td></td></tr>
<tr><td>[60]</td><td>Comparator 0</td><td>See parameter group 13-1* Comparators. If comparator 0 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[61]</td><td>Comparator 1</td><td>See parameter group 13-1* Comparators. If comparator 1 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[62]</td><td>Comparator 2</td><td>See parameter group 13-1* Comparators. If comparator 2 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[63]</td><td>Comparator 3</td><td>See parameter group 13-1* Comparators. If comparator 3 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[64]</td><td>Comparator 4</td><td>See parameter group 13-1* Comparators. If comparator 4 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[65]</td><td>Comparator 5</td><td>See parameter group 13-1* Comparators. If comparator 5 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[66]</td><td>Comparator 6</td><td>See parameter group 13-1* Comparators. If comparator 6 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td>See parameter group 13-1* Comparators. If comparator 7 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td>See parameter group 13-1* Comparators. If comparator 8 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td>See parameter group 13-1* Comparators. If comparator 9 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[70]</td><td>Logic rule 0</td><td>See parameter group 13-4* Logic Rules. If logic rule 0 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[71]</td><td>Logic rule 1</td><td>See parameter group 13-4* Logic Rules. If logic rule 1 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td>See parameter group 13-4* Logic Rules. If logic rule 2 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td>See parameter group 13-4* Logic Rules. If logic rule 3 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
</table>
</div>

![](../../_img/p0172-02.png){width=702px}

<span id="page-173"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td>See parameter group 13-4* Logic Rules. If logic rule 4 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td>See parameter group 13-4* Logic Rules. If logic rule 5 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[76]</td><td>Logic rule 6</td><td>See parameter group 13-4* Logic Rules. If logic rule 6 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[77]</td><td>Logic rule 7</td><td>See parameter group 13-4* Logic Rules. If logic rule 7 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[78]</td><td>Logic rule 8</td><td>See parameter group 13-4* Logic Rules. If logic rule 8 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[79]</td><td>Logic rule 9</td><td>See parameter group 13-4* Logic Rules . If logic rule 9 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[80]</td><td>SL digital output A</td><td>See parameter 13-52 SL Controller Action. Output<br>A is low on smart logic action [32] Set digital out A low. Output A is high on smart logic action [38] Set digital out A high.</td></tr>
<tr><td>[81]</td><td>SL digital output B</td><td>See parameter 13-52 SL Controller Action. Output B is low on smart logic action [33] Set digital out B low. Output B is high on smart logic action [39] Set digital out B high.</td></tr>
<tr><td>[82]</td><td>SL digital output C</td><td>See parameter 13-52 SL Controller Action. Output<br>C is low on smart logic action [34] Set digital out C low. Output C is high on smart logic action [40] Set digital out C high.</td></tr>
<tr><td>[83]</td><td>SL digital output D</td><td>See parameter 13-52 SL Controller Action. Output<br>D is low on smart logic action [35] Set digital out D low. Output D is high on smart logic action [41] Set digital out D high.</td></tr>
<tr><td>[84]</td><td>SL digital output E</td><td>See parameter 13-52 SL Controller Action. Output E is low on smart logic action [36] Set digital out E low. Output E is high on smart logic action [42] Set digital out E high.</td></tr>
<tr><td>[85]</td><td>SL digital output F</td><td>See parameter 13-52 SL Controller Action. Output F is low on smart logic action [37] Set digital out F low. Output F is high on smart logic action [43] Set digital out F high.</td></tr>
<tr><td>[150]</td><td>CBM warning</td><td></td></tr>
</table>
</div>

<span id="page-174"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[152]</td><td>ATEX ETR freq. alarm</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[155]</td><td>Verifying flow</td><td></td></tr>
<tr><td>[160]</td><td>No alarm</td><td>The output is high when no alarm is present.</td></tr>
<tr><td>[161]</td><td>Running reverse</td><td>The output is high when the drive is running counterclockwise (the logical product of the status bits running AND reverse).</td></tr>
<tr><td>[164]</td><td>Local ref active, not OFF</td><td></td></tr>
<tr><td>[165]</td><td>Local ref active</td><td>The output is high when parameter 3-13 Reference Site is set to [2] Local or when parameter 3-13 Reference Site is set to [0] Linked to hand/auto at the same time as the LCP is in hand-on mode.</td></tr>
<tr><td>[166]</td><td>Remote ref active</td><td>The output is high when parameter 3-13 Reference Site is set to [1] Remote or [0] Linked to hand/auto while the LCP is in auto-on mode.</td></tr>
<tr><td>[167]</td><td>Start command activ</td><td>The output is high when there is an active start command (via digital input, bus connection, [Hand On], or [Auto On]), and no stop command is active.</td></tr>
<tr><td>[168]</td><td>Hand/Off</td><td>The output is high when the drive is in hand-on mode (as indicated by the LED light above [Hand On]).</td></tr>
<tr><td>[169]</td><td>Auto mode</td><td>The output is high when the drive is in auto-on mode (as indicated by the LED light above [Auto On]).</td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS flipflop 8</td><td></td></tr>
<tr><td>[179]</td><td>RS flipflop 9</td><td></td></tr>
<tr><td>[180]</td><td>Clock fault</td><td>The clock function has been reset to default (2000-01-01) because of a power failure.</td></tr>
</table>
</div>

<span id="page-175"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[181]</td><td>Prev. maintenance</td><td>One or more of the preventive maintenance events programmed in parameter 23-10 Maintenance Item has passed the time for the specified action in parameter 23-22 Maintenance Action.</td></tr>
<tr><td>[183]</td><td>Pre/post lube</td><td></td></tr>
<tr><td>[188]</td><td>AHF capacitor connect</td><td></td></tr>
<tr><td>[189]</td><td>External fan control</td><td>The internal logics for internal fan control is transferred to this output to make it possible to control an external fan (relevant for hp duct cooling).</td></tr>
<tr><td>[190]</td><td>No-flow</td><td></td></tr>
<tr><td>[191]</td><td>Dry pump</td><td></td></tr>
<tr><td>[192]</td><td>End of curve</td><td></td></tr>
<tr><td>[193]</td><td>Sleep mode</td><td>The drive/system has entered sleep mode. See parameter group 22-4* Sleep Mode.</td></tr>
<tr><td>[194]</td><td>Broken belt</td><td>A broken-belt condition has been detected. Enable this function in parameter 22-60 Broken Belt Function.</td></tr>
<tr><td>[195]</td><td>Bypass valve control</td><td></td></tr>
<tr><td>[196]</td><td>Fire mode</td><td>The drive operates in fire mode. See parameter group 24-0* Fire Mode.</td></tr>
<tr><td>[197]</td><td>Fire mode was act.</td><td>The drive has been operating in fire mode. In software version 7.2X, this output is only active 1 min after fire mode is stopped. See parameter group 24-0* Fire Mode.</td></tr>
<tr><td>[198]</td><td>Drive bypass</td><td>To be used as signal for activating an external electromechanical bypass, switching the motor direct on line. See parameter group 24-1* Drive Bypass.<br><strong>NOTICE</strong><br><strong>LOSS OF CERTIFICATION</strong><br>If enabling the drive bypass function, the<br>drive is no longer certified for using the Safe Torque Off in versions where included.</td></tr>
<tr><td>[199]</td><td>Pipe filling</td><td></td></tr>
<tr><td>[211]</td><td>Cascade pump 1</td><td></td></tr>
<tr><td>[212]</td><td>Cascade pump 2</td><td></td></tr>
<tr><td>[213]</td><td>Cascade pump 3</td><td></td></tr>
<tr><td>[214]</td><td>Cascade pump 4</td><td></td></tr>
<tr><td>[215]</td><td>Cascade pump 5</td><td></td></tr>
<tr><td>[216]</td><td>Cascade pump 6</td><td></td></tr>
<tr><td>[217]</td><td>Cascade pump 7</td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.01 s</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0176-10.png){width=701px}

<span id="page-177"></span>

Enter the delay of the relay cutout time. Select 1 of 2 internal mechanical relays in an array function. See parameter 5-40 Function Relay for details. If the selected event condition changes before a delay timer expires, the relay output is unaffected.

![](../../_img/p0177-02.png){width=682px}

**Figure 59: Off Delay, Relay**

If the selected event condition changes before the on delay or off delay timer expires, the relay output is unaffected.
