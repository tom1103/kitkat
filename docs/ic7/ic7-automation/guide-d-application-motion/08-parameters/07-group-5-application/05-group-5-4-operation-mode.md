# 8.7.5 Group 5.4 Operation Mode

## 8.7.5.1 Group 5.4.1 Operation Mode Status

### P 5.4.1.1 Active Operation Mode

Shows the active operation mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3460</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Speed Control</td><td></td></tr>
<tr><td>1</td><td>Torque control</td><td>The drive controls the motor torque.</td></tr>
<tr><td>3</td><td>Position Control</td><td></td></tr>
<tr><td>4</td><td>Homing Mode</td><td></td></tr>
<tr><td>5</td><td>Gear control</td><td></td></tr>
</table>
</div>

## 8.7.5.2 Group 5.4.2 Settings

### P 5.4.2.16 Operation Mode

Select the drive operation mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Speed control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2500</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Speed control</td><td>The drive controls the motor speed.</td></tr>
<tr><td>1</td><td>Torque control</td><td>The drive controls the motor torque.</td></tr>
<tr><td>3</td><td>Position control</td><td></td></tr>
<tr><td>5</td><td>Gear control</td><td></td></tr>
</table>
</div>

### P 5.4.2.22 Alternative Operation Mode Input

Select the digital input terminal for activating the alternative operation mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-201"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>3469</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

## P 5.4.2.23 Alternative Operation Mode

Select the alternative operation mode. This mode is used if the alternative operation mode input is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Speed control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3465</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Speed control</td><td>The drive controls the motor speed.</td></tr>
<tr><td>1</td><td>Torque control</td><td>The drive controls the motor torque.</td></tr>
<tr><td>3</td><td>Position control</td><td></td></tr>
<tr><td>5</td><td>Gear control</td><td></td></tr>
</table>
</div>
