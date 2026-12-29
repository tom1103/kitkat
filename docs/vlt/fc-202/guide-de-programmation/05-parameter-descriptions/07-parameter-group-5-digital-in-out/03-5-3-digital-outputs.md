# 5.7.3 5-3* Digital Outputs

Parameters for configuring the output functions for the output terminals. The 2 solid-state digital outputs are common for terminals 27 and 29. Set the I/O function for terminal 27 in parameter 5-01 Terminal 27 Mode and set the I/O function for terminal 29 in parameter 5-02 Terminal 29 Mode.

**NOTE:** These parameters cannot be adjusted while the motor is running.

## 5-30 Terminal 27 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function from the available digital output range.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Default for all digital outputs and relay outputs.</td></tr>
<tr><td>[1]</td><td>Control ready</td><td>The control board receives supply voltage.</td></tr>
<tr><td>[2]</td><td>Drive ready</td><td>The drive is ready for operation and applies a supply signal on the control board.</td></tr>
<tr><td>[3]</td><td>Drive rdy/rem ctrl</td><td>The drive is ready for operation and is in auto-on mode.</td></tr>
<tr><td>[4]</td><td>Standby/no warning</td><td>The drive is ready for operation. No start or stop command has been given (start/disable). There are no warnings.</td></tr>
<tr><td>[5]</td><td>Running</td><td>The motor is running.</td></tr>
<tr><td>[6]</td><td>Running/no warning</td><td>The output speed is higher than the speed set in parameter 1-81 Min Speed for Function at Stop. The motor is running and there are no warnings.</td></tr>
<tr><td>[8]</td><td>Run on ref/no warn</td><td>The motor runs at reference speed.</td></tr>
<tr><td>[9]</td><td>Alarm</td><td>An alarm activates the output. There are no warnings.</td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td>An alarm or warning activates the output.</td></tr>
<tr><td>[11]</td><td>At torque limit</td><td>The torque limit set in parameter 4-16 Torque Limit Motor Mode has been exceeded.</td></tr>
<tr><td>[12]</td><td>Out of current range</td><td>The motor current is outside the range set in parameter 4-18 Current Limit.</td></tr>
<tr><td>[13]</td><td>Below current, low</td><td>The motor current is lower than the setting in parameter 4-50 Warning Current Low.</td></tr>
<tr><td>[14]</td><td>Above current, high</td><td>The motor current is higher than the setting in parameter 4-51 Warning Current High.</td></tr>
<tr><td>[15]</td><td>Out of speed range</td><td>The output speed is outside the ranges set in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[16]</td><td>Below speed, low</td><td>The output speed is lower than the setting in parameter 4-52 Warning Speed Low.</td></tr>
</table>
</div>

<span id="page-163"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[17]</td><td>Above speed, high</td><td>The output speed is higher than the setting in parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[18]</td><td>Out of feedb. range</td><td>Feedback is outside the ranges set in parameter 4-56 Warning Feedback Low and parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[19]</td><td>Below feedback, low</td><td>Feedback is below the limit set in parameter 4-56 Warning Feedback Low.</td></tr>
<tr><td>[20]</td><td>Above feedback, high</td><td>Feedback is above the limit set in parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td>The thermal warning turns on when the temperature exceeds the limit in the motor, the drive, the brake resistor, or the thermistor.</td></tr>
<tr><td>[25]</td><td>Reverse</td><td>Reversing. Logic 1 = relay activated, 24 V DC when the motor rotates clockwise. Logic 0 = relay not activated, no signal, when the motor rotates counterclockwise.</td></tr>
<tr><td>[26]</td><td>Bus OK</td><td>Active communication (no timeout) via the serial communication port.</td></tr>
<tr><td>[27]</td><td>Torque limit &amp; stop</td><td>Used in performing a coast stop and in torque limit condition. If the drive has received a stop signal and is at the torque limit, the signal is logic 0.</td></tr>
<tr><td>[28]</td><td>Brake, no brake war</td><td>The brake is ready for operation and there are no warnings.</td></tr>
<tr><td>[29]</td><td>Brake ready, no fault</td><td>The brake is ready for operation and there are no faults.</td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td>The output is logic 1 when the brake IGBT is short-circuited. Use this function to protect the drive if there is a fault on the brake modules. Use the output/relay to cut out the mains voltage from the drive.</td></tr>
<tr><td>[33]</td><td>Safe stop active</td><td>Indicates that the Safe Torque Off on terminal 37 has been activated.</td></tr>
<tr><td>[35]</td><td>External interlock</td><td>The external interlock function has been activated via 1 of the digital inputs.</td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td>Active when the actual speed is outside the settings in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[41]</td><td>Below reference, low</td><td>Active when the actual speed is below the speed reference setting.</td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td>Active when the actual speed is above the speed reference setting.</td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Controls the output via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is retained.</td></tr>
<tr><td>[46]</td><td>Bus ctrl, 1 if timeout</td><td>Controls the output via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is set high (on).</td></tr>
<tr><td>[47]</td><td>Bus ctrl, 0 if timeout</td><td>Controls the output via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is set low (off).</td></tr>
</table>
</div>

