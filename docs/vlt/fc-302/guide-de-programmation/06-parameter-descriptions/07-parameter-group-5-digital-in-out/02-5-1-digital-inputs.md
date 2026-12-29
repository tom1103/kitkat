# 6.7.2 5-1* Digital Inputs

NOTE: The following parameter is only available in FC 302:

l Parameter 5-13 Terminal 29 Digital Input

The digital inputs are used for selecting various functions in the drive. Refer to Table 24 for functions which can be assigned to digital inputs.

<span id="page-199"></span>

Functions in function group 1 have higher priority than functions in function group 2.

**Table 23: Function Groups**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Group</strong></th><th><strong>Functions</strong></th></tr>
<tr><td>1</td><td>Reset, coast stop, reset and coast stop, quick stop, DC brake, stop, and the [Off] key.</td></tr>
<tr><td>2</td><td>Start, latched start, reversing, start reversing, jog, and freeze out-put.</td></tr>
</table>
</div>

**Table 24: Digital Input Functions and Terminals**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>No operation</td><td>[0]</td><td>All, terminal 32, 33</td></tr>
<tr><td>Reset</td><td>[1]</td><td>All</td></tr>
<tr><td>Coast inverse</td><td>[2]</td><td>All, terminal 27</td></tr>
<tr><td>Coast and reset inverse</td><td>[3]</td><td>All</td></tr>
<tr><td>Quick stop inverse</td><td>[4]</td><td>All</td></tr>
<tr><td>DC brake inverse</td><td>[5]</td><td>All</td></tr>
<tr><td>Stop inverse</td><td>[6]</td><td>All</td></tr>
<tr><td>Start</td><td>[8]</td><td>All, terminal 18</td></tr>
<tr><td>Latched start</td><td>[9]</td><td>All</td></tr>
<tr><td>Reversing</td><td>[10]</td><td>All, terminal 19</td></tr>
<tr><td>Start reversing</td><td>[11]</td><td>All</td></tr>
<tr><td>Enable start forward</td><td>[12]</td><td>All</td></tr>
<tr><td>Enable start reverse</td><td>[13]</td><td>All</td></tr>
<tr><td>Jog</td><td>[14]</td><td>All, terminal 29</td></tr>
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
<tr><td>Precise stop inverse</td><td>[26]</td><td>Terminal 18, 19</td></tr>
<tr><td>Precise start, stop</td><td>[27]</td><td>Terminal 18, 19</td></tr>
<tr><td>Catch up</td><td>[28]</td><td>All</td></tr>
<tr><td>Slow down</td><td>[29]</td><td>All</td></tr>
<tr><td>Counter input</td><td>[30]</td><td>Terminal 29, 33</td></tr>
</table>
</div>

<span id="page-200"></span>

**Table 24: Digital Input Functions and Terminals -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>Pulse input edge triggered</td><td>[31]</td><td>Terminal 29, 33</td></tr>
<tr><td>Pulse input time based</td><td>[32]</td><td>Terminal 29, 33</td></tr>
<tr><td>Ramp bit 0</td><td>[34]</td><td>All</td></tr>
<tr><td>Ramp bit 1</td><td>[35]</td><td>All</td></tr>
<tr><td>Emergency mode</td><td>[37]</td><td>All</td></tr>
<tr><td>Latched precise start</td><td>[40]</td><td>Terminal 18, 19</td></tr>
<tr><td>Latched precise stop inverse</td><td>[41]</td><td>Terminal 18, 19</td></tr>
<tr><td>Restart drive</td><td>[44]</td><td>All</td></tr>
<tr><td>External interlock</td><td>[51]</td><td>–</td></tr>
<tr><td>DigiPot increase</td><td>[55]</td><td>All</td></tr>
<tr><td>DigitPot decrease</td><td>[56]</td><td>All</td></tr>
<tr><td>DigiPot clear</td><td>[57]</td><td>All</td></tr>
<tr><td>DigiPot hoist</td><td>[58]</td><td>All</td></tr>
<tr><td>Counter A (up)</td><td>[60]</td><td>Terminal 29, 33</td></tr>
<tr><td>Counter A (down)</td><td>[61]</td><td>Terminal 29, 33</td></tr>
<tr><td>Reset counter A</td><td>[62]</td><td>All</td></tr>
<tr><td>Counter B (up)</td><td>[63]</td><td>Terminal 29, 33</td></tr>
<tr><td>Counter B (down)</td><td>[64]</td><td>Terminal 29, 33</td></tr>
<tr><td>Reset counter B</td><td>[65]</td><td>All</td></tr>
<tr><td>Timed actions disabled</td><td>[68]</td><td>All</td></tr>
<tr><td>Mech. brake feedb.</td><td>[70]</td><td>All</td></tr>
<tr><td>Mech. brake feedb. inv.</td><td>[71]</td><td>All</td></tr>
<tr><td>PID error inv.</td><td>[72]</td><td>All</td></tr>
<tr><td>PID reset I-part</td><td>[73]</td><td>All</td></tr>
<tr><td>PID enable</td><td>[74]</td><td>All</td></tr>
<tr><td>MCO specific</td><td>[75]</td><td>All</td></tr>
<tr><td>Reset maint. word</td><td>[78]</td><td></td></tr>
<tr><td>PTC card 1</td><td>[80]</td><td>All</td></tr>
<tr><td>PROFIdrive OFF2</td><td>[91]</td><td>All</td></tr>
<tr><td>PROFIdrive OFF3</td><td>[92]</td><td>All</td></tr>
<tr><td>Light-load detection</td><td>[94]</td><td>All</td></tr>
<tr><td>Evacuation</td><td>[95]</td><td>All</td></tr>
<tr><td>Mains loss</td><td>[96]</td><td>Terminal 32, 33</td></tr>
<tr><td>Mains loss inverse</td><td>[97]</td><td>Terminal 32, 33</td></tr>
<tr><td>Start edge triggered</td><td>[98]</td><td>All</td></tr>
<tr><td>Safety option reset</td><td>[100]</td><td></td></tr>
</table>
</div>

