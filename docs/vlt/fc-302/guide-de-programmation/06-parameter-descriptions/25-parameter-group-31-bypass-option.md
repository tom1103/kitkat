# 6.25 Parameter Group 31- Bypass Option

NOTE: This parameter group is only available in FC 302.

### 31-00 Bypass Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Drive</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the bypass operating mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Drive</td><td>The drive operates the motor.</td></tr>
<tr><td>[1]</td><td>Bypass</td><td>The motor is operated at full speed during bypass mode.</td></tr>
</table>
</div>

### 31-01 Bypass Start Time Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>30 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Setting the time delay to pass from the bypass receives a run command until it starts the motor at full speed. A countdown timer shows the remaining time.

### 31-02 Bypass Trip Time Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 300 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Setting the time delay to pass from the drive experiences an alarm that stops it and until the motor is automatically switched to bypass control. If the delay is set to 0, a drive alarm does not automatically switch the motor to bypass control.

### 31-03 Test Mode Activation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0636-18.png){width=701px}

<span id="page-637"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Test mode is disabled.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>The motor runs in bypass while the drive can be tested into an open circuit. In this mode, keypad does not control start/stop of bypass.</td></tr>
</table>
</div>

### 31-10 Bypass Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the status of the bypass as a hexadecimal value.

### 31-11 Bypass Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the number of hours in which the motor has run in bypass mode. The counter can be reset in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.

### 31-19 Remote Bypass Activation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>
