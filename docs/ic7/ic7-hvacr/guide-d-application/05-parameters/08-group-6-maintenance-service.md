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

P 6.1.1.3 Control Unit Temperature

Shows the temperature of the control unit.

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

S 6.2.4 Manifest

<span id="page-281"></span>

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

![](../_img/p0281-13.png){width=720px}

<span id="page-282"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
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

**NOTICE**

A small set of events cannot be reset by the auto reset functionality, either because of safety reasons or because the events are critical for the lifetime of the drive.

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

<span id="page-283"></span>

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

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2001|**Unit:**|h|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 6.5.3 Energy Consumption

Shows the energy consumed.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|2002|**Unit:**|kWh|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

#### P 6.5.4 Ground Faults

Shows the total number of ground faults.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 50000)|
|---|---|---|---|
|**Parameter Number:**|2004|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

#### P 6.5.5 Overvoltage Faults

Shows the total number of overvoltage faults.

<span id="page-284"></span>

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

For instructions on how to create a backup using MyDrive® Insight, see <u>Backing up the Drive.</u>

<span id="page-285"></span>

#### S 6.7.2 Restore

Restore parameters from a backup or to factory settings.

For instructions on how to restore the system configuration using the control panel, see <u>Restoring the System Configuration Using the Control Panel.</u>

For instructions on how to restore the system configuration using MyDrive® Insight, see <u>Restoring the Backup to the Drive.</u>

#### S 6.7.3 Existing Backups

Shows the existing backups of the parameters.

## Group 6.8 Preventive Maintenance

### Setting Up Preventive Maintenance

When setting up the parameters with the control panel or MyDrive Insight, the parameters are grouped in screens as shown in the following picture.

![](../_img/p0285-10.png){width=682px}

**Figure 90: Preventive Maintenance Parameters in MyDrive Insight**

1. Define the maintenance _Trigger Type_ .

Select how the need for maintenance is determined. There are 4 trigger types:

   - ¢ Disabled (default)

   - ¢ Running Hours (the running hours of the motor)

   - ¢ Operation Hours (the running hours of the drive)

   - ¢ Number of Starts

2. Define the maintenance _Interval_ . The interval is the number of hours or number of motor starts after which maintenance is called for.

3. Press _Apply_ to finish setting the parameters.

<span id="page-286"></span>

When a need for maintenance is triggered, the drive issues a warning and shows the maintenance request in MyDrive Insight and on the control panel.

To remove the maintenance request, the notification must be acknowledged by clicking _OK_ in MyDrive Insight or pressing the [ _OK_ ] button on the control panel. Acknowledging removes the warning and schedules a new service trigger with the same values (for example, 1000 running hours).

![](../_img/p0286-03.png){width=682px}

**Figure 91: Maintenance Warning in MyDrive Insight**

![](../_img/p0286-05.png){width=682px}

![](../_img/p0286-06.png){width=250px}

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

<span id="page-287"></span>

**Table 44: Fieldbus Trigger Parameters**

|**Parameter name**|**Parameter number**|
|---|---|
|Preventive Maintenance Trigger 1|7002|
|Preventive Maintenance Trigger 2|7026|
|Preventive Maintenance Trigger 3|7013|
|Preventive Maintenance Trigger 4|7014|
|Preventive Maintenance Trigger 5|7029|
|Preventive Maintenance Trigger 6|7031|
|Preventive Maintenance Trigger 7|7032|
|Preventive Maintenance Trigger 8|7033|
|Preventive Maintenance Trigger 9|7034|
|Preventive Maintenance Trigger 10|7035|

**Table 45: Fieldbus Maintenance Interval Parameters**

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

**Table 46: Preventive Maintenance Status Word Parameter**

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

<span id="page-288"></span>

**Table 46: Preventive Maintenance Status Word Parameter -** (continued)

|**Bit**|**Description**|
|---|---|
|8|Service request item 9|
|9|Service request item 10|

The requests can be acknowledged via the fieldbus with the Preventive Maintenance Acknowledge Word (No. 7043) parameter. The bits of the word in the parameter represent each of the 10 maintenance items in the same way.

## Group 6.10 Expert Tools

### Group 6.10.2 Cyber Security

#### P 6.10.2.1 Max. Login Attempts

Set the maximum number of failed login attempts before lockout.

|**Default Value:**|10|**Parameter Type:**|Range (0 — 255)|
|---|---|---|---|
|**Parameter Number:**|5900|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

#### P 6.10.2.2 Login Cooldown Time

Set the time period during which all login attempts are blocked after an excessive number of failed attempts.

|**Default Value:**|5|**Parameter Type:**|Range (1 — 1440)|
|---|---|---|---|
|**Parameter Number:**|5901|**Unit:**|min|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

#### P 6.10.2.3 Security Event Log IP

Set the IP address of the server to which a security event is logged.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|5902|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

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

![](../_img/p0288-21.png){width=701px}

<span id="page-289"></span>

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
