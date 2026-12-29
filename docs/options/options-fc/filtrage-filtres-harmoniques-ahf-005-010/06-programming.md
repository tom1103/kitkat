# 6 Programming

## 6.1 Parameter Descriptions

### 6.1.1 Overview of Parameter Descriptions

The parameters in this section are limited to the parameters required for operating the VLT® Advanced Harmonic Filter AHF 005/AHF 010. For reference to other parameters, refer to the _Frequency Converter Programming Guide_ .

### 6.1.2 Parameter Group 5-0* Digital I/O mode

**Table 17: 5-00 Digital I/O Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td></td><td></td><td>Digital inputs and programmed digital outputs are pre-programmable for operation ei-ther in PNP or NPN systems.<br><strong>NOTICE</strong><br>Perform a power cycle to activate the parameter once it has been changed.</td></tr>
<tr><td>[0]*</td><td>PNP</td><td>Action on positive directional pulses (↕). PNP systems are pulled down to GND.</td></tr>
<tr><td>[1]</td><td>NPN</td><td>Action on negative directional pulses (↕). NPN systems are pulled up to +24 V, internally in the drive.</td></tr>
</table>
</div>

**Table 18: 5-01 Terminal 27 Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td></td><td></td><td><strong>NOTICE</strong><br>This parameter cannot be changed while the motor is running.</td></tr>
<tr><td>[0]*</td><td>Input</td><td>Defines terminal 27 as a digital input.</td></tr>
<tr><td>[1]</td><td>Output</td><td>Defines terminal 27 as a digital output.</td></tr>
</table>
</div>

**Table 19: 5-02 Terminal 29 Mode**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td></td><td></td><td><strong>NOTICE</strong><br>This parameter is available for FC 302 only.</td></tr>
<tr><td>[0]*</td><td>Input</td><td>Defines terminal 19 as a digital input.</td></tr>
<tr><td>[1]</td><td>Output</td><td>Defines terminal 29 as a digital output.</td></tr>
</table>
</div>

<span id="page-51"></span>

### 6.1.3 Parameter Group 5-1* Digital Inputs

The digital inputs are used for selecting various functions in the drive. Table 20 shows which functions can be assigned to digital inputs. Functions in group 1 have higher priority than the functions in group 2.

Group 1 Reset, coast stop, reset, and coast stop, quick stop, DC brake, stop, and the [ _Off_ ] key. Group 2 Start, latched start, reversing, start reversing, jog, and freeze output.

**Table 20: Digital Input Functions**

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
<tr><td>Precise stop inverse</td><td>[26]</td><td>18, 19</td></tr>
<tr><td>Precise start, stop</td><td>[17]</td><td>18, 19</td></tr>
<tr><td>Catch up</td><td>[28]</td><td>All</td></tr>
<tr><td>Slow down</td><td>[29]</td><td>All</td></tr>
<tr><td>Counter input</td><td>[30]</td><td>29, 33</td></tr>
<tr><td>Pulse input edge triggered</td><td>[31]</td><td>29, 33</td></tr>
</table>
</div>

<span id="page-52"></span>

**Table 20: Digital Input Functions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>Pulse input time based</td><td>[32]</td><td>29, 33</td></tr>
<tr><td>Ramp bit 0</td><td>[34]</td><td>All</td></tr>
<tr><td>Ramp bit 1</td><td>[35]</td><td>All</td></tr>
<tr><td>Latched precise start</td><td>[40]</td><td>18, 19</td></tr>
<tr><td>Latched precise stop inverse</td><td>[41]</td><td>18, 19</td></tr>
<tr><td>External interlock</td><td>[51]</td><td>–</td></tr>
<tr><td>DigiPot increase</td><td>[55]</td><td>All</td></tr>
<tr><td>DigiPot decrease</td><td>[56]</td><td>All</td></tr>
<tr><td>DigiPot clear</td><td>[57]</td><td>All</td></tr>
<tr><td>DigiPot hoist</td><td>[58]</td><td>All</td></tr>
<tr><td>Counter A (up)</td><td>[60]</td><td>29, 33</td></tr>
<tr><td>Counter A (down)</td><td>[61]</td><td>29, 33</td></tr>
<tr><td>Reset Counter A</td><td>[62]</td><td>All</td></tr>
<tr><td>Counter B (up)</td><td>[63]</td><td>29, 33</td></tr>
<tr><td>Counter B (down)</td><td>[64]</td><td>29, 33</td></tr>
<tr><td>Reset Counter B</td><td>[65]</td><td>All</td></tr>
<tr><td>Mech. brake feedb.</td><td>[70]</td><td>All</td></tr>
<tr><td>Mech. brake feedb. inv.</td><td>[71]</td><td>All</td></tr>
<tr><td>PID error inv.</td><td>[72]</td><td>All</td></tr>
<tr><td>PID reset I-part</td><td>[73]</td><td>All</td></tr>
<tr><td>PID enable</td><td>[74]</td><td>All</td></tr>
<tr><td>MCO specific</td><td>[75]</td><td>All</td></tr>
<tr><td>PTC card 1</td><td>[80]</td><td>All</td></tr>
<tr><td>PROFIdrive OFF2</td><td>[91]</td><td>All</td></tr>
<tr><td>PROFIdrive OFF3</td><td>[92]</td><td>All</td></tr>
<tr><td>Light-load detection</td><td>[94]</td><td>All</td></tr>
<tr><td>Evacuation</td><td>[95]</td><td>All</td></tr>
<tr><td>Mains loss</td><td>[96]</td><td>32, 33</td></tr>
<tr><td>Mains loss inverse</td><td>[97]</td><td>32, 33</td></tr>
<tr><td>Start edge triggered</td><td>[98]</td><td>All</td></tr>
<tr><td>Safety option reset</td><td>[100]</td><td>–</td></tr>
<tr><td>Enable master offset</td><td>[108]</td><td>All</td></tr>
<tr><td>Start virtual master</td><td>[109]</td><td>All</td></tr>
<tr><td>Start homing</td><td>[110]</td><td>All</td></tr>
<tr><td>Activate touch</td><td>[111]</td><td>All</td></tr>
<tr><td>Relative position</td><td>[112]</td><td>All</td></tr>
</table>
</div>

