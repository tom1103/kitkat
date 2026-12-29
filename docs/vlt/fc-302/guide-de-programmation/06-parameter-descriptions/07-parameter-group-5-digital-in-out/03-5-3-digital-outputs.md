# 6.7.3 5-3* Digital Outputs

NOTE:

The following parameter is only available in FC 302:

l Parameter 5-31 Terminal 29 Digital Output

The 2 solid-state digital outputs are common for terminals 27 and 29. Set the I/O function for terminal 27 in parameter 5-01 Terminal 27 Mode, and set the I/O function for terminal 29 in parameter 5-02 Terminal 29 Mode.

NOTE: These parameters cannot be adjusted while the motor is running.

<span id="page-232"></span>

**Table 33: Digital Outputs, Function Descriptions - 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Default for all digital outputs and relay outputs.</td></tr>
<tr><td>[1]</td><td>Control ready</td><td>The control card is ready.</td></tr>
<tr><td>[2]</td><td>Drive ready</td><td>The drive is ready for operation and applies a supply signal on the control card.</td></tr>
<tr><td>[3]</td><td>Drive rdy/rem ctrl</td><td>The drive is ready for operation and is in auto-on mode.</td></tr>
<tr><td>[4]</td><td>Enable/no warning</td><td>Ready for operation. No start or stop command has been given (start/disable). No warnings are active.</td></tr>
<tr><td>[5]</td><td>Running</td><td>The motor runs, and shaft torque is present.</td></tr>
<tr><td>[6]</td><td>Running/no warning</td><td>The output speed is higher than the speed set in parameter 1-81 Min Speed for Function at Stop [RPM]. The motor runs and there are no warnings.</td></tr>
<tr><td>[7]</td><td>Run in range/no warn</td><td>The motor runs within the programmed current and speed ranges set in parameter 4-50 Warning Current Low to parameter 4-53 Warning Speed High. There are no warnings.</td></tr>
<tr><td>[8]</td><td>Run on ref/no warn</td><td>The motor runs at reference speed. There are no warnings.</td></tr>
<tr><td>[9]</td><td>Alarm</td><td>An alarm activates the output. There are no warnings.</td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td>An alarm or warning activates the output.</td></tr>
<tr><td>[11]</td><td>At torque limit</td><td>The torque limit set in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode has been exceeded.</td></tr>
<tr><td>[12]</td><td>Out of current range</td><td>The motor current is outside the range set in parameter 4-18 Current Limit.</td></tr>
<tr><td>[13]</td><td>Below current, low</td><td>The motor current is lower than set in parameter 4-50 Warning Curent Low.</td></tr>
<tr><td>[14]</td><td>Above current, high</td><td>The motor current is higher than set in parameter 4-51 Warning Current High.</td></tr>
<tr><td>[15]</td><td>Out of speed range</td><td>The output frequency is outside the frequency range set in pa-rameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[16]</td><td>Below speed, low</td><td>Output speed is lower than the setting in parameter 4-52 Warning Speed Low.</td></tr>
<tr><td>[17]</td><td>Above speed, high</td><td>The output speed is higher than the setting in parameter 4-53 Warning Speed High.</td></tr>
<tr><td>[18]</td><td>Out of feedb. range</td><td>Feedback is below the limit set in parameter 4-56 Warning Feedback Low and parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[19]</td><td>Below feedback, low</td><td>Feedback is below the limit set in parameter 4-56 Warning Feedback Low.</td></tr>
<tr><td>[20]</td><td>Above feedback, high</td><td>Feedback is above the limit set in parameter 4-57 Warning Feedback High.</td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td>The thermal warning turns on when the temperature exceeds the limit in the motor, the drive, the brake resistor, or the thermistor.</td></tr>
<tr><td>[22]</td><td>Ready, no thermal W</td><td>The drive is ready for operation, and there is no overtemperature warning.</td></tr>
</table>
</div>

