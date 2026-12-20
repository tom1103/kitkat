# 6.44 Parameter Group 49- CBM-SWF

## 6.44.1 49-0* Cockpit: Monitoring

Use the parameters in this group for configuring and providing overall status of the sine-wave filter monitoring functions.

### 49-00 Autonomous Function

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0787-21.png){width=720px}

<span id="page-788"></span>

Autonomous monitoring function for CBM-SWF. Select [1] Warning or [2] Alarm & warning notification to start the monitoring of the sine-wave filter.

For manual testing and immediate, on-demand measurements (bypassing the default 2-day waiting period), toggle this parameter from [1] Warning or [2] Alarm and warning to [0] Off and then back to the original option.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[1]|Warning||
|[2]|Alarm & warning||

### 49-01 Autonomous Status

|**Default value:**|[0] Disabled|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

This parameter shows the status of the monitoring function.

|**Index**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|The autonomous monitoring function is disabled. There is no<br>check of the SWF capacitors.|
|[1]|Ready - latest available|Measurement is done successfully, and the latest results are<br>available for readout.|
|[2]|Measurement in progress|Measurement is in progress. Notification and data will be available<br>shortly.|
|[3]|Waiting for new measurement|The result of the latest measurement requires further verification.<br>A new measurement will start at the time set in parameter49-03<br>Next Measurement.|
|[4]|Standby - baseline in progress|Baseline is in progress and monitoring cannot be enabled. Allow<br>the baseline to finish before enabling monitoring.|
|[5]|Standby - voltage limit|The voltage limit is reached, which temporarily stops the capacitor<br>measurement. The algorithm re-enables itself when getting inside<br>the normal voltage range allowed for measurement.|
|[6]|Standby - speed out of range|The speed limit is reached, which temporarily stops the<br>measurement. The allowed speed range is 1.5 Hz to 1.1 times the<br>nominal frequency. The algorithm re-enables itself automatically<br>when getting inside the normal speed range allowed for<br>measurement.|
|[7]|Standby - after alarm reset|Any alarm or reset of the drive stops the autonomous monitoring<br>immediately and stays on hold until the alarm clears. The<br>algorithm re-enables itself automatically. Wait until the alarm<br>clears, then check the drive and sine-wave filter for faults.|
|[8]|Standby - manual interrupt local|The current measurement is manually stopped while the drive<br>is configured to use local reference from LCP. Re-enable the<br>autonomous function.|

<span id="page-789"></span>

