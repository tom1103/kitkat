# 6.14.7 13-5* States

## 13-51 SL Controller Event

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
<tr><td>[0]</td><td>False</td><td>Select the boolean input (true or false) to define the smart logic controller event. See parameter 13-01 Start Event (options [0] False–[61] Logic rule 5) and parameter 13-02 Stop Event (options [70] SL Time-out 3–[74] SL Time-out 7) for more information.</td></tr>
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
</table>
</div>

![](../../_img/p0455-05.png){width=720px}

<span id="page-456"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
</table>
</div>

<span id="page-457"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
</table>
</div>

![](../../_img/p0457-02.png){width=720px}

<span id="page-458"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic rule 6</td><td></td></tr>
</table>
</div>

![](../../_img/p0458-02.png){width=701px}

<span id="page-459"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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

## 13-52 SL Controller Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-51 SL Controller 1 Event) is evaluated as true.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DISABLED</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td></td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Selects preset reference 0. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
</table>
</div>

<span id="page-460"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Selects preset reference 1. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Selects preset reference 2. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Selects preset reference 3. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Selects preset reference 4. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Selects preset reference 5. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Selects preset reference 6. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Selects preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>Selects ramp 1.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>Selects ramp 2.</td></tr>
<tr><td>[20]</td><td>Select ramp 3</td><td>Selects ramp 3.</td></tr>
<tr><td>[21]</td><td>Select ramp 4</td><td>Selects ramp 4.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[25]</td><td>Qstop</td><td>Issues a quick stop command to the drive.</td></tr>
<tr><td>[26]</td><td>Dcstop</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Starts timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Starts timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Starts timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with smart logic output A is low.</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with smart logic output B is low.</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with smart logic output C is low.</td></tr>
</table>
</div>

![](../../_img/p0460-02.png){width=701px}

<span id="page-461"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with smart logic output D is low.</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with smart logic output E is low.</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with smart logic output F is low.</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with smart logic output A is high.</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with smart logic output B is high.</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with smart logic output C is high.</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with smart logic output D is high.</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with smart logic output E is high.</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with smart logic output F is high.</td></tr>
<tr><td>[60]</td><td>Reset Counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset Counter B</td><td>Resets counter B to 0.</td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td></td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td>Starts timer 3, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[71]</td><td>Start timer 4</td><td>Starts timer 4, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td>Starts timer 5, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td>Starts timer 6, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[74]</td><td>Start timer 7</td><td>Starts timer 7, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td>Starts timer 8, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td>Starts timer *, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[120]</td><td>Start homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the homing mode and starts the homing function selected in parameter 17-80 Homing Function. Must remain active until the homing is completed otherwise the homing is aborted.</td></tr>
<tr><td>[121]</td><td>Stop homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the homing mode, an active homing function is aborted if the homing is not completed.</td></tr>
</table>
</div>

![](../../_img/p0461-02.png){width=720px}

<span id="page-462"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[122]</td><td>Enable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Sets the enable reference mode.</td></tr>
<tr><td>[123]</td><td>Disable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Disables the enable reference mode.</td></tr>
<tr><td>[124]</td><td>Relative position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the relative position mode instead of the absolute position mode.</td></tr>
<tr><td>[125]</td><td>Absolute position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the absolute position mode instead of the relative position mode.</td></tr>
<tr><td>[126]</td><td>Activate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the touch probe positioning mode.</td></tr>
<tr><td>[127]</td><td>Deactivate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the touch probe positioning mode.</td></tr>
<tr><td>[128]</td><td>Target inverse</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Changes the sign of the active target position value.</td></tr>
<tr><td>[129]</td><td>Target</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>The active target position is not changed.</td></tr>
<tr><td>[130]</td><td>Act. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the speed mode when option [9] Positioning or option [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[131]</td><td>Deact. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the speed mode and activates the option selected in parameter 1-00 Configuration Mode.</td></tr>
</table>
</div>

![](../../_img/p0462-02.png){width=701px}

<span id="page-463"></span>

## 13-53 SL Controller 2 Event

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
<tr><td>[0]</td><td>False</td><td>Select the boolean input (true or false) to define the smart logic controller event. See parameter 13-01 Start Event (options [0] False–[61] Logic rule 5) and parameter 13-02 Stop Event (options [70] SL Time-out 3–[74] SL Time-out 7) for more information.</td></tr>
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
</table>
</div>

![](../../_img/p0463-03.png){width=720px}

<span id="page-464"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
</table>
</div>

<span id="page-465"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[83]|Digital input X46/9||
|[84]|Digital input X46/11||
|[85]|Digital input X46/13||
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

|NOTE:This option is only available with software version 48.2X or|
|---|
|newer.|
|Homing is completed with the selected homing function|
|(parameter17-80 Homing Function).|

<span id="page-466"></span>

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

<span id="page-467"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>

13-54 SL Controller 2 Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-53 SL Controller 2 Event) is evaluated as true.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DISABLED</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td></td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Selects preset reference 0. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Selects preset reference 1. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Selects preset reference 2. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Selects preset reference 3. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Selects preset reference 4. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Selects preset reference 5. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
</table>
</div>

