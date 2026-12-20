# Group 5.31 Pump Features

## Group 5.31.1 Flow Monitoring

## Group 5.31.1.1 Flow Monitor Status

### P 5.31.1.1.1 No-Flow Power

Shows the actual calculated No-Flow Power at the current speed.

|**Default Value:**|NA|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|6624|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read Only|

P 5.31.1.1.2 No-Flow Status

<span id="page-215"></span>

Indicates if a no-flow situation has occurred.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6637|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Detected|The situation is not detected.|
|1|Detected|The situation is detected.|

### P 5.31.1.1.3 Dry-Run Status

Indicates if a dry-run situation has occurred and there is no water in the pump.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6638|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Detected|The situation is not detected.|
|1|Detected|The situation is detected.|

### P 5.31.1.1.4 End of Curve Status

Indicates if an end-of-curve situation has occurred.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6639|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Not Detected|The situation is not detected.|
|1|Detected|The situation is detected.|

### P 5.31.1.1.5 No-Flow Output

Select an output for indicating that 'No-Flow' is detected.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4212|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.1.1.6 Dry-Run Output

Select an output for indicating that 'Dry-Run' is detected.

<span id="page-216"></span>

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4211|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.1.1.7 End of Curve Output

Select an output for indicating that 'End of Curve' is detected.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4210|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.1.1.8 Sleep Mode Output

Select an output for indicating that the drive is in Sleep Mode.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4215|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.1.1.9 No-Flow Boost Active Output

Select an output for indicating that a no-flow boost is active.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6556|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.1.1.10 Flow Confirmation Fault Output

Select an output for indicating that a flow confirmation fault is active.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6558|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.31.1.3 Power Curve

### P 5.31.1.3.1 Guided Power Curve Generation

Initiate a guide to support acquiring the two speed points for a power curve.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6077|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off|The feature is disabled.|
|1|On||

![](../../_img/p0216-20.png){width=701px}

<span id="page-217"></span>

### P 5.31.1.3.2 Correction Factor

Set a correction factor for the Power Curve. This factor is used to tune No-Flow and Dry-Run detections based on the power curve.

|**Default Value:**|1.05|**Parameter Type:**|Range (0.01 — 4)|
|---|---|---|---|
|**Parameter Number:**|6623|**Unit:**|PercentageFromFraction|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.1.3.3 Low Point Power

Enter the power at the low point in a forced no-flow situation, at around 50% of maximum speed.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|6620|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.1.3.4 High Point Power

Enter the power at the high point in a forced no-flow situation, at around 85% of maximum speed.

|**Default Value:**|–|**Parameter Type:**|Range (0.00 — \*)|
|---|---|---|---|
|**Parameter Number:**|6621|**Unit:**|kW|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.1.3.5 Low Speed Point

Set the low speed value that defines the Power Curve.

|**Default Value:**|25|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6622|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.1.3.6 High Speed Point

Set the high speed value that defines the Power Curve.

|**Default Value:**|50|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6226|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 5.31.1.4 No-Flow

### P 5.31.1.4.1 No-Flow Detection Mode

Choose the method to detect a no-flow situation.

|**Default Value:**|0|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6062|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

<span id="page-218"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Boost Detection|Detects by boosting the setpoint at specified intervals, and<br>monitors the feedback.|
|2|Power Detection|Detects when the actual power of the motor falls below the<br>measured power curve.|
|3|Low Speed Detection|Detects when the motor operates below the speed set in No-Flow<br>Speed Limit.|

### P 5.31.1.4.2 No-Flow Response

Select the desired response in case a no-flow situation occurs. If no-flow is a desired or expected state, Sleep Mode could be a relevant response.

|**Default Value:**|0 (Sleep Mode)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6031|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Sleep Mode||
|3|Warning|The drive issues a warning.|
|9|Fault, Ramp down to stop|Event will trigger fault state, motor ramped to stop and entry|
|||added to event history log.|

### P 5.31.1.4.3 No-Flow Speed Limit

Set the speed limit which triggers a no-flow situation.

|**Default Value:**|–|**Parameter Type:**|Range (\* — 100)|
|---|---|---|---|
|**Parameter Number:**|6002|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.1.4.4 Detection Time

Set the on reference duration before setpoint is boosted.

|**Default Value:**|60|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|6003|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.1.4.5 No-Flow Delay