|**Index**|**Name**|**Description**|
|---|---|---|
|[9]|High Dynamic Loading|Monitoring is temporarily on hold due to too high dynamical<br>changes of the speed or loading. The algorithm re-enables itself<br>automatically when normal conditions are established.|
|[10]|Communication failed|Monitoring is temporarily on hold due to internal communication<br>errors. Re-enable the autonomous function. If it is not successful,<br>contact support.|
|[11]|Capacitor disconnect on all phases|The monitoring detected a connection problem with all 3 SWF<br>capacitors and it temporarily on hold. The algorithm runs again<br>to check the capacitance at the time set in parameter49-03 Next<br>Measurement. Check if the sine-wave filter components are<br>disconnected or damaged.|
|[12]|Baseline data not available|Baseline data is missing, thus monitoring is not allowed to start.<br>Perform a new baseline.|
|[13]|Capacitor disconnected on phase U|The monitoring detected a connection problem, either with the<br>capacitor or inductor of a given phase and is temporarily on hold.<br>The algorithm runs again to check the capacitance at the time set<br>in parameter49-03 Next Measurement. Check if the sine-wave<br>filter components are disconnected or damaged.|
|[14]|Capacitor disconnected on phase V|Same description as[13] Capacitor disconnected on phase U.|
|[15]|Capacitor disconnected on phase W|Same description as[13] Capacitor disconnected on phase U.|
|[16]|Upper measurement limit exceeded on<br>phase U|The monitoring detected that the measurement of a given phase<br>falls outside of the higher limit of the measurement range. The<br>algorithm runs again to check the capacitance measurement<br>at the time set in parameter49-03 Next Measurement. Check if<br>capacitors are disconnected or damaged. Alternatively, set the<br>operation point of the drive at a lower loading current. Another<br>alternative is to increase parameter49-15 Frequency Sweep Max<br>to a higher value, for example, 1800 Hz. Then start a new baseline.|
|[17]|Upper measurement limit exceeded on<br>phase V|Same description as[16] Upper measurement limit exceeded on<br>phase U.|
|[18]|Upper measurement limit exceeded on<br>phase W|Same description as[16] Upper measurement limit exceeded on<br>phase U.|
|[19]|Lower measurement limit exceeded on<br>phase U|The monitoring detected that the measurement of a given phase<br>falls outside of the lower limit of the measurement range. The<br>algorithm runs again to check the capacitance measurement at<br>the time set in parameter49-03 Next Measurement. Check if the<br>capacitors are disconnected or damaged. Alternatively, set the<br>operation point of the drive at a higher loading current. Another<br>alternative is to decrease parameter49-14 Frequency Sweep Min<br>at a lower value, for example, 150 Hz. Then start a new baseline.|
|[20]|Lower measurement limit exceeded on<br>phase V|Same description as[19] Lower measurement limit exceeded on<br>phase U.|
|[21]|Lower measurement limit exceeded on<br>phase W.|Same description as[19] Lower measurement limit exceeded on<br>phase U.|
|[22]|Upper measurement limit exceeded on all<br>phases|Same description as[16] Upper measurement limit exceeded on<br>phase U.|

![](../_img/p0789-02.png){width=720px}

<span id="page-790"></span>

|**Index**|**Name**|**Description**|
|---|---|---|
|[23]|Lower measurement limit exceeded on all<br>phases.|Same description as[19] Lower measurement limit exceeded on<br>phase U.|
|[24]|Motor is not connected|The motor is not connected, and monitoring is temporarily set on<br>hold. The drive is kept in operation without any other action. It<br>can also happen for low drive current, for example, during AEO.<br>Check and reconnect the motor cable and restart the application.<br>Alternatively, allow the drive current to increase.|
|[25]|Standby - AMA|Measurement is on hold while AMA is running. Measurement<br>resumes once AMA is completed.|
|[26]|Standby - kinetic backup|Measurement is on hold during kinetic backup. Measurement<br>resumes once kinetic backup is completed.|
|[27]|Standby - mains failure|Measurement is on hold during mains failure. Measurement<br>resumes once the mains failure is resolved.|
|[28]|Standby - stall limit|Measurement is on hold during stall limit. Resumes measurement<br>once the stall limit is resolved.|
|[29]|Standby - active power derate|Measurement is on hold during active power derate.<br>Measurement resumes after power derate.|
|[30]|Communication timeout|Measurement is halted due to an error that occurred internally.<br>The algorithm restarts measurement at the time set in parameter<br>49-03 Next Measurement.|
|[31]|Standby - drive OFF state|Measurement is on hold as the drive is in OFF state. Start the drive<br>with the specified speed range.|
|[32]|Standby - drive in standby state|Measurement is on hold as the drive is in standby state. Enable<br>[_Start_] digital output pin and run the drive the specified speed<br>range.|
|[33]|Standby - manual interrupt remote|Current measurement is manually stopped via fieldbus by<br>a remote reference. Re-enable the autonomous function in<br>parameter49-00 Autonomous Function.|
|[34]|Standby - drive in coast state|Measurement is on hold due as the drive is in coast state. Start the<br>drive with the specified speed range.|

### 49-02 Autonomous Capacitance Value

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the latest lowest value of U, V, W phase capacitance in percentage of parameter 49-13 Baseline Capacitance Value.

### 49-03 Next Measurement

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

<span id="page-791"></span>

This parameter shows the next measurement time in the time-of-day format. The parameter is only valid if the date and time is set.

## 6.44.2 49-1* Baseline Settings