<span id="page-53"></span>

**Table 20: Digital Input Functions -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Digital input function</strong></th><th><strong>Select</strong></th><th><strong>Terminal</strong></th></tr>
<tr><td>Enable reference</td><td>[113]</td><td>All</td></tr>
<tr><td>Sync. to Pos. mode</td><td>[114]</td><td>All</td></tr>
<tr><td>Home sensor</td><td>[115]</td><td>18, 32, 33</td></tr>
<tr><td>Home sensor inverse</td><td>[116]</td><td>18, 32, 33</td></tr>
<tr><td>Touch sensor</td><td>[117]</td><td>18, 32, 33</td></tr>
<tr><td>Touch sensor inverse</td><td>[118]</td><td>18, 32, 33</td></tr>
<tr><td>Speed mode</td><td>[119]</td><td>All</td></tr>
<tr><td>Power limit mot.</td><td>[231]</td><td>All</td></tr>
<tr><td>Power limit gen.</td><td>[232]</td><td>All</td></tr>
<tr><td>Power limit both</td><td>[233]</td><td>All</td></tr>
<tr><td>Light load + evacuation</td><td>[234]</td><td>All</td></tr>
</table>
</div>

VLT® AutomationDrive FC 301/FC 302 standard terminals are 18, 19, 27, 29, 32, and 33. VLT® General Purpose I/O MCB 101 terminals are X30/2, X30/3, and X30/4.

Terminal 29 functions as an output for FC 102, 103, 202 and FC 302.

Functions dedicated to only 1 digital input are stated in the associated parameter.

All digital inputs can be programmed to these functions:

