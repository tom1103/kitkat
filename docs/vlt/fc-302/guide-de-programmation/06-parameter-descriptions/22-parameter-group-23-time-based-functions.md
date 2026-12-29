# 6.22 Parameter Group 23- Time-based Functions

## 6.22.1 23-0* Timed Actions

NOTE: This parameter group is only available in FC 302.

<span id="page-600"></span>

Use timed actions for actions performed on a daily or weekly basis, for example different references for working hours/non-working hours. Up to 10 timed actions can be programmed in the drive. Select the timed action number from the list when entering parameter group 23-** Time-based Functions from the LCP. Parameter 23-00 ON Time and parameter 23-04 Occurrence then refer to the selected timed action number. Each timed action is divided into an ON time and an OFF time, in which 2 different actions may be performed.

Display lines 2 and 3 in the LCP show the status for timed actions mode (parameter 0-23 Display Line 2 Large and parameter 0-24 Display Line 3 Large, setting [1643] Timed Actions Status).

NOTE: A change in mode via the digital inputs can only take place if parameter 23-08 Timed Actions Mode  is set to [0] Times Actions Auto. If commands are applied simultaneously to the digital inputs for constant OFF and constant ON, the timed actions mode changes to timed actions auto and the 2 commands are disregarded. If parameter 0-70 Date and Time is not set or the drive is set to hand-on mode or OFF mode (for example via the LCP), the timed actions mode is changed to [0] Disabled. The timed actions have a higher priority than the same actions/commands activated by the digital inputs or the smart logic controller.

The actions programmed in timed actions are merged with corresponding actions from digital inputs, control word via bus, and smart logic controller, according to merge rules set up in parameter group 8-5* Digital/Bus.

NOTE: Program the clock (parameter group 0-7* Clock Settings) correctly for timed actions to function.

- NOTE: The PC-based configuration tool VLT® Motion Control Tool MCT 10 comprises a special guide for easy programming of timed actions.

### 23-00 ON Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDayWoDate</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the ON time for the desired action.

NOTE: The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down.

### 23-01 ON Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: For options [32] Set digital out A low–[43] Set digital out F high, see also parameter group 5-3* Digital Outputs and parameter group 5-4* Relays.

Select the action during ON time. See parameter 13-52 SL Controller Action for descriptions of the options.

<span id="page-601"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td></td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td></td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td></td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td></td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td></td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td></td></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td></td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td></td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td></td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td></td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td></td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td></td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td></td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td></td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td></td></tr>
<tr><td>[20]</td><td>Select ramp 3</td><td></td></tr>
<tr><td>[21]</td><td>Select ramp 4</td><td></td></tr>
<tr><td>[22]</td><td>Run</td><td></td></tr>
<tr><td>[23]</td><td>Run reverse</td><td></td></tr>
<tr><td>[24]</td><td>Stop</td><td></td></tr>
<tr><td>[25]</td><td>Qstop</td><td></td></tr>
<tr><td>[26]</td><td>Dcstop</td><td></td></tr>
<tr><td>[27]</td><td>Coast</td><td></td></tr>
<tr><td>[28]</td><td>Freeze output</td><td></td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td></td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td></td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td></td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td></td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td></td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td></td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td></td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td></td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td></td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td></td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td></td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td></td></tr>
</table>
</div>

<span id="page-602"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td></td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td></td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td></td></tr>
<tr><td>[60]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[61]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td></td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td></td></tr>
<tr><td>[71]</td><td>Start timer 4</td><td></td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td></td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td></td></tr>
<tr><td>[74]</td><td>Start timer 7</td><td></td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td></td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[120]</td><td>Start homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[121]</td><td>Stop homing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[122]</td><td>Enable reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[123]</td><td>Disable reference</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[124]</td><td>Relative position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[125]</td><td>Absolute position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[126]</td><td>Activate touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
</table>
</div>

![](../_img/p0602-02.png){width=701px}

<span id="page-603"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[127]</td><td>Deactivte touch</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[128]</td><td>Target inverse</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[129]</td><td>Target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[130]</td><td>Act. speed mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[131]</td><td>Deact. speed mode</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
</table>
</div>

### 23-02 OFF Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDayWoDate</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the OFF time for the desired action.

