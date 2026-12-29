# 5.22 Parameter Group 23- Time-based Functions

## 5.22.1 23-0* Timed Actions

Use timed actions for actions performed on a daily or weekly basis, for example different references for working hours/non-working hours. Up to 10 timed actions can be programmed in the drive. Select the timed action number from the list when entering parameter group 23-** Time-based Functions on the LCP. Parameter 23-00 ON Time and parameter 23-04 Occurrence then refer to the selected timed action number. Each timed action is divided into an ON time and an OFF time, in which 2 different actions may be performed.

Display lines 2 and 3 in the LCP show the status for timed actions mode (parameter 0-23 Display Line 2 Large and parameter 0-24 Display Line 3 Large, setting [1643] Timed Actions Status).

<span id="page-486"></span>

**NOTE:** A change in mode via the digital inputs can only take place if parameter 23-08 Timed Actions Mode is set to [0] Times Actions Auto. If commands are applied simultaneously to the digital inputs for constant OFF and constant ON, the timed actions mode changes to timed actions auto and the 2 commands are disregarded. If parameter 0-70 Date and Time is not set or the drive is set to hand-on mode or OFF mode (for example via the LCP), the timed actions mode is changed to [0] Disabled. The timed actions have a higher priority than the same actions/commands activated by the digital inputs or the smart logic controller.

The actions programmed in timed actions are merged with corresponding actions from digital inputs, control word via bus, and smart logic controller, according to merge rules set up in parameter group 8-5* Digital/Bus.

**NOTE:** Program the clock (parameter group 0-7* Clock Settings) correctly for timed actions to function.

**NOTE:** When mounting VLT® Analog I/O Option MCB 109, a battery backup of the date and time is included.

**NOTE:** The PC-based configuration tool VLT® Motion Control Tool MCT 10 comprises a special guide for easy programming of timed actions.

### 23-00 ON Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDayWoDate</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the ON time for the desired action.

**NOTE:** The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down.

### 23-01 ON Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** For options [32] Set digital out A low – [43] Set digital out F high, see also parameter group 5-3* Digital Outputs and parameter group 5-4* Relays.

Select the action during ON time. See parameter 13-52 SL Controller Action for descriptions of the options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>No action</td><td></td></tr>
</table>
</div>

![](../_img/p0486-15.png){width=702px}

<span id="page-487"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[22]</td><td>Run</td><td></td></tr>
<tr><td>[23]</td><td>Run reverse</td><td></td></tr>
<tr><td>[24]</td><td>Stop</td><td></td></tr>
<tr><td>[26]</td><td>Dc brake</td><td></td></tr>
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
</table>
</div>

![](../_img/p0487-02.png){width=702px}

<span id="page-488"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[80]</td><td>Sleep mode</td><td></td></tr>
<tr><td>[81]</td><td>Derag</td><td></td></tr>
<tr><td>[82]</td><td>Reset derag counter</td><td></td></tr>
<tr><td>[90]</td><td>Set ECB bypass mode</td><td></td></tr>
<tr><td>[91]</td><td>Set ECB drive mode</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[101]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[102]</td><td>Reset flow actual volume counter</td><td></td></tr>
</table>
</div>

![](../_img/p0488-02.png){width=362px}

### 23-02 OFF Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDayWoDate</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the OFF time for the desired action.

**NOTE:** The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down.

### 23-03 OFF Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] No action</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the action during OFF time. See parameter 13-52 SL Controller Action for descriptions of the options.

<span id="page-489"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>No action</td><td></td></tr>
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
<tr><td>[22]</td><td>Run</td><td></td></tr>
<tr><td>[23]</td><td>Run reverse</td><td></td></tr>
<tr><td>[24]</td><td>Stop</td><td></td></tr>
<tr><td>[26]</td><td>DC brake</td><td></td></tr>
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
</table>
</div>

![](../_img/p0489-02.png){width=702px}

<span id="page-490"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[80]</td><td>Sleep mode</td><td></td></tr>
<tr><td>[81]</td><td>Derag</td><td></td></tr>
<tr><td>[82]</td><td>Reset derag counter</td><td></td></tr>
<tr><td>[90]</td><td>Set ECB bypass mode</td><td></td></tr>
<tr><td>[91]</td><td>Set ECB drive mode</td><td></td></tr>
<tr><td>[100]</td><td>Reset alarms</td><td></td></tr>
<tr><td>[101]</td><td>Reset flow totalized volume counter</td><td></td></tr>
<tr><td>[102]</td><td>Reset flow actual colume counter</td><td></td></tr>
</table>
</div>

