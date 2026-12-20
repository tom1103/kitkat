# Group 6 Maintenance & Service

## Maintenance & Service Overview

This parameter group contains parameters exclusively related to status, events, and backup and restore.

## Group 6.1 Status

### Group 6.1.1 Maintenance & Service

#### P 6.1.1.1 Last Fault Number

Shows the number of the most recent active fault.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|1610|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

#### P 6.1.1.2 Last Warning Number

Shows the number of the most recent active warning.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|1609|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

#### P 6.1.1.3 Control Unit Temperature

Shows the temperature of the control unit.

<span id="page-277"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (-50 — 200)|
|---|---|---|---|
|**Parameter Number:**|2952|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|

## Group 6.2 Software Information

#### P 6.2.1 Application Version

Shows the version of the application software.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|151|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|–|

#### S 6.2.4 Manifest

## Group 6.4 Events

### Group 6.4.3 Event Simulation

#### P 6.4.3.1 Simulate Event

Select a response to trigger a simulated event.

|**Default Value:**|0 (No Action)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1400|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No Action|No event is triggered.|
|1|Response 1|Activate event response 1.|
|2|Response 2|Activate event response 2.|
|3|Response 3|Activate event response 3.|
|4|Response 4|Activate event response 4.|
|5|Response 5|Activate event response 5.|
|6|Response 6|Activate event response 6.|
|7|Response 7|Activate event response 7.|
|8|Response 8|Activate event response 8.|
|9|Response 9|Activate event response 9.|
|10|Response 10|Activate event response 10.|

#### P 6.4.3.2 Simulate Persisting Event

Select a response to trigger a persisting simulated event. Set back to 0 to allow a reset.

<span id="page-278"></span>

|**Default Value:**|0 (No Action)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1401|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No Action|No event is triggered.|
|1|Response 1|Activate event response 1.|
|2|Response 2|Activate event response 2.|
|3|Response 3|Activate event response 3.|
|4|Response 4|Activate event response 4.|
|5|Response 5|Activate event response 5.|
|6|Response 6|Activate event response 6.|
|7|Response 7|Activate event response 7.|
|8|Response 8|Activate event response 8.|
|9|Response 9|Activate event response 9.|
|10|Response 10|Activate event response 10.|

#### P 6.4.3.3 Simulate Event Number

Set the number of the event to be simulated.

|**Default Value:**|5260|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|1402|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### Group 6.4.4 Auto Reset

The automatic reset function enables the resetting of events without the need for a manual reset operation. This function is enabled with parameter 6.4.4.1 Auto Reset.

When the function is enabled, a timer starts when an event requiring a reset is first triggered. An automatic reset is attempted at the end of each time interval. If any event requiring a reset is still active, the automatic reset attempt does not succeed, and the timer continues running. Once the maximum number of automatic reset attempts is reached, the automatic reset function stops, and a manual reset is required to clear the events.

If all events are reset (through either an automatic or manual reset), the function resets the number of attempts and stops the timer. The next event to trigger will begin a new cycle.

**NOTICE**

Before activating any automatic fault reset functions or changing limit values, make sure that no dangerous situations can occur after restart. If the auto reset function is activated, the device connected to the drive output starts automatically after an automatic fault reset.

<span id="page-279"></span>

**NOTICE** A small set of events cannot be reset by the auto reset functionality, either because of safety reasons or because the events are critical for the lifetime of the drive.

#### P 6.4.4.1 Auto Reset

Enable the automatic resetting of faults.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1405|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

#### P 6.4.4.2 Auto Reset Max Attempts

Set the maximum number of automatic resets that is allowed before a manual reset is required. 0 means the drive will auto reset infinite times. Some events can not be auto reset due to hardware protection or for safety reasons.

|**Default Value:**|3|**Parameter Type:**|Range (0 — 20)|
|---|---|---|---|
|**Parameter Number:**|1406|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 6.4.4.3 Auto Reset Time Interval

Set the time interval from when an event happens to when it is automatically reset.

|**Default Value:**|10|**Parameter Type:**|Range (1 — 600)|
|---|---|---|---|
|**Parameter Number:**|1407|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 6.5 Operational Counters

#### P 6.5.1 Control Unit On Time

Shows the total operating time for the control unit.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2000|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 6.5.2 Power Unit On Time