NOTE: The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down.

### 23-03 OFF Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] No action</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action during OFF time. See parameter 13-52 SL Controller Action for descriptions of the options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>No action</td><td></td></tr>
<tr><td>[2]</td><td>Select set-up 1</td><td></td></tr>
<tr><td>[3]</td><td>Select set-up 2</td><td></td></tr>
<tr><td>[4]</td><td>Select set-up 3</td><td></td></tr>
<tr><td>[5]</td><td>Select set-up 4</td><td></td></tr>
<tr><td>[10]</td><td>Select preset ref 0</td><td></td></tr>
</table>
</div>

<span id="page-604"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[11]</td><td>Select preset ref 1</td><td></td></tr>
<tr><td>[12]</td><td>Select preset ref 2</td><td></td></tr>
<tr><td>[13]</td><td>Select preset ref 3</td><td></td></tr>
<tr><td>[14]</td><td>Select preset ref 4</td><td></td></tr>
<tr><td>[15]</td><td>Select preset ref 5</td><td></td></tr>
<tr><td>[16]</td><td>Select preset ref 6</td><td></td></tr>
<tr><td>[17]</td><td>Select preset ref 7</td><td></td></tr>
<tr><td>[18]</td><td>Select ramp 1</td><td></td></tr>
<tr><td>[19]</td><td>Select ramp 2</td><td></td></tr>
<tr><td>[20]</td><td>Select ramp 3</td><td></td></tr>
<tr><td>[21]</td><td>Select ramp 4</td><td></td></tr>
<tr><td>[22]</td><td>Run</td><td></td></tr>
<tr><td>[23]</td><td>Run reverse</td><td></td></tr>
<tr><td>[24]</td><td>Stop</td><td></td></tr>
<tr><td>[25]</td><td>Qstop</td><td></td></tr>
<tr><td>[26]</td><td>Dcstop</td><td></td></tr>
<tr><td>[27]</td><td>Coast</td><td></td></tr>
<tr><td>[28]</td><td>Freeze output</td><td></td></tr>
<tr><td>[29]</td><td>Start timer 0</td><td></td></tr>
<tr><td>[30]</td><td>Start timer 1</td><td></td></tr>
<tr><td>[31]</td><td>Start timer 2</td><td></td></tr>
<tr><td>[32]</td><td>Set digital out A low</td><td></td></tr>
<tr><td>[33]</td><td>Set digital out B low</td><td></td></tr>
<tr><td>[34]</td><td>Set digital out C low</td><td></td></tr>
<tr><td>[35]</td><td>Set digital out D low</td><td></td></tr>
<tr><td>[36]</td><td>Set digital out E low</td><td></td></tr>
<tr><td>[37]</td><td>Set digital out F low</td><td></td></tr>
<tr><td>[38]</td><td>Set digital out A high</td><td></td></tr>
<tr><td>[39]</td><td>Set digital out B high</td><td></td></tr>
<tr><td>[40]</td><td>Set digital out C high</td><td></td></tr>
<tr><td>[41]</td><td>Set digital out D high</td><td></td></tr>
<tr><td>[42]</td><td>Set digital out E high</td><td></td></tr>
<tr><td>[43]</td><td>Set digital out F high</td><td></td></tr>
<tr><td>[60]</td><td>Reset counter A</td><td></td></tr>
<tr><td>[61]</td><td>Reset counter B</td><td></td></tr>
<tr><td>[62]</td><td>Counter A (up)</td><td></td></tr>
<tr><td>[63]</td><td>Counter A (down)</td><td></td></tr>
</table>
</div>

