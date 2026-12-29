# 5.35 Parameter Group 45- Condition Based Monitoring

## 5.35.1 45-0* Cockpit: Monitor

Use this parameter group to enable condition-based monitoring, define units, baseline computation, input sources, view baseline status, and progress.

### 45-00 Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the notification level and enable monitoring of the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td>Notification is disabled.</td></tr>
<tr><td>[1]</td><td>Warning</td><td>Warning notifications are triggered.</td></tr>
<tr><td>[2]</td><td>Alarm &amp; warning</td><td>Both alarm and warning notifications are triggered.</td></tr>
</table>
</div>

**Table 54: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-00.0</td><td>Select the required option to enable stator winding monitoring.</td></tr>
<tr><td>45-00.1</td><td>Select the required option to enable load envelope.</td></tr>
<tr><td>45-00.2</td><td>Select the required option to enable sensor 1 vibration.</td></tr>
<tr><td>45-00.3</td><td>Select the required option to enable sensor 2 vibration.</td></tr>
<tr><td>45-00.4</td><td>Select the required option to enable sensor 3 vibration.</td></tr>
<tr><td>45-00.5</td><td>Select the required option to enable sensor 4 vibration.</td></tr>
<tr><td>45-00.6</td><td>Select the required option to enable cavitation monitoring.</td></tr>
</table>
</div>

### 45-01 Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Readout, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The parameter shows the status of the monitor function, also when it is pending baseline completion.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Status is disabled.</td></tr>
<tr><td>[1]</td><td>On</td><td>Shows current monitoring status.</td></tr>
<tr><td>[2]</td><td>Waiting for baseline</td><td>Baseline computation is in progress.</td></tr>
<tr><td>[3]</td><td>On - while baseline</td><td>Monitoring of cavitation is active during the online baseline, based on earlier thresholds.</td></tr>
</table>
</div>

<span id="page-647"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>Hold - speed fluctuation</td><td>Due to fluctuation in pump speed, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuation disappears, the monitoring resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason for the fluctuation.<br>Alternatively, increase the value of parameter 45-83.1 Speed Fluctuation Limits to a proper level.</td></tr>
<tr><td>[5]</td><td>Hold - load fluctuation</td><td>Due to fluctuation in pump loading, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuation disappears, the monitoring resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason for the fluctuation.<br>Alternatively, increase the value of parameter 45-83.2 Load Fluctuation Limits to a proper level.</td></tr>
<tr><td>[6]</td><td>Hold - grid fluctuation</td><td>Due to fluctuation in magnitude of the power supply frequency, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuation disappears, the monitoring resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason for fluctuation and address the issue.<br>Alternatively, increase the value of parameter 45-83.3 Grid Fluctuation Limits to a proper level.</td></tr>
<tr><td>[7]</td><td>Hold - load+speed fluctuation</td><td>Due to concurrent fluctuations of both pump speed and loading conditions, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuations end, the monitoring resumes.<br>Resolution: Wait for the fluctuations to end, investigate the reasons for the fluctuations and address the issue.<br>Alternatively, increase the values of parameter 45-83.1 Speed Fluctuation Limits and/or parameter 45-83.2 Load Fluctuation Limits to proper levels.</td></tr>
<tr><td>[8]</td><td>Hold - grid+load fluctuation</td><td>Due to concurrent fluctuations of both pump loading condition and power supply, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuations end, the monitoring resumes.<br>Resolution: Wait for the fluctuations to end, investigate the reasons for the fluctuations and address the issue.<br>Alternatively, increase the values of parameter 45-83.2 Load Fluctuation Limits and/or parameter 45-83.3 Grid Fluctuation Limits to proper levels.</td></tr>
</table>
</div>

