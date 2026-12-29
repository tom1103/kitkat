# 5.7.2 5-1* Digital Inputs

The digital inputs are used for selecting various functions in the drive. Refer to Table 21 for functions which can be assigned to digital inputs.

Functions in function group 1 have higher priority than functions in function group 2.

**Table 21: Function Groups**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Functions</strong></th></tr>
<tr><td>1</td><td>Reset, coast stop, reset and coast stop, quick stop, DC brake, stop, and the [Off] key.</td></tr>
<tr><td>2</td><td>Start, latched start, reversing, start reversing, jog, and freeze out-put.</td></tr>
</table>
</div>

**Table 22: Digital Input Functions and Terminals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>No operation</td><td>[0]</td><td>All, terminal 32, 33</td></tr>
<tr><td>Reset</td><td>[1]</td><td>All</td></tr>
<tr><td>Coast inverse</td><td>[2]</td><td>All, terminal 27</td></tr>
<tr><td>Coast and reset inv</td><td>[3]</td><td>All</td></tr>
<tr><td>DC-brake inverse</td><td>[5]</td><td>All</td></tr>
<tr><td>Stop inverse</td><td>[6]</td><td>All</td></tr>
<tr><td>External interlock</td><td>[7]</td><td>All</td></tr>
<tr><td>Start</td><td>[8]</td><td>All, terminal 18</td></tr>
<tr><td>Latched start</td><td>[9]</td><td>All</td></tr>
<tr><td>Reversing</td><td>[10]</td><td>All</td></tr>
<tr><td>Start reversing</td><td>[11]</td><td>All</td></tr>
<tr><td>Jog</td><td>[14]</td><td>All, terminal 29</td></tr>
</table>
</div>

<span id="page-143"></span>

**Table 22: Digital Input Functions and Terminals - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>Preset reference on</td><td>[15]</td><td>All</td></tr>
<tr><td>Preset ref bit 0</td><td>[16]</td><td>All</td></tr>
<tr><td>Preset ref bit 1</td><td>[17]</td><td>All</td></tr>
<tr><td>Preset ref bit 2</td><td>[18]</td><td>All</td></tr>
<tr><td>Freeze reference</td><td>[19]</td><td>All</td></tr>
<tr><td>Freeze output</td><td>[20]</td><td>All</td></tr>
<tr><td>Speed up</td><td>[21]</td><td>All</td></tr>
<tr><td>Speed down</td><td>[22]</td><td>All</td></tr>
<tr><td>Set-up select bit 0</td><td>[23]</td><td>All</td></tr>
<tr><td>Set-up select bit 1</td><td>[24]</td><td>All</td></tr>
<tr><td>Pulse input</td><td>[32]</td><td>All</td></tr>
<tr><td>Ramp bit 0</td><td>[34]</td><td>All</td></tr>
<tr><td>Mains failure inverse</td><td>[36]</td><td>All</td></tr>
<tr><td>Emergency mode</td><td>[37]</td><td>All</td></tr>
<tr><td>Ref source bit 0</td><td>[42]</td><td>All</td></tr>
<tr><td>Hand/auto start</td><td>[51]</td><td>All</td></tr>
<tr><td>Run permissive</td><td>[52]</td><td>All</td></tr>
<tr><td>Hand start</td><td>[53]</td><td>All</td></tr>
<tr><td>Auto Start</td><td>[54]</td><td>All</td></tr>
<tr><td>DigiPot increase</td><td>[55]</td><td>All</td></tr>
<tr><td>DigiPot decrease</td><td>[56]</td><td>All</td></tr>
<tr><td>DigiPot clear</td><td>[57]</td><td>All</td></tr>
<tr><td>Counter A (up)</td><td>[60]</td><td>Terminal 29, 33</td></tr>
<tr><td>Counter A (down)</td><td>[61]</td><td>Terminal 29, 33</td></tr>
<tr><td>Reset counter A</td><td>[62]</td><td>All</td></tr>
<tr><td>Counter B (up)</td><td>[63]</td><td>Terminal 29, 33</td></tr>
<tr><td>Counter B (down)</td><td>[64]</td><td>Terminal 29, 33</td></tr>
<tr><td>Reset counter B</td><td>[65]</td><td>All</td></tr>
<tr><td>Sleep mode</td><td>[66]</td><td>All</td></tr>
<tr><td>Timed actions disabled</td><td>[68]</td><td>All</td></tr>
<tr><td>Constant OFF actions</td><td>[69]</td><td>All</td></tr>
<tr><td>Constant ON actions</td><td>[70]</td><td>All</td></tr>
<tr><td>MCO specific</td><td>[75]</td><td>All</td></tr>
<tr><td>Reset preventive maintenance. word</td><td>[78]</td><td>All</td></tr>
<tr><td>PTC card 1</td><td>[80]</td><td></td></tr>
<tr><td>Latched pump derag</td><td>[85]</td><td>All</td></tr>
</table>
</div>

<span id="page-144"></span>

