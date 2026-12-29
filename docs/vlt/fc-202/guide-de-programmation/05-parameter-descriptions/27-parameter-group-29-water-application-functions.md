# 5.27 Parameter Group 29- Water Application Functions

## 5.27.1 29-0* Pipe Fill Function

In water supply systems, water hammering can occur when filling the pipes too fast. It is therefore recommended to limit the filling rate. Pipe fill mode eliminates the occurrence of water hammering associated with the rapid exhausting of air from the piping system by filling the pipes at a low rate.

This function is used in horizontal, vertical, and mixed piping systems. As the pressure in horizontal pipe systems does not climb as the system fills, filling horizontal pipe systems requires a user-specified speed to fill for a user-specified time and/or until a user-specified pressure setpoint is reached.

The best way to fill a vertical pipe system is to use the PID function to ramp the pressure at a user-specified rate between the motor speed low limit and a user-specified pressure.

The pipe fill function uses a combination of the above to ensure a safe filling of any system.

No matter which system, the pipe fill mode starts using the constant speed set in parameter 29-01 Pipe Fill Speed [RPM] until the pipe fill time in parameter 29-03 Pipe Fill Timehas expired. Filling then continues with the filling ramp set in parameter 29-04 Pipe Fill Rate until the filling setpoint specified in parameter 29-05 Filled Setpoint is reached.

![](../_img/p0575-14.png){width=682px}

**Figure 143: Horizontal Pipe System**

<span id="page-576"></span>

![](../_img/p0576-01.png){width=398px}

**Figure 144: Vertical Pipe System**

### 29-00 Pipe Fill Enable

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The pipes are not filled at a user-specified rate.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>The pipes are filled at a user-specified rate.</td></tr>
</table>
</div>

### 29-01 Pipe Fill Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, par. 4-11 - par. 4-13 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the filling speed for filling horizontal pipe systems. The speed can be selected in Hz or RPM depending on the selection made in parameter 4-11 Motor Speed Low Limit [RPM]/parameter 4-13 Motor Speed High Limit [RPM] or in parameter 4-12 Motor Speed Low Limit [Hz]/parameter 4-13 Motor Speed High Limit [Hz].

### 29-02 Pipe Fill Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, par. 4-12 - par. 4-14</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the filling speed for filling horizontal pipe systems. The speed can be selected in Hz or RPM depending on the selection made in parameter 4-11 Motor Speed Low Limit [RPM]/parameter 4-13 Motor Speed High Limit [RPM] or in parameter 4-12 Motor Speed Low Limit [Hz]/parameter 4-13 Motor Speed High Limit [Hz].

### 29-03 Pipe Fill Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600 s</td></tr>
</table>
</div>

<span id="page-577"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the specified time for filling of horizontal pipe systems.

### 29-04 Pipe Fill Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.001 ProcessCtrlUnit</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 999999.999 ProcessCtrlUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter specifies the fill rate in units using the PI controller. Fill-rate units use feedback functionality. This function is used for filling up vertical pipe systems. The function is active when the filling time has expired, until the pipe fill setpoint set in parameter 29-05 Filled Setpoint is reached.

### 29-05 Filled Setpoint

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ProcessCtrlUnit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999 ProcessCtrlUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Specifies the filled setpoint at which the pipe fill function is disabled, and then PID controller takes control. This function can be used both for horizontal and vertical pipe systems.

### 29-06 No-flow Disable Timer

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the timer for detection of no flow during pipe fill. The timer defines for how long the low power no-flow detection must be disabled after pipe filling starts. When the timer expires, the delay timer in parameter 22-24 No-Flow Delay activates the no-flow function.

### 29-07 Filled Setpoint Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the delay before the drive considers the filled setpoint to be reached if a fill rate in units per second is used.

## 5.27.2 29-1* Deragging Function

The purpose of the deragging feature is to free the pump blade of debris in wastewater applications so that the pump operates normally.

A deragging event is defined as the time from when the drive starts to drag to when the deragging finishes. When a derag is started, the drive first ramps to a stop and then an off-delay expires before the 1st cycle begins.

<span id="page-578"></span>

![](../_img/p0578-01.png){width=683px}

**Figure 145: Derag Function**

If a derag is triggered from a drive-stopped state, the 1st off delay is skipped. The deragging event may consist of several cycles: one cycle consisting of 1 pulse in the reverse direction followed by 1 pulse in the forward direction. Deragging is considered finished after the specified number of cycles have been completed. More specifically, on the last pulse (it is always forward) of the last cycle, the deragging is considered finished after the deragging run-time expires (the drive is running at derag speed). In between the pulses, the drive output coasts for a specified off-delay time to let debris in the pump settle.

