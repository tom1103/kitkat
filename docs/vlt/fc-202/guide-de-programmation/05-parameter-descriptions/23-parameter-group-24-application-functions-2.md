# 5.23 Parameter Group 24- Application Functions 2

## 5.23.1 24-0* Emergency Mode

**NOTE:** The drive is only 1 component of an entire application system. The correct function of emergency mode depends on the correct design and selection of system components. A non-interruption of the drive due to emergency-mode operation could cause overpressure and damage the system and components. The drive itself could be damaged, or may cause damage or fire. Danfoss accepts no responsibility for errors, malfunctions, personal injury, or any damage to the drive itself or the components herein, application systems and components herein, or other property when the drive has been programmed for emergency mode. In no event shall Danfoss be liable to the end user or any other party for any direct or indirect, special, or consequential damage, or loss suffered by such party, which has occurred due to the drive being programmed and operated in emergency mode. Danfoss warranty is only affected or reduced if a critical alarm occurs during emergency-mode operation, and the drive is programmed to continue even though the application system would be damaged eventually.

If critical alarms have been activated during emergency mode operation, the drive informs the user that its performance and expected lifetime may be affected ( _W280_ ), where an inspection of the drive may be needed to secure maximum operation in a new critical situation.

### Background

Emergency mode is for use in critical situations where it is imperative for the motor to keep running, regardless of the normal protective functions of the drive. These situations could be ventilation fans in tunnels or stairwells, for instance, where continued operation of fan facilitates safe evacuation of personnel and protection of inventory if a fire occurs. Some selections of the emergency-mode function cause alarms and trip conditions to be disregarded, enabling the motor to run without interruption.

### Activation

Emergency mode can be activated via digital input and/or over the fieldbus network. In digital activation, normal or inverse signals levels can be selected as continual fixed signals or as trigger pulse activation to fit the overall fire control system. It can operate in open loop with up to 8 different preset speeds or in closed loop with an external signal reference and feedback source. See parameter group 5-1* Digital Inputs and parameter 24-43 Emergency Mode Signal Operation.

### Messages in display

When emergency mode is activated, the display shows a status message _Emergency Mode_ and a warning _Emergency Mode_ . Once the emergency mode is deactivated, the status messages disappear and the warning is replaced by the warning _Emergency M Was Active_ .

Digital and relay outputs can be configured for the status emergency mode messages, see parameter group 5-3* Digital Outputs and parameter group 5-4* Relays. Emergency mode messages can also be accessed in the warning word via serial communication (see relevant documentation). Access the status messages _Emergency Mode_ via the extended status word.

<span id="page-507"></span>

**Table 50: Messages in Display**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Messages</strong></th><th><strong>Type</strong></th><th><strong>LCP</strong></th><th><strong>Messages in display</strong></th><th><strong>Alarm word 1– 3</strong></th><th><strong>Warning word 2</strong></th><th><strong>Warning word 3</strong></th><th><strong>Ext. status word 2</strong></th></tr>
<tr><td>W200 Emer-gency Mode</td><td>Warning</td><td>+</td><td>+</td><td>–</td><td>–</td><td>+ (bit 7)</td><td>+ (bit 25)</td></tr>
<tr><td>W201 Emerg. M Was Active</td><td>Warning</td><td>+</td><td>+</td><td>–</td><td>+ (bit 3)</td><td>+ (bit 8)</td><td>–</td></tr>
<tr><td>W202 Emerg. M Limits Exceeded</td><td>Alarm (log)</td><td>+</td><td>+</td><td>–</td><td>–</td><td>+ (bit 9)</td><td>+ (bit 27)</td></tr>
<tr><td>W280 Emcy M Service Warn-ing</td><td>Alarm (log)</td><td>+</td><td>+</td><td>–</td><td>–</td><td>+ (bit 10)</td><td>–</td></tr>
<tr><td>W281 Emcy OPR unex-pected</td><td>Warning</td><td>+</td><td>+</td><td>–</td><td>–</td><td>+ (bit 11)</td><td>–</td></tr>
</table>
</div>

