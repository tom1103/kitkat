# 6.5.1 3-0* Reference Limits

### 3-00 Reference Range

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the range of the reference signal and the feedback signal. Signal values can be positive only, or positive and negative. The minimum limit may have a negative value, unless [1] Speed closed loop control or [3] Process is selected in parameter 1-00 Configuration Mode.

<span id="page-140"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Min - Max</td><td>Select the range of the reference signal and the feedback signal. Signal values can be positive only, or positive and negative.<br>The minimum limit may have a negative value, unless [1] Speed closed loop control or [3] Process is selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[1]</td><td>-Max - +Max</td><td>For both positive and negative values (both directions, relative to parameter 4-10 Motor Speed Direction).</td></tr>
</table>
</div>

### 3-01 Reference/Feedback Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the unit to be used in process PID control references and feedbacks. Parameter 1-00 Configuration Mode must be either [3] Process or [8] Extended PID Control.

- **Option Name Description** [0] None [1] % [2] RPM [3] Hz [4] Nm [5] PPM [10] l/min [12] Pulse/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m

![](../../_img/p0140-06.png){width=701px}

<span id="page-141"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[150]</td><td>lb ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in<sup>3</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[180]</td><td>HP</td><td></td></tr>
</table>
</div>

### 3-02 Minimum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 ReferenceFeedbackUnit - par. 3-03 Maximum Reference</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-142"></span>

Enter the minimum reference. The minimum reference is the lowest value obtainable by summing all references. Minimum reference is active only when parameter 3-00 Reference Range is set to [0] Min.- Max. The minimum reference unit matches:

- The configuration of parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-01 Reference/ Feedback Unit.

If option [10] Synchronization is selected in parameter 1-00 Configuration Mode, this parameter defines the maximum speed deviation when performing the position offset defined in parameter 3-26 Master Offset. Also see parameter 3-28 Master Offset Speed Ref.

### 3-03 Maximum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.000 - 999999.999 Reference FeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum reference. The maximum reference is the highest value obtainable by summing all references. The maximum reference unit matches:

- The configuration selected in parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-00 Reference Range.

If [9] Positioning is selected in parameter 1-00 Configuration Mode, this parameter defines the default speed for positioning.

### 3-04 Reference Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Sum</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Sum</td><td>Sums both external and preset reference sources.</td></tr>
<tr><td>[1]</td><td>External/Preset</td><td>Use either the preset or the external reference source. Shift between external and preset via a command or a digital input.</td></tr>
</table>
</div>

### 3-05 On Reference Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the tolerance window for on-reference or on-target status. Depending on the option selected in parameter 1-00 Configuration Mode, this parameter defines the following:

- Speed mode: Speed window for on-reference status.

- Torque mode: Torque window for on-reference status.

- Position mode: Speed window for on-target status. See also parameter 3-08 On Target Window.

NOTE: Parameter 3-08 On Target Window is only available in FC 302 with IMC software version 48.0X and newer.

<span id="page-143"></span>

### 3-06 Minimum Position

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-100000 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648<br>- 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X and newer.

Enter the minimum position. This parameter defines the position range in linear axis mode (parameter 17-76 Position Axis Mode) and in the position limit function (parameter 4-73 Position Limit Function).

### 3-07 Maximum Position

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-100000 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648<br>- 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Enter the maximum position. This parameter defines the position range in linear axis mode (parameter 17-76 Position Axis Mode). Position range limits:

- Linear: Parameter 3-06 Minimum Position to parameter 3-07 Maximum Position.

- Rotary: 0–parameter 3-07 Maximum Position.

The position limit function uses this parameter (parameter 4-73 Position Limit Function).

### 3-08 On Target Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

The drive considers the positioning completed and sends the on target signal when the actual position is within parameter 3-08 On Target Window for the duration of parameter 3-09 On Target Time and the actual speed is less than parameter 3-05 On Reference Window.

### 3-09 On Target Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
</table>
</div>

![](../../_img/p0143-18.png){width=720px}

<span id="page-144"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Enter the time for evaluating the on-target window, see also parameter 3-08 On Target Window.
