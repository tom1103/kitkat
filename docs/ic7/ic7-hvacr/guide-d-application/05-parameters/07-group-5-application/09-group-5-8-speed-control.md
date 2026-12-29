# Group 5.8 Speed Control

## Speed Control Overview

Parameter group 5.8 Speed Controlcontains the settings and the readout values related to the speed controller.

## Group 5.8.1 Speed Control Status

### P 5.8.1.1 Motor Shaft Speed

Shows the shaft speed in RPM.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-100000 — 100000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9010</td><td><strong>Unit:</strong></td><td>rpm</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.2 Motor Speed

Shows the actual motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9011</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.3 Output Frequency

Shows the output frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9015</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.6 Speed Error

Shows the difference between speed reference after ramp and motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4023</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.7 Speed Reference

Shows the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1718</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.1.8 Speed Reference Before Ramp

Shows the value of speed reference before the ramp generator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2000 — 2000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6049</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
</table>
</div>

![](../../_img/p0174-23.png){width=701px}

<span id="page-175"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.9 Speed Reference After Ramp

Shows the value of the speed reference after the ramp generator.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6150</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.10 Final Speed Reference

Shows the value of the speed reference before feeding it to the speed controller.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6151</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.11 Control Panel Speed Reference

Shows the value of the speed reference given from the control panel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6153</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 5.8.1.12 Absolute Output Frequency Output

Select an output terminal for the output frequency scaled between 0 Hz and positive speed limits in Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2300</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list of this parameter.

### P 5.8.1.13 Absolute Speed Reference Output

Select an output terminal for the absolute speed reference, scaled between 0 and positive speed limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2304</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list of this parameter.

<span id="page-176"></span>

### P 5.8.1.14 Output Frequency Output

Select an output terminal for the output frequency scaled between minimum speed limit and positive speed limits in Hz.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2308</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list of this parameter.

### P 5.8.1.17 Logic Speed Reference

Shows Logic speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21110</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.3 Speed Limits and Monitor

### P 5.8.3.1 Maximum Speed Limit

Set the maximum speed in both positive and negative directions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1729</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

### P 5.8.3.3 Minimum Speed Limit

Set the minimum speed for positive and negative direction.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1722</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.3.4 High Speed Warning

Set the speed value which activates the high speed warning. Activated after 1 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1200</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.3.5 High Speed Fault

Set the speed value which activates the high speed fault after a delay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1000</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1201</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
</table>
</div>

![](../../_img/p0176-21.png){width=701px}

<span id="page-177"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.3.6 High Speed Fault Delay

Set the delay time after which a fault is issued if the speed set for high speed fault is exceeded.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1202</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.3.7 Start Speed Fault

Set the speed which must be reached within the delay time after start. Otherwise a fault is issued.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1203</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.3.8 Start Speed Fault Delay

Set the time after which a fault is the issued if start speed fault value is not reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1204</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.3.9 Low Speed Monitor Limit

Set the speed value which activates the low speed fault after a delay.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1205</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.3.10 Low Speed Fault Delay

Set the delay after which a fault is issued if speed drops below the level set for low speed monitor limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 360)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1206</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-178"></span>

Group 5.8.4 Speed Reference

![](../../_img/p0178-02.png){width=682px}

**Figure 85: Reference Handling for Speed Control**

<span id="page-179"></span>

### P 5.8.4.1 Speed Reference 1 Input

Select the input terminal or a predefined fixed value for the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>501</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.2 Speed Reference 2 Input

Select the input terminal or a predefined fixed value for the speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>502</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.3 Speed Reference 1 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1724</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.4 Speed Reference 1 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1725</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.5 Speed Reference 2 Max.

Set the maximum value of the reference. It defines the upper point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1726</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.6 Speed Reference 2 Min.

Set the minimum value of the reference. It defines the lower point for the scaling of the reference input.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1727</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.7 Preset Speed Reference Selector