<span id="page-648"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[9]</td><td>Hold - grid+speed fluctuation</td><td>Due to concurrent fluctuations of both pump speed and power supply, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuations end, the monitoring resumes.<br>Resolution: Wait for the fluctuations to disappear, investigate the reasons for the fluctuations and address the issue.<br>Alternatively, increase the values of parameter 45-83.1 Speed Fluctuation Limits and/or parameter 45-83.3 Grid Fluctuation Limits to proper levels.</td></tr>
<tr><td>[10]</td><td>Hold - grid+load+speed fluct.</td><td>Due to concurrent fluctuations of both pump speed, loading condition, and power supply, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuations end, the monitoring resumes.<br>Resolution: Wait for the fluctuations to end, investigate the reason for the fluctuations and address the issue.<br>Alternatively, increase the value of parameter 45-83.1 Speed Fluctuation Limits, parameter 45-83.2 Load Fluctuation Limits, and/or parameter 45-83.3 Grid Fluctuation Limits to proper levels.</td></tr>
<tr><td>[11]</td><td>Hold - switching freq. transient</td><td>Due to fluctuation of the switching frequency of the drive, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuation disappears, the monitoring resumes.<br>Wait for the fluctuation to end, investigate the reason for the fluctuation and address the issue.</td></tr>
<tr><td>[12]</td><td>Hold - DC bus transient</td><td>Due to fluctuation in the DC-link voltage of the drive, cavitation monitoring is put on hold to avoid false-positive warnings of cavitation. After the fluctuation disappears, the monitoring resumes.<br>Resolution: Wait for the fluctuation to end, investigate the reason for the fluctuation.<br>Alternatively, increase the values of parameter 45-83.1 Speed Fluctuation Limits, parameter 45-83.2 Load Fluctuation Limits, and/or parameter 45-83.3 Grid Fluctuation Limits to proper levels.</td></tr>
<tr><td>[13]</td><td>Hold - Sig. gain modified</td><td>Cavitation monitoring is disabled as parameter 45-81 Signature Gain is modified, and the value is now different from the one used during baseline.<br>Another possibility is attempting to start cavitation monitoring without having a valid baseline.<br>Resolution: Change the gain to the same value as used during baseline.<br>Alternatively, run a new baseline with the new gain value.</td></tr>
<tr><td>[14]</td><td>Hold - Filter TC modified</td><td>Cavitation monitoring is disabled as parameter 45-82 Filter Time Constant is modified, and the value is now different from the one used during baseline.<br>Resolution: Change the filter time constant to the same value as used during baseline.<br>Alternatively, run a new baseline with the new filter time constant value.</td></tr>
</table>
</div>

![](../_img/p0648-02.png){width=702px}

<span id="page-649"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-01.0</td><td>Select the required option to view the status of the stator winding monitoring.</td></tr>
<tr><td>45-01.1</td><td>Select the required option to view the status of load envelope.</td></tr>
<tr><td>45-01.2</td><td>Select the required option to view the status of sensor 1 vibration.</td></tr>
<tr><td>45-01.3</td><td>Select the required option to view the status of sensor 2 vibration.</td></tr>
<tr><td>45-01.4</td><td>Select the required option to view the status of sensor 3 vibration.</td></tr>
<tr><td>45-01.5</td><td>Select the required option to view the status of sensor 4 vibration.</td></tr>
<tr><td>45-01.6</td><td>Select the required option to view the status of the cavitation function.</td></tr>
</table>
</div>

### 45-02 Start Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows at which date and time the monitoring function was started.

**Table 56: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-02.0</td><td>View the timestamp for starting the stator winding monitoring.</td></tr>
<tr><td>45-02.1</td><td>View the timestamp for starting the load envelope monitoring.</td></tr>
<tr><td>45-02.2</td><td>View the timestamp for starting the sensor 1 vibration monitoring.</td></tr>
<tr><td>45-02.3</td><td>View the timestamp for starting the sensor 2 vibration monitoring.</td></tr>
<tr><td>45-02.4</td><td>View the timestamp for starting the sensor 3 vibration monitoring.</td></tr>
<tr><td>45-02.5</td><td>View the timestamp for starting the sensor 4 vibration monitoring.</td></tr>
<tr><td>45-02.6</td><td>View the timestamp for starting the cavitation monitoring.</td></tr>
</table>
</div>

### 45-03 Stop Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows at which date and time the monitoring function was stopped.

**Table 57: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-03.0</td><td>View the timestamp for stopping the stator winding monitoring.</td></tr>
<tr><td>45-03.1</td><td>View the timestamp for stopping the load envelope monitoring.</td></tr>
<tr><td>45-03.2</td><td>View the timestamp for stopping the sensor 1 vibration monitoring.</td></tr>
<tr><td>45-03.3</td><td>View the timestamp for stopping the sensor 2 vibration monitoring.</td></tr>
<tr><td>45-03.4</td><td>View the timestamp for stopping the sensor 3 vibration monitoring.</td></tr>
</table>
</div>

<span id="page-650"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-03.5</td><td>View the timestamp for stopping the sensor 4 vibration monitoring.</td></tr>
<tr><td>45-03.6</td><td>View the timestamp for stopping the cavitation monitoring.</td></tr>
</table>
</div>

### 45-09 Readout Setting

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Actual</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0650-05.png){width=362px}