**Table 21: 5-10 Digital Inputs - 1**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>No reaction to signals transmitted to the terminal.</td></tr>
<tr><td>[1]</td><td>Reset</td><td>Resets the drive after a trip/alarm. Not all alarms can be reset.</td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td>(Default digital input 27): Coast stop, inverted input (NC). The drive leaves the motor in free mode. Logic 0⇒coast stop.</td></tr>
<tr><td>[3]</td><td>Coast and reset inverse</td><td>Reset and coast stop inverted input (NC). Leaves the motor in free mode and resets the drive. Logic 0⇒coast stop and reset.</td></tr>
<tr><td>[4]</td><td>Quick stop inverse</td><td>Inverted input (NC). Generates a stop in accordance with quick stop ramp time set in pa-rameter 3-81 Quick Stop Ramp Time. When the motor stops, the shaft is in free mode. Logic 0⇒quick stop.</td></tr>
<tr><td>[5]</td><td>DC brake inverse</td><td>Inverted input for DC brake (NC). Stops motor by energizing it with a DC current for a cer-tain time period. See parameter 2-01 DC Brake Current to parameter 2-03 DC Brake Cut In Speed [RPM]. The function is only active when the value in parameter 2-02 DC Braking Time is different from 0. Logic 0⇒DC brake.</td></tr>
</table>
</div>

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[6]</td><td>Stop inverse</td><td>Stop inverted function. Generates a stop function when the selected terminal goes from logical level 1 to logical level 0.<br>The stop is performed according to the selected ramp time:<br>• Parameter 3-42 Ramp 1 Ramp Downtime,<br>• Parameter 3-52 Ramp 2 Ramp Downtime,<br>• Parameter 3-62 Ramp 3 Ramp downtime, and<br>• Parameter 3-72 Ramp 4 Ramp Downtime.<br><strong>NOTICE</strong><br>When the drive is at the torque limit and has received a stop command, it may<br>not stop by itself. To ensure that the drive stops, configure a digital output to<br>[27] Torque limit and stop. Connect this digital output to a digital input that is configured as coast.</td></tr>
<tr><td>[8]</td><td>Start</td><td>(Default digital input 18): Select start for a start/stop command. Logic 1 = start, logic 0 = stop.</td></tr>
<tr><td>[9]</td><td>Latched start</td><td>If a pulse is applied for minimum 2 ms, the motor starts. The motor stops when stop in-verse is activated, or a reset command (via DI) is given.</td></tr>
<tr><td>[10]</td><td>Reversing</td><td>(Default digital input 19). Change the direction of motor shaft rotation. Select logic 1 to reverse. The reversing signal only changes the direction of rotation. It does not activate the start function. Select both directions in parameter 4-10 Motor Speed Direction. The function is not active in process closed loop.</td></tr>
<tr><td>[11]</td><td>Start reversing</td><td>Used for start/stop and for reversing on the same wire. Signals on start are not allowed at the same time.</td></tr>
<tr><td>[12]</td><td>Enable start forward</td><td>Disengages the counterclockwise movement and allows clockwise direction.</td></tr>
<tr><td>[13]</td><td>Enable start reverse</td><td>Disengages the clockwise movement and allows counterclockwise direction.</td></tr>
<tr><td>[14]</td><td>Jog</td><td>(Default digital input 29): Activate jog speed. See parameter 3-11 Jog Speed [Hz].</td></tr>
<tr><td>[15]</td><td>Preset reference on</td><td>Shifts between external reference and preset reference. It is assumed that [1] Exter-nal/preset has been selected in parameter 3-04 Reference Function. Logic 0 = external reference active; logic 1 = 1 of the 8 preset references is active.</td></tr>
<tr><td>[16]</td><td>Preset ref bit 0</td><td>Preset reference bit 0, 1, and 2 enable a choice between 1 of the 8 preset references ac-cording to Table 22.</td></tr>
<tr><td>[17]</td><td>Preset ref bit 1</td><td>Same as [16] Preset ref bit 0.</td></tr>
<tr><td>[18]</td><td>Preset ref bit 2</td><td>Same as [16] Preset ref bit 0.</td></tr>
</table>
</div>

**Table 22: Preset Reference Bit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Preset ref. bit</strong></th><th><strong>2</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Preset ref. 0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Preset ref. 1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>Preset ref. 2</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>Preset ref. 3</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>Preset ref. 4</td><td>1</td><td>0</td><td>0</td></tr>
</table>
</div>

<span id="page-55"></span>

**Table 22: Preset Reference Bit -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Preset ref. bit</strong></th><th><strong>2</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Preset ref. 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>Preset ref. 6</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Preset ref. 7</td><td>1</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 23: 5-10 Digital Inputs - 2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[19]</td><td>Freeze ref</td><td>Freezes the actual reference, which is now the point of enable/condition to be used for [21] Speed up and [22] Speed down. If speed up/speed down is used, the speed change always follows ramp 2 (parameter 3-51 Ramp 2 Ramp Up Time and parameter 3-52 Ramp 2 Ramp Downtime) in the range 0–parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[20]</td><td>Freeze output</td><td>Freezes the actual motor frequency (Hz), which is now the point of enable/condition<br>to be used for [21] Speed up and [22] Speed down. If speed up/speed down is used, the speed change always follows ramp 2 (parameter 3-51 Ramp 2 Ramp Up Time and para-meter 3-52 Ramp 2 Ramp Downtime) in the range 0–parameter 1-23 Motor Frequency.<br><strong>NOTICE</strong><br>When freeze output is active, the drive cannot be stopped via a low [8] Start<br>signal. Stop the drive via a terminal programmed for [2] Coasting inverse or [3]<br>Coast and reset inverse.</td></tr>
<tr><td>[21]</td><td>Speed up</td><td>Select [21] Speed up and [22] Speed down for digital control of the up/down speed (mo-tor potentiometer). Activate this function by selecting either [19] Freeze ref or [20] Freeze output. When speed up/speed down is activated for less than 400 ms, the resulting refer-ence is increased/decreased by 0.1%. If speed up/speed down is activated for more than 400 ms, the resulting reference follows the setting in ramping up/down parameters 3-x1/3-x2.</td></tr>
</table>
</div>

**Table 24: Shut Down/Catch Up**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th></th><th><strong>Shut down</strong></th><th><strong>Catch up</strong></th></tr>
<tr><td>Unchanged speed</td><td>0</td><td>0</td></tr>
<tr><td>Reduced by %-value</td><td>1</td><td>0</td></tr>
<tr><td>Increased by %-value</td><td>0</td><td>1</td></tr>
<tr><td>Reduced by %-value</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 25: 5-10 Digital Inputs - 3**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[22]</td><td>Speed down</td><td>Same as [21] Speed up.</td></tr>
<tr><td>[23]</td><td>Set-up select bit 0</td><td>Select [23] Set-up select bit 0 or select [24] Set-up select bit 1 to select 1 of the 4 set-ups. Set parameter 0-10 Active Set-up to [9] Multi Set-up.</td></tr>
<tr><td>[24]</td><td>Set-up select bit 1</td><td>(Default digital input 32): Same as [23] Set-up select bit 0.</td></tr>
<tr><td>[26]</td><td>Precise stop inv.</td><td>Sends an inverted stop signal when the precise stop function is activated in parameter 1-83 Precise Stop Function. Precise stop inverse function is available for terminals 18 or 19.</td></tr>
</table>
</div>

