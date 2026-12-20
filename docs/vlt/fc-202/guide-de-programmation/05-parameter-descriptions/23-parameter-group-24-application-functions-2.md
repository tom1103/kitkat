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

|**Messages**|**Type**|**LCP**|**Messages in**<br>**display**|**Alarm word 1–**<br>**3**|**Warning word**<br>**2**|**Warning word**<br>**3**|**Ext. status**<br>**word 2**|
|---|---|---|---|---|---|---|---|
|_W200 Emer-_<br>_gency Mode_|Warning|+|+|–|–|+ (bit 7)|+ (bit 25)|
|_W201 Emerg. M_<br>_Was Active_|Warning|+|+|–|+ (bit 3)|+ (bit 8)|–|
|_W202 Emerg. M_<br>_Limits Exceeded_|Alarm (log)|+|+|–|–|+ (bit 9)|+ (bit 27)|
|_W280 Emcy M_<br>_Service Warn-_<br>_ing_|Alarm (log)|+|+|–|–|+ (bit 10)|–|
|_W281 Emcy_<br>_OPR unex-_<br>_pected_|Warning|+|+|–|–|+ (bit 11)|–|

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

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** Alarms are produced or ignored in accordance with the selection in parameter 24-09 Emergency Mode Alarm Handling.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|The emergency-mode function is not active.|
|[1]|Enabled-run forward|In this mode, the motor continues to operate in a clockwise<br>direction. Works only in open loop. Set parameter24-01<br>Emergency Mode Configurationto[0] Open Loop.|
|[2]|Enable-run reverse|In this mode, the motor continues to operate in a<br>counterclockwise direction. Works only in open loop. Set<br>parameter24-01 Emergency Mode Configurationto[0] Open<br>Loop.|
|[3]|Enabled-coast|In this mode, the output is disabled, and the motor is allowed to<br>coast to stop.|
|[4]|Enable-run Fwd/Rev||
|[8]|Alarm suppression|In this mode, the drive continues operation as normal, meaning<br>on standard parameters and control operation, but where the<br>alarms are suppressed as in normal emergency mode. The emcy<br>LCP information and status word is updated as the emergency<br>mode operation is logged in the emergency mode log.|

### 24-01 Emergency Mode Configuration

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**NOTE:**Be<br>test.|fore adjusting the PID controlle|r, set parameter24-09 Emergency Mode Alarm H|andlingto[9] Trip, all alarms/|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[1]|%||
|[2]|RPM||
|[3]|Hz||
|[4]|Nm||
|[5]|PPM||
|[10]|1/min||
|[11]|RPM||
|[12]|Pulse/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||

![](../_img/p0509-04.png){width=702px}

<span id="page-510"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[40]|m/s|
|[41]|m/min|
|[45]|m|
|[60]|°C|
|[70]|mbar|
|[71]|bar|
|[72]|Pa|
|[73]|kPa|
|[74]|m WG|
|[75]|mm HG|
|[80]|kW|
|[120]|GPM|
|[121]|gal/s|
|[122]|gal/min|
|[123]|gal/h|
|[124]|CFM|
|[125]|ft<sup>3</sup>/s|
|[126]|ft<sup>3</sup>/min|
|[127]|ft<sup>3</sup>/h|
|[130]|lb/s|
|[131]|lb/min|
|[132]|lb/h|
|[140]|ft/s|
|[141]|ft/min|
|[145]|ft|
|[160]|°F|
|[170]|psi|
|[171]|lb/in<sup>2</sup>|
|[172]|in WG|
|[173]|ft WG|
|[174]|in HG|
|[180]|HP|

### 24-03 Emergency Mode Min Reference

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999 - par. 24-04|
|---|---|---|---|
||||EmergencyModeMaxReference|
|**Setup:**|All setups|**Conversion index:**|-3|

<span id="page-511"></span>

|**Data type:**<br>Int32|**Change during operation:**|True|
|---|---|---|

The minimum value to the reference/setpoint (limiting the sum of values in parameter 24-05 Emergency Mode Preset Reference and value of signal on input selected in parameter 24-06 Emergency Mode Reference Source). If running in open loop when emergency mode is active, the unit is selected by the setting parameter 0-02 Motor Speed Unit. For closed loop, select the unit in parameter 24-02 Emergency Mode Unit.

### 24-04 Emergency Mode Max Reference