Set the time delay before No-Flow is activated after going below the No-Flow Speed Limit.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|6004|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.1.4.6 Setpoint Percent Boost Value

<span id="page-219"></span>

Set the percentage by which the setpoint increases when the setpoint boost is active.

|**Default Value:**|0.05|**Parameter Type:**|Range (\* — 1)|
|---|---|---|---|
|**Parameter Number:**|6007|**Unit:**|PercentageFromFraction|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.1.4.7 No-Flow Boost Timeout

Set the maximum boost time.

|**Default Value:**|60|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|6020|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.1.4.8 Sleep Mode With Boost

Set the boost before entering Sleep Mode. The drive must run in process controller mode, No-Flow Response must be set to Sleep Mode, and No-Flow Mode must be power detection or low speed detection.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6635|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

## Group 5.31.1.5 Dry-Run

### P 5.31.1.5.1 Dry-Run

Enable the Dry-Run monitor.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6625|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.31.1.5.2 Dry-Run Response

Select the Dry-Run Response.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6626|**Unit:**|–|

![](../../_img/p0219-20.png){width=720px}

<span id="page-220"></span>

|**Data Type:**<br>he following are the|UINT<br>selections for the parameter.|**Access Type:**<br>Read/Write|
|---|---|---|
|**Selection Number**|**Selection Name**|**Selection Description**|
|3|Warning|The drive issues a warning.|
|9|Fault, Ramp down to stop|Event will trigger fault state, motor ramped to stop and entry<br>added to event history log.|

The following are the selections for the parameter.

### P 5.31.1.5.3 Dry-Run Delay

Set the time delay before Dry-Run is triggered after going below the Power Curve at maximum motor speed.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|6627|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

## Group 5.31.1.6 Sleep Mode

### P 5.31.1.6.1 Sleep Mode Terminal

Select a digital input terminal for triggering Sleep Mode.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5040|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.31.1.6.2 Minimum Run Time

Set the minimum time that the drive must run before Sleep Mode can be activated.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|5041|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.1.6.3 Minimum Sleep Time

Set the minimum time that the drive stays in Sleep Mode.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|5042|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.1.6.4 Wake up Margin

Set the percent margin of the setpoint which is compared to the feedback. Relevant in process controller mode only.

|**Default Value:**|0.1|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|5043|**Unit:**|PercentageFromFraction|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.1.6.5 Wake up Reference

<span id="page-221"></span>

Set the reference which will trigger wake up from Sleep Mode.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>6199|**Unit:**|Hz|
|**Data Type:**<br>REAL|**Access Type:**|Read/Write|

## Group 5.31.1.7 End of Curve

### P 5.31.1.7.1 End of Curve

Enable the End of Curve monitor.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6109|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.31.1.7.2 End of Curve Response

Select the End of Curve Response.

|**Default Value:**|3 (Warning)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|6107|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|3|Warning||
|9|Fault, Ramp down to stop|Event will trigger fault state, motor ramped to stop and entry|
|||added to event history log.|

### P 5.31.1.7.3 End of Curve Delay

Set the time delay before the End of Curve function is activated after reaching the end of the curve.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|6099|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.1.7.4 End of Curve Tolerance

Set the percentage of the setpoint that the pressure can fall below before the End of Curve function is triggered.

|**Default Value:**<br>0.02|**Parameter Type:**|Range (0 — 0.3)|
|---|---|---|
|**Parameter Number:**<br>6108|**Unit:**|PercentageFromFraction|

![](../../_img/p0221-20.png){width=720px}

<span id="page-222"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|

## Group 5.31.1.8 Flow Confirmation

### P 5.31.1.8.1 Flow Switch Input Terminal

Select the digital input terminal to which the flow switch is connected.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4885|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.1.8.2 Flow Confirmation Mode

Select the Flow Confirmation mode.

|**Default Value:**|0 (Confirmation and Monitoring)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4886|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Confirmation and Monitoring||
|1|Confirmation Only||

### P 5.31.1.8.3 Flow Confirmation Response

Select the response type if there is no confirmed flow.

|**Default Value:**|9 (Fault, Ramp down to stop)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4889|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|9|Fault, Ramp down to stop|Event will trigger fault state, motor ramped to stop and entry<br>added to event history log.|
|10|Fault, Coast|The event triggers a fault, immediately coasts the motor, and an<br>entry is added to the event history log.|

