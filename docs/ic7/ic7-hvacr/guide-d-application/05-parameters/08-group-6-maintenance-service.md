# Group 6 Maintenance & Service

## Maintenance & Service Overview

This parameter group contains parameters exclusively related to status, events, and backup and restore.

## Group 6.1 Status

### Group 6.1.1 Maintenance & Service

#### P 6.1.1.1 Last Fault Number

Shows the number of the most recent active fault.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1610</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.1.1.2 Last Warning Number

Shows the number of the most recent active warning.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1609</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

P 6.1.1.3 Control Unit Temperature

Shows the temperature of the control unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-50 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2952</td><td><strong>Unit:</strong></td><td>°C</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## Group 6.2 Software Information

#### P 6.2.1 Application Version

Shows the version of the application software.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>151</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>–</td></tr>
</table>
</div>

S 6.2.4 Manifest

<span id="page-280"></span>

## Group 6.4 Events

### Group 6.4.3 Event Simulation

#### P 6.4.3.1 Simulate Event

Select a response to trigger a simulated event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No Action)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1400</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No Action</td><td>No event is triggered.</td></tr>
<tr><td>1</td><td>Response 1</td><td>Activate event response 1.</td></tr>
<tr><td>2</td><td>Response 2</td><td>Activate event response 2.</td></tr>
<tr><td>3</td><td>Response 3</td><td>Activate event response 3.</td></tr>
<tr><td>4</td><td>Response 4</td><td>Activate event response 4.</td></tr>
<tr><td>5</td><td>Response 5</td><td>Activate event response 5.</td></tr>
<tr><td>6</td><td>Response 6</td><td>Activate event response 6.</td></tr>
<tr><td>7</td><td>Response 7</td><td>Activate event response 7.</td></tr>
<tr><td>8</td><td>Response 8</td><td>Activate event response 8.</td></tr>
<tr><td>9</td><td>Response 9</td><td>Activate event response 9.</td></tr>
<tr><td>10</td><td>Response 10</td><td>Activate event response 10.</td></tr>
</table>
</div>

#### P 6.4.3.2 Simulate Persisting Event

Select a response to trigger a persisting simulated event. Set back to 0 to allow a reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No Action)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1401</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No Action</td><td>No event is triggered.</td></tr>
<tr><td>1</td><td>Response 1</td><td>Activate event response 1.</td></tr>
<tr><td>2</td><td>Response 2</td><td>Activate event response 2.</td></tr>
<tr><td>3</td><td>Response 3</td><td>Activate event response 3.</td></tr>
<tr><td>4</td><td>Response 4</td><td>Activate event response 4.</td></tr>
<tr><td>5</td><td>Response 5</td><td>Activate event response 5.</td></tr>
<tr><td>6</td><td>Response 6</td><td>Activate event response 6.</td></tr>
<tr><td>7</td><td>Response 7</td><td>Activate event response 7.</td></tr>
</table>
</div>

![](../_img/p0280-13.png){width=701px}

<span id="page-281"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>8</td><td>Response 8</td><td>Activate event response 8.</td></tr>
<tr><td>9</td><td>Response 9</td><td>Activate event response 9.</td></tr>
<tr><td>10</td><td>Response 10</td><td>Activate event response 10.</td></tr>
</table>
</div>

#### P 6.4.3.3 Simulate Event Number

Set the number of the event to be simulated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5260</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1402</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1405</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### P 6.4.4.2 Auto Reset Max Attempts

<span id="page-282"></span>

Set the maximum number of automatic resets that is allowed before a manual reset is required. 0 means the drive will auto reset infinite times. Some events can not be auto reset due to hardware protection or for safety reasons.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 20)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1406</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.4.4.3 Auto Reset Time Interval

Set the time interval from when an event happens to when it is automatically reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1407</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 6.5 Operational Counters

#### P 6.5.1 Control Unit On Time

Shows the total operating time for the control unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2000</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.2 Power Unit On Time

Shows the total operating time for the power unit. The counter only increments if the DC link is powered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2001</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.3 Energy Consumption

