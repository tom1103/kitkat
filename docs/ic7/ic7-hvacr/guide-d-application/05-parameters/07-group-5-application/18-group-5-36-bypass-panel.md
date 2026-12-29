# Group 5.36 Bypass Panel

### P 5.36.1 Bypass Panel Status

Shows the current active unit of the bypass panel.

<span id="page-259"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6800</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td></td></tr>
<tr><td>1</td><td>Drive</td><td>Control the motor with the variable frequency converter.</td></tr>
<tr><td>2</td><td>Bypass</td><td>Bypass drive control and connect the motor directly to the grid.</td></tr>
</table>
</div>

### P 5.36.2 Bypass Mode Change

Select the requested mode for bypass panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Drive)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6801</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Drive</td><td>Control the motor with the variable frequency converter.</td></tr>
<tr><td>1</td><td>Bypass</td><td>Bypass drive control and connect the motor directly to the grid.</td></tr>
</table>
</div>

### P 5.36.3 Bypass Auto Switch Delay

Set the time delay before automatically switching to bypass mode when the drive unit reports a fault.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>Parameter Type:</td><td><strong>Selection</strong></td><td></td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6802</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>The feature is disabled.</td></tr>
<tr><td>5</td><td>5 s</td><td>Fixed value: 5 s.</td></tr>
<tr><td>10</td><td>10 s</td><td>Fixed value: 10 s.</td></tr>
<tr><td>30</td><td>30 s</td><td>Fixed value: 30 s.</td></tr>
</table>
</div>

### P 5.36.4 Unit Output Phase Sequence

Set the output phase sequence of the panel unit. This function virtually swaps the output phases, which can be used to change the direction of motor rotation without having to physically rewire motor cables.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (UVW)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6803</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0259-17.png){width=720px}

<span id="page-260"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>UVW</td><td>Select the normal phase sequence.</td></tr>
<tr><td>1</td><td>WVU</td><td>Select the reverse phase sequence.</td></tr>
</table>
</div>