**NOTE:** Do not enable deragging if the pump cannot operate in reverse direction.

There are 3 different notifications for an ongoing deragging event:

- Status in the LCP: _Auto Remote Derag_ .

- A bit in the extended status word (bit 23, 80 0000 hex).

- A digital output can be configured to reflect the active deragging status.

Depending on the application and the purpose of using it, this feature can be used as a preventive or reactive measure and can be triggered/started in the following ways:

- On each start command (parameter 29-11 Derag at Start/Stop).

- On each stop command (parameter 29-11 Derag at Start/Stop).

- On each start/stop command (parameter 29-11 Derag at Start/Stop).

- On digital input (parameter group 5-1* Digital Inputs).

- On drive action with the smart logic controller (parameter 13-52 SL Controller Action).

- As timed action (parameter group 23-** TIme-based Functions).

- On high power (parameter group 29-2* Derag Power Tuning.

### 29-10 Derag Cycles

**Default value:** Size related **Parameter type:** Range, 0=Off - 10

<span id="page-579"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

The number of cycles the drive derags.

### 29-11 Derag at Start/Stop

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0579-04.png){width=362px}

Select when to use the derag function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>The derag function is not used.</td></tr>
<tr><td>[1]</td><td>Start</td><td>The drive derags at start.</td></tr>
<tr><td>[2]</td><td>Stop</td><td>The drive derags at stop.</td></tr>
<tr><td>[3]</td><td>Start and stop</td><td>The drive derags at start and stop.</td></tr>
</table>
</div>

![](../_img/p0579-07.png){width=362px}

### 29-12 Deragging Run Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The time that the drive stays at the derag speed.

### 29-13 Derag Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 [RPM]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The speed at which the drive derags measured in RPM.

### 29-14 Derag Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - par. 4-14</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The speed at which the drive derags measured in Hz.

### 29-15 Derag Off Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The time that the drive remains off before starting another derag pulse. Allows contents of the pump to settle.

<span id="page-580"></span>

### 29-16 Derag Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the number of deragging events.

### 29-17 Reset Derag Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>This option does not reset deragging counter.</td></tr>
<tr><td>[1]</td><td>Reset counter</td><td>This option resets the deragging counter.</td></tr>
</table>
</div>

### 29-18 Rev. Derag Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the speed limit in RPM at which the drive starts deragging in reverse direction.

### 29-19 Rev. Derag Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - par. 4-14</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the speed limit in Hz at which the drive starts deragging in reverse direction.

## 5.27.3 29-2* Derag Power Tuning

The derag feature monitors drive power in a similar way to no flow. Based on 2 user-defined setpoints and an offset value, the monitor calculates a derag power curve. It uses the exact same calculations as no flow with the difference being that the derag monitors for high power and not lower power.

Configuring the no-flow user points via the no-flow auto setup also sets the points of the derag curve to the same value.

<span id="page-581"></span>

![](../_img/p0581-01.png){width=682px}

**Figure 146: Derag Power Tuning**

### 29-20 Derag Power [kW]

![](../_img/p0581-04.png){width=703px}

Readout of calculated derag power at actual speed.

### 29-21 Derag Power [HP]

![](../_img/p0581-07.png){width=703px}

Readout of calculated derag power at actual speed.

<span id="page-582"></span>

### 29-22 Derag Power Factor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>200%</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 400%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set a correction if derag detection reacts on a power value that is too low.

### 29-23 Derag Power Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>601 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 601=Off s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the time that the drive must remain on reference and a high-power condition for a derag to occur.

### 29-24 Low Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 29-28</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output speed used for registration of derag power at low speed in RPM.

### 29-25 Low Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - Par. 29-29</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output speed used for registration of derag power at low speed in Hz.

### 29-26 Low Speed Power [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5.50 [kW]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the derag power at low speed in kW.

### 29-27 Low Speed Power [HP]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 7.5 [hp]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the derag power at low speed in hp.

### 29-28 High Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - par. 4-13</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
</table>
</div>

![](../_img/p0582-21.png){width=701px}

<span id="page-583"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output speed used for registration of derag power at high speed in RPM.

### 29-29 High Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - par. 4-14</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output speed used for registration of derag power at high speed in Hz.

### 29-30 High Speed Power [kW]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 5.50 [kW]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set derag power at high speed in kW.

