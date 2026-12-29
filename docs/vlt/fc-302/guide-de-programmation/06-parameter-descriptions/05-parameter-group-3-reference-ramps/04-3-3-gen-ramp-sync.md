# 6.5.4 3-3* Gen Ramp & Sync

NOTE:

The following parameters are only available in FC 302:

l Parameter 3-30 Min. Speed Ramp Time

## 3-30 Min. Speed Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for torque mode. Enter the acceleration time from 0 RPM to the low motor speed limit set in parameter 4-11 Motor Speed Low Limit. Ensure that the output current required for achieving the ramp-up time dies not exceed the limit set in parameter 4-18 Current Limit.

## 3-32 Ramp Speed Ref

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a value to specify the ramp speed reference. When 0 is specified, the ramp speed is selected based on the settings in parameter 1-23 Motor Frequency for induction motors and parameter 1-25 Motor Nominal Speed for synchronous motors. When a value greater than 0 is specified, the ramp speed reference is used to accelerate or decelerate irrespectively of motor type or data.

## 3-33 Sync Mode & Start Behavior

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Relative Sync</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the type of synchronization and start mechanism for synchronization mode. Marker synchronization is enabled when options [10] Marker Shortest, [11] Marker Catch Up, or [12] Marker Slow Down is selected.

<span id="page-156"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Relative Sync.</td><td>The follower position is locked to the master position at start, then Enable Reference is active.</td></tr>
<tr><td>[1]</td><td>Relative Re-Sync.</td><td>The position of the follower drive stays locked to the master drive's position when Enable Reference is active, though the drive is stopped or coasted. For example, when the drive is restarted after an alarm, the follower drive realigns with the master drive.</td></tr>
<tr><td>[2]</td><td>Absolute Sync.</td><td>The position of the follower drive is always locked to the position of the master drive.</td></tr>
<tr><td>[10]</td><td>Marker Shortest</td><td>Controls the behavior of the 1st marker synchronization. Marker synchronization start-up behavior depends on parameter 3-34 Marker Distance:<br>• When parameter 3-34 Marker Distance = 0 (OFF), the 1st follower marker is aligned with the 1st master marker.<br>• When parameter 3-34 Marker Distance &gt; 0, the 1st follower marker is aligned with the closest master marker to accelerate or decelerate to the correct position by a maximum of half the marker distance.</td></tr>
<tr><td>[11]</td><td>Marker Catch Up</td><td>Select this option to accelerate the follower to reach the position of the previous master marker during marker synchronization.</td></tr>
<tr><td>[12]</td><td>Marker Slow Down</td><td>Select this option to decelerate the follower to align with the subsequent master marker during marker synchronization.</td></tr>
<tr><td>[13]</td><td>Mar. Dis. Meas. Fo.</td><td>Select this option to measure the follower marker distance while synchronizing without marker correction, when the master<br>is running. The measured follower marker distance is set in parameter 3-34 Marker Distance.</td></tr>
<tr><td>[14]</td><td>Mar. Dis. Meas. Ma.</td><td>Select this option to measure master marker distance while synchronizing without marker correction, when the master is running. The measured master marker distance is set in parameter 3-34 Marker Distance.</td></tr>
<tr><td>[15]</td><td>Mar. meas. shortest</td><td>Continuous measurement of distance between master and follower marker where the behavior depends on parameter 3-34 Marker Distance.<br>• Parameter 3-34 Marker Distance = 0 (OFF): Distance is measure between the 1st follower marker and the 1st master marker no matter which one comes first, this is considered as the 1st pair of markers. Distance will then be measured between every following pairs of master and follower markers.<br>• Parameter 3-34 Marker Distance &gt; 0: At every follower marker distance is measured to the closest master marker.<br>The result of the measurement is updated in parameter 18-24 Marker Po. Offset in position units as defined in parameter group 17-0* Encoder Interface.</td></tr>
</table>
</div>

<span id="page-157"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[16]</td><td>Mar. meas. catch up</td><td>Continuous measurement of distance between master<br>and follower marker. At every follower marker the distance<br>is measured to the latest master marker. The result of the measurement is updated in parameter 18-24 Marker Po. Offset<br>in position units as defined in parameter group 17-0* Encoder Interface.</td></tr>
<tr><td>[17]</td><td>Mar. meas. slow down</td><td>Continuous measurement of distance between master and follower marker. At every master marker the distance is measured to the latest follower maker. The result of the measurement is updated in parameter 18-24 Marker Po. Offset in position units as defined in parameter group 17-0* Encoder Interface.</td></tr>
<tr><td>[20]</td><td>CAM</td><td>Synchronizing according to the profile defined by parameter 3-36 CAM Master Table and parameter 3-37 CAM Follower Table.</td></tr>
<tr><td>[21]</td><td>CAM offset</td><td>Synchronizing according to the profile defined by parameter 3-36 CAM Master Table and parameter 3-37 CAM Follower Table with master offset defined in parameter 3-26 Master Offset.</td></tr>
</table>
</div>

## 3-34 Marker Distance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Enter the approximate distance between 2 markers. To measure the marker distance for follower or master marker, select the corresponding marker measuring function in parameter 3-33 Sync. Mode & Start Behavior. Marker distance is in position units as defined in parameter group 17-1* Inc. Enc. Interface. The value is converted to the position units of the follower using the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator. Configure the marker distance to utilize the marker window function.

## 3-35 Marker Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 3-34 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-158"></span>

Make sure to configure parameter 3-34 Marker Distance. The marker window function is only active when the marker distance is set. Enter the window size around the expected marker position where the marker is accepted. The marker window is used for both master and follower marker and the position units are as defined in parameter group 17-7* Position Scaling. Master position value is converted to follower position units using the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator.

## 3-36 CAM Master Table

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

Master position which together with the corresponding element of parameter 3-37 CAM Follower Table forms a CAM position point.

## 3-37 CAM Follower Table

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

Follower position which together with the corresponding element of parameter 3-36 CAM Master Table forms a CAM position point.

## 3-38 CAM Curve Table

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>Linear</td><td>Connects the CAM table point with a straight line, corresponds to a fixed gear ratio between master and follower.</td></tr>
<tr><td>[2]</td><td>Poly x'order</td><td>Connects the CAM table points with an x-order polynomial where x is determined by the number of consecutive points of this type.</td></tr>
<tr><td>[3]</td><td>Poly 2'order</td><td>Connects the CAM table points with a 2nd order polynomial.</td></tr>
<tr><td>[4]</td><td>Poly 3'order</td><td>Connects the CAM table points with a 3rd order polynomial.</td></tr>
</table>
</div>

<span id="page-159"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[5]|Poly 4'order|Connects the CAM table points with a 4th order polynomial. At<br>least 2 consecutive CAM table points of this type are required to<br>use this selection.|
|[6]|Poly 5'order|Connects the CAM table points with a 5th order polynomial. At<br>least 3 consecutive CAM table points of this type are required to<br>use this selection.|
|[8]|Sine|Connects the CAM table points with a full sine wave.|
|[9]|Cosine|Connects the CAM table points with a full cosine wave.|
|[10]|End|Always select this option for the last point of the curve.|
|3-39 CAM Follower Gain|||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100.0</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - 500.0%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

The follower table is multiplied by this gain which can be adjusted while running.
