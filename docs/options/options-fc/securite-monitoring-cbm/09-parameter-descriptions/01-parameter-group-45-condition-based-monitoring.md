# 9.1 Parameter Group 45- Condition Based Monitoring

## 9.1.1 45-0* Cockpit: Monitor

Use this parameter group to enable condition-based monitoring, define units, baseline computation, input sources, view baseline status, and progress.

#### 45-00 Function

|**Default value:**|–|**Parameter type:**|Option, Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Set the notification level and enable monitoring of the drive.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off|Notification is disabled.|
|[1]|Warning|Warning notifications are triggered.|
|[2]|Alarm & warning|Both alarm and warning notifications are triggered.|

**Table 25: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-00.0|Select the required option to enable stator winding monitoring.|
|45-00.1|Select the required option to enable load envelope.|
|45-00.2|Select the required option to enable sensor 1 vibration.|
|45-00.3|Select the required option to enable sensor 2 vibration.|
|45-00.4|Select the required option to enable sensor 3 vibration.|
|45-00.5|Select the required option to enable sensor 4 vibration.|
|45-00.6|Select the required option to enable cavitation monitoring.|

#### 45-01 Status

|**Default value:**|[0] Off|**Parameter type:**|Readout, Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

The parameter shows the status of the monitor function, also when it is pending baseline completion.

|**Index**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Status is disabled.|
|[1]|On|Shows current monitoring status.|
|[2]|Waiting for baseline|Baseline computation is in progress.|
|[3]|On - while baseline|Monitoring of cavitation is active during the online baseline,|
|||based on earlier thresholds.|

![](../_img/p0063-15.png){width=702px}

<span id="page-64"></span>

|**Index**|**Name**|**Description**|
|---|---|---|
|[4]|Hold - speed fluctuation|Due to fluctuation in pump speed, cavitation monitoring is put<br>on hold to avoid false-positive warnings of cavitation. After the<br>fluctuation disappears, the monitoring resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason<br>for the fluctuation.<br>Alternatively, increase the value of parameter45-83.1 Speed<br>Fluctuation Limitsto a proper level.|
|[5]|Hold - load fluctuation|Due to fluctuation in pump loading, cavitation monitoring is put<br>on hold to avoid false-positive warnings of cavitation. After the<br>fluctuation disappears, the monitoring resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason<br>for the fluctuation.<br>Alternatively, increase the value of parameter45-83.2 Load<br>Fluctuation Limitsto a proper level.|
|[6]|Hold - grid fluctuation|Due to fluctuation in magnitude of the power supply frequency,<br>cavitation monitoring is put on hold to avoid false-positive<br>warnings of cavitation. After the fluctuation disappears, the<br>monitoring resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason<br>for fluctuation and address the issue.<br>Alternatively, increase the value of parameter45-83.3 Grid<br>Fluctuation Limitsto a proper level.|
|[7]|Hold - load+speed fluctuation|Due to concurrent fluctuations of both pump speed and loading<br>conditions, cavitation monitoring is put on hold to avoid false-<br>positive warnings of cavitation. After the fluctuations end, the<br>monitoring resumes.<br>Resolution: Wait for the fluctuations to end, investigate the<br>reasons for the fluctuations and address the issue.<br>Alternatively, increase the values of parameter45-83.1 Speed<br>Fluctuation Limitsand/or parameter45-83.2 Load Fluctuation<br>Limitsto proper levels.|
|[8]|Hold - grid+load fluctuation|Due to concurrent fluctuations of both pump loading condition<br>and power supply, cavitation monitoring is put on hold to avoid<br>false-positive warnings of cavitation. After the fluctuations end,<br>the monitoring resumes.<br>Resolution: Wait for the fluctuations to end, investigate the<br>reasons for the fluctuations and address the issue.<br>Alternatively, increase the values of parameter45-83.2 Load<br>Fluctuation Limitsand/or parameter45-83.3 Grid Fluctuation<br>Limitsto proper levels.|

<span id="page-65"></span>