<span id="page-164"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[51]</td><td>MCO controlled</td><td>Active when a VLT® Advanced Cascade Controller MCO 102 or VLT® Motion Control MCO 305 is connected. The output is controlled from the option.</td></tr>
<tr><td>[55]</td><td>Pulse output</td><td></td></tr>
<tr><td>[59]</td><td>Remote,enable,no TW</td><td></td></tr>
<tr><td>[60]</td><td>Comparator 0</td><td>See parameter group 13-1* Comparators. If comparator 0 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[61]</td><td>Comparator 1</td><td>See parameter group 13-1* Comparators. If comparator 1 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[62]</td><td>Comparator 2</td><td>See parameter group 13-1* Comparators. If comparator 2 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[63]</td><td>Comparator 3</td><td>See parameter group 13-1* Comparators. If comparator 3 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[64]</td><td>Comparator 4</td><td>See parameter group 13-1* Comparators. If comparator 4 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[65]</td><td>Comparator 5</td><td>See parameter group 13-1* Comparators. If comparator 5 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[66]</td><td>Comparator 6</td><td>See parameter group 13-1* Comparators. If comparator 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[67]</td><td>Comparator 7</td><td>See parameter group 13-1* Comparators. If comparator 7 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[68]</td><td>Comparator 8</td><td>See parameter group 13-1* Comparators. If comparator 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[69]</td><td>Comparator 9</td><td>See parameter group 13-1* Comparators. If comparator 9 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[70]</td><td>Logic rule 0</td><td>See parameter group 13-4* Logic Rules. If logic rule 0 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[71]</td><td>Logic rule 1</td><td>See parameter group 13-4* Logic Rules. If logic rule 1 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td>See parameter group 13-4* Logic Rules. If logic rule 2 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td>See parameter group 13-4* Logic Rules. If logic rule 3 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td>See parameter group 13-4* Logic Rules. If logic rule 4 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td>See parameter group 13-4* Logic Rules. If logic rule 5 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[76]</td><td>Logic rule 6</td><td>See parameter group 13-4* Logic Rules. If logic rule 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[77]</td><td>Logic rule 7</td><td>See parameter group 13-4* Logic Rules. If logic rule 7 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[78]</td><td>Logic rule 8</td><td>See parameter group 13-4* Logic Rules. If logic rule 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
</table>
</div>

