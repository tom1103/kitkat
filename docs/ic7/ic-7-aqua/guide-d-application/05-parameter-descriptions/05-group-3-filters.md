# Group 3 Filters

## Filters Overview

This parameter group contains parameters for configuring, monitoring, and controlling the input filters and output filters.

## Group 3.1 Filters & Brake Chopper Status

#### P 3.1.1 Brake Power

Shows the power dissipated in the brake resistor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2933</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

<span id="page-115"></span>

#### P 3.1.2 Average Brake Power

Shows the average power dissipated in the brake resistor, calculated over 120 s.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2934</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 3.1.3 AHF Capacitor Connected

Shows if the advanced harmonic filter (AHF) capacitor is connected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5410</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>False</td><td>Fixed value - False.</td></tr>
<tr><td>1</td><td>True</td><td>Fixed value - True.</td></tr>
</table>
</div>

## Group 3.4 Advanced Harmonic Filter

#### P 3.4.1 Advanced Harmonic Filter

Select if the Advanced Harmonic Filter is connected to the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3410</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

#### P 3.4.2 Capacitor Disconnect Output

Select the output terminal for disconnecting the capacitor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3412</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 3.4.3 Thermal Switch Response

Select which function is activated if the thermal input indicates too high a temperature.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3413</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0115-21.png){width=720px}

<span id="page-116"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>2</td><td>Derate</td><td>The drive issues a fault, continues operation, and derates to protect the filter.</td></tr>
</table>
</div>

#### P 3.4.4 Thermal Switch Input

Select the digital input terminal for the thermal switch.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3414</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 3.4.5 Power Stabilizer Gain

Set the controller gain for power stabilization. The power stabilizer dampens possible resonance with the grid. If set to -1 the value is selected automatically, if set to 0 the controller is disabled.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>-1</td><td><strong>Parameter Type:</strong></td><td>Range (-1 — 500)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3415</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 3.4.6 Power Stabilizer Bandwidth

Set the controller bandwidth for power stabilization.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>100</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>3416</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## Group 3.5 Output Filter

#### P 3.5.1 Output Filter Type

Select the output filter type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5501</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output filter connected.</td></tr>
<tr><td>1</td><td>Sine-wave Filter</td><td>When using a sine-wave filter, the maximum output current of the drive might be reduced to protect the filter and drive. Check and correct the values for filter capacitance and inductance.</td></tr>
</table>
</div>

![](../_img/p0116-19.png){width=701px}

<span id="page-117"></span>

#### P 3.5.2 Filter Capacitance

Set the capacitance of the output filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5502</td><td><strong>Unit:</strong></td><td>μF</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Set the Cy (capacitance) value of the output filter. See the filter product label for the capacitance value. The value is the equivalent starconnected capacitance of the filter. When the filters are installed in parallel, enter the combined capacitance value of the paralleled filter. The value is the equivalent star-connected capacitance (Cy) of the filter multiplied by the number of installed paralleled filters.

#### P 3.5.3 Filter Inductance

Set the inductance of the output filter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — 1000.00)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5503</td><td><strong>Unit:</strong></td><td>mH</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

Set the inductance of the output filter. See the product label of the filter for the value of inductance. When filters are installed in parallel, enter the combined inductance value of the installed paralleled filters. The inductance value in the parameter is the inductance value of the filter divided by the number of paralleled filters.

#### P 3.5.4 Filter Series Resistance

Set the equivalent resistance for the inductance of the output filter as per filter nameplate.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 1000000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5499</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>