Set the readout setting.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Actual</td><td></td></tr>
<tr><td>[1]</td><td>Actual rel. To S1 High</td><td></td></tr>
<tr><td>[2]</td><td>Actual rel. To S2 High</td><td></td></tr>
<tr><td>[3]</td><td>Actual rel. To Alarm High</td><td></td></tr>
<tr><td>[4]</td><td>Actual rel. To S1 Low (Only For Load)</td><td></td></tr>
<tr><td>[5]</td><td>Actual rel. To S2 Low (Only For Load)</td><td></td></tr>
<tr><td>[6]</td><td>Actual rel. To Alarm Low (Only For Load)</td><td></td></tr>
<tr><td>[7]</td><td>Actual rel. to Act.B.Mean</td><td></td></tr>
<tr><td>[8]</td><td>Actual rel. to Prev.B.Mean</td><td></td></tr>
</table>
</div>

**Table 58: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-09.0</td><td>Select the readout setting for stator winding monitoring.</td></tr>
<tr><td>45-09.1</td><td>Select the readout setting for load envelope monitoring.</td></tr>
<tr><td>45-09.2</td><td>Select the readout setting for sensor 1 vibration monitoring.</td></tr>
<tr><td>45-09.3</td><td>Select the readout setting for sensor 2 vibration monitoring.</td></tr>
<tr><td>45-09.4</td><td>Select the readout setting for sensor 3 vibration monitoring.</td></tr>
<tr><td>45-09.5</td><td>Select the readout setting for sensor 4 vibration monitoring.</td></tr>
<tr><td>45-09.6</td><td>Select the readout setting for cavitation monitoring</td></tr>
</table>
</div>

## 5.35.2 45-1* Cockpit: Actl Status

Use the parameters in this group to compare the actual monitor values to all thresholds at the current motor output speed.

### 45-10 Alarm High Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The parameter shows the maximum threshold limit. The drive triggers a notification when threshold limit is exceeded.

<span id="page-651"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-10.0</td><td>Actual status of stator winding</td></tr>
<tr><td>45-10.1</td><td>Actual status of stator resonance active</td></tr>
<tr><td>45-10.2</td><td>Actual status of stator resonance load</td></tr>
<tr><td>45-10.3</td><td>Actual status of load envelope</td></tr>
<tr><td>45-10.4</td><td>Actual status of sensor 1 vibration</td></tr>
<tr><td>45-10.5</td><td>Actual status of sensor 2 vibration</td></tr>
<tr><td>45-10.6</td><td>Actual status of sensor 3 vibration</td></tr>
<tr><td>45-10.7</td><td>Actual status of sensor 4 vibration</td></tr>
<tr><td>45-10.8</td><td>Actual status of cavitation</td></tr>
</table>
</div>

### 45-11 Warning S2 High Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The parameter shows the maximum threshold limit for warning stage 2 for the index. The drive triggers a warning notification when threshold limit is exceeded.

**Table 60: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-11.0</td><td>Actual status of stator winding</td></tr>
<tr><td>45-11.1</td><td>Actual status of stator resonance active</td></tr>
<tr><td>45-11.2</td><td>Actual status of stator resonance load</td></tr>
<tr><td>45-11.3</td><td>Actual status of load envelope</td></tr>
<tr><td>45-11.4</td><td>Actual status of sensor 1 vibration</td></tr>
<tr><td>45-11.5</td><td>Actual status of sensor 2 vibration</td></tr>
<tr><td>45-11.6</td><td>Actual status of sensor 3 vibration</td></tr>
<tr><td>45-11.7</td><td>Actual status of sensor 4 vibration</td></tr>
<tr><td>45-11.8</td><td>Actual status of cavitation</td></tr>
</table>
</div>

### 45-12 Warning S1 High Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The parameter shows the maximum threshold limit for warning stage 1 in the parameter index. The drive triggers a warning notification when threshold limit is exceeded. Entering a value in the parameter indicates a user specified threshold limit.

<span id="page-652"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-12.0</td><td>Actual status of stator winding</td></tr>
<tr><td>45-12.1</td><td>Actual status of stator resonance active</td></tr>
<tr><td>45-12.2</td><td>Actual status of stator resonance load</td></tr>
<tr><td>45-12.3</td><td>Actual status of load envelope</td></tr>
<tr><td>45-12.4</td><td>Actual status of sensor 1 vibration</td></tr>
<tr><td>45-12.5</td><td>Actual status of sensor 2 vibration</td></tr>
<tr><td>45-12.6</td><td>Actual status of sensor 3 vibration</td></tr>
<tr><td>45-12.7</td><td>Actual status of sensor 4 vibration</td></tr>
<tr><td>45-12.8</td><td>Actual status of cavitation</td></tr>
</table>
</div>

### 45-13 Actual Monitor Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [9]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the current value of selected signal.

