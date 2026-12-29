# Group 5.31 Pump Features

## Group 5.31.1 Flow Monitoring

## Group 5.31.1.1 Flow Monitor Status

### P 5.31.1.1.1 No-Flow Power

Shows the actual calculated No-Flow Power at the current speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6624</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

P 5.31.1.1.2 No-Flow Status

<span id="page-215"></span>

Indicates if a no-flow situation has occurred.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6637</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Not Detected</td><td>The situation is not detected.</td></tr>
<tr><td>1</td><td>Detected</td><td>The situation is detected.</td></tr>
</table>
</div>

### P 5.31.1.1.3 Dry-Run Status

Indicates if a dry-run situation has occurred and there is no water in the pump.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6638</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Not Detected</td><td>The situation is not detected.</td></tr>
<tr><td>1</td><td>Detected</td><td>The situation is detected.</td></tr>
</table>
</div>

### P 5.31.1.1.4 End of Curve Status

Indicates if an end-of-curve situation has occurred.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6639</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Not Detected</td><td>The situation is not detected.</td></tr>
<tr><td>1</td><td>Detected</td><td>The situation is detected.</td></tr>
</table>
</div>

### P 5.31.1.1.5 No-Flow Output

Select an output for indicating that 'No-Flow' is detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4212</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.1.6 Dry-Run Output

Select an output for indicating that 'Dry-Run' is detected.

<span id="page-216"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4211</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.1.7 End of Curve Output

Select an output for indicating that 'End of Curve' is detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4210</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.1.8 Sleep Mode Output

Select an output for indicating that the drive is in Sleep Mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4215</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.1.9 No-Flow Boost Active Output

Select an output for indicating that a no-flow boost is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6556</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.1.10 Flow Confirmation Fault Output

Select an output for indicating that a flow confirmation fault is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6558</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.1.3 Power Curve

### P 5.31.1.3.1 Guided Power Curve Generation

Initiate a guide to support acquiring the two speed points for a power curve.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6077</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>The feature is disabled.</td></tr>
<tr><td>1</td><td>On</td><td></td></tr>
</table>
</div>

![](../../_img/p0216-20.png){width=701px}

<span id="page-217"></span>

### P 5.31.1.3.2 Correction Factor

Set a correction factor for the Power Curve. This factor is used to tune No-Flow and Dry-Run detections based on the power curve.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1.05</td><td><strong>Parameter Type:</strong></td><td>Range (0.01 — 4)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6623</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.3.3 Low Point Power

Enter the power at the low point in a forced no-flow situation, at around 50% of maximum speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6620</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.3.4 High Point Power

Enter the power at the high point in a forced no-flow situation, at around 85% of maximum speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6621</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.3.5 Low Speed Point

Set the low speed value that defines the Power Curve.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>25</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6622</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.3.6 High Speed Point

Set the high speed value that defines the Power Curve.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6226</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.1.4 No-Flow

### P 5.31.1.4.1 No-Flow Detection Mode

Choose the method to detect a no-flow situation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6062</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-218"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Boost Detection</td><td>Detects by boosting the setpoint at specified intervals, and monitors the feedback.</td></tr>
<tr><td>2</td><td>Power Detection</td><td>Detects when the actual power of the motor falls below the measured power curve.</td></tr>
<tr><td>3</td><td>Low Speed Detection</td><td>Detects when the motor operates below the speed set in No-Flow Speed Limit.</td></tr>
</table>
</div>

### P 5.31.1.4.2 No-Flow Response

Select the desired response in case a no-flow situation occurs. If no-flow is a desired or expected state, Sleep Mode could be a relevant response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Sleep Mode)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6031</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Sleep Mode</td><td></td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, Ramp down to stop</td><td>Event will trigger fault state, motor ramped to stop and entry added to event history log.</td></tr>
</table>
</div>

### P 5.31.1.4.3 No-Flow Speed Limit

Set the speed limit which triggers a no-flow situation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6002</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.4.4 Detection Time

Set the on reference duration before setpoint is boosted.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>60</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6003</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.4.5 No-Flow Delay

Set the time delay before No-Flow is activated after going below the No-Flow Speed Limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6004</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.4.6 Setpoint Percent Boost Value

<span id="page-219"></span>

Set the percentage by which the setpoint increases when the setpoint boost is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.05</td><td><strong>Parameter Type:</strong></td><td>Range (\* — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6007</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.4.7 No-Flow Boost Timeout

Set the maximum boost time.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>60</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6020</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.4.8 Sleep Mode With Boost

Set the boost before entering Sleep Mode. The drive must run in process controller mode, No-Flow Response must be set to Sleep Mode, and No-Flow Mode must be power detection or low speed detection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6635</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

## Group 5.31.1.5 Dry-Run

### P 5.31.1.5.1 Dry-Run

Enable the Dry-Run monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6625</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.31.1.5.2 Dry-Run Response

Select the Dry-Run Response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6626</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0219-20.png){width=720px}

