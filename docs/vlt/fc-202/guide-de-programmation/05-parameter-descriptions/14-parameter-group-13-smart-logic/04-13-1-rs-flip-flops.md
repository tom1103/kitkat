# 5.14.4 13-1* RS Flip Flops

The reset/set flip flops hold the signal until set/reset.

![](../../_img/p0296-06.png){width=683px}

**Figure 76: Reset/Set Flip Flops**

Two parameters are used and the output can be used in the logic rules and as events.

![](../../_img/p0296-09.png){width=683px}

**Figure 77: Flip Flop Outputs**

The 2 operators can be selected from a long list. As a special case, the same digital input can be used as both set and reset, making it possible to use the same digital input as start/stop. The following settings can be used to set up the same digital input (for example, DI32) as start/stop.

**Table 40: Operators**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Notes</strong></th></tr>
<tr><td>Parameter 13-00 SL Controller Mode</td><td>[1] On</td><td>–</td></tr>
<tr><td>Parameter 13-01 Start Event[0]</td><td>True</td><td>–</td></tr>
<tr><td>Parameter 13-02 Stop Event [0]</td><td>False</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Parameter 13-40 Logic Rule Boolean 1 [0]</td><td>[37] Digital input DI32</td><td>–</td></tr>
<tr><td>Parameter 13-42 Logic Rule Boolean 2 [0]</td><td>[2] Running</td><td>–</td></tr>
<tr><td>Parameter 13-41 Logic Rule Operator 1 [0]</td><td>[3] AND NOT</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Parameter 13-40 Logic Rule Boolean 1 [1]</td><td>[37] Digital input DI32</td><td>–</td></tr>
<tr><td>Parameter 13-42 Logic Rule Boolean 2 [1]</td><td>[2] Running</td><td>–</td></tr>
</table>
</div>

<span id="page-297"></span>

**Table 40: Operators - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Notes</strong></th></tr>
<tr><td>Parameter 13-41 Logic Rule Operator 1 [1]</td><td>[1] AND</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Parameter 13-15 RS-FF Operand S[0]</td><td>[26] Logic rule 0</td><td>Output from parameter 13-41 Logic Rule Operator 1 [0].</td></tr>
<tr><td>Parameter 13-16 RS-FF Operand R[0]</td><td>[27] Logic rule 1</td><td>Output from parameter 13-41 Logic Rule Operator 1 [1].</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Parameter 13-51 SL Controller 1 Event [0]</td><td>[94] RS Flipflop 0</td><td>Output from parameter 13-15 RSFF Operand S and parameter 13-16 RSFF Operand R.</td></tr>
<tr><td>Parameter 13-52 SL Controller 1 Action [0]</td><td>[22] Run</td><td>–</td></tr>
<tr><td colspan="3"></td></tr>
<tr><td>Parameter 13-51 SL Controller 1 Event [1]</td><td>[27] Logic rule 1</td><td>–</td></tr>
<tr><td>Parameter 13-52 SL Controller 1 Action [1]</td><td>[24] Stop</td><td>–</td></tr>
</table>
</div>

## 13-15 RS-FF Operand S

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the boolean (true or false) input to deactivate smart logic control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Enter the fixed value of false in the logic rule.</td></tr>
<tr><td>[1]</td><td>True</td><td>Enter the fixed value of true in the logic rule.</td></tr>
<tr><td>[2]</td><td>Running</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[3]</td><td>In range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[4]</td><td>On reference</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[5]</td><td>Torque limit</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[6]</td><td>Current limit</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[7]</td><td>Out of current range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[8]</td><td>Below I low</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[9]</td><td>Above I high</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[10]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[11]</td><td>Below speed low</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[12]</td><td>Above speed high</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[13]</td><td>Out of feedb. range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[14]</td><td>Below feedb. low</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[15]</td><td>Above feedb. high</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
</table>
</div>

