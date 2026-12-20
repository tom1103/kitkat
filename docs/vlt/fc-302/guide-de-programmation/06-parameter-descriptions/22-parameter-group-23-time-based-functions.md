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

|**Default value:**|Size related|**Parameter type:**|Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|TimeOfDayWoDate|**Change during operation:**|True|

Sets the ON time for the desired action.

NOTE: The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down.

### 23-01 ON Action

|**Default value:**|[0] Disabled|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: For options [32] Set digital out A low–[43] Set digital out F high, see also parameter group 5-3* Digital Outputs and parameter group 5-4* Relays.

Select the action during ON time. See parameter 13-52 SL Controller Action for descriptions of the options.

<span id="page-601"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[0]*|Disabled|
|[1]|No action|
|[2]|Select set-up 1|
|[3]|Select set-up 2|
|[4]|Select set-up 3|
|[5]|Select set-up 4|
|[10]|Select preset ref 0|
|[11]|Select preset ref 1|
|[12]|Select preset ref 2|
|[13]|Select preset ref 3|
|[14]|Select preset ref 4|
|[15]|Select preset ref 5|
|[16]|Select preset ref 6|
|[17]|Select preset ref 7|
|[18]|Select ramp 1|
|[19]|Select ramp 2|
|[20]|Select ramp 3|
|[21]|Select ramp 4|
|[22]|Run|
|[23]|Run reverse|
|[24]|Stop|
|[25]|Qstop|
|[26]|Dcstop|
|[27]|Coast|
|[28]|Freeze output|
|[29]|Start timer 0|
|[30]|Start timer 1|
|[31]|Start timer 2|
|[32]|Set digital out A low|
|[33]|Set digital out B low|
|[34]|Set digital out C low|
|[35]|Set digital out D low|
|[36]|Set digital out E low|
|[37]|Set digital out F low|
|[38]|Set digital out A high|
|[39]|Set digital out B high|
|[40]|Set digital out C high|

<span id="page-602"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[41]|Set digital out D high||
|[42]|Set digital out E high||
|[43]|Set digital out F high||
|[60]|Reset counter A||
|[61]|Reset counter B||
|[62]|Counter A (up)||
|[63]|Counter A (down)||
|[64]|Counter B (up)||
|[65]|Counter B (down)||
|[70]|Start timer 3||
|[71]|Start timer 4||
|[72]|Start timer 5||
|[73]|Start timer 6||
|[74]|Start timer 7||
|[75]|Start timer 8||
|[76]|Start timer 9||
|[100]|Reset alarms||
|[120]|Start homing|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[121]|Stop homing||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[122]|Enable reference|NOTE:This option is only available in FC 302 with IMC software|
|||version 48.5X or newer.|
|[123]|Disable reference||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[124]|Relative position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[125]|Absolute position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[126]|Activate touch||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|

![](../_img/p0602-02.png){width=701px}

<span id="page-603"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[127]|Deactivte touch|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[128]|Target inverse|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[129]|Target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[130]|Act. speed mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[131]|Deact. speed mode|NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|

### 23-02 OFF Time

|**Default value:**|Size related|**Parameter type:**|Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|TimeOfDayWoDate|**Change during operation:**|True|

Sets the OFF time for the desired action.

NOTE: The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down.

### 23-03 OFF Action

|**Default value:**|[1] No action|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the action during OFF time. See parameter 13-52 SL Controller Action for descriptions of the options.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|No action||
|[2]|Select set-up 1||
|[3]|Select set-up 2||
|[4]|Select set-up 3||
|[5]|Select set-up 4||
|[10]|Select preset ref 0||

<span id="page-604"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[11]|Select preset ref 1||
|[12]|Select preset ref 2||
|[13]|Select preset ref 3||
|[14]|Select preset ref 4||
|[15]|Select preset ref 5||
|[16]|Select preset ref 6||
|[17]|Select preset ref 7||
|[18]|Select ramp 1||
|[19]|Select ramp 2||
|[20]|Select ramp 3||
|[21]|Select ramp 4||
|[22]|Run||
|[23]|Run reverse||
|[24]|Stop||
|[25]|Qstop||
|[26]|Dcstop||
|[27]|Coast||
|[28]|Freeze output||
|[29]|Start timer 0||
|[30]|Start timer 1||
|[31]|Start timer 2||
|[32]|Set digital out A low||
|[33]|Set digital out B low||
|[34]|Set digital out C low||
|[35]|Set digital out D low||
|[36]|Set digital out E low||
|[37]|Set digital out F low||
|[38]|Set digital out A high||
|[39]|Set digital out B high||
|[40]|Set digital out C high||
|[41]|Set digital out D high||
|[42]|Set digital out E high||
|[43]|Set digital out F high||
|[60]|Reset counter A||
|[61]|Reset counter B||
|[62]|Counter A (up)||
|[63]|Counter A (down)||

