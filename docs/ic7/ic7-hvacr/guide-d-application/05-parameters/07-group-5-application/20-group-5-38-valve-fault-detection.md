# Group 5.38 Valve Fault Detection

### P 5.38.1 Enable Valve Fault Detection

Enable or disable the valve fault detection monitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6640</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-274"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

### P 5.38.2 Valve Fault Response

Select the response level when a valve fault is detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6647</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.38.3 Detection Threshold

Set the threshold for detecting a valve fault. A lower value increases sensitivity.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.05</td><td><strong>Parameter Type:</strong></td><td>Range (0.01 — 0.3)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6641</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.38.4 Feedback Terminal

Select the analog input terminal used for the valve position feedback signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6643</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.38.5 Setpoint Terminal

Select the analog output terminal used for the valve setpoint signal.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6644</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.38.6 Valve Fault Status

Indicates if a valve fault has been detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6645</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

![](../../_img/p0274-19.png){width=701px}

<span id="page-275"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Not Detected</td><td>The situation is not detected.</td></tr>
<tr><td>1</td><td>Detected</td><td>The situation is detected.</td></tr>
</table>
</div>

### P 5.38.7 Valve Fault Output

Select an output for indicating that a valve fault is detected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6646</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