**Table 62: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-13.0</td><td>Actual status of stator winding</td></tr>
<tr><td>45-13.1</td><td>Actual status of stator resonance active</td></tr>
<tr><td>45-13.2</td><td>Actual status of stator resoance load</td></tr>
<tr><td>45-13.3</td><td>Actual status of load envelope</td></tr>
<tr><td>45-13.4</td><td>Actual status of sensor 1 vibration</td></tr>
<tr><td>45-13.5</td><td>Actual status of sensor 2 vibration</td></tr>
<tr><td>45-13.6</td><td>Actual status of sensor 3 vibration</td></tr>
<tr><td>45-13.7</td><td>Actual status of sensor 4 vibration</td></tr>
<tr><td>45-13.8</td><td>Actual status of cavitation</td></tr>
</table>
</div>

### 45-14 Warning S1 Low Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The parameter shows the minimum threshold limit for warning stage 1 notification in the parameter index. The drive triggers a notification when the actual monitoring value falls below the minimum threshold limit.

<span id="page-653"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-14.0</td><td>Actual status of stator winding</td></tr>
<tr><td>45-14.1</td><td>Actual status of stator resonance active</td></tr>
<tr><td>45-14.2</td><td>Actual status of stator resonance load</td></tr>
<tr><td>45-14.3</td><td>Actual status of load envelope</td></tr>
<tr><td>45-14.4</td><td>Actual status of sensor 1 vibration</td></tr>
<tr><td>45-14.5</td><td>Actual status of sensor 2 vibration</td></tr>
<tr><td>45-14.6</td><td>Actual status of sensor 3 vibration</td></tr>
<tr><td>45-14.7</td><td>Actual status of sensor 4 vibration</td></tr>
</table>
</div>

### 45-15 Warning S2 Low Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The parameter shows the minimum threshold limit for warning stage 2 notification in the parameter index. The drive triggers a warning stage 2 notification when the actual monitoring value falls below the threshold limit specified in the parameter.

**Table 64: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-15.0</td><td>Actual status of stator winding</td></tr>
<tr><td>45-15.1</td><td>Actual status of stator resonance active</td></tr>
<tr><td>45-15.2</td><td>Actual status of stator winding load</td></tr>
<tr><td>45-15.3</td><td>Actual status of load envelope</td></tr>
<tr><td>45-15.4</td><td>Actual status of sensor 1 vibration</td></tr>
<tr><td>45-15.5</td><td>Actual status of sensor 2 vibration</td></tr>
<tr><td>45-15.6</td><td>Actual status of sensor 3 vibration</td></tr>
<tr><td>45-15.7</td><td>Actual status of sensor 4 vibration</td></tr>
</table>
</div>

### 45-16 Alarm Low Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The parameter shows the minimum threshold limit in the parameter index. The drive triggers an alarm notification when the actual value falls below the minimum threshold limit.

**Table 65: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-16.0</td><td>Actual status of stator winding</td></tr>
<tr><td>45-16.1</td><td>Actual status of stator resonance active</td></tr>
</table>
</div>

<span id="page-654"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-16.2</td><td>Actual status of stator resonance load</td></tr>
<tr><td>45-16.3</td><td>Actual status of load envelope</td></tr>
<tr><td>45-16.4</td><td>Actual status of sensor 1 vibration</td></tr>
<tr><td>45-16.5</td><td>Actual status of sensor 2 vibration</td></tr>
<tr><td>45-16.6</td><td>Actual status of sensor 3 vibration</td></tr>
<tr><td>45-16.7</td><td>Actual status of sensor 4 vibration</td></tr>
</table>
</div>

## 5.35.3 45-2* Baseline Settings

Use the parameters in this group to configure how to capture baseline data.

### 45-20 Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use the parameter to select type of baseline computation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Baseline computation type is not set.</td></tr>
<tr><td>[1]</td><td>Baseline Run</td><td>Select the option when the application can operate from minimum to maximum speed in one sweep. On enabling this option, the condition-based monitoring function sets speed points. On completion of baseline computation, the motor is ramped down to 0. The option can only operate when Hand On mode is set via control panel.</td></tr>
<tr><td>[2]</td><td>Online Baseline</td><td>Select the option in applications where baseline run cannot<br>be utilized. In this type of baseline computation, the drive is controlled by the application baseline and speed points are recorded and saved during the duration specified in parameter 45-24 Duration. The option can only operate when Auto-on mode is set via control panel.</td></tr>
</table>
</div>

### 45-21 Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Not started</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the current status of baseline capturing. The baseline must be completed before enabling any monitoring functions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]*</td><td>Not started</td></tr>
<tr><td>[1]</td><td>Baseline run running</td></tr>
</table>
</div>

![](../_img/p0654-13.png){width=701px}