<span id="page-201"></span>

**Table 24: Digital Input Functions and Terminals -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>Activate CAM cycles</td><td>[102]</td><td></td></tr>
<tr><td>Act. CAM cycles inv.</td><td>[103]</td><td></td></tr>
<tr><td>Active CAM table</td><td>[104]</td><td></td></tr>
<tr><td>Set vir. mas. pos. to actual</td><td>[105]</td><td></td></tr>
<tr><td>Set master home</td><td>[106]</td><td></td></tr>
<tr><td>Target inverse</td><td>[107]</td><td></td></tr>
<tr><td>Enable master offset</td><td>[108]</td><td>All</td></tr>
<tr><td>Start virtual master</td><td>[109]</td><td>All</td></tr>
<tr><td>Start homing</td><td>[110]</td><td>All</td></tr>
<tr><td>Activate touch</td><td>[111]</td><td>All</td></tr>
<tr><td>Relative position</td><td>[112]</td><td>All</td></tr>
<tr><td>Enable reference</td><td>[113]</td><td>All</td></tr>
<tr><td>Sync. to pos. mode</td><td>[114]</td><td>All</td></tr>
<tr><td>Home sensor</td><td>[115]</td><td>All</td></tr>
<tr><td>Home sensor inverse</td><td>[116]</td><td>All</td></tr>
<tr><td>Touch sensor</td><td>[117]</td><td>All</td></tr>
<tr><td>Touch sensor inverse</td><td>[118]</td><td>All</td></tr>
<tr><td>Speed mode</td><td>[119]</td><td>All</td></tr>
<tr><td>Position vir. master</td><td>[122]</td><td></td></tr>
<tr><td>Master marker</td><td>[123]</td><td></td></tr>
<tr><td>Master marker inv.</td><td>[124]</td><td></td></tr>
<tr><td>Follower marker</td><td>[125]</td><td></td></tr>
<tr><td>Follower marker inv.</td><td>[126]</td><td></td></tr>
<tr><td>Dir. home sensor</td><td>[127]</td><td>All</td></tr>
<tr><td>Dir. home sen. inv.</td><td>[128]</td><td>All</td></tr>
<tr><td>Constant OFF actions</td><td>[129]</td><td></td></tr>
<tr><td>Constant ON actions</td><td>[130]</td><td></td></tr>
<tr><td>Emcy mode ref bit 0</td><td>[190]</td><td>All</td></tr>
<tr><td>Emcy mode ref bit 1</td><td>[191]</td><td>All</td></tr>
<tr><td>Emcy mode ref bit 2</td><td>[192]</td><td>All</td></tr>
<tr><td>Test emcy mode</td><td>[195]</td><td>All</td></tr>
<tr><td>Reset emcy mode</td><td>[196]</td><td>All</td></tr>
<tr><td>Power limit mot.</td><td>[231]</td><td>All</td></tr>
<tr><td>Power limit gen.</td><td>[232]</td><td>All</td></tr>
<tr><td>Power limit both</td><td>[233]</td><td>All</td></tr>
<tr><td>Light load + evacuation</td><td>[234]</td><td>All</td></tr>
</table>
</div>

<span id="page-202"></span>

VLT® AutomationDrive FC 301/FC 302 standard terminals are 18, 19, 27, 29, 32, and 33. VLT® General Purpose I/O MCB 101 terminals are X30/2, X30/3, and X30/4. In FC 302, terminal 29 also functions as an output.

Functions dedicated to only 1 digital input are stated in the associated parameter.

All digital inputs can be programmed to these functions:

**Table 25: Digital Inputs, Function Descriptions - 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>No reaction to signals transmitted to the terminal.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Resets the drive after a trip/alarm. Not all alarms can be reset.</td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td>(Default digital input 27): Coast stop, inverted input (NC). The drive leaves the motor in free mode. Logic 0⇒coast stop.</td></tr>
<tr><td>[3]</td><td>Coast and reset inverse</td><td>Reset and coast stop inverted input (NC). Leaves the motor in free mode and resets the drive. Logic 0⇒coast stop and reset.</td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td>Inverted input (NC). Generates a stop in accordance with quick stop ramp time set in parameter 3-81 Quick Stop Ramp Time. When the motor stops, the shaft is in free mode. Logic 0⇒quick stop.</td></tr>
<tr><td>[5]</td><td>DC brake inverse</td><td>Inverted input for DC brake (NC). Stops motor by energizing it with a DC current for a certain time period. See parameter 2-01 DC Brake Current to parameter 2-03 DC Brake Cut In Speed [RPM]. The function is only active when the value in parameter 2-02 DC Braking Time is different from 0. Logic 0⇒DC brake.</td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td>Stop inverted function. Generates a stop function when the se-lected terminal goes from logical level 1 to logical level 0.<br>The stop is performed according to the selected ramp time:<br>• Parameter 3-42 Ramp 1 Ramp Down Time,<br>• Parameter 3-52 Ramp 2 Ramp Down Time,<br>• Parameter 3-62 Ramp 3 Ramp down Time, and<br>• Parameter 3-72 Ramp 4 Ramp Down Time.<br>NOTE: When the drive is at the torque limit and has received a<br>stop command, it may not stop by itself. To ensure that the drive stops, configure a digital output to [27] Torque limit and stop. Connect this digital output to a digital input that is configured as coast.</td></tr>
<tr><td>[8]</td><td>Start</td><td>(Default digital input 18): Select start for a start/stop command. Logic 1 = start, logic 0⇒stop.</td></tr>
<tr><td>[9]</td><td>Latched start</td><td>If a pulse is applied for minimum 2 ms, the motor starts. The motor stops when stop inverse is activated, or a reset command (via DI, bus, or LCP) is given.</td></tr>
<tr><td>[10]</td><td>Reversing</td><td>(Default digital input 19): Change the direction of motor shaft ro-tation. Select logic 1 to reverse. The reversing signal only changes the direction of rotation. It does not activate the start function. Select both directions in parameter 4-10 Motor Speed Direction. The function is not active in process closed loop.</td></tr>
<tr><td>[11]</td><td>Start reversing</td><td>Used for start/stop and for reversing on the same wire. Signals on start are not allowed at the same time.</td></tr>
</table>
</div>