Use the parameters in this group for configuring how to capture baseline data. Progress and status are provided in readout parameters.

### 49-10 Baseline Generate

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Baseline off|No baselining is taking place.||
|[1]|Baseline start|Select this option to start the ini<br>sine-wave filter.|tial baseline measurement of the|

### 49-11 Baseline Status

|**Default value:**|[0] Not started|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows the status of the baseline monitoring function.

|**Index**|**Name**|**Description**|
|---|---|---|
|[0]*|Not started|Baseline is not yet performed, and there is no data available to<br>start any monitoring.|
|[1]|Baseline running|Baseline has started to run at the selected speed and current. After<br>all steps are successfully completed, data is saved into EEPROM.<br>If the baseline fails, details are available in the status code via the<br>LCP or VLT® Motion Control Tool MCT 10.|
|[2]|Baseline completed|Baseline is successfully completed, and data is available for use.<br>Monitoring can be enabled.|
|[3]|BL fail - no connection all phases|The capacitor of a given phase is disconnected from the sine-wave<br>filter. Check the filter capacitors or their connection and replace if<br>needed.|
|[4]|BL fail - no connection U phase|Same description as[3] BL fail - no connection all phases.|
|[5]|BL fail - no connection V phase|Same description as[3] BL fail - no connection all phases.|
|[6]|BL fail - no connection W phase|Same description as[3] BL fail - no connection all phases|
|[7]|BL fail - manual interrupt remote|The baseline process is remotely stopped. Restart the baseline to<br>get capacitance data.|
|[8]|BL fail - alarm|An alarm occurred during baseline. Check for correct installation<br>of the drive and its settings and restart the baseline.|
|[9]|BL fail - time out|The baseline step is not able to get data in due time. Check for<br>correct drive settings and restart the baseline.|

<span id="page-792"></span>

|**Index**|**Name**|**Description**|
|---|---|---|
|[10]|BL fail - low capacitance in U phase|The capacitor of the given phase is lower than 50% of the<br>nameplate value and is considered abnormal to continue the<br>baseline. Check for correct installation of the sine-wave filter.<br>Measure and replace capacitors if needed and restart the baseline.|
|[11]|BL fail - low capacitance in V phase|Same description as[10] BL fail - low capacitance in U phase.|
|[12]|BL fail - low capacitance in W phase|Same description as[10] BL fail - low capacitance in U phase.|
|[13]|BL fail - state B comm fail|This is an internal drive error regarding communication between<br>processors. Check for correct settings of the drive and restart the<br>baseline.|
|[14]|BL fail - others|This is an internal drive error. Check for correct settings of the<br>drive and restart the baseline.|
|[15]|BL fail - upper measurement limit exceeded<br>on phase U|Measurement of a given phase is outside the higher limit of<br>the measurement range. Check for correct installation of the<br>sine-wave filter, measure and replace capacitors if needed.<br>Alternatively, set the operation point of the drive at a lower<br>loading current. Another alternative is to increase parameter<br>49-15 Frequency Sweep Maxto a higher value, for example,<br>1800 Hz. Then restart the baseline.|
|[16]|BL fail - upper measurement limit exceeded<br>on phase V|Same description as[15] BL fail - upper measurement limit<br>exceeded on phase U.|
|[17]|BL fail - upper measurement limit exceeded<br>on phase W|Same description as[15] BL fail - upper measurement limit<br>exceeded on phase U.|
|[18]|BL fail - upper measurement limit exceeded<br>on all phases|Same description as[15] BL fail - upper measurement limit<br>exceeded on phase U.|
|[19]|BL fail - lower measurement limit exceeded<br>on phase U|Measurement of a given phase is outside of the lower limit of<br>the measurement range. Check for correct installation of the<br>sine-wave filter, measure and replace capacitors if needed.<br>Alternatively, set the operation point of the drive at a higher<br>loading current. Another alternative is to decrease parameter<br>49-14 Frequency Sweep Minto a lower value, for example, 150 Hz.<br>Then restart the baseline.|
|[20]|BL fail - lower measurement limit exceeded<br>on phase V|Same description as[19] BL fail - lower measurement limit<br>exceeded on phase U.|
|[21]|BL fail - lower measurement limit exceeded<br>on phase W|Same description as[19] BL fail - lower measurement limit<br>exceeded on phase U.|
|[22]|BL fail - lower measurement limit exceeded<br>on all phases|Same description as[19] BL fail - lower measurement limit<br>exceeded on phase U.|
|[23]|BL fail - motor is not connected|The motor is not detected. The baseline stops without saving<br>the data. It can also happen at low drive current, for example,<br>during AEO. Check and reconnect the motor cable and restart the<br>application. Alternatively, allow the drive current to increase by<br>using higher loading. Restart the baseline.|
|[24]|BL fail - speed not in range|The speed is outside the specified range of 1.5 Hz to 110%<br>nominal speed. Set the speed in the specified range and restart<br>the baseline.|