<span id="page-655"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[2]</td><td>Online baseline running</td></tr>
<tr><td>[3]</td><td>Baseline completed</td></tr>
<tr><td>[4]</td><td>Baseline failed</td></tr>
<tr><td>[5]</td><td>Online inadequate data</td></tr>
</table>
</div>

### 45-22 Progress

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the progress of baseline computation. 0% indicates that the baseline computation is not started, and 100% indicates that baseline computation is completed.

### 45-23 Baseline Result Info

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The parameter shows the status of the baseline result, that is, showing the reasons for failure or inadequate data at baseline run an online baseline.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]*</td><td>None</td></tr>
<tr><td>[1]</td><td>Baseline run OFF</td></tr>
<tr><td>[2]</td><td>Reverse direction</td></tr>
<tr><td>[3]</td><td>Speed limit exceeded</td></tr>
<tr><td>[4]</td><td>Speed diff low</td></tr>
<tr><td>[5]</td><td>Step ramp timeout</td></tr>
<tr><td>[6]</td><td>Stator supply imbalance</td></tr>
<tr><td>[7]</td><td>Online baseline OFF</td></tr>
<tr><td>[8]</td><td>Online baseline count limit</td></tr>
<tr><td>[9]</td><td>Not allowed - motor running</td></tr>
</table>
</div>

![](../_img/p0655-08.png){width=532px}

### 45-24 Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select a suitable duration for baseline computation. If a value is not selected, by default, the system considers 2 minutes for baseline run and 1 hour for online baseline.

<span id="page-656"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>1 min</td><td></td></tr>
<tr><td>[1]</td><td>2 mins</td><td></td></tr>
<tr><td>[3]</td><td>4 mins</td><td></td></tr>
<tr><td>[6]</td><td>10 mins</td><td></td></tr>
<tr><td>[9]</td><td>30 mins</td><td></td></tr>
<tr><td>[13]</td><td>1 hour</td><td></td></tr>
<tr><td>[16]</td><td>2 hours</td><td></td></tr>
<tr><td>[19]</td><td>4 hours</td><td></td></tr>
<tr><td>[23]</td><td>8 hours</td><td></td></tr>
<tr><td>[27]</td><td>1 day</td><td></td></tr>
<tr><td>[30]</td><td>2 days</td><td></td></tr>
<tr><td>[33]</td><td>5 days</td><td></td></tr>
<tr><td>[36]</td><td>1 week</td><td></td></tr>
<tr><td>[40]</td><td>2 weeks</td><td></td></tr>
<tr><td>[43]</td><td>1 month</td><td></td></tr>
<tr><td>[46]</td><td>2 months</td><td></td></tr>
<tr><td>[49]</td><td>4 months</td><td></td></tr>
<tr><td>[52]</td><td>6 months</td><td></td></tr>
</table>
</div>

![](../_img/p0656-02.png){width=362px}

### 45-25 Online Speed Band

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to define a window to capture the baseline data for different speed points when the speed of drive is within the specified band percentage. Setting the parameter increases a chance to capture all speed points in online baseline mode.

### 45-26 Min. Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 35700 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to set the minimum speed of the drive to begin condition-based monitoring functions. Ensure to set a value which exceeds the minimum speed limit of motor. The minimum limit of motor speed corresponds to the setting in parameter 4-11 Motor Speed Low Limit [RPM]. For more information, refer to the drive-specific programming guide.

### 45-27 Max. Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 100 - 35700 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-657"></span>

Use this parameter to set the maximum speed of the drive for condition-based monitoring functions. Setting the minimum and maximum speed defines the speed range for condition-based monitoring functions to perform effectively. Ensure to set a value which does not exceed the maximum limit of motor speed. The maximum limit of motor speed corresponds to the setting in parameter 4-13 Motor Speed High Limit [RPM]. For more information, refer to the drive-specific programming guide.

### 45-28 Speed Points

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the baseline speed points calculated within the range defined in parameter 45-26 Min. Speed and parameter 45-27 Max. speed.

## 5.35.4 45-3* Threshold Config.

### 45-30 Baseline Statistics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Mean ± 3 standard deviation</td><td><strong>Parameter type:</strong></td><td>Option, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the type of baseline statistical data for visualizing calculated threshold limits for each parameter index. The calculated threshold is used for monitoring purposes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>Mean</td><td>Average of the baseline data is shown.</td></tr>
<tr><td>[2]</td><td>Maximum/minimum</td><td>Maximum and minimum of the baseline data is shown.</td></tr>
<tr><td>[3]*</td><td>Mean +/- 3 standard deviation</td><td>Mean and +/-3 standard deviations of the baseline data is shown.</td></tr>
</table>
</div>