<span id="page-220"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, Ramp down to stop</td><td>Event will trigger fault state, motor ramped to stop and entry added to event history log.</td></tr>
</table>
</div>

### P 5.31.1.5.3 Dry-Run Delay

Set the time delay before Dry-Run is triggered after going below the Power Curve at maximum motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6627</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.1.6 Sleep Mode

### P 5.31.1.6.1 Sleep Mode Terminal

Select a digital input terminal for triggering Sleep Mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5040</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.6.2 Minimum Run Time

Set the minimum time that the drive must run before Sleep Mode can be activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5041</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.6.3 Minimum Sleep Time

Set the minimum time that the drive stays in Sleep Mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5042</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.6.4 Wake up Margin

Set the percent margin of the setpoint which is compared to the feedback. Relevant in process controller mode only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5043</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.6.5 Wake up Reference

<span id="page-221"></span>

Set the reference which will trigger wake up from Sleep Mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6199</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.1.7 End of Curve

### P 5.31.1.7.1 End of Curve

Enable the End of Curve monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6109</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.31.1.7.2 End of Curve Response

Select the End of Curve Response.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6107</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td></td></tr>
<tr><td>9</td><td>Fault, Ramp down to stop</td><td>Event will trigger fault state, motor ramped to stop and entry added to event history log.</td></tr>
</table>
</div>

### P 5.31.1.7.3 End of Curve Delay

Set the time delay before the End of Curve function is activated after reaching the end of the curve.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6099</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.7.4 End of Curve Tolerance

Set the percentage of the setpoint that the pressure can fall below before the End of Curve function is triggered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.02</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 0.3)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6108</td><td><strong>Unit:</strong></td><td>PercentageFromFraction</td></tr>
</table>
</div>

![](../../_img/p0221-20.png){width=720px}

<span id="page-222"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.1.8 Flow Confirmation

### P 5.31.1.8.1 Flow Switch Input Terminal

Select the digital input terminal to which the flow switch is connected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4885</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.1.8.2 Flow Confirmation Mode

Select the Flow Confirmation mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Confirmation and Monitoring)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4886</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Confirmation and Monitoring</td><td></td></tr>
<tr><td>1</td><td>Confirmation Only</td><td></td></tr>
</table>
</div>

### P 5.31.1.8.3 Flow Confirmation Response

Select the response type if there is no confirmed flow.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9 (Fault, Ramp down to stop)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4889</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9</td><td>Fault, Ramp down to stop</td><td>Event will trigger fault state, motor ramped to stop and entry added to event history log.</td></tr>
<tr><td>10</td><td>Fault, Coast</td><td>The event triggers a fault, immediately coasts the motor, and an entry is added to the event history log.</td></tr>
</table>
</div>

### P 5.31.1.8.4 Flow Confirmation Validation Time

Set the maximum time that the motor is allowed to run without any flow.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>15</td><td><strong>Parameter Type:</strong></td><td>Range (5 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4887</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-223"></span>

## Group 5.31.2 Multi-Pump Control

## Group 5.31.2.1 Multi-Pump Control Status

### P 5.31.2.1.1 MPC Status

Shows the status of the Multi Pump Controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5362</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td>Multi Pump Control is not selected as the Operation Mode.</td></tr>
<tr><td>1</td><td>Off</td><td>Multi-pump system is off.</td></tr>
<tr><td>2</td><td>Running</td><td>Multi-pump system is running.</td></tr>
<tr><td>3</td><td>Staging</td><td>Multi-pump system is staging an additional pump.</td></tr>
<tr><td>4</td><td>Destaging</td><td>Multi-pump system is destaging a running pump.</td></tr>
<tr><td>5</td><td>Stopping</td><td>Multi-pump system is stopping all pumps.</td></tr>
<tr><td>6</td><td>Running with fault</td><td>Multi-pump system continues to run while the drive is in fault state.</td></tr>
</table>
</div>

### P 5.31.2.1.2 Number of Fixed-Speed Pumps Running

Shows the number of fixed-speed pumps that are running.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 5)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5331</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.31.2.1.3 Fixed-Speed Pump 1 Status

Shows the status of fixed-speed pump 1. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5340</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Running</td><td></td></tr>
<tr><td>2</td><td>Locked</td><td></td></tr>
<tr><td>3</td><td>Not Configured</td><td></td></tr>
</table>
</div>

<span id="page-224"></span>

