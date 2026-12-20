# 5.14.8 13-9* User-defined Alerts and Readouts

Parameters in this group allow the configuration of application-specific triggers for triggering the drive to perform a certain action, show the status on the LCP, and represent it accordingly in parameter 13-97 Alert Alarm Word, parameter 13-98 Alert Warning Word, and parameter 13-99 Alert Status Word. In parameter 13-91 Alert Action, it is possible to select drive functionalities such as _info only_ , _stop_ , _running to max_ , and _force drive to trip_ .

Use the following parameters to configure the drive to show a message and perform an action when a specific event occurs:

- Parameter 13-90 Alert Trigger – the event that triggers the user-defined action and message.

- Parameter 13-91 Alert Action – the action that the drive performs when the event defined in parameter 13-90 Alert Trigger occurs.

- Parameter 13-92 Alert Text – the text that the drive shows in the display when the event defined in parameter 13-90 Alert Trigger occurs.

For example, consider the following use case: If there is an active signal on digital input 32, the drive shows the message _Valve 5 open_ and ramps down to a stop. To achieve this configuration, make the following settings:

- Parameter 13-90 Alert Trigger = [37] Digital input DI32.

- Parameter 13-91 Alert Action = [5] Stop & warning.

- Parameter 13-92 Alert Text = _Valve 5 open_ .

<span id="page-340"></span>

### Actions reflected in parameter 16-03 Status Word and alert parameters

When an action containing trip is selected and triggered, the drive trips, bit 3 in the basic status word is set, and the corresponding hex value is shown in parameter 13-97 Alert Alarm Word.

The alarm for _User Alert_ is logged as alarm value = 124 in parameter 15-30 Fault Log: Error Code, index [0]–[9].

When an action containing warning info is selected and triggered, bit 7 in the basic status word is set, and the corresponding hex value is shown in parameter 13-98 Alert Warning Word.

Other actions selected are not indicated in the basic status word, but the corresponding hex value is shown in parameter 13-99 Alert Status Word.

### Example of setting up digital inputs as triggers, actions, and readouts

Refer to the following table to understand the 3 examples in this section.

**Table 41: Example of Setting up Triggers, Actions, and Readouts**

|**ID**|**Name**|**Setup 1**|
|---|---|---|
|1390.0|Alert Trigger|[34] Digital input DI19|
|1390.1|Alert Trigger|[37] Digital input DI32|
|1390.2|Alert Trigger|[0] False|
|1390.3|Alert Trigger|[0] False|
|1390.4|Alert Trigger|[0] False|
|1390.5|Alert Trigger|[0] False|
|1390.6|Alert Trigger|[0] False|
|1390.7|Alert Trigger|[0] False|
|1390.8|Alert Trigger|[38] Digital input DI33|
|1390.9|Alert Trigger|[0] False|
|1391.0|Alert Action|[0] Info|
|1391.1|Alert Action|[1] Warning|
|1391.2|Alert Action|[0] Info|
|1391.3|Alert Action|[0] Info|
|1391.4|Alert Action|[0] Info|
|1391.5|Alert Action|[0] Info|
|1391.6|Alert Action|[0] Info|
|1391.7|Alert Action|[0] Info|
|1391.8|Alert Action|[12] Trip|
|1391.9|Alert Action|[0] Info|
|1392.0|Alert Text|Dig In 19|
|1392.1|Alert Text|Dig In 32|
|1392.2|Alert Text|User Alert|
|1392.3|Alert Text|User Alert|
|1392.4<br>1392.5|Alert Text<br>Alert Text|User Alert<br>User Alert|

<span id="page-341"></span>

**Table 41: Example of Setting up Triggers, Actions, and Readouts - (continued)**

|**ID**|**Name**|**Setup 1**|
|---|---|---|
|1392.6|Alert Text|User Alert|
|1392.7|Alert Text|User Alert|
|1392.8|Alert Text|Dig In 33|
|1392.9|Alert Text|User Alert|

**Example 1:** In parameter 13-90 Alert Trigger, index [0], DI19 is selected as trigger. The digital value is 0000 0001. The corresponding action, Info, is set in parameter 13-91 Alert Action, index [0] and is shown as 1 hex in parameter 13-99 Alert Status Word.

**Example 2:** In parameter 13-90 Alert Trigger, index [1], DI32 is selected as trigger. The digital value is 0000 0010. The corresponding action, Warning, is set in parameter 13-91 Alert Action, index [1] and is shown as 2 hex in parameter 13-98 Alert Warning Word.

**Example 3:** In parameter 13-90 Alert Trigger, index [8], DI33 is selected as trigger. The digital value is 0001 0000 0000. The corresponding action, Trip, is set in parameter 13-91 Alert Action, index [8] and is shown as 100 hex in parameter 13-97 Alert Alarm Word.

When 1 of the 3 digital inputs shown in this example is activated, the text shown in the LCP is the one defined in parameter 13-92 Alert Text, index [0], [1], and [8].

**NOTE:** The action setting of an active trigger cannot be changed. For example, if DI19 is selected as trigger and the input is high, the action cannot be changed from _Stop_ to _Jog_ .

### 13-90 Alert Trigger

|**Default value:**|[0] False|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the event that triggers the user-defined action and message.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|False||
|[1]|True||
|[18]|Reversing||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||

![](../../_img/p0341-12.png){width=702px}

<span id="page-342"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[50]|Comparator 4||
|[51]|Comparator 5||
|[60]|Logic rule 4||
|[61]|Logic rule 5||
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[90]|ECB drive mode||
|[91]|ECB bypass mode||
|[94]|RS flipflop 0||
|[95]|RS flipflop 1||
|[96]|RS flipflop 2||
|[97]|RS flipflop 3||
|[98]|RS flipflop 4||
|[99]|RS flipflop 5||
|[100]|RS flipflop 6||
|[101]|RS flipflop 7||
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic rule 6||
|[233]|Logic rule 7||
|[234]|Logic rule 8||
|[235]|Logic rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS flipflop 8||
|[239]|RS flipflop 9||

![](../../_img/p0342-02.png){width=701px}

<span id="page-343"></span>

### 13-91 Alert Action

|**Default value:**|[0] Info|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** For safety reasons, this parameter cannot be changed when there is an active alarm.

Select the action that the drive performs when the event defined in parameter 13-90 Alert Trigger occurs.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Info||
|[1]|Warning||
|[2]|Freeze output||
|[3]|Freeze output & warn||
|[4]|Stop||
|[5]|Stop & warning||
|[6]|Jogging||
|[7]|Jogging & warning||
|[8]|Max speed||
|[9]|Max speed & warn||
|[10]|Stop and trip||
|[11]|Stop and trip w manual reset||
|[12]|Trip||
|[13]|Trip w manual reset||
|[14]|Trip lock||

![](../../_img/p0343-06.png){width=362px}

### 13-92 Alert Text

|**Default value:**|Size related|**Parameter type:**|Array [10]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|True|

Enter the text that the drive shows in the display when the event defined in parameter 13-90 Alert Trigger occurs.

### 13-97 Alert Alarm Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the alarm word of a user-defined alarm in hex code.

<span id="page-344"></span>

### 13-98 Alert Warning Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|
|hows the warning<br>**3-99 Alert Statu**<br>**Default value:**|word of a user-defined alarm in hex code.<br>**s Word**<br>0|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows the warning word of a user-defined alarm in hex code.

### 13-99 Alert Status Word

Shows the status word of a user-defined alarm in hex code.
