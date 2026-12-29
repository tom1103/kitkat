# 5.14.7 13-5* States

## 13-51 SL Controller 1 Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Select the boolean (true or false) input for the selected logic rule. See parameter 13-02 Stop Event for more information.</td></tr>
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
</table>
</div>

<span id="page-318"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[36]</td><td>Digital input DI29</td><td></td></tr>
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
</table>
</div>

![](../../_img/p0318-02.png){width=702px}

<span id="page-319"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td></td></tr>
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
<tr><td>[94]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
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
<tr><td>[125]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[126]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[127]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[128]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[129]</td><td>Digital input X46/9</td><td></td></tr>
</table>
</div>

<span id="page-320"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[130]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[131]</td><td>Digital input X46/13</td><td></td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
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

## 13-52 SL Controller 1 Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-51 SL Controller 1 Event) is evaluated as true. The following actions are available:

<span id="page-321"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td>No action is taken if the SLC event is evaluated as true.</td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup to setup 1.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup to setup 2.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup to setup 3.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup to setup 4. If the setup is changed, it merges with other setup commands coming from either the digital inputs or via fieldbus.</td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Select preset reference 0.</td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Select preset reference 1.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Select preset reference 2.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Select preset reference 3.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Select preset reference 4.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Select preset reference 5.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Select preset reference 6.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Select preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either digital inputs or via fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>The value is in %.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>The value is in %.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[26]</td><td>DC brake</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Start timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Start timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Start timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with digital output 1 selected is low (off)</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with digital output 2 selected is low (off)</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with digital output 3 selected is low (off)</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with digital output 4 selected is low (off)</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with digital output 5 selected is low (off)</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with digital output 6 selected is low (off)</td></tr>
</table>
</div>

<span id="page-322"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with digital output 1 selected is high (closed).</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with digital output 2 selected is high (closed).</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with digital output 3 selected is high (closed).</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with digital output 4 selected is high (closed).</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with digital output 5 selected is high (closed).</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with digital output 6 selected is high (closed).</td></tr>
<tr><td>[60]</td><td>Reset counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset counter B</td><td>Resets counter B to 0.</td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td>The motor runs at a reference which exceeds the value in parameter 4-55 Warning Reference High.</td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td>Starts timer 3, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[71]</td><td>Start timer 4</td><td>Starts timer 4, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td>Starts timer 5, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td>Starts timer 6, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[74]</td><td>Start timer 7</td><td>Starts timer 7, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td>Starts timer 8, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td>Starts timer 9, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[80]</td><td>Sleep mode</td><td>Starts the sleep mode.</td></tr>
<tr><td>[90]</td><td>Set ECB bypass mode</td><td></td></tr>
<tr><td>[91]</td><td>Set ECB drive mode</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[101]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[102]</td><td>Reset flow actual volume counter</td><td></td></tr>
</table>
</div>

## 13-53 SL Controller 2 Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-323"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Select the boolean (true or false) input for the selected logic rule. See parameter 13-02 Stop Event for more information.</td></tr>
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
<tr><td>[35]</td><td>Digital input DI27</td><td></td></tr>
</table>
</div>

<span id="page-324"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td></td></tr>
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
<tr><td>[80]</td><td>No flow</td><td></td></tr>
<tr><td>[81]</td><td>Dry pump</td><td></td></tr>
<tr><td>[82]</td><td>End of curve</td><td></td></tr>
<tr><td>[83]</td><td>Broken belt</td><td></td></tr>
<tr><td>[90]</td><td>ECB drive mode</td><td></td></tr>
<tr><td>[91]</td><td>ECB bypass mode</td><td></td></tr>
<tr><td>[92]</td><td>ECB test mode</td><td></td></tr>
<tr><td>[93]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
</table>
</div>

<span id="page-325"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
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
<tr><td>[125]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[126]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[127]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[128]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[129]</td><td>Digital input X46/9</td><td></td></tr>
<tr><td>[130]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[131]</td><td>Digital input X46/13</td><td></td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
</table>
</div>

<span id="page-326"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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

![](../../_img/p0326-02.png){width=362px}

#### 13-54 SL Controller 2 Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-53 SL Controller 2 Event) is evaluated as true. The following actions are available:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td>No action is taken if the SLC event is evaluated as true.</td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup to setup 1.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup to setup 2.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup to setup 3.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup to setup 4. If the setup is changed, it merges with other setup commands coming from either the digital inputs or via fieldbus.</td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Select preset reference 0.</td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Select preset reference 1.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Select preset reference 2.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Select preset reference 3.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Select preset reference 4.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Select preset reference 5.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Select preset reference 6.</td></tr>
</table>
</div>