![](../_img/p0490-02.png){width=362px}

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
<tr><td>[4]</td><td>Tuesday</td><td></td></tr>
<tr><td>[5]</td><td>Wednesday</td><td></td></tr>
<tr><td>[6]</td><td>Thursday</td><td></td></tr>
</table>
</div>

<span id="page-491"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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

<span id="page-492"></span>

## 5.22.2 23-0* Timed Actions Settings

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

<span id="page-493"></span>

![](../_img/p0493-01.png){width=682px}

**Figure 107: Example of Reactivation Test**

## 5.22.3 23-1* Maintenance

Wear and tear calls for periodic inspection and service of elements in the application, for example motor bearings, feedback sensors, seals, and filters. With preventive maintenance, the service intervals can be programmed into the drive. The drive gives a message when maintenance is required. 20 preventive maintenance events can be programmed into the drive.

Specify the following for each event:

- Maintenance item (for example, motor bearings).

- Maintenance action (for example, replacement).

- Maintenance time base (for example, running hours, or a specific date and time).

- Maintenance time interval or the date and time of next maintenance.

**NOTE:** To disable a preventive maintenance event, set the associated parameter 23-12 Maintenance Base to [0] Disabled.

Preventive maintenance can be programmed from the LCP, but use of the PC-based VLT® Motion Control Tool MCT 10 is recommended.

<span id="page-494"></span>

![](../_img/p0494-01.png){width=683px}

**Figure 108: Maintenance Menu, MCT 10**

The LCP indicates (with a wrench icon and letter M) when it is time for a preventive maintenance action and can be programmed to be indicated on a digital output in parameter group 5-3* Digital Outputs. The preventive maintenance status is shown in parameter 16-96 Maintenance Word. A preventive maintenance indication can be reset from a digital input, the FC bus, or manually from the LCP through parameter 23-15 Reset Maintenance Word.

**NOTE:** The preventive maintenance events are defined in a 20-element array. Hence, each preventive maintenance event must use the same array element index in parameter 23-10 Maintenance Item to parameter 23-14 Maintenance Date and Time.

### 23-10 Maintenance Item

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Motor Bearings</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 20 elements shown below the parameter number in the display. Press [OK] and step between elements with [◄], [►], [▲], and [▼]. Select the item to be associated with the preventive maintenance event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Motor bearings</td><td></td></tr>
<tr><td>[2]</td><td>Fan bearings</td><td></td></tr>
<tr><td>[3]</td><td>Pump bearings</td><td></td></tr>
<tr><td>[4]</td><td>Valve</td><td></td></tr>
<tr><td>[5]</td><td>Pressure transmitter</td><td></td></tr>
<tr><td>[6]</td><td>Flow transmitter</td><td></td></tr>
</table>
</div>

![](../_img/p0494-09.png){width=702px}

<span id="page-495"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[7]</td><td>Temperature transm.</td><td></td></tr>
<tr><td>[8]</td><td>Pump seals</td><td></td></tr>
<tr><td>[9]</td><td>Fan belt</td><td></td></tr>
<tr><td>[10]</td><td>Filter</td><td></td></tr>
<tr><td>[11]</td><td>Drive cooling fan</td><td></td></tr>
<tr><td>[12]</td><td>System health check</td><td></td></tr>
<tr><td>[13]</td><td>Warranty</td><td></td></tr>
<tr><td>[20]</td><td>Maintenance text 0</td><td></td></tr>
<tr><td>[21]</td><td>Maintenance text 1</td><td></td></tr>
<tr><td>[22]</td><td>Maintenace text 2</td><td></td></tr>
<tr><td>[23]</td><td>Maintenance text 3</td><td></td></tr>
<tr><td>[24]</td><td>Maintenance text 4</td><td></td></tr>
<tr><td>[25]</td><td>Maintenance text 5</td><td></td></tr>
<tr><td>[26]</td><td>Service log full</td><td></td></tr>
</table>
</div>

### 23-11 Maintenance Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Lubricate</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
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

<span id="page-496"></span>