|**Index**|**Name**|**Description**|
|---|---|---|
|[9]|Hold - grid+speed fluctuation|Due to concurrent fluctuations of both pump speed and power<br>supply, cavitation monitoring is put on hold to avoid false-positive<br>warnings of cavitation. After the fluctuations end, the monitoring<br>resumes.<br>Resolution: Wait for the fluctuations to disappear, investigate the<br>reasons for the fluctuations and address the issue.<br>Alternatively, increase the values of parameter45-83.1 Speed<br>Fluctuation Limitsand/or parameter45-83.3 Grid Fluctuation<br>Limitsto proper levels.|
|[10]|Hold - grid+load+speed fluct.|Due to concurrent fluctuations of both pump speed, loading<br>condition, and power supply, cavitation monitoring is put on<br>hold to avoid false-positive warnings of cavitation. After the<br>fluctuations end, the monitoring resumes.<br>Resolution: Wait for the fluctuations to end, investigate the reason<br>for the fluctuations and address the issue.<br>Alternatively, increase the value of parameter45-83.1 Speed<br>Fluctuation Limits, parameter45-83.2 Load Fluctuation Limits,<br>and/or parameter45-83.3 Grid Fluctuation Limitsto proper levels.|
|[11]|Hold - switching freq. transient|Due to fluctuation of the switching frequency of the drive,<br>cavitation monitoring is put on hold to avoid false-positive<br>warnings of cavitation. After the fluctuation disappears, the<br>monitoring resumes.<br>Wait for the fluctuation to end, investigate the reason for the<br>fluctuation and address the issue.|
|[12]|Hold - DC bus transient|Due to fluctuation in the DC-link voltage of the drive, cavitation<br>monitoring is put on hold to avoid false-positive warnings of<br>cavitation. After the fluctuation disappears, the monitoring<br>resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason<br>for the fluctuation.<br>Alternatively, increase the values of parameter45-83.1 Speed<br>Fluctuation Limits, parameter45-83.2 Load Fluctuation Limits,<br>and/or parameter45-83.3 Grid Fluctuation Limitsto proper levels.|
|[13]|Hold - Sig. gain modified|Cavitation monitoring is disabled as parameter45-81 Signature<br>Gainis modified, and the value is now different from the one used<br>during baseline.<br>Another possibility is attempting to start cavitation monitoring<br>without having a valid baseline.<br>Resolution: Change the gain to the same value as used during<br>baseline.|
|||Alternatively, run a new baseline with the new gain value.|
|[14]|Hold - Filter TC modified|Cavitation monitoring is disabled as parameter45-82 Filter Time<br>Constantis modified, and the value is now different from the one<br>used during baseline.<br>Resolution: Change the filter time constant to the same value as<br>used during baseline.<br>Alternatively, run a new baseline with the new filter time constant<br>value.|

![](../_img/p0065-02.png){width=702px}

<span id="page-66"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-01.0|Select the required option to view the status of the stator winding monitoring.|
|45-01.1|Select the required option to view the status of load envelope.|
|45-01.2|Select the required option to view the status of sensor 1 vibration.|
|45-01.3|Select the required option to view the status of sensor 2 vibration.|
|45-01.4|Select the required option to view the status of sensor 3 vibration.|
|45-01.5|Select the required option to view the status of sensor 4 vibration.|
|45-01.6|Select the required option to view the status of the cavitation function.|

#### 45-02 Start Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter shows at which date and time the monitoring function was started.

**Table 27: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-02.0|View the timestamp for starting the stator winding monitoring.|
|45-02.1|View the timestamp for starting the load envelope monitoring.|
|45-02.2|View the timestamp for starting the sensor 1 vibration monitoring.|
|45-02.3|View the timestamp for starting the sensor 2 vibration monitoring.|
|45-02.4|View the timestamp for starting the sensor 3 vibration monitoring.|
|45-02.5|View the timestamp for starting the sensor 4 vibration monitoring.|
|45-02.6|View the timestamp for starting the cavitation monitoring.|

#### 45-03 Stop Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter shows at which date and time the monitoring function was stopped.

**Table 28: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-03.0|View the timestamp for stopping the stator winding monitoring.|
|45-03.1|View the timestamp for stopping the load envelope monitoring.|
|45-03.2|View the timestamp for stopping the sensor 1 vibration monitoring.|
|45-03.3|View the timestamp for stopping the sensor 2 vibration monitoring.|
|45-03.4|View the timestamp for stopping the sensor 3 vibration monitoring.|

<span id="page-67"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-03.5|View the timestamp for stopping the sensor 4 vibration monitoring.|
|45-03.6|View the timestamp for stopping the cavitation monitoring.|

#### 45-09 Readout Setting