Shows the total operating time for the power unit. The counter only increments if the DC link is powered.

|**Default Value:**<br>0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|
|**Parameter Number:**<br>2001|**Unit:**|h|

![](../_img/p0279-20.png){width=720px}

<span id="page-280"></span>

|**Data Type:**<br>UDINT|**Access Type:**|Read Only|
|---|---|---|
|6.5.3 Energy Consumption<br>hows the energy consumed.<br>**Default Value:**<br>0|**Parameter Type:**|Range (0 — 4294967295)|
|**Parameter Number:**<br>2002|**Unit:**|kWh|
|**Data Type:**<br>UDINT<br>6.5.4 Ground Faults<br>hows the total number of ground faults.|**Access Type:**|Read Only|
|**Default Value:**<br>0|**Parameter Type:**|Range (0 — 50000)|
|**Parameter Number:**<br>2004|**Unit:**|–|
|**Data Type:**<br>UINT|**Access Type:**|Read Only|

#### P 6.5.3 Energy Consumption

Shows the energy consumed.

#### P 6.5.4 Ground Faults

Shows the total number of ground faults.

#### P 6.5.5 Overvoltage Faults

Shows the total number of overvoltage faults.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2005|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

#### P 6.5.6 Overcurrent Faults

Shows the total number of overcurrent faults.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2006|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

#### P 6.5.7 Short Circuit Faults

Shows the total number of short-circuit faults.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2007|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

#### P 6.5.8 Number Of Starts

Shows the number of starts of the motor.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2008|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

<span id="page-281"></span>

#### P 6.5.9 Active Running Hours

Shows the total number of active running hours of the motor.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2009|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 6.5.10 Motor Operation Below 10 Hz

Shows the number of hours of running below 10 Hz output frequency. Low speed operation with full load may decrease motor lifetime.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2010|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

## Group 6.7 Backup & Restore

#### S 6.7.1 Backup

Create a backup of parameters.

For instructions on how to create a backup using the control panel, see <u>Making a System Backup Using the Control Panel.</u>

For instructions on how to create a backup using MyDrive® Insight, see _iC7 MyDrive Insight Application Guide_ .

#### S 6.7.2 Restore

Restore parameters from a backup or to factory settings.

For instructions on how to restore the system configuration using the control panel, see <u>Restoring the System Configuration Using the Control Panel.</u>

For instructions on how to restore the system configuration using MyDrive® Insight, see _iC7 MyDrive Insight Application Guide_ .

#### S 6.7.3 Existing Backups

Shows the existing backups of the parameters.

## Group 6.8 Preventive Maintenance

### Setting Up Preventive Maintenance

When setting up the parameters with the control panel or MyDrive Insight, the parameters are grouped in screens as shown in the following picture.

<span id="page-282"></span>

![](../_img/p0282-01.png){width=682px}

**Figure 90: Preventive Maintenance Parameters in MyDrive Insight**

1. Define the maintenance _Trigger Type_ .

Select how the need for maintenance is determined. There are 4 trigger types:

   - ¢ Disabled (default)

   - ¢ Running Hours (the running hours of the motor)

   - ¢ Operation Hours (the running hours of the drive)

   - ¢ Number of Starts

2. Define the maintenance _Interval_ . The interval is the number of hours or number of motor starts after which maintenance is called for.

3. Press _Apply_ to finish setting the parameters.

When a need for maintenance is triggered, the drive issues a warning and shows the maintenance request in MyDrive Insight and on the control panel.

To remove the maintenance request, the notification must be acknowledged by clicking _OK_ in MyDrive Insight or pressing the [ _OK_ ] button on the control panel. Acknowledging removes the warning and schedules a new service trigger with the same values (for example, 1000 running hours).

<span id="page-283"></span>

![](../_img/p0283-01.png){width=682px}

**Figure 91: Maintenance Warning in MyDrive Insight**

![](../_img/p0283-03.png){width=682px}

*Figure 92: Maintenance Warning on the Control Panel*

### Group 6.8.1 Preventive Maintenance Status

#### P 6.8.1.1 Preventive Maintenance status word

Shows the current status of the preventive maintenance services. Bit 0 represents item 1, bit 1 represents item 2, and so on.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7042|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

#### P 6.8.1.2 Preventive Maintenance acknowledge word