<span id="page-298"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[16]</td><td>Thermal warning</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[18]</td><td>Reversing</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[19]</td><td>Warning</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td>Use the result of comparator 0 in the logic rule.</td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td>Use the result of comparator 1 in the logic rule.</td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td>Use the result of comparator 2 in the logic rule.</td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td>Use the result of comparator 3 in the logic rule.</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td>Use the result of logic rule 0 in the logic rule.</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td>Use the result of logic rule 1 in the logic rule.</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td>Use the result of logic rule 2 in the logic rule.</td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td>Use the result of logic rule 3 in the logic rule.</td></tr>
<tr><td>[30]</td><td>SL time-out 0</td><td>Use the result of timer 0 in the logic rule.</td></tr>
<tr><td>[31]</td><td>SL time-out 1</td><td>Use the result of timer 1 in the logic rule.</td></tr>
<tr><td>[32]</td><td>SL timeout 2</td><td>Use the result of timer 2 in the logic rule.</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td>Use the value of DI18 in the logic rule (high=true).</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td>Use the value of DI19 in the logic rule (high=true).</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td>Use the value of DI27 in the logic rule (high=true).</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>Use the value of DI29 in the logic rule (high=true).</td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td>Use the value of DI32 in the logic rule (high=true).</td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td>Use the value of DI33 in the logic rule (high=true).</td></tr>
<tr><td>[39]</td><td>Start command</td><td>This event is true if the drive is started (either via digital input, fieldbus, or other).</td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td>This event is true if the drive is stopped or coasted (either via digial input, fieldbus, or other).</td></tr>
<tr><td>[41]</td><td>Reset trip</td><td>This event is true if the drive is tripped (but not trip locked) and [Reset] is pressed.</td></tr>
<tr><td>[42]</td><td>Auto-reset trip</td><td>This event is true if the drive is tripped (but not trip locked) and an automatic reset is issued.</td></tr>
<tr><td>[43]</td><td>OK key</td><td>This event is true if [OK] is pressed.</td></tr>
<tr><td>[44]</td><td>Reset key</td><td>This event is true if [Reset] is pressed.</td></tr>
<tr><td>[45]</td><td>Left key</td><td>This event is true if [◄] is pressed.</td></tr>
<tr><td>[46]</td><td>Right key</td><td>The event is true if [►] is pressed.</td></tr>
<tr><td>[47]</td><td>Up key</td><td>The event is true if [▲] is pressed.</td></tr>
<tr><td>[48]</td><td>Down key</td><td>The event is true if [▼] is pressed.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Use the result of comparator 4 in the logic rule.</td></tr>
</table>
</div>

<span id="page-299"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Use the result of comparator 5 in the logic rule.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Use the result of logic rule 4 in the logic rule.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Use the result of logic rule 5 in the logic rule.</td></tr>
<tr><td>[70]</td><td>SL time-out 3</td><td>Smart logic controller time 3 is timed out.</td></tr>
<tr><td>[71]</td><td>SL time-out 4</td><td>Smart logic controller time 4 is timed out.</td></tr>
<tr><td>[72]</td><td>SL time-out 5</td><td>Smart logic controller time 5 is timed out.</td></tr>
<tr><td>[73]</td><td>SL time-out 6</td><td>Smart logic controller time 6 is timed out.</td></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td>Smart logic controller time 7 is timed out.</td></tr>
<tr><td>[75]</td><td>Start command given</td><td></td></tr>
<tr><td>[76]</td><td>Digital input X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Digital input X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Digital input X30/4</td><td></td></tr>
<tr><td>[80]</td><td>No flow</td><td></td></tr>
<tr><td>[81]</td><td>Dry pump</td><td></td></tr>
<tr><td>[82]</td><td>End of curve</td><td></td></tr>
<tr><td>[83]</td><td>Broken belt</td><td></td></tr>
<tr><td>[90]</td><td>ECB drive mode</td><td></td></tr>
<tr><td>[91]</td><td>ECB bypass mode</td><td></td></tr>
<tr><td>[92]</td><td>ECB test mode</td><td></td></tr>
<tr><td>[93]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[94]</td><td>RS flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[97]</td><td>RS flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[102]</td><td>Verifying flow</td><td></td></tr>
<tr><td>[103]</td><td>Relay 1</td><td></td></tr>
<tr><td>[104]</td><td>Relay 2</td><td></td></tr>
<tr><td>[105]</td><td>Relay 3</td><td></td></tr>
<tr><td>[106]</td><td>Relay 4</td><td></td></tr>
<tr><td>[107]</td><td>Relay 5</td><td></td></tr>
<tr><td>[108]</td><td>Relay 6</td><td></td></tr>
<tr><td>[109]</td><td>Relay 7</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[110]</td><td>Relay 8</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
</table>
</div>

