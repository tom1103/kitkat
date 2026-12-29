# 6.7.4 5-4* Relays

This parameter groups contains parameters for configuring the timing and the output functions for the relays.

## 5-40 Function Relay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select options to define the function of the relays. Relay 1 [0], relay 2 [1]. With VLT® Extended Relay Card MCB 113 installed: Relay 3 [2], Relay 4 [3], Relay 5 [4], Relay 6 [5]. With VLT® Relay Card MCB 105 installed: Relay 7 [6], relay 8 [7], Relay 9 [8].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>All digital and relay outputs are by default set to No Operation.</td></tr>
<tr><td>[1]</td><td>Control ready</td><td>The control card is ready.</td></tr>
<tr><td>[2]</td><td>Drive ready</td><td>The drive is ready to operate. Mains and control supplies are OK.</td></tr>
</table>
</div>

![](../../_img/p0248-08.png){width=701px}

<span id="page-249"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>Drive rdy/rem ctrl</td><td>The drive is ready for operation and is in auto-on mode.</td></tr>
<tr><td>[4]</td><td>Enable/no warning</td><td>Ready for operation. No start or stop commands have been applied (start/disable). No warnings are active.</td></tr>
<tr><td>[5]</td><td>Running</td><td>The motor is running, and shaft torque is present.</td></tr>
<tr><td>[6]</td><td>Running/no warning</td><td>Output speed is higher than the speed set in parameter 1-81 Min Speed for Function at Stop [RPM]. The motor runs and there are no warnings.</td></tr>
<tr><td>[7]</td><td>Run in range/no warn</td><td>The motor runs within the programmed current and the speed ranges set in parameter 4-50 Warning Current Low and parameter 4-53 Warning Speed High. No warnings.</td></tr>
<tr><td>[8]</td><td>Run on ref/no warn</td><td>The motor runs at reference speed. No warnings.</td></tr>
<tr><td>[9]</td><td>Alarm</td><td>An alarm activates the output. No warnings.</td></tr>
<tr><td>[10]</td><td>Alarm or warning</td><td>An alarm or a warning activates the output.</td></tr>
<tr><td>[11]</td><td>At torque limit</td><td>The torque limit set in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode has been exceeded.</td></tr>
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
<tr><td>[22]</td><td>Ready,no thermal W</td><td>The drive is ready for operation and there is no overtemperature warning.</td></tr>
<tr><td>[23]</td><td>Remote,ready, no TW</td><td>The drive is ready for operation and is in auto-on mode. There is no overtemperature warning.</td></tr>
<tr><td>[24]</td><td>Ready, Voltage OK</td><td>The drive is ready for operation and the mains voltage is within the specified voltage range.</td></tr>
</table>
</div>

![](../../_img/p0249-02.png){width=720px}

<span id="page-250"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[25]</td><td>Reverse</td><td>The motor runs (or is ready to run) clockwise when logic = 0 and counterclockwise when logic = 1. The output changes as soon as the reversing signal is applied.</td></tr>
<tr><td>[26]</td><td>Bus OK</td><td>Active communication (no timeout) via the serial communication port.</td></tr>
<tr><td>[27]</td><td>Torque limit &amp; stop</td><td>Use for performing a coasted stop in a torque limit condition.<br>If the drive has received a stop signal and is in torque limit, the signal is logic 0.</td></tr>
<tr><td>[28]</td><td>Brake, no brake war</td><td>Brake is active and there are no warnings.</td></tr>
<tr><td>[29]</td><td>Brake ready, no fault</td><td>Brake is ready for operation and there are no faults.</td></tr>
<tr><td>[30]</td><td>Brake fault (IGBT)</td><td>Output is logic 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake module. Use the digital output/relay to cut out the main voltage from the drive.</td></tr>
<tr><td>[31]</td><td>Relay 123</td><td>Digital output/relay is activated when [0] Control Word is selected in parameter group 8-** Comm. and Options.</td></tr>
<tr><td>[32]</td><td>Mech brake ctrl</td><td>Selection of mechanical brake control. When selected parameters in parameter group 2-2* Mechanical Brake are active. The output must be reinforced to carry the current for the coil in the brake. Usually solved by connecting an external relay to the selected digital output.</td></tr>
<tr><td>[33]</td><td>Safe stop active</td><td>Indicates that the Safe Torque Off on terminal 37 has been activated.<br>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[35]</td><td>External interlock</td><td></td></tr>
<tr><td>[36]</td><td>Control word bit 11</td><td>Activate relay 1 by control word from fieldbus. No other functional impact in the drive. Typical application: Controlling auxiliary device from fieldbus. The function is valid when [0] FC profile in parameter 8-10 Control Word Profile is selected.</td></tr>
<tr><td>[37]</td><td>Control word bit 12</td><td>NOTE: This option is only available in FC 302.<br>Activate relay 2 by control word from fieldbus. No other functional impact in the drive. Typical application: Controlling auxiliary device from fieldbus. The function is valid when [0] FC profile in parameter 8-10 Control Word Profile is selected.</td></tr>
<tr><td>[38]</td><td>Motor feedback error</td><td>Failure in the speed feedback loop from motor running in closed loop. The output can eventually be used to prepare switching the drive in open loop in an emergency case.</td></tr>
<tr><td>[39]</td><td>Tracking error</td><td>When the difference between calculated speed and actual speed in parameter 4-35 Tracking Error is larger than selected, the digital output/relay is active.</td></tr>
<tr><td>[40]</td><td>Out of ref range</td><td>Active when the actual speed is outside the settings in parameter 4-52 Warning Speed Low to parameter 4-55 Warning Reference High.</td></tr>
</table>
</div>