### Log

To see an overview of the emergency mode-related events, view the emergency mode log, parameter group 18-1* Emergency Mode Log, or press [ _Alarm Log_ ] on the LCP. The log includes up to 10 of the latest events. Warranty-affecting alarms have a higher priority than the other 2 types of events.

The emergency mode alarm log can only be reset by a Danfoss authorized service partner. To secure the emergency mode operation documentation, the 1st critical alarms can never be removed.

The following events are logged:

- W200 - Emergency mode.

- W201 - Emerg. M mode was act. (deactivated).

- W202 - Emerg. M limits exceeded covered by the activated critical alarm number.

- (W280) - Emcy M service warning - service is needed.

- (W281) - Emcy OPR unexpected - emergency mode does not work as expected.

All alarms are logged as usual, and critical emergency mode alarms are logged in the emergency mode log in parameter group 18-1* Emergency Mode Log.

**NOTE:** During emergency-mode operation, all stop commands to the drive are ignored, including coast/coast inverse and external interlock. The keypad is also locked during emergency mode to prevent user interference during operation of the safety system. However, if Safe Torque Off is available in the drive, this function is still active.

**NOTE:** Emergency mode has a special live zero function for handling lost analog signal inputs used for emergency mode setpoint/feedback, for example, for handling a burnt cable. How emergency mode should continue in these live zero situations is configured in parameter 6-02 Emergency Mode Live Zero Timeout Function. If live zero is activated, _Emergency mode not working as expected_ is activated so that a redundant system can take over or a setup change can be activated. A warning for live zero has a higher priority than the warning _Emergency mode_ and will replace that information in the display.

<span id="page-508"></span>

**NOTE:** If setting the command _[11] Start Reversing_ on a digital input terminal in parameter 5-10 Terminal 18 Digital Input, the drive understands this as a reversing command.

### 24-00 Emergency Mode Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Alarms are produced or ignored in accordance with the selection in parameter 24-09 Emergency Mode Alarm Handling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The emergency-mode function is not active.</td></tr>
<tr><td>[1]</td><td>Enabled-run forward</td><td>In this mode, the motor continues to operate in a clockwise direction. Works only in open loop. Set parameter 24-01 Emergency Mode Configuration to [0] Open Loop.</td></tr>
<tr><td>[2]</td><td>Enable-run reverse</td><td>In this mode, the motor continues to operate in a counterclockwise direction. Works only in open loop. Set parameter 24-01 Emergency Mode Configuration to [0] Open Loop.</td></tr>
<tr><td>[3]</td><td>Enabled-coast</td><td>In this mode, the output is disabled, and the motor is allowed to coast to stop.</td></tr>
<tr><td>[4]</td><td>Enable-run Fwd/Rev</td><td></td></tr>
<tr><td>[8]</td><td>Alarm suppression</td><td>In this mode, the drive continues operation as normal, meaning on standard parameters and control operation, but where the alarms are suppressed as in normal emergency mode. The emcy LCP information and status word is updated as the emergency mode operation is logged in the emergency mode log.</td></tr>
</table>
</div>

### 24-01 Emergency Mode Configuration

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**NOTE:**Be<br>test.|fore adjusting the PID controller, set parameter24-09 Emergency Mode Alarm H||andlingto[9] Trip, all alarms/|

**NOTE:** If [2] Enable-run reverse is selected in parameter 24-00 Emergency Mode Function, [3] Closed loop cannot be selected in parameter 24-01 Emergency Mode Configuration.

The emergency mode can be controlled in open loop with up to 8 different preset values (zones), or in closed loop by a reference and feedback signal. The reference and feedback signal can come via drive input signals or over the fieldbus.