**Table 66: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-30.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-30.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-30.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-30.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-30.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-30.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-30.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

### 45-31 Warning Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Offset</td><td><strong>Parameter type:</strong></td><td>Option, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select a mode to define threshold limit for warnings.

<span id="page-658"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Absolute</td><td>Absolute value is considered as threshold limit.</td></tr>
<tr><td>[1]*</td><td>Offset</td><td>Calculates threshold as a sum of the computed baseline data and the offset values.</td></tr>
<tr><td>[2]</td><td>Factor</td><td>Calculates threshold as baseline data x factor.</td></tr>
</table>
</div>

The values can be specified in parameter 45-34 Warning S2 High, parameter 45-35 Warning S1 High, parameter 45-36 Warning S1 Low, and parameter 45-37 Warning S2 Low. For example, if selecting [0] Absolute, a warning S2 low value of 200, and a warning S1 high value of 300, the threshold limit for warning stage 2 ranges from 200–300.

**Table 67: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-31.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-31.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-31.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-31.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-31.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-31.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-31.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

### 45-32 Alarm Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select a mode to define the threshold limits for alarms.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Absolute</td><td>Absolute value is considered as threshold.</td></tr>
<tr><td>[1]</td><td>Offset</td><td>Calculates threshold as a sum of the computed baseline data and the offset values.</td></tr>
<tr><td>[2]</td><td>Factor</td><td>Calculates threshold as baseline data * factor.</td></tr>
</table>
</div>

The values can be specified in parameter 45-33 Alarm High and parameter 45-38 Alarm Low. For example, if selecting [0] Absolute, setting an alarm low value of 200, and an alarm high value of 300, the threshold limit for alarms ranges from 200 to 300.

**Table 68: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-32.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-32.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-32.2</td><td>Threshold configuration sensor 1 vibration</td></tr>
<tr><td>45-32.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-32.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
</table>
</div>

<span id="page-659"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-32.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-32.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

### 45-33 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Type the threshold value for high alarm notification. Based on the type of alarm mode selected by the user, a high alarm threshold is calculated.

**Table 69: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-33.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-33.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-33.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-33.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-33.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-33.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-33.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

### 45-34 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during option:</strong></td><td>True</td></tr>
</table>
</div>

Type the threshold value for computing a warning S2 high notification. Based on the type of warning mode selected by the user, a warning S2 high threshold is calculated.

**Table 70: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-34.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-34.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-34.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-34.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-34.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-34.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-34.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

<span id="page-660"></span>

### 45-35 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Type the threshold value for computing a warning S1 high notification. Based on the type of warning mode selected by the user, a warning S1 high threshold is calculated.

**Table 71: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-35.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-35.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-35.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-35.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-35.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-35.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-35.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

### 45-36 Warning S1 Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Type the threshold value for computing a warning S1 low notification. Based on the type of warning mode selected by the user, a warning S1 low threshold is calculated.

**Table 72: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-36.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-36.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-36.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-36.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-36.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-36.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
</table>
</div>

### 45-37 Warning S2 Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Type the threshold value for computing a warning S2 low notification. Based on the type of warning mode selected by the user, a warning S2 low threshold is calculated.

<span id="page-661"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-37.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-37.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-37.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-37.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-37.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-37.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
</table>
</div>

### 45-38 Alarm Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Type the threshold value for computing a low alarm notification. Based on the type of alarm mode selected, a low alarm threshold is calculated.

**Table 74: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-38.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-38.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-38.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-38.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-38.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-38.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
</table>
</div>

### 45-39 Online Baseline Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Type the minutes during which monitoring values are captured for a speed point during baseline generation. Speed points are captured for different types of condition-based monitoring during the minutes specified in this parameter.

**Table 75: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-39.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-39.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45-39.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45-39.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-39.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
</table>
</div>

<span id="page-662"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-39.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-39.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

### 45-40 Extend Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1.00f</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

In this parameter, consider the extended factor required for setting the extended threshold generation via parameter 45-45 Threshold Generation.

**Table 76: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-40.0</td><td>Threshold configuration of stator winding</td></tr>
<tr><td>45-40.1</td><td>Threshold configuration of load envelope</td></tr>
<tr><td>45.40.2</td><td>Threshold configuration of sensor 1 vibration</td></tr>
<tr><td>45.40.3</td><td>Threshold configuration of sensor 2 vibration</td></tr>
<tr><td>45-40.4</td><td>Threshold configuration of sensor 3 vibration</td></tr>
<tr><td>45-40.5</td><td>Threshold configuration of sensor 4 vibration</td></tr>
<tr><td>45-40.6</td><td>Threshold configuration of cavitation</td></tr>
</table>
</div>