|**Default value:**|[0] Actual|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|et the readout sett<br>**Option**|ing.<br>**Name**|**Description**||
|[0]*|Actual|||
|[1]|Actual rel. To S1 High|||
|[2]|Actual rel. To S2 High|||
|[3]|Actual rel. To Alarm High|||
|[4]|Actual rel. To S1 Low (Only For Load)|||
|[5]|Actual rel. To S2 Low (Only For Load)|||
|[6]|Actual rel. To Alarm Low (Only For Load)|||
|[7]|Actual rel. to Act.B.Mean|||
|[8]|Actual rel. to Prev.B.Mean|||

Set the readout setting.

**Table 29: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-09.0|Select the readout setting for stator winding monitoring.|
|45-09.1|Select the readout setting for load envelope monitoring.|
|45-09.2|Select the readout setting for sensor 1 vibration monitoring.|
|45-09.3|Select the readout setting for sensor 2 vibration monitoring.|
|45-09.4|Select the readout setting for sensor 3 vibration monitoring.|
|45-09.5|Select the readout setting for sensor 4 vibration monitoring.|
|45-09.6|Select the readout setting for cavitation monitoring|

## 9.1.2 45-1* Cockpit: Actl Status

Use the parameters in this group to compare the actual monitor values to all thresholds at the current motor output speed.

#### 45-10 Alarm High Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The parameter shows the maximum threshold limit. The drive triggers a notification when threshold limit is exceeded.

<span id="page-68"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-10.0|Actual status of stator winding|
|45-10.1|Actual status of stator resonance active|
|45-10.2|Actual status of stator resonance load|
|45-10.3|Actual status of load envelope|
|45-10.4|Actual status of sensor 1 vibration|
|45-10.5|Actual status of sensor 2 vibration|
|45-10.6|Actual status of sensor 3 vibration|
|45-10.7|Actual status of sensor 4 vibration|
|45-10.8|Actual status of cavitation|

#### 45-11 Warning S2 High Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The parameter shows the maximum threshold limit for warning stage 2 for the index. The drive triggers a warning notification when threshold limit is exceeded.

**Table 31: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-11.0|Actual status of stator winding|
|45-11.1|Actual status of stator resonance active|
|45-11.2|Actual status of stator resonance load|
|45-11.3|Actual status of load envelope|
|45-11.4|Actual status of sensor 1 vibration|
|45-11.5|Actual status of sensor 2 vibration|
|45-11.6|Actual status of sensor 3 vibration|
|45-11.7|Actual status of sensor 4 vibration|
|45-11.8|Actual status of cavitation|

#### 45-12 Warning S1 High Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The parameter shows the maximum threshold limit for warning stage 1 in the parameter index. The drive triggers a warning notification when threshold limit is exceeded. Entering a value in the parameter indicates a user specified threshold limit.

<span id="page-69"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-12.0|Actual status of stator winding|
|45-12.1|Actual status of stator resonance active|
|45-12.2|Actual status of stator resonance load|
|45-12.3|Actual status of load envelope|
|45-12.4|Actual status of sensor 1 vibration|
|45-12.5|Actual status of sensor 2 vibration|
|45-12.6|Actual status of sensor 3 vibration|
|45-12.7|Actual status of sensor 4 vibration|
|45-12.8|Actual status of cavitation|

#### 45-13 Actual Monitor Value

|**Default value:**|0%|**Parameter type:**|Readout, Array [9]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the current value of selected signal.

**Table 33: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-13.0|Actual status of stator winding|
|45-13.1|Actual status of stator resonance active|
|45-13.2|Actual status of stator resoance load|
|45-13.3|Actual status of load envelope|
|45-13.4|Actual status of sensor 1 vibration|
|45-13.5|Actual status of sensor 2 vibration|
|45-13.6|Actual status of sensor 3 vibration|
|45-13.7|Actual status of sensor 4 vibration|
|45-13.8|Actual status of cavitation|

#### 45-14 Warning S1 Low Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The parameter shows the minimum threshold limit for warning stage 1 notification in the parameter index. The drive triggers a notification when the actual monitoring value falls below the minimum threshold limit.

<span id="page-70"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-14.0|Actual status of stator winding|
|45-14.1|Actual status of stator resonance active|
|45-14.2|Actual status of stator resonance load|
|45-14.3|Actual status of load envelope|
|45-14.4|Actual status of sensor 1 vibration|
|45-14.5|Actual status of sensor 2 vibration|
|45-14.6|Actual status of sensor 3 vibration|
|45-14.7|Actual status of sensor 4 vibration|

#### 45-15 Warning S2 Low Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The parameter shows the minimum threshold limit for warning stage 2 notification in the parameter index. The drive triggers a warning stage 2 notification when the actual monitoring value falls below the threshold limit specified in the parameter.