<span id="page-233"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[23]</td><td>Remote, ready, no TW</td><td>The drive is ready for operation and is in auto-on mode. There is no overtemperature warning.</td></tr>
<tr><td>[24]</td><td>Ready, voltage OK</td><td>The drive is ready for operation and the mains voltage is within the specified voltage range.</td></tr>
<tr><td>[25]</td><td>Reverse</td><td>The motor runs (or is ready to run) clockwise when logic = 0 and runs counterclockwise when logic = 1. The output changes when the reversing signal is applied.</td></tr>
<tr><td>[26]</td><td>Bus OK</td><td>Active communication (no timeout) via the serial communication port.</td></tr>
<tr><td>[27]</td><td>Torque limit &amp; stop</td><td>Used for coast stop and in torque limit conditions. If the drive has received a stop signal and is at the torque limit, the signal is logic 0.</td></tr>
<tr><td>[28]</td><td>Brake, no brake war</td><td>Brake is active, and there are no warnings.</td></tr>
<tr><td>[29]</td><td>Brake ready, no fault</td><td>Brake is ready for operation and there are no faults.</td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td>Output is logic 1 when the brake IGBT is short-circuited. Use this function to protect the drive if there is a fault on the brake mod-ules. To cut out the main voltage from the drive, use the out-put/relay.</td></tr>
<tr><td>[31]</td><td>Relay 123</td><td>Relay is activated when [0] Control Word is selected in parameter group 8-** Communications and Options.</td></tr>
<tr><td>[32]</td><td>Mech brake ctrl</td><td>Enables control of an external mechanical brake. For more infor-mation on mechanical brake control, refer to the drive-specific de-sign guide.</td></tr>
<tr><td>[33]</td><td>Safe stop active</td><td>Indicates that the Safe Torque Off on terminal 37 is activated.</td></tr>
<tr><td>[35]</td><td>External interlock</td><td>The external interlock has been activated via 1 of the digital in-puts.</td></tr>
<tr><td>[38]</td><td>Motor feedback error</td><td></td></tr>
<tr><td>[39]</td><td>Tracking Error</td><td></td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td>Active when the actual speed is outside settings in parameter 4-52 Warning Speed Low and in parameter 4-55 Warning Reference High.</td></tr>
<tr><td>[41]</td><td>Below reference, low</td><td>Active when the actual speed is below speed reference setting.</td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td>Active when the actual speed is above speed reference setting.</td></tr>
<tr><td>[43]</td><td>Extended PID limit</td><td></td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Controls output via bus. The state of the output is set in parame-ter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is retained.</td></tr>
<tr><td>[46]</td><td>Bus ctrl, 1 if timeout</td><td>Controls output via bus. The state of the output is set in parame-ter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is set high (on).</td></tr>
</table>
</div>

<span id="page-234"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[47]</td><td>Bus ctrl, 0 if timeout</td><td>Controls output via bus. The state of the output is set in parame-ter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is set low (off).</td></tr>
<tr><td>[50]</td><td>On reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Active when a VLT® Advanced Cascade Controller MCO 102 or VLT® Motion Control MCO 305 is connected. The output is controlled from the option.</td></tr>
<tr><td>[51]</td><td>MCO controlled</td><td>Active when a VLT® Advanced Cascade Controller MCO 102 or VLT® Motion Control MCO 305 is connected. The output is controlled from the option.</td></tr>
<tr><td>[54]</td><td>24V encoder sim</td><td>Digital outputs 27 and 29 simulate a single-signal HTL encoder. Select source for the signal generation in parameter 5-78 Term 27/29 Encoder Sim.</td></tr>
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
</table>
</div>