## 5.35.5 45-4* Threshold Generation

The parameters in this parameter group support the generation of the CBM thresholds.

### 45-45 Threshold Generation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Not applicable.</td></tr>
<tr><td>[1]</td><td>Generate now</td><td>Based on the selections, generate threshold for all functions from actual baseline data.</td></tr>
<tr><td>[2]</td><td>Auto generate</td><td>Not applicable.</td></tr>
<tr><td>[3]</td><td>Generate now - previous</td><td>Based on the selections, generate threshold for all functions from previous baseline data.</td></tr>
<tr><td>[4]</td><td>Gen. now - stator</td><td>Based on the selections, generate threshold for stator from actual baseline data.</td></tr>
<tr><td>[5]</td><td>Gen. now - load</td><td>Based on the selections, generate threshold for the load from actual baseline data.</td></tr>
</table>
</div>

![](../_img/p0662-12.png){width=702px}

<span id="page-663"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Gen. now - sensor 1</td><td>Based on the selections, generate threshold for sensor 1 from actual baseline data.</td></tr>
<tr><td>[7]</td><td>Gen. now - sensor 2</td><td>Based on the selections, generate threshold for sensor 2 from actual baseline data.</td></tr>
<tr><td>[8]</td><td>Gen. now - sensor 3</td><td>Based on the selections, generate threshold for sensor 3 from actual baseline data.</td></tr>
<tr><td>[9]</td><td>Gen. now - sensor 4</td><td>Based on the selections, generate threshold for sensor 4 from actual baseline data.</td></tr>
<tr><td>[10]</td><td>Extend auto gen.</td><td>After baseline has finished successfully, generate all function thresholds from the actual baseline data factored with the extend factor value.</td></tr>
<tr><td>[11]</td><td>Gen. now - cavitation</td><td>Based on the selections, generate cavitation thresholds from the actual baseline date.</td></tr>
</table>
</div>

### 45-46 Threshold Limits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Limits OK</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Clear the threshold limit warning when the threshold is at an acceptable level.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Limits OK</td><td></td></tr>
<tr><td>[1]</td><td>Limits Exceeded</td><td></td></tr>
</table>
</div>

## 5.35.6 45-5* Sensor Config.

Select the analog input for sensor and unit configuration.

### 45-50 Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select an analog input source for receiving sensor signals. Scaling of analog inputs is performed as defined in parameter group 6-** Analog In/Out. For more information on parameter group 6-** Analog In/Out, refer to the drive-specific programming guide.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>Analog Input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog Input 54</td><td></td></tr>
<tr><td>[3]</td><td>Analog Input X30/11</td><td></td></tr>
<tr><td>[4]</td><td>Analog Input X30/12</td><td></td></tr>
<tr><td>[5]</td><td>Analog Input X42/1</td><td></td></tr>
</table>
</div>

![](../_img/p0663-11.png){width=701px}

<span id="page-664"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Analog Input X42/3</td><td></td></tr>
<tr><td>[7]</td><td>Analog Input X42/5</td><td></td></tr>
<tr><td>[8]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[9]</td><td>Analog Input X49/1</td><td></td></tr>
<tr><td>[10]</td><td>Analog Input X49/3</td><td></td></tr>
<tr><td>[11]</td><td>Analog Input X49/5</td><td></td></tr>
</table>
</div>

**Table 77: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-50.0</td><td>Sensor 1 vibration configuration</td></tr>
<tr><td>45-50.1</td><td>Sensor 2 vibration configuration</td></tr>
<tr><td>45-50.2</td><td>Sensor 3 vibration configuration</td></tr>
<tr><td>45-50.3</td><td>Sensor 4 vibration configuration</td></tr>
</table>
</div>

### 45-51 Sensor 1 Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use the parameter to set unit of monitoring signals from the sensor. The unit is specified on the vibration sensor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>mm/s</td><td></td></tr>
<tr><td>[2]</td><td>inch/s</td><td></td></tr>
<tr><td>[3]</td><td>m/s2</td><td></td></tr>
<tr><td>[4]</td><td>g</td><td></td></tr>
<tr><td>[5]</td><td>bar</td><td></td></tr>
<tr><td>[6]</td><td>psi</td><td></td></tr>
<tr><td>[7]</td><td>Pa</td><td></td></tr>
<tr><td>[8]</td><td>kPa</td><td></td></tr>
<tr><td>[9]</td><td>MPa</td><td></td></tr>
<tr><td>[10]</td><td>kg/cm2</td><td></td></tr>
<tr><td>[11]</td><td>inHg</td><td></td></tr>
<tr><td>[12]</td><td>m3/h</td><td></td></tr>
<tr><td>[13]</td><td>US gpm</td><td></td></tr>
<tr><td>[14]</td><td>l/h</td><td></td></tr>
<tr><td>[15]</td><td>cfm</td><td></td></tr>
</table>
</div>