<span id="page-327"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Select preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either digital inputs or via fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>The value is in %.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>The value is in %.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[26]</td><td>DC brake</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Start timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Start timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Start timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with digital output 1 selected is low (off)</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with digital output 2 selected is low (off)</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with digital output 3 selected is low (off)</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with digital output 4 selected is low (off)</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with digital output 5 selected is low (off)</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with digital output 6 selected is low (off)</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with digital output 1 selected is high (closed).</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with digital output 2 selected is high (closed).</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with digital output 3 selected is high (closed).</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with digital output 4 selected is high (closed).</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with digital output 5 selected is high (closed).</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with digital output 6 selected is high (closed).</td></tr>
<tr><td>[60]</td><td>Reset counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset counter B</td><td>Resets counter B to 0.</td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td>The motor runs at a reference which exceeds the value in parameter 4-55 Warning Reference High.</td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td>Starts timer 3, see parameter 13-20 SL Controller Timer for further description.</td></tr>
</table>
</div>

<span id="page-328"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[71]</td><td>Start timer 4</td><td>Starts timer 4, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td>Starts timer 5, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td>Starts timer 6, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[74]</td><td>Start timer 7</td><td>Starts timer 7, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td>Starts timer 8, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td>Starts timer 9, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[80]</td><td>Sleep mode</td><td>Starts the sleep mode.</td></tr>
<tr><td>[90]</td><td>Set ECB bypass mode</td><td></td></tr>
<tr><td>[91]</td><td>Set ECB drive mode</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[101]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[102]</td><td>Reset flow actual volume counter</td><td></td></tr>
</table>
</div>

#### 13-55 SL Controller 3 Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Select the boolean (true or false) input for the selected logic rule. See parameter 13-02 Stop Event for more information.</td></tr>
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
</table>
</div>

<span id="page-329"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[14]|Below feedb. low||
|[15]|Above feedb. high||
|[16]|Thermal warning||
|[17]|Mains out of range||
|[18]|Reversing||
|[19]|Warning||
|[20]|Alarm (trip)||
|[21]|Alarm (trip lock)||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[39]|Start command||
|[40]|Drive stopped||
|[41]|Reset trip||
|[42]|Auto-reset trip||
|[43]|OK key||

[ _OK_ ] is pressed. Only available on the graphical LCP.

|[44]|Reset key|
|---|---|

- [ _Reset_ ] is pressed. Only available on the graphical LCP.

|[45]|Left key|[ ◄ ] is pressed. Only available on the graphical LCP.|
|---|---|---|
|[46]|Right key|[ ► ] is pressed. Only available on the graphical LCP.|
|[47]|Up key|[ ▲ ] is pressed. Only available on the graphical LCP.|
|[48]|Down key|[ ▼ ] is pressed. Only available on the graphical LCP.|
|[50]|Comparator 4|Use the result of comparator 4.|
|[51]|Comparator 5|Use the result of comparator 5.|

<span id="page-330"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[80]</td><td>No flow</td><td></td></tr>
<tr><td>[81]</td><td>Dry pump</td><td></td></tr>
<tr><td>[82]</td><td>End of curve</td><td></td></tr>
<tr><td>[83]</td><td>Broken belt</td><td></td></tr>
<tr><td>[90]</td><td>ECB drive mode</td><td></td></tr>
<tr><td>[91]</td><td>ECB bypass mode</td><td></td></tr>
<tr><td>[92]</td><td>ECB test mode</td><td></td></tr>
<tr><td>[93]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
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
</table>
</div>

<span id="page-331"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[112]</td><td>System on ref</td><td></td></tr>
<tr><td>[125]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[126]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[127]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[128]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[129]</td><td>Digital input X46/9</td><td></td></tr>
<tr><td>[130]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[131]</td><td>Digital input X46/13</td><td></td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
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

<span id="page-332"></span>

#### 13-56 SL Controller 3 Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-55 SL Controller 3 Event) is evaluated as true. The following actions are available:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td>No action is taken if the SLC event is evaluated as true.</td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup to setup 1.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup to setup 2.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup to setup 3.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup to setup 4. If the setup is changed, it merges with other setup commands coming from either the digital inputs or via fieldbus.</td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Select preset reference 0.</td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Select preset reference 1.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Select preset reference 2.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Select preset reference 3.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Select preset reference 4.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Select preset reference 5.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Select preset reference 6.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Select preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either digital inputs or via fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>The value is in %.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>The value is in %.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[26]</td><td>DC brake</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Start timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Start timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Start timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
</table>
</div>