<span id="page-235"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td>See parameter group 13-4* Logic Rules. If logic rule 3 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td>See parameter group 13-4* Logic Rules. If logic rule 4 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td>See parameter group 13-4* Logic Rules. If logic rule 5 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[76]</td><td>Logic rule 6</td><td>See parameter group 13-4* Logic Rules. If logic rule 6 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[77]</td><td>Logic rule 7</td><td>See parameter group 13-4* Logic Rules. If logic rule 7 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[78]</td><td>Logic rule 8</td><td>See parameter group 13-4* Logic Rules. If logic rule 8 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[79]</td><td>Logic rule 9</td><td>See parameter group 13-4* Logic Rules. If logic rule 9 is evaluated as true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[80]</td><td>SL digital output A</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [38] Set dig. out. A high is exe-cuted. The output goes low whenever the smart logic action [32] Set dig. out. A low is executed.</td></tr>
<tr><td>[81]</td><td>SL digital output B</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [39] Set dig. out. B high is exe-cuted. The output goes low whenever the smart logic action [33] Set dig. out. B low is executed.</td></tr>
<tr><td>[82]</td><td>SL digital output C</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [40] Set dig. out. C high is exe-cuted. The output goes low whenever the smart logic action [34] Set dig. out. C low is executed.</td></tr>
<tr><td>[83]</td><td>SL digital output D</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [41] Set dig. out. D high is exe-cuted. The output goes low whenever the smart logic action [35] Set dig. out. D low is executed.</td></tr>
<tr><td>[84]</td><td>SL digital output E</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [42] Set dig. out. E high is exe-cuted. The output goes low whenever the smart logic action [36] Set dig. out. E low is executed.</td></tr>
<tr><td>[85]</td><td>SL digital output F</td><td>See parameter 13-52 SL Controller Action. The output goes high whenever the smart logic action [43] Set dig. out. F high is exe-cuted. The output goes low whenever the smart logic action [37] Set dig. out. F low is executed.</td></tr>
<tr><td>[90]</td><td>kWh counter pulse</td><td>Sends a pulse (200 ms pulse width) to the output terminal when-ever kWh counter changes (parameter 15-02 kWh Counter).</td></tr>
<tr><td>[96]</td><td>Reverse after ramp</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
</table>
</div>

<span id="page-236"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[98]</td><td>Virtual master dir.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>A virtual master signal that controls the rotation direction of fol-lowers.</td></tr>
<tr><td>[100]</td><td>Digi. CAM switch A</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 or newer.</td></tr>
<tr><td>[101]</td><td>Digi. CAM sw. A inv</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 or newer.</td></tr>
<tr><td>[102]</td><td>Digi. CAM switch B</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 or newer.</td></tr>
<tr><td>[103]</td><td>Digi. CAM sw. B inv</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 or newer.</td></tr>
<tr><td>[120]</td><td>Local ref active</td><td>Output is high when parameter 3-13 Reference Site = [2] Local.</td></tr>
</table>
</div>

### Table 34: Local Reference Active

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Reference site set in parameter</strong> 3-13 Reference Site</th><th><strong>Local reference active [120]</strong></th><th><strong>Remote reference active [121]</strong></th></tr>
<tr><td>Reference site: Local parameter 3-13 Reference Site</td><td>1</td><td>0</td></tr>
<tr><td>Reference site: Remote parameter 3-13 Reference Site</td><td>0</td><td>1</td></tr>
<tr><td>Reference site: Linked to Hand/ Auto</td><td>–</td><td>–</td></tr>
<tr><td>Hand</td><td>1</td><td>0</td></tr>
<tr><td>Hand⇒off</td><td>1</td><td>0</td></tr>
<tr><td>Auto⇒off</td><td>0</td><td>0</td></tr>
<tr><td>Auto</td><td>0</td><td>1</td></tr>
</table>
</div>

**Table 35: 5-30 Digital Outputs - 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[121]</td><td>Remote ref active</td><td>Output is high when parameter 3-13 Reference Site = [1] Remote or [0] Linked to hand/auto while the LCP is in auto-on mode. See Table 34.</td></tr>
<tr><td>[122]</td><td>No alarm</td><td>Output is high when no alarm is present.</td></tr>
<tr><td>[123]</td><td>Start command active</td><td>Output is high when there is an active start command (that is via digital input bus connection, hand-on, or auto-on), and no stop or start command is active.</td></tr>
</table>
</div>

