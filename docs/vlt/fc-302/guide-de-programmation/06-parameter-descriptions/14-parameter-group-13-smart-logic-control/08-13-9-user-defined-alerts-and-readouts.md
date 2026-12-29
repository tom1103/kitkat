# 6.14.8 13-9* User-defined Alerts and Readouts

Parameters in this group allow the configuration of application-specific triggers for triggering the drive to perform a certain action, show the status on the LCP, and represent it accordingly in parameter 13-97 Alert Alarm Word, parameter 13-98 Alert Warning Word, and parameter 13-99 Alert Status Word. In parameter 13-91 Alert Action, it is possible to select drive functionalities such as _info only_ , _stop_ , _running to max_ , and _force drive to trip_ .

Use the following parameters to configure the drive to show a message and perform an action when a specific event occurs:

- Parameter 13-90 Alert Trigger – the event that triggers the user-defined action and message.

- Parameter 13-91 Alert Action – the action that the drive performs when the event defined in parameter 13-90 Alert Trigger occurs.

- Parameter 13-92 Alert Text – the text that the drive shows in the display when the event defined in parameter 13-90 Alert Trigger occurs.

For example, consider the following use case: If there is an active signal on digital input 32, the drive shows the message _Valve 5 open_ and ramps down to a stop. To achieve this configuration, make the following settings:

- Parameter 13-90 Alert Trigger = [37] Digital input DI32.

- Parameter 13-91 Alert Action = [5] Stop & warning.

- Parameter 13-92 Alert Text = _Valve 5 open_ .

Actions reflected in parameter 16-03 Status Word  and alert parameters

When an action containing trip is selected and triggered, the drive trips, bit 3 in the basic status word is set, and the corresponding hex value is shown in parameter 13-97 Alert Alarm Word.

The alarm for _User Alert_ is logged as alarm value = 124 in parameter 15-30 Fault Log: Error Code, index [0]–[9].

When an action containing warning info is selected and triggered, bit 7 in the basic status word is set, and the corresponding hex value is shown in parameter 13-98 Alert Warning Word.

Other actions selected are not indicated in the basic status word, but the corresponding hex value is shown in parameter 13-99 Alert Status Word.

Example of setting up digital inputs as triggers, actions, and readouts

Refer to the following table to understand the 3 examples in this section.

**Table 48: Example of Setting up Triggers, Actions, and Readouts**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Name</strong></th><th><strong>Setup 1</strong></th></tr>
<tr><td>1390.0</td><td>Alert Trigger</td><td>[34] Digital input DI19</td></tr>
<tr><td>1390.1</td><td>Alert Trigger</td><td>[37] Digital input DI32</td></tr>
</table>
</div>

<span id="page-487"></span>

**Table 48: Example of Setting up Triggers, Actions, and Readouts -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Name</strong></th><th><strong>Setup 1</strong></th></tr>
<tr><td>1390.2</td><td>Alert Trigger</td><td>[0] False</td></tr>
<tr><td>1390.3</td><td>Alert Trigger</td><td>[0] False</td></tr>
<tr><td>1390.4</td><td>Alert Trigger</td><td>[0] False</td></tr>
<tr><td>1390.5</td><td>Alert Trigger</td><td>[0] False</td></tr>
<tr><td>1390.6</td><td>Alert Trigger</td><td>[0] False</td></tr>
<tr><td>1390.7</td><td>Alert Trigger</td><td>[0] False</td></tr>
<tr><td>1390.8</td><td>Alert Trigger</td><td>[38] Digital input DI33</td></tr>
<tr><td>1390.9</td><td>Alert Trigger</td><td>[0] False</td></tr>
<tr><td>1391.0</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.1</td><td>Alert Action</td><td>[1] Warning</td></tr>
<tr><td>1391.2</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.3</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.4</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.5</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.6</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.7</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1391.8</td><td>Alert Action</td><td>[12] Trip</td></tr>
<tr><td>1391.9</td><td>Alert Action</td><td>[0] Info</td></tr>
<tr><td>1392.0</td><td>Alert Text</td><td>Dig In 19</td></tr>
<tr><td>1392.1</td><td>Alert Text</td><td>Dig In 32</td></tr>
<tr><td>1392.2</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.3</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.4</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.5</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.6</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.7</td><td>Alert Text</td><td>User Alert</td></tr>
<tr><td>1392.8</td><td>Alert Text</td><td>Dig In 33</td></tr>
<tr><td>1392.9</td><td>Alert Text</td><td>User Alert</td></tr>
</table>
</div>