<span id="page-300"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[111]</td><td>Relay 9</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[112]</td><td>System on ref</td><td></td></tr>
<tr><td>[125]</td><td>Digital input x46/1</td><td></td></tr>
<tr><td>[126]</td><td>Digital input x46/3</td><td></td></tr>
<tr><td>[127]</td><td>Digital input x46/5</td><td></td></tr>
<tr><td>[128]</td><td>Digital input x46/7</td><td></td></tr>
<tr><td>[129]</td><td>Digital input x46/9</td><td></td></tr>
<tr><td>[130]</td><td>Digital input x46/11</td><td></td></tr>
<tr><td>[131]</td><td>Digital input x46/13</td><td></td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If the alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td>Use the result of comparator 6 in the logic rule.</td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td>Use the result of comparator 7 in the logic rule.</td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td>Use the result of comparator 8 in the logic rule.</td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td>Use the result of comparator 9 in the logic rule.</td></tr>
<tr><td>[232]</td><td>Logic rule 6</td><td>Use the result of logic rule 6 in the logic rule.</td></tr>
<tr><td>[233]</td><td>Logic rule 7</td><td>Use the result of logic rule 7 in the logic rule.</td></tr>
<tr><td>[234]</td><td>Logic rule 8</td><td>Use the result of logic rule 8 in the logic rule.</td></tr>
<tr><td>[235]</td><td>Logic rule 9</td><td>Use the result of logic rule 9 in the logic rule.</td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td>Smart logic controller time 8 is timed out.</td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td>Smart logic controller time 9 is timed out.</td></tr>
<tr><td>[238]</td><td>RS flipflop 8</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[239]</td><td>RS flipflop 9</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[240]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[241]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[242]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[243]</td><td>SL digital output D</td><td></td></tr>
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>

<span id="page-301"></span>

## 13-16 RS-FF Operand R

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the boolean (true or false) input to deactivate smart logic control. The Operand R inputs have priority over the Operand S inputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Enter the fixed value of false in the logic rule.</td></tr>
<tr><td>[1]</td><td>True</td><td>Enter the fixed value of true in the logic rule.</td></tr>
<tr><td>[2]</td><td>Running</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[3]</td><td>In range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[4]</td><td>On reference</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[5]</td><td>Torque limit</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[6]</td><td>Current limit</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[7]</td><td>Out of current range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[8]</td><td>Below I low</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[9]</td><td>Above I high</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[10]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[11]</td><td>Below speed low</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[12]</td><td>Above speed high</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[13]</td><td>Out of feedb. range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[14]</td><td>Below feedb. low</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[15]</td><td>Above feedb. high</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[18]</td><td>Reversing</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[19]</td><td>Warning</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td>See parameter group 5-3* Digital Outputs for further description.</td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td>Use the result of comparator 0 in the logic rule.</td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td>Use the result of comparator 1 in the logic rule.</td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td>Use the result of comparator 2 in the logic rule.</td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td>Use the result of comparator 3 in the logic rule.</td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td>Use the result of logic rule 0 in the logic rule.</td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td>Use the result of logic rule 1 in the logic rule.</td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td>Use the result of logic rule 2 in the logic rule.</td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td>Use the result of logic rule 3 in the logic rule.</td></tr>
<tr><td>[30]</td><td>SL time-out 0</td><td>Use the result of timer 0 in the logic rule.</td></tr>
</table>
</div>