Acknowledge a preventive maintenance service request. To acknowledge request 1, set bit 0, for request 2, set bit 1, and so on. The bits are automatically reset.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7043|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### Maintenance Request Notification and Acknowledging by Fieldbus

Preventive maintenance triggers and maintenance interval parameters can be set via the fieldbus with these parameters:

**Table 42: Fieldbus Trigger Parameters**

|**Parameter name**|**Parameter number**|
|---|---|
|Preventive Maintenance Trigger 1|7002|
|Preventive Maintenance Trigger 2|7026|

<span id="page-284"></span>

**Table 42: Fieldbus Trigger Parameters -** (continued)

|**Parameter name**|**Parameter number**|
|---|---|
|Preventive Maintenance Trigger 3|7013|
|Preventive Maintenance Trigger 4|7014|
|Preventive Maintenance Trigger 5|7029|
|Preventive Maintenance Trigger 6|7031|
|Preventive Maintenance Trigger 7|7032|
|Preventive Maintenance Trigger 8|7033|
|Preventive Maintenance Trigger 9|7034|
|Preventive Maintenance Trigger 10|7035|

**Table 43: Fieldbus Maintenance Interval Parameters**

|**Parameter name**|**Parameter number**|
|---|---|
|Preventive Maintenance Interval 1|7003|
|Preventive Maintenance Interval 2|7025|
|Preventive Maintenance Interval 3|7017|
|Preventive Maintenance Interval 4|7018|
|Preventive Maintenance Interval 5|7019|
|Preventive Maintenance Interval 6|7037|
|Preventive Maintenance Interval 7|7038|
|Preventive Maintenance Interval 8|7039|
|Preventive Maintenance Interval 9|7040|
|Preventive Maintenance Interval 10|7041|

The maintenance request can also be read via the fieldbus with the Preventive Maintenance Status Word (No. 7042) parameter. The bits of the word represent each of the 10 maintenance items.

**Table 44: Preventive Maintenance Status Word Parameter**

|**Bit**|**Description**|
|---|---|
|0|Service request item 1|
|1|Service request item 2|
|2|Service request item 3|
|3|Service request item 4|
|4|Service request item 5|
|5|Service request item 6|
|6|Service request item 7|
|7|Service request item 8|
|8|Service request item 9|
|9|Service request item 10|

<span id="page-285"></span>

The requests can be acknowledged via the fieldbus with the Preventive Maintenance Acknowledge Word (No. 7043) parameter. The bits of the word in the parameter represent each of the 10 maintenance items in the same way.

## Group 6.9 Condition-based Monitoring

### Group 6.9.1 Stator Monitor

#### S 6.9.1.4 Baseline Wizard

This guide will initiate the collection of baseline data. Thresholds will be calculated, and the monitor will be enabled when the collection of the baseline data has completed.

### Group 6.9.1.1 Status

#### P 6.9.1.1.1 Monitor Status

Shows the current status of the monitor.

|**Default Value:**|0 (Operational)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29001|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Operational|Monitor is enabled but not actively monitoring data yet.|
|1|Operational at Steady State|Monitor is enabled and monitoring data.|
|2|Ready|Monitor is ready to be enabled.|
|3|Unavailable|Monitor is currently unavailable.|
|4|Unavailable Missing Thresholds|Monitor is unavailable because no thresholds have been<br>configured. Run a baseline to generate thresholds.|
|255|Unknown|The monitor is currently in an unknown state.|

#### P 6.9.1.1.2 Monitor Event Status

Shows the current event level of the monitor.

|**Default Value:**|0 (None)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29006|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No event is active.|
|1|Info|The condition for an info event is currently active.|
|2|Warning|The condition for a warning event is currently active.|
|3|Fault|The condition for a fault event is currently active.|

P 6.9.1.1.3 Monitor Actual Value

<span id="page-286"></span>

Shows the actual value (Y-axis value) of the monitor, if the monitor is in running state.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29004|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 6.9.1.1.4 Monitor Actual Reference Value

Shows the actual reference value (X-axis) of the monitor, if the monitor is in running state.

|**Default Value:**|–|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|29005|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### P 6.9.1.1.5 Baseline Status

Shows the current status of the baseline.