### P 5.31.2.1.4 Fixed-Speed Pump 2 Status

Shows the status of fixed-speed pump 2. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5341</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Running</td><td></td></tr>
<tr><td>2</td><td>Locked</td><td></td></tr>
<tr><td>3</td><td>Not Configured</td><td></td></tr>
</table>
</div>

### P 5.31.2.1.5 Fixed-Speed Pump 3 Status

Shows the status of fixed-speed pump 3. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5342</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Running</td><td></td></tr>
<tr><td>2</td><td>Locked</td><td></td></tr>
<tr><td>3</td><td>Not Configured</td><td></td></tr>
</table>
</div>

### P 5.31.2.1.6 Fixed-Speed Pump 4 Status

Shows the status of fixed-speed pump 4. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5343</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Running</td><td></td></tr>
</table>
</div>

<span id="page-225"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2</td><td>Locked</td><td></td></tr>
<tr><td>3</td><td>Not Configured</td><td></td></tr>
</table>
</div>

### P 5.31.2.1.7 Fixed-Speed Pump 5 Status

Shows the status of fixed-speed pump 5. Running, Locked, Not Configured (terminal is not configured), Off (terminal is configured but the pump is not running).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5344</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Running</td><td></td></tr>
<tr><td>2</td><td>Locked</td><td></td></tr>
<tr><td>3</td><td>Not Configured</td><td></td></tr>
</table>
</div>

### P 5.31.2.1.8 Fixed-Speed Pump 1 Running Hours

Shows running hours of fixed-speed pump 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5350</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.1.9 Fixed-Speed Pump 2 Running Hours

Shows running hours of fixed-speed pump 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5351</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.1.10 Fixed-Speed Pump 3 Running Hours

Shows running hours of fixed-speed pump 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5352</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.1.11 Fixed-Speed Pump 4 Running Hours

Shows running hours of fixed-speed pump 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
</table>
</div>

<span id="page-226"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>5353</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.1.12 Fixed-Speed Pump 5 Running Hours

Shows running hours of fixed-speed pump 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5354</td><td><strong>Unit:</strong></td><td>h</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.1.13 Fixed-Speed Pump 1 Number of Starts

Shows the number of times the fixed-speed pump 1 has started.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5357</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.31.2.1.14 Fixed-Speed Pump 2 Number of Starts

Shows the number of times the fixed-speed pump 2 has started.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5358</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.31.2.1.15 Fixed-Speed Pump 3 Number of Starts

Shows the number of times the fixed-speed pump 3 has started.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5359</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.31.2.1.16 Fixed-Speed Pump 4 Number of Starts

Shows the number of times the fixed-speed pump 4 has started.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5360</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.31.2.1.17 Fixed-Speed Pump 5 Number of Starts

Shows the number of times the fixed-speed pump 5 has started.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5361</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

<span id="page-227"></span>

## Group 5.31.2.2 General Settings

### P 5.31.2.2.1 Maximum Number of Fixed-Speed Pumps

Set the number of available fixed-speed pumps. A maximum of 5 fixed-speed pumps are supported.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 5)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5325</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.2.2 General Fault Response

Select the response of the Multi Pump Controller to a general fault. The response to system faults such as Live Zero, No-Flow, Dry-Run, End of Curve, and Flow Confirmation is not configurable. System faults turn off all pumps.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Turn Off Variable-Speed Pump)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5356</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Turn Off Variable-Speed Pump</td><td>Turn off only the variable-speed pump and continue operating the fixed-speed pumps.</td></tr>
<tr><td>1</td><td>Turn Off All Pumps</td><td>Turn off the variable-speed pump and all fixed-speed pumps.</td></tr>
</table>
</div>

### P 5.31.2.2.3 Motor Start Type

Select the motor start type that fits the application.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Direct on Line)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5363</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Direct on Line</td><td>Select this for motors that are connected directly to the grid.</td></tr>
<tr><td>1</td><td>Softstarter</td><td>Select this if the pumps are connected to a softstarter.</td></tr>
</table>
</div>

## Group 5.31.2.3 Pump Configuration

P 5.31.2.3.1 Fixed-Speed Pump 1 Terminal

Select an output terminal for fixed-speed pump 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5320</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.31.2.3.2 Fixed-Speed Pump 2 Terminal

Select an output terminal for fixed-speed pump 2.

<span id="page-228"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5321</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.3.3 Fixed-Speed Pump 3 Terminal

Select an output terminal for fixed-speed pump 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5322</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.3.4 Fixed-Speed Pump 4 Terminal

Select an output terminal for fixed-speed pump 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5323</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.3.5 Fixed-Speed Pump 5 Terminal