### P 5.31.1.8.4 Flow Confirmation Validation Time

Set the maximum time that the motor is allowed to run without any flow.

|**Default Value:**|15|**Parameter Type:**|Range (5 — 10000)|
|---|---|---|---|
|**Parameter Number:**|4887|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

<span id="page-223"></span>

## Group 5.31.2 Multi-Pump Control

## Group 5.31.2.1 Multi-Pump Control Status

### P 5.31.2.1.1 MPC Status

Shows the status of the Multi Pump Controller.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5362|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Inactive|Multi Pump Control is not selected as the Operation Mode.|
|1|Off|Multi-pump system is off.|
|2|Running|Multi-pump system is running.|
|3|Staging|Multi-pump system is staging an additional pump.|
|4|Destaging|Multi-pump system is destaging a running pump.|
|5|Stopping|Multi-pump system is stopping all pumps.|
|6|Running with fault|Multi-pump system continues to run while the drive is in fault<br>state.|

### P 5.31.2.1.2 Number of Fixed-Speed Pumps Running

Shows the number of fixed-speed pumps that are running.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 5)|
|---|---|---|---|
|**Parameter Number:**|5331|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read Only|

### P 5.31.2.1.3 Fixed-Speed Pump 1 Status

Shows the status of fixed-speed pump 1. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5340|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Running||
|2|Locked||
|3|Not Configured||

<span id="page-224"></span>

### P 5.31.2.1.4 Fixed-Speed Pump 2 Status

Shows the status of fixed-speed pump 2. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5341|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Running||
|2|Locked||
|3|Not Configured||

### P 5.31.2.1.5 Fixed-Speed Pump 3 Status

Shows the status of fixed-speed pump 3. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5342|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Running||
|2|Locked||
|3|Not Configured||

### P 5.31.2.1.6 Fixed-Speed Pump 4 Status

Shows the status of fixed-speed pump 4. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5343|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Running||

<span id="page-225"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|2|Locked||
|3|Not Configured||

### P 5.31.2.1.7 Fixed-Speed Pump 5 Status

Shows the status of fixed-speed pump 5. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5344|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Off||
|1|Running||
|2|Locked||
|3|Not Configured||

### P 5.31.2.1.8 Fixed-Speed Pump 1 Running Hours

Shows running hours of fixed-speed pump 1.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|5350|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.1.9 Fixed-Speed Pump 2 Running Hours

Shows running hours of fixed-speed pump 2.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|5351|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.1.10 Fixed-Speed Pump 3 Running Hours

Shows running hours of fixed-speed pump 3.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 1000000)|
|---|---|---|---|
|**Parameter Number:**|5352|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.1.11 Fixed-Speed Pump 4 Running Hours

Shows running hours of fixed-speed pump 4.

|**Default Value:**<br>0<br>**Parameter Type:**<br>Range (0 — 1000000)|
|---|

<span id="page-226"></span>

|**Parameter Number:**|5353|**Unit:**|h|
|---|---|---|---|
|**Data Type:**<br>5.31.2.1.12 Fixed-S|UDINT<br>peed Pump 5 Running Hours|**Access Type:**|Read/Write|
|hows running hours o<br>**Default Value:**|f fixed-speed pump 5.<br>0|**Parameter Type:**|Range (0 — 1000000)|
|**Parameter Number:**|5354|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.1.12 Fixed-Speed Pump 5 Running Hours

Shows running hours of fixed-speed pump 5.

### P 5.31.2.1.13 Fixed-Speed Pump 1 Number of Starts

Shows the number of times the fixed-speed pump 1 has started.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65500)|
|---|---|---|---|
|**Parameter Number:**|5357|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 5.31.2.1.14 Fixed-Speed Pump 2 Number of Starts

Shows the number of times the fixed-speed pump 2 has started.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65500)|
|---|---|---|---|
|**Parameter Number:**|5358|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 5.31.2.1.15 Fixed-Speed Pump 3 Number of Starts

Shows the number of times the fixed-speed pump 3 has started.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65500)|
|---|---|---|---|
|**Parameter Number:**|5359|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 5.31.2.1.16 Fixed-Speed Pump 4 Number of Starts

Shows the number of times the fixed-speed pump 4 has started.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65500)|
|---|---|---|---|
|**Parameter Number:**|5360|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