|**Default Value:**|0 (Ready)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29002|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Ready|Baseline is ready to be started.|
|1|Running|Baseline is currently running but not collecting data yet.|
|2|Running with Auto Stop|Baseline is currently running with auto stop enabled but not<br>collecting data yet.|
|3|Paused|Baseline is currently paused.|
|4|Unavailable|Baseline is currently unavailable.|
|5|Running at Steady State|Baseline is currently running and collecting data.|
|6|Running with Auto Stop at Steady State|Baseline is currently running with auto stop enabled and<br>collecting data.|
|255|Unknown|The baseline is currently in an unknown state.|

#### P 6.9.1.1.6 Baseline Remaining Time

Shows the remaining time for the baseline.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29003|**Unit:**|–|
|**Data Type:**|TIME|**Access Type:**|Read Only|

### Group 6.9.1.2 Configuration

#### P 6.9.1.2.1 Monitor Enable

Enables or disables the monitor.

<span id="page-287"></span>

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29007|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disable the current parameter.|
|1|Enabled|Enable the current parameter.|

#### P 6.9.1.2.2 Steady State Delay

Time delay before the monitor enters steady state. Samples are only collected in the steady state. Increase the delay to prevent fluctuations in the condition indicator after ramping.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|29011|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 6.9.1.2.3 Condition Indicator

Shows the name of the signal being used for condition status.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29008|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read Only|

#### P 6.9.1.2.4 Reference Indicator

Shows the name of the signal being used as the reference for condition monitoring.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29009|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read Only|

#### P 6.9.1.2.5 Custom Monitor Name

Shows the configured name for the monitor.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29010|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read Only|

### Group 6.9.1.3 Baseline Settings

#### P 6.9.1.3.1 Baseline Operation

Select an operation to perform on the baseline (edge-triggered).

|**Default Value:**|0 (No Operation)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29015|**Unit:**|–|

![](../_img/p0287-20.png){width=720px}

<span id="page-288"></span>

|**Data Type:**|USINT|**Access Type:**<br>Read/Write|
|---|---|---|
|he following are the<br>**Selection Number**|selections for the parameter.<br>**Selection Name**|**Selection Description**|
|0|No Operation|Operations are edge-triggered. When reading this parameter, the<br>value will always be 'No Operation'.|
|1|Start|Starts the baseline operation.|
|2|Start with Auto Stop|Starts the baseline operation with auto stop enabled, which<br>automatically stops the baseline and generates thresholds when<br>the configured duration has elapsed.|
|11|Stop|Stops the baseline operation and saves the results to history.|
|12|Stop and Calculate|Stops the baseline operation, saves the results to history, and<br>calculates thresholds based on the collected data.|
|13|Cancel|Cancels the baseline operation and discards any collected data.|
|21|Pause|Pauses the baseline operation.|
|22|Resume|Resumes a paused baseline operation.|

The following are the selections for the parameter.

#### P 6.9.1.3.2 Baseline Status

Shows the current status of the baseline.

|**Default Value:**|0 (Ready)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29002|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Ready|Baseline is ready to be started.|
|1|Running|Baseline is currently running but not collecting data yet.|
|2|Running with Auto Stop|Baseline is currently running with auto stop enabled but not<br>collecting data yet.|
|3|Paused|Baseline is currently paused.|
|4|Unavailable|Baseline is currently unavailable.|
|5|Running at Steady State|Baseline is currently running and collecting data.|
|6|Running with Auto Stop at Steady State|Baseline is currently running with auto stop enabled and<br>collecting data.|
|255|Unknown|The baseline is currently in an unknown state.|

#### P 6.9.1.3.3 Baseline Duration

Select the duration for which baseline data will be collected.

|**Default Value:**|0 (Manual Stop)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29016|**Unit:**|–|

![](../_img/p0288-11.png){width=701px}

<span id="page-289"></span>

|**Data Type:**<br>he following are the|UDINT<br>selections for the parameter.|**Access Type:**|Read/Write|
|---|---|---|---|
|**Selection Number**|**Selection Name**|**Selection Description**||
|0|Manual Stop|The baseline aquisition must|be interrupted manually.|
|7200|2 Hours|||
|14400|4 Hours|||
|28800|8 Hours|||
|86400|1 Day|||
|172800|2 Days|||
|432000|5 Days|||
|604800|1 Week|||
|1209600|2 Weeks|||
|2592000|1 Month|||

The following are the selections for the parameter.

#### P 6.9.1.3.4 Baseline Steady State Delay

