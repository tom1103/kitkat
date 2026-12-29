# 6.7.1 5-0* Digital I/O Mode

NOTE:

The following parameter is only available in FC 302:

l Parameter 5-02 Terminal 29 Mode

<span id="page-198"></span>

This parameter group contains parameters for configuring the input and output using NPN and PNP.

## 5-00 Digital I/O Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] PNP</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: Perform a power cycle to activate the parameter once it has been changed.

Digital inputs and programmed digital outputs are preprogrammable for operation either in PNP or NPN systems.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>PNP</td><td>Action on positive directional pulses (↕). PNP systems are pulled down to GND.</td></tr>
<tr><td>[1]</td><td>NPN</td><td>Action on negative directional pulses (↕). NPN systems are pulled up to +24 V, internally in the drive.</td></tr>
</table>
</div>

## 5-01 Terminal 27 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Converison index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Input</td><td>Defines terminal 27 as a digital input.</td></tr>
<tr><td>[1]</td><td>Output</td><td>Defines terminal 27 as a digital output.</td></tr>
</table>
</div>

## 5-02 Terminal 29 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Input</td><td>Defines terminal 29 as a digital input.</td></tr>
<tr><td>[1]</td><td>Output</td><td>Defines terminal 29 as a digital output.</td></tr>
</table>
</div>