|**Default value:**|Size related|**Parameter type:**|Range, par. 24-03 - 999999.999|
|---|---|---|---|
||||EmergencyModeMinReference|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter defines the maximum speed reference which the emergency mode can operate to, although the motor limits in parameter 4-10 Motor Speed Direction have the highest priority. This maximum value is also used as reference value for the 8 preset values calculations in %. If running in open loop when emergency mode is active, the unit is selected by setting parameter 0-02 Motor Speed Unit. For closed loop, select the unit in parameter 24-02 Emergency Mode Unit.

### 24-05 Emergency Mode Preset Reference

|**Default value:**|0%|**Parameter type:**|Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

A parameter array with 8 elements (0–7). The 8 present values (zones) are for open-loop control. Index [0] is used for basic emergency mode control. Indexes 1–7 are used to enhance emergency mode control, which also overwrites the basic control. More reference value can be added via parameter group 24-** Application Functions 2.

### 24-06 Emergency Mode Reference Source

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the external reference input to be used for emergency mode. In open-loop mode, this signal value is added to the preset values in parameter 24-05 Emergency Mode Preset Reference. There may be a different units scaling between preset and external values.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Analog input 53||
|[2]|Analog input 54||
|[7]|Pulse input 29||
|[8]|Pulse input 33||
|[11]|Local bus reference|Serial inputs from internal COM interfaces.|
|[20]|Digital pot.meter||
|[21]|Analog input X30/11||
|[22]|Analog input X30/12||

<span id="page-512"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[23]|Analog input X42/1||
|[24]|Analog input X42/3||
|[25]|Analog input X42/5||
|[29]|Analog input X48/2||
|[33]|PCD bus||
|[37]|Analog input X49/1||
|[38]|Analog input X49/3||
|[39]|Analog input X49/5||
|[133]|Fieldbus REF 1|A reference value can also come via selected fieldbus.|
|**4-07 Emergency**<br>**Default value:**|**Mode Feedback Source**<br>[0] No function|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

### 24-07 Emergency Mode Feedback Source

In emergency mode closed-loop operation, feedback is requested for the internal PID controller. Select the feedback input to be used for the feedback signal.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Analog input 53||
|[2]|Analog input 54||
|[3]|Pulse input 29||
|[4]|Pulse input 33||
|[7]|Analog input X30/11||
|[8]|Analog input X30/12||
|[9]|Analog input X42/1||
|[10]|Analog input X42/3||
|[11]|Analog input X42/5||
|[16]|Analog input X49/1||
|[17]|Analog input X49/3||
|[18]|Analog input X49/5||
|[99]|Normal feedback||
|[100]|Bus feedback 1|Different feedback channels can be selected via fieldbus network.|
|[101]|Bus feedback 2|Different feedback channels can be selected via fieldbus network.|
|[102]|Bus feedback 3|Different feedback channels can be selected via fieldbus network.|
|**4-09 Emergency**<br>**Default value:**|**Mode Alarm Handling**<br>[0] Trip+reset, critical alarms|**Parameter type:**<br>Option|

### 24-09 Emergency Mode Alarm Handling

<span id="page-513"></span>

|**Setup:**|2 setups<br>**Conversion index:**<br>–|
|---|---|
|**Data ty**|**pe:**<br>Uint8<br>**Change during operation:**<br>False|
||**NOTE:**Warranty-affecting alarms. Certain alarms can affect the lifetime of the drive. Should 1 of these ignored alarms<br>occur while in emergency mode, the alarms are logged and stored in the emergency-mode log.|
||**NOTE:**The setting in parameter14-20 Reset Modeis disregarded if emergency mode is active (see parameter group24-0*<br>Emergency Mode).|

Select an option to define the response to alarms when emergency mode is active and an alarm is issued.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Trip+reset, critical alarms|Alarms are ignored even though damage may be caused, except<br>for the critical alarms mentioned in the following table. When<br>these alarms occur, the drive trips immediately, followed by an<br>automatic reset and restarts even if the operation leads to an<br>infinite loop of trip and restart.|
|[1]|Trip, critical alarms|Alarms are ignored even though damage may be caused, except<br>for the critical alarms mentioned in the following table. For the<br>critical alarms, a trip is caused. A manual reset is required before<br>restart. A manual restart requires disabling emergency mode and<br>enabling emergency mode again.|
|[2]|Trip, all alarms/test|Option for testing emergency mode operation without<br>compromising the normal handling of warnings and alarms. All<br>alarms are handled as normally defined in the Warning/Alarm<br>Code List in the chapter_Troubleshooting_.|

**Table 51: Emergency Mode Alarm Handling**