<span id="page-605"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[64]|Counter B (up)||
|[65]|Counter B (down)||
|[70]|Start timer 3||
|[71]|Start timer 4||
|[72]|Start timer 5||
|[73]|Start timer 6||
|[74]|Start timer 7||
|[75]|Start timer 8||
|[76]|Start timer 9||
|[100]|Reset alarms||
|[120]|Start homing||
|[121]|Stop homing||
|[122]|Enable reference||
|[123]|Disable reference||
|[124]|Relative position||
|[125]|Absolute position||
|[126]|Activate touch||
|[127]|Deactivate touch||
|[128]|Target inverse||
|[129]|Target||
|[130]|Act. speed mode||
|[131]|Deact. speed mode||

### 23-04 Occurrence

|**Default value:**|[0] All days|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select which days the timed action applies to. Specify working/non-working days in:

- Parameter 0-81 Working Days.

- Parameter 0-82 Additional Working Days.

- Parameter 0-83 Additional Non-Working Days _._

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|All days||
|[1]|Working days||
|[2]|Non-working days||
|[3]|Monday||

![](../_img/p0605-09.png){width=720px}

<span id="page-606"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4]|Tuesday||
|[5]|Wednesday||
|[6]|Thursday||
|[7]|Friday||
|[8]|Saturday||
|[9]|Sunday||
|[10]|Day 1 of month||
|[11]|Day 2 of month||
|[12]|Day 3 of month||
|[13]|Day 4 of month||
|[14]|Day 5 of month||
|[15]|Day 6 of month||
|[16]|Day 7 of month||
|[17]|Day 8 of month||
|[18]|Day 9 of month||
|[19]|Day 10 of month||
|[20]|Day 11 of month||
|[21]|Day 12 of month||
|[22]|Day 13 of month||
|[23]|Day 14 of month||
|[24]|Day 15 of month||
|[25]|Day 16 of month||
|[26]|Day 17 of month||
|[27]|Day 18 of month||
|[28]|Day 19 of month||
|[29]|Day 20 of month||
|[30]|Day 21 of month||
|[31]|Day 22 of month||
|[32]|Day 23 of month||
|[33]|Day 24 of month||
|[34]|Day 25 of month||
|[35]|Day 26 of month||
|[36]|Day 27 of month||
|[37]|Day 28 of month||
|[38]|Day 29 of month||
|[39]|Day 30 of month||
|[40]|Day 31 of month||

<span id="page-607"></span>

## 6.22.2 23-0* Timed Actions Settings

### 23-08 Timed Actions Mode

|**Default value:**|[0] Timed actions auto|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enable and disable automatic timed actions.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Timed actions auto|Enable timed actions.|
|[1]|Timed actions disabled|Disable timed actions, normal operation according to control|
|||commands.|
|[2]|Constant on actions|Disable timed actions. Constant on actions are activated.|
|[3]|Constant off actions|Disable timed actions. Constant off actions are activated.|

### 23-09 Timed Actions Reactivation

|**Default value:**|[1] Enabled|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled|After an update of:<br>l<br>power cycling<br>l<br>setting date<br>l<br>time<br>l<br>change of summertime<br>l<br>change of Hand Auto mode<br>l<br>change of Constant On and Off<br>l<br>setup change where all activated ON actions are overridden to<br>OFF actions until passing the next time for an ON action. Any<br>OFF actions remain unchanged.|
|[1]*|Enabled|After an update of time/condition On and OFF actions are<br>immediately set to the actual time programming of ON and OFF<br>actions.|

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