Shows the energy consumed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2002</td><td><strong>Unit:</strong></td><td>kWh</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.4 Ground Faults

Shows the total number of ground faults.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2004</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.5 Overvoltage Faults

Shows the total number of overvoltage faults.

<span id="page-283"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2005</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.6 Overcurrent Faults

Shows the total number of overcurrent faults.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2006</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.7 Short Circuit Faults

Shows the total number of short-circuit faults.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2007</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.8 Number Of Starts

Shows the number of starts of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2008</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.9 Active Running Hours

Shows the total number of active running hours of the motor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2009</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.5.10 Motor Operation Below 10 Hz

Shows the number of hours of running below 10 Hz output frequency. Low speed operation with full load may decrease motor lifetime.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2010</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

## Group 6.7 Backup & Restore

#### S 6.7.1 Backup

Create a backup of parameters.

For instructions on how to create a backup using the control panel, see <u>Making a System Backup Using the Control Panel.</u>

For instructions on how to create a backup using MyDrive® Insight, see <u>Backing up the Drive.</u>

<span id="page-284"></span>

#### S 6.7.2 Restore

Restore parameters from a backup or to factory settings.

For instructions on how to restore the system configuration using the control panel, see <u>Restoring the System Configuration Using the Control Panel.</u>

For instructions on how to restore the system configuration using MyDrive® Insight, see <u>Restoring the Backup to the Drive.</u>

#### S 6.7.3 Existing Backups

Shows the existing backups of the parameters.

## Group 6.8 Preventive Maintenance

### Setting Up Preventive Maintenance

When setting up the parameters with the control panel or MyDrive Insight, the parameters are grouped in screens as shown in the following picture.

![](../_img/p0284-10.png){width=682px}

**Figure 89: Preventive Maintenance Parameters in MyDrive Insight**

1. Define the maintenance _Trigger Type_ .

Select how the need for maintenance is determined. There are 4 trigger types:

   - ¢ Disabled (default)

   - ¢ Running Hours (the running hours of the motor)

   - ¢ Operation Hours (the running hours of the drive)

   - ¢ Number of Starts

2. Define the maintenance _Interval_ . The interval is the number of hours or number of motor starts after which maintenance is called for.

3. Press _Apply_ to finish setting the parameters.

<span id="page-285"></span>

When a need for maintenance is triggered, the drive issues a warning and shows the maintenance request in MyDrive Insight and on the control panel.

To remove the maintenance request, the notification must be acknowledged by clicking _OK_ in MyDrive Insight or pressing the [ _OK_ ] button on the control panel. Acknowledging removes the warning and schedules a new service trigger with the same values (for example, 1000 running hours).

![](../_img/p0285-03.png){width=682px}

**Figure 90: Maintenance Warning in MyDrive Insight**

![](../_img/p0285-05.png){width=682px}

![](../_img/p0285-06.png){width=250px}

*Figure 91: Maintenance Warning on the Control Panel*

### Group 6.8.1 Preventive Maintenance Status

#### P 6.8.1.1 Preventive Maintenance status word

Shows the current status of the preventive maintenance services. Bit 0 represents item 1, bit 1 represents item 2, and so on.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7042</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.8.1.2 Preventive Maintenance acknowledge word

Acknowledge a preventive maintenance service request. To acknowledge request 1, set bit 0, for request 2, set bit 1, and so on. The bits are automatically reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7043</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### Maintenance Request Notification and Acknowledging by Fieldbus

Preventive maintenance triggers and maintenance interval parameters can be set via the fieldbus with these parameters:

<span id="page-286"></span>