<span id="page-665"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-50.0</td><td>Sensor 1 vibration configuration</td></tr>
<tr><td>45-50.1</td><td>Sensor 2 vibration configuration</td></tr>
<tr><td>45-50.2</td><td>Sensor 3 vibration configuration</td></tr>
<tr><td>45-50.3</td><td>Sensor 4 vibration configuration</td></tr>
</table>
</div>

## 5.35.7 45-6* Stator Res. Setting

### 45-60 Active Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>2%</td><td><strong>Parameter type:</strong></td><td>0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to activate the resonance region supply imbalance control. Enter the threshold offset value from the baseline data.

### 45-61 Load Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Absolute</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Absolute</td><td>Absolute value specified in parameter 45-33 Alarm High is considered as notification threshold.</td></tr>
<tr><td>[1]</td><td>Offset</td><td>Notification threshold is a sum of the computed baseline data and the offset values specified in parameter 45-33 Alarm High through parameter 45-38 Alarm Low.</td></tr>
<tr><td>[2]</td><td>Factor</td><td>Threshold limits is calculated as baseline data * factor value specified in parameter 45-33 Alarm High through parameter 45-38 Alarm Low.</td></tr>
</table>
</div>

### 45-62 Load Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 45-63 Imbalance Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.50%</td><td><strong>Parameter type:</strong></td><td>Range, 0.05 - 10%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 45-64 Imbalance Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
</table>
</div>

![](../_img/p0665-13.png){width=701px}

<span id="page-666"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual value of the supply imbalance.

### 45-65 DC-link Ripple Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.35%</td><td><strong>Parameter type:</strong></td><td>0.05 - 10%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When the motor output frequency matches the frequency of the DC-link voltage ripple, the threshold offset value activates.

### 45-66 DC-link Ripple Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual value of the DC-link voltage ripple.

## 5.35.8 45-8* Cavitation Config.

### 45-81 Signature Gain

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1.0</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 10.0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The cavitation signature varies depending on the pump type, size, and construction. Set a gain value for adjusting the magnitude of the cavitation signature. If the cavitation signature is higher than 10–20%, set a lower gain. Changing the gain requires repeating the baseline.

### 45-82 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>3.0 s</td><td><strong>Parameter type:</strong></td><td>0.1 - 25.0 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The cavitation signature varies depending on pump type, size, and construction. Set a time constant for filtering the cavitation signature. If very dynamic cavitation signature occurs, select a high time constant value as it provides heavy filtering. Changing the time constant requires that the baseline is repeated.

### 45-83 Fluctuation Limits

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [3]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-667"></span>

Rapid changes in pump speed, load, or grid voltage magnitude can create false-positive events of cavitation. Set the limit for accepted fluctuation within speed, load, and grid. If the limit is exceeded, the cavitation detection function is put on hold until the fluctuation disappears.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>45-83.1</td><td>Speed fluctuation limits. Default value is 0.1.</td></tr>
<tr><td>45-83.2</td><td>Load fluctuation limits. Default value is 1.5.</td></tr>
<tr><td>45-83.3</td><td>Grid fluctuation limits. Default value is 3.0.</td></tr>
</table>
</div>

### 45-89 Cavitation [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of cavitation signature, which indicates the level of turbulence in the pump. This value is used for baseline and monitoring.

## 5.35.9 45-9* Actual Readouts

The parameters in this group are readout parameters showing the actual monitoring values.

### 45-90 Stator [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual stator monitor value at motor output speed.

### 45-91 Load [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual load monitor value at motor output speed.

### 45-92 Sensor 1 [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual sensor 1 monitor value in % at motor output speed.

### 45-93 Sensor 1 [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0667-20.png){width=701px}

<span id="page-668"></span>

This parameter shows the actual sensor 1 monitor value in the selected unit at motor output speed.

### 45-94 Sensor 2 [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual sensor 2 monitor value in % at motor output speed.

### 45-95 Sensor 2 [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual sensor 2 monitor value in the selected unit at motor output speed.

### 45-96 Sensor 3 [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual sensor 3 value in % at motor output speed.

### 45-97 Sensor 3 [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual sensor 3 monitor value in the selected unit at motor output speed.

### 45-98 Sensor 4 [%]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual sensor 4 monitor value in % at motor output speed.

### 45-99 Sensor 4 [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual sensor 4 monitor value in the selected unit at motor output speed.

<span id="page-669"></span>