**Table 35: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-15.0|Actual status of stator winding|
|45-15.1|Actual status of stator resonance active|
|45-15.2|Actual status of stator winding load|
|45-15.3|Actual status of load envelope|
|45-15.4|Actual status of sensor 1 vibration|
|45-15.5|Actual status of sensor 2 vibration|
|45-15.6|Actual status of sensor 3 vibration|
|45-15.7|Actual status of sensor 4 vibration|

#### 45-16 Alarm Low Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

The parameter shows the minimum threshold limit in the parameter index. The drive triggers an alarm notification when the actual value falls below the minimum threshold limit.

**Table 36: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-16.0|Actual status of stator winding|
|45-16.1|Actual status of stator resonance active|

<span id="page-71"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-16.2|Actual status of stator resonance load|
|45-16.3|Actual status of load envelope|
|45-16.4|Actual status of sensor 1 vibration|
|45-16.5|Actual status of sensor 2 vibration|
|45-16.6|Actual status of sensor 3 vibration|
|45-16.7|Actual status of sensor 4 vibration|

## 9.1.3 45-2* Baseline Settings

Use the parameters in this group to configure how to capture baseline data.

#### 45-20 Type

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use the parameter to select type of baseline computation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Baseline computation type is not set.|
|[1]|Baseline Run|Select the option when the application can operate from<br>minimum to maximum speed in one sweep. On enabling this<br>option, the condition-based monitoring function sets speed<br>points. On completion of baseline computation, the motor is<br>ramped down to 0. The option can only operate when Hand On<br>mode is set via control panel.|
|[2]|Online Baseline|Select the option in applications where baseline run cannot<br>be utilized. In this type of baseline computation, the drive is<br>controlled by the application baseline and speed points are<br>recorded and saved during the duration specified in parameter<br>45-24 Duration. The option can only operate when Auto-on mode<br>is set via control panel.|

#### 45-21 Status

|**Default value:**|[0] Not started|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows the current status of baseline capturing. The baseline must be completed before enabling any monitoring functions.

|**Index**|**Name**|
|---|---|
|[0]*|Not started|
|[1]|Baseline run running|

![](../_img/p0071-13.png){width=701px}

<span id="page-72"></span>

|**Index**|**Name**|
|---|---|
|[2]|Online baseline running|
|[3]|Baseline completed|
|[4]|Baseline failed|
|[5]|Online inadequate data|

![](../_img/p0072-02.png){width=532px}

#### 45-22 Progress

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Shows the progress of baseline computation. 0% indicates that the baseline computation is not started, and 100% indicates that baseline computation is completed.

#### 45-23 Baseline Result Info

|**Default value:**|[0] None|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The parameter shows the status of the baseline result, that is, showing the reasons for failure or inadequate data at baseline run an online baseline.

|**Index**|**Name**|
|---|---|
|[0]*|None|
|[1]|Baseline run OFF|
|[2]|Reverse direction|
|[3]|Speed limit exceeded|
|[4]|Speed diff low|
|[5]|Step ramp timeout|
|[6]|Stator supply imbalance|
|[7]|Online baseline OFF|
|[8]|Online baseline count limit|
|[9]|Not allowed - motor running|

![](../_img/p0072-10.png){width=532px}

#### 45-24 Duration

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select a suitable duration for baseline computation. If a value is not selected, by default, the system considers 2 minutes for baseline run and 1 hour for online baseline.

<span id="page-73"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|1 min||
|[1]|2 mins||
|[3]|4 mins||
|[6]|10 mins||
|[9]|30 mins||
|[13]|1 hour||
|[16]|2 hours||
|[19]|4 hours||
|[23]|8 hours||
|[27]|1 day||
|[30]|2 days||
|[33]|5 days||
|[36]|1 week||
|[40]|2 weeks||
|[43]|1 month||
|[46]|2 months||
|[49]|4 months||
|[52]|6 months||

![](../_img/p0073-02.png){width=362px}

#### 45-25 Online Speed Band

|**Default value:**|5%|**Parameter type:**|Range, 0 - 5%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter to define a window to capture the baseline data for different speed points when the speed of drive is within the specified band percentage. Setting the parameter increases a chance to capture all speed points in online baseline mode.

#### 45-26 Min. Speed

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 35700 [RPM]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Use this parameter to set the minimum speed of the drive to begin condition-based monitoring functions. Ensure to set a value which exceeds the minimum speed limit of motor. The minimum limit of motor speed corresponds to the setting in parameter 4-11 Motor Speed Low Limit [RPM]. For more information, refer to the drive-specific programming guide.