**Table 42: Fieldbus Trigger Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>Preventive Maintenance Trigger 1</td><td>7002</td></tr>
<tr><td>Preventive Maintenance Trigger 2</td><td>7026</td></tr>
<tr><td>Preventive Maintenance Trigger 3</td><td>7013</td></tr>
<tr><td>Preventive Maintenance Trigger 4</td><td>7014</td></tr>
<tr><td>Preventive Maintenance Trigger 5</td><td>7029</td></tr>
<tr><td>Preventive Maintenance Trigger 6</td><td>7031</td></tr>
<tr><td>Preventive Maintenance Trigger 7</td><td>7032</td></tr>
<tr><td>Preventive Maintenance Trigger 8</td><td>7033</td></tr>
<tr><td>Preventive Maintenance Trigger 9</td><td>7034</td></tr>
<tr><td>Preventive Maintenance Trigger 10</td><td>7035</td></tr>
</table>
</div>

**Table 43: Fieldbus Maintenance Interval Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>Preventive Maintenance Interval 1</td><td>7003</td></tr>
<tr><td>Preventive Maintenance Interval 2</td><td>7025</td></tr>
<tr><td>Preventive Maintenance Interval 3</td><td>7017</td></tr>
<tr><td>Preventive Maintenance Interval 4</td><td>7018</td></tr>
<tr><td>Preventive Maintenance Interval 5</td><td>7019</td></tr>
<tr><td>Preventive Maintenance Interval 6</td><td>7037</td></tr>
<tr><td>Preventive Maintenance Interval 7</td><td>7038</td></tr>
<tr><td>Preventive Maintenance Interval 8</td><td>7039</td></tr>
<tr><td>Preventive Maintenance Interval 9</td><td>7040</td></tr>
<tr><td>Preventive Maintenance Interval 10</td><td>7041</td></tr>
</table>
</div>

The maintenance request can also be read via the fieldbus with the Preventive Maintenance Status Word (No. 7042) parameter. The bits of the word represent each of the 10 maintenance items.

**Table 44: Preventive Maintenance Status Word Parameter**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Service request item 1</td></tr>
<tr><td>1</td><td>Service request item 2</td></tr>
<tr><td>2</td><td>Service request item 3</td></tr>
<tr><td>3</td><td>Service request item 4</td></tr>
<tr><td>4</td><td>Service request item 5</td></tr>
<tr><td>5</td><td>Service request item 6</td></tr>
<tr><td>6</td><td>Service request item 7</td></tr>
<tr><td>7</td><td>Service request item 8</td></tr>
</table>
</div>

<span id="page-287"></span>

**Table 44: Preventive Maintenance Status Word Parameter -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>8</td><td>Service request item 9</td></tr>
<tr><td>9</td><td>Service request item 10</td></tr>
</table>
</div>

The requests can be acknowledged via the fieldbus with the Preventive Maintenance Acknowledge Word (No. 7043) parameter. The bits of the word in the parameter represent each of the 10 maintenance items in the same way.

## Group 6.9 Condition-based Monitoring

### Group 6.9.1 Stator Monitor

#### S 6.9.1.4 Baseline Wizard

This guide will initiate the collection of baseline data. Thresholds will be calculated, and the monitor will be enabled when the collection of the baseline data has completed.

### Group 6.9.1.1 Status

#### P 6.9.1.1.1 Monitor Status

Shows the current status of the monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Operational)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29001</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Operational</td><td>Monitor is enabled but not actively monitoring data yet.</td></tr>
<tr><td>1</td><td>Operational at Steady State</td><td>Monitor is enabled and monitoring data.</td></tr>
<tr><td>2</td><td>Ready</td><td>Monitor is ready to be enabled.</td></tr>
<tr><td>3</td><td>Unavailable</td><td>Monitor is currently unavailable.</td></tr>
<tr><td>4</td><td>Unavailable Missing Thresholds</td><td>Monitor is unavailable because no thresholds have been configured. Run a baseline to generate thresholds.</td></tr>
<tr><td>255</td><td>Unknown</td><td>The monitor is currently in an unknown state.</td></tr>
</table>
</div>

#### P 6.9.1.1.2 Monitor Event Status

Shows the current event level of the monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29006</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

