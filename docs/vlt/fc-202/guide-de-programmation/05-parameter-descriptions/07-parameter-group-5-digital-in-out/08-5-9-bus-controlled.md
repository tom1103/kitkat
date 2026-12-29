# 5.7.8 5-9* Bus-controlled

This parameter group selects digital and relay outputs via a fieldbus setting.

## 5-90 Digital & Relay Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0xFFFFFFFF</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-184"></span>

This parameter holds the state of the digital outputs and relays that is controlled by bus. A logical 1 indicates that the output is high or active. A logical 0 indicates that the output is low or inactive.

## 5-92 Application Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0xFFFFFFFF</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for writing control words from BacNetIP to sleep, external interlock, and latched pump derag requests.

## 5-93 Pulse Out #27 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 27 when the terminal is configured as [45] Bus Controlled in parameter 5-60 Terminal 27 Pulse Output Variable.

## 5-94 Pulse Out #27 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 27 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-60 Terminal 27 Pulse Output Variable and a timeout is detected.

## 5-95 Pulse Out #29 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 29 when the terminal is configured as [45] Bus Controlled in parameter 5-63 Terminal 29 Pulse Output Variable.

## 5-96 Pulse Out #29 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal 29 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-63 Terminal 29 Pulse Output Variable and a timeout is detected.

## 5-97 Pulse Out #30/6 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../../_img/p0184-19.png){width=701px}

<span id="page-185"></span>

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [45] Bus ctrl. in parameter 5-66 Terminal X30/6 Pulse Output Variable.

## 5-98 Pulse Out #30/6 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Changing during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the output frequency transferred to output terminal X30/6 when the terminal is configured as [48] Bus Ctrl Timeout in parameter 5-66 Terminal X30/6 Pulse Output Variable and a timeout is detected.