### P 5.31.2.1.17 Fixed-Speed Pump 5 Number of Starts

Shows the number of times the fixed-speed pump 5 has started.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65500)|
|---|---|---|---|
|**Parameter Number:**|5361|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

<span id="page-227"></span>

## Group 5.31.2.2 General Settings

### P 5.31.2.2.1 Maximum Number of Fixed-Speed Pumps

Set the number of available fixed-speed pumps. A maximum of 5 fixed-speed pumps are supported.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 5)|
|---|---|---|---|
|**Parameter Number:**|5325|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

### P 5.31.2.2.2 General Fault Response

Select the response of the Multi Pump Controller to a general fault. The response to system faults such as Live Zero, No-Flow, Dry-Run, End of Curve, and Flow Confirmation is not configurable. System faults turn off all pumps.

|**Default Value:**|0 (Turn Off Variable-Speed Pump)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5356|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Turn Off Variable-Speed Pump|Turn off only the variable-speed pump and continue operating|
|||the fixed-speed pumps.|
|1|Turn Off All Pumps|Turn off the variable-speed pump and all fixed-speed pumps.|

### P 5.31.2.2.3 Motor Start Type

Select the motor start type that fits the application.

|**Default Value:**|0 (Direct on Line)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5363|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Direct on Line|Select this for motors that are connected directly to the grid.|
|1|Softstarter|Select this if the pumps are connected to a softstarter.|

## Group 5.31.2.3 Pump Configuration

P 5.31.2.3.1 Fixed-Speed Pump 1 Terminal

Select an output terminal for fixed-speed pump 1.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5320|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

P 5.31.2.3.2 Fixed-Speed Pump 2 Terminal

Select an output terminal for fixed-speed pump 2.

<span id="page-228"></span>

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5321|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.2.3.3 Fixed-Speed Pump 3 Terminal

Select an output terminal for fixed-speed pump 3.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5322|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.2.3.4 Fixed-Speed Pump 4 Terminal

Select an output terminal for fixed-speed pump 4.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5323|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.31.2.3.5 Fixed-Speed Pump 5 Terminal

Select an output terminal for fixed-speed pump 5.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5324|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.31.2.3.6 Fixed-Speed Pump 1 Interlock

Select the input to lock or unlock fixed-speed pump 1.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>5335|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

### P 5.31.2.3.7 Fixed-Speed Pump 2 Interlock

Select the input to lock or unlock fixed-speed pump 2.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5336|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.2.3.8 Fixed-Speed Pump 3 Interlock

Select the input to lock or unlock fixed-speed pump 3.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5337|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

![](../../_img/p0228-20.png){width=701px}

<span id="page-229"></span>

### P 5.31.2.3.9 Fixed-Speed Pump 4 Interlock

Select the input to lock or unlock fixed-speed pump 4.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5338|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.2.3.10 Fixed-Speed Pump 5 Interlock

Select the input to lock or unlock fixed-speed pump 5.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5339|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

## Group 5.31.2.4 Staging Settings

### P 5.31.2.4.1 Staging Mode

Select the staging mode. While staging, the drive ramps down in speed, and while destaging, the drive ramps up in speed. The staging mode defines when the process control takes over again. For rapid staging, that happens earlier.

|**Default Value:**|0 (Normal)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5334|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Normal|During staging/destaging, the drive speed ramps down/up until<br>an impact in the feedback signal is observed, signaling that<br>a fixed-speed pump is started/stopped, and then changes to<br>process control again.|
|1|Rapid Staging|During staging/destaging, the drive speed ramps to the staging/<br>destaging speed (defined by the Staging/Destaging threshold)<br>and then changes to process control again.|

### P 5.31.2.4.2 Staging Bandwidth

Set the bandwidth within which the pressure is allowed to operate before staging or destaging the fixed-speed pumps.

|**Default Value:**|0.2|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|5326|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.2.4.3 Fault Staging Bandwidth

Set the staging bandwidth that is applied when the variable-speed pump is halted due to a fault. A wider staging bandwidth is needed to avoid frequent staging and destaging.

|**Default Value:**<br>0.4|**Parameter Type:**|Range (0 — 200000)|
|---|---|---|
|**Parameter Number:**<br>5355|**Unit:**|CustomProcessUnit|

![](../../_img/p0229-19.png){width=720px}

<span id="page-230"></span>