<span id="page-509"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Open loop|When emergency mode is active, the motor runs with a fixed<br>speed based on a reference set. The unit is the same as selected in<br>parameter0-02 Motor Speed Unit.|
|[3]|Closed loop|When emergency mode is active, the built-in PID controller<br>controls the speed based on the setpoint and a feedback signal<br>selected in parameter24-07 Emergency Mode Feedback Source.<br>Select the unit in parameter24-02 Emergency Mode Unit. For PID<br>controller settings, use parameter group20-** FC Closed Loopas<br>for normal operation. The same PID configuration can be selected<br>for both normal and emergency mode, and the operation can be<br>continued as setup 1–4.|
|**24-02 Emergency**|**Mode Unit**||
|**Default value:**|–|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

By default, emergency mode is configured for open-loop control where only the motor unit is selected in parameter 0-02 Motor Speed Unit. For closed-loop operation, select any of the following options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[2]</td><td>RPM</td><td></td></tr>
<tr><td>[3]</td><td>Hz</td><td></td></tr>
<tr><td>[4]</td><td>Nm</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>RPM</td><td></td></tr>
<tr><td>[12]</td><td>Pulse/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
</table>
</div>

![](../_img/p0509-04.png){width=702px}

<span id="page-510"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm HG</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[174]</td><td>in HG</td><td></td></tr>
<tr><td>[180]</td><td>HP</td><td></td></tr>
</table>
</div>

### 24-03 Emergency Mode Min Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 - par. 24-04 EmergencyModeMaxReference</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
</table>
</div>

<span id="page-511"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The minimum value to the reference/setpoint (limiting the sum of values in parameter 24-05 Emergency Mode Preset Reference and value of signal on input selected in parameter 24-06 Emergency Mode Reference Source). If running in open loop when emergency mode is active, the unit is selected by the setting parameter 0-02 Motor Speed Unit. For closed loop, select the unit in parameter 24-02 Emergency Mode Unit.

### 24-04 Emergency Mode Max Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, par. 24-03 - 999999.999 EmergencyModeMinReference</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter defines the maximum speed reference which the emergency mode can operate to, although the motor limits in parameter 4-10 Motor Speed Direction have the highest priority. This maximum value is also used as reference value for the 8 preset values calculations in %. If running in open loop when emergency mode is active, the unit is selected by setting parameter 0-02 Motor Speed Unit. For closed loop, select the unit in parameter 24-02 Emergency Mode Unit.

### 24-05 Emergency Mode Preset Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

A parameter array with 8 elements (0–7). The 8 present values (zones) are for open-loop control. Index [0] is used for basic emergency mode control. Indexes 1–7 are used to enhance emergency mode control, which also overwrites the basic control. More reference value can be added via parameter group 24-** Application Functions 2.

### 24-06 Emergency Mode Reference Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the external reference input to be used for emergency mode. In open-loop mode, this signal value is added to the preset values in parameter 24-05 Emergency Mode Preset Reference. There may be a different units scaling between preset and external values.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[7]</td><td>Pulse input 29</td><td></td></tr>
<tr><td>[8]</td><td>Pulse input 33</td><td></td></tr>
<tr><td>[11]</td><td>Local bus reference</td><td>Serial inputs from internal COM interfaces.</td></tr>
<tr><td>[20]</td><td>Digital pot.meter</td><td></td></tr>
<tr><td>[21]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Analog input X30/12</td><td></td></tr>
</table>
</div>

<span id="page-512"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[23]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[33]</td><td>PCD bus</td><td></td></tr>
<tr><td>[37]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td>A reference value can also come via selected fieldbus.</td></tr>
</table>
</div>

### 24-07 Emergency Mode Feedback Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

In emergency mode closed-loop operation, feedback is requested for the internal PID controller. Select the feedback input to be used for the feedback signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[3]</td><td>Pulse input 29</td><td></td></tr>
<tr><td>[4]</td><td>Pulse input 33</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[8]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[9]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[10]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[11]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[16]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[17]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[18]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[99]</td><td>Normal feedback</td><td></td></tr>
<tr><td>[100]</td><td>Bus feedback 1</td><td>Different feedback channels can be selected via fieldbus network.</td></tr>
<tr><td>[101]</td><td>Bus feedback 2</td><td>Different feedback channels can be selected via fieldbus network.</td></tr>
<tr><td>[102]</td><td>Bus feedback 3</td><td>Different feedback channels can be selected via fieldbus network.</td></tr>
</table>
</div>