![](../../_img/p0467-06.png){width=720px}

<span id="page-468"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Selects preset reference 6. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Selects preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>Selects ramp 1.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>Selects ramp 2.</td></tr>
<tr><td>[20]</td><td>Select ramp 3</td><td>Selects ramp 3.</td></tr>
<tr><td>[21]</td><td>Select ramp 4</td><td>Selects ramp 4.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[25]</td><td>Qstop</td><td>Issues a quick stop command to the drive.</td></tr>
<tr><td>[26]</td><td>Dcstop</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Starts timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Starts timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Starts timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with smart logic output A is low.</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with smart logic output B is low.</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with smart logic output C is low.</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with smart logic output D is low.</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with smart logic output E is low.</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with smart logic output F is low.</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with smart logic output A is high.</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with smart logic output B is high.</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with smart logic output C is high.</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with smart logic output D is high.</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with smart logic output E is high.</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with smart logic output F is high.</td></tr>
<tr><td>[60]</td><td>Reset Counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset Counter B</td><td>Resets counter B to 0.</td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td></td></tr>
</table>
</div>

![](../../_img/p0468-02.png){width=701px}

<span id="page-469"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[120]</td><td>Start homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the homing mode and starts the homing function selected in parameter 17-80 Homing Function. Must remain active until the homing is completed otherwise the homing is aborted.</td></tr>
<tr><td>[121]</td><td>Stop homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the homing mode, an active homing function is aborted if the homing is not completed.</td></tr>
<tr><td>[122]</td><td>Enable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Sets the enable reference mode.</td></tr>
<tr><td>[123]</td><td>Disable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Disables the enable reference mode.</td></tr>
<tr><td>[124]</td><td>Relative position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the relative position mode instead of the absolute position mode.</td></tr>
</table>
</div>