<span id="page-288"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No event is active.</td></tr>
<tr><td>1</td><td>Info</td><td>The condition for an info event is currently active.</td></tr>
<tr><td>2</td><td>Warning</td><td>The condition for a warning event is currently active.</td></tr>
<tr><td>3</td><td>Fault</td><td>The condition for a fault event is currently active.</td></tr>
</table>
</div>

#### P 6.9.1.1.3 Monitor Actual Value

Shows the actual value (Y-axis value) of the monitor, if the monitor is in running state.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29004</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.9.1.1.4 Monitor Actual Reference Value

Shows the actual reference value (X-axis) of the monitor, if the monitor is in running state.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29005</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.9.1.1.5 Baseline Status

Shows the current status of the baseline.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ready)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29002</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Ready</td><td>Baseline is ready to be started.</td></tr>
<tr><td>1</td><td>Running</td><td>Baseline is currently running but not collecting data yet.</td></tr>
<tr><td>2</td><td>Running with Auto Stop</td><td>Baseline is currently running with auto stop enabled but not collecting data yet.</td></tr>
<tr><td>3</td><td>Paused</td><td>Baseline is currently paused.</td></tr>
<tr><td>4</td><td>Unavailable</td><td>Baseline is currently unavailable.</td></tr>
<tr><td>5</td><td>Running at Steady State</td><td>Baseline is currently running and collecting data.</td></tr>
<tr><td>6</td><td>Running with Auto Stop at Steady State</td><td>Baseline is currently running with auto stop enabled and collecting data.</td></tr>
<tr><td>255</td><td>Unknown</td><td>The baseline is currently in an unknown state.</td></tr>
</table>
</div>

#### P 6.9.1.1.6 Baseline Remaining Time

Shows the remaining time for the baseline.

<span id="page-289"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29003</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>TIME</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### Group 6.9.1.2 Configuration

#### P 6.9.1.2.1 Monitor Enable

Enables or disables the monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29007</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disable the current parameter.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enable the current parameter.</td></tr>
</table>
</div>

#### P 6.9.1.2.2 Steady State Delay

Time delay before the monitor enters steady state. Samples are only collected in the steady state. Increase the delay to prevent fluctuations in the condition indicator after ramping.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29011</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.9.1.2.3 Condition Indicator

Shows the name of the signal being used for condition status.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29008</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.9.1.2.4 Reference Indicator

Shows the name of the signal being used as the reference for condition monitoring.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29009</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 6.9.1.2.5 Custom Monitor Name

Shows the configured name for the monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29010</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0289-20.png){width=720px}

<span id="page-290"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### Group 6.9.1.3 Baseline Settings

#### P 6.9.1.3.1 Baseline Operation

Select an operation to perform on the baseline (edge-triggered).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (No Operation)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29015</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>No Operation</td><td>Operations are edge-triggered. When reading this parameter, the value will always be 'No Operation'.</td></tr>
<tr><td>1</td><td>Start</td><td>Starts the baseline operation.</td></tr>
<tr><td>2</td><td>Start with Auto Stop</td><td>Starts the baseline operation with auto stop enabled, which automatically stops the baseline and generates thresholds when the configured duration has elapsed.</td></tr>
<tr><td>11</td><td>Stop</td><td>Stops the baseline operation and saves the results to history.</td></tr>
<tr><td>12</td><td>Stop and Calculate</td><td>Stops the baseline operation, saves the results to history, and calculates thresholds based on the collected data.</td></tr>
<tr><td>13</td><td>Cancel</td><td>Cancels the baseline operation and discards any collected data.</td></tr>
<tr><td>21</td><td>Pause</td><td>Pauses the baseline operation.</td></tr>
<tr><td>22</td><td>Resume</td><td>Resumes a paused baseline operation.</td></tr>
</table>
</div>

#### P 6.9.1.3.2 Baseline Status