### 24-09 Emergency Mode Alarm Handling

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Trip+reset, critical alarms</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-513"></span>

|**Setup:**|2 setups<br>**Conversion index:**<br>–|
|---|---|
|**Data type:<br>Uint8<br>Change during operation:<br>False**||
||**NOTE:**Warranty-affecting alarms. Certain alarms can affect the lifetime of the drive. Should 1 of these ignored alarms<br>occur while in emergency mode, the alarms are logged and stored in the emergency-mode log.|
||**NOTE:**The setting in parameter14-20 Reset Modeis disregarded if emergency mode is active (see parameter group24-0*<br>Emergency Mode).|

Select an option to define the response to alarms when emergency mode is active and an alarm is issued.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Trip+reset, critical alarms</td><td>Alarms are ignored even though damage may be caused, except for the critical alarms mentioned in the following table. When these alarms occur, the drive trips immediately, followed by an automatic reset and restarts even if the operation leads to an infinite loop of trip and restart.</td></tr>
<tr><td>[1]</td><td>Trip, critical alarms</td><td>Alarms are ignored even though damage may be caused, except for the critical alarms mentioned in the following table. For the critical alarms, a trip is caused. A manual reset is required before restart. A manual restart requires disabling emergency mode and enabling emergency mode again.</td></tr>
<tr><td>[2]</td><td>Trip, all alarms/test</td><td>Option for testing emergency mode operation without compromising the normal handling of warnings and alarms. All alarms are handled as normally defined in the Warning/Alarm Code List in the chapter Troubleshooting.</td></tr>
</table>
</div>