|**Alarm number**|**Description**|**Emergency mode**<br>Emergency Mode A|**alarm handling sel**<br>larm Handling**. Cri**|**ected in parameter**24-09<br>**tical alarms cause a trip.**|**Warranty-affect-**<br>**ing alarms in emer-**|
|---|---|---|---|---|---|
|||**[0] Trip+reset**|**[1] Trip**|**[2] Test**|**gency mode**|
|4|Mains phase loss|Ignore|Ignore|(Warning/trip)|X|
|7|DC voltage high|Trip+reset|Trip|Warning/trip||
|8|DC voltage low|Trip+reset|Trip|Warning/trip||
|9|Inverter overld.|Ignore|Ignore|(Warning/trip)|X|
|13|Over current|Trip+reset|Trip|(Warning/trip/trip<br>lock)||
|14|Ground fault|Trip+reset|Trip|(Warning/trip/trip<br>lock)||
|16|Short circuit|Trip+reset|Trip|(Trip/trip lock)||
|29|Power module temp|Ignore|Ignore|(Warning/trip/trip<br>lock|X|
|33|Inrush fault|Ignore|Ignore|Trip/trip lock|X|
|38|Internal fault|Ignore|Ignore|Trip/trip lock|X|

<span id="page-514"></span>

**Table 51: Emergency Mode Alarm Handling - (continued)**

|**Alarm number**|**Description**|**Emergency mode**<br>Emergency Mode A|**alarm handling sel**<br>larm Handling**. Cri**|**ected in parameter**24-09<br>**tical alarms cause a trip.**|**Warranty-affect-**<br>**ing alarms in emer-**|
|---|---|---|---|---|---|
|||**[0] Trip+reset**|**[1] Trip**|**[2] Test**|**gency mode**|
|39|Heatsink sensor|Ignore|Ignore|(Trip/trip lock)|X|
|45|Ground fault 2|Ignore|Ignore|||
|65|Ctrl. card temp|Ignore|Ignore|Warning/trip/(trip<br>lock)|X|
|68|Safe stop|Trip|Trip|Trip||
|69|Pwr card temp.|Ignore|Ignore|Trip/(trip lock)|X|
|79|Illegal PS config|Ignore|Ignore|||
|101|Speed monitor (FC<br>302)|Ignore|Ignore|||
|200|Emergency mode|Ignore|Ignore|||
|201|Emerg. M was active|Ignore|Ignore|||
|202|Emerg. M limits ex-<br>ceeded|Ignore|Ignore|||
|244|Heatsink temp|Ignore|Ignore|(Trip/trip lock)|X|
|245|Heatsink sensor|Ignore|Ignore|(Trip/trip lock)|X|
|247|Pwr.card temp|Ignore|Ignore|(Trip/trip lock)|X|
|280|Emergency m ser-<br>vice warning|Ignore|Ignore|||
|281|Emcy OPR unex-<br>pected|Ignore|Ignore|||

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

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** After enabling the drive bypass function, the Safe Torque Off function (where included) does not comply with standard EN 954-1, Cat. 3 installations.

This parameter determines the circumstances that activate the drive bypass function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled|If in normal operation, the drive bypass function is activated under<br>the following conditions:|
|||l<br>If there is a trip lock or a trip.<br>l<br>After the number of reset attempts programmed in parameter<br>14-20 Reset Mode.|
|||l<br>If the bypass delay timer (parameter24-11 Drive Bypass Delay)<br>expires before reset attempts have been completed.|
|[2]|Enabled (Emergency M Only)||

### 24-11 Drive Bypass Delay Time

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 600 s|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|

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

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

This ramp time is used for acceleration while emergency mode is active.

### 24-41 Emergency Mode Ramp Down Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Changes during operation:**|True|

This ramp time is used for deceleration while emergency mode is active.

### 24-41 Emergency Mode Ramp Down Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Changes during operation:**|True|

This ramp time is used for deceleration while emergency mode is active.

### 24-42 Timeout for Emergency Mode Test

|**Default value:**|10 min|**Parameter type:**|Range, 1|- 60 min|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|70||
|**Data type:**|Uint8|**Change during operation:**|True||

A digital impulse triggers the emergency mode operation with stop on all alarms as option [2] Trip, all alarms/test in parameter 24-09 Emergency Mode Alarms Handling. This test impulse signal can only activate 1 test time period and the normal emergency mode operation takes over as soon as the test time ends, or it stops the test period if the emergency mode signal disappears. Only "normal high impulse" signals can trigger the test timer and test information is included in the LCP and status word, as emergency mode output "not operating as expected" is activated.

### 24-43 Emergency Mode Signal Operation

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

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