<span id="page-165"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[79]</td><td>Logic rule 9</td><td>See parameter group 13-4* Logic Rules. If logic rule 9 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[80]</td><td>SL digital output A</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [38] Set digital out A high is executed. The output goes low whenever the smart logic action [32] Set digital out A low is executed.</td></tr>
<tr><td>[81]</td><td>SL digital output B</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [39] Set digital out B high is executed. The output goes low whenever the smart logic action [33] Set digital out B low is executed.</td></tr>
<tr><td>[82]</td><td>SL digital output C</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [40] Set digital out C high is executed. The output goes low whenever the smart logic action [34] Set digital out C low is executed.</td></tr>
<tr><td>[83]</td><td>SL digital output D</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [41] Set digital out D high is executed. The output goes low whenever the smart logic action [35] Set digital out D low is executed.</td></tr>
<tr><td>[84]</td><td>SL digital output E</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [42] Set digital out E high is executed. The output goes low whenever the smart logic action [36] Set digital out E low is executed.</td></tr>
<tr><td>[85]</td><td>SL digital output F</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [43] Set digital out F high is executed. The output goes low whenever the smart logic action [37] Set digital out F low is executed.</td></tr>
<tr><td>[90]</td><td>kWh counter pulse</td><td>Creates a pulse on the digital output every time the drive uses<br>1 kWh.</td></tr>
<tr><td>[120]</td><td>System on ref</td><td></td></tr>
<tr><td>[150]</td><td>CBM warning</td><td></td></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If Alarm 164 ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[152]</td><td>ATEX ETR freq. alarm</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If Alarm 166 ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If Alarm 163 ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If Alarm 165 ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[155]</td><td>Verifying flow</td><td></td></tr>
<tr><td>[160]</td><td>No alarm</td><td>The output is high when no alarm is present.</td></tr>
</table>
</div>

<span id="page-166"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[161]</td><td>Running reverse</td><td>The output is high when the drive is running counterclockwise (the logical product of the status bits running AND reverse).</td></tr>
<tr><td>[164]</td><td>Local ref active, not OFF</td><td></td></tr>
<tr><td>[165]</td><td>Local ref active</td><td>The output is high when parameter 3-13 Reference Site = [2] Local or when parameter 3-13 Reference Site = [0] Linked to hand auto at the same time as the LCP is in hand-on mode.</td></tr>
<tr><td>[166]</td><td>Remote ref active</td><td>The output is high when parameter 3-13 Reference Site is set to [1] Remote or [0] Linked to hand/auto while the LCP is in auto-on mode.</td></tr>
<tr><td>[167]</td><td>Start command activ</td><td><strong>NOTE:</strong> All inverse stop/coast commands must be inactive.<br>The output is high when there is an active start command, for example auto on, and a start command via digital input or bus is active, or [Hand On].</td></tr>
<tr><td>[168]</td><td>Hand mode</td><td>The output is high when the drive is in hand-on mode (as indicated by the indicator light above [Hand On]).</td></tr>
<tr><td>[169]</td><td>Auto mode</td><td>The output is high when the drive is in auto-on mode (as indicated by the indicator light above [Auto On]).</td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS Flipflops 8</td><td></td></tr>
<tr><td>[179]</td><td>RS flipflops 9</td><td></td></tr>
<tr><td>[180]</td><td>Clock fault</td><td>The clock function has been reset to default (2000-01-01) because of a power failure.</td></tr>
<tr><td>[181]</td><td>Prev. Maintenance</td><td>One or more preventive maintenance events programmed in parameter 23-10 Maintenance Item has passed the time for the specified action in parameter 23-11 Maintenance Action.</td></tr>
<tr><td>[182]</td><td>Deragging</td><td>Deragging is active.</td></tr>
<tr><td>[183]</td><td>Pre/post lube</td><td></td></tr>
<tr><td>[188]</td><td>AHF Capacitor Connect</td><td>See parameter 5-80 AHF Cap Reconnect Delay.</td></tr>
<tr><td>[189]</td><td>External Fan Control</td><td>External fan control is active.</td></tr>
<tr><td>[190]</td><td>No-flow</td><td>A no-flow situation or minimum speed situation has been detected if enabled in parameter 22-21 Low Power Detection.</td></tr>
<tr><td>[191]</td><td>Dry pump</td><td>A dry-pump condition has been detected. Enable this function in parameter 22-26 Dry Pump Function.</td></tr>
<tr><td>[192]</td><td>End of curve</td><td>Active when an end-of-curve condition is present.</td></tr>
<tr><td>[193]</td><td>Sleep mode</td><td>The drive/system has entered sleep mode. See parameter group 22-4* Sleep Mode.</td></tr>
<tr><td>[194]</td><td>Broken belt</td><td>A broken-belt condition has been detected. Enable this function in parameter 22-60 Broken Belt Function.</td></tr>
</table>
</div>