**Table 51: Emergency Mode Alarm Handling**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Alarm number</strong></th><th rowspan="2"><strong>Description</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip.</strong></th><th rowspan="2"><strong>Warranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td><strong>[0] Trip+reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>4</td><td>Mains phase loss</td><td>Ignore</td><td>Ignore</td><td>(Warning/trip)</td><td>X</td></tr>
<tr><td>7</td><td>DC voltage high</td><td>Trip+reset</td><td>Trip</td><td>Warning/trip</td><td></td></tr>
<tr><td>8</td><td>DC voltage low</td><td>Trip+reset</td><td>Trip</td><td>Warning/trip</td><td></td></tr>
<tr><td>9</td><td>Inverter overld.</td><td>Ignore</td><td>Ignore</td><td>(Warning/trip)</td><td>X</td></tr>
<tr><td>13</td><td>Over current</td><td>Trip+reset</td><td>Trip</td><td>(Warning/trip/trip lock)</td><td></td></tr>
<tr><td>14</td><td>Ground fault</td><td>Trip+reset</td><td>Trip</td><td>(Warning/trip/trip lock)</td><td></td></tr>
<tr><td>16</td><td>Short circuit</td><td>Trip+reset</td><td>Trip</td><td>(Trip/trip lock)</td><td></td></tr>
<tr><td>29</td><td>Power module temp</td><td>Ignore</td><td>Ignore</td><td>(Warning/trip/trip lock</td><td>X</td></tr>
<tr><td>33</td><td>Inrush fault</td><td>Ignore</td><td>Ignore</td><td>Trip/trip lock</td><td>X</td></tr>
<tr><td>38</td><td>Internal fault</td><td>Ignore</td><td>Ignore</td><td>Trip/trip lock</td><td>X</td></tr>
</table>
</div>

<span id="page-514"></span>

**Table 51: Emergency Mode Alarm Handling - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>Alarm number</strong></th><th rowspan="2"><strong>Description</strong></th><th colspan="3"><strong>Emergency mode alarm handling selected in parameter</strong> 24-09 Emergency Mode Alarm Handling<strong>. Critical alarms cause a trip.</strong></th><th rowspan="2"><strong>Warranty-affect-ing alarms in emer-gency mode</strong></th></tr>
<tr><td><strong>[0] Trip+reset</strong></td><td><strong>[1] Trip</strong></td><td><strong>[2] Test</strong></td></tr>
<tr><td>39</td><td>Heatsink sensor</td><td>Ignore</td><td>Ignore</td><td>(Trip/trip lock)</td><td>X</td></tr>
<tr><td>45</td><td>Ground fault 2</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
<tr><td>65</td><td>Ctrl. card temp</td><td>Ignore</td><td>Ignore</td><td>Warning/trip/(trip lock)</td><td>X</td></tr>
<tr><td>68</td><td>Safe stop</td><td>Trip</td><td>Trip</td><td>Trip</td><td></td></tr>
<tr><td>69</td><td>Pwr card temp.</td><td>Ignore</td><td>Ignore</td><td>Trip/(trip lock)</td><td>X</td></tr>
<tr><td>79</td><td>Illegal PS config</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
<tr><td>101</td><td>Speed monitor (FC 302)</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
<tr><td>200</td><td>Emergency mode</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
<tr><td>201</td><td>Emerg. M was active</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
<tr><td>202</td><td>Emerg. M limits ex-ceeded</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
<tr><td>244</td><td>Heatsink temp</td><td>Ignore</td><td>Ignore</td><td>(Trip/trip lock)</td><td>X</td></tr>
<tr><td>245</td><td>Heatsink sensor</td><td>Ignore</td><td>Ignore</td><td>(Trip/trip lock)</td><td>X</td></tr>
<tr><td>247</td><td>Pwr.card temp</td><td>Ignore</td><td>Ignore</td><td>(Trip/trip lock)</td><td>X</td></tr>
<tr><td>280</td><td>Emergency m ser-vice warning</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
<tr><td>281</td><td>Emcy OPR unex-pected</td><td>Ignore</td><td>Ignore</td><td></td><td></td></tr>
</table>
</div>

## 5.23.2 24-1* Drive Bypass

The drive includes a feature which can be used to automatically activate an external electro-mechanical bypass if the drive trips or if there is an emergency-mode coast (see parameter 24-00 Emergency Mode Function).

The bypass switches the motor top operation direct on line. The external bypass is activated by 1 of the digital outputs or relays in the drive when programmed in parameter group 5-3* Digital Outputs or parameter group 5-4* Relays.

**NOTE:** After enabling the drive bypass function, the drive is no longer safety certified (for using the Safe Torque Off in versions, where included).

To deactivate the drive bypass at normal operation (emergency mode not activated), carry out 1 of the following actions:

- Press [ _Off_ ] on the LCP, or program 2 of the digital inputs for Hand On-Off-Auto.

- Activate external interlock via digital input.

- Carry out a power cycle.

**NOTE:** The drive bypass cannot be deactivated if in emergency mode. It can be deactivated only by either removing the emergency mode command signal or the power supply to the drive.

<span id="page-515"></span>

When the drive bypass function is activated, the display on the LCP shows the status message _Drive Bypass_ . This message has a higher priority than the emergency mode status messages. When the automatic drive bypass function is enabled, it cuts in the external bypass according to the sequence shown in <u>Figure 113.</u>

![](../_img/p0515-02.png){width=682px}

**Figure 113: Drive Bypass**

The status can be read in the extended status word 2, bit number 24.

### 24-10 Drive Bypass Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** After enabling the drive bypass function, the Safe Torque Off function (where included) does not comply with standard EN 954-1, Cat. 3 installations.

This parameter determines the circumstances that activate the drive bypass function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td>If in normal operation, the drive bypass function is activated under the following conditions:<br>• If there is a trip lock or a trip.<br>• After the number of reset attempts programmed in parameter 14-20 Reset Mode.<br>• If the bypass delay timer (parameter 24-11 Drive Bypass Delay) expires before reset attempts have been completed.</td></tr>
<tr><td>[2]</td><td>Enabled (Emergency M Only)</td><td></td></tr>
</table>
</div>

### 24-11 Drive Bypass Delay Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0515-12.png){width=701px}

<span id="page-516"></span>

#### Data type: Uint16 Change during operation: True

Programmable in 1 s increments. Once the bypass function is activated in accordance with the setting in parameter 24-10 Drive Bypass Function, the bypass delay timer begins to operate. If the drive has been set for several restart attempts, the timer continues to run while the drive tries to restart. Should the motor have restarted within the time period of the bypass delay timer, the timer is reset. Should the motor fail to restart at the end of the bypass delay time, the drive bypass relay programmed for bypass in parameter 5-40 Function Relay is activated. If a relay delay has also been programmed in parameter 5-41 On Delay, Relay or parameter 5-42 Off Delay, Relay, this time must also elapse before the relay action is performed. Where no restart attempts are programmed, the timer runs for the delay period set in this parameter and activates the drive bypass relay, which has been programmed for bypass in parameter 5-40 Function Relay. If a relay delay has also been programmed in parameter 5-41 On Delay, Relay or parameter 5-42 Off Delay, Relay, this time must also elapse before the relay action is performed.

## 5.23.3 24-4* Emergency Mode 2

Configure the ramp parameters for emergency mode:

- Ramp type

- Ramping times (duration of acceleration and deceleration)

- Level of jerk compensation for S-ramps

Start by setting the linear ramping times corresponding to <u>Figure 114</u> and Figure 115.

![](../_img/p0516-09.png){width=683px}

**Figure 114: Linear Ramping Times**

If S-ramps are selected, set the level of non-linear jerk compensation required. Set jerk compensation by defining the proportion of ramp-up and ramp-down times where acceleration and deceleration are variable (that is, increasing or decreasing). The S-ramp acceleration and deceleration settings are defined as a percentage of the actual ramp time.

![](../_img/p0516-12.png){width=683px}

**Figure 115: Non-linear Ramping Times**

<span id="page-517"></span>

### 24-40 Emergency Mode Ramp Up Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This ramp time is used for acceleration while emergency mode is active.

### 24-41 Emergency Mode Ramp Down Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Changes during operation:</strong></td><td>True</td></tr>
</table>
</div>

This ramp time is used for deceleration while emergency mode is active.

### 24-41 Emergency Mode Ramp Down Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Changes during operation:</strong></td><td>True</td></tr>
</table>
</div>

This ramp time is used for deceleration while emergency mode is active.

### 24-42 Timeout for Emergency Mode Test

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 min</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 60 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

A digital impulse triggers the emergency mode operation with stop on all alarms as option [2] Trip, all alarms/test in parameter 24-09 Emergency Mode Alarms Handling. This test impulse signal can only activate 1 test time period and the normal emergency mode operation takes over as soon as the test time ends, or it stops the test period if the emergency mode signal disappears. Only "normal high impulse" signals can trigger the test timer and test information is included in the LCP and status word, as emergency mode output "not operating as expected" is activated.

### 24-43 Emergency Mode Signal Operation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Ensure that the correct input selections and connections are in place as it is not possible to operation the LCP while emergency mode is activated.

**NOTE:** If signal handling is set to inverse, a low [196] EM active and a low [197] EM was active indicate that the drive is off or power cycling, which can be used to activate a redundant system.

<span id="page-518"></span>

Select how emergency mode input and output signals are handled. Before changing this parameter, disable parameter 24-00 Emergency Mode Function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Standard, active-high|Normal high input and output signals operate the emergency<br>mode function as long as they are active (high).|
|[1]|Inverse, active-low|This option adds safety rules to ensure that emergency mode still<br>operates if a signal is lost.|
|[2]|Impulse, set-reset|This option activates and stops the emergency mode operation|

This option activates and stops the emergency mode operation on high signal impulse. Operation mode is defined and activated by selected input signals and is frozen 2 s after the 1st signal activation. Reset signal has the highest priority and is required to stop operation or switch to a new operation configuration. A valid signal impulse has to be active for minimum 2 s.

**NOTE:** LCP copy and software download only accept parameter changes if parameter 24-00 Emergency Mode is set to [0] Disabled.
