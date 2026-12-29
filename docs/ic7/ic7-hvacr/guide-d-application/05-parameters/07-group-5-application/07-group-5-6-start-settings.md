# Group 5.6 Start Settings

## Start Settings Overview

The application software provides the possibility to configure a DC start before entering normal motor control, for purposes of motor pre-heating, pre-magnetization, DC holding, or a start delay.

<span id="page-166"></span>

![](../../_img/p0166-01.png){width=682px}

**Figure 80: Induction Motor Start from Zero Speed with DC Start and Start Zero Speed Time > 0**

DC start is configured using 3 parameters, 5.6.2.3 DC Start Current %, 5.6.2.1 DC Start Time, and 5.6.2.2 DC Start Rise Time.

By default, DC start is disabled by setting parameter 5.6.2.1 DC Start Time to 0. The following illustration shows an example of starting an induction at zero speed.

DC start is also used as a start delay by setting parameter 5.6.2.1 DC Start Time to the desired delay time and 5.6.2.3 DC Start Current % to 0.

DC start is only applied when starting at zero speed, or when parameter 5.6.1.2 Enable Flying Start is set to 0 [Disable] and motor backemf voltage is not detected.

### Synchronous motor control start settings

DC start is also possible from zero speed with synchronous motor control.

The following illustration shows a zero-speed example with DC start and initial position handling as rotor angle detection. To set the initial position handling to rotor angle detection, set parameter 5.6.3.1 Sync. Motor Start Mode to 1 [Rotor angle detection].

![](../../_img/p0166-10.png){width=682px}

**Figure 81: Synchronous Motor Start from Zero Speed with DC Start**

<span id="page-167"></span>

As an alternative to rotor angle detection for a synchronous motor, it is possible to set the initial position handling as rotor angle parking by setting parameter 5.6.3.1 Sync. Motor Start Mode to 2 [Rotor angle parking]. This option forces the motor shaft to move to a fixed position defined by the parameter 5.6.3.5 Sync. Motor Parking Angle Reference, before ramp release.

Synchronous motor start from zero speed with DC-Start and parking is shown in the following illustration.

![](../../_img/p0167-03.png){width=438px}

![](../../_img/p0167-04.png){width=7px}

**Figure 82: Synchronous Motor Start from Zero Speed with DC Start and Parking**

## Group 5.6.1 General Settings

### P 5.6.1.1 Magnetization Time

Set a delay to magnetize the motor or synchronize parallel motors before starting ramping. Set to -1 for automatic calculation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-1</td><td><strong>Parameter Type:</strong></td><td>Range (-1 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2328</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.1.2 Flying Start

Enables a flying start. The drive will detect its current speed at the moment the start signal is given, and start to ramp towards the given reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4025</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.6.1.5 Run Enable Input

Select an input enabling the drive to run.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>103</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0167-18.png){width=720px}

<span id="page-168"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.1.11 Flying Start Search Direction

Select whether the search direction for flying start can be limited by speed limits.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Based on speed limits)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4622</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Based on speed limits</td><td>Flying start does not search for the motor in rotating directions limited by speed limit parameters.</td></tr>
<tr><td>1</td><td>Both directions</td><td>Flying start searches for the motor in both rotating directions regardless of any speed limits.</td></tr>
</table>
</div>

## Group 5.6.2 DC Start

### P 5.6.2.1 DC Start Time

Set the duration of the current injection during DC start.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2264</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.2.2 DC Start Current Rise Time

Set the time to ramp the current from 0 to the specified injection level.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2265</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.2.3 DC Start Current

Set the DC current in % of nominal motor current. This current is injected during the DC start time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2263</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.6.3 Synchronous Motor Start

### P 5.6.3.1 Sync. Motor Start Mode

Set the synchronous motor initial postion handling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Rotor angle detection)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2322</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-169"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Drive will not try to obtain motor angle.</td></tr>
<tr><td>1</td><td>Rotor angle detection</td><td>The drive will force the motor to be at the angle set as motor parking angle.</td></tr>
<tr><td>2</td><td>Rotor angle parking</td><td>The drive will force the motor to be at the angle set as motor parking angle.</td></tr>
</table>
</div>

### P 5.6.3.2 Sync. Motor Detection Current

Set the rotor angle detection gain in % of the nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>150</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2323</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.3.3 Sync. Motor Parking Time

Set the duration of the rotor parking.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2324</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.3.4 Sync. Motor Parking Current

Set the rotor angle parking current in % of the nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2325</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.3.5 Sync. Motor Parking Angle

Set the electrical parking angle for the rotor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2326</td><td><strong>Unit:</strong></td><td>°</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.6.3.6 Sync. Motor Parking Current Rise Time

Set the ramp-up time of the current applied during the motor parking function. A longer time provides a smoother hold, reducing mechanical stress and audible noise at standstill.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2327</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0169-19.png){width=720px}

<span id="page-170"></span>