<span id="page-203"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[12]</td><td>Enable start forward</td><td>Disengages the counterclockwise movement and allows clockwise direction.</td></tr>
<tr><td>[13]</td><td>Enable start reverse</td><td>Disengages the clockwise movement and allows counterclockwise direction.</td></tr>
<tr><td>[14]</td><td>Jog</td><td>(Default digital input 29): Activate jog speed. See parameter 3-11 Jog Speed [Hz].</td></tr>
<tr><td>[15]</td><td>Preset reference on</td><td>Shifts between external reference and preset reference. It is as-sumed that [1] External/preset has been selected in parameter 3-04 Reference Function. Logic 0 = external reference active; logic 1 = 1 of the 8 preset references is active.</td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td>Preset reference bit 0, 1, and 2 enable a choice between 1 of the 8 preset references according to Table 26.</td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td>Same as [16] Preset ref bit 0.</td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td>Same as [16] Preset ref bit 0.</td></tr>
</table>
</div>

**Table 26: Preset Reference Bit**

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

<span id="page-204"></span>

**Table 27: Digital Inputs, Function Descriptions - 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[19]</td><td>Freeze ref</td><td>Freezes the actual reference, which is now the point of en-able/condition to be used for [21] Speed up and [22] Speed down. If speed up/speed down is used, the speed change always follows ramp 2 (parameter 3-51 Ramp 2 Ramp Up Time and parameter 3-52 Ramp 2 Ramp Down Time) in the range 0–parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[20]</td><td>Freeze output</td><td>Freezes the actual motor frequency (Hz), which is now the point of enable/condition to be used for [21] Speed up and [22] Speed down. If speed up/speed down is used, the speed change always follows ramp 2 (parameter 3-51 Ramp 2 Ramp Up Time and para-meter 3-52 Ramp 2 Ramp Down Time) in the range 0–parameter 1-23 Motor Frequency.<br>NOTE: When freeze output is active, the drive cannot be stopped via a low [8] Start signal. Stop the drive via a terminal programmed for [2] Coasting inverse or [3] Coast and reset inverse.</td></tr>
<tr><td>[21]</td><td>Speed up</td><td>Select [21] Speed up and [22] Speed down for digital control of the up/down speed (motor potentiometer). Activate this function by selecting either [19] Freeze ref or [20] Freeze output. When speed up/speed down is activated for less than 400 ms, the resulting ref-erence is increased/decreased by 0.1%. If speed up/speed down is activated for more than 400 ms, the resulting reference follows the setting in ramping up/down parameters 3- x1/3-x2.</td></tr>
</table>
</div>

**Table 28: Shut Down/Catch Up**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Shut down</strong></th><th><strong>Catch up</strong></th></tr>
<tr><td>Unchanged speed</td><td>0</td><td>0</td></tr>
<tr><td>Reduced by %-value</td><td>1</td><td>0</td></tr>
<tr><td>Increased by %-value</td><td>0</td><td>1</td></tr>
<tr><td>Reduced by %-value</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 29: Digital Inputs, Function Descriptions - 3**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[22]</td><td>Speed down</td><td>Same as [21] Speed up.</td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td>Select [23] Set-up select bit 0 or select [24] Set-up select bit 1 to select 1 of the 4 set-ups. Set parameter 0-10 Active Set-up to [9] Multi Set-up.</td></tr>
<tr><td>[24]</td><td>Set-up select bit 1</td><td>(Default digital input 32): Same as [23] Set-up select bit 0.</td></tr>
<tr><td>[26]</td><td>Precise stop inv.</td><td>Sends an inverted stop signal when the precise stop function is activated in parameter 1-83 Precise Stop Function. Precise stop inverse function is available for terminals 18 or 19.</td></tr>
</table>
</div>

<span id="page-205"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[27]</td><td>Precise start, stop</td><td>Use when [0] Precise ramp stop is selected in parameter 1-83 Pre-cise Stop Function. Precise start, stop is available for terminals 18 and 19. Precise start ensures that the rotor turning angle from standing still to reference is the same for each start (for same ramp time, same setpoint). This function is the equivalent to the precise stop where the rotor turning angle from reference to standstill is the same for each stop. When using parameter 1-83 Precise Stop Functionoption [1] Cnt stop with reset or [2] Cnt stop w/o reset: The drive needs a precise stop signal before reaching the value<br>of parameter 1-84 Precise Stop Counter Value. If this signal is not supplied, the drive does not stop when the value in parameter 1-84 Precise Stop Counter Value is reached. Trigger precise start, stop by a digital input. The function is available for terminals 18 and 19.</td></tr>
<tr><td>[28]</td><td>Catch up</td><td>Increases reference value by percentage (relative) set in parameter 3-12 Catch up/slow Down Value.</td></tr>
<tr><td>[29]</td><td>Slow down</td><td>Reduces reference value by percentage (relative) set in parameter 3-12 Catch up/slow Down Value.</td></tr>
<tr><td>[30]</td><td>Counter input</td><td>Precise stop function in parameter 1-83 Precise Stop Function acts as counter stop or speed-compensated counter stop with or with-out reset. Set the counter value in parameter 1-84 Precise Stop Counter Value.</td></tr>
<tr><td>[31]</td><td>Pulse edge triggered</td><td>Counts the number of pulse flanks per sample time. This gives a higher resolution at high frequencies, but is not as precise at lower frequencies. Use this pulse principle for encoders with low resolu-tion (for example 30 PPR).<br>Pulse e30bb463.10 Sample time<br><strong>Figure 65: Pulse Flanks per Sample Time</strong></td></tr>
<tr><td>[32]</td><td>Pulse time-based</td><td>Measures the duration between pulse flanks. This gives a higher resolution at lower frequencies, but is not as precise at higher fre-quencies. This principle has a cutoff frequency, which makes it un-suited for encoders with low resolutions (for example 30 PPR) at low speeds.<br>Speed [RPM] Speed [RPM] e30bb462.12 Time [sec] Time [sec]<br>a b<br>Sample time e30bb464.11 Pulse<br>Timer<br>Time counter<br>Read timer: Read timer:<br>Time start<br>20 timer tides 20 timer tides<br><strong>Figure 66: Duration Between Pulse Flanks</strong></td></tr>
</table>
</div>