**Table 22: Digital Input Functions and Terminals - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>Flow confirmation</td><td>[86]</td><td>All</td></tr>
<tr><td>Reset flow totalized volume counter</td><td>[87]</td><td>All</td></tr>
<tr><td>Reset flow actual volume counter</td><td>[88]</td><td>All</td></tr>
<tr><td>Reset derag counter</td><td>[89]</td><td>All</td></tr>
<tr><td>Lead pump start</td><td>[120]</td><td>All</td></tr>
<tr><td>Lead pump alternation</td><td>[121]</td><td>All</td></tr>
<tr><td>Pump 1 interlock</td><td>[130]</td><td>All</td></tr>
<tr><td>Pump 2 interlock</td><td>[131]</td><td>All</td></tr>
<tr><td>Pump 3 interlock</td><td>[132]</td><td>All</td></tr>
<tr><td>Pump 4 interlock</td><td>[133]</td><td>All</td></tr>
<tr><td>Pump 5 interlock</td><td>[134]</td><td>All</td></tr>
<tr><td>Pump 6 interlock</td><td>[135]</td><td>All</td></tr>
<tr><td>Pump 7 interlock</td><td>[136]</td><td>All</td></tr>
<tr><td>Pump 8 interlock</td><td>[137]</td><td>All</td></tr>
<tr><td>Pump 9 interlock</td><td>[138]</td><td>All</td></tr>
<tr><td>Pump 1 inverse interlock</td><td>[139]</td><td>All</td></tr>
<tr><td>Pump 2 inverse interlock</td><td>[140]</td><td>All</td></tr>
<tr><td>Pump 3 inverse interlock</td><td>[141]</td><td>All</td></tr>
<tr><td>Pump 4 inverse interlock</td><td>[142]</td><td>All</td></tr>
<tr><td>Pump 5 inverse interlock</td><td>[143]</td><td>All</td></tr>
<tr><td>Pump 6 inverse interlock</td><td>[144]</td><td>All</td></tr>
<tr><td>Pump 7 inverse interlock</td><td>[145]</td><td>All</td></tr>
<tr><td>Pump 8 inverse interlock</td><td>[146]</td><td>All</td></tr>
<tr><td>Pump 9 inverse interlock</td><td>[147]</td><td>All</td></tr>
<tr><td>Emcy mode ref bit 0</td><td>[190]</td><td>All</td></tr>
<tr><td>Emcy mode ref bit 1</td><td>[191]</td><td>All</td></tr>
<tr><td>Emcy mode ref bit 2</td><td>[192]</td><td>All</td></tr>
<tr><td>Emergency setup bit 0</td><td>[193]</td><td>All</td></tr>
<tr><td>Emergency setup bit 1</td><td>[194]</td><td>All</td></tr>
<tr><td>Test emcy mode</td><td>[195]</td><td>All</td></tr>
<tr><td>Reset emcy mode</td><td>[196]</td><td>All</td></tr>
</table>
</div>

All = Terminals 18, 19, 27, 29, 32, 33, X30/2, X30/3, X30/4. X30/ are the terminals on VLT® General Purpose I/O MCB 101.

Functions dedicated to only 1 digital input are stated in the associated parameter.

All digital inputs can be programmed to these functions:

<span id="page-145"></span>

**Table 23: Digital Inputs, Function Descriptions - 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>No reaction to signals transmitted to the terminal.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Resets the drive after a trip/alarm. Not all alarms can be reset.</td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td>(Default digital input 27): Coast stop, inverted input (NC). The drive leaves the motor in free mode. Logic 0 = coast stop.</td></tr>
<tr><td>[3]</td><td>Coast and reset inverse</td><td>Reset and coast stop inverted input (NC). Leaves the motor in free mode and resets the drive. Logic 0 = coast stop and reset.</td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td>Inverted input for DC brake (NC). Stops motor by energizing it with a DC current for a certain time period. See parameter 2-01 DC Brake Current to parameter 2-03 DC Brake Cut In Speed [RPM]. The function is only active when the value in parameter 2-02 DC Braking Time is different from 0. Logic 0 = DC brake.</td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td>Stop inverted function. Generates a stop function when the se-lected terminal goes from logical level 1 to logical level 0.<br>The stop is performed according to the selected ramp time:<br>• Parameter 3-42 Ramp 1 Ramp Down Time.<br>• Parameter 3-52 Ramp 2 Ramp Down Time.<br><strong>NOTE:</strong> When the drive is at the torque limit and has received a<br>stop command, it may not stop by itself. To ensure that the drive stops, configure a digital output to [27] Torque limit and stop. Connect this digital output to a digital input that is configured as coast.</td></tr>
<tr><td>[7]</td><td>External interlock</td><td>Same function as coasting inverse and stop inverse, but this op-tion generates the alarm message External fault on the display when the terminal programmed for coast inverse has signal 0. The alarm message is also active via digital outputs and relay outputs if programmed for external interlock. When the external interlock is removed, the alarm can be reset using a digital input or the [Re-set] key. A delay can be programmed in parameter 22-00 External Interlock Delay. After applying a signal to the input, the reaction described above is delayed with the time set in parameter 22-00 External Interlock Delay.</td></tr>
<tr><td>[8]</td><td>Start</td><td>(Default digital input 18): Select start for a start/stop command. Logic 1 = start, logic 0 = stop.</td></tr>
<tr><td>[9]</td><td>Latched start</td><td>If a pulse is applied for minimum 2 ms, the motor starts. The motor stops when stop inverse is activated, or a reset command (via DI, bus, or LCP) is given.</td></tr>
<tr><td>[10]</td><td>Reversing</td><td>(Default digital input 19): Change the direction of motor shaft ro-tation. Select logic 1 to reverse. The reversing signal only changes the direction of rotation. It does not activate the start function. Select both directions in parameter 4-10 Motor Speed Direction.</td></tr>
<tr><td>[11]</td><td>Start reversing</td><td>Used for start/stop and for reversing on the same wire. Signals on start are not allowed at the same time.</td></tr>
<tr><td>[14]</td><td>Jog</td><td>(Default digital input 29): Activate jog speed. See parameter 3-11 Jog Speed [Hz].</td></tr>
</table>
</div>