### 23-12 Maintenance Base

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the time base to be associated with the preventive maintenance event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disables the preventive maintenance event.</td></tr>
<tr><td>[1]</td><td>Running hours</td><td>The number of hours the motor has run. Running hours are not reset at power-on. Specify the maintenance time interval in parameter 23-13 Maintenance Interval.</td></tr>
<tr><td>[2]</td><td>Operating hours</td><td>The number of hours the drive has run. Operating hours are<br>not reset at power-on. Specify the maintenance time interval in parameter 23-13 Maintenance Interval.</td></tr>
<tr><td>[3]</td><td>Date &amp; time</td><td>Uses the internal clock. Specify the date and time of the next maintenance occurrence in parameter 23-14 Maintenance Date and Time.</td></tr>
</table>
</div>

### 23-13 Maintenance Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the interval associated with the current preventive maintenance event. This parameter is only used if [1] Running Hours or [2] Operating Hours is selected in parameter 23-12 Maintenance Base. The timer is reset in parameter 23-15 Reset Maintenance Word.

### 23-14 Maintenance Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the date and time for the next maintenance occurrence if the preventive maintenance event is based on date/time. Date format depends on the setting in parameter 0-71 Date Format while the time format depends on the setting in parameter 0-72 Time Format.

**NOTE:** The drive has no backup of the clock function. The set date/time is reset to default (2000-01-01 00:00) after a power-down. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down. Set the time at least 1 hour later than actual time.

**NOTE:** When mounting a VLT® Analog I/O option MCB 109 option card, a battery back-up of the date and time is included.

### 23-15 Reset Maintenance Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion inde:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0496-15.png){width=701px}

<span id="page-497"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** When messages are reset, maintenance item, action, and maintenance date/time are not canceled. Parameter 23-12 Maintenance Time Base is set to [0] Disabled.

Set this parameter to [1] Do reset to reset the maintenance word in parameter 16-96 Maintenance Word and reset the message shown in the LCP. This parameter changes back to [0] Do not reset when pressing [ _OK_ ].

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Do not reset||
|[1]|Do reset||
|**23-16 Maintenance Text**|||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

6 individual texts (Maintenance Text 0...Maintenance Text 5) can be written for use in either parameter 23-10 Maintenance Item or parameter 23-11 Maintenance Action. The text is written according to the guidelines in parameter 0-37 Display Text 1.

## 5.22.4 23-5* Energy Log

The drive is continuously accumulating the consumption of the controlled motor, based on the actual power yielded by the drive.

This data can be used for an energy log function allowing to compare and structure the information about the energy consumption related to time.

There are 2 functions:

- Data related to a preprogrammed period defined by a set date and time for start.

- Data related to a predefined period back in time, for example, last 7 days within the preprogrammed period.

For each of the above 2 functions, the data is stored in several counters allowing for selection time frame and a split on hours, days, or weeks.

The period/split (resolution) can be set in parameter 23-50 Energy Log Resolution.

The data is based on the value registered by the kWh counter in the drive. This counter value can be read in parameter 15-02 kWh Counter containing the accumulated value since the 1st power-up or latest reset of the counter (parameter 15-06 Reset kWh Counter).

All data for the energy log is stored in counters, which can be read from parameter 23-53 Energy Log.

<span id="page-498"></span>

![](../_img/p0498-01.png){width=683px}

**Figure 109: Energy Log Graph**

Counter 00 always contains the oldest data. A counter covers a period from XX:00 to XX:59 if hours, or 00:00 to 23:59 if days. If logging either the last hours or last days, the counters shift contents at XX:00 every hour, or at 00:00 every day. The counter with the highest index is always subject to update (containing data for the actual hour since XX:00 or the actual day since 00:00).

The contents of counters can be shown as bars on the LCP. Select _Quick Menu_ , _Loggings_ , _Energy Log: Trending Continued Bin/Trending Timed Bin/Trending Comparison_ .

### 23-50 Energy Log Resolution

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[5] Last 24 hours</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** The drive has no backup of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with backup is installed. Therefore, the logging is stopped until date/time is readjusted in parameter 0-70 Date and Time. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example, after a power-down.