![](../_img/p0792-02.png){width=701px}

<span id="page-793"></span>

|**Index**|**Name**|**Description**|
|---|---|---|
|[25]|BL fail - RMS current variation|The drive current changed by more than 15% during baseline. The<br>baseline repeats the measurement 3 times and stops if conditions<br>still are not met. Set the load profile to fit the given interval and<br>repeat the baseline.|
|[26]|BL fail - Drive OFF state|The drive is in OFF state which does not allow the baseline to<br>proceed. Start the drive in hand-on or auto-on mode within the<br>specified speed range and restart the baseline.|
|[27]|BL fail - voltage limit|The drive output voltage reached the maximum voltage during<br>the measurements. The baseline repeats the measurement 3 times<br>and stops if conditions are still not met. Set the load profile to fit<br>the given interval and repeat the baseline.|
|[28]|BL fail - high dynamic|The drive current changed rapidly during measurement. Set the<br>load profile to fit the given interval and repeat the baseline.|
|[29]|BL fail - AMA running|The drive is running AMA. Disconnect SWF and run the drive to<br>finish the AMA. When the AMA is complete, restart the baseline by<br>connecting the SWF.|
|[30]|BL fail - k.backup|The drive is in kinetic backup mode. Allow the drive to finish the<br>kinetic backup and restart the baseline.|
|[31]|BL fail - mains failure|Mains supply does not meet the conditions for drive operation.<br>Restore the power supply to fulfill the normal operating<br>conditions of the drive and restart the baseline.|
|[32]|BL fail - coast mode|The drive is in coast mode. Allow the drive to get out of coast<br>mode and restart the baseline.|
|[33]|BL fail - stall protection|The drive is in stall mode. Allow the drive to finish stall mode and<br>restart the baseline.|
|[34]|BL fail - active power derate|The drive is in active power derate mode. Allow the drive to finish<br>the active power mode and restart the baseline.|
|[35]|BL fail - manual interrupt local|The baseline was interrupted manually via LCP or MCT 10. Restart<br>the baseline to get capacitance data.|
|[36]|BL fail - state 1 comm fail|This is an internal drive error regarding communication between<br>processors. Check for correct settings of the drive and try to start a<br>new baseline.|
|[37]|BL fail - SWF not selected|The sine-wave filter option is not selected. If the drive starts<br>with parameter14-22 Operation Modeset to[2] Initialization<br>after baseline completion, the baseline capacitance value shows<br>incorrect data. Set parameter14-55 Output Filterto either[1] Sine-<br>wave filteror[2] Sine-wave filter fixed. Then set parameters14-56<br>Capacitance Output Filterand14-57 Inductance Output Filterto<br>appropriate values before restarting the drive.|
|[38]|BL fail - motor type incorrect|The selected motor type is not supported. Set parameter1-10<br>Motor Constructionto[0] Asynchron.|
|[39]|BL fail - ctrl. principle incorrect|The selected motor control principle is not supported. Set<br>parameter1-01 Motor Control Principleto[1] VVC+.|

<span id="page-794"></span>