![](../../_img/p0205-03.png){width=720px}

<span id="page-206"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td>Enables a selection between 1 of the 4 ramps available, according to Table 30.</td></tr>
<tr><td>[35]</td><td>Ramp bit 1</td><td>Same as [34] Ramp bit 0.</td></tr>
</table>
</div>

**Table 30: Preset Ramp Bit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Preset ramp bit</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Ramp 1</td><td>0</td><td>0</td></tr>
<tr><td>Ramp 2</td><td>0</td><td>1</td></tr>
<tr><td>Ramp 3</td><td>1</td><td>0</td></tr>
<tr><td>Ramp 4</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 31: Digital Inputs, Function Descriptions - 4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[37]</td><td>Emergency mode</td><td>A signal applied puts the drive into emergency mode and the pre-set ref bits 0–2 define the operation mode of emergency mode where all other commands are disregarded. See parameter group 24-0* Emergency Mode and parameter group 24-2* Emergency Mode 2.</td></tr>
<tr><td>[40]</td><td>Latched precise start</td><td>A latched precise start only requires a pulse of 3 ms on terminals 18 or 19. When using for parameter 1-83 Precise Stop Function[1] Cnt stop with reset or [2] Cnt stop w/o reset: When the reference<br>is reached, the drive internally enables the precise stop signal. This means that the drive does the precise stop when the counter value of parameter 1-84 Precise Stop Counter Value is reached.</td></tr>
<tr><td>[41]</td><td>Latched precise stop inverse</td><td>Sends a latched stop signal when the precise stop function is acti-vated in parameter 1-83 Precise Stop Function. The latched precise stop inverse function is available for terminals 18 or 19.</td></tr>
<tr><td>[44]</td><td>Restart drive</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td>This function makes it possible to give an external fault to the drive. This fault is treated in the same way as an internally gener-ated alarm.</td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td>Increase signal to the digital potentiometer function described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[56]</td><td>DigiPot Decrease</td><td>Decrease signal to the digital potentiometer function described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[57]</td><td>DigiPot Clear</td><td>Clears the digital potentiometer reference described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[58]</td><td>DigiPot hoist</td><td></td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td>(Terminal 29 or 33 only). Input for increment counting in the SLC counter.</td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td>(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.</td></tr>
</table>
</div>

<span id="page-207"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td>Input for reset of counter A.</td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td>(Terminal 29 or 33 only). Input for increment counting in the SLC counter.</td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td>(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.</td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td>Input for reset of counter B.</td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
<tr><td>[70]</td><td>Mech. Brake Feedback</td><td>Brake feedback for hoisting applications: Set parameter 1-01 Motor Control Principle to [3] Flux w/ motor feedback; set parame-ter 1-72 Start Function to [6] Hoist mech brake Ref.</td></tr>
<tr><td>[71]</td><td>Mech. Brake Feedback inv.</td><td>Inverted brake feedback for hoisting applications.</td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td>When enabled, this option inverts the resulting error from<br>the process PID controller. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[73]</td><td>PID reset I-part</td><td>When enabled, this option resets the I-part of the process PID controller. Equivalent to parameter 7-40 Process PID I-part Reset. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[74]</td><td>PID enable</td><td>Enables the extended process PID controller. Equivalent to para-meter 7-50 Process PID Extended PID. Available only if parameter 1-00 Configuration Mode is set to [7] Extended PID Speed OL or [8] Extended PID Speed CL.</td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset main. word</td><td>Resets all data in parameter 16-96 Maintenance Word to 0.</td></tr>
<tr><td>[80]</td><td>PTC Card 1</td><td>All digital inputs can be set to [80] PTC Card 1. However, only 1 digital input must be set to this option.</td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td>The functionality is the same as the corresponding control word bit of the PROFIBUS/PROFINET option.</td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td>The functionality is the same as the corresponding control word bit of the PROFIBUS/PROFINET option.</td></tr>
<tr><td>[94]</td><td>Light Load Detection</td><td>Light-load detection is a feature for lift application to ensure<br>that the lift runs in the evacuation direction which requires the least energy (UPS capacity), during an emergency. See parame-ter 30-25 Light Load Delay [s], parameter 30-26 Delay Before Measurements, parameter 30-27 Light Load Speed [%], parameter 30-28 Evacuation Speed [%], and parameter 30-29 Ramp Time for light-load detection configurations.<br>NOTE: Flying start overrules light load detection.</td></tr>
</table>
</div>

<span id="page-208"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[95]</td><td>Evacuation</td><td>Evacuation Mode is a feature for lift application to enable drives to operate at reduced DC voltage for evacuation of people if there is power failure. When the feature is activated, undervoltage limits and enable voltage limits are reduced so that the drive can be op-erated with 230 V single-phase UPS-supply.</td></tr>
<tr><td>[96]</td><td>Mains loss</td><td>Select to improve kinetic back-up. When the mains voltage goes back to a level that is close to (but still lower than) the detection level, the output speed increases and kinetic back-up remains ac-tive. To avoid this situation, send a status signal to the drive. When the signal on the digital input is low (0), the drive forcibly turns off the kinetic back-up.<br>NOTE: Only available for pulse inputs at terminals 32/33.</td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td>When the signal on the digital input is high (1), the drive forcibly turns off the kinetic backup. For more details, see the description of [96] Mains loss.<br>NOTE: Only available for pulse inputs at terminals 32/33.</td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td>Edge-triggered start command. Keeps the start command alive. It can be used for a start push key.</td></tr>
<tr><td>[100]</td><td>Safety option reset</td><td>Resets the safety option. Available only when the safety option is mounted.</td></tr>
<tr><td>[102]</td><td>Activate CAM Cycles</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.<br>Normally-open contact for activating the number of CAM cycles set in parameter 17-97 Number of CAM Cycles.</td></tr>
<tr><td>[103]</td><td>Act. CAM cycles inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.<br>Normally-closed contact for activating the number of CAM cycles set in parameter 17-97 Number of CAM Cycles.</td></tr>
<tr><td>[104]</td><td>Activate CAM table</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.<br>Signal for activation of new CAM table while running with bump-less transfer.</td></tr>
<tr><td>[105]</td><td>Set vir. mas. pos. to actual</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.<br>Signal for setting virtual master position = actual follower posi-tion. This is needed for setting the correct starting position for po-sition-controlled virtual master ensuring that the virtual master position is aligned with the physical position of the follower.</td></tr>
</table>
</div>

<span id="page-209"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[106]</td><td>Set master home</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.2X or newer.<br>Sets the actual master position to the value of parameter 17-88 Master Home Position.</td></tr>
<tr><td>[107]</td><td>Target inverse</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.<br>Changes the sign of the set target position. For example, if the set target is 1000, the activation of this option changes the value to -1000.</td></tr>
<tr><td>[108]</td><td>Enable master offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Activates the master offset selected in parameter 3-26 Master Offset when parameter 17-93 Master Offset Selectionhas a selection from [1] Absolute to [5] Relative Touch Sensor.</td></tr>
<tr><td>[109]</td><td>Enable. vir.master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Enables signal for the virtual master function. Only applicable when option [10] Synchronization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[110]</td><td>Start homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Starts the homing function selected in parameter 17-80 Homing Function. Must remain high until homing is done, otherwise homing is aborted.</td></tr>
<tr><td>[111]</td><td>Activate touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Activates monitoring of the touch sensor input.</td></tr>
<tr><td>[112]</td><td>Relative position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>This option selects between absolute and relative positioning. The option is valid for the next positioning command.</td></tr>
</table>
</div>

<span id="page-210"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[113]</td><td>Enable reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Positioning mode: The drive activates the selected positioning type and target, and starts the motion towards the new target. The motion starts either immediately or when active position-<br>ing is completed, depending on the settings of parameter 17-90 Absolute Position Mode and parameter 17-91 Relative Position Mode.<br>Synchronization mode: High signal locks the actual follower posi-tion to the actual master position. The follower starts and catches up with the master. Low signal stops the synchronization and the follower makes a controlled stop.</td></tr>
<tr><td>[114]</td><td>Sync. to pos. mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Select positioning in synchronization mode.</td></tr>
<tr><td>[115]</td><td>Home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Normally-open contact for defining the home position. The func-tion is defined in parameter 17-80 Homing Function.</td></tr>
<tr><td>[116]</td><td>Home sensor inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Normally-closed contact for defining the home position. The func-tion is defined in parameter 17-80 Homing Function.</td></tr>
<tr><td>[117]</td><td>Touch sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Normally-open contact. Serves as a reference for touch probe po-sitioning.</td></tr>
<tr><td>[118]</td><td>Touch sensor inv</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Normally-closed contact. Serves as a reference for touch probe po-sitioning.</td></tr>
<tr><td>[119]</td><td>Speed mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.<br>Select the speed mode when [9] Positioning or [10] Synchroniza-tion is selected in parameter 1-00 Configuration Mode. Speed reference is set by reference resource 1 or fieldbus REF1 relative to parameter 3-03 Maximum Reference.</td></tr>
</table>
</div>

<span id="page-211"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[122]</td><td>Position vir. master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Activates position-controlled virtual master when [10] Synchro-nization is selected in parameter 1-00 Configuration Mode. When the option is selected, the following occurs:<br>• Target position is set by Fieldbus Pos. Ref. or preset target is as defined in parameter 3-20 Preset Target.<br>• Speed is set relative to parameter 3-27 Virtual Master Max Ref by the source selected in parameter 3-15 Reference Resource 1 or fieldbus REF1.<br>• Acceleration and deceleration are set as defined in parameter group 3-6* Ramp 3.</td></tr>
<tr><td>[123]</td><td>Master marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Normally-open contact. Serves as input for master marker signal during marker synchronization based on the option selected in parameter 3-33 Sync. Mode &amp; Start behavior.</td></tr>
<tr><td>[124]</td><td>Master marker inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Normally-closed contact. Activates master marker signal for marker synchronization based on the option selected in parame-ter 3-33 Sync. Mode &amp; Start Behavior.</td></tr>
<tr><td>[125]</td><td>Follower marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Normally-open contact. Serves as input for follower marker signal during marker synchronization based on the option selected in parameter 3-33 Sync. Mode &amp; Start Behavior.</td></tr>
<tr><td>[126]</td><td>Follow marker inv</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Normally-closed contact. Serves as input for follower marker sig-nal during marker synchronization based on the option selected in parameter 3-33 Sync. Mode &amp; Start Behavior.</td></tr>
<tr><td>[127]</td><td>Dir. home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Normally open contact for defining the home position at the same edge of the sensor signal independent of running direction. Only for the 2 homing types [2] Home Sync and [9] Direction with Sen-sor.</td></tr>
</table>
</div>

<span id="page-212"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[128]</td><td>Dir. home sen. inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.<br>Normally closed contact for defining the home position at the same edge of the sensor signal independent of running direction. Only for the 2 homing types [2] Home Sync and [9] Direction with Sensor.</td></tr>
<tr><td>[129]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[130]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td>Enables a choice between 1 of the 8 preset reference according to Table 26.</td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td>Enables a choice between 1 of the 8 preset reference according to Table 26.</td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td>Enables a choice between 1 of the 8 preset reference according to Table 26.</td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td>Activation of emergency mode via parameter 24-09 Emergency Mode Alarm Handling, option [2] Trip all alarms/test with stop<br>on all alarms and in normal operation mode. The test timer is<br>set in parameter 24-42 Timeout for Emergency Mode Test, and countdown starts when the test signal is active.</td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td>When operating in emergency mode with impulse signals (pa-rameter 24-43 Emergency Mode Signal Operation, option [2] Im-pulse, set-reset) the reset signal stops the emergency mode opera-tion.</td></tr>
<tr><td>[231]</td><td>Power limit mot.</td><td>NOTE: This option is only available in FC 302.<br>Serves as input to activate the power limit function in the motor mode. See parameter group 4-8* Power Limit.</td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td>NOTE: This option is only available in FC 302.<br>Serves as input to activate the power limit function in the generat-ing mode. See parameter group 4-8* Power Limit.</td></tr>
<tr><td>[233]</td><td>Power limit both</td><td>NOTE: This option is only available in FC 302.<br>Serves as input to activate the power limit function in both the motor and the generating mode. See parameter group 4-8* Power Limit.</td></tr>
<tr><td>[234]</td><td>Light load + evacuation</td><td>NOTE: This option is only available in FC 302.<br>Use this option to activate both light-load detection and evacua-tion.</td></tr>
</table>
</div>

<span id="page-213"></span>

## 5-10 Terminal 18 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function from the available digital input range and the additional options [60] Counter A (up), [61] Counter A (down), [63] Counter B (up), and [64] Counter B (down). Counters are used in smart logic control functions. All functions are described in Table 25, <u>Table 27, Table 29, and Table 31.</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[12]</td><td>Enable start forward</td><td></td></tr>
<tr><td>[13]</td><td>Enable start reverse</td><td></td></tr>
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
<tr><td>[26]</td><td>Precise stop inverse</td><td></td></tr>
<tr><td>[27]</td><td>Precise start, stop</td><td></td></tr>
<tr><td>[28]</td><td>Catch up</td><td></td></tr>
<tr><td>[29]</td><td>Slow down</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
</table>
</div>

![](../../_img/p0213-05.png){width=720px}

<span id="page-214"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[35]</td><td>Ramp bit 1</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[40]</td><td>Latched precise start</td><td></td></tr>
<tr><td>[41]</td><td>Latch prec stop inv</td><td></td></tr>
<tr><td>[44]</td><td>Restart drive</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[58]</td><td>DigiPot hoist</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
<tr><td>[70]</td><td>Mech. brake feedb.</td><td></td></tr>
<tr><td>[71]</td><td>Mech. brake feedb. inv.</td><td></td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td></td></tr>
<tr><td>[73]</td><td>PID reset 1 part</td><td></td></tr>
<tr><td>[74]</td><td>PID enable</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset maint. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td></td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td></td></tr>
<tr><td>[94]</td><td>Light load detection</td><td></td></tr>
<tr><td>[95]</td><td>Evacuation mode</td><td></td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td></td></tr>
<tr><td>[100]</td><td>Safe option reset</td><td></td></tr>
<tr><td>[102]</td><td>Activate CAM cycles</td><td></td></tr>
<tr><td>[103]</td><td>Act. CAM cycles inv.</td><td></td></tr>
<tr><td>[104]</td><td>Active CAM table</td><td></td></tr>
<tr><td>[105]</td><td>Set vir. mas. pos. to actual</td><td></td></tr>
<tr><td>[106]</td><td>Set master home</td><td></td></tr>
<tr><td>[107]</td><td>Target inverse</td><td></td></tr>
<tr><td>[108]</td><td>Enable mast. offset</td><td></td></tr>
<tr><td>[109]</td><td>Enable vir. master</td><td></td></tr>
</table>
</div>

<span id="page-215"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[110]</td><td>Start homing</td><td></td></tr>
<tr><td>[111]</td><td>Activate touch</td><td></td></tr>
<tr><td>[112]</td><td>Relative position</td><td></td></tr>
<tr><td>[113]</td><td>Enable reference</td><td></td></tr>
<tr><td>[114]</td><td>Sync. to pos. mode</td><td></td></tr>
<tr><td>[115]</td><td>Home sensor</td><td></td></tr>
<tr><td>[116]</td><td>Home sensor inv.</td><td></td></tr>
<tr><td>[117]</td><td>Touch sensor</td><td></td></tr>
<tr><td>[118]</td><td>Touch sensor inv.</td><td></td></tr>
<tr><td>[119]</td><td>Speed mode</td><td></td></tr>
<tr><td>[122]</td><td>Position vir. master</td><td></td></tr>
<tr><td>[123]</td><td>Master marker</td><td></td></tr>
<tr><td>[124]</td><td>Master marker inv.</td><td></td></tr>
<tr><td>[125]</td><td>Follower marker</td><td></td></tr>
<tr><td>[126]</td><td>Follow. marker inv.</td><td></td></tr>
<tr><td>[127]</td><td>Dir. home sensor</td><td></td></tr>
<tr><td>[128]</td><td>Dir. home sen. inv.</td><td></td></tr>
<tr><td>[129]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[130]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
<tr><td>[231]</td><td>Power limit mot.</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[233]</td><td>Power limit both</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[234]</td><td>Light load + evacuation</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>

## 5-11 Terminal 19 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-216"></span>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-12 Terminal 27 Digital Input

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
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched start</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[12]</td><td>Enable start forward</td><td></td></tr>
<tr><td>[13]</td><td>Enable start reverse</td><td></td></tr>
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
<tr><td>[28]</td><td>Catch up</td><td></td></tr>
<tr><td>[29]</td><td>Slow down</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
<tr><td>[35]</td><td>Ramp bit 1</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[44]</td><td>Restart drive</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td></td></tr>
</table>
</div>

<span id="page-217"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[58]</td><td>DigiPot hoist</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
<tr><td>[70]</td><td>Mech. brake feedb.</td><td></td></tr>
<tr><td>[71]</td><td>Mech. brake feedb. inv.</td><td></td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td></td></tr>
<tr><td>[73]</td><td>PID reset I part</td><td></td></tr>
<tr><td>[74]</td><td>PID enable</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset maint. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td></td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td></td></tr>
<tr><td>[94]</td><td>Light load detection</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[95]</td><td>Evacuation mode</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td></td></tr>
<tr><td>[100]</td><td>Safe option reset</td><td></td></tr>
<tr><td>[102]</td><td>Activate CAM cycles</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[103]</td><td>Act. CAM cycles inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[104]</td><td>Activate CAM table</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[105]</td><td>Set vir. mas. pos. to actual</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
</table>
</div>

<span id="page-218"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[106]</td><td>Set master home</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[107]</td><td>Target inverse</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.2X or newer.</td></tr>
<tr><td>[108]</td><td>Enable master offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[109]</td><td>Start virtual master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[110]</td><td>Start homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[111]</td><td>Activate touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[112]</td><td>Relative position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[113]</td><td>Enable reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[114]</td><td>Sync. to pos. mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[115]</td><td>Home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[116]</td><td>Home sensor inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[117]</td><td>Touch sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[118]</td><td>Touch sensor inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
</table>
</div>

<span id="page-219"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[119]</td><td>Speed mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[122]</td><td>Position vir. master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[123]</td><td>Master marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[124]</td><td>Master marker inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[125]</td><td>Follower marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[126]</td><td>Follower mar. inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[127]</td><td>Dir. home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[128]</td><td>Dir. home sen. inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[129]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[130]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
<tr><td>[231]</td><td>Power limit mot</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>

<span id="page-220"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[233] Power limit both</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[234] Light load + evacuation</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>5-13 Terminal 29 Digital Input</td><td></td></tr>
<tr><td><strong>Default value:</strong> Size related</td><td><strong>Parameter type:</strong> Option</td></tr>
<tr><td><strong>Setup:</strong> All setups</td><td><strong>Conversion index:</strong> –</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong> True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched start</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[12]</td><td>Enable start forward</td><td></td></tr>
<tr><td>[13]</td><td>Enable start reverse</td><td></td></tr>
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
<tr><td>[28]</td><td>Catch up</td><td></td></tr>
<tr><td>[29]</td><td>Slow down</td><td></td></tr>
</table>
</div>

![](../../_img/p0220-02.png){width=701px}

<span id="page-221"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[30]</td><td>Counter input</td><td></td></tr>
<tr><td>[31]</td><td>Pulse edge triggered</td><td></td></tr>
<tr><td>[32]</td><td>Pulse time based</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
<tr><td>[35]</td><td>Ramp bit 1</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[44]</td><td>Restart drive</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[58]</td><td>DigiPot hoist</td><td></td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td></td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[64]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
<tr><td>[70]</td><td>Mech. brake feedb.</td><td></td></tr>
<tr><td>[71]</td><td>Mech. brake feedb. inv.</td><td></td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td></td></tr>
<tr><td>[73]</td><td>PID reset I part</td><td></td></tr>
<tr><td>[74]</td><td>PID enable</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset maint. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td></td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td></td></tr>
<tr><td>[94]</td><td>Light load detection</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[95]</td><td>Evacuation mode</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td></td></tr>
<tr><td>[100]</td><td>Safe option reset</td><td></td></tr>
</table>
</div>

<span id="page-222"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[102]</td><td>Activate CAM cycles</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[103]</td><td>Act. CAM cycles inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[104]</td><td>Activate CAM table</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[105]</td><td>Set vir. mas. pos. to actual</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[106]</td><td>Set master home</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[107]</td><td>Target inverse</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.2X or newer.</td></tr>
<tr><td>[108]</td><td>Enable master offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[109]</td><td>Start virtual master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[110]</td><td>Start homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[111]</td><td>Activate touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[112]</td><td>Relative position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[113]</td><td>Enable reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[114]</td><td>Sync. to pos. mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
</table>
</div>

<span id="page-223"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[115]</td><td>Home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[116]</td><td>Home sensor inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[117]</td><td>Touch sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[118]</td><td>Touch sensor inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[119]</td><td>Speed mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[122]</td><td>Position vir. master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[123]</td><td>Master marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[124]</td><td>Master marker inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[125]</td><td>Follower marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[126]</td><td>Follower mar. inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[127]</td><td>Dir. home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[128]</td><td>Dir. home sen. inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[129]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[130]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
</table>
</div>

![](../../_img/p0223-02.png){width=720px}

<span id="page-224"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
<tr><td>[231]</td><td>Power limit mot</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[233]</td><td>Power limit both</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[234]</td><td>Light load + evacuation</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>

## 5-14 Terminal 32 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-12 Terminal 27 Digital Input.

## 5-15 Terminal 33 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-10 Terminal 18 Digital Input.

## 5-16 Terminal X30/2 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-12 Terminal 12 Digital Input.

## 5-17 Terminal X30/3 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-12 Terminal 27 Digital Input.

<span id="page-225"></span>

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
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Options [4] PTC 1 Alarm to [9] PTC 1 & Relay W/A are only available when the VLT® PTC Thermistor Card MCB 112 is connected.

NOTE: Selecting Auto Reset/Warning enables automatic restart of the drive.

Use this parameter to configure the Safe Torque Off functionality. A warning message makes the drive coast the motor and enables the automatic restart. An alarm message makes the drive coast the motor and requires a manual restart (via a fieldbus, Digital I/O, or by pressing [RESET] on the LCP). When the VLT® PTC Thermistor Card MCB 112 is mounted, configure the PTC options to get the full benefit from the alarm handling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>Safe stop alarm</td><td>Coasts the drive when Safe Torque Off is activated. Manual reset from LCP, digital input, or fieldbus.</td></tr>
<tr><td>[3]</td><td>Safe stop warning</td><td>Coasts the drive when Safe Torque Off is activated (terminal 37 off). When the Safe Torque Off circuit is re-established, the drive continues without manual reset.</td></tr>
<tr><td>[4]</td><td>PTC 1 alarm</td><td>Coasts the drive when Safe Torque Off is activated. Manual reset from LCP, digital input, or fieldbus.</td></tr>
<tr><td>[5]</td><td>PTC 1 warning</td><td>Coasts the drive when Safe Torque Off is activated (terminal 37 off). When the Safe Torque Off circuit is re-established, the drive continues without manual reset, unless a digital input set to [80] PTC Card 1 is still enabled.</td></tr>
<tr><td>[6]</td><td>PTC 1 &amp; Relay A</td><td>This option is used when the VLT® PTC Thermistor Card MCB 112 gates with a stop key through a safety relay to terminal 37. Coasts the drive when Safe Torque Off is activated. Manual reset from LCP, digital input, or fieldbus.</td></tr>
<tr><td>[7]</td><td>PTC 1 &amp; Relay W</td><td>This option is used when the VLT® PTC Thermistor Card MCB 112 gates with a stop key through a safety relay to terminal 37. Coasts the drive when Safe Torque Off is activated (terminal 37 off). When the Safe Torque Off circuit is re-established, the drive continues without manual reset, unless a digital input set to [80] PTC Card 1 is still enabled.</td></tr>
</table>
</div>

![](../../_img/p0225-10.png){width=720px}

<span id="page-226"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[8]</td><td>PTC 1 &amp; Relay A/W</td><td>This option enables using a combination of alarm and warning.</td></tr>
<tr><td>[9]</td><td>PTC 1 &amp; Relay W/A</td><td>This option enables using a combination of warning and alarm.</td></tr>
</table>
</div>

**Table 32: Overview of Functions, Alarms, and Warnings**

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

## 5-20 Terminal X46/1 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

All functions are described in <u>Table 25, Table 27, Table 29, and Table 31.</u>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv</td><td></td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td></td></tr>
<tr><td>[5]</td><td>DC-brake inverse</td><td></td></tr>
<tr><td>[6]</td><td>Stop inverse</td><td></td></tr>
<tr><td>[8]</td><td>Start</td><td></td></tr>
<tr><td>[9]</td><td>Latched</td><td></td></tr>
<tr><td>[10]</td><td>Reversing</td><td></td></tr>
<tr><td>[11]</td><td>Start reversing</td><td></td></tr>
<tr><td>[12]</td><td>Enable start forward</td><td></td></tr>
<tr><td>[13]</td><td>Enable start reverse</td><td></td></tr>
<tr><td>[14]</td><td>Jog</td><td></td></tr>
</table>
</div>

<span id="page-227"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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
<tr><td>[28]</td><td>Catch up</td><td></td></tr>
<tr><td>[29]</td><td>Slow down</td><td></td></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td></td></tr>
<tr><td>[35]</td><td>Ramp bit 1</td><td></td></tr>
<tr><td>[37]</td><td>Emergency mode</td><td></td></tr>
<tr><td>[44]</td><td>Restart drive</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[58]</td><td>DigiPot hoist</td><td></td></tr>
<tr><td>[62]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[65]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[68]</td><td>Timed actions disabled</td><td></td></tr>
<tr><td>[70]</td><td>Mech. brake feedb.</td><td></td></tr>
<tr><td>[71]</td><td>Mech. brake feedb. inv.</td><td></td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td></td></tr>
<tr><td>[73]</td><td>PID reset 1 part</td><td></td></tr>
<tr><td>[74]</td><td>PID enable</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset maint. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td></td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td></td></tr>
<tr><td>[94]</td><td>Light load detection</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>

NOTE: This option is only available in FC 302.

<span id="page-228"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[95]</td><td>Evacuation mode</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td></td></tr>
<tr><td>[100]</td><td>Safe option reset</td><td></td></tr>
<tr><td>[102]</td><td>Activate CAM cycles</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[103]</td><td>Act. CAM cycles inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[104]</td><td>Activate CAM table</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[105]</td><td>Set. vir. mas. pos. to actual</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[106]</td><td>Set master home</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[107]</td><td>Target inverse</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.2X or newer.</td></tr>
<tr><td>[108]</td><td>Enable master offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[109]</td><td>Start virtual master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[110]</td><td>Start homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[111]</td><td>Activate touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[112]</td><td>Relative position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
</table>
</div>

![](../../_img/p0228-02.png){width=701px}

<span id="page-229"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[113]</td><td>Enabled reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[114]</td><td>Sync. to pos. mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[115]</td><td>Home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[116]</td><td>Home sensor inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[117]</td><td>Touch sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[118]</td><td>Touch sensor inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[119]</td><td>Speed mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[122]</td><td>Position vir. master</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[123]</td><td>Master marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[124]</td><td>Master marker inv</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[125]</td><td>Follower marker</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[126]</td><td>Follow. marker inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[127]</td><td>Dir. home sensor</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
</table>
</div>

<span id="page-230"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[128]</td><td>Dir. home sen. inv.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[129]</td><td>Constant OFF actions</td><td></td></tr>
<tr><td>[130]</td><td>Constant ON actions</td><td></td></tr>
<tr><td>[190]</td><td>Emcy mode ref bit 0</td><td></td></tr>
<tr><td>[191]</td><td>Emcy mode ref bit 1</td><td></td></tr>
<tr><td>[192]</td><td>Emcy mode ref bit 2</td><td></td></tr>
<tr><td>[195]</td><td>Test emcy mode</td><td></td></tr>
<tr><td>[196]</td><td>Reset emcy mode</td><td></td></tr>
<tr><td>[231]</td><td>Power limit mot.</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[233]</td><td>Power limit both</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[234]</td><td>Light load + evacuation</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>

## 5-21 Terminal X46/3 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-22 Terminal X46/5 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-23 Terminal X46/7 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

<span id="page-231"></span>

## 5-24 Terminal X46/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-25 Terminal X46/11 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-26 Terminal X46/13 Digital Input

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The options for this parameter are the same as those listed for parameter 5-20 Terminal X46/1 Digital Input.

## 5-29 Sensor Input Bounce Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 5000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48-98 or newer.

Bounce filter for Home, Touch, and Marker sensor signals to avoid capturing false signals during bouncing. The sensor signal must be low for the filter time duration before a new instance is captured.