<span id="page-56"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[27]</td><td>Precise start, stop</td><td>Use when [0] Precise ramp stop is selected in parameter 1-83 Precise Stop Function. Precise start, stop is available for terminals 18 and 19.<br>Precise start ensures that the rotor turning angle from standing still to reference is the same for each start (for same ramp time, same set point). This function is the equivalent to the precise stop where the rotor turning angle from reference to standstill is the same for each stop.<br>When using parameter 1-83 Precise Stop Function option [1] Cnt stop with reset or [2] Cnt stop w/o reset:<br>The drive needs a precise stop signal before reaching the value of parameter 1-84 Precise Stop Counter Value. If this signal is not supplied, the drive does not stop when the value in parameter 1-84 Precise Stop Counter Value is reached.<br>Trigger precise start, stop by a digital input. The function is available for terminals 18 and 19.</td></tr>
<tr><td>[28]</td><td>Catch up</td><td>Increases reference value by percentage (relative) set in parameter 3-12 Catch up/slow Down Value.</td></tr>
<tr><td>[29]</td><td>Slow down</td><td>Reduces reference value by percentage (relative) set in parameter 3-12 Catch up/slow Down Value.</td></tr>
<tr><td>[30]</td><td>Counter input</td><td>Precise stop function in parameter 1-83 Precise Stop Function acts as counter stop or speed compensated counter stop with or without reset. Set the counter value in parame-ter 1-84 Precise Stop Counter Value.</td></tr>
<tr><td>[31]</td><td>Pulse edge triggered</td><td>Counts the number of pulse flanks per sample time. This gives a higher resolution at high frequencies, but is not as precise at lower frequencies. Use this pulse principle for en-coders with low resolution (for example 30 PPR).<br>Pulse e30bb463.10<br>Sample time<br><strong>Figure 28: Pulse Flanks per Sample Time</strong></td></tr>
<tr><td>[32]</td><td>Pulse time-based</td><td>Measures the duration between pulse flanks. This gives a higher resolution at lower fre-quencies, but is not as precise at higher frequencies. This principle has a cutoff frequency, which makes it unsuited for encoders with low resolutions (for example 30 PPR) at low speeds.<br>Speed [RPM] Speed [RPM] e30bb462.12<br>Time [sec] Time [sec]<br>a b<br>a Low encoder resolution b Standard encoder resolution<br>Sample time e30bb464.11<br>Pulse<br>Timer<br>Time counter<br>Read timer: Read timer:<br>Time start<br>20 timer tides 20 timer tides<br><strong>Figure 29: Duration Between Pulse Flanks</strong></td></tr>
</table>
</div>

<span id="page-57"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[34]</td><td>Ramp bit 0</td><td>Enables a selection between 1 of the 4 ramps available, according to Table 26.</td></tr>
<tr><td>[35]</td><td>Ramp bit 1</td><td>Same as [34] Ramp bit 0.</td></tr>
</table>
</div>

**Table 26: Preset Ramp Bit**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Preset ramp bit</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Ramp 1</td><td>0</td><td>0</td></tr>
<tr><td>Ramp 2</td><td>0</td><td>1</td></tr>
<tr><td>Ramp 3</td><td>1</td><td>0</td></tr>
<tr><td>Ramp 4</td><td>1</td><td>1</td></tr>
</table>
</div>

