# 6.4 8-5* Digital/Bus

## 8-50 Coasting Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the coasting function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the coasting function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the coasting function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the coasting function.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the coasting function.</td></tr>
</table>
</div>

## 8-51 Quick Stop Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102 and VLT® AutomationDrive FC 301/FC 302, the default value is [3] Logic OR._

Select the control of the quick stop function via the terminals and/or via the bus.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td></td></tr>
<tr><td>[1]</td><td>Bus</td><td></td></tr>
<tr><td>[2]</td><td>Logic AND</td><td></td></tr>
<tr><td>[3]</td><td>Logic OR</td><td></td></tr>
<tr><td>[4]</td><td>Disabled</td><td>NOTE: This option is only available in FC 202.<br>The quick stop function is disabled.</td></tr>
</table>
</div>

## 8-52 DC Brake Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select control of the DC brake via the terminals (digital input) and/or via the fieldbus.

NOTE: When parameter 1-10 Motor Construction is set to [1] PM non-salient SPM, only selection [0] Digital input is available.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>Activate a start command via a digital input.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>Activate a start command via a serial communication port or fieldbus option.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>Activate a start command via the fieldbus/serial communication port and also via 1 of the digital inputs.</td></tr>
<tr><td>[3]</td><td>Logic OR</td><td>Activate a start command via the fieldbus/serial communication port or via 1 of the digital inputs.</td></tr>
</table>
</div>

## 8-53 Start Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the start function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the start function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the start function.</td></tr>
</table>
</div>

![](../_img/p0063-14.png){width=720px}

<span id="page-64"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the start function.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the start function.</td></tr>
</table>
</div>

## 8-54 Reversing Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the reversing function.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the reversing function.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the reversing function.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the reversing function.</td></tr>
<tr><td>[3]</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the reversing function.</td></tr>
</table>
</div>

## 8-55 Set-up Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger for the setup selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the setup selection.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the setup selection.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the setup selection.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the setup selection.</td></tr>
</table>
</div>

## 8-56 Preset Reference Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[3] Logic OR</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-65"></span>

Select the trigger for the preset reference selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Digital input</td><td>A digital input triggers the preset reference selection.</td></tr>
<tr><td>[1]</td><td>Bus</td><td>A serial communication port or the fieldbus triggers the preset reference selection.</td></tr>
<tr><td>[2]</td><td>Logic AND</td><td>The fieldbus/serial communication port and a digital input trigger the preset reference selection.</td></tr>
<tr><td>[3]*</td><td>Logic OR</td><td>The fieldbus/serial communication port or a digital input triggers the preset reference selection.</td></tr>
</table>
</div>