#### 45-27 Max. Speed

|**Default value:**|Size related|**Parameter type:**|Range, 100 - 35700 [RPM]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-74"></span>

Use this parameter to set the maximum speed of the drive for condition-based monitoring functions. Setting the minimum and maximum speed defines the speed range for condition-based monitoring functions to perform effectively. Ensure to set a value which does not exceed the maximum limit of motor speed. The maximum limit of motor speed corresponds to the setting in parameter 4-13 Motor Speed High Limit [RPM]. For more information, refer to the drive-specific programming guide.

#### 45-28 Speed Points

|**Default value:**|Size related|**Parameter type:**|Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the baseline speed points calculated within the range defined in parameter 45-26 Min. Speed and parameter 45-27 Max. speed.

## 9.1.4 45-3* Threshold Config.

#### 45-30 Baseline Statistics

|**Default value:**|[3] Mean ± 3 standard deviation|**Parameter type:**|Option, Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the type of baseline statistical data for visualizing calculated threshold limits for each parameter index. The calculated threshold is used for monitoring purposes.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]|Mean|Average of the baseline data is shown.|
|[2]|Maximum/minimum|Maximum and minimum of the baseline data is shown.|
|[3]*|Mean +/- 3 standard deviation|Mean and +/-3 standard deviations of the baseline data is shown.|

**Table 37: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-30.0|Threshold configuration of stator winding|
|45-30.1|Threshold configuration of load envelope|
|45-30.2|Threshold configuration of sensor 1 vibration|
|45-30.3|Threshold configuration of sensor 2 vibration|
|45-30.4|Threshold configuration of sensor 3 vibration|
|45-30.5|Threshold configuration of sensor 4 vibration|
|45-30.6|Threshold configuration of cavitation|

#### 45-31 Warning Mode

|**Default value:**|[1] Offset|**Parameter type:**|Option, Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select a mode to define threshold limit for warnings.

<span id="page-75"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Absolute|Absolute value is considered as threshold limit.|
|[1]*|Offset|Calculates threshold as a sum of the computed baseline data and|
|||the offset values.|
|[2]|Factor|Calculates threshold as baseline data x factor.|

The values can be specified in parameter 45-34 Warning S2 High, parameter 45-35 Warning S1 High, parameter 45-36 Warning S1 Low, and parameter 45-37 Warning S2 Low. For example, if selecting [0] Absolute, a warning S2 low value of 200, and a warning S1 high value of 300, the threshold limit for warning stage 2 ranges from 200–300.

**Table 38: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-31.0|Threshold configuration of stator winding|
|45-31.1|Threshold configuration of load envelope|
|45-31.2|Threshold configuration of sensor 1 vibration|
|45-31.3|Threshold configuration of sensor 2 vibration|
|45-31.4|Threshold configuration of sensor 3 vibration|
|45-31.5|Threshold configuration of sensor 4 vibration|
|45-31.6|Threshold configuration of cavitation|

#### 45-32 Alarm Mode

|**Default value:**|–|**Parameter type:**|Option, Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select a mode to define the threshold limits for alarms.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Absolute|Absolute value is considered as threshold.|
|[1]|Offset|Calculates threshold as a sum of the computed baseline data and|
|||the offset values.|
|[2]|Factor|Calculates threshold as baseline data * factor.|

The values can be specified in parameter 45-33 Alarm High and parameter 45-38 Alarm Low. For example, if selecting [0] Absolute, setting an alarm low value of 200, and an alarm high value of 300, the threshold limit for alarms ranges from 200 to 300.

**Table 39: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-32.0|Threshold configuration of stator winding|
|45-32.1|Threshold configuration of load envelope|
|45-32.2|Threshold configuration sensor 1 vibration|
|45-32.3|Threshold configuration of sensor 2 vibration|
|45-32.4|Threshold configuration of sensor 3 vibration|

<span id="page-76"></span>

|**Parameter ID**||**Description**||
|---|---|---|---|
|45-32.5||Threshold configuration of sensor 4 vibration||
|45-32.6<br>**5-33 Alarm High**||Threshold configuration of cavitation||
|**Default value:**|Size related|**Parameter type:**|Array [7]|
|**Setup:**|All setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

## 45-33 Alarm High

Type the threshold value for high alarm notification. Based on the type of alarm mode selected by the user, a high alarm threshold is calculated.