Shows the current status of the baseline.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ready)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29002</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Ready</td><td>Baseline is ready to be started.</td></tr>
<tr><td>1</td><td>Running</td><td>Baseline is currently running but not collecting data yet.</td></tr>
<tr><td>2</td><td>Running with Auto Stop</td><td>Baseline is currently running with auto stop enabled but not collecting data yet.</td></tr>
<tr><td>3</td><td>Paused</td><td>Baseline is currently paused.</td></tr>
<tr><td>4</td><td>Unavailable</td><td>Baseline is currently unavailable.</td></tr>
<tr><td>5</td><td>Running at Steady State</td><td>Baseline is currently running and collecting data.</td></tr>
</table>
</div>

<span id="page-291"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6</td><td>Running with Auto Stop at Steady State</td><td>Baseline is currently running with auto stop enabled and collecting data.</td></tr>
<tr><td>255</td><td>Unknown</td><td>The baseline is currently in an unknown state.</td></tr>
</table>
</div>

#### P 6.9.1.3.3 Baseline Duration

Select the duration for which baseline data will be collected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Manual Stop)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29016</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Manual Stop</td><td>The baseline aquisition must be interrupted manually.</td></tr>
<tr><td>7200</td><td>2 Hours</td><td></td></tr>
<tr><td>14400</td><td>4 Hours</td><td></td></tr>
<tr><td>28800</td><td>8 Hours</td><td></td></tr>
<tr><td>86400</td><td>1 Day</td><td></td></tr>
<tr><td>172800</td><td>2 Days</td><td></td></tr>
<tr><td>432000</td><td>5 Days</td><td></td></tr>
<tr><td>604800</td><td>1 Week</td><td></td></tr>
<tr><td>1209600</td><td>2 Weeks</td><td></td></tr>
<tr><td>2592000</td><td>1 Month</td><td></td></tr>
</table>
</div>

#### P 6.9.1.3.4 Baseline Steady State Delay

Time delay before the monitor enters steady state. Samples are only collected at steady state. Increase the delay to avoid fluctuations in the condition indicator after ramping.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29017</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.9.1.3.5 Baseline Start

Configure the start position of the reference value range for which baseline samples are to be collected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29012</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.9.1.3.6 Baseline End

Configure the end position of the reference value range for which baseline samples are to be collected.

<span id="page-292"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29013</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.9.1.3.7 Baseline Split Count

Configure the number of segments to split the reference value range into for baseline data collection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29014</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### Group 6.9.1.5 Threshold Settings

Group 6.9.1.5.1 Common Settings

P 6.9.1.5.1.1 Monitor Type

Select the behavior type of the monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Probability-based)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29018</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Probability-based</td><td></td></tr>
<tr><td>1</td><td>Event-based Staircase</td><td>Thresholds are staircase-shaped from split to split.</td></tr>
<tr><td>2</td><td>Event-based Linear Interpolation</td><td>Thresholds are linearly interpolated from split to split.</td></tr>
</table>
</div>

##### P 6.9.1.5.1.2 Enable Over Fault

Enable or disable the over fault threshold.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29019</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disable the current parameter.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enable the current parameter.</td></tr>
</table>
</div>

##### P 6.9.1.5.1.3 Enable Over Warning

Enable or disable the over warning threshold.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29020</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0292-20.png){width=701px}

<span id="page-293"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disable the current parameter.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enable the current parameter.</td></tr>
</table>
</div>

P 6.9.1.5.1.4 Enable Over Info

Enable or disable the over info threshold.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29021</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disable the current parameter.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enable the current parameter.</td></tr>
</table>
</div>

##### P 6.9.1.5.1.5 Enable Under Info

Enable or disable the under info threshold.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29022</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disable the current parameter.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enable the current parameter.</td></tr>
</table>
</div>

##### P 6.9.1.5.1.6 Enable Under Warning

Enable or disable the under warning threshold.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29023</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disable the current parameter.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enable the current parameter.</td></tr>
</table>
</div>

<span id="page-294"></span>

##### P 6.9.1.5.1.7 Enable Under Fault

Enable or disable the under fault threshold.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29024</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disable the current parameter.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enable the current parameter.</td></tr>
</table>
</div>

#### Group 6.9.1.5.2 Threshold Configuration Debug

##### P 6.9.1.5.2.1 Reference Indicator Debug Value