![](../../_img/p0145-03.png){width=702px}

<span id="page-146"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[15]</td><td>Preset reference on</td><td>Shifts between external reference and preset reference. It is as-sumed that [1] External/preset has been selected in parameter 3-04 Reference Function. Logic 0 = external reference active; logic 1 = 1 of the 8 preset references is active.</td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td>Preset reference bit 0, 1, and 2 enable a choice between 1 of the 8 preset references according to Table 24.</td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td>Same as [16] Preset ref bit 0.</td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td>Same as [16] Preset ref bit 0.</td></tr>
</table>
</div>

**Table 24: Preset Reference Bit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Preset ref. bit</strong></th><th><strong>2</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Preset ref. 0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Preset ref. 1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>Preset ref. 2</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>Preset ref. 3</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>Preset ref. 4</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td>Preset ref. 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>Preset ref. 6</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Preset ref. 7</td><td>1</td><td>1</td><td>1</td></tr>
</table>
</div>

<span id="page-147"></span>

**Table 25: Digital Inputs, Function Descriptions - 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[19]</td><td>Freeze ref</td><td>Freezes the actual reference, which is now the point of en-able/condition to be used for [21] Speed up and [22] Speed down. If speed up/speed down is used, the speed change always follows ramp 2 (parameter 3-51 Ramp 2 Ramp Up Time and parameter 3-52 Ramp 2 Ramp Down Time) in the range 0–parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[20]</td><td>Freeze output</td><td>Freezes the actual motor frequency (Hz), which is now the point of enable/condition to be used for [21] Speed up and [22] Speed down. If speed up/speed down is used, the speed change always follows ramp 2 (parameter 3-51 Ramp 2 Ramp Up Time and para-meter 3-52 Ramp 2 Ramp Down Time) in the range 0–parameter 1-23 Motor Frequency.<br><strong>NOTE:</strong> When freeze output is active, the drive cannot be stopped via a low [8] Start signal. Stop the drive via a terminal programmed for [2] Coasting inverse or [3] Coast and reset inverse.</td></tr>
<tr><td>[21]</td><td>Speed up</td><td>Select [21] Speed up and [22] Speed down for digital control of the up/down speed (motor potentiometer). Activate this function by selecting either [19] Freeze ref or [20] Freeze output. When speed up/speed down is activated for less than 400 ms, the resulting ref-erence is increased/decreased by 0.1%. If speed up/speed down is activated for more than 400 ms, the resulting reference follows the setting in ramping up/down parameters 3- x1/3-x2.</td></tr>
</table>
</div>

**Table 26: Shut Down/Catch Up**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Speed</strong></th><th><strong>Shut down</strong></th><th><strong>Catch up</strong></th></tr>
<tr><td>Unchanged speed</td><td>0</td><td>0</td></tr>
<tr><td>Reduced by %-value</td><td>1</td><td>0</td></tr>
<tr><td>Increased by %-value</td><td>0</td><td>1</td></tr>
<tr><td>Reduced by %-value</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 27: Digital Inputs, Function Descriptions - 3**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[22]</td><td>Speed down</td><td>Same as [21] Speed up.</td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td>Select [23] Set-up select bit 0 or select [24] Set-up select bit 1 to select 1 of the 4 set-ups. Set parameter 0-10 Active Set-up to [9] Multi Set-up.</td></tr>
<tr><td>[24]</td><td>Set-up select bit 1</td><td>(Default digital input 32): Same as [23] Set-up select bit 0.</td></tr>
<tr><td>[30]</td><td>Counter input</td><td>Precise stop function in parameter 1-83 Precise Stop Function acts as counter stop or speed-compensated counter stop with or with-out reset. Set the counter value in parameter 1-84 Precise Stop Counter Value.</td></tr>
<tr><td>[32]</td><td>Pulse input</td><td>Select this option when using a pulse sequence as either reference or feedback. Scaling is done in parameter group 5-5* Pulse Input.</td></tr>
</table>
</div>

![](../../_img/p0147-07.png){width=702px}