**Table 40: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-33.0|Threshold configuration of stator winding|
|45-33.1|Threshold configuration of load envelope|
|45-33.2|Threshold configuration of sensor 1 vibration|
|45-33.3|Threshold configuration of sensor 2 vibration|
|45-33.4|Threshold configuration of sensor 3 vibration|
|45-33.5|Threshold configuration of sensor 4 vibration|
|45-33.6|Threshold configuration of cavitation|

## 45-34 Warning S2 High

|**Default value:**|Size related|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during option:**|True|

Type the threshold value for computing a warning S2 high notification. Based on the type of warning mode selected by the user, a warning S2 high threshold is calculated.

**Table 41: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-34.0|Threshold configuration of stator winding|
|45-34.1|Threshold configuration of load envelope|
|45-34.2|Threshold configuration of sensor 1 vibration|
|45-34.3|Threshold configuration of sensor 2 vibration|
|45-34.4|Threshold configuration of sensor 3 vibration|
|45-34.5|Threshold configuration of sensor 4 vibration|
|45-34.6|Threshold configuration of cavitation|

<span id="page-77"></span>

## 45-35 Warning S1 High

|**Default value:**|Size related|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Type the threshold value for computing a warning S1 high notification. Based on the type of warning mode selected by the user, a warning S1 high threshold is calculated.

**Table 42: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-35.0|Threshold configuration of stator winding|
|45-35.1|Threshold configuration of load envelope|
|45-35.2|Threshold configuration of sensor 1 vibration|
|45-35.3|Threshold configuration of sensor 2 vibration|
|45-35.4|Threshold configuration of sensor 3 vibration|
|45-35.5|Threshold configuration of sensor 4 vibration|
|45-35.6|Threshold configuration of cavitation|

## 45-36 Warning S1 Low

|**Default value:**|Size related|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Type the threshold value for computing a warning S1 low notification. Based on the type of warning mode selected by the user, a warning S1 low threshold is calculated.

**Table 43: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-36.0|Threshold configuration of stator winding|
|45-36.1|Threshold configuration of load envelope|
|45-36.2|Threshold configuration of sensor 1 vibration|
|45-36.3|Threshold configuration of sensor 2 vibration|
|45-36.4|Threshold configuration of sensor 3 vibration|
|45-36.5|Threshold configuration of sensor 4 vibration|

## 45-37 Warning S2 Low

|**Default value:**|Size related|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Type the threshold value for computing a warning S2 low notification. Based on the type of warning mode selected by the user, a warning S2 low threshold is calculated.

<span id="page-78"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-37.0|Threshold configuration of stator winding|
|45-37.1|Threshold configuration of load envelope|
|45-37.2|Threshold configuration of sensor 1 vibration|
|45-37.3|Threshold configuration of sensor 2 vibration|
|45-37.4|Threshold configuration of sensor 3 vibration|
|45-37.5|Threshold configuration of sensor 4 vibration|

## 45-38 Alarm Low

|**Default value:**|Size related|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Type the threshold value for computing a low alarm notification. Based on the type of alarm mode selected, a low alarm threshold is calculated.

**Table 45: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-38.0|Threshold configuration of stator winding|
|45-38.1|Threshold configuration of load envelope|
|45-38.2|Threshold configuration of sensor 1 vibration|
|45-38.3|Threshold configuration of sensor 2 vibration|
|45-38.4|Threshold configuration of sensor 3 vibration|
|45-38.5|Threshold configuration of sensor 4 vibration|

## 45-39 Online Baseline Counter

|**Default value:**|2|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Type the minutes during which monitoring values are captured for a speed point during baseline generation. Speed points are captured for different types of condition-based monitoring during the minutes specified in this parameter.

**Table 46: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-39.0|Threshold configuration of stator winding|
|45-39.1|Threshold configuration of load envelope|
|45-39.2|Threshold configuration of sensor 1 vibration|
|45-39.3|Threshold configuration of sensor 2 vibration|
|45-39.4|Threshold configuration of sensor 3 vibration|

<span id="page-79"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-39.5|Threshold configuration of sensor 4 vibration|
|45-39.6|Threshold configuration of cavitation|

## 45-40 Extend Factor

|**Default value:**|1.00f|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

In this parameter, consider the extended factor required for setting the extended threshold generation via parameter 45-45 Threshold Generation.

**Table 47: Parameter Index**