### 29-31 High Speed Power [HP]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 7.50 [hp]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the derag power at high speed in hp.

### 29-32 Derag On Ref Bandwidth

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5%</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the bandwidth percentage of motor speed high limit to accommodate system pressure fluctuation.

### 29-33 Power Derag Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>3</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the number of time the power monitor can trigger consecutive derags before a fault is reported.

### 29-34 Consecutive Derag Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Derags are considered to be consecutive if they happen within the interval specified in this parameter.

<span id="page-584"></span>

### 29-35 Derag at Locked Rotor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for selecting whether or not the derag should be triggered at high power if there is a locked rotor condition.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>A derag is not triggered at a locked rotor condition at high power.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>A derag is triggered at a locked rotor condition at high power.</td></tr>
</table>
</div>

## 5.27.4 29-4* Pre/Post-Lube Function

Use the pre/post-lube function in the following applications:

- To avoid damage and wear, a motor requires lubrication of its mechanical parts before and while it runs. This is especially the case when the motor has not been running for a long time.

- When the application requires external fans to run.

The function makes the drive signal an external device for a user-defined period. A start delay can be configured in parameter 1-71 Start Delay. With this delay, the pre-lube function runs while the motor is stopped.

For information about the pre/post-lube function options, see the following parameters:

- Parameter 29-40 Pre/Post Lube Function

- Parameter 29-41 Pre Lube Time

- Parameter 29-42 Post Lube Time

Consider the following use case:

- A lubricating device starts the lubrication at the time when the drive receives the start command.

- The drive starts the motor. The lubrication device is still running.

- After a certain time, the drive stops the lubrication device.

![](../_img/p0584-18.png){width=683px}

**Figure 147: Pre/Post-Lube Function, Example**

<span id="page-585"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>1</strong></td><td>Speed curve.</td><td><strong>2</strong></td><td>Start command (for example, terminal 18).</td></tr>
<tr><td><strong>3</strong></td><td>Pre-lube output signal.</td><td><strong>t1</strong></td><td>Start command issued (for example, terminal 18 activated). The start delay timer (parameter 1-71 Start Delay) and the pre-lube timer (parameter 29-41 Pre Lube Time) start running.</td></tr>
<tr><td><strong>t2</strong></td><td>The start delay timer expires. The drive starts to ramp up.</td><td><strong>t3</strong></td><td>The pre-lube timer expires.</td></tr>
</table>
</div>

### 29-40 Pre/Post Lube Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select when the pre/post-lube function is to be active. Use parameter 1-71 Start Delay to set the delay before the drive starts to ramp up.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The pre/post-lube function is disabled.</td></tr>
<tr><td>[1]</td><td>Pre lube only</td><td>The pre-lube function is active before the drive ramps up.</td></tr>
<tr><td>[2]</td><td>Pre &amp; running</td><td>The pre-lube function is active before the drive starts up and while the drive is running.</td></tr>
<tr><td>[3]</td><td>Pre &amp; running &amp; post</td><td>The pre/post-lube function is active before the drive starts up, while the drive is running, and when the drive has stopped.</td></tr>
</table>
</div>

### 29-41 Pre Lube Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All seutps</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter for how long the pre-lube function is to be active. Only use this parameter, when [1] Pre Lube Only is selected in parameter 29-40 Pre/Post Lube Function.

### 29-42 Post Lube Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All seutps</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter for how long the post-lube function is to be on after the motor stops. Only use this parameter, when [3] Pre & running & post is selected in parameter 29-40 Pre/Post Lube Function.

## 5.27.5 29-5* Flow Confirmation

The flow confirmation feature is designed for applications where there is a need for the motor/pump to run while waiting for an external event. The flow confirmation monitor expects to receive a digital input from a sensor on a gate valve, flow switch, or a similar device, indicating that the device is in the open position and flow is possible. In parameter 29-50 Validation Time, define for how long the VLT® AQUA Drive FC 202 waits for the digital input signal from the external device to confirm the flow. After the flow is confirmed, the drive checks the signal again after the flow verification time and then runs normally. The LCP status reads _Verifying flow_ while the flow monitor is active.

<span id="page-586"></span>

The drive trips with the alarm Flow Not Confirmed if the expected digital input signal becomes inactive before either the flow validation time or the flow verification time expires.

![](../_img/p0586-02.png){width=683px}

**Figure 148: Flow Confirmation**

- **1** Speed curve. **2** Start command (for example, terminal 18). **3** Digital signal from an external device that confirms that **4** Flow verification the flow is possible.