Select the type of period for logging consumption: [0] Hour of day, [1] Day of week, or [2] Day of month. The counters contain the logging data from the preprogrammed date/time for start (parameter 23-51 Period Start) and the numbers of hours/days as programmed for parameter 23-50 Energy Log Resolution. The logging starts on the date programmed in parameter 23-51 Period Start and continues until 1 day/week/month has passed. The counters contain data for 1 day, 1 week, or 5 weeks back in time and up to the actual time. The logging starts at the date programmed in parameter 23-51 Period Start. In all cases, the period split refers to operating hours (time where the drive is powered up).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Hour of day</td><td></td></tr>
<tr><td>[1]</td><td>Day of week</td><td></td></tr>
<tr><td>[2]</td><td>Day of month</td><td></td></tr>
<tr><td>[5]*</td><td>Last 24 hours</td><td></td></tr>
</table>
</div>

<span id="page-499"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Last 7 days</td><td></td></tr>
<tr><td>[7]</td><td>Last 5 weeks</td><td></td></tr>
</table>
</div>

![](../_img/p0499-02.png){width=362px}

### 23-51 Period Start

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** When mounting VLT® Analog I/O Option MCB 109, a battery backup of the date and time is included.

Set the date and time at which the energy log starts updating the counters. First, data is stored in counter [00] and starts at the time/date programmed in this parameter. Date format depends on the setting in parameter 0-71 Date Format and time format on the setting in parameter 0-72 Time Format.

### 23-53 Energy Log

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [31]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** All counters are automatically reset when changing the setting in parameter 23-50 Energy Log Resolution. At overflow, the update of the counters stops at maximum value.

**NOTE:** When mounting VLT® Analog I/O Option MCB 109, a battery backup of the date and time is included.

Array with several elements equal to the number of counters ([00]-[xx] below parameter numbers in display). Press [ _OK_ ] and step between elements with [▲] [▼]. Array elements:

![](../_img/p0499-12.png){width=682px}

**Figure 110: Energy Log**

Data from the latest period is stored in the counter with the highest index. At power-down, all counter values are stored and resumed at next power-up.

<span id="page-500"></span>

### 23-54 Reset Energy Log

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select [1] Do reset to reset all values in the energy log counters shown in parameter 23-53 Energy Log. After pressing [ _OK_ ], the setting of the parameter value automatically changes to [0] Do not reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td></td></tr>
<tr><td>[1]</td><td>Do reset</td><td></td></tr>
</table>
</div>

## 5.22.5 23-6* Trending

Trending is used to monitor a process variable over time and record how often the data falls into each of 10 user-defined data ranges. This is a convenient tool to obtain a quick overview indicating where to focus on improvement of operation.

Two sets of data for trending can be created to make it possible to compare current values for a selected operating variable with data for a certain reference period for the same variable. This reference period can be preprogrammed (parameter 23-63 Timed Period Start and 23-64 Timed Period Stop). The 2 sets of data can be read from parameter 23-61 Continuous Bin Data (current) and parameter 23-62 Timed Bin Data (reference).

It is possible to create trending for the following operation variables:

- Power

- Current

- Output frequency

- Motor speed

The trending function includes 10 counters (forming a bin) for each set of data containing the numbers of registrations reflecting how often the operating variable is within each of 10 predefined intervals. The sorting is based on a relative value of the variable.

The relative value for the operating variable is determined as:

- Actual/rated x 100% - for power and current.

- Actual/max x 100% - for output frequency and motor speed.

The size of each interval can be adjusted individually, but is 10% for each as default. Power and current can exceed rated value, but those registrations are included in 90–100% (MAX) counter.

![](../_img/p0500-18.png){width=683px}

**Figure 111: Time and Relative Values**

<span id="page-501"></span>

Once per second, the value of the operating variable selected is registered. If a value has been registered to equal 13%, the counter 10 to <20% is updated with the value 1. If the value stays at 13% for 10 s, 10 is added to the counter value.

The contents of counters can be shown as bars on the LCP. Select _Quick Menu_ ⇒ _Loggings: Trending Continued Bin/Trending Timed Bin/ Trending Comparison_ .

**NOTE:** The counters start counting whenever the drive is powered up. A power cycle shortly after a reset resets the counters. EEPROM data is updated once per hour.