<span id="page-237"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[124]</td><td>Running reverse</td><td>Output is high when the drive runs counterclockwise (the logical product of the status bits running AND reverse).</td></tr>
<tr><td>[125]</td><td>Drive in hand mode</td><td>Output is high when the drive is in hand-on mode (as indicated by the LED light above [Hand On]).</td></tr>
<tr><td>[126]</td><td>Drive in auto mode</td><td>Output is high when the drive is in auto-on mode (as indicated by the LED light above [Auto On]).</td></tr>
<tr><td>[150]</td><td>CBM warning</td><td></td></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If Alarm 164 ATEX ETR cur.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[152]</td><td>ATEX ETR freq. alarm</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If Alarm 166, ATEX ETR freq.lim.alarm is active, the output is 1.</td></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If Alarm 163 ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set to [20] ATEX ETR or [21] Advanced ETR. If Warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS Flipflop 8</td><td></td></tr>
<tr><td>[179]</td><td>RS Flipflop 9</td><td></td></tr>
<tr><td>[180]</td><td>Clock fault</td><td>The clock fault has been reset to default (2000-01-01) because of a power failure.</td></tr>
<tr><td>[181]</td><td>Prev. maintenance</td><td>One or more preventive maintenance events programmed in pa-rameter 23-10 Maintenance Item has passed the time for the spec-ified action in parameter 23-11 Maintenance Action.</td></tr>
<tr><td>[188]</td><td>AHF capacitor connect</td><td>The capacitors are turned on at 20% (hysteresis of 50% gives an interval of 10–30%). The capacitors are disconnected below 10%. The off delay is 10 s and restarts if the nominal power goes above 10% during the delay. Parameter 5-80 AHF Cap Reconnect Delay is used to guarantee a minimum off time for the capacitors.</td></tr>
<tr><td>[189]</td><td>External fan control</td><td>The internal logics for the internal fan control is transferred to this output to make it possible to control an external fan (relevant for hp duct cooling).</td></tr>
<tr><td>[190]</td><td>Safe function active</td><td></td></tr>
<tr><td>[191]</td><td>Safe opt. reset req.</td><td></td></tr>
<tr><td>[192]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[193]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[194]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[195]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[196]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
</table>
</div>

<span id="page-238"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[197]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[198]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[199]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[210]</td><td>Pos. set. acknowledge</td><td></td></tr>
<tr><td>[221]</td><td>IGBT cooling</td><td>Use this option for handling the overcurrent trips. When the drive detects an overcurrent condition, it shows alarm 13, Overcurrent and triggers a reset. If the overcurrent condition occurs for the 3rd time in a row, the drive shows alarm 13, Overcurrent and initiates a 3-minute delay before the next reset.</td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Homing is completed with the selected homing function in para-meter 17-80 Homing Function.</td></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Positioning is completed and the on-target signal is sent when the actual position is within parameter 3-05 On Reference Window for the duration of parameter 3-09 On Target Time and the actual speed does not exceed parameter 3-05 On Reference Window.</td></tr>
<tr><td>[224]</td><td>Position limit</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position Error for the time set in parameter 4-72 Position Error Timeout.</td></tr>
<tr><td>[225]</td><td>Position error</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>The position is outside the limits set in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>The target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Touch probe positioning is active. The drive monitors the touch probe sensor input.</td></tr>
</table>
</div>

<span id="page-239"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[228]</td><td>Touch sensor found</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>The touch sensor has been detected.</td></tr>
<tr><td>[229]</td><td>Vir. master on ref.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>The virtual master is running on the set reference.</td></tr>
<tr><td>[231]</td><td>In power lim. mot.</td><td></td></tr>
<tr><td>[232]</td><td>In power lim. gen.</td><td></td></tr>
<tr><td>[233]</td><td>In power limit</td><td></td></tr>
<tr><td>[234]</td><td>PE power off</td><td></td></tr>
<tr><td>[246]</td><td>Emcy mode was act.</td><td>The drive has been operating in emergency mode.</td></tr>
<tr><td>[247]</td><td>Emergency mode</td><td>The drive is operating in emergency mode. See parameter group 24-0* Emergency Mode.</td></tr>
<tr><td>[249]</td><td>Emcy m. OPR unexpected</td><td>Emergency mode input or safe stop is not operating as expected, for example, live zero monitoring on an analog input is activated.</td></tr>
<tr><td>[250]</td><td>Emcy mode limits</td><td>During emergency mode operation, 1 of the critical alarms has been activated and suppressed by emergency mode. This may lead to reduced drive performance and expected operation life-time before service is required.</td></tr>
<tr><td>[254]</td><td>Testing emcy mode</td><td>Emergency mode is activated in a special test mode where the drive stops on all alarms.</td></tr>
</table>
</div>