- **t0** Start command issued (for example, terminal 18 is set to **t1** Digital signal from an external device becomes active active). before parameter 29-50 Validation Time expires.

![](../_img/p0586-06.png){width=362px}

- **t2** When parameter 29-51 Verification Time passes, the drive checks the signal from the external device again and then runs normally.

### 29-50 Validation Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Parameter 29-50 Validation Time is only visible in the LCP if a digital input is set to [86] Flow Confirmation in parameter group 5-1* Digital Inputs.

The digital input from an external device must be active during the validation time.

### 29-51 Verification Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 255 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Parameter 29-51 Verification Time is only visible in the LCP if a digital input is set to [86] Flow confirmation in parameter group 5-1* Digital Inputs.

<span id="page-587"></span>

When the time set in this parameter has passed, the drive checks the signal from the external device. If the signal is active, the drive runs normally.

### 29-52 Signal Lost Verification Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 255 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the length of the delay after which the signal is considered to be lost. This parameter is ignored if parameter 29-53 Flow Confirmation Mode is set to [0] Confirmation only.

### 29-53 Flow Confirmation Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Confirmation only</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the operating mode of the flow monitor function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Confirmation only</td><td>The flow confirmation function is only active during the start-up of the pump.</td></tr>
<tr><td>[1]</td><td>Monitor and stop</td><td>The flow confirmation function is active during and after the pump start-up. If the input signal is lost, the drive ramps down to stop.</td></tr>
<tr><td>[2]</td><td>Monitor and coast</td><td>The flow confirmation is active during and after the pump start-up. If the input signal is lost, the drive coasts.</td></tr>
</table>
</div>

## 5.27.6 29-6* Flow Meter

VLT® AQUA Drive FC 202 can measure the flow in the system. Irrigation applications are the most common use case for parameters in this parameter group. The functionality allows to:

- Measure the flow in the system.

- Calculate the water volume pumped for a certain time period.

- React on flow conditions, for example, low flow rate.

- Control the system using the pumped water volume calculated by the drive, for example, stop pumping when a certain amount of water is pumped, cyclic pumping of water volumes.

- Use the output signal of an external flow meter that is connected to an input of the drive.

### Inputs and supported signal types

The flow meter feature can use and scale the output signals of commonly used flow meters. The feature supports the following signal types:

- Current: 0/4–20 mA

- Voltage: 0–10 V

- Pulse signal, for example, paddle-wheel flow meters.

Configure the scaling of the flow meter signal received as input via the available parameters for the input configuration (parameters in parameter groups 6-** Analog In/Out or 5-5* Pulse Input). The flow meter feature also supports inputs of hardware options.

<span id="page-588"></span>

### Volume counters

The flow meter feature uses 2 different counters for storing calculated volume of pumped water:

- Parameter 29-66 Actual Volume: See the volume of water pumped since the last counter reset.

- Parameter 29-65: Totalized Volume: See the volume of water pumped since the last counter reset. Use this parameter for the total volume of water pumped.

The 2 counters can have different units. Use parameter 29-66 Actual Volume for shorter periods of time.

Each parameter can be reset individually in 1 of the following ways:

- Using parameter 29-67 Reset Totalized Volume or parameter 29-68 Reset Actual Volume.

- Using a digital input.

- Using an action of the smart logic controller.

### Reading the data

The measured data is available via readout parameters:

- Parameter 29-65 Totalized Volume.

- Parameter 29-66 Actual Volume.

- Parameter 29-69 Flow.

To show the readout parameters on the LCP, configure the display lines. Comparator operands can use the data from readout parameters as conditions for SLC and as triggers for actions. The measured flow can also be used as input for the feedback.

**NOTE:** This software feature has not been designed as being a part of a calibrated measurement system. The overall accuracy also depends on external factors such as flow conditions and used flow meter. See the VLT® AQUA Drive FC 202 Design Guide for details about analog and digital inputs of the drive.

### Examples

- A sequence of SLC is triggered (or stopped) after a specific amount of water is pumped.

- The drive performs 1 or more actions and resets the volume counters within a sequence of SLC.

- An alert shows up after a specific amount of water is pumped.

### 29-60 Flow Meter Monitor

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select if the flow meter monitor should be disabled or enabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>The flow meter monitor is disabled.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>The flow meter monitor is enabled.</td></tr>
<tr><td>[2]</td><td>Enabled while running</td><td>The flow meter monitor is only enabled when the connected pump is running.</td></tr>
</table>
</div>