Select an output terminal for fixed-speed pump 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5324</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.3.6 Fixed-Speed Pump 1 Interlock

Select the input to lock or unlock fixed-speed pump 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5335</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.3.7 Fixed-Speed Pump 2 Interlock

Select the input to lock or unlock fixed-speed pump 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5336</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.3.8 Fixed-Speed Pump 3 Interlock

Select the input to lock or unlock fixed-speed pump 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5337</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0228-20.png){width=701px}

<span id="page-229"></span>

### P 5.31.2.3.9 Fixed-Speed Pump 4 Interlock

Select the input to lock or unlock fixed-speed pump 4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5338</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.3.10 Fixed-Speed Pump 5 Interlock

Select the input to lock or unlock fixed-speed pump 5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5339</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.2.4 Staging Settings

### P 5.31.2.4.1 Staging Mode

Select the staging mode. While staging, the drive ramps down in speed, and while destaging, the drive ramps up in speed. The staging mode defines when the process control takes over again. For rapid staging, that happens earlier.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Normal)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5334</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Normal</td><td>During staging/destaging, the drive speed ramps down/up until an impact in the feedback signal is observed, signaling that<br>a fixed-speed pump is started/stopped, and then changes to process control again.</td></tr>
<tr><td>1</td><td>Rapid Staging</td><td>During staging/destaging, the drive speed ramps to the staging/destaging speed (defined by the Staging/Destaging threshold) and then changes to process control again.</td></tr>
</table>
</div>

### P 5.31.2.4.2 Staging Bandwidth

Set the bandwidth within which the pressure is allowed to operate before staging or destaging the fixed-speed pumps.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5326</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.3 Fault Staging Bandwidth

Set the staging bandwidth that is applied when the variable-speed pump is halted due to a fault. A wider staging bandwidth is needed to avoid frequent staging and destaging.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.4</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5355</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
</table>
</div>

![](../../_img/p0229-19.png){width=720px}

<span id="page-230"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.4 Staging Delay

Set the time for which the system feedback must remain below the operating range before a fixed-speed pump is turned on.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>15</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5327</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.5 Destaging Delay

Set the time for which the system feedback must remain above the operating range before a fixed-speed pump is turned off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>15</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5328</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.6 Staging Threshold

Set a percentage between the maximum and minimum speed limits to determine the speed at which the fixed-speed pump is staged.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.9</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5333</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.7 Destaging Threshold

Set a percentage between the maximum and minimum speed limits to determine the speed at which the fixed-speed pump is destaged.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5332</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.8 Override Bandwidth

Set the bandwidth within which the pressure is allowed to operate before an immediate staging or destaging of fixed-speed pumps.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5329</td><td><strong>Unit:</strong></td><td>CustomProcessUnit</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.9 Override Stabilization Time

Set the timer for allowing the system pressure to stabilize after staging a fixed-speed pump.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5330</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.10 Softstarter Ramp Up Delay

<span id="page-231"></span>

Set the delay between staging a softstarter and ramping down the lead pump. This can help eliminate any pressure surges.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5364</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.2.4.11 Softstarter Ramp Down Delay

Set the delay between destaging a softstarter and ramping up the lead pump. This can help eliminate any pressure surges.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 200)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5365</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.3 Deragging Function

## Group 5.31.3.1 Derag Status

### P 5.31.3.1.1 Derag Active

Indicates whether the deragging function is currently active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9100</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.31.3.1.2 Derag Output

Selects which output will indicate when the deragging function is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9103</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.31.3.2 General Settings

### P 5.31.3.2.1 Enable Deragging

Select whether the deragging function is allowed to run.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9107</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.31.3.2.2 Derag Trigger

Selects when the derag function executes: on Start signal, Stop signal, or Both.

<span id="page-232"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9106</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>WORD</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Start</td><td>Enables deragging when the Start signal is received.</td></tr>
<tr><td>2</td><td>Stop</td><td>Enables deragging when the Stop signal is received.</td></tr>
</table>
</div>

### P 5.31.3.2.3 Derag Input

Selects which input will trigger and latch the deragging function to start.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9109</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.3.2.4 Derag Forward Speed

Sets the pump speed for the forward direction during deragging cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9105</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.3.2.5 Derag Reverse Speed

Sets the pump speed for the reverse direction during deragging cycles.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9108</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.3.2.6 Derag Cycles

Number of deragging cycles the drive will execute.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 10)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9101</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.3.2.7 Derag Run Time

Time the drive runs at derag speed during each pulse.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9104</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.31.3.2.8 Derag Delay Time

<span id="page-233"></span>

Pause duration between deragging pulses. Allows the pump contents to settle before the next pulse begins.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9102</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