Select the preset reference. The preset reference can be selected as a fixed value or by 3 digital inputs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Preset 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-180"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>702</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Bit Selection</td><td>Use digital inputs to select the preset reference number.</td></tr>
<tr><td>1</td><td>Preset 1</td><td>Use preset 1.</td></tr>
<tr><td>2</td><td>Preset 2</td><td>Use preset 2.</td></tr>
<tr><td>3</td><td>Preset 3</td><td>Use preset 3.</td></tr>
<tr><td>4</td><td>Preset 4</td><td>Use preset 4.</td></tr>
<tr><td>5</td><td>Preset 5</td><td>Use preset 5.</td></tr>
<tr><td>6</td><td>Preset 6</td><td>Use preset 6.</td></tr>
<tr><td>7</td><td>Preset 7</td><td>Use preset 7.</td></tr>
<tr><td>8</td><td>Preset 8</td><td>Use preset 8.</td></tr>
</table>
</div>

### P 5.8.4.8 Preset Speed 1

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>703</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.9 Preset Speed 2

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>20</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>704</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.10 Preset Speed 3

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>30</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>705</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.11 Preset Speed 4

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>40</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>706</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-181"></span>

### P 5.8.4.12 Preset Speed 5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>707</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.13 Preset Speed 6

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>60</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>708</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.14 Preset Speed 7

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>70</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>709</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.15 Preset Speed 8

Set the value of the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>80</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>710</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.16 Preset Speed Reference Bit 0 Input

Select the digital input used as bit 0 addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>711</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.17 Preset Speed Reference Bit 1 Input

Select the digital input used as bit 1 for addressing the preset reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>712</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.18 Preset Speed Reference Bit 2 Input

Select the digital input used as bit 2 for addressing the preset reference.

**Default Value:** – **Parameter Type:** Selection

<span id="page-182"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>713</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.19 Fieldbus Speed Reference Scale

Set the fieldbus reference scale equal to 100% reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>50</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1723</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.20 Low Reference Limit

Reference below this limit is considered to be 0 and coasts the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0.5</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5044</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.4.21 Speed Ref. Filter Tc

Set the time constant of the reference filter. Set to 0 disables the filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1719</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.5 Reference Freeze

This feature makes it possible to freeze the active reference by a digital input to the actual output speed and to increase/decrease the reference by using 2 other digital inputs. Additionally, independent ramp times, delays, and speed steps can be configured.

When enabling the freeze reference feature, the reference is frozen to the actual output. If this reference is outside of the allowed speed range, the frozen reference is set to the closest speed limit. After starting up or after cycling the power of the drive, the reference for the freeze feature is set to either the last freeze reference or to the minimum speed of the drive. See parameter 5.8.5.7 Freeze Initialization.

When reaching the upper or lower speed limits of the drive, the freeze reference is not further increased or decreased in the limited direction. If the drive is configured for both rotation directions and a minimum speed has been defined, the reference bypasses the area between the positive and the negative minimum speed while Freeze Up or Freeze Down are used.

<span id="page-183"></span>

![](../../_img/p0183-01.png){width=682px}

**Figure 86: Reference Freeze Example**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Freeze Up/Down Ramp Time</td><td>2</td><td>Freeze Up/Down Ramp Delay</td></tr>
<tr><td>3</td><td>Freeze Up/Down Step Delta</td><td></td><td></td></tr>
</table>
</div>

### P 5.8.5.1 Freeze Input

Select the digital input for freezing the reference. Freezing is used to control the speed reference with 2 digital inputs, 1 increasing the reference and the other decreasing the reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1000</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.5.2 Freeze Up Input

Select the digital input for increasing the reference while reference freezing is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1001</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.5.3 Freeze Down Input

Select the digital input for decreasing the reference while reference freezing is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1002</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.5.4 Freeze Ramp Time

Set the ramp time for increasing/decreasing the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1003</td><td><strong>Unit:</strong></td><td>s</td></tr>
</table>
</div>

<span id="page-184"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.5.5 Freeze Ramp Delay

Set the delay before ramping the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>4</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 3600)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1004</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.5.6 Freeze Step Delta

Set the reference step for increasing/decreasing the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1005</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.5.7 Freeze Initialization

Enable freeze initialization. If enabled, freeze reference is initialized to the minimum speed after start-up or a start signal is applied. If disabled, the latest value is used.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1006</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 5.8.5.8 Freeze Ramp/Step Mode