**Example 1:** In parameter 13-90 Alert Trigger, index [0], DI19 is selected as trigger. The digital value is 0000 0001. The corresponding action, Info, is set in parameter 13-91 Alert Action, index [0] and is shown as 1 hex in parameter 13-99 Alert Status Word.

**Example 2:** In parameter 13-90 Alert Trigger, index [1], DI32 is selected as trigger. The digital value is 0000 0010. The corresponding action, Warning, is set in parameter 13-91 Alert Action, index [1] and is shown as 2 hex in parameter 13-98 Alert Warning Word.

**Example 3:** In parameter 13-90 Alert Trigger, index [8], DI33 is selected as trigger. The digital value is 0001 0000 0000. The corresponding action, Trip, is set in parameter 13-91 Alert Action, index [8] and is shown as 100 hex in parameter 13-97 Alert Alarm Word.

When 1 of the 3 digital inputs shown in this example is activated, the text shown in the LCP is the one defined in parameter 13-92 Alert Text, index [0], [1], and [8].

<span id="page-488"></span>

**NOTICE**

The action setting of an active trigger cannot be changed. For example, if DI19 is selected as trigger and the input is high, the action cannot be changed from _Stop_ to _Jog_ .

### 13-90 Alert Trigger

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] False</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the event that triggers the user-defined action and message.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>False</td><td></td></tr>
<tr><td>[1]</td><td>True</td><td></td></tr>
<tr><td>[18]</td><td>Reversing</td><td></td></tr>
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
<tr><td>[50]</td><td>Comparator 4</td><td></td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td></td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td></td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td></td></tr>
<tr><td>[70]</td><td>SL time-out 3</td><td></td></tr>
<tr><td>[71]</td><td>SL time-out 4</td><td></td></tr>
</table>
</div>

![](../../_img/p0488-07.png){width=701px}

<span id="page-489"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[72]</td><td>SL time-out 5</td><td></td></tr>
<tr><td>[73]</td><td>SL time-out 6</td><td></td></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td></td></tr>
<tr><td>[94]</td><td>RS flipflop 0</td><td></td></tr>
<tr><td>[95]</td><td>RS flipflop 1</td><td></td></tr>
<tr><td>[96]</td><td>RS flipflop 2</td><td></td></tr>
<tr><td>[97]</td><td>RS flipflop 3</td><td></td></tr>
<tr><td>[98]</td><td>RS flipflop 4</td><td></td></tr>
<tr><td>[99]</td><td>RS flipflop 5</td><td></td></tr>
<tr><td>[100]</td><td>RS flipflop 6</td><td></td></tr>
<tr><td>[101]</td><td>RS flipflop 7</td><td></td></tr>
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
</table>
</div>

### 13-91 Alert Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Info</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: For safety reasons, this parameter cannot be changed when there is an active alarm.

Select the action that the drive performs when the event defined in parameter 13-90 Alert Trigger occurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Info</td><td></td></tr>
<tr><td>[1]</td><td>Warning</td><td></td></tr>
<tr><td>[2]</td><td>Freeze output</td><td></td></tr>
<tr><td>[3]</td><td>Freeze output &amp; warn</td><td></td></tr>
</table>
</div>

![](../../_img/p0489-06.png){width=720px}

<span id="page-490"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Stop</td><td></td></tr>
<tr><td>[5]</td><td>Stop &amp; warning</td><td></td></tr>
<tr><td>[6]</td><td>Jogging</td><td></td></tr>
<tr><td>[7]</td><td>Jogging &amp; warning</td><td></td></tr>
<tr><td>[8]</td><td>Max speed</td><td></td></tr>
<tr><td>[9]</td><td>Max speed &amp; warn</td><td></td></tr>
<tr><td>[10]</td><td>Stop and trip</td><td></td></tr>
<tr><td>[11]</td><td>Stop and trip w manual reset</td><td></td></tr>
<tr><td>[12]</td><td>Trip</td><td></td></tr>
<tr><td>[13]</td><td>Trip w manual reset</td><td></td></tr>
<tr><td>[14]</td><td>Trip lock</td><td></td></tr>
</table>
</div>

### 13-92 Alert Text

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the text that the drive shows in the display when the event defined in parameter 13-90 Alert Trigger occurs.

### 13-97 Alert Alarm Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the alarm word of a user-defined alarm in hex code.

### 13-98 Alert Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the warning word of a user-defined alarm in hex code.

### 13-99 Alert Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the status word of a user-defined alarm in hex code.

<span id="page-491"></span>
