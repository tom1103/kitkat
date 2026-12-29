# 6.39 Parameter Group 44- Motor Protection

## 6.39.1 44-2* Check Motor

NOTE: This parameter group is only available in FC 302.

This parameter group contains parameters for configuration and readout for the "check for correct motor" functionality enabled in parameter 1-47 Torque Calibration by selecting either [5] 1st start check motor or [6] Every st. check motor.

#### 44-20 Max Cable Resistance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.0 Ohm</td><td><strong>Parameter type:</strong></td><td>Range, 0.0 - 100.0000 Ohm</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-4</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the resistance to be used as an offset for the Rs maximum value used in parameter 1-47 Torque Calibration, options [5] 1st start check motor and [6] Every st. check motor.

#### 44-27 Estimated D-axis Inductance (Ld)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.000 mH</td><td><strong>Parameter type:</strong></td><td>Range, 0.000 - 1000000.000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-6</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When [5] 1st start check motor or [6] Every st. check motor is selected in parameter 1-47 Torque Characteristics, the last estimated Ld is shown.

#### 44-29 Estimated Back EMF at 1000 RPM

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65000 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When [5] 1st start check motor or [6] Every st. check motor is selected in parameter 1-47 Torque Characteristics, the last estimated Back EMF at 1000 RPM is shown.
