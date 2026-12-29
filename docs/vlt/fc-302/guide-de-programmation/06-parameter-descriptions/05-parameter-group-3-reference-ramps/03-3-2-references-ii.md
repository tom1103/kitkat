# 6.5.3 3-2* References II

## 3-20 Preset Target

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Set up to 8 target positions. Select from the 8 preset positions using digital inputs or the fieldbus control word.

## 3-21 Touch Target

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648<br>- 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

The value 2147483647 = Latch Only. With Latch Only actual position of touch sensor is latched and updated in parameter 18-25 Latched Actual Pos but no positioning is executed. Enter the target position in touch probe positioning mode. This parameter defines the distance from the detection event of the touch probe sensor to the final target position in position units.

## 3-22 Master Scale Numerator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../../_img/p0152-16.png){width=701px}

<span id="page-153"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator define the gear ratio between the master and the follower in synchronization mode.

## 3-23 Master Scale Denominator

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648 -2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Refer to parameter 3-22 Master Scale Numerator.

## 3-24 Master Lowpass Filter Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20 ms</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 2000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Enter the time constant for master speed calculation in synchronizing mode.

## 3-25 Fieldbus Sync. Resolution

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1048576</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Set the resolution of the fieldbus reference in synchronization mode. 0 sets the full unsigned 32-bit value, 2<sup>32</sup> = 429496729.

## 3-26 Master Offset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Range, -2147483648<br>- 2147483647 AbsolutePositionUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-154"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.0X or newer.

Enter the position offset between the master and the follower in synchronization mode. This value is added to the follower position at each activation of a digital input with option [113] Enable Reference or bit 5 of the fieldbus control word. Parameter 3-02 Minimum Reference defines the maximum deviation from the actual master speed during the execution of the offset.

## 3-27 Virtual Master Max Ref

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50.0 RPS</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - 590.0 RPS</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.1X or newer.

Enter the maximum reference for the virtual master. The actual reference is set relative to this value using the source selected in parameter 3-15 Reference Resource 1 or fieldbus reference 1. The rotation direction is controlled by the forward/reverse signal on a digital input or fieldbus. Use parameter group 3-6* Ramp 3 to configure acceleration and deceleration.

## 3-28 Master Offset Speed Ref

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1500 RPM</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.2X or newer.

Enter the speed reference for changing the master offset in synchronization mode. To ensure compatibility with software versions 48.01 and 48.10, this parameter is only active when parameter 3-02 Minimum Reference is set to 0.

## 3-29 Interpolation Time Period

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the time interval of the cyclic reference for CSV, CSP, or synchronizing. **CSV:** When providing only speed reference. Acceleration/ deceleration is interpolated based on this time interval. **CSP/Synchronizing:** When only providing position reference speed and acceleration/deceleration is interpolated based on this time interval.

<span id="page-155"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Range</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0], default 1</td><td>1–1000</td><td>The time period in seconds but actual time is scaled by index 1.</td></tr>
<tr><td>[1], default -3</td><td>-3–0</td><td>The exponent for the time period in index 0. Actual time = index 0 to the power of index 1. Example: Index 0 = 1 and index 1 = -3 ⇒ time set in ms.</td></tr>
</table>
</div>