<span id="page-302"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[31]</td><td>SL time-out 1</td><td>Use the result of timer 1 in the logic rule.</td></tr>
<tr><td>[32]</td><td>SL timeout 2</td><td>Use the result of timer 2 in the logic rule.</td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td>Use the value of DI18 in the logic rule (high=true).</td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td>Use the value of DI19 in the logic rule (high=true).</td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td>Use the value of DI27 in the logic rule (high=true).</td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td>Use the value of DI29 in the logic rule (high=true).</td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td>Use the value of DI32 in the logic rule (high=true).</td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td>Use the value of DI33 in the logic rule (high=true).</td></tr>
<tr><td>[39]</td><td>Start command</td><td>This event is true if the drive is started (either via digital input, fieldbus, or other).</td></tr>
<tr><td>[40]</td><td>Drive stopped</td><td>This event is true if the drive is stopped or coasted (either via digital input, fieldbus, or other).</td></tr>
<tr><td>[41]</td><td>Reset trip</td><td>This event is true if the drive is tripped (but not trip locked) and [Reset] is pressed.</td></tr>
<tr><td>[42]</td><td>Auto-reset trip</td><td>This event is true if the drive is tripped (but not trip locked) and an automatic reset is issued.</td></tr>
<tr><td>[43]</td><td>OK key</td><td>This event is true if [OK] is pressed.</td></tr>
<tr><td>[44]</td><td>Reset key</td><td>This event is true if [Reset] is pressed.</td></tr>
<tr><td>[45]</td><td>Left key</td><td>This event is true if [◄] is pressed.</td></tr>
<tr><td>[46]</td><td>Right key</td><td>The event is true if [►] is pressed.</td></tr>
<tr><td>[47]</td><td>Up key</td><td>The event is true if [▲] is pressed.</td></tr>
<tr><td>[48]</td><td>Down key</td><td>The event is true if [▼] is pressed.</td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td>Use the result of comparator 4 in the logic rule.</td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td>Use the result of comparator 5 in the logic rule.</td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td>Use the result of logic rule 4 in the logic rule.</td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td>Use the result of logic rule 5 in the logic rule.</td></tr>
<tr><td>[70]</td><td>SL time-out 3</td><td>Smart logic controller time 3 is timed out.</td></tr>
<tr><td>[71]</td><td>SL time-out 4</td><td>Smart logic controller time 4 is timed out.</td></tr>
<tr><td>[72]</td><td>SL time-out 5</td><td>Smart logic controller time 5 is timed out.</td></tr>
<tr><td>[73]</td><td>SL time-out 6</td><td>Smart logic controller time 6 is timed out.</td></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td>Smart logic controller time 7 is timed out.</td></tr>
<tr><td>[75]</td><td>Start command given</td><td></td></tr>
<tr><td>[76]</td><td>Digital input X30/2</td><td></td></tr>
<tr><td>[77]</td><td>Digital input X30/3</td><td></td></tr>
<tr><td>[78]</td><td>Digital input X30/4</td><td></td></tr>
<tr><td>[80]</td><td>No flow</td><td></td></tr>
<tr><td>[81]</td><td>Dry pump</td><td></td></tr>
<tr><td>[82]</td><td>End of curve</td><td></td></tr>
</table>
</div>

![](../../_img/p0302-02.png){width=701px}

<span id="page-303"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[83]</td><td>Broken belt</td><td></td></tr>
<tr><td>[90]</td><td>ECB drive mode</td><td></td></tr>
<tr><td>[91]</td><td>ECB bypass mode</td><td></td></tr>
<tr><td>[92]</td><td>ECB test mode</td><td></td></tr>
<tr><td>[93]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[94]</td><td>RS flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[97]</td><td>RS flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[102]</td><td>Verifying flow</td><td></td></tr>
<tr><td>[103]</td><td>Relay 1</td><td></td></tr>
<tr><td>[104]</td><td>Relay 2</td><td></td></tr>
<tr><td>[105]</td><td>Relay 3</td><td></td></tr>
<tr><td>[106]</td><td>Relay 4</td><td></td></tr>
<tr><td>[107]</td><td>Relay 5</td><td></td></tr>
<tr><td>[108]</td><td>Relay 6</td><td></td></tr>
<tr><td>[109]</td><td>Relay 7</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[110]</td><td>Relay 8</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[111]</td><td>Relay 9</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[112]</td><td>System on ref</td><td></td></tr>
<tr><td>[125]</td><td>Digital input x46/1</td><td></td></tr>
<tr><td>[126]</td><td>Digital input x46/3</td><td></td></tr>
<tr><td>[127]</td><td>Digital input x46/5</td><td></td></tr>
<tr><td>[128]</td><td>Digital input x46/7</td><td></td></tr>
<tr><td>[129]</td><td>Digital input x46/9</td><td></td></tr>
<tr><td>]130]</td><td>Digital input x46/11</td><td></td></tr>
<tr><td>[131]</td><td>Digital input x46/13</td><td></td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If the alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
</table>
</div>

<span id="page-304"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td>Use the result of comparator 6 in the logic rule.</td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td>Use the result of comparator 7 in the logic rule.</td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td>Use the result of comparator 8 in the logic rule.</td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td>Use the result of comparator 9 in the logic rule.</td></tr>
<tr><td>[232]</td><td>Logic rule 6</td><td>Use the result of logic rule 6 in the logic rule.</td></tr>
<tr><td>[233]</td><td>Logic rule 7</td><td>Use the result of logic rule 7 in the logic rule.</td></tr>
<tr><td>[234]</td><td>Logic rule 8</td><td>Use the result of logic rule 8 in the logic rule.</td></tr>
<tr><td>[235]</td><td>Logic rule 9</td><td>Use the result of logic rule 9 in the logic rule.</td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td>Smart logic controller time 8 is timed out.</td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td>Smart logic controller time 9 is timed out.</td></tr>
<tr><td>[238]</td><td>RS flipflop 8</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[239]</td><td>RS flipflop 9</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[240]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[241]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[242]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[243]</td><td>SL digital output D</td><td></td></tr>
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>
