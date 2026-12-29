# 5.36 Parameter Group 46- CBM Adv. Thresholds

## 5.36.1 46-0* History

The parameters in this group hold threshold history, such as timestamps of the last modification.

### 46-00 Last Change Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the time stamp of the latest modification to a notification threshold.

**Table 80: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Threshold history of stator winding.</td></tr>
<tr><td>[1]</td><td>Threshold history of load envelope</td></tr>
<tr><td>[2]</td><td>Threshold history of sensor 1 vibration</td></tr>
<tr><td>[3]</td><td>Threshold history of sensor 2 vibration</td></tr>
<tr><td>[4]</td><td>Threshold history of sensor 3 vibration</td></tr>
<tr><td>[5]</td><td>Threshold history of sensor 4 vibration</td></tr>
<tr><td>[6]</td><td>Threshold history of cavitation</td></tr>
</table>
</div>

## 5.36.2 46-0* General

### 46-07 Monitoring Min Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter monitors the minimum speed as defined in parameter 45-45 Threshold Generation.

### 46-08 Monitoring Max Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter monitors the maximum speed as defined in parameter 45-45 Threshold Generation.

### 46-09 Monitoring Speeds

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the 20 speed points in RPM. By default, the baseline minimum speed is considered.

<span id="page-670"></span>

## 5.36.3 46-1* Timing

### 46-10 Alarm Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the time in seconds to define the duration during which the alarm is not triggered. When the value which is monitored exceeds or falls below the alarm threshold for more than the time specified in the parameter, an alarm is triggered. Alarm time is the amount of time in seconds a monitoring state should be over the alarm threshold before triggering an alarm.

**Table 81: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>46-10.0</td><td>Timing of stator winding</td></tr>
<tr><td>46-10.1</td><td>Timing of load envelope</td></tr>
<tr><td>46-10.2</td><td>Timing of sensor 1 vibration</td></tr>
<tr><td>46-10.3</td><td>Timing of sensor 2 vibration</td></tr>
<tr><td>46-10.4</td><td>Timing of sensor 3 vibration</td></tr>
<tr><td>46-10.5</td><td>Timing of sensor 4 vibration</td></tr>
<tr><td>46-10.6</td><td>Timing of cavitation</td></tr>
</table>
</div>

### 46-11 Warning S2 Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the time in seconds to define the duration during which the warning S2 is not triggered. When the value which is monitored exceeds or falls below the warning S2 threshold for more than the time specified in the parameter, a warning S2 is triggered.

**Table 82: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>46-11.0</td><td>Timing of stator winding</td></tr>
<tr><td>46-11.1</td><td>Timing of load envelope</td></tr>
<tr><td>46-11.2</td><td>Timing sensor 1 vibration</td></tr>
<tr><td>46-11.3</td><td>Timing sensor 2 vibration</td></tr>
<tr><td>46-11.4</td><td>Timing sensor 3 vibration</td></tr>
<tr><td>46-11.5</td><td>Timing sensor 4 vibration</td></tr>
<tr><td>46-11.6</td><td>Timing of cavitation</td></tr>
</table>
</div>

### 46-12 Warning S1 Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0670-14.png){width=701px}

<span id="page-671"></span>

Set the time in seconds to define the duration during which the warning S1 is not triggered. When the value, which is monitored, exceeds or falls below the warning S1 threshold for more than the time specified in the parameter, a warning S1 is triggered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>46-12.0</td><td>Timing of stator winding</td></tr>
<tr><td>46-12.1</td><td>Timing of load envelope</td></tr>
<tr><td>46-12.2</td><td>Timing of sensor 1 vibration</td></tr>
<tr><td>46-12.3</td><td>Timing of sensor 2 vibration</td></tr>
<tr><td>46-12.4</td><td>Timing of sensor 3 vibration</td></tr>
<tr><td>46-12.5</td><td>Timing of sensor 4 vibration</td></tr>
<tr><td>46-12.6</td><td>Timing of cavitation</td></tr>
</table>
</div>

### 46-13 Interpolation Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Linear</td><td><strong>Parameter type:</strong></td><td>Option, Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the type of interpolation parameter to construct accurate speed points.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linear</td><td>Select this option for stator and load monitoring.</td></tr>
<tr><td>[1]</td><td>Staircase</td><td>Select this option for vibration monitoring.</td></tr>
</table>
</div>

**Table 84: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>46-13.0</td><td>Interpolation type of stator winding</td></tr>
<tr><td>46-13.1</td><td>Interpolation type of load envelope</td></tr>
<tr><td>46-13.2</td><td>Interpolation type of sensor 1 vibration</td></tr>
<tr><td>46-13.3</td><td>Interpolation type of sensor 2 vibration</td></tr>
<tr><td>46-13.4</td><td>Interpolation type of sensor 3 vibration</td></tr>
<tr><td>46-13.5</td><td>Interpolation type of sensor 4 vibration</td></tr>
<tr><td>46-13.6</td><td>Interpolation type of cavitation</td></tr>
</table>
</div>