|**Parameter ID**|**Description**|
|---|---|
|45-40.0|Threshold configuration of stator winding|
|45-40.1|Threshold configuration of load envelope|
|45.40.2|Threshold configuration of sensor 1 vibration|
|45.40.3|Threshold configuration of sensor 2 vibration|
|45-40.4|Threshold configuration of sensor 3 vibration|
|45-40.5|Threshold configuration of sensor 4 vibration|
|45-40.6|Threshold configuration of cavitation|

## 9.1.5 45-4* Threshold Generation

The parameters in this parameter group support the generation of the CBM thresholds.

## 45-45 Threshold Generation

|**Default value:**|[0] Off|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Off|Not applicable.|
|[1]|Generate now|Based on the selections, generate threshold for all functions from<br>actual baseline data.|
|[2]|Auto generate|Not applicable.|
|[3]|Generate now - previous|Based on the selections, generate threshold for all functions from<br>previous baseline data.|
|[4]|Gen. now - stator|Based on the selections, generate threshold for stator from actual<br>baseline data.|
|[5]|Gen. now - load|Based on the selections, generate threshold for the load from<br>actual baseline data.|

![](../_img/p0079-12.png){width=702px}

<span id="page-80"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[6]|Gen. now - sensor 1|Based on the selections, generate threshold for sensor 1 from<br>actual baseline data.|
|[7]|Gen. now - sensor 2|Based on the selections, generate threshold for sensor 2 from<br>actual baseline data.|
|[8]|Gen. now - sensor 3|Based on the selections, generate threshold for sensor 3 from<br>actual baseline data.|
|[9]|Gen. now - sensor 4|Based on the selections, generate threshold for sensor 4 from<br>actual baseline data.|
|[10]|Extend auto gen.|After baseline has finished successfully, generate all function<br>thresholds from the actual baseline data factored with the extend<br>factor value.|
|[11]|Gen. now - cavitation|Based on the selections, generate cavitation thresholds from the<br>actual baseline date.|

## 45-46 Threshold Limits

|**Default value:**|[0] Limits OK|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Clear the threshold limit warning when the threshold is at an acceptable level.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Limits OK||
|[1]|Limits Exceeded||

## 9.1.6 45-5* Sensor Config.

Select the analog input for sensor and unit configuration.

## 45-50 Source

|**Default value:**|[0] None|**Parameter type:**|Option, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select an analog input source for receiving sensor signals. Scaling of analog inputs is performed as defined in parameter group 6-** Analog In/Out. For more information on parameter group 6-** Analog In/Out, refer to the drive-specific programming guide.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|Analog Input 53||
|[2]|Analog Input 54||
|[3]|Analog Input X30/11||
|[4]|Analog Input X30/12||
|[5]|Analog Input X42/1||

![](../_img/p0080-12.png){width=701px}

<span id="page-81"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[6]|Analog Input X42/3|||
|[7]|Analog Input X42/5|||
|[8]|Analog Input X48/2|||
|[9]|Analog Input X49/1|||
|[10]|Analog Input X49/3|||
|[11]<br>**able 48: Parameter I**|Analog Input X49/5<br>**ndex**|||
|**Parameter ID**||**Description**||
|45-50.0||Sensor 1 vibration configuration||
|45-50.1||Sensor 2 vibration configuration||
|45-50.2||Sensor 3 vibration configuration||
|45-50.3||Sensor 4 vibration configuration||
|**5-51 Sensor 1 U**<br>**Default value:**|**nit**<br>[0] None|**Parameter type:**|Option, Array [4]|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**Table 48: Parameter Index**

## 45-51 Sensor 1 Unit

Use the parameter to set unit of monitoring signals from the sensor. The unit is specified on the vibration sensor.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|mm/s||
|[2]|inch/s||
|[3]|m/s2||
|[4]|g||
|[5]|bar||
|[6]|psi||
|[7]|Pa||
|[8]|kPa||
|[9]|MPa||
|[10]|kg/cm2||
|[11]|inHg||
|[12]|m3/h||
|[13]|US gpm||
|[14]|l/h||
|[15]|cfm||

<span id="page-82"></span>

|**Parameter ID**|**Description**|
|---|---|
|45-50.0|Sensor 1 vibration configuration|
|45-50.1|Sensor 2 vibration configuration|
|45-50.2|Sensor 3 vibration configuration|
|45-50.3|Sensor 4 vibration configuration|

## 9.1.7 45-6* Stator Res. Setting

## 45-60 Active Threshold

|**Default value:**|2%|**Parameter type:**|0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Use this parameter to activate the resonance region supply imbalance control. Enter the threshold offset value from the baseline data.

