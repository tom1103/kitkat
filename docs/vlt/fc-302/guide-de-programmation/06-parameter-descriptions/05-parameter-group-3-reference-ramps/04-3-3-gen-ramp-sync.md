# 6.5.4 3-3* Gen Ramp & Sync

NOTE:

The following parameters are only available in FC 302:

l Parameter 3-30 Min. Speed Ramp Time

## 3-30 Min. Speed Ramp Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Use this parameter for torque mode. Enter the acceleration time from 0 RPM to the low motor speed limit set in parameter 4-11 Motor Speed Low Limit. Ensure that the output current required for achieving the ramp-up time dies not exceed the limit set in parameter 4-18 Current Limit.

## 3-32 Ramp Speed Ref

|**Default value:**|0 RPM|**Parameter type:**|Range, 0 - 1000000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter a value to specify the ramp speed reference. When 0 is specified, the ramp speed is selected based on the settings in parameter 1-23 Motor Frequency for induction motors and parameter 1-25 Motor Nominal Speed for synchronous motors. When a value greater than 0 is specified, the ramp speed reference is used to accelerate or decelerate irrespectively of motor type or data.

## 3-33 Sync Mode & Start Behavior

|**Default value:**|[0] Relative Sync|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the type of synchronization and start mechanism for synchronization mode. Marker synchronization is enabled when options [10] Marker Shortest, [11] Marker Catch Up, or [12] Marker Slow Down is selected.

<span id="page-156"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Relative Sync.|The follower position is locked to the master position at start, then<br>Enable Reference is active.|
|[1]|Relative Re-Sync.|The position of the follower drive stays locked to the master<br>drive's position when Enable Reference is active, though the drive<br>is stopped or coasted. For example, when the drive is restarted<br>after an alarm, the follower drive realigns with the master drive.|
|[2]|Absolute Sync.|The position of the follower drive is always locked to the position<br>of the master drive.|
|[10]|Marker Shortest|Controls the behavior of the 1st marker synchronization. Marker<br>synchronization start-up behavior depends on parameter3-34<br>Marker Distance:<br>l<br>When parameter3-34 Marker Distance= 0 (OFF), the 1st<br>follower marker is aligned with the 1st master marker.<br>l<br>When parameter3-34 Marker Distance> 0, the 1st follower<br>marker is aligned with the closest master marker to accelerate<br>or decelerate to the correct position by a maximum of half the<br>marker distance.|
|[11]|Marker Catch Up|Select this option to accelerate the follower to reach the position<br>of the previous master marker during marker synchronization.|
|[12]|Marker Slow Down|Select this option to decelerate the follower to align with the<br>subsequent master marker during marker synchronization.|
|[13]|Mar. Dis. Meas. Fo.|Select this option to measure the follower marker distance while<br>synchronizing without marker correction, when the master<br>is running. The measured follower marker distance is set in<br>parameter3-34 Marker Distance.|
|[14]|Mar. Dis. Meas. Ma.|Select this option to measure master marker distance while<br>synchronizing without marker correction, when the master is<br>running. The measured master marker distance is set in parameter<br>3-34 Marker Distance.|
|[15]|Mar. meas. shortest|Continuous measurement of distance between master and<br>follower marker where the behavior depends on parameter3-34<br>Marker Distance.<br>l<br>Parameter3-34 Marker Distance= 0 (OFF): Distance is measure<br>between the 1st follower marker and the 1st master marker no<br>matter which one comes first, this is considered as the 1st pair<br>of markers. Distance will then be measured between every<br>following pairs of master and follower markers.|
|||l<br>Parameter3-34 Marker Distance> 0: At every follower marker<br>distance is measured to the closest master marker.<br>The result of the measurement is updated in parameter18-24<br>Marker Po. Offsetin position units as defined in parameter group<br>17-0* Encoder Interface.|

<span id="page-157"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[16]|Mar. meas. catch up|Continuous measurement of distance between master<br>and follower marker. At every follower marker the distance<br>is measured to the latest master marker. The result of the<br>measurement is updated in parameter18-24 Marker Po. Offset<br>in position units as defined in parameter group17-0* Encoder<br>Interface.|
|[17]|Mar. meas. slow down|Continuous measurement of distance between master and<br>follower marker. At every master marker the distance is measured<br>to the latest follower maker. The result of the measurement is<br>updated in parameter18-24 Marker Po. Offsetin position units as<br>defined in parameter group17-0* Encoder Interface.|
|[20]|CAM|Synchronizing according to the profile defined by parameter3-36<br>CAM Master Tableand parameter3-37 CAM Follower Table.|
|[21]|CAM offset|Synchronizing according to the profile defined by parameter3-36<br>CAM Master Tableand parameter3-37 CAM Follower Tablewith<br>master offset defined in parameter3-26 Master Offset.|

## 3-34 Marker Distance

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.3X or newer.

Enter the approximate distance between 2 markers. To measure the marker distance for follower or master marker, select the corresponding marker measuring function in parameter 3-33 Sync. Mode & Start Behavior. Marker distance is in position units as defined in parameter group 17-1* Inc. Enc. Interface. The value is converted to the position units of the follower using the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator. Configure the marker distance to utilize the marker window function.

## 3-35 Marker Window

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Range, 0 - par. 3-34|
|---|---|---|---|
||||AbsolutePositionUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

<span id="page-158"></span>

Make sure to configure parameter 3-34 Marker Distance. The marker window function is only active when the marker distance is set. Enter the window size around the expected marker position where the marker is accepted. The marker window is used for both master and follower marker and the position units are as defined in parameter group 17-7* Position Scaling. Master position value is converted to follower position units using the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator.

## 3-36 CAM Master Table

|**Default value:**|0|**Parameter type:**|Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

Master position which together with the corresponding element of parameter 3-37 CAM Follower Table forms a CAM position point.

## 3-37 CAM Follower Table

|**Default value:**|0|**Parameter type:**|Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

Follower position which together with the corresponding element of parameter 3-36 CAM Master Table forms a CAM position point.

## 3-38 CAM Curve Table

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[1]|Linear|Connects the CAM table point with a straight line, corresponds to<br>a fixed gear ratio between master and follower.|
|[2]|Poly x'order|Connects the CAM table points with an x-order polynomial where<br>x is determined by the number of consecutive points of this type.|
|[3]|Poly 2'order|Connects the CAM table points with a 2nd order polynomial.|
|[4]|Poly 3'order|Connects the CAM table points with a 3rd order polynomial.|

<span id="page-159"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[5]|Poly 4'order|Connects the CAM table points with a 4th order polynomial. At<br>least 2 consecutive CAM table points of this type are required to<br>use this selection.|
|[6]|Poly 5'order|Connects the CAM table points with a 5th order polynomial. At<br>least 3 consecutive CAM table points of this type are required to<br>use this selection.|
|[8]|Sine|Connects the CAM table points with a full sine wave.|
|[9]|Cosine|Connects the CAM table points with a full cosine wave.|
|[10]|End|Always select this option for the last point of the curve.|
|3-39 CAM Foll|ower Gain||

|**Default value:**|100.0|**Parameter type:**|Range, 0.0 - 500.0%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.7X or newer.

The follower table is multiplied by this gain which can be adjusted while running.