Select how to increase or decrease the reference while reference freeze is active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Step and Ramp)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1007</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Step and Ramp</td><td>Step increment and ramp thereafter.</td></tr>
<tr><td>1</td><td>Ramp</td><td>Ramp increment.</td></tr>
<tr><td>2</td><td>Step</td><td>Step increment.</td></tr>
</table>
</div>

<span id="page-185"></span>

## Group 5.8.6 Speed Ramps

## Speed Ramps Overview

Ramps are used for reaching the desired speed reference in a controlled manner. The parameters in the Speed Ramps parameter group are used to select the ramp type and to adjust their shapes.

Ramps 1–4 can be configured as linear ramps. A linear ramp provides the motor a constant acceleration.

The following diagram illustrates how the ramp parameters are used for adjusting the ramp profiles.

![](../../_img/p0185-06.png){width=696px}

*Figure 87: Speed Ramps*

## Group 5.8.6.1 Speed Ramp Settings

### P 5.8.6.1.1 Ramp Selector

Select the speed ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Ramp 1)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1100</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>4</td><td>Bit Selection</td><td>Use digital inputs to select ramp.</td></tr>
<tr><td>0</td><td>Ramp 1</td><td>Use ramp 1.</td></tr>
<tr><td>1</td><td>Ramp 2</td><td>Use ramp 2.</td></tr>
<tr><td>2</td><td>Ramp 3</td><td>Use ramp 3.</td></tr>
<tr><td>3</td><td>Ramp 4</td><td>Use ramp 4.</td></tr>
</table>
</div>

### P 5.8.6.1.2 Ramp Selection Bit 0 Input

Select the digital input used as bit 0 addressing the speed ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1130</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../../_img/p0185-16.png){width=720px}

<span id="page-186"></span>

### P 5.8.6.1.3 Ramp Selection Bit 1 Input

Select the digital input used as bit 1 addressing the speed ramp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1131</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.6.2 Ramp 1

### P 5.8.6.2.2 Ramp 1 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1101</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.6.2.3 Ramp 1 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1105</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.6.3 Ramp 2

### P 5.8.6.3.2 Ramp 2 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1106</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.6.3.3 Ramp 2 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1102</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.6.4 Ramp 3

### P 5.8.6.4.2 Ramp 3 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1103</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-187"></span>

### P 5.8.6.4.3 Ramp 3 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1107</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.6.5 Ramp 4

### P 5.8.6.5.2 Ramp 4 Accel. Time

Set the acceleration time from 0 to nominal motor speed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1104</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.6.5.3 Ramp 4 Decel. Time

Set the deceleration time from nominal motor speed to 0.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1108</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.6.7 Pump Ramps

### P 5.8.6.7.1 Initial Ramp Time

Set the initial ramp time. The initial ramp is active from start until the minimum motor speed limit is reached.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1460</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.6.7.2 Final Ramp Time

Set the final ramp time. The final ramp is active while stopping from the check valve speed limit until stopped.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1461</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.6.7.3 Check Valve Ramp Time

While stopping, the check valve ramp is active from the minimum speed limit until the check valve speed limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1462</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.6.7.4 Check Valve Speed Limit

<span id="page-188"></span>

The speed at which the check valve ramp is deactivated and final ramp is activated.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1463</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 5.8.8 Speed Bypass

Some systems call for some output frequencies to be avoided due to, for example, mechanical resonance problems. With the parameters of this group, a definition of the bandwidth around each of these parameters can be provided.

These parameters allow the setting of up to 4 speed bands that are avoided.

### P 5.8.8.1 Band 1, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4520</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.8.2 Band 1, High Limit

Set the bypass hysteresis speed band, high limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4521</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.8.3 Band 2, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4522</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.8.4 Band 2, High Limit

Set the bypass hysteresis speed band, high limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4523</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.8.5 Band 3, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4524</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

P 5.8.8.6 Band 3, High Limit

<span id="page-189"></span>

Set the bypass hysteresis speed band, high limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4525</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.8.7 Band 4, Low Limit

Set the bypass hysteresis speed band, low limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4526</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### P 5.8.8.8 Band 4, High Limit

Set the bypass hysteresis speed band, high limit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4527</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
