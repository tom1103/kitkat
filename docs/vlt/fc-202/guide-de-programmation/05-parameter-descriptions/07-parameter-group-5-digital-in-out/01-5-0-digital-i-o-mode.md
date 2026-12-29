# 5.7.1 5-0* Digital I/O Mode

Parameters for configuring the input and output using NPN and PNP.

## 5-00 Digital I/O Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] PNP - Active at 24V</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

**NOTE:** Perform a power cycle to activate the parameter once it has been changed.

Digital inputs and programmed digital outputs are preprogrammable for operation either in PNP or NPN systems.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>PNP - Active at 24V</td><td>Action on positive directional pulses (0). PNP systems are pulled down to GND.</td></tr>
<tr><td>[1]</td><td>NPN - Active at 0V</td><td>Action on negative directional pulses (1). NPN systems are pulled up to +24 V, internally in the drive.</td></tr>
</table>
</div>

## 5-01 Terminal 27 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Input</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

<span id="page-142"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Converison index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]* Input</td><td>Defines terminal 27 as a digital input.</td></tr>
<tr><td>[1] Output</td><td>Defines terminal 27 as a digital output.</td></tr>
<tr><td><strong>5-02 Terminal 29 Mode</strong></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] Input</td><td><strong>Parameter type:</strong> Option</td></tr>
<tr><td><strong>Setup:</strong> All setups</td><td><strong>Conversion index:</strong> –</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong> True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Input</td><td>Defines terminal 29 as a digital input.</td></tr>
<tr><td>[1]</td><td>Output</td><td>Defines terminal 29 as a digital output.</td></tr>
</table>
</div>