<span id="page-148"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td>Select which ramp to use. Logic 0 selects ramp 1, while logic 1 se-lects ramp 2.</td></tr>
<tr><td>[36]</td><td>Mains failure inverse</td><td>Activates the function selected in parameter 14-10 Mains Failure. Mains failure is active in the logic 0 situation.</td></tr>
</table>
</div>

**Table 28: Preset Ramp Bit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Preset ramp bit</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Ramp 1</td><td>0</td><td>0</td></tr>
<tr><td>Ramp 2</td><td>0</td><td>1</td></tr>
<tr><td>Ramp 3</td><td>1</td><td>0</td></tr>
<tr><td>Ramp 4</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 29: Digital Inputs, Function Descriptions - 4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[37]</td><td>Emergency mode</td><td>A signal applied puts the drive into emergency mode and the pre-set ref bits 0–2 define the operation mode of emergency mode where all other commands are disregarded. See parameter group 24-0* Emergency Mode and parameter group 24-2* Emergency Mode 2.</td></tr>
<tr><td>[42]</td><td>Ref source bit 1</td><td>An active input in bit 0 selects AI54 as the reference source (see parameter group 3-1* References, option [35] Digital input select). An inactive iput selects AI53.</td></tr>
<tr><td>[51]</td><td>Hand/auto start</td><td>Selects hand or auto start. High signal selects auto on only, low signal selects hand on only.</td></tr>
<tr><td>[52]</td><td>Run permissive</td><td>The input terminal, for which the run permissive has been pro-grammed, must be logic 1 before a start command can be ac-cepted. Run permissive has a logic AND function related to the ter-minal, which is programmed for [8] Start, [14] Jog, or [20] Freeze Output. To start running the motor, both conditions must be ful-filled. If run permissive is programmed on multiple terminals, [52] Run permissive needs only be logic 1 on 1 of the terminals to carry out the function. The digital output signal for run request ([8] Start, [14] Jog, or [20] Freeze output) programmed in parameter group 5-3* Digital Outputs or parameter group 5-4* Relays is not affected by run permissive.<br><strong>NOTE:</strong> If no run permissive signal is applied, but either run, jog,<br>or freeze commands are activated, the status line in the display shows either Run Requested, Jog Requested, or Freeze Requested.</td></tr>
</table>
</div>