<span id="page-605"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[64]</td><td>Counter B (up)</td><td></td></tr>
<tr><td>[65]</td><td>Counter B (down)</td><td></td></tr>
<tr><td>[70]</td><td>Start timer 3</td><td></td></tr>
<tr><td>[71]</td><td>Start timer 4</td><td></td></tr>
<tr><td>[72]</td><td>Start timer 5</td><td></td></tr>
<tr><td>[73]</td><td>Start timer 6</td><td></td></tr>
<tr><td>[74]</td><td>Start timer 7</td><td></td></tr>
<tr><td>[75]</td><td>Start timer 8</td><td></td></tr>
<tr><td>[76]</td><td>Start timer 9</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[120]</td><td>Start homing</td><td></td></tr>
<tr><td>[121]</td><td>Stop homing</td><td></td></tr>
<tr><td>[122]</td><td>Enable reference</td><td></td></tr>
<tr><td>[123]</td><td>Disable reference</td><td></td></tr>
<tr><td>[124]</td><td>Relative position</td><td></td></tr>
<tr><td>[125]</td><td>Absolute position</td><td></td></tr>
<tr><td>[126]</td><td>Activate touch</td><td></td></tr>
<tr><td>[127]</td><td>Deactivate touch</td><td></td></tr>
<tr><td>[128]</td><td>Target inverse</td><td></td></tr>
<tr><td>[129]</td><td>Target</td><td></td></tr>
<tr><td>[130]</td><td>Act. speed mode</td><td></td></tr>
<tr><td>[131]</td><td>Deact. speed mode</td><td></td></tr>
</table>
</div>

### 23-04 Occurrence

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] All days</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select which days the timed action applies to. Specify working/non-working days in:

- Parameter 0-81 Working Days.

- Parameter 0-82 Additional Working Days.

- Parameter 0-83 Additional Non-Working Days _._

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>All days</td><td></td></tr>
<tr><td>[1]</td><td>Working days</td><td></td></tr>
<tr><td>[2]</td><td>Non-working days</td><td></td></tr>
<tr><td>[3]</td><td>Monday</td><td></td></tr>
</table>
</div>

![](../_img/p0605-09.png){width=720px}

<span id="page-606"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Tuesday</td><td></td></tr>
<tr><td>[5]</td><td>Wednesday</td><td></td></tr>
<tr><td>[6]</td><td>Thursday</td><td></td></tr>
<tr><td>[7]</td><td>Friday</td><td></td></tr>
<tr><td>[8]</td><td>Saturday</td><td></td></tr>
<tr><td>[9]</td><td>Sunday</td><td></td></tr>
<tr><td>[10]</td><td>Day 1 of month</td><td></td></tr>
<tr><td>[11]</td><td>Day 2 of month</td><td></td></tr>
<tr><td>[12]</td><td>Day 3 of month</td><td></td></tr>
<tr><td>[13]</td><td>Day 4 of month</td><td></td></tr>
<tr><td>[14]</td><td>Day 5 of month</td><td></td></tr>
<tr><td>[15]</td><td>Day 6 of month</td><td></td></tr>
<tr><td>[16]</td><td>Day 7 of month</td><td></td></tr>
<tr><td>[17]</td><td>Day 8 of month</td><td></td></tr>
<tr><td>[18]</td><td>Day 9 of month</td><td></td></tr>
<tr><td>[19]</td><td>Day 10 of month</td><td></td></tr>
<tr><td>[20]</td><td>Day 11 of month</td><td></td></tr>
<tr><td>[21]</td><td>Day 12 of month</td><td></td></tr>
<tr><td>[22]</td><td>Day 13 of month</td><td></td></tr>
<tr><td>[23]</td><td>Day 14 of month</td><td></td></tr>
<tr><td>[24]</td><td>Day 15 of month</td><td></td></tr>
<tr><td>[25]</td><td>Day 16 of month</td><td></td></tr>
<tr><td>[26]</td><td>Day 17 of month</td><td></td></tr>
<tr><td>[27]</td><td>Day 18 of month</td><td></td></tr>
<tr><td>[28]</td><td>Day 19 of month</td><td></td></tr>
<tr><td>[29]</td><td>Day 20 of month</td><td></td></tr>
<tr><td>[30]</td><td>Day 21 of month</td><td></td></tr>
<tr><td>[31]</td><td>Day 22 of month</td><td></td></tr>
<tr><td>[32]</td><td>Day 23 of month</td><td></td></tr>
<tr><td>[33]</td><td>Day 24 of month</td><td></td></tr>
<tr><td>[34]</td><td>Day 25 of month</td><td></td></tr>
<tr><td>[35]</td><td>Day 26 of month</td><td></td></tr>
<tr><td>[36]</td><td>Day 27 of month</td><td></td></tr>
<tr><td>[37]</td><td>Day 28 of month</td><td></td></tr>
<tr><td>[38]</td><td>Day 29 of month</td><td></td></tr>
<tr><td>[39]</td><td>Day 30 of month</td><td></td></tr>
<tr><td>[40]</td><td>Day 31 of month</td><td></td></tr>
</table>
</div>