### 29-61 Flow Meter Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Analog input 53</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-589"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the source for the flow meter signal. Available options depend on the hardware configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Analog input 53</td><td></td></tr>
<tr><td>[1]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[2]</td><td>Analog input X30/11</td><td></td></tr>
<tr><td>[3]</td><td>Analog input X30/12</td><td></td></tr>
<tr><td>[4]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[5]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[6]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[7]</td><td>Analog input X48/2</td><td></td></tr>
<tr><td>[8]</td><td>Pulse input 29</td><td></td></tr>
<tr><td>[9]</td><td>Pulse input 33</td><td></td></tr>
<tr><td>[10]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[11]</td><td>Bus feedback 2</td><td></td></tr>
<tr><td>[12]</td><td>Bus feedback 3</td><td></td></tr>
</table>
</div>

![](../_img/p0589-04.png){width=362px}

### 29-62 Flow Meter Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] l/s</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0589-07.png){width=362px}

Select the unit for the flow meter output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>l/s</td><td></td></tr>
<tr><td>[1]</td><td>l/min</td><td></td></tr>
<tr><td>[2]</td><td>l/h</td><td></td></tr>
<tr><td>[3]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[4]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[5]</td><td>m<sup>3</sup>//h</td><td></td></tr>
<tr><td>[6]</td><td>gal/s</td><td></td></tr>
<tr><td>[7]</td><td>gal/min</td><td></td></tr>
<tr><td>[8]</td><td>gal/h</td><td></td></tr>
<tr><td>[9]</td><td>in<sup>3</sup>/s</td><td></td></tr>
<tr><td>[10]</td><td>in<sup>3</sup>/min</td><td></td></tr>
<tr><td>[11]</td><td>in<sup>3</sup>/h</td><td></td></tr>
</table>
</div>

![](../_img/p0589-10.png){width=702px}

<span id="page-590"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[12]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[13]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[14]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
</table>
</div>

### 29-63 Totalized Volume Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0590-04.png){width=362px}

Select the unit for parameter 29-65 Totalized Volume.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>l</td><td></td></tr>
<tr><td>[2]</td><td>m<sup>3</sup></td><td></td></tr>
<tr><td>[3]</td><td>gal</td><td></td></tr>
<tr><td>[4]</td><td>in<sup>3</sup></td><td></td></tr>
<tr><td>[5]</td><td>ft<sup>3</sup></td><td></td></tr>
<tr><td>[6]</td><td>acre-in</td><td></td></tr>
<tr><td>[7]</td><td>acre-ft</td><td></td></tr>
</table>
</div>

![](../_img/p0590-07.png){width=362px}

### 29-64 Actual Volume Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0590-10.png){width=362px}

Select the unit for parameter 29-66 Actual Volume.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>l</td><td></td></tr>
<tr><td>[2]</td><td>m<sup>3</sup></td><td></td></tr>
<tr><td>[3]</td><td>gal</td><td></td></tr>
<tr><td>[4]</td><td>in<sup>3</sup></td><td></td></tr>
<tr><td>[5]</td><td>ft<sup>3</sup></td><td></td></tr>
<tr><td>[6]</td><td>acre-in</td><td></td></tr>
<tr><td>[7]</td><td>acre-ft</td><td></td></tr>
</table>
</div>

<span id="page-591"></span>

### 29-65 Totalized Volume

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 TotalizedVolumeUnit</td><td><strong>Parameter type:</strong></td><td>Readout, Array [5]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the total volume of pumped water.

### 29-66 Actual Volume

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.00 ActualVolumeUnit</td><td><strong>Parameter type:</strong></td><td>Readout, Array [5]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the volume of pumped water for a certain time period.

### 29-67 Reset Totalized Volume

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to set parameter 29-65 Totalized Volume to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>Parameter 29-65 Totalized Volume is not reset.</td></tr>
<tr><td>[1]</td><td>Do reset</td><td>Parameter 29-65 Totalized Volume is reset to 0.</td></tr>
</table>
</div>

### 29-68 Reset Actual Volume

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to set parameter 29-66 Actual Volume to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>Parameter 29-66 Actual Volume is not reset.</td></tr>
<tr><td>[1]</td><td>Do reset</td><td>Parameter 29-66 Actual Volume is reset to 0.</td></tr>
</table>
</div>

### 29-69 Flow

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 FlowMeterUnit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the actual flow rate.

<span id="page-592"></span>