<span id="page-333"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with digital output 1 selected is low (off)</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with digital output 2 selected is low (off)</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with digital output 3 selected is low (off)</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with digital output 4 selected is low (off)</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with digital output 5 selected is low (off)</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with digital output 6 selected is low (off)</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with digital output 1 selected is high (closed).</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with digital output 2 selected is high (closed).</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with digital output 3 selected is high (closed).</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with digital output 4 selected is high (closed).</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with digital output 5 selected is high (closed).</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with digital output 6 selected is high (closed).</td></tr>
<tr><td>[60]</td><td>Reset counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset counter B</td><td>Resets counter B to 0.</td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td>The motor runs at a reference which exceeds the value in parameter 4-55 Warning Reference High.</td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td>Starts timer 3, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[71]</td><td>Start timer 4</td><td>Starts timer 4, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td>Starts timer 5, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td>Starts timer 6, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[74]</td><td>Start timer 7</td><td>Starts timer 7, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td>Starts timer 8, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td>Starts timer 9, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[80]</td><td>Sleep mode</td><td>Starts the sleep mode.</td></tr>
<tr><td>[90]</td><td>Set ECB bypass mode</td><td></td></tr>
<tr><td>[91]</td><td>Set ECB drive mode</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[101]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[102]</td><td>Reset flow actual volume counter</td><td></td></tr>
</table>
</div>

<span id="page-334"></span>

#### 13-57 SL Controller 4 Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>False</td><td>Select the boolean (true or false) input for the selected logic rule. See parameter 13-02 Stop Event for more information.</td></tr>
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
</table>
</div>

![](../../_img/p0334-03.png){width=702px}

<span id="page-335"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[31]</td><td>SL time-out 1</td><td></td></tr>
<tr><td>[32]</td><td>SL time-out 2</td><td></td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td></td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td></td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td></td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td></td></tr>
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
<tr><td>[80]</td><td>No flow</td><td></td></tr>
<tr><td>[81]</td><td>Dry pump</td><td></td></tr>
<tr><td>[82]</td><td>End of curve</td><td></td></tr>
<tr><td>[83]</td><td>Broken belt</td><td></td></tr>
<tr><td>[90]</td><td>ECB drive mode</td><td></td></tr>
<tr><td>[91]</td><td>ECB bypass mode</td><td></td></tr>
</table>
</div>

<span id="page-336"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[92]</td><td>ECB test mode</td><td></td></tr>
<tr><td>[93]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[94]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[95]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[96]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[97]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[98]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[99]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[100]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[101]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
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
<tr><td>[125]</td><td>Digital input X46/1</td><td></td></tr>
<tr><td>[126]</td><td>Digital input X46/3</td><td></td></tr>
<tr><td>[127]</td><td>Digital input X46/5</td><td></td></tr>
<tr><td>[128]</td><td>Digital input X46/7</td><td></td></tr>
<tr><td>[129]</td><td>Digital input X46/9</td><td></td></tr>
<tr><td>[130]</td><td>Digital input X46/11</td><td></td></tr>
<tr><td>[131]</td><td>Digital input X46/13</td><td></td></tr>
<tr><td>[140]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[141]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[142]</td><td>ATEX ETR freq. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
</table>
</div>

<span id="page-337"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[143]</td><td>ATEX ETR freq. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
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

#### 13-58 SL Controller 4 Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-57 SL Controller 4 Event) is evaluated as true. The following actions are available:

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td>No action is taken if the SLC event is evaluated as true.</td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup to setup 1.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup to setup 2.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup to setup 3.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup to setup 4. If the setup is changed, it merges with other setup commands coming from either the digital inputs or via fieldbus.</td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Select preset reference 0.</td></tr>
</table>
</div>

<span id="page-338"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Select preset reference 1.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Select preset reference 2.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Select preset reference 3.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Select preset reference 4.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Select preset reference 5.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Select preset reference 6.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Select preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either digital inputs or via fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>The value is in %.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>The value is in %.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[26]</td><td>DC brake</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Start timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Start timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Start timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with digital output 1 selected is low (off)</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with digital output 2 selected is low (off)</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with digital output 3 selected is low (off)</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with digital output 4 selected is low (off)</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with digital output 5 selected is low (off)</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with digital output 6 selected is low (off)</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with digital output 1 selected is high (closed).</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with digital output 2 selected is high (closed).</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with digital output 3 selected is high (closed).</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with digital output 4 selected is high (closed).</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with digital output 5 selected is high (closed).</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with digital output 6 selected is high (closed).</td></tr>
<tr><td>[60]</td><td>Reset counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset counter B</td><td>Resets counter B to 0.</td></tr>
</table>
</div>

![](../../_img/p0338-02.png){width=701px}

<span id="page-339"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td>The motor runs at a reference which exceeds the value in parameter 4-55 Warning Reference High.</td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td>Starts timer 3, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[71]</td><td>Start timer 4</td><td>Starts timer 4, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td>Starts timer 5, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td>Starts timer 6, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[74]</td><td>Start timer 7</td><td>Starts timer 7, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td>Starts timer 8, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td>Starts timer 9, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[80]</td><td>Sleep mode</td><td>Starts the sleep mode.</td></tr>
<tr><td>[90]</td><td>Set ECB bypass mode</td><td></td></tr>
<tr><td>[91]</td><td>Set ECB drive mode</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[101]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[102]</td><td>Reset flow actual volume counter</td><td></td></tr>
</table>
</div>