|**Default value:**|[1] Motor bearings|**Parameter type:**|Option, Array [6]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Array with 20 elements shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [◄], [►], [▲], and [▼]. Select the item to be associated with the preventive maintenance event.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|Motor bearings||
|[11]|Drive cooling fan||
|[12]|System health check||
|[13]|Warranty||
|[14]|Mech brake||
|[20]|Maintenance text 0||
|[21]|Maintenance text 1||
|[22]|Maintenance text 2||

<span id="page-610"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[23]|Maintenance text 3|||
|[24]|Maintenance text 4|||
|[25]|Maintenance text 5|||
|[26]|Service log full|||
|3-11 Maintenan<br>**Default value:**|ce Action<br>[1] Lubricate|**Parameter type:**|Option, Array [6]|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 23-11 Maintenance Action

Select the action to be associated with the preventive maintenance event.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|Lubricate||
|[2]|Clean||
|[3]|Replace||
|[4]|Inspect/check||
|[5]|Overhaul||
|[6]|Renew||
|[7]|Check||
|[20]|Maintenance text 0||
|[21]|Maintenance text 1||
|[22]|Maintenance text 2||
|[23]|Maintenance text 3||
|[24]|Maintenance text 4||
|[25]|Maintenance text 5||
|[28]|Clear logs||

### 23-12 Maintenance Base

|**Default value:**|–|**Parameter type:**|Option, Array [6]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the time base to be associated with the preventive maintenance event.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|Disables the preventive maintenance event.|
|[1]|Running hours|The number of hours the motor has run. Running hours are not<br>reset at power-on. Specify the maintenance time interval in<br>parameter23-13 Maintenance Interval.|

![](../_img/p0610-09.png){width=701px}

<span id="page-611"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Operating hours|The number of hours the drive has run. Operating hours are<br>not reset at power-on. Specify the maintenance time interval in<br>parameter23-13 Maintenance Interval.|
|[3]|Date & time|Uses the internal clock. Specify the date and time of the next<br>maintenance occurrence in parameter23-14 Maintenance Date<br>and Time.|
|[4]|No of counts||

### 23-13 Maintenance Interval

|**Default value:**|1|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the interval associated with the current preventive maintenance event. This parameter is only used if [1] Running Hours or [2] Operating Hours is selected in parameter 23-12 Maintenance Base. The timer is reset in parameter 23-15 Reset Maintenance Word.

### 23-14 Maintenance Date and Time

|**Default value:**|Size related|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Set the date and time for the next maintenance occurrence if the preventive maintenance event is based on date/time. Date format depends on the setting in parameter 0-71 Date Format while the time format depends on the setting in parameter 0-72 Time Format.

NOTE: The drive has no back-up of the clock function. The set date/time is reset to default (2000-01-01 00:00) after a power-down. In parameter 0-79 Clock Fault, it is possible to program a warning if the clock has not been set properly, for example after a power-down. Set the time at least 1 hour later than actual time.

NOTE: When mounting a VLT® Analog I/O option MCB 109 option card, a battery back-up of the date and time is included.

## 6.22.4 23-1* Maintenance Reset

### 23-15 Reset Maintenance Word

|**Default value:**|[0] Do not reset|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion inde:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: When messages are reset, maintenance item, action, and maintenance date/time are not canceled. Parameter 23-12 Maintenance Time Base is set to [0] Disabled.

<span id="page-612"></span>

Set this parameter to [1] Do reset to reset the maintenance word in parameter 16-96 Maintenance Word and reset the message shown in the LCP. This parameter changes back to [0] Do not reset when pressing [ _OK_ ].

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Do not reset||
|[1]|Do reset||

### 23-16 Maintenance Text

|**Default value:**|0|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|True|

6 individual texts (Maintenance Text 0...Maintenance Text 5) can be written for use in either parameter 23-10 Maintenance Item or parameter 23-11 Maintenance Action. The text is written according to the guidelines in parameter 0-37 Display Text 1.

### 23-18 Reset Mechanical Brake Counter

|**Default value:**|[0] Do not reset|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Do not reset|Select this option to disable the reset of the mechanical brake<br>counter.|
|[1]|Do reset|Select this option to enable the reset of the mechanical brake<br>counter. After resetting the mechanical brake counter, the<br>parameter is set to[0] Do not reset, which is the default option.|