**Table 27: 5-10 Digital Inputs - 4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[40]</td><td>Latched precise start</td><td>A latched precise start only requires a pulse of 3 ms on terminals 18 or 19. When using for parameter 1-83 Precise Stop Function[1] Cnt stop with reset or [2] Cnt stop w/o reset: When the reference is reached, the drive internally enables the precise stop signal. This means that the drive does the precise stop when the counter value of parameter 1-84 Precise Stop Counter Value is reached.</td></tr>
<tr><td>[41]</td><td>Latched precise stop inverse</td><td>Sends a latched stop signal when the precise stop function is activated in parameter 1-83 Precise Stop Function. The latched precise stop inverse function is available for terminals 18 or 19.</td></tr>
<tr><td>[51]</td><td>External interlock</td><td>This function makes it possible to give an external fault to the drive. This fault is treated in the same way as an internally generated alarm.</td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td>Increase signal to the digital potentiometer function described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[56]</td><td>DigiPot Decrease</td><td>Decrease signal to the digital potentiometer function described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[57]</td><td>DigiPot Clear</td><td>Clears the digital potentiometer reference described in parameter group 3-9* Digital Pot. Meter.</td></tr>
<tr><td>[60]</td><td>Counter A</td><td>(Terminal 29 or 33 only). Input for increment counting in the SLC counter.</td></tr>
<tr><td>[61]</td><td>Counter A</td><td>(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.</td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td>Input for reset of counter A.</td></tr>
<tr><td>[63]</td><td>Counter B</td><td>(Terminal 29 or 33 only). Input for increment counting in the SLC counter.</td></tr>
<tr><td>[64]</td><td>Counter B</td><td>(Terminal 29 or 33 only). Input for decrement counting in the SLC counter.</td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td>Input for reset of counter B.</td></tr>
<tr><td>[70]</td><td>Mech. Brake Feedback</td><td>Brake feedback for hoisting applications: Set parameter 1-01 Motor Control Principle to [3] Flux w/ motor feedback; set parameter 1-72 Start Function to [6] Hoist mech brake Ref.</td></tr>
<tr><td>[71]</td><td>Mech. Brake Feedback inv.</td><td>Inverted brake feedback for hoisting applications.</td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td>When enabled, this option inverts the resulting error from the process PID controller. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Ex-tended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
</table>
</div>

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[73]</td><td>PID reset I-part</td><td>When enabled, this option resets the I-part of the process PID controller. Equivalent to parameter 7-40 Process PID I-part Reset. Available only if parameter 1-00 Configuration Mode is set to [6] Surface Winder, [7] Extended PID Speed OL, or [8] Extended PID Speed CL.</td></tr>
<tr><td>[74]</td><td>PID enable</td><td>Enables the extended process PID controller. Equivalent to parameter 7-50 Process PID Extended PID. Available only if parameter 1-00 Configuration Mode is set to [7] Extended PID Speed OL or [8] Extended PID Speed CL.</td></tr>
<tr><td>[80]</td><td>PTC Card 1</td><td>All digital inputs can be set to [80] PTC Card 1. However, only 1 digital input must be set to this option.</td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td>The functionality is the same as the corresponding control word bit of the PROFIBUS/PROFINET option.</td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td>The functionality is the same as the corresponding control word bit of the PROFIBUS/PROFINET option.</td></tr>
<tr><td>[94]</td><td>Light Load Detection</td><td>Light-load detection is a feature for lift application to ensure that the lift runs in the evac-uation direction which requires the least energy (UPS capacity), during an emergency. See parameter 30-25 Light Load Delay [s], parameter 30-26 Delay Before Measurements, parameter 30-27 Light Load Speed [%], parameter 30-28 Evacuation Speed [%], and parameter 30-29 Ramp Time for light-load detection configurations.<br><strong>NOTICE</strong><br>Flying start overrules light load detection.</td></tr>
<tr><td>[95]</td><td>Evacuation</td><td>Evacuation Mode is a feature for lift application to enable drives to operate at reduced DC voltage for evacuation of the people if there is power failure. When the feature is acti-vated, under voltage limits and enable voltage limits is reduced so that the drive can be operated with 230 V single-phase UPS-supply.</td></tr>
<tr><td>[96]</td><td>Mains loss</td><td>Select to improve kinetic backup. When the mains voltage goes back to a level that is close to (but still lower than) the detection level, the output speed increases and kinetic backup remains active. To avoid this situation, send a status signal to the drive. When the signal on the digital input is low (0), the drive forcibly turns off the kinetic backup.<br><strong>NOTICE</strong><br>Only available for pulse inputs at terminals 32/33.</td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td>When the signal on the digital input is high (1), the drive forcibly turns off the kinetic backup. For more details, see the description of [96] Mains loss.<br><strong>NOTICE</strong><br>Only available for pulse inputs at terminals 32/33.</td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td>Edge-triggered start command. Keeps the start command alive. It can be used for a start push key.</td></tr>
<tr><td>[100]</td><td>Safe option reset</td><td>Resets the safety option. Available only when the safety option is mounted.</td></tr>
</table>
</div>

<span id="page-59"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[106]</td><td>Set master home</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.2X or newer.<br>Sets actual master position to the value of parameter 17-88 Master Home Position.</td></tr>
<tr><td>[107]</td><td>Target Inverse</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.3X or newer.<br>Changes the sign of the set target position. For example, if the set target is 1000, the acti-vation of this option changes the value to -1000.</td></tr>
<tr><td>[108]</td><td>Enable Master Offset</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.1X or newer.<br>Activates the master offset selected in parameter 3-26 Master Offset when parameter 17-93 Master Offset Selection has a selection from [1] Absolute to [5] Relative Touch Sen-sor.</td></tr>
<tr><td>[109]</td><td>Enable Vir.Master</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.1X or newer.<br>Enable signal for the virtual master function. Only applicable when option [10] Synchro-nization is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[110]</td><td>Start homing</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer.<br>Starts the homing function selected in parameter 17-80 Homing Function. Must remain high until homing is done, otherwise homing is aborted.</td></tr>
<tr><td>[111]</td><td>Activate touch</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer.<br>Activates the monitoring of the touch sensor input.</td></tr>
<tr><td>[112]</td><td>Relative position</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer.<br>This option selects between absolute and relative positioning. The option is valid for the next positioning command.</td></tr>
</table>
</div>

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[113]</td><td>Enable reference</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer.<br>Positioning mode: The drive activates the selected positioning type and target and starts the motion towards the new target. The motion starts either immediately or when active positioning is completed, depending on settings of parameter 17-90 Absolute Position Mode and parameter 17-91 Relative Position Mode. Synchronization mode: High signal locks the actual follower position to the actual master position. The follower starts and catches up with the master. Low signal stops the synchronization and the follower makes a controlled stop.</td></tr>
<tr><td>[114]</td><td>Sync. to Pos. Mode</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer.<br>Select positioning in synchronization mode.</td></tr>
<tr><td>[115]</td><td>Home sensor</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer.<br>Normally-open contact for defining the home position. The function is defined in para-meter 17-80 Homing Function.</td></tr>
<tr><td>[116]</td><td>Home sensor inv.</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer. Normally-closed contact for defining the home position. The function is defined in para-meter 17-80 Homing Function.</td></tr>
<tr><td>[117]</td><td>Touch sensor</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer.<br>Normally-open contact. Serves as a reference for touch probe positioning.</td></tr>
<tr><td>[118]</td><td>Touch sensor inv.</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.0X or newer. Normally-closed contact. Serves as a reference for touch probe positioning.</td></tr>
<tr><td>[119]</td><td>Speed mode</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.1X or newer.<br>Select the speed mode when [9] Positioning or [10] Synchronization is selected in pa-rameter 1-00 Configuration Mode. Speed reference is set by reference resource 1 or fieldbus REF1 relative to parameter 3-03 Maximum Reference.</td></tr>
</table>
</div>

<span id="page-61"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[122]</td><td>Position vir. Master</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.4X or newer.<br>Activates position-controlled virtual master when [10] Synchronization is selected in pa-rameter 1-00 Configuration Mode. When the option is selected, the following occurs:<br>• Target position is set by Fieldbus Pos Ref or preset target is as defined in parameter 3-20 Preset Target.<br>• Speed is set relative to parameter 3-27 Virtual Master Max Ref by the source selected in parameter 3-15 Reference Resource 1 or fieldbus REF1.<br>• Acceleration and deceleration are set as defined in parameter group 3-6* Ramp 3.</td></tr>
<tr><td>[123]</td><td>Master marker</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.4X or newer.<br>Normally-open contact. Serves as input for master marker signal during marker synchro-nization based on the option selected in parameter 3-33 Sync. Mode &amp; Start Behavior.</td></tr>
<tr><td>[124]</td><td>Master marker inv.</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.4X or newer. Normally-closed contact. Activates master marker signal for marker synchronization based on the option selected in parameter 3-33 Sync. Mode &amp; Start Behavior.</td></tr>
<tr><td>[125]</td><td>Follower marker</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.4X or newer.<br>Normally-open contact. Serves as input for follower marker signal during marker synchronization based on the option selected in parameter 3-33 Sync. Mode &amp; Start Behavior.</td></tr>
<tr><td>[126]</td><td>Follower marker inv.</td><td><strong>NOTICE</strong><br>This option is available only with IMC software version 48.4X or newer. Normally-closed contact. Serves as input for follower marker signal during marker synchronization based on the option selected in parameter 3-33 Sync. Mode &amp; Start Behavior.</td></tr>
<tr><td>[231]</td><td>Power limit mot.</td><td>Serves as input to activate the power limit function in the motor mode. See parameter group 4-8* Power Limit.</td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td>Serves as input to activate the power limit function in the generating mode. See parame-ter group 4-8* Power Limit.</td></tr>
<tr><td>[233]</td><td>Power limit both</td><td>Serves as input to activate the power limit function in both the motor and the generating mode. See parameter group4-8* Power Limit.</td></tr>
<tr><td>[234]</td><td>Light load + evacuation</td><td>Serves as input to activate the power limit function in both the motor and the generating mode. See parameter group4-8* Power Limit.</td></tr>
</table>
</div>

<span id="page-62"></span>

**Table 28: 5-12 Terminal 27 Digital Input**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td colspan="3">Functions are described in parameter group 5-1* Digital Inputs.</td></tr>
<tr><td>[0]</td><td>No operation</td><td></td></tr>
<tr><td>[1]</td><td>Reset</td><td></td></tr>
<tr><td>[2]</td><td>Coast inverse</td><td></td></tr>
<tr><td>[3]</td><td>Coast and reset inv.</td><td></td></tr>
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
<tr><td>[18]</td><td>Preset ref 2</td><td></td></tr>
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
<tr><td>[44]</td><td>Restart drive</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td></td></tr>
<tr><td>[55]</td><td>DigitPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[58]</td><td>DigiPot Hoist</td><td></td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td></td></tr>
</table>
</div>

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td></td></tr>
<tr><td>[70]</td><td>Mech. brake feedb.</td><td></td></tr>
<tr><td>[71]</td><td>Mech. brake feedb. inv.</td><td></td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td></td></tr>
<tr><td>[73]</td><td>PID reset I part</td><td></td></tr>
<tr><td>[74]</td><td>PID enable</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset main. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td></td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td></td></tr>
<tr><td>[94]</td><td>Light load detection</td><td></td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td></td></tr>
<tr><td>[100]</td><td>Safe option reset</td><td></td></tr>
<tr><td>[107]</td><td>Target inverse</td><td></td></tr>
<tr><td>[108]</td><td>Enable master offset</td><td></td></tr>
<tr><td>[109]</td><td>Start virtual master</td><td></td></tr>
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
<tr><td>[231]</td><td>Power limit mot.</td><td></td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td></td></tr>
<tr><td>[233]</td><td>Power limit both</td><td></td></tr>
</table>
</div>

<span id="page-64"></span>

**Table 29: 5-13 Terminal 29 Digital Input**

**Option Function** Select the function from the available digital input range and the additional options [60] Counter A, [61] Counter A, [63] Counter B, and [64] Counter B. Counters are used in smart logic control functions.

|This parameter is not|**NOTICE**<br>available for FC 301.|
|---|---|
|Functions are described in parameter group5-1* Digital Inputs.||
|[0]|No operation|
|[1]|Reset|
|[2]|Coast inverse|
|[3]|Coast and reset inv.|
|[4]|Quick stop inverse|
|[5]|DC-brake inverse|
|[6]|Stop inverse|
|[8]|Start|
|[9]|Latched start|
|[10]|Reversing|
|[11]|Start reversing|
|[12]|Enable start forward|
|[13]|Enable start reverse|
|[14]|Jog|
|[15]|Preset reference on|
|[16]|Preset ref bit 0|
|[17]|Preset ref bit 1|
|[18]|Preset ref bit 2|
|[19]|Freeze reference|
|[20]|Freeze output|
|[21]|Speed up|
|[22]|Speed down|
|[23]|Set-up select bit 0|
|[24]|Set-up select bit 1|
|[28]|Catch up|
|[29]|Slow down|
|[30]|Counter input|
|[31]|Pulse edge triggered|
|[32]|Pulse time based|
|[34]|Ramp bit 0|
|[35]|Ramp bit 1|

<span id="page-65"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[44]</td><td>Restart drive</td><td></td></tr>
<tr><td>[51]</td><td>External interlock</td><td></td></tr>
<tr><td>[55]</td><td>DigiPot increase</td><td></td></tr>
<tr><td>[56]</td><td>DigiPot decrease</td><td></td></tr>
<tr><td>[57]</td><td>DigiPot clear</td><td></td></tr>
<tr><td>[58]</td><td>DigiPot hoist</td><td></td></tr>
<tr><td>[60]</td><td>Counter A (up)</td><td></td></tr>
<tr><td>[61]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[62]</td><td>Reset Counter A</td><td></td></tr>
<tr><td>[63]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[65]</td><td>Reset Counter B</td><td></td></tr>
<tr><td>[70]</td><td>Merch. brake feedb.</td><td></td></tr>
<tr><td>[71]</td><td>Mech. brake feedb. inv.</td><td></td></tr>
<tr><td>[72]</td><td>PID error inverse</td><td></td></tr>
<tr><td>[73]</td><td>PID reset I-part</td><td></td></tr>
<tr><td>[74]</td><td>PID enable</td><td></td></tr>
<tr><td>[75]</td><td>MCO specific</td><td></td></tr>
<tr><td>[78]</td><td>Reset main. word</td><td></td></tr>
<tr><td>[80]</td><td>PTC card 1</td><td></td></tr>
<tr><td>[91]</td><td>PROFIdrive OFF2</td><td></td></tr>
<tr><td>[92]</td><td>PROFIdrive OFF3</td><td></td></tr>
<tr><td>[94]</td><td>Light load detection</td><td></td></tr>
<tr><td>[96]</td><td>Mains loss</td><td></td></tr>
<tr><td>[97]</td><td>Mains loss inverse</td><td></td></tr>
<tr><td>[98]</td><td>Start edge triggered</td><td></td></tr>
<tr><td>[100]</td><td>Safe option reset</td><td></td></tr>
<tr><td>[107]</td><td>Target inverse</td><td></td></tr>
<tr><td>[108]</td><td>Enable master offset</td><td></td></tr>
<tr><td>[109]</td><td>Start virtual master</td><td></td></tr>
<tr><td>[110]</td><td>Start homing</td><td></td></tr>
<tr><td>[111]</td><td>Activate touch</td><td></td></tr>
<tr><td>[112]</td><td>Relative position</td><td></td></tr>
<tr><td>[113]</td><td>Enable reference</td><td></td></tr>
<tr><td>[114]</td><td>Sync. to Pos. mode</td><td></td></tr>
<tr><td>[115]</td><td>Home sensor</td><td></td></tr>
</table>
</div>

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option</strong></th><th><strong>Function</strong></th></tr>
<tr><td>[116]</td><td>Home sensor inv.</td><td></td></tr>
<tr><td>[117]</td><td>Touch sensor</td><td></td></tr>
<tr><td>[118]</td><td>Touch sensor inv.</td><td></td></tr>
<tr><td>[119]</td><td>Speed mode</td><td></td></tr>
<tr><td>[231]</td><td>Power limit mot.</td><td></td></tr>
<tr><td>[232]</td><td>Power limit gen.</td><td></td></tr>
<tr><td>[233]</td><td>Power limit both</td><td></td></tr>
</table>
</div>

### 6.1.4 Parameter Group 5-3* Digital Outputs

##### 5-30 Terminal 27 Digital Output

This manual only shows the option relevant for the VLT® Advanced Harmonic Filter  AHF 005/AHF 010. Refer to the _Frequency Converter Programming Guide_ for the complete list of options in this parameter.

**Table 30: 5-30 Terminal 27 Digital Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Option:</strong></th><th><strong>Function:</strong></th></tr>
<tr><td>[188]</td><td>AHF Capacitor Connect</td><td>This function is not suitable when multiple frequency converters are connected to a sin-gle filter.<br>The capacitors are turned on at 20% (hysteresis of 50% gives an interval of 10–30%). The capacitors are disconnected below 10%. The of delay is 10 s and restarts if the nominal power goes above 10% during the delay.<br>Parameter 5-80 AHF Cap Reconnect Delay is used to guarantee a minimum off-time for the capacitors.</td></tr>
</table>
</div>

##### 5-40 Function Relay

This manual only shows the option relevant for the VLT® Advanced Harmonic Filter  AHF 005/AHF 010. Refer to the frequency converter programming guide for the complete list of options in this parameter.

**Table 31: 5-40 Function Relay**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option:</strong></th><th></th><th><strong>Function:</strong></th></tr>
<tr><td>[188]</td><td>AHF Capacitor Connect</td><td>This function is not suitable when multiple frequency converters are connected to a sin-gle filter.<br>The capacitors are turned on at 20% (hysteresis of 50% gives an interval of 10–30%). The capacitors are disconnected below 10%. The off delay is 10 s and restarts if the nominal power goes above 10% during the delay.<br>Parameter 5-80 AHF Cap Reconnect Delay is used to guarantee a minimum off-time for the capacitors.</td></tr>
</table>
</div>

##### 5-80 AHF Cap Reconnect Delay

**Table 32: 5-80 AHF Cap Reconnect Delay**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Range:</strong></th><th></th><th><strong>Function:</strong></th></tr>
<tr><td>25 s*</td><td>[1–120 s]</td><td>Guarantees a minimum off-time for the capacitors. The timer starts once the AHF capac-itor disconnects and has to expire before the output is allowed to be on again. It only turns on again if the frequency converter power is 20–30%.</td></tr>
</table>
</div>

<span id="page-67"></span>

### 6.1.5 DC-link Compensation Disabling

**NOTICE**

To prevent resonances in the DC link, disable the dynamic DC-link compensation by setting parameter 14-51 DC-link Compensation to [0] Off.

The FC series drives include a feature which ensures that the output voltage is independent of any voltage fluctuation in the DC link, for example, caused by fast fluctuation in the mains supply voltage. Sometimes, this dynamic compensation can produce resonances in the DC link and should then be disabled. Typical cases are where the VLT® Advanced Harmonic Filter AHF 005/AHF 010 is used on supply grids with high short-circuit ratio. Fluctuations can often be recognized by increased acoustic noise and, in extreme cases, by unintended tripping.

##### Parameter 14-51 DC-Link Compensation

**Table 33: 14-51 DC-Link Compensation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option:</strong></th><th></th><th><strong>Function:</strong></th></tr>
<tr><td></td><td></td><td>The rectified AC-DC voltage in the frequency converter's DC link is associated with volt-age ripples.<br>These ripples can increase in magnitude with increased load.<br>These ripples are undesirable because they can generate current and torque ripples. A compensation method is used to reduce these voltage ripples in the DC link. In general, DC-link compensation is recommended for most applications, but pay attention when operating in field weakening as it can generate speed oscillations at the motor shaft. In field weakening, turn off DC-link compensation.</td></tr>
<tr><td>[0]</td><td>Off</td><td>Disables DC-link compensation.</td></tr>
<tr><td>[1]</td><td>On</td><td>Enables DC-link compensation.</td></tr>
</table>
</div>

<span id="page-68"></span>