<span id="page-251"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[41]</td><td>Below reference, low</td><td>Active when the actual speed is below speed reference setting.</td></tr>
<tr><td>[42]</td><td>Above ref, high</td><td>Active when actual speed is above speed reference setting.</td></tr>
<tr><td>[43]</td><td>Extended PID Limit</td><td></td></tr>
<tr><td>[45]</td><td>Bus ctrl.</td><td>Controls digital output/relay via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. The output state is retained in the event of bus timeout.</td></tr>
<tr><td>[46]</td><td>Bus ctrl, 1 if timeout</td><td>Controls output via bus. The state of the output is set in parameter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is set high (on).</td></tr>
<tr><td>[47]</td><td>Bus ctrl, 0 if timeout</td><td>Controls output via bus. The state of the output is set in parameter parameter 5-90 Digital &amp; Relay Bus Control. If a bus timeout occurs, the output state is set low (off).</td></tr>
<tr><td>[50]</td><td>On reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X.</td></tr>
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
</table>
</div>

<span id="page-252"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[72]</td><td>Logic rule 2</td><td>See parameter group 13-4* Logic Rules. If logic rule 2 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[73]</td><td>Logic rule 3</td><td>See parameter group 13-4* Logic Rules. If logic rule 3 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[74]</td><td>Logic rule 4</td><td>See parameter group 13-4* Logic Rules. If logic rule 4 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[75]</td><td>Logic rule 5</td><td>See parameter group 13-4* Logic Rules. If logic rule 5 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[76]</td><td>Logic rule 6</td><td>See parameter group 13-4* Logic Rules. If logic rule 6 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[77]</td><td>Logic rule 7</td><td>See parameter group 13-4* Logic Rules. If logic rule 7 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[78]</td><td>Logic rule 8</td><td>See parameter group 13-4* Logic Rules. If logic rule 8 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[79]</td><td>Logic rule 9</td><td>See parameter group 13-4* Logic Rules. If logic rule 9 in SLC is true, the output goes high. Otherwise, it is low.</td></tr>
<tr><td>[80]</td><td>SL digital output A</td><td>See parameter 13-52 SL Controller Action. Output A is low on smart logic action [32] Set digital out A low. Output A is high on smart logic action [38] Set digital out A high.</td></tr>
<tr><td>[81]</td><td>SL digital output B</td><td>See parameter 13-52 SL Controller Action. Output B is low on smart logic action [33] Set digital out B low. Output B is high on smart logic action [39] Set digital out B high.</td></tr>
<tr><td>[82]</td><td>SL digital output C</td><td>See parameter 13-52 SL Controller Action. Output C is low on smart logic action [34] Set digital out C low. Output C is high on smart logic action [40] Set digital out C high.</td></tr>
<tr><td>[83]</td><td>SL digital output D</td><td>See parameter 13-52 SL Controller Action. Output D is low on smart logic action [35] Set digital out D low. Output D is high on smart logic action [41] Set digital out D high.</td></tr>
<tr><td>[84]</td><td>SL digital output E</td><td>See parameter 13-52 SL Controller Action. Output E is low on smart logic action [36] Set digital out E low. Output E is high on smart logic action [42] Set digital out E high.</td></tr>
<tr><td>[85]</td><td>SL digital output F</td><td>See parameter 13-52 SL Controller Action. Output F is low on smart logic action [37] Set digital out F low. Output F is high on smart logic action [43] Set digital out F high.</td></tr>
<tr><td>[96]</td><td>Reverse after ramp</td><td>NOTE: This option is only available with software version 48.1X or newer.<br>See the description in parameter group 5-3* Digital Outputs.</td></tr>
</table>
</div>