### 23-60 Trend Variable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[2] Frequency [Hz]</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the required operating variable to be monitored for trending.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Power [kW]</td><td>Power yielded to the motor. Reference for the relative value is the rated motor power programmed in parameter 1-20 Motor Power [kW] or parameter 1-21 Motor Power [hp]. The actual value can be read in parameter 16-10 Power [kW] or parameter 16-11 Power [hp].</td></tr>
<tr><td>[1]</td><td>Current [A]</td><td>Output current to the motor. Reference for the relative value is the rated motor current in parameter 1-24 Motor Current. The actual value can be read in parameter 16-14 Motor Current.</td></tr>
<tr><td>[2]*</td><td>Frequency [Hz]</td><td>Output frequency to the motor. Reference for the relative value<br>is the maximum output frequency programmed in parameter 4-14 Motor Speed High Limit [Hz]. The actual value can be read in parameter 16-13 Frequency.</td></tr>
<tr><td>[3]</td><td>Motor speed [RPM]</td><td>Reference for the relative value is the maximum motor speed programmed in parameter 4-13 Motor Speed High Limit [RPM].</td></tr>
</table>
</div>

### 23-61 Continuous Bin Data

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 10 elements ([0]–[9] below parameter number in display). Press [ _OK_ ] and step between the elements with [▲] and [▼]. 10 counters with the frequency of occurrence for the operating variable monitored, sorted according to the following intervals:

- Counter [0]: 0%...<10%

- Counter [1]: 10%...<20%

- Counter [2]: 20%...<30%

- Counter [3]: 30%...<40%

- Counter [4]: 40%...<50%

- Counter [5]: 50%...<60%

- Counter [6]: 60%...<70%

<span id="page-502"></span>

- Counter [7]: 70%...<80%

- Counter [8]: 80%...<90%

- Counter [9]: 90%...100% or maximum

The above minimum limits for the intervals are the default limits. These can be changed in parameter 23-65 Minimum Bin Value. Starts to count when the drive is powered up for the 1st time. All counters can be reset to 0 in parameter 23-66 Reset Continuous Bin Data.

### 23-62 Timed Bin Data

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 10 elements ([0]–[9] below parameter number in display). Press [ _OK_ ] and step between the elements with [▲] and [▼]. 10 counters with the frequency of occurrence for the operating variable monitored, sorted according to the following intervals:

- Counter [0]: 0...<10%

- Counter [1]: 10...<20%

- Counter [2]: 20...<30%

- Counter [3]: 30...<40%

- Counter [4]: 40...<50%

- Counter [5]: 50...<60%

- Counter [6]: 60...<70%

- Counter [7]: 70...<80%

- Counter [8]: 80...<90%

- Counter [9]: 90...100% or maximum

Starts to count at the date/time programmed in parameter 23-63 Timed Period Start, and stops at the date/time programmed in parameter 23-64 Timed Period Stop. All counters can be reset to 0 in parameter 23-67 Reset Timed Bin Data.

### 23-63 Timed Period Start

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** The drive has no backup of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with backup is installed. Therefore, the logging is stopped until date/time is readjusted in parameter 0-70 Date and Time. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example, after a power-down.

**NOTE:** When mounting VLT® Analog I/O Option MCB 109, a battery backup of the date and time is included.

Set the date and time at which the trending starts the update of the timed bin counters. Date format depends on the setting in parameter 0-71 Date Format, and time format depends on the setting in parameter 0-72 Time Format.

<span id="page-503"></span>

### 23-64 Timed Period Stop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** When mounting VLT® Analog I/O Option MCB 109, a battery backup of the date and time is included.

Set the date and time at which the trend analyses must stop updating the timed bin counters. Date format depends on the setting in parameter 0-71 Date Format, and time format depends on the setting in parameter 0-72 Time Format.

### 23-65 Minimum Bin Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Array with 10 elements ([0]–[9] below parameter number in display). Press [ _OK_ ] and step between the elements with [▲] and [▼]. Set the minimum limit for each interval in parameter 23-61 Continuous Bin Data and parameter 23-62 Timed Bin Data. Example: If selecting [1] counter and changing setting from 10% to 12%, [0] counter is based on the interval 0 to <12% and [1] counter on interval 12 to <20%.

### 23-66 Reset Continuous Bin Data

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select [1] Do reset to reset all values in the energy log counters shown in parameter 23-61 Continuous Bin Data. After pressing [ _OK_ ], the setting of the parameter value automatically changes to [0] Do not reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td></td></tr>
<tr><td>[1]</td><td>Do reset</td><td></td></tr>
</table>
</div>