<span id="page-607"></span>

## 6.22.2 23-0* Timed Actions Settings

### 23-08 Timed Actions Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Timed actions auto</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enable and disable automatic timed actions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Timed actions auto</td><td>Enable timed actions.</td></tr>
<tr><td>[1]</td><td>Timed actions disabled</td><td>Disable timed actions, normal operation according to control commands.</td></tr>
<tr><td>[2]</td><td>Constant on actions</td><td>Disable timed actions. Constant on actions are activated.</td></tr>
<tr><td>[3]</td><td>Constant off actions</td><td>Disable timed actions. Constant off actions are activated.</td></tr>
</table>
</div>

### 23-09 Timed Actions Reactivation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>After an update of:<br>• power cycling<br>• setting date<br>• time<br>• change of summertime<br>• change of Hand Auto mode<br>• change of Constant On and Off<br>• setup change where all activated ON actions are overridden to OFF actions until passing the next time for an ON action. Any OFF actions remain unchanged.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>After an update of time/condition On and OFF actions are immediately set to the actual time programming of ON and OFF actions.</td></tr>
</table>
</div>

<span id="page-608"></span>

![](../_img/p0608-01.png){width=682px}

**Figure 97: Example of Reactivation Test**

## 6.22.3 23-1* Maintenance

Wear and tear calls for periodic inspection and service of elements in the application, for example, motor bearings, feedback sensors, seals, and filters. With preventive maintenance, the service intervals may be programmed into the drive. The drive gives a message when maintenance is required. 20 preventive maintenance events can be programmed into the drive.

Specify the following for each event:

- Maintenance item (for example, motor bearings).

- Maintenance action (for example, replacement).

- Maintenance time base (for example, running hours or a specific date and time).

- Maintenance time interval or the date and time of the next maintenance.

TIP: To disable a preventive maintenance event, set the associated parameter 23-12 Maintenance Base to [0] Disabled.

Preventive maintenance can be programmed from the LCP, but use the PC-based VLT® Motion Control Tool MCT 10 is recommended.

<span id="page-609"></span>

![](../_img/p0609-01.png){width=684px}

The LCP indicates (with a wrench icon and letter M) when it is time for preventive maintenance action and can be programmed to be indicated on a digital output in parameter group 5-3* Digital Outputs. The preventive maintenance status is shown in parameter 16-96 Maintenance Word. A preventive maintenance indication can be reset from a digital input, the FC bus, or manually from the LCP through parameter 23-15 Reset Maintenance Word.

NOTE: The preventive maintenance events are defined in a 20-element array. Hence, each preventive maintenance event must use the same array element in parameter 23-10 Maintenance Item to parameter 23-14 Maintenance Date and Time.

### 23-10 Maintenance Item

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Motor bearings</td><td><strong>Parameter type:</strong></td><td>Option, Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 20 elements shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [◄], [►], [▲], and [▼]. Select the item to be associated with the preventive maintenance event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Motor bearings</td><td></td></tr>
<tr><td>[11]</td><td>Drive cooling fan</td><td></td></tr>
<tr><td>[12]</td><td>System health check</td><td></td></tr>
<tr><td>[13]</td><td>Warranty</td><td></td></tr>
<tr><td>[14]</td><td>Mech brake</td><td></td></tr>
<tr><td>[20]</td><td>Maintenance text 0</td><td></td></tr>
<tr><td>[21]</td><td>Maintenance text 1</td><td></td></tr>
<tr><td>[22]</td><td>Maintenance text 2</td><td></td></tr>
</table>
</div>

<span id="page-610"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[23]</td><td>Maintenance text 3</td><td></td></tr>
<tr><td>[24]</td><td>Maintenance text 4</td><td></td></tr>
<tr><td>[25]</td><td>Maintenance text 5</td><td></td></tr>
<tr><td>[26]</td><td>Service log full</td><td></td></tr>
</table>
</div>

