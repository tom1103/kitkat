# 7.4 G3 Maintenance & Service

This group contains auxiliary parameters for monitoring, commissioning, and servicing the converter.

## 7.4.1 Software Information

This group houses details about the software.

## P3.1.1 Application Version No. 151

Shows the version of the application software.

### 7.4.1.1 Manifest

This is the manifest screen showing detailed software information in the control panel. With MyDrive® Insight, the same information is available in the Device Info screen. Check the available information via the control panel or MyDrive® Insight.

## 7.4.2 Events

When encountering issues, the converter can issue events of the Info, Warning, or Fault response type. This group contains information and parameters for monitoring and simulating these events.

### 7.4.2.1 Active Events

This is an active events screen shown only in the control panel. With MyDrive® Insight, the same information is available in the Events screen. Check the available information via the control panel or MyDrive® Insight.

### 7.4.2.2 All Events

This is the event history screen shown only in the control panel. With MyDrive® Insight, the same information is available in the Events screen. Check the available information via the control panel or MyDrive® Insight.

### 7.4.2.3 Event Simulation

The event simulation feature can be used to trigger any converter event without meeting the event criteria. This can be used to safely preview how the converter behaves during specific events. For instance, some events may trigger other functions, such as indications through digital outputs. This feature is useful for checking the setup, configuration, and validity of such functions during specific events.

**NOTICE**

This feature is for commissioning and testing <u>purposes. It is not meant for functional use.</u>

**WARNING**

This feature can stop the converter and possibly trigger external events. Do not use without proper knowledge of the system.

How to use:

1. Refer to the Events Summary Table to get the event number and details for the specific event. 2. Set the event number with parameter **No. 1402** .

3. Activate the simulation by setting parameter **No. 1401** to the desired simulation response.

4. To end the simulation, set parameter **No. 1401** back to Disabled.

<span id="page-138"></span>

![](../_img/p0138-02.png){width=92px}

5. If required, give a Fault Reset command to acknowledge the simulated event. 6. If required, reboot the converter to acknowledge “Trip Locked” events.

## P3.2.3.3 Event Simulation No. 1401

Simulates the selected event with the selected response. The simulation begins when changing the value from Disabled. To reset a simulated event, this parameter must be set back to Disabled first.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Event simulator is inactive</td></tr>
<tr><td>1</td><td>Lowest Response</td><td>The event selected with parameter <strong>No. 1402</strong> is activated with its lowest event response.<br>If the event can be configured with a response parameter, the response parameter’s setting applies to the simulation.</td></tr>
<tr><td>10</td><td>Highest Response</td><td>The event selected with parameter <strong>No. 1402</strong> is activated with its highest event response.<br>If the event can be configured with a response parameter, the response parameter’s setting applies to the simulation.</td></tr>
</table>
</div>

**P3.2.3.3 Event Sim. Number**

## No. 1402

Select the number of an event to be simulated. Refer to the Troubleshooting section to check the number of each event.

## 7.4.3 Operational Counters

This group shows readouts of the converter’s operational counters.

## P3.3.1 Control Unit On Time No. 2000

Shows the total operating time for the control unit.

## P3.3.2 Power Unit On Time No. 2001

Shows the total operating time for the power unit. The counter only increments if the DC link is powered.

**P3.3.3 Energy Consumption No. 2002**

Shows the energy consumed.

**P3.3.4 Ground Faults No. 2004**

Shows the total number of ground faults.

**P3.3.5 Overvoltage Faults No. 2005**

Shows the total number of overvoltage faults.

**P3.3.6 Overcurrent Faults No. 2006**

Shows the total number of overcurrent faults.

**P3.3.7 Short Circuit Faults No. 2007**

Shows the total number of short-circuit faults.

## P3.3.8 Number of Starts

## No. 2008

<span id="page-139"></span>

![](../_img/p0139-02.png){width=92px}

Shows the number of starts of the converter.

## P3.3.9 Active Running Hours No. 2009

Shows the total number of active running hours of the converter.

## P3.3.10 Flash 0 Wear Counter No. 2100

Shows the erase count for most used flash 0 sector.

## P3.3.11 Flash 1 Wear Counter No. 2101

Shows the erase count for the most used flash 1 sector.

## 7.4.4 Backup & Restore

This menu is used to access the backup and restore functions from the control panel.

### 7.4.4.1 Backup

This is a menu screen for creating parameter backups from the control panel. With MyDrive® Insight, similar options are available via the Backup button within the Parameters screen. Check the available settings via the control panel or MyDrive® Insight.

### 7.4.4.2 Restore

This is a menu for restoring parameter backups from the control panel. With MyDrive® Insight, similar options are available via the Restore button within the Parameters screen. Check the available settings via the control panel or MyDrive® Insight.

## 7.4.5 Expert Tools

The following parameters can be used to configure cybersecurity settings, and to enable advanced troubleshooting features.

### 7.4.5.1 Cybersecurity

**P3.5.1.1 Max. Login Attempts No. 5900**

Set the maximum number of failed login attempts before lockout.

**P3.5.1.2 Max. Login Cooldown Time No. 5901** Maximum time before login attempts are reset after failures.

**P3.5.1.3 Security Event Log IP No. 5902** Set the IP address of the server to which a security event is logged.

**P3.5.1.4 Security Event Log Port No. 5903** Server port used for security event log transmission.

**P3.5.1.5 System Use Notification No. 5908**

Enter the system use notification message that is displayed on the login screen.

<span id="page-140"></span>

![](../_img/p0140-02.png){width=92px}

### 7.4.5.2 Troubleshooting

**P3.5.2.1 Force Recommissioning No. 5904** Recommission all nodes by clearing and reloading configuration.

**NOTICE**

This resets node data.

**P3.5.2.2 Save Diagnostic Log** Save internal logs persistently for debugging.

**No. 5905**

**NOTICE**

It is important to disable this parameter when troubleshooting is complete.

**P3.5.2.3 Service Access**

## No. 5906

Temporarily enables special debug or service interfaces for maintenance. Automatically disabled after power cycle.

**NOTICE**

Use with care: May expose sensitive functions and information.