## 5-30 Terminal 27 Digital Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function from the available digital output range and the additional options [60] Counter A (up), [61] Counter A (down), [63] Counter B (up), and [64] Counter B (down). Counters are used in smart logic control functions. All functions are described in Table 33 and <u>Table 35.</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Control ready</td><td></td></tr>
<tr><td>[2]</td><td>Drive ready</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[4]</td><td>Enable/no warning</td><td></td></tr>
<tr><td>[5]</td><td>Running</td><td></td></tr>
<tr><td>[6]</td><td>Running/no warning</td><td></td></tr>
</table>
</div>

![](../../_img/p0239-07.png){width=720px}

<span id="page-240"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[7]</td><td>Run in range/no warn</td><td></td></tr>
<tr><td>[8]</td><td>Run on ref/no warn</td><td></td></tr>
<tr><td>[9]</td><td>Alarm</td><td></td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td></td></tr>
<tr><td>[11]</td><td>At torque limit</td><td></td></tr>
<tr><td>[12]</td><td>Out of current range</td><td></td></tr>
<tr><td>[13]</td><td>Below current, low</td><td></td></tr>
<tr><td>[14]</td><td>Above current, high</td><td></td></tr>
<tr><td>[15]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[16]</td><td>Below speed, low</td><td></td></tr>
<tr><td>[17]</td><td>Above speed, high</td><td></td></tr>
<tr><td>[18]</td><td>Out of feedb. range</td><td></td></tr>
<tr><td>[19]</td><td>Below feedback, low</td><td></td></tr>
<tr><td>[20]</td><td>Above feedback, high</td><td></td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td></td></tr>
<tr><td>[22]</td><td>Ready,no thermal W</td><td></td></tr>
<tr><td>[23]</td><td>Remote,ready, no TW</td><td></td></tr>
<tr><td>[24]</td><td>Ready, Voltage OK</td><td></td></tr>
<tr><td>[25]</td><td>Reverse</td><td></td></tr>
<tr><td>[26]</td><td>Bus OK</td><td></td></tr>
<tr><td>[27]</td><td>Torque limit &amp; stop</td><td></td></tr>
<tr><td>[28]</td><td>Brake, no brake war</td><td></td></tr>
<tr><td>[29]</td><td>Brake ready, no fault</td><td></td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td></td></tr>
<tr><td>[31]</td><td>Relay 123</td><td></td></tr>
<tr><td>[32]</td><td>Mech brake ctrl</td><td></td></tr>
<tr><td>[33]</td><td>Safe stop active</td><td></td></tr>
<tr><td>[35]</td><td>External interlock</td><td></td></tr>
<tr><td>[38]</td><td>Motor feedback error</td><td></td></tr>
<tr><td>[39]</td><td>Tracking error</td><td></td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td></td></tr>
<tr><td>[41]</td><td>Below reference, low</td><td></td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td></td></tr>
<tr><td>[43]</td><td>Extended PID Limit</td><td></td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td></td></tr>
<tr><td>[46]</td><td>Bus ctrl, 1 if timeout</td><td></td></tr>
<tr><td>[47]</td><td>Bus ctrl, 0 if timeout</td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[98]</td><td>Virtual master dir</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[100]</td><td>Digi. CAM switch A</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 and newer.<br>Digital CAM switch A. See parameter group 24-5* Digi. CAM Switch A for more details.</td></tr>
<tr><td>[101]</td><td>Digi. CAM sw. A inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 and newer.<br>Digital CAM switch A inverted. See parameter group 24-5* Digi. CAM Switch A for more details.</td></tr>
<tr><td>[102]</td><td>Digi CAM. switch B</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 and newer.<br>Digital CAM switch B. See parameter group 24-6* Digi. CAM Switch B for more details.</td></tr>
<tr><td>[103]</td><td>Digi. CAM sw B inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.95 or newer.<br>Digital CAM switch B inverted. See parameter group 24-6* Digi. CAM Switch B for more details.</td></tr>
<tr><td>[120]</td><td>Local ref active</td><td></td></tr>
<tr><td>[121]</td><td>Remote ref active</td><td></td></tr>
<tr><td>[122]</td><td>No alarm</td><td></td></tr>
<tr><td>[123]</td><td>Start command activ</td><td></td></tr>
<tr><td>[124]</td><td>Running reverse</td><td></td></tr>
<tr><td>[125]</td><td>Drive in hand mode</td><td></td></tr>
<tr><td>[126]</td><td>Drive in auto mode</td><td></td></tr>
<tr><td>[150]</td><td>CBM warning</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td></td></tr>
<tr><td>[152]</td><td>ATEX ETR freq. alarm</td><td></td></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td></td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td></td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS Flipflops 8</td><td></td></tr>
<tr><td>[179]</td><td>RS flipflops 9</td><td></td></tr>
<tr><td>[180]</td><td>Clock fault</td><td></td></tr>
<tr><td>[181]</td><td>Prev. Maintenance</td><td></td></tr>
</table>
</div>