<span id="page-253"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[98]</td><td>Virtual master dir.</td><td>NOTE: This option is only available with software version 48.1X or newer.<br>See the description in parameter group 5-3* Digital Outputs.</td></tr>
<tr><td>[120]</td><td>Local ref active</td><td>Output is high when parameter 3-13 Reference Site = [2] Local or when parameter 3-13 Reference Site = [0] Linked to hand auto at the same time as the LCP is in hand-on mode.</td></tr>
</table>
</div>

**Table 36: Local Reference Active**

|**Reference site s**<br>**erence Site**|**et in parameter 3-13 Ref-**|**Local reference active [120]**||**Remote reference active [121]**|
|---|---|---|---|---|
|Reference site: L<br>Reference Site[2]|ocal parameter3-13<br>Local|1||0|
|Reference site: R<br>Reference Site[1]|emote parameter3-13<br>Remote|0||1|
|Reference site: Linked to Hand/ Auto|||||
|Hand||1||0|
|Hand⇒off||1||0|
|Auto⇒off||0||0|
|Auto||0||1|
|**Option**|**Name**||**Description**||
|[121]|Remote ref active||Output is high wh<br>or[0] Linked to ha|en parameter3-13 Reference Site=[1] Remote<br>nd/auto while the LCP.|
|[122]|No alarm||Output is high when no alarm is present.||
|[123]|Start command active||Output is high wh<br>input, bus connec<br>been the last com|en the start command is high (that is via digital<br>tion, [_Hand On_], or [_Auto On_]), and a stop has<br>mand.|
|[124]|Running reverse||Output is high wh<br>logical product of|en the drive is running counterclockwise (the<br>the status bits running AND reverse).|
|[125]|Drive in hand mode||Output is high wh<br>the LED light abo|en the drive is in hand-on mode (as indicated by<br>ve [_Hand On_]).|
|[126]|Drive in auto mode||Output is high wh<br>LED light on abov|en the drive is in auto-on mode (as indicated by<br>e [_Auto On_]).|
|[150]|CBM warning||NOTE:This option is only available in FC 302.||
|[151]|ATEX ETR cur. alarm||Selectable if para<br>to[20] ATEX ETRo<br>_cur.lim.alarm_is ac|meter1-90 Motor Thermal Protectionis set<br>r[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>tive, the output is 1.|
|[152]|ATEX ETR freq. alarm||Selectable if para<br>to[20] ATEX ETRo<br>_freq.lim.alarm_is a|meter1-90 Motor Thermal Protectionis set<br>r[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>ctive, the output is 1.|

![](../../_img/p0253-04.png){width=720px}

<span id="page-254"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[153]</td><td>ATEX ETR cur. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If alarm 163, ATEX ETR cur.lim.warning is active, the output is 1.</td></tr>
<tr><td>[154]</td><td>ATEX ETR freq. warning</td><td>Selectable if parameter 1-90 Motor Thermal Protection is set<br>to [20] ATEX ETR or [21] Advanced ETR. If warning 165, ATEX ETR freq.lim.warning is active, the output is 1.</td></tr>
<tr><td>[173]</td><td>10Wh counter pulse</td><td></td></tr>
<tr><td>[178]</td><td>RS Flipflop 8</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[179]</td><td>RS Flipflop 9</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[180]</td><td>Clock fault</td><td>The clock function has been reset to default (2000-01-01) because of a power failure.</td></tr>
<tr><td>[181]</td><td>Prev. Maintenance</td><td>One or more of the preventive maintenance events programmed in parameter 23-10 Maintenance Item has passed the time for the specified action in parameter 23-22 Maintenance Action.</td></tr>
<tr><td>[188]</td><td>AHF Capacitor Connect</td><td></td></tr>
<tr><td>[189]</td><td>External Fan Control</td><td>The internal logics for the internal fan control is transferred to this output to make it possible to control an external fan (relevant for hp duct cooling).</td></tr>
<tr><td>[190]</td><td>Safe Function active</td><td></td></tr>
<tr><td>[191]</td><td>Safe Opt. Reset req.</td><td></td></tr>
<tr><td>[192]</td><td>RS Flipflop 0</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[193]</td><td>RS Flipflop 1</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[194]</td><td>RS Flipflop 2</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[195]</td><td>RS Flipflop 3</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[196]</td><td>RS Flipflop 4</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[197]</td><td>RS Flipflop 5</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[198]</td><td>RS Flipflop 6</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[199]</td><td>RS Flipflop 7</td><td>See parameter group 13-1* Comparators.</td></tr>
<tr><td>[210]</td><td>Pos. set. acknowledge</td><td>NOTE: This option is available only with software version 48.8X or newer.</td></tr>
<tr><td>[221]</td><td>IGBT-cooling</td><td>Use this option for handling the overcurrent trips. When the drive detects an overcurrent condition, it shows alarm 13, Overcurrent and triggers a reset. If the overcurrent condition occurs 3 times<br>in a row, the drive shows alarm 13, Overcurrent and initiates a 3 minute delay before the next reset.</td></tr>
<tr><td>[222]</td><td>Homing OK</td><td>NOTE: This option is available only with software version 48.0X or newer.<br>Homing is completed with the selected homing function (parameter 17-80 Homing Function).</td></tr>
</table>
</div>

<span id="page-255"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[223]</td><td>On target</td><td>NOTE: This option is available only with software version 48.0X or newer.<br>Positioning is completed and the on target signal is sent when the actual position is within parameter 3-05 On Reference Window for the duration of parameter 3-09 On Target Time and the actual speed does not exceed parameter 3-05 On Reference Window.</td></tr>
<tr><td>[224]</td><td>Position limit</td><td>NOTE: This option is available only with software version 48.0X or newer.<br>The position error exceeds the value in parameter 4-71 Maximum Position Error for the time set in parameter 4-72 Position Error Timeout.</td></tr>
<tr><td>[225]</td><td>Position error</td><td>NOTE: This option is available only with software version 48.0X or newer.<br>The position is outside the limits set in parameter 3-06 Minimum Position and parameter 3-07 Maximum Position.</td></tr>
<tr><td>[226]</td><td>Touch on target</td><td>NOTE: This option is available only with software version 48.0X or newer.<br>Target position is reached in touch probe position mode.</td></tr>
<tr><td>[227]</td><td>Touch activated</td><td>NOTE: This option is available only with software version 48.0X or newer.<br>Touch probe positioning active. The drive monitors the touch probe sensor input.</td></tr>
<tr><td>[228]</td><td>Touch sensor found</td><td>NOTE: This option is available only with software version 48.5X or newer.<br>The touch sensor has been detected.</td></tr>
<tr><td>[229]</td><td>Vir. master on ref.</td><td>NOTE: This option is available only with software version 48.7X or newer.<br>The virtual master is running on the set reference.</td></tr>
<tr><td>[231]</td><td>In power lim. mot.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
<tr><td>[232]</td><td>In power lim. gen.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
<tr><td>[233]</td><td>In power limit</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
</table>
</div>

![](../../_img/p0255-02.png){width=720px}

<span id="page-256"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[234]</td><td>PE power off</td><td></td></tr>
<tr><td>[246]</td><td>Emcy mode was act.</td><td>The drive has been operating in emergency mode.</td></tr>
<tr><td>[247]</td><td>Emergency mode</td><td>The drive is operating in emergency mode. See parameter group 24-0* Emergency Mode.</td></tr>
<tr><td>[249]</td><td>Emcy m. OPR unexptected</td><td>Emergency mode is not operating as expected, for example, live zero monitoring on an analog input is activated.</td></tr>
<tr><td>[250]</td><td>Emcy mode limits</td><td>During emergency mode operation, 1 of the critical alarms has been activated and suppressed by emergency mode. This may lead to reduced drive performance and expected lifetime before service is required.</td></tr>
<tr><td>[254]</td><td>Testing emcy mode</td><td>Emergency mode was activated in a special test mode where the drive stops on all alarms.</td></tr>
</table>
</div>

### 5-41 On Delay, Relay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.01 s</td><td><strong>Parameter type:</strong></td><td>Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay of the relay cut-in time. Select 1 of 2 internal mechanical relays in an array function. See parameter 5-40 Function Relay for details.

![](../../_img/p0256-05.png){width=682px}

**Figure 67: On Delay, Relay**

### 5-42 Off Delay, Relay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.01 s</td><td><strong>Parameter type:</strong></td><td>Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay of the relay cutout time. Select 1 of 2 internal mechanical relays in an array function. See parameter 5-40 Function Relay for details. If the selected event condition changes before a delay timer expires, the relay output is unaffected.

<span id="page-257"></span>

![](../../_img/p0257-01.png){width=682px}

**Figure 68: Off Delay, Relay**