### 23-11 Maintenance Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Lubricate</td><td><strong>Parameter type:</strong></td><td>Option, Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action to be associated with the preventive maintenance event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Lubricate</td><td></td></tr>
<tr><td>[2]</td><td>Clean</td><td></td></tr>
<tr><td>[3]</td><td>Replace</td><td></td></tr>
<tr><td>[4]</td><td>Inspect/check</td><td></td></tr>
<tr><td>[5]</td><td>Overhaul</td><td></td></tr>
<tr><td>[6]</td><td>Renew</td><td></td></tr>
<tr><td>[7]</td><td>Check</td><td></td></tr>
<tr><td>[20]</td><td>Maintenance text 0</td><td></td></tr>
<tr><td>[21]</td><td>Maintenance text 1</td><td></td></tr>
<tr><td>[22]</td><td>Maintenance text 2</td><td></td></tr>
<tr><td>[23]</td><td>Maintenance text 3</td><td></td></tr>
<tr><td>[24]</td><td>Maintenance text 4</td><td></td></tr>
<tr><td>[25]</td><td>Maintenance text 5</td><td></td></tr>
<tr><td>[28]</td><td>Clear logs</td><td></td></tr>
</table>
</div>

### 23-12 Maintenance Base

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the time base to be associated with the preventive maintenance event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disables the preventive maintenance event.</td></tr>
<tr><td>[1]</td><td>Running hours</td><td>The number of hours the motor has run. Running hours are not reset at power-on. Specify the maintenance time interval in parameter 23-13 Maintenance Interval.</td></tr>
</table>
</div>

![](../_img/p0610-09.png){width=701px}

<span id="page-611"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Operating hours</td><td>The number of hours the drive has run. Operating hours are<br>not reset at power-on. Specify the maintenance time interval in parameter 23-13 Maintenance Interval.</td></tr>
<tr><td>[3]</td><td>Date &amp; time</td><td>Uses the internal clock. Specify the date and time of the next maintenance occurrence in parameter 23-14 Maintenance Date and Time.</td></tr>
<tr><td>[4]</td><td>No of counts</td><td></td></tr>
</table>
</div>

### 23-13 Maintenance Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the interval associated with the current preventive maintenance event. This parameter is only used if [1] Running Hours or [2] Operating Hours is selected in parameter 23-12 Maintenance Base. The timer is reset in parameter 23-15 Reset Maintenance Word.

### 23-14 Maintenance Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the date and time for the next maintenance occurrence if the preventive maintenance event is based on date/time. Date format depends on the setting in parameter 0-71 Date Format while the time format depends on the setting in parameter 0-72 Time Format.

NOTE: The drive has no back-up of the clock function. The set date/time is reset to default (2000-01-01 00:00) after a power-down. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down. Set the time at least 1 hour later than actual time.

NOTE: When mounting a VLT® Analog I/O option MCB 109 option card, a battery back-up of the date and time is included.

## 6.22.4 23-1* Maintenance Reset

### 23-15 Reset Maintenance Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion inde:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: When messages are reset, maintenance item, action, and maintenance date/time are not canceled. Parameter 23-12 Maintenance Time Base is set to [0] Disabled.

<span id="page-612"></span>

Set this parameter to [1] Do reset to reset the maintenance word in parameter 16-96 Maintenance Word and reset the message shown in the LCP. This parameter changes back to [0] Do not reset when pressing [ _OK_ ].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td></td></tr>
<tr><td>[1]</td><td>Do reset</td><td></td></tr>
</table>
</div>

### 23-16 Maintenance Text

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

6 individual texts (Maintenance Text 0...Maintenance Text 5) can be written for use in either parameter 23-10 Maintenance Item or parameter 23-11 Maintenance Action. The text is written according to the guidelines in parameter 0-37 Display Text 1.

### 23-18 Reset Mechanical Brake Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>Select this option to disable the reset of the mechanical brake counter.</td></tr>
<tr><td>[1]</td><td>Do reset</td><td>Select this option to enable the reset of the mechanical brake counter. After resetting the mechanical brake counter, the parameter is set to [0] Do not reset, which is the default option.</td></tr>
</table>
</div>