<span id="page-243"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[188]</td><td>AHF Capacitor Connect</td><td></td></tr>
<tr><td>[189]</td><td>External Fan Control</td><td></td></tr>
<tr><td>[190]</td><td>Safe Function active</td><td></td></tr>
<tr><td>[191]</td><td>Safe Opt. Reset req.</td><td></td></tr>
<tr><td>[192]</td><td>RS Flipflop 0</td><td></td></tr>
<tr><td>[193]</td><td>RS Flipflop 1</td><td></td></tr>
<tr><td>[194]</td><td>RS Flipflop 2</td><td></td></tr>
<tr><td>[195]</td><td>RS Flipflop 3</td><td></td></tr>
<tr><td>[196]</td><td>RS Flipflop 4</td><td></td></tr>
<tr><td>[197]</td><td>RS Flipflop 5</td><td></td></tr>
<tr><td>[198]</td><td>RS Flipflop 6</td><td></td></tr>
<tr><td>[199]</td><td>RS Flipflop 7</td><td></td></tr>
<tr><td>[210]</td><td>Pos. set. acknowledge</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[221]</td><td>IGBT-cooling</td><td></td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[224]</td><td>Position limit</td><td>NOTE: This option is only available in software version 48.0X or newer.</td></tr>
<tr><td>[225]</td><td>Position error</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[228]</td><td>Touch sensor found</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
</table>
</div>

<span id="page-244"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[229]</td><td>Vir. master on ref.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[231]</td><td>In Power Lim. Mot.</td><td></td></tr>
<tr><td>[232]</td><td>In Power Lim. Gen.</td><td></td></tr>
<tr><td>[233]</td><td>In Power Limit</td><td></td></tr>
<tr><td>[234]</td><td>PE power off</td><td></td></tr>
<tr><td>[246]</td><td>Emcy mode was act.</td><td></td></tr>
<tr><td>[247]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[249]</td><td>Emcy m. OPR unexpected</td><td></td></tr>
<tr><td>[250]</td><td>Emcy mode limits</td><td></td></tr>
<tr><td>[254]</td><td>Testing emcy mode</td><td></td></tr>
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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Control ready</td><td></td></tr>
<tr><td>[2]</td><td>Drive ready</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[4]</td><td>Enable/no warning</td><td></td></tr>
</table>
</div>

![](../../_img/p0244-10.png){width=701px}