## 5.36.4 46-2* Stator

### 46-20 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a high alarm for stator monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a high alarm is triggered. The parameter contains 20 index values to manually configure Stator Winding Monitoring Alarm High Threshold for each individual speed point.

<span id="page-672"></span>

### 46-21 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a warning S2 alarm for stator monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in warning S2 time, a high warning S2 is triggered. The parameter contains 20 index values to manually configure Stator Winding Monitoring Warning S2 High Threshold for each individual speed point.

### 46-22 Stator Warning S1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a high warning S1 for stator monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in warning S1 time, a high warning S1 is triggered. The parameter contains 20 index values which can be used to manually configure Stator Winding Monitoring Warning S1 High Threshold for each individual speed point.

### 46-23 Resonance Active

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0672-09.png){width=191px}

### 46-24 Resonance Load

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

## 5.36.5 46-3* Load

Use the parameters in this group to enter, adjust, and display threshold values for load envelope monitoring function.

### 46-30 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a high alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a high alarm is triggered. The parameter contains 20 index values which can be used to manually configure Load Alarm High Threshold for each individual speed point.

### 46-31 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
</table>
</div>

![](../_img/p0672-19.png){width=701px}

<span id="page-673"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a high warning S2 for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in warning S2 time, a warning S2 high is triggered. The parameter contains 20 index values which can be used to manually configure Load Warning S2 High Threshold for each individual speed point.

### 46-32 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a high warning S1 for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in warning S1 time, a high warning S1 is triggered. The parameter contains 20 index values which can be used to manually configure Load Warning S1 High Threshold for each individual speed point.

### 46-33 Warning S1 Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low S1 warning for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in warning S1 time, a low S1 warning is triggered. The parameter contains 20 index values which can be used to manually configure Load Warning S1 Low Threshold for each individual speed point.

### 46-34 Warning S2 Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low S2 warning for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in warning S2 time, a low S2 warning is triggered. The parameter contains 20 index values which can be used to manually configure Load Warning S2 Low Threshold for each individual speed point.

### 46-35 Alarm Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Load Alarm Low Threshold for each individual speed point.

<span id="page-674"></span>

## 5.36.6 46-4* Sensor 1

### 46-40 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Vibration 1 Alarm High Threshold for each individual speed point.

### 46-41 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Vibration 1 Warning S2 High Threshold for each individual speed point.

### 46-42 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Vibration 1 Warning S2 High Threshold for each individual speed point.

### 46-43 Warning Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 46-44 Alarm Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-675"></span>

## 5.36.7 46-5* Sensor 2

### 46-50 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Vibration 2 Alarm High Threshold for each individual speed point.

### 46-51 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Vibration 2 Warning S2 High Threshold for each individual speed point.

### 46-52 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Vibration 2 Alarm High Threshold for each individual speed point.

### 46-53 Warning Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 46-54 Alarm Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-676"></span>

## 5.36.8 46-6* Sensor 3

### 46-60 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a low alarm for load envelope monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a low alarm is triggered. The parameter contains 20 index values which can be used to manually configure Vibration 2 Alarm High Threshold for each individual speed point.

### 46-61 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a warning S2 notification for monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a warning S2 high is triggered. The parameter contains 20 index values which can be used to manually configure warning S2 high threshold for each individual speed point.

### 46-62 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a warning stage 1 high notification for monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a high warning is triggered. The parameter contains 20 index values which can be used to manually configure Warning S1 High Threshold for each individual speed point.

### 46-63 Warning Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 46-64 Alarm Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-677"></span>

## 5.36.9 46-7* Sensor 4

Use the parameters in this group to enter, adjust, and show threshold values for Sensor 4 monitoring function.

### 46-70 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a alarm high notification for monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a high alarm is triggered. The parameter contains 20 index values which can be used to manually configure alarm high threshold for each individual speed point.

### 46-71 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a warning stage 2 high notification for monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a high warning is triggered. The parameter contains 20 index values which can be used to manually configure Warning stage 2 high threshold for each individual speed point.

### 46-72 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the threshold value which defines a warning stage 1 high notification for monitoring. When the value of the monitored value exceeds the threshold specified in the parameter for the duration of time specified in alarm time, a high warning is triggered. The parameter contains 20 index values which can be used to manually configure warning stage 1 high threshold for each individual speed point.

### 46-73 Warning Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

### 46-74 Alarm Low

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-678"></span>

## 5.36.10 46-8* Cavitation

### 46-80 Alarm High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Upper threshold limit for cavitation monitoring at each monitoring speed points. An alarm high notification is issued if the threshold is exceeded.

### 46-81 Warning S2 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Upper threshold limit for cavitation monitoring at each monitoring speed points. A warning S2 high notification is issued if the threshold is exceeded.

### 46-82 Warning S1 High

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Upper threshold limit for cavitation monitoring at each monitoring speed points. A warning S1 high notification is issued if the threshold is exceeded.