## 45-61 Load Mode

|**Default value:**|[0] Absolute|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Absolute|Absolute value specified in parameter45-33 Alarm Highis<br>considered as notification threshold.|
|[1]|Offset|Notification threshold is a sum of the computed baseline data and<br>the offset values specified in parameter45-33 Alarm Highthrough<br>parameter45-38 Alarm Low.|
|[2]|Factor|Threshold limits is calculated as baseline data * factor value<br>specified in parameter45-33 Alarm Highthrough parameter<br>45-38 Alarm Low.|

## 45-62 Load Threshold

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**<br>**5-63 Imbalance**|Uint16<br>**Limit**|**Change during operation:**|True|
|**Default value:**|0.50%|**Parameter type:**|Range, 0.05 - 10%|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**<br>**5-64 Imbalance**|Uint16<br>**Value**|**Change during operation:**|True|
|**Default value:**|0%|**Parameter type:**|Readout|

## 45-63 Imbalance Limit

## 45-64 Imbalance Value

![](../_img/p0082-13.png){width=701px}

<span id="page-83"></span>

|**Setup:**|All setups|**Conversion index:**|-2|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|
|his parameter sho<br>**5-65 DC-link Rip**<br>**Default value:**|ws the actual value of the supply imbalance.<br>**ple Limit**<br>0.35%|**Parameter type:**|0.05 - 10%|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the actual value of the supply imbalance.

## 45-65 DC-link Ripple Limit

When the motor output frequency matches the frequency of the DC-link voltage ripple, the threshold offset value activates.

## 45-66 DC-link Ripple Value

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

View the actual value of the DC-link voltage ripple.

## 9.1.8 45-8* Cavitation Config.

## 45-81 Signature Gain

|**Default value:**|1.0|**Parameter type:**|Range, 0.1 - 10.0|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

The cavitation signature varies depending on the pump type, size, and construction. Set a gain value for adjusting the magnitude of the cavitation signature. If the cavitation signature is higher than 10–20%, set a lower gain. Changing the gain requires repeating the baseline.

## 45-82 Filter Time Constant

|**Default value:**|3.0 s|**Parameter type:**|0.1 - 25.0 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint8|**Change during operation:**|True|

The cavitation signature varies depending on pump type, size, and construction. Set a time constant for filtering the cavitation signature. If very dynamic cavitation signature occurs, select a high time constant value as it provides heavy filtering. Changing the time constant requires that the baseline is repeated.

## 45-83 Fluctuation Limits

|**Default value:**|Size related|**Parameter type:**|Array [3]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-84"></span>

Rapid changes in pump speed, load, or grid voltage magnitude can create false-positive events of cavitation. Set the limit for accepted fluctuation within speed, load, and grid. If the limit is exceeded, the cavitation detection function is put on hold until the fluctuation disappears.

|**Parameter ID**|**Description**|
|---|---|
|45-83.1|Speed fluctuation limits. Default value is 0.1.|
|45-83.2|Load fluctuation limits. Default value is 1.5.|
|45-83.3|Grid fluctuation limits. Default value is 3.0.|

## 45-89 Cavitation [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Readout of cavitation signature, which indicates the level of turbulence in the pump. This value is used for baseline and monitoring.

## 9.1.9 45-9* Actual Readouts

The parameters in this group are readout parameters showing the actual monitoring values.

## 45-90 Stator [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the actual stator monitor value at motor output speed.

## 45-91 Load [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the actual load monitor value at motor output speed.

## 45-92 Sensor 1 [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the actual sensor 1 monitor value in % at motor output speed.

## 45-93 Sensor 1 [Unit]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0084-20.png){width=701px}

<span id="page-85"></span>

This parameter shows the actual sensor 1 monitor value in the selected unit at motor output speed.

## 45-94 Sensor 2 [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the actual sensor 2 monitor value in % at motor output speed.

## 45-95 Sensor 2 [Unit]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter shows the actual sensor 2 monitor value in the selected unit at motor output speed.

## 45-96 Sensor 3 [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the actual sensor 3 value in % at motor output speed.

## 45-97 Sensor 3 [Unit]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter shows the actual sensor 3 monitor value in the selected unit at motor output speed.

## 45-98 Sensor 4 [%]

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the actual sensor 4 monitor value in % at motor output speed.

## 45-99 Sensor 4 [Unit]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter shows the actual sensor 4 monitor value in the selected unit at motor output speed.

<span id="page-86"></span>