<span id="page-470"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[125]</td><td>Absolute position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the absolute position mode instead of the relative position mode.</td></tr>
<tr><td>[126]</td><td>Activate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the touch probe positioning mode.</td></tr>
<tr><td>[127]</td><td>Deactivate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the touch probe positioning mode.</td></tr>
<tr><td>[128]</td><td>Target inverse</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Changes the sign of the active target position value.</td></tr>
<tr><td>[129]</td><td>Target</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>The active target position is not changed.</td></tr>
<tr><td>[130]</td><td>Act. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the speed mode when option [9] Positioning or option [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[131]</td><td>Deact. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the speed mode and activates the option selected in parameter 1-00 Configuration Mode.</td></tr>
</table>
</div>

## 13-55 SL Controller 3 Event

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
<tr><td>[0]</td><td>False</td><td>Select the boolean input (true or false) to define the smart logic controller event. See parameter 13-01 Start Event (options [0] False–[61] Logic rule 5) and parameter 13-02 Stop Event (options [70] SL Time-out 3–[74] SL Time-out 7) for more information.</td></tr>
<tr><td>[1]</td><td>True</td><td></td></tr>
</table>
</div>

![](../../_img/p0470-03.png){width=701px}

<span id="page-471"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[36]</td><td>Digital input DI29</td><td></td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td></td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td></td></tr>
</table>
</div>

<span id="page-472"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[90]</td><td>ATEX ETR cur. warning</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 164, ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[91]</td><td>ATEX ETR cur. alarm</td><td>Available if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
</table>
</div>

<span id="page-473"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[107]</td><td>Relay 6</td><td>X47/VLT® Extended Relay Card MCB 113.</td></tr>
<tr><td>[108]</td><td>Relay 7</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[109]</td><td>Relay 8</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[110]</td><td>Relay 9</td><td>X34/VLT® Relay Card MCB 105.</td></tr>
<tr><td>[212]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Homing is completed with the selected homing function (parameter 17-80 Homing Function).</td></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Positioning is completed and the on target signal is sent when the actual position is within parameter 3-05 On Reference Window for the duration of parameter 3-09 On Target Time and the actual speed does not exceed parameter 3-05 On Reference Window.</td></tr>
<tr><td>[224]</td><td>Position error</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position Error for the time set in parameter 4-72 Position Error Timeout.</td></tr>
</table>
</div>

<span id="page-474"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>

## 13-56 SL Controller 3 Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-55 SL Controller 3 Event) is evaluated as true.

<span id="page-475"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DISABLED</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td></td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Selects preset reference 0. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Selects preset reference 1. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Selects preset reference 2. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Selects preset reference 3. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Selects preset reference 4. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Selects preset reference 5. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Selects preset reference 6. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Selects preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>Selects ramp 1.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>Selects ramp 2.</td></tr>
<tr><td>[20]</td><td>Select ramp 3</td><td>Selects ramp 3.</td></tr>
<tr><td>[21]</td><td>Select ramp 4</td><td>Selects ramp 4.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
</table>
</div>

<span id="page-476"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[25]</td><td>Qstop</td><td>Issues a quick stop command to the drive.</td></tr>
<tr><td>[26]</td><td>Dcstop</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Starts timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Starts timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Starts timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with smart logic output A is low.</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with smart logic output B is low.</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with smart logic output C is low.</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with smart logic output D is low.</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with smart logic output E is low.</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with smart logic output F is low.</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with smart logic output A is high.</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with smart logic output B is high.</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with smart logic output C is high.</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with smart logic output D is high.</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with smart logic output E is high.</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with smart logic output F is high.</td></tr>
<tr><td>[60]</td><td>Reset Counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset Counter B</td><td>Resets counter B to 0.</td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td></td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td>Starts timer 3, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[71]</td><td>Start timer 4</td><td>Starts timer 4, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td>Starts timer 5, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td>Starts timer 6, see parameter 13-20 SL Controller Timer for further description.</td></tr>
</table>
</div>

<span id="page-477"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[74]</td><td>Start timer 7</td><td>Starts timer 7, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td>Starts timer 8, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td>Starts timer 9, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[120]</td><td>Start homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the homing mode and starts the homing function selected in parameter 17-80 Homing Function. Must remain active until the homing is completed otherwise the homing is aborted.</td></tr>
<tr><td>[121]</td><td>Stop homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the homing mode, an active homing function is aborted if the homing is not completed.</td></tr>
<tr><td>[122]</td><td>Enable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Sets the enable reference mode.</td></tr>
<tr><td>[123]</td><td>Disable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Disables the enable reference mode.</td></tr>
<tr><td>[124]</td><td>Relative position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the relative position mode instead of the absolute position mode.</td></tr>
<tr><td>[125]</td><td>Absolute position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the absolute position mode instead of the relative position mode.</td></tr>
<tr><td>[126]</td><td>Activate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the touch probe positioning mode.</td></tr>
<tr><td>[127]</td><td>Deactivate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the touch probe positioning mode.</td></tr>
</table>
</div>

![](../../_img/p0477-02.png){width=720px}

<span id="page-478"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[128]</td><td>Target inverse</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Changes the sign of the active target position value.</td></tr>
<tr><td>[129]</td><td>Target</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>The active target position is not changed.</td></tr>
<tr><td>[130]</td><td>Act. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the speed mode when option [9] Positioning or option [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[131]</td><td>Deact. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the speed mode and activates the option selected in parameter 1-00 Configuration Mode.</td></tr>
</table>
</div>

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
<tr><td>[0]</td><td>False</td><td>Select the boolean input (true or false) to define the smart logic controller event. See parameter 13-01 Start Event (options [0] False–[61] Logic rule 5) and parameter 13-02 Stop Event (options [70] SL Time-out 3–[74] SL Time-out 7) for more information.</td></tr>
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
</table>
</div>

![](../../_img/p0478-03.png){width=701px}

<span id="page-479"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[42]</td><td>Auto-reset trip</td><td></td></tr>
<tr><td>[43]</td><td>OK key</td><td>[OK] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[44]</td><td>Reset key</td><td>[Reset] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[45]</td><td>Left key</td><td>[◄] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[46]</td><td>Right key</td><td>[►] is pressed. Only available on the graphical LCP.</td></tr>
<tr><td>[47]</td><td>Up key</td><td>[▲] is pressed. Only available on the graphical LCP.</td></tr>
</table>
</div>

<span id="page-480"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[48]|Down key|[ ▼ ] is pressed. Only available on the graphical LCP.|
|[50]|Comparator 4|Use the result of comparator 4.|
|[51]|Comparator 5|Use the result of comparator 5.|
|[60]|Logic rule 4|Use the result of logic rule 4.|
|[61]|Logic rule 5|Use the result of logic rule 5.|
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[75]|Start command given||
|[76]|Digital input X30/2||
|[77]|Digital input X30/3||
|[78]|Digital input X30/4||
|[79]|Digital input X46/1||
|[80]|Digital input X46/3||
|[81]|Digital input X46/5||
|[82]|Digital input X46/7||
|[83]|Digital input X46/9||
|[84]|Digital input X46/11||
|[85]|Digital input X46/13||
|[90]|ATEX ETR cur. warning||

Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _alarm 164, ATEX ETR cur.lim.alarm_ is active, the output is 1.

|[91]|ATEX ETR cur. alarm|Available if parameter 1-90 Motor Thermal Protectio<br>to [20] ATEX ETR or [21] Advanced ETR . If alarm 166,<br>freq.lim.alarm is active, the output is 1.|
|---|---|---|
|[92]|ATEX ETR freq. warning|Available if parameter 1-90 Motor Thermal Protectio|

[91] ATEX ETR cur. alarm Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _alarm 166, ATEX ETR freq.lim.alarm_ is active, the output is 1. [92] ATEX ETR freq. warning Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _alarm 163, ATEX ETR cur.lim.warning_ is active, the output is 1. [93] ATEX ETR freq. alarm Available if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If _warning 165, ATEX ETR freq.lim.warning_ is active, the output is 1. [94] RS Flipflop 0 See parameter group 13-1* Comparators. [95] RS Flipflop 1 See parameter group 13-1* Comparators. [96] RS Flipflop 2 See parameter group 13-1* Comparators. [97] RS Flipflop 3 See parameter group 13-1* Comparators. [98] RS Flipflop 4 See parameter group 13-1* Comparators. [99] RS Flipflop 5 See parameter group 13-1* Comparators.

![](../../_img/p0480-04.png){width=701px}

<span id="page-481"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available with software version 48.2X or newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
</table>
</div>

![](../../_img/p0481-02.png){width=720px}

<span id="page-482"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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

Select the action corresponding to the SLC event. Actions are executed when the corresponding event (defined in parameter 13-57 SL Controller 4 Event) is evaluated as true.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>DISABLED</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td></td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 1.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 2.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 3.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td>Changes the active setup (parameter 0-10 Active Set-up) to 4.<br>If the setup is changed, it merges with other setup commands coming from either the digital inputs or via a fieldbus.</td></tr>
</table>
</div>

<span id="page-483"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td>Selects preset reference 0. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td>Selects preset reference 1. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td>Selects preset reference 2. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td>Selects preset reference 3. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td>Selects preset reference 4. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td>Selects preset reference 5. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td>Selects preset reference 6. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td>Selects preset reference 7. If the active preset reference is changed, it merges with other preset reference commands coming from either the digital inputs or via a fieldbus.</td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td>Selects ramp 1.</td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td>Selects ramp 2.</td></tr>
<tr><td>[20]</td><td>Select ramp 3</td><td>Selects ramp 3.</td></tr>
<tr><td>[21]</td><td>Select ramp 4</td><td>Selects ramp 4.</td></tr>
<tr><td>[22]</td><td>Run</td><td>Issues a start command to the drive.</td></tr>
<tr><td>[23]</td><td>Run reverse</td><td>Issues a start reverse command to the drive.</td></tr>
<tr><td>[24]</td><td>Stop</td><td>Issues a stop command to the drive.</td></tr>
<tr><td>[25]</td><td>Qstop</td><td>Issues a quick stop command to the drive.</td></tr>
<tr><td>[26]</td><td>Dcstop</td><td>Issues a DC stop command to the drive.</td></tr>
<tr><td>[27]</td><td>Coast</td><td>The drive coasts immediately. All stop commands including the coast command stop the SLC.</td></tr>
<tr><td>[28]</td><td>Freeze output</td><td>Freezes the output frequency of the drive.</td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td>Starts timer 0, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td>Starts timer 1, see parameter 13-20 SL Controller Timer for further description.</td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td>Starts timer 2, see parameter 13-20 SL Controller Timer for further description.</td></tr>
</table>
</div>

![](../../_img/p0483-02.png){width=720px}

<span id="page-484"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td>Any output with smart logic output A is low.</td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td>Any output with smart logic output B is low.</td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td>Any output with smart logic output C is low.</td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td>Any output with smart logic output D is low.</td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td>Any output with smart logic output E is low.</td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td>Any output with smart logic output F is low.</td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td>Any output with smart logic output A is high.</td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td>Any output with smart logic output B is high.</td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td>Any output with smart logic output C is high.</td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td>Any output with smart logic output D is high.</td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td>Any output with smart logic output E is high.</td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td>Any output with smart logic output F is high.</td></tr>
<tr><td>[60]</td><td>Reset Counter A</td><td>Resets counter A to 0.</td></tr>
<tr><td>[61]</td><td>Reset Counter B</td><td>Resets counter B to 0.</td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td></td></tr>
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
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[120]</td><td>Start homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the homing mode and starts the homing function selected in parameter 17-80 Homing Function. Must remain active until the homing is completed otherwise the homing is aborted.</td></tr>
</table>
</div>

<span id="page-485"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[121]</td><td>Stop homing</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the homing mode, an active homing function is aborted if the homing is not completed.</td></tr>
<tr><td>[122]</td><td>Enable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Sets the enable reference mode.</td></tr>
<tr><td>[123]</td><td>Disable reference</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Disables the enable reference mode.</td></tr>
<tr><td>[124]</td><td>Relative position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the relative position mode instead of the absolute position mode.</td></tr>
<tr><td>[125]</td><td>Absolute position</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Selects the absolute position mode instead of the relative position mode.</td></tr>
<tr><td>[126]</td><td>Activate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the touch probe positioning mode.</td></tr>
<tr><td>[127]</td><td>Deactivate touch</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the touch probe positioning mode.</td></tr>
<tr><td>[128]</td><td>Target inverse</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Changes the sign of the active target position value.</td></tr>
<tr><td>[129]</td><td>Target</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>The active target position is not changed.</td></tr>
</table>
</div>

<span id="page-486"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[130]</td><td>Act. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Activates the speed mode when option [9] Positioning or option [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[131]</td><td>Deact. speed mode</td><td>NOTE: This option is available only with software version 48.20<br>and newer.<br>Deactivates the speed mode and activates the option selected in parameter 1-00 Configuration Mode.</td></tr>
</table>
</div>