<span id="page-245"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[5]</td><td>Running</td><td></td></tr>
<tr><td>[6]</td><td>Running/no warning</td><td></td></tr>
<tr><td>[7]</td><td>Run in range/no warn</td><td></td></tr>
<tr><td>[8]</td><td>Run on ref/no warn</td><td></td></tr>
<tr><td>[9]</td><td>Alarm</td><td></td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td></td></tr>
<tr><td>[11]</td><td>At torque limit</td><td></td></tr>
<tr><td>[12]</td><td>Out of current range</td><td></td></tr>
<tr><td>[13]</td><td>Below current, low</td><td></td></tr>
<tr><td>[14]</td><td>Above current, high</td><td></td></tr>
<tr><td>[15]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[16]</td><td>Below speed, low</td><td></td></tr>
<tr><td>[17]</td><td>Above speed, high</td><td></td></tr>
<tr><td>[18]</td><td>Out of feedb. range</td><td></td></tr>
<tr><td>[19]</td><td>Below feedback, low</td><td></td></tr>
<tr><td>[20]</td><td>Above feedback, high</td><td></td></tr>
<tr><td>[21]</td><td>Thermal warning</td><td></td></tr>
<tr><td>[22]</td><td>Ready,no thermal W</td><td></td></tr>
<tr><td>[23]</td><td>Remote,ready, no TW</td><td></td></tr>
<tr><td>[24]</td><td>Ready, Voltage OK</td><td></td></tr>
<tr><td>[25]</td><td>Reverse</td><td></td></tr>
<tr><td>[26]</td><td>Bus OK</td><td></td></tr>
<tr><td>[27]</td><td>Torque limit &amp; stop</td><td></td></tr>
<tr><td>[28]</td><td>Brake, no brake war</td><td></td></tr>
<tr><td>[29]</td><td>Brake ready, no fault</td><td></td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td></td></tr>
<tr><td>[31]</td><td>Relay 123</td><td></td></tr>
<tr><td>[32]</td><td>Mech brake ctrl</td><td></td></tr>
<tr><td>[33]</td><td>Safe stop active</td><td></td></tr>
<tr><td>[35]</td><td>External interlock</td><td></td></tr>
<tr><td>[38]</td><td>Motor feedback error</td><td></td></tr>
<tr><td>[39]</td><td>Tracking error</td><td></td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td></td></tr>
<tr><td>[41]</td><td>Below reference, low</td><td></td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td></td></tr>
<tr><td>[43]</td><td>Extended PID Limit</td><td></td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[98]</td><td>Virtual master dir</td><td>NOTE: This option is only available in FC 302 with IMC software 48.1X or newer.</td></tr>
<tr><td>[120]</td><td>Local ref active</td><td></td></tr>
<tr><td>[121]</td><td>Remote ref active</td><td></td></tr>
<tr><td>[122]</td><td>No alarm</td><td></td></tr>
<tr><td>[123]</td><td>Start command activ</td><td></td></tr>
<tr><td>[124]</td><td>Running reverse</td><td></td></tr>
<tr><td>[125]</td><td>Drive in hand mode</td><td></td></tr>
<tr><td>[126]</td><td>Drive in auto mode</td><td></td></tr>
<tr><td>[150]</td><td>CBM warning</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[151]</td><td>ATEX ETR cur. alarm</td><td></td></tr>
<tr><td>[152]</td><td>ATEX ETR freq. alarm</td><td></td></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td></td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td></td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[180]</td><td>Clock fault</td><td></td></tr>
<tr><td>[181]</td><td>Prev. Maintenance</td><td></td></tr>
<tr><td>[188]</td><td>AHF Capacitor Connect</td><td></td></tr>
<tr><td>[189]</td><td>External Fan Control</td><td></td></tr>
<tr><td>[190]</td><td>Safe Function active</td><td></td></tr>
<tr><td>[191]</td><td>Safe Opt. Reset req.</td><td></td></tr>
<tr><td>[192]</td><td>RS Flipflop 0</td><td></td></tr>
<tr><td>[193]</td><td>RS Flipflop 1</td><td></td></tr>
<tr><td>[194]</td><td>RS Flipflop 2</td><td></td></tr>
<tr><td>[195]</td><td>RS Flipflop 3</td><td></td></tr>
<tr><td>[196]</td><td>RS Flipflop 4</td><td></td></tr>
<tr><td>[197]</td><td>RS Flipflop 5</td><td></td></tr>
<tr><td>[198]</td><td>RS Flipflop 6</td><td></td></tr>
<tr><td>[199]</td><td>RS Flipflop 7</td><td></td></tr>
<tr><td>[221]</td><td>IGBT-cooling</td><td></td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
</table>
</div>

<span id="page-248"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[224]</td><td>Position limit</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[225]</td><td>Position error</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>NOTE: This option is only available in FC 302 with software version 48.0X or newer.</td></tr>
<tr><td>[231]</td><td>In Power Lim. Mot.</td><td></td></tr>
<tr><td>[232]</td><td>In Power Lim. Gen.</td><td></td></tr>
<tr><td>[233]</td><td>In Power Limit</td><td></td></tr>
<tr><td>[234]</td><td>PE power off</td><td></td></tr>
<tr><td>[246]</td><td>Emcy mode was act.</td><td></td></tr>
<tr><td>[247]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[249]</td><td>Emcy m. OPR unexpected</td><td></td></tr>
<tr><td>[250]</td><td>Emcy mode limits</td><td></td></tr>
<tr><td>[254]</td><td>Testing emcy mode</td><td></td></tr>
</table>
</div>
