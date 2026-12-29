# Group 5.3 Load

## Load Status (Menu Index 5.3.1)

### P 5.3.1.1 Inertia Estimation Status

Shows the status of the inertia estimation routine. 0 = Inactive, 1 = In progress, 2 = Completed successfully, 3 = Completed unsuccessfully.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>666</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Inactive</td><td></td></tr>
<tr><td>1</td><td>In progress</td><td></td></tr>
<tr><td>2</td><td>Completed successfully</td><td></td></tr>
<tr><td>3</td><td>Completed unsuccessfully</td><td></td></tr>
</table>
</div>

## Group 5.3.3 Torque & AEO

### P 5.3.3.1 Torque Characteristic

Select the torque characteristics matching the application needs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Automatic Energy Optimization (AEO))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2809</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Constant torque (CT)</td><td>Typically used for applications where high load is present in the full speed range.</td></tr>
<tr><td>1</td><td>Variable torque (VT)</td><td>Typically used with quadratic loads like fans and centrifugal pumps.</td></tr>
<tr><td>2</td><td>Automatic Energy Optimization (AEO)</td><td>Motor magnetization is adapted to the current load. This functionality optimizes energy efficiency, but reduces dynamics to torque changes.</td></tr>
</table>
</div>

### P 5.3.3.2 AEO Minimum Speed

Set the speed above which Automatic Energy Optimization (AEO) is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2810</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.3.3.3 AEO Minimum Magnetization

<span id="page-152"></span>

Set the minimum magnetization current used by Automatic Energy Optimization (AEO).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2811</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.3.3.4 Variable Torque Zero Speed Magnetization

Set the magnetization current level at 0 speed. Used in variable torque (VT) setting.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>66</td><td><strong>Parameter Type:</strong></td><td>Range (40 — 90)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>8020</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
