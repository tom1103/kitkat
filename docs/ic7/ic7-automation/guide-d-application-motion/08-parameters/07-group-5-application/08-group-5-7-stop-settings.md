# 8.7.8 Group 5.7 Stop Settings

## 8.7.8.1 Stop Settings Overview

### DC braking

The application software enables configuration of DC braking for induction motor control.

By default, the DC brake is disabled and parameter 5.6.2.1 DC Start Time is set to 0.

The following settings can be configured:

- Speed at which DC braking starts by setting the required speed with parameter 5.7.2.3 DC Brake Speed.

- Percentage of the brake current to be applied to the motor with parameter 5.7.2.2 DC Brake Current.

- Duration for which the DC brake is active for a DC-braking current injection with parameter 5.7.2.1 DC-Brake Time.

The following illustration shows a DC-braking scenario.

![](../../_img/p0221-14.png){width=682px}

**Figure 121: DC Braking and DC Stop**

### DC stop and stop delay

Besides the DC brake, the application software allows the configuring of DC stop, which can be used for DC hold or magnetization purposes. DC stop is configured with parameters 5.7.2.5 DC Stop Current % and 5.7.2.4 DC Stop Time. By default, DC stop is disabled and the parameter 5.7.2.4 DC Stop Time is set to 0.

DC stop is always applied at zero speed and as the last activity before the drive begins to coast.

<span id="page-222"></span>

![](../../_img/p0222-01.png){width=682px}

**Figure 122: DC Stop and Stop Delay**

When both parameters 5.7.1.1 Stop Zero Speed Time and 5.7.2.4 DC Stop Time are set to -1, then the parameter 5.7.1.1 Stop Zero Speed Time has priority.

To introduce stop delay, use parameter 5.7.1.1 Stop Zero Speed Time. By default, stop delay is disabled and parameter 5.7.1.1 Stop Zero Speed Time is set to 0. The parameter defines the duration from reaching 0 speed to the time when the drive stops modulating or continues with DC stop. During the stop delay duration, the drive remains in run mode, modulates, and reacts to load changes.

NOTE: When the drive is configured for DC braking, the parameter 5.7.1.1 Stop Zero Speed Time has no effect.

## 8.7.8.2 Group 5.7.1 Settings

### P 5.7.1.1 Stop Zero Speed Time

Set the time that motor control stays active after reaching 0 speed. The value -1 means indefinitely.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2331</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.1.3 Torque Ramp Down Time

Set the time for ramping down the remaining torque after reaching standstill.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2336</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.1.4 Zero-speed Detection Level

Set the speed that is considered standstill.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2339</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-223"></span>

### P 5.7.1.5 Zero-speed Detection Delay

Set the time that the speed must be below zero-speed detection level before standstill is detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.02</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2356</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.8.3 Group 5.7.2 DC Injection

### P 5.7.2.1 DC-brake Time

Set the duration for a DC braking current injection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2267</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.2.2 DC-brake Current

Set the DC braking current in % of nominal motor current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2266</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.2.3 DC-brake Speed

Set the speed below which DC braking is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2268</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.2.4 DC Stop Time

Set the DC stopping injection duration. The value -1 means indefinitely.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2320</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.2.5 DC Stop Current

Set the DC stopping current in % of nominal motor current. Applied after the drive has reached standstill.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2321</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.7.8.4 Group 5.7.3 Quick Stop

P 5.7.3.1 Quick Stop Inverse Input

<span id="page-224"></span>

Select an input terminal for activating the Quick Stop Inverse function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>212</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

### P 5.7.3.2 Quick Stop Ramp Time

Set the deceleration time for the quick stop ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1129</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.3.8 Allow Quick Stop In All Control Places

Allow quick stop in all control places, including local control.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>213</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

## 8.7.8.5 Group 5.7.4 AC Brake

### P 5.7.4.1 AC Brake

Enables the AC Brake.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4026</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.7.4.2 AC-brake Voltage Control Kp

Set the scaling of the proportional gain of the AC-brake controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
</table>
</div>

<span id="page-225"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>4027</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.4.3 AC-brake Voltage Control Ti

Set the scaling of the integral time of the AC-brake controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4028</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.7.4.4 AC-brake Current

Set the maximum allowed motor current in % of nominal motor current when AC brake is enabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 150)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4057</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