<span id="page-167"></span>

![](../../_img/p0167-01.png){width=703px}

*Figure 57: Bypass Valve Control Principle*

<span id="page-168"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[201]</td><td>Pump 1 running</td><td>One or more of the pumps controlled by the cascade controller are running. The function also depends on the setting in parameter 25-05 Fixed Lead Pump. If set to [0] No, Pump 1 refers to the pump controlled by relay1, and so on. If set to [1] Yes, Pump 1 refers to the pump controlled by the drive only (without any of the built-in relays involved) and Pump 2 to the pump controlled by relay1.</td></tr>
<tr><td>[202]</td><td>Pump 2 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[203]</td><td>Pump 3 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[204]</td><td>Pump 4 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[205]</td><td>Pump 5 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[206]</td><td>Pump 6 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[207]</td><td>Pump 7 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[208]</td><td>Pump 8 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[209]</td><td>Pump 9 running</td><td>See [201] Pump 1 running.</td></tr>
<tr><td>[236]</td><td>Ext. CL 1 on ref</td><td></td></tr>
<tr><td>[237]</td><td>Ext. CL 2 on ref</td><td></td></tr>
<tr><td>[238]</td><td>Ext. CL 3 on ref</td><td></td></tr>
<tr><td>[240]</td><td>RS flipflop 0</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[241]</td><td>RS flipflop 1</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[242]</td><td>RS flipflop 2</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[243]</td><td>RS flipflop 3</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[244]</td><td>RS flipflop 4</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[245]</td><td>RS flipflop 5</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[246]</td><td>RS flipflop 6</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[247]</td><td>RS flipflop 7</td><td>See parameter 13-15 RS-FF Operand S and parameter 13-16 RS-FF Operand R.</td></tr>
<tr><td>[249]</td><td>Emcy m. OPR unexpected</td><td>Emergency mode input or safe stop is not operating as expected, for example, live zero monitoring on an analog input is activated.</td></tr>
<tr><td>[250]</td><td>Emcy mode limits</td><td>During emergency mode operation, 1 of the critical alarms has been activated and suppressed by emergency mode. This may lead to reduced drive performance and expected operation lifetime before service is required.</td></tr>
<tr><td>[254]</td><td>Testing emcy mode</td><td>Emergency mode is activated in a special test mode where the drive stops on all alarms.</td></tr>
</table>
</div>

<span id="page-169"></span>

**Table 31: Pumps Controlled by the Cascade Controller**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Setting in parameter group</strong> 5-3* Digital Outputs</th><th colspan="2"><strong>Setting in parameter</strong> 25-05 Fixed Lead Pump</th></tr>
<tr><td></td><td>[0] No</td><td>[1] Yes</td></tr>
<tr><td>[201] Pump 1 running</td><td>Controlled by relay1</td><td>Controlled by drive</td></tr>
<tr><td>[202] Pump 2 running</td><td>Controlled by relay2</td><td>Controlled by relay1</td></tr>
<tr><td>[203] Pump 3 running</td><td>–</td><td>Controlled by relay2</td></tr>
</table>
</div>

## 5-31 Terminal 29 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-30 Terminal 27 Digital Output.

## 5-32 Term X30/6 Digi Out (MCB 101)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is active when option module VLT® General Purpose I/O MCB 101 is mounted in the drive. The options for this parameter are the same as those listed for parameter 5-30 Terminal 27 Digital Output.

## 5-33 Term X30/7 Digi Out (MCB 101)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is active when option module VLT® General Purpose I/O MCB 101 is mounted in the drive. The options for this parameter are the same as those listed for parameter 5-30 Terminal 27 Digital Output.