Time delay before the monitor enters steady state. Samples are only collected at steady state. Increase the delay to avoid fluctuations in the condition indicator after ramping.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100)|
|---|---|---|---|
|**Parameter Number:**|29017|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 6.9.1.3.5 Baseline Start

Configure the start position of the reference value range for which baseline samples are to be collected.

|**Default Value:**|–|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|29012|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 6.9.1.3.6 Baseline End

Configure the end position of the reference value range for which baseline samples are to be collected.

|**Default Value:**|–|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|29013|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 6.9.1.3.7 Baseline Split Count

Configure the number of segments to split the reference value range into for baseline data collection.

|**Default Value:**|0|**Parameter Type:**|Range (1 — 100)|
|---|---|---|---|
|**Parameter Number:**|29014|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

![](../_img/p0289-15.png){width=720px}

<span id="page-290"></span>

### Group 6.9.1.5 Threshold Settings

#### Group 6.9.1.5.1 Common Settings

P 6.9.1.5.1.1 Monitor Type

Select the behavior type of the monitor.

|**Default Value:**|0 (Probability-based)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29018|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Probability-based||
|1|Event-based Staircase|Thresholds are staircase-shaped from split to split.|
|2|Event-based Linear Interpolation|Thresholds are linearly interpolated from split to split.|

##### P 6.9.1.5.1.2 Enable Over Fault

Enable or disable the over fault threshold.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29019|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disable the current parameter.|
|1|Enabled|Enable the current parameter.|

##### P 6.9.1.5.1.3 Enable Over Warning

Enable or disable the over warning threshold.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29020|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disable the current parameter.|
|1|Enabled|Enable the current parameter.|

##### P 6.9.1.5.1.4 Enable Over Info

Enable or disable the over info threshold.

|**Default Value:**<br>0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|

<span id="page-291"></span>

|**Parameter Number:**|29021|**Unit:**|–|
|---|---|---|---|
|**Data Type:**<br>he following are the s|USINT<br>elections for the parameter.|**Access Type:**|Read/Write|
|**Selection Number**|**Selection Name**|**Selection Description**||
|0|Disabled|Disable the current parameter.||
|1|Enabled|Enable the current parameter.||

The following are the selections for the parameter.

##### P 6.9.1.5.1.5 Enable Under Info

Enable or disable the under info threshold.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29022|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disable the current parameter.|
|1|Enabled|Enable the current parameter.|

##### P 6.9.1.5.1.6 Enable Under Warning

Enable or disable the under warning threshold.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29023|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disable the current parameter.|
|1|Enabled|Enable the current parameter.|

##### P 6.9.1.5.1.7 Enable Under Fault

Enable or disable the under fault threshold.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|29024|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disable the current parameter.|
|1|Enabled|Enable the current parameter.|

<span id="page-292"></span>

#### Group 6.9.1.5.2 Threshold Configuration Debug

##### P 6.9.1.5.2.1 Reference Indicator Debug Value

All of the other threshold configuration debug readouts are based on this value. This parameter can be used to sweep through the entire reference indicator range to see the corresponding threshold values.

|**Default Value:**|–|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|29033|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

P 6.9.1.5.2.2 Split Start Debug

This is the starting value for the split that contains the reference indicator debug value.

|**Default Value:**|–|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|29034|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 6.9.1.5.2.3 Split End Debug

This is the ending value for the split that contains the reference indicator debug value.

|**Default Value:**|–|**Parameter Type:**|Range (-2000 — 2000)|
|---|---|---|---|
|**Parameter Number:**|29035|**Unit:**|Hz|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 6.9.1.5.2.4 Over Fault Debug

This is the over fault threshold for the current reference indicator debug value.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29036|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 6.9.1.5.2.5 Over Warning Debug

This is the over warning threshold for the current reference indicator debug value.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29037|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

P 6.9.1.5.2.6 Over Info Debug

This is the over info threshold for the current reference indicator debug value.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29038|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 6.9.1.5.2.7 Under Info Debug

This is the under info threshold for the current reference indicator debug value.

<span id="page-293"></span>

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29039|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 6.9.1.5.2.8 Under Warning Debug

This is the under warning threshold for the current reference indicator debug value.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29040|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

##### P 6.9.1.5.2.9 Under Fault Debug

This is the under fault threshold for the current reference indicator debug value.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|29041|**Unit:**|–|
|**Data Type:**|REAL|**Access Type:**|Read Only|