|**Data Type:**<br>REAL<br>**Access Type:**|Read/Write|
|---|---|

### P 5.31.2.4.4 Staging Delay

Set the time for which the system feedback must remain below the operating range before a fixed-speed pump is turned on.

|**Default Value:**|15|**Parameter Type:**|Range (0 — 3000)|
|---|---|---|---|
|**Parameter Number:**|5327|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.4.5 Destaging Delay

Set the time for which the system feedback must remain above the operating range before a fixed-speed pump is turned off.

|**Default Value:**|15|**Parameter Type:**|Range (0 — 3000)|
|---|---|---|---|
|**Parameter Number:**|5328|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.4.6 Staging Threshold

Set a percentage between the maximum and minimum speed limits to determine the speed at which the fixed-speed pump is staged.

|**Default Value:**|0.9|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|5333|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.2.4.7 Destaging Threshold

Set a percentage between the maximum and minimum speed limits to determine the speed at which the fixed-speed pump is destaged.

|**Default Value:**|0.5|**Parameter Type:**|Range (0 — 1)|
|---|---|---|---|
|**Parameter Number:**|5332|**Unit:**|%|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.2.4.8 Override Bandwidth

Set the bandwidth within which the pressure is allowed to operate before an immediate staging or destaging of fixed-speed pumps.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 10000)|
|---|---|---|---|
|**Parameter Number:**|5329|**Unit:**|CustomProcessUnit|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.2.4.9 Override Stabilization Time

Set the timer for allowing the system pressure to stabilize after staging a fixed-speed pump.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 300)|
|---|---|---|---|
|**Parameter Number:**|5330|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.4.10 Softstarter Ramp Up Delay

<span id="page-231"></span>

Set the delay between staging a softstarter and ramping down the lead pump. This can help eliminate any pressure surges.

|**Default Value:**|2|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|5364|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### P 5.31.2.4.11 Softstarter Ramp Down Delay

Set the delay between destaging a softstarter and ramping up the lead pump. This can help eliminate any pressure surges.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 200)|
|---|---|---|---|
|**Parameter Number:**|5365|**Unit:**|s|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

## Group 5.31.3 Deragging Function

## Group 5.31.3.1 Derag Status

### P 5.31.3.1.1 Derag Active

Indicates whether the deragging function is currently active.

|**Default Value:**|NA|**Parameter Type:**|Range (False — True)|
|---|---|---|---|
|**Parameter Number:**|9100|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read Only|

### P 5.31.3.1.2 Derag Output

Selects which output will indicate when the deragging function is active.

|**Default Value:**<br>–|**Parameter Type:**|Selection|
|---|---|---|
|**Parameter Number:**<br>9103|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read/Write|

## Group 5.31.3.2 General Settings

### P 5.31.3.2.1 Enable Deragging

Select whether the deragging function is allowed to run.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9107|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### P 5.31.3.2.2 Derag Trigger

Selects when the derag function executes: on Start signal, Stop signal, or Both.

<span id="page-232"></span>

|**Default Value:**|0|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9106|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Start|Enables deragging when the Start signal is received.|
|2|Stop|Enables deragging when the Stop signal is received.|

### P 5.31.3.2.3 Derag Input

Selects which input will trigger and latch the deragging function to start.

|**Default Value:**|–|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|9109|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.3.2.4 Derag Forward Speed

Sets the pump speed for the forward direction during deragging cycles.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|9105|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.3.2.5 Derag Reverse Speed

Sets the pump speed for the reverse direction during deragging cycles.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 1000)|
|---|---|---|---|
|**Parameter Number:**|9108|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 5.31.3.2.6 Derag Cycles

Number of deragging cycles the drive will execute.

|**Default Value:**|1|**Parameter Type:**|Range (1 — 10)|
|---|---|---|---|
|**Parameter Number:**|9101|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

### P 5.31.3.2.7 Derag Run Time

Time the drive runs at derag speed during each pulse.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 3600)|
|---|---|---|---|
|**Parameter Number:**|9104|**Unit:**|s|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 5.31.3.2.8 Derag Delay Time

<span id="page-233"></span>

Pause duration between deragging pulses. Allows the pump contents to settle before the next pulse begins.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 600)|
|---|---|---|---|
|**Parameter Number:**|9102|**Unit:**|s|
|**Data Type:**|UINT|**Access Type:**|Read/Write|