![](../_img/p0503-12.png){width=362px}

### 23-67 Reset Timed Bin Data

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select [1] Do reset to reset all values in the energy log counters shown in parameter 23-62 Timed Bin Data. After pressing [ _OK_ ], the setting of the parameter value automatically changes to [0] Do not reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td></td></tr>
<tr><td>[1]</td><td>Do reset</td><td></td></tr>
</table>
</div>

<span id="page-504"></span>

## 5.22.6 23-8* Payback Counter

The drive includes a feature which can give a rough calculation on payback in cases where the drive has been installed in an existing plant to ensure energy savings. Reference for the savings is a set value representing the average power yielded before the upgrade with variable-speed control.

P Rated power for the motor size used (P 1-20/21) Reference power (a ed speed) (P 23-80) Actual power yielded with variable speed control (read P 16-10/11)

**Figure 112: Comparison of Reference Power and Actual Power**

The difference between the reference power at fixed speed and the actual power yielded with speed control represents the actual saving.

As value for the fixed speed case, the rated motor size (kW) is multiplied with a factor (set in %) representing the power produced at fixed speed. The difference between this reference power and the actual power is accumulated and stored. The difference in energy can be read in parameter 23-83 Energy Savings. The accumulated value for the difference in power consumption is multiplied with the energy cost in local currency and the investment is subtracted. This calculation for cost savings can also be read in parameter 23-84 Cost Savings. Breakeven (payback) occurs when the value read in the parameter turns from negative to positive.

![](../_img/p0504-07.png){width=510px}

It is not possible to reset the energy savings counter, but the counter can be stopped any time by setting parameter 23-80 Power Reference Factor to 0.

**Table 49: Parameter Overview**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Parameter for settings</strong></th><th colspan="2"><strong>Parameters for readout</strong></th></tr>
<tr><td>Rated motor power</td><td>Parameter 1-20 Motor Power [kW]/1-21 Motor Power [hp]</td><td>Energy savings</td><td>Parameter 23-83 Energy Savings</td></tr>
<tr><td>Power reference factor in %</td><td>Parameter 23-80 Power Reference Factor</td><td>Actual power</td><td>Parameter 16-10 Power [kW]/Parameter 16-11 Power [hp]</td></tr>
<tr><td>Energy cost per kWh</td><td>Parameter 23-81 Energy Cost</td><td>Cost savings</td><td>Parameter 23-84 Cost Savings</td></tr>
<tr><td>Investment</td><td>Parameter 23-82 Investment</td><td>–</td><td>–</td></tr>
</table>
</div>

### 23-80 Power Reference Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the percentage of the rated motor size (set in parameter 1-20 Motor Power [kW] or parameter 1-21 Motor Power [HP]), which shows the average power yielded at the time running with fixed speed (before upgrade with variable-speed control). Set a value different from 0 to start counting.

### 23-81 Energy Cost

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999999.99</td></tr>
</table>
</div>

<span id="page-505"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the actual cost for a kWh in local currency. If the energy cost is changed later on, it impacts the calculation for the entire period.

### 23-82 Investment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999999999</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the value of the investment spent on upgrading the plant with speed control. Use the same currency as in parameter 23-81 Energy Cost.

### 23-83 Energy Savings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kWh</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>75</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter allows a readout of the accumulated difference between the reference power and the actual output power. If motor size is set in hp (parameter 1-21 Motor Power [hp]), the equivalent kW value is used for the energy savings.

### 23-84 Cost Savings

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter allows a readout of the calculation based on the above formula (in local currency).

### 23-85 CO2 Conversion Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>500g</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000 g</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the CO2 emission in grams per 1 kWh of electrical energy produced. Typical life-cycle greenhouse-gas emission values for different power sources are:

- Renewable: 25 g.

- Nuclear: 70 g.

- Natural gas: 350 g.

- Oil: 800 g.

- Coal: 1000 g

For more precise emission values in local regions, contact the regional environment agency.

### 23-86 CO2 Reduction

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kg</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0505-23.png){width=701px}

<span id="page-506"></span>

**Data type:** Int32

Shows the CO2 depletion in kg based on the CO2 conversion factor (parameter 23-85 CO2 Conversion Factor) and saved energy (parameter 23-83 Energy Savings).