#### Group 6.9.1.5.3 Probability-based Settings

P 6.9.1.5.3.1 Threshold Sensitivity

Sensitivity is a tuning parameter that limits the effects of variance in the windowed samples of fault determination.

|**Default Value:**|0|**Parameter Type:**|Range (1 — 300)|
|---|---|---|---|
|**Parameter Number:**|29026|**Unit:**|%|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

##### P 6.9.1.5.3.2 Threshold Window

Window size is the length of the window of samples that is observed to determine the fault condition. The larger the window size, the greater the confidence in the prediction, but the longer the observing will take.

|**Default Value:**|0|**Parameter Type:**|Range (500 — 65535)|
|---|---|---|---|
|**Parameter Number:**|29025|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### Group 6.9.1.5.4 Event-based Settings

P 6.9.1.5.4.1 Delay Over Fault

Configure the event-based delay for the over fault threshold. Increase delay time to reduce the sensitivity and vice versa.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|29027|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 6.9.1.5.4.2 Delay Over Warning

Configure the event-based delay for the over warning threshold. Increase delay time to reduce the sensitivity and vice versa.

|**Default Value:**<br>–<br>**Parameter Type:**|Range (0 — 100000)|
|---|---|

<span id="page-294"></span>

|**Parameter Number:**|29028|**Unit:**|s|
|---|---|---|---|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 6.9.1.5.4.3 Delay Over Info

Configure the event-based delay for the over info threshold. Increase delay time to reduce the sensitivity and vice versa.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|29029|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 6.9.1.5.4.4 Delay Under Info

Configure the event-based delay for the under info threshold. Increase delay time to reduce the sensitivity and vice versa.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|29030|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 6.9.1.5.4.5 Delay Under Warning

Configure the event-based delay for the under warning threshold. Increase delay time to reduce the sensitivity and vice versa.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|29031|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

##### P 6.9.1.5.4.6 Delay Under Fault

Configure the event-based delay for the under fault threshold. Increase to time delay reduce the sensitivity and vice versa.

|**Default Value:**|–|**Parameter Type:**|Range (0 — 100000)|
|---|---|---|---|
|**Parameter Number:**|29032|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

## Group 6.10 Expert Tools

Group 6.10.2 Cyber Security

#### P 6.10.2.1 Max. Login Attempts

Set the maximum number of failed login attempts before lockout.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 255)|
|---|---|---|---|
|**Parameter Number:**|5900|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

#### P 6.10.2.2 Login Cooldown Time

Set the time period during which all login attempts are blocked after an excessive number of failed attempts.

|**Default Value:**<br>5|**Parameter Type:**|Range (1 — 1440)|
|---|---|---|
|**Parameter Number:**<br>5901|**Unit:**|min|

![](../_img/p0294-22.png){width=701px}

<span id="page-295"></span>

|**Data Type:**<br>UDINT<br>6.10.2.3 Security Event Log IP<br>et the IP address of the server to which a security event is logged.|**Access Type:**|Read/Write|
|---|---|---|
|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|**Parameter Number:**<br>5902|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read/Write|

#### P 6.10.2.3 Security Event Log IP

Set the IP address of the server to which a security event is logged.

#### P 6.10.2.4 Security Event Log Port

Set the server port used for security event log transmissions.

|**Default Value:**|6514|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|5903|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 6.10.2.5 System Use Notification

Enter the system use notification message that is displayed on the login screen.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5908|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

#### P 6.10.2.6 HMI inactivity time

Set the HMI session inactivity timeout in minutes. If the logged-in HMI session is inactive for longer than this value, the user is automatically logged out. 0 disables the timeout.

|**Default Value:**|5|**Parameter Type:**|Range (0 — 1440)|
|---|---|---|---|
|**Parameter Number:**|5909|**Unit:**|min|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

### Group 6.10.3 Troubleshooting

#### P 6.10.3.2 Save Diagnostic Log

Select whether to save internal logs persistently for debugging. It is important to disable this parameter when troubleshooting is complete.

|**Default Value:**|False|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5905|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

<span id="page-296"></span>

#### P 6.10.3.3 Service Access

Temporarily enable special debug or service interfaces for maintenance. Automatically disabled after power cycle. Use with care: May expose sensitive functions and information.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5906|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|