### 49-12 Baseline History

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

Time stamp of the baseline capture completion in the time-of-day format. The parameter is only valid if the date and time are set.

### 49-13 Baseline Capacitance Value

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the average value of the U, V, and W phase capacitance captured during baseline measurement. The average value is shown as a percentage of parameter 14-56 Capacitance Output Filter.

### 49-14 Frequency Sweep Min

|**Default value:**|300 Hz|**Parameter type:**|Range, 100 - 1200 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

If the measurement fails with a Lower measurement limit exceeded, try to lower the minimum limit.

### 49-15 Frequency Sweep Max

|**Default value:**|1600 Hz|**Parameter type:**|Range, Par. 49-14 - 2500 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

If the measurement fails with an Upper measurement limit exceeded, try to increase the maximum limit.

### 49-16 Baseline Progress

|**Default value:**|0%|**Parameter type;**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

49-18 SineWave Filter Type

|**Default value:**|[0] Danfoss|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the drive is running.

Select the filter connection type.

<span id="page-795"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Danfoss|Use this option for Danfoss sine-wave filters.|
|[1]|Delta NonDanfoss|Use this option for sine-wave filters with delta-connected<br>capacitors.|
|[2]|Star NonDanfoss|Use this option for sine-wave filters with star-connected<br>capacitors.|

## 6.44.3 49-2* Threshold Config.

Use the parameters in this group for configuring thresholds for warnings and alarms.

### 49-20 Warning S1 Threshold

|**Default value:**|90%|**Parameter type:**|Range, 50 - 130%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the 1st warning threshold level, _Warning 541, SineWaveFilter_ . The level for this warning must be higher than the level set in parameter 49-21 Warning S2 Threshold.

### 49-21 Warning S2 Threshold

|**Default value:**|85%|**Parameter type:**|Range, 50% - Par. 49-20 [%]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the 2nd warning threshold level, _Warning 531, SineWaveFilter S2_ . The level for this warning must be higher than the level set in parameter 49-22 Alarm Threshold.

### 49-22 Alarm Threshold

|**Default value:**|75%|**Parameter type:**|Range, 50% - Par. 49-21 [%]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the alarm threshold level where the drive should stop the application ( _Alarm 541, SineWaveFilter_ ).

### 49-23 Warning S1 Time

|**Default value:**|10 min|**Parameter type:**|Range, 0 - 180 min|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|70|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the monitoring delay trigger time for warning S1.

### 49-24 Warning S2 Time

|**Default value:**|10 min|**Parameter type:**|Range, 0 - 180 min|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|70|

![](../_img/p0795-18.png){width=720px}

<span id="page-796"></span>

|**Data type:**<br>Uint32|**Change during operation:**<br>True|
|---|---|

Set the monitoring delay trigger time for warning S2.

### 49-25 Alarm Time

|**Default value:**|10 min|**Parameter type:**|Range, 0 - 180 min|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|70|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the monitoring delay trigger time for alarm.

### 49-26 Last Modified Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

This parameter shows the last modified time of the thresholds in the time-of-day format. The parameter is only valid if the date and time are set.

## 6.44.4 49-3* Adv Monitoring Readouts 1

Use the parameters in this group to show monitoring capacitance data.

### 49-30 Readout Setting

|**Default value:**|[0] Actual|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select which readout configuration to use for updating the relative readouts in parameter group 49-3* Adv Monitoring Readouts 1.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Actual|This setting represents the relative actual capacitance in respect to|
|||the baseline value.|

### 49-31 Capacitance of Phase U

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the capacitance of the U phase measured during monitoring.

### 49-32 Capacitance of Phase V

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

![](../_img/p0796-20.png){width=701px}

<span id="page-797"></span>

This parameter shows the capacitance of the V phase measured during monitoring.

### 49-33 Capacitance of Phase W

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the capacitance of the W phase measured during monitoring.

### 49-34 Measurement History

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

This parameter shows the last time stamp of capacitance measured in the time-of-day format. The parameter is only valid if the date and time are set.