All of the other threshold configuration debug readouts are based on this value. This parameter can be used to sweep through the entire reference indicator range to see the corresponding threshold values.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29033</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 6.9.1.5.2.2 Split Start Debug

This is the starting value for the split that contains the reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29034</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 6.9.1.5.2.3 Split End Debug

This is the ending value for the split that contains the reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29035</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 6.9.1.5.2.4 Over Fault Debug

This is the over fault threshold for the current reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29036</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 6.9.1.5.2.5 Over Warning Debug

This is the over warning threshold for the current reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
</table>
</div>

<span id="page-295"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>29037</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 6.9.1.5.2.6 Over Info Debug

This is the over info threshold for the current reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29038</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 6.9.1.5.2.7 Under Info Debug

This is the under info threshold for the current reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29039</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

##### P 6.9.1.5.2.8 Under Warning Debug

This is the under warning threshold for the current reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29040</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

P 6.9.1.5.2.9 Under Fault Debug

This is the under fault threshold for the current reference indicator debug value.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29041</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### Group 6.9.1.5.3 Probability-based Settings

P 6.9.1.5.3.1 Threshold Sensitivity

Sensitivity is a tuning parameter that limits the effects of variance in the windowed samples of fault determination.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29026</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 6.9.1.5.3.2 Threshold Window

Window size is the length of the window of samples that is observed to determine the fault condition. The larger the window size, the greater the confidence in the prediction, but the longer the observing will take.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (500 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29025</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0295-21.png){width=720px}

<span id="page-296"></span>

#### Group 6.9.1.5.4 Event-based Settings

##### P 6.9.1.5.4.1 Delay Over Fault

Configure the event-based delay for the over fault threshold. Increase delay time to reduce the sensitivity and vice versa.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29027</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 6.9.1.5.4.2 Delay Over Warning

Configure the event-based delay for the over warning threshold. Increase delay time to reduce the sensitivity and vice versa.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29028</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 6.9.1.5.4.3 Delay Over Info

Configure the event-based delay for the over info threshold. Increase delay time to reduce the sensitivity and vice versa.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29029</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 6.9.1.5.4.4 Delay Under Info

Configure the event-based delay for the under info threshold. Increase delay time to reduce the sensitivity and vice versa.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29030</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 6.9.1.5.4.5 Delay Under Warning

Configure the event-based delay for the under warning threshold. Increase delay time to reduce the sensitivity and vice versa.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29031</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 6.9.1.5.4.6 Delay Under Fault

Configure the event-based delay for the under fault threshold. Increase to time delay reduce the sensitivity and vice versa.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>29032</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-297"></span>

## Group 6.10 Expert Tools

### Group 6.10.2 Cyber Security

#### P 6.10.2.1 Max. Login Attempts

Set the maximum number of failed login attempts before lockout.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 255)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5900</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.10.2.2 Login Cooldown Time

Set the time period during which all login attempts are blocked after an excessive number of failed attempts.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 1440)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5901</td><td><strong>Unit:</strong></td><td>min</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.10.2.3 Security Event Log IP

Set the IP address of the server to which a security event is logged.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5902</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.10.2.4 Security Event Log Port

Set the server port used for security event log transmissions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6514</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5903</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.10.2.5 System Use Notification

Enter the system use notification message that is displayed on the login screen.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5908</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 6.10.2.6 HMI inactivity time

Set the HMI session inactivity timeout in minutes. If the logged-in HMI session is inactive for longer than this value, the user is automatically logged out. 0 disables the timeout.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1440)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5909</td><td><strong>Unit:</strong></td><td>min</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-298"></span>

### Group 6.10.3 Troubleshooting

#### P 6.10.3.2 Save Diagnostic Log

Select whether to save internal logs persistently for debugging. It is important to disable this parameter when troubleshooting is complete.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5905</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### P 6.10.3.3 Service Access

Temporarily enable special debug or service interfaces for maintenance. Automatically disabled after power cycle. Use with care: May expose sensitive functions and information.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5906</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>