<span id="page-149"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[53]</td><td>Hand start</td><td>A signal applied puts the drive into hand-on mode as if [Hand On] was pressed on the LCP and a normal stop command is overrid-den. If disconnecting the signal, the motor stops. To make any other start commands valid, another digital input must be as-signed to [54] Auto Start, and a signal applied to this. The [Hand On] and [Auto On] keys on the LCP have no impact. The [Off] key on the LCP overrides [53] Hand start and [54] Auto start. Press ei-ther [Hand On] or [Auto On] to make [53] Hand start and [54] Auto start active again. If there is no signal on neither [53] Hand start nor [54] Auto start, the motor stops regardless of any normal start command applied. If signals are applied to both [53] Hand start and [54] Auto start, the function is auto start. If pressing [Off] on the LCP, the motor stops regardless of the signal on [53] Hand start and [54] Auto start.</td></tr>
<tr><td>[54]</td><td>Auto start</td><td>This selection puts the drive into auto mode as if [Auto On] has been pressed. The function is similar to [53] Hand start.</td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td>Increase signal to the digital potentiometer function described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[56]</td><td>DigiPot Decrease</td><td>Decrease signal to the digital potentiometer function described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[57]</td><td>DigiPot Clear</td><td>Clears the digital potentiometer reference described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td>(Terminal 29 or 33 only). Input for increment counting in the SLC counter.</td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td>(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.</td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td>Input for reset of counter A.</td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td>(Terminal 29 or 33 only). Input for increment counting in the SLC counter.</td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td>(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.</td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td>Input for reset of counter B.</td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td>Forces the drive into sleep mode (see parameter group 22-4* Sleep Mode.</td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td>Timed actions are disabled (see parameter group 23-0* Timed Actions).</td></tr>
<tr><td>[69]</td><td>Constant OFF actions</td><td>Timed actions are set for constant OFF (see parameter group 23-0* Timed Actions).</td></tr>
<tr><td>[70]</td><td>Constant ON actions</td><td>Timed actions are set for constant ON (see parameter group 23-0* Timed Actions).</td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset main. word</td><td>Resets all data in parameter 16-96 Maintenance Word to 0.</td></tr>
</table>
</div>

<span id="page-150"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[80]</td><td>PTC card 1</td><td>All digital inputs can be set to [80] PTC Card 1. However, only 1 digital input must be set to this option.</td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td>Start deragging.</td></tr>
<tr><td>[86]</td><td>Flow confirmation</td><td></td></tr>
<tr><td>[87]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[88]</td><td>Reset flow actual volume counter</td><td></td></tr>
<tr><td>[89]</td><td>Reset derag counter</td><td></td></tr>
<tr><td>[96]</td><td>Mains loss</td><td>Select to improve kinetic backup. When the mains voltage goes back to a level that is close to (but still lower than) the detection level, the output speed increases and kinetic backup remains ac-tive. To avoid this situation, send a status signal to the drive. When the signal on the digital input is low (0), the drive forcibly turns off the kinetic backup.<br><strong>NOTE:</strong> Only available for pulse inputs at terminals 32/33.</td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td>When the signal on the digital input is high (1), the drive forcibly turns off the kinetic backup. For more details, see the description of [96] Mains Loss.<br><strong>NOTE:</strong> Only available for pulse inputs at terminals 32/33.</td></tr>
<tr><td>[120]</td><td>Lead pump start</td><td>Starts/stops the lead pump (controlled by the drive). A start also requires applying a system start signal, for example, to 1 of the digital inputs set for [8] Start.</td></tr>
<tr><td>[121]</td><td>Lead pump alternation</td><td>Forces alternation of the lead pump in a cascade controller. Set pa-rameter 25-50 Lead Pump Alternation to either [2] At command or [3] At staging or at command. Parameter 25-51 Alternation Event can be set to any of the 4 options.</td></tr>
<tr><td>[130]</td><td>Pump 1 interlock</td><td>The function depends on the setting in parameter 25-06 Number of Pumps. If set to [0] No, Pump1 refers to the pump controlled<br>by relay1, and so on. If set to [1] Yes, Pump1 refers to the pump controlled by the drive only (without any of the built-in relays in-volved) and Pump2 to the pump controlled by relay1. Variable speed pump (lead) cannot be interlocked in the basic cascade controller.</td></tr>
<tr><td>[131]</td><td>Pump 2 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
<tr><td>[132]</td><td>Pump 3 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
<tr><td>[133]</td><td>Pump 4 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
<tr><td>[134]</td><td>Pump 5 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
<tr><td>[135]</td><td>Pump 6 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
<tr><td>[136]</td><td>Pump 7 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
<tr><td>[137]</td><td>Pump 8 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
<tr><td>[138]</td><td>Pump 9 interlock</td><td>See explanation in [130] Pump1 interlock.</td></tr>
</table>
</div>

<span id="page-151"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[139]</td><td>Pump 1 inverse interlock</td><td></td></tr>
<tr><td>[140]</td><td>Pump 2 inverse interlock</td><td></td></tr>
<tr><td>[141]</td><td>Pump 3 inverse interlock</td><td></td></tr>
<tr><td>[142]</td><td>Pump 4 inverse interlock</td><td></td></tr>
<tr><td>[143]</td><td>Pump 5 inverse interlock</td><td></td></tr>
<tr><td>[144]</td><td>Pump 6 inverse interlock</td><td></td></tr>
<tr><td>[145]</td><td>Pump 7 inverse interlock</td><td></td></tr>
<tr><td>[146]</td><td>Pump 8 inverse interlock</td><td></td></tr>
<tr><td>[147]</td><td>Pump 9 inverse interlock</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td>Enables a choice between 1 of the 8 preset references according to Table 24.</td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td>Enables a choice between 1 of the 8 preset references according to Table 24.</td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td>Enables a choice between 1 of the 8 preset references according to Table 24.</td></tr>
<tr><td>[193]</td><td>Emergency mode setup bit 0</td><td>Switch between emergency mode setup 1 to 4 in parame-<br>ter group 24-0* Emergency Mode and parameter group 24-4* Emergency Mode 2 without changing starting setup mode for the rest of the parameters.</td></tr>
<tr><td>[194]</td><td>Emergency mode setup bit 1</td><td>Switch between emergency mode setup 1 to 4 in parame-<br>ter group 24-0* Emergency Mode and parameter group 24-4* Emergency Mode 2 without changing starting setup mode for the rest of the parameters.</td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td>Activation of emergency mode via parameter 24-09 Emergency Mode Alarm Handling, option [2] Trip all alarms/test with stop<br>on all alarms and in normal operation mode. The test timer is<br>set in parameter 24-42 Timeout for Emergency Mode Test, and countdown starts when the test signal is active.</td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td>When operating in emergency mode with impulse signals (pa-rameter 24-43 Emergency Mode Signal Operation, option [2] Im-pulse, set-reset), the reset signal stops the emergency mode oper-ation.</td></tr>
</table>
</div>

## 5-10 Terminal 18 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function from the available digital input range. All functions are described in <u>Table 23, Table 25, Table 27, and Table 29.</u>

<span id="page-152"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[7]</td><td>External interlock</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched start</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[14]</td><td>Jog</td><td></td></tr>
<tr><td>[15]</td><td>Preset reference on</td><td></td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td></td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td></td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td></td></tr>
<tr><td>[19]</td><td>Freeze reference</td><td></td></tr>
<tr><td>[20]</td><td>Freeze output</td><td></td></tr>
<tr><td>[21]</td><td>Speed up</td><td></td></tr>
<tr><td>[22]</td><td>Speed down</td><td></td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td></td></tr>
<tr><td>[24]</td><td>Set-up select bit 1</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
<tr><td>[36]</td><td>Mains failure inverse</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[42]</td><td>Ref source bit 0</td><td></td></tr>
<tr><td>[51]</td><td>Hand/auto on</td><td></td></tr>
<tr><td>[52]</td><td>Run permissive</td><td></td></tr>
<tr><td>[53]</td><td>Hand start</td><td></td></tr>
<tr><td>[54]</td><td>Auto start</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td></td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
</table>
</div>

![](../../_img/p0152-02.png){width=702px}

<span id="page-153"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[69]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[70]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset maint. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td></td></tr>
<tr><td>[86]</td><td>Flow confirmation</td><td></td></tr>
<tr><td>[87]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[88]</td><td>Reset flow actual volume counter</td><td></td></tr>
<tr><td>[89]</td><td>Reset derag counter</td><td></td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[120]</td><td>Lead pump start</td><td></td></tr>
<tr><td>[121]</td><td>Lead pump alternation</td><td></td></tr>
<tr><td>[130]</td><td>Pump 1 interlock</td><td></td></tr>
<tr><td>[131]</td><td>Pump 2 interlock</td><td></td></tr>
<tr><td>[132]</td><td>Pump 3 interlock</td><td></td></tr>
<tr><td>[133]</td><td>Pump 4 interlock</td><td></td></tr>
<tr><td>[134]</td><td>Pump 5 interlock</td><td></td></tr>
<tr><td>[135]</td><td>Pump 6 interlock</td><td></td></tr>
<tr><td>[136]</td><td>Pump 7 interlock</td><td></td></tr>
<tr><td>[137]</td><td>Pump 8 interlock</td><td></td></tr>
<tr><td>[138]</td><td>Pump 9 interlock</td><td></td></tr>
<tr><td>[139]</td><td>Pump 1 inverse interlock</td><td></td></tr>
<tr><td>[140]</td><td>Pump 2 inverse interlock</td><td></td></tr>
<tr><td>[141]</td><td>Pump 3 inverse interlock</td><td></td></tr>
<tr><td>[142]</td><td>Pump 4 inverse interlock</td><td></td></tr>
<tr><td>[143]</td><td>Pump 5 inverse interlock</td><td></td></tr>
<tr><td>[144]</td><td>Pump 6 inverse interlock</td><td></td></tr>
<tr><td>[145]</td><td>Pump 7 inverse interlock</td><td></td></tr>
<tr><td>[146]</td><td>Pump 8 inverse interlock</td><td></td></tr>
<tr><td>[147]</td><td>Pump 9 inverse interlock</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[193]</td><td>Emergency mode setup bit 0</td><td></td></tr>
<tr><td>[194]</td><td>Emergency mode setup bit 1</td><td></td></tr>
</table>
</div>

![](../../_img/p0153-02.png){width=701px}

<span id="page-154"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
</table>
</div>

![](../../_img/p0154-02.png){width=362px}

## 5-11 Terminal 19 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-12 Terminal 27 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-13 Terminal 29 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function from the available digital input range. All functions are described in <u>Table 23, Table 25, Table 27, and Table 29.</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[7]</td><td>External interlock</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched start</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[14]</td><td>Jog</td><td></td></tr>
<tr><td>[15]</td><td>Preset reference on</td><td></td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td></td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td></td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td></td></tr>
</table>
</div>

![](../../_img/p0154-13.png){width=702px}

<span id="page-155"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[19]</td><td>Freeze reference</td><td></td></tr>
<tr><td>[20]</td><td>Freeze output</td><td></td></tr>
<tr><td>[21]</td><td>Speed up</td><td></td></tr>
<tr><td>[22]</td><td>Speed down</td><td></td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td></td></tr>
<tr><td>[24]</td><td>Set-up select bit 1</td><td></td></tr>
<tr><td>[30]</td><td>Counter input</td><td></td></tr>
<tr><td>[32]</td><td>Pulse input</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
<tr><td>[36]</td><td>Mains failure inverse</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[42]</td><td>Ref source bit 0</td><td></td></tr>
<tr><td>[51]</td><td>Hand/auto on</td><td></td></tr>
<tr><td>[52]</td><td>Run permissive</td><td></td></tr>
<tr><td>[53]</td><td>Hand start</td><td></td></tr>
<tr><td>[54]</td><td>Auto start</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td></td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td></td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
<tr><td>[69]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[70]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset maint. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td></td></tr>
<tr><td>[86]</td><td>Flow confirmation</td><td></td></tr>
<tr><td>[87]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[88]</td><td>Reset flow actual volume counter</td><td></td></tr>
<tr><td>[89]</td><td>Reset derag counter</td><td></td></tr>
</table>
</div>

![](../../_img/p0155-02.png){width=701px}

<span id="page-156"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[120]</td><td>Lead pump start</td><td></td></tr>
<tr><td>[121]</td><td>Lead pump alternation</td><td></td></tr>
<tr><td>[130]</td><td>Pump 1 interlock</td><td></td></tr>
<tr><td>[131]</td><td>Pump 2 interlock</td><td></td></tr>
<tr><td>[132]</td><td>Pump 3 interlock</td><td></td></tr>
<tr><td>[133]</td><td>Pump 4 interlock</td><td></td></tr>
<tr><td>[134]</td><td>Pump 5 interlock</td><td></td></tr>
<tr><td>[135]</td><td>Pump 6 interlock</td><td></td></tr>
<tr><td>[136]</td><td>Pump 7 interlock</td><td></td></tr>
<tr><td>[137]</td><td>Pump 8 interlock</td><td></td></tr>
<tr><td>[138]</td><td>Pump 9 interlock</td><td></td></tr>
<tr><td>[139]</td><td>Pump 1 inverse interlock</td><td></td></tr>
<tr><td>[140]</td><td>Pump 2 inverse interlock</td><td></td></tr>
<tr><td>[141]</td><td>Pump 3 inverse interlock</td><td></td></tr>
<tr><td>[142]</td><td>Pump 4 inverse interlock</td><td></td></tr>
<tr><td>[143]</td><td>Pump 5 inverse interlock</td><td></td></tr>
<tr><td>[144]</td><td>Pump 6 inverse interlock</td><td></td></tr>
<tr><td>[145]</td><td>Pump 7 inverse interlock</td><td></td></tr>
<tr><td>[146]</td><td>Pump 8 inverse interlock</td><td></td></tr>
<tr><td>[147]</td><td>Pump 9 inverse interlock</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[193]</td><td>Emergency mode setup bit 0</td><td></td></tr>
<tr><td>[194]</td><td>Emergency mode setup bit 1</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
</table>
</div>

![](../../_img/p0156-02.png){width=362px}

## 5-14 Terminal 32 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

<span id="page-157"></span>

## 5-15 Terminal 33 Digital Inputs

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-13 Terminal 29 Digital Input.

## 5-16 Terminal X30/2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-17 Terminal X30/3 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-18 Terminal X30/4 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## Parameter 5-19 Terminal 37 Safe Stop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Safe stop alarm</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Options [4] PTC 1 Alarm to [9] PTC 1 & Relay W/A are only available when the VLT® PTC Thermistor Card MCB 112 is connected.

**NOTE:** Selecting Auto Reset/Warning enables automatic restart of the drive.

Use this parameter to configure the Safe Torque Off functionality. A warning message makes the drive coast the motor and enables the automatic restart. An alarm message makes the drive coast the motor and requires a manual restart (via a fieldbus, Digital I/O, or by pressing [ _RESET_ ] on the LCP). When the VLT® PTC Thermistor Card MCB 112 is mounted, configure the PTC options to get the full benefit from the alarm handling.

<span id="page-158"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Safe stop alarm</td><td>Coasts the drive when Safe Torque Off is activated. Manual reset from LCP, digital input, or fieldbus.</td></tr>
<tr><td>[3]</td><td>Safe stop warning</td><td>Coasts the drive when Safe Torque Off is activated (terminal 37 off). When the Safe Torque Off circuit is re-established, the drive continues without manual reset.</td></tr>
<tr><td>[4]</td><td>PTC 1 alarm</td><td>Coasts the drive when Safe Torque Off is activated. Manual reset from LCP, digital input, or fieldbus.</td></tr>
<tr><td>[5]</td><td>PTC 1 warning</td><td>Coasts the drive when Safe Torque Off is activated (terminal 37 off). When the Safe Torque Off circuit is re-established, the drive continues without manual reset, unless a digital input set to [80] PTC Card 1 is still enabled.</td></tr>
<tr><td>[6]</td><td>PTC 1 &amp; Relay A</td><td>This option is used when the VLT® PTC Thermistor Card MCB 112 gates with a stop key through a safety relay to terminal 37. Coasts the drive when Safe Torque Off is activated. Manual reset from LCP, digital input, or fieldbus.</td></tr>
<tr><td>[7]</td><td>PTC 1 &amp; Relay W</td><td>This option is used when the VLT® PTC Thermistor Card MCB 112 gates with a stop key through a safety relay to terminal 37. Coasts the drive when Safe Torque Off is activated (terminal 37 off). When the Safe Torque Off circuit is re-established, the drive continues without manual reset, unless a digital input set to [80] PTC Card 1 is still enabled.</td></tr>
<tr><td>[8]</td><td>PTC 1 &amp; Relay A/W</td><td>This option enables using a combination of alarm and warning.</td></tr>
<tr><td>[9]</td><td>PTC 1 &amp; Relay W/A</td><td>This option enables using a combination of warning and alarm.</td></tr>
</table>
</div>

**Table 30: Overview of Functions, Alarms, and Warnings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Number</strong></th><th><strong>PTC</strong></th><th><strong>Relay</strong></th></tr>
<tr><td>No function</td><td>[0]</td><td>–</td><td>–</td></tr>
<tr><td>Safe Torque Off alarm</td><td>[1]*</td><td>–</td><td>Safe Torque Off [A68 <sup>(1)(1)</sup> ]</td></tr>
<tr><td>Safe Torque Off warning</td><td>[3]</td><td>–</td><td>Safe Torque Off [W68<sup>(1)</sup> ]</td></tr>
<tr><td>PTC 1 alarm</td><td>[4]</td><td>PTC 1 Safe Torque Off [A71]</td><td>–</td></tr>
<tr><td>PTC 1 warning</td><td>[5]</td><td>PTC 1 Safe Torque Off [W71]</td><td>–</td></tr>
<tr><td>PTC 1 and relay A</td><td>[6]</td><td>PTC 1 Safe Torque off [A71]</td><td>Safe Torque Off [A68]</td></tr>
<tr><td>PTC 1 and relay W</td><td>[7]</td><td>PTC 1 Safe Torque Off [W71]</td><td>Safe Torque Off [W68]</td></tr>
<tr><td>PTC 1 and relay A/W</td><td>[8]</td><td>PTC 1 Safe Torque Off [A71]</td><td>Safe Torque Off [W68]</td></tr>
<tr><td>PTC 1 and relay W/A</td><td>[9]</td><td>PTC 1 Safe Torque Off [W71]</td><td>Safe Torque Off [A68]</td></tr>
</table>
</div>

_1) W means warning and A means alarm._

A dangerous failure related to STO issues _alarm 72, Dangerous Failure_ .

## Parameter 5-20 Terminal X46/1 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0158-08.png){width=701px}

<span id="page-159"></span>

Select the function from the available digital input range. All functions are described in <u>Table 23, Table 25, Table 27, and Table 29.</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[7]</td><td>External interlock</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[14]</td><td>Jog</td><td></td></tr>
<tr><td>[15]</td><td>Preset reference on</td><td></td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td></td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td></td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td></td></tr>
<tr><td>[19]</td><td>Freeze reference</td><td></td></tr>
<tr><td>[20]</td><td>Freeze output</td><td></td></tr>
<tr><td>[21]</td><td>Speed up</td><td></td></tr>
<tr><td>[22]</td><td>Speed down</td><td></td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td></td></tr>
<tr><td>[24]</td><td>Set-up select bit 1</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
<tr><td>[36]</td><td>Mains failure inverse</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[42]</td><td>Ref source bit 0</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td></td></tr>
<tr><td>[52]</td><td>Run permissive</td><td></td></tr>
<tr><td>[53]</td><td>Hand start</td><td></td></tr>
<tr><td>[54]</td><td>Auto start</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[66]</td><td>Sleep mode</td><td></td></tr>
</table>
</div>

![](../../_img/p0159-03.png){width=701px}

<span id="page-160"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
<tr><td>[69]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[70]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset maint. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[85]</td><td>Latched pump derag</td><td></td></tr>
<tr><td>[86]</td><td>Flow confirmation</td><td></td></tr>
<tr><td>[87]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[88]</td><td>Reset flow actual volume counter</td><td></td></tr>
<tr><td>[89]</td><td>Reset derag counter</td><td></td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[120]</td><td>Lead pump start</td><td></td></tr>
<tr><td>[121]</td><td>Lead pump alternation</td><td></td></tr>
<tr><td>[130]</td><td>Pump 1 interlock</td><td></td></tr>
<tr><td>[131]</td><td>Pump 2 interlock</td><td></td></tr>
<tr><td>[132]</td><td>Pump 3 interlock</td><td></td></tr>
<tr><td>[133]</td><td>Pump 4 interlock</td><td></td></tr>
<tr><td>[134]</td><td>Pump 5 interlock</td><td></td></tr>
<tr><td>[135]</td><td>Pump 6 interlock</td><td></td></tr>
<tr><td>[136]</td><td>Pump 7 interlock</td><td></td></tr>
<tr><td>[137]</td><td>Pump 8 interlock</td><td></td></tr>
<tr><td>[138]</td><td>Pump 9 interlock</td><td></td></tr>
<tr><td>[139]</td><td>Pump 1 inverse interlock</td><td></td></tr>
<tr><td>[140]</td><td>Pump 2 inverse interlock</td><td></td></tr>
<tr><td>[141]</td><td>Pump 3 inverse interlock</td><td></td></tr>
<tr><td>[142]</td><td>Pump 4 inverse interlock</td><td></td></tr>
<tr><td>[143]</td><td>Pump 5 inverse interlock</td><td></td></tr>
<tr><td>[144]</td><td>Pump 6 inverse interlock</td><td></td></tr>
<tr><td>[145]</td><td>Pump 7 inverse interlock</td><td></td></tr>
<tr><td>[146]</td><td>Pump 8 inverse interlock</td><td></td></tr>
<tr><td>[147]</td><td>Pump 9 inverse interlock</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[193]</td><td>Emergency setup bit 0</td><td></td></tr>
</table>
</div>

![](../../_img/p0160-02.png){width=701px}

<span id="page-161"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[194]</td><td>Emergency setup bit 1</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
</table>
</div>

## 5-21 Terminal X46/3 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-22 Terminal X46/5 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-23 Terminal X46/7 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-24 Terminal X46/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-25 Terminal X46/11 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-26 Terminal X46/13 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0161-18.png){width=701px}

<span id="page-162"></span>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.
