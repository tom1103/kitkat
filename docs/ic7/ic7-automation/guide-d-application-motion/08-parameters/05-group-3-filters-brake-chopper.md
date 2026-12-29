# 8.5 Group 3 Filters & Brake Chopper

## 8.5.1 Filters Overview

This parameter group contains parameters for configuring, monitoring, and controlling the input filters and output filters.

## 8.5.2 Group 3.1 Filters & Brake Chopper Status

#### P 3.1.1 Brake Power

Shows the power dissipated in the brake resistor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0.00 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2933</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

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

## 8.5.3 Group 3.2 Brake Chopper

#### P 3.2.1 Brake Chopper

Select the brake chopper operation mode. If enabled, the OVC controller is no longer active.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2935</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-146"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>1</td><td>Enabled in Run and Coast</td><td>Enables the brake chopper both while running and at coast.</td></tr>
<tr><td>2</td><td>Enabled in run only</td><td>Enables the brake chopper while running.</td></tr>
</table>
</div>

#### P 3.2.2 Brake Chopper Voltage Reduce

Lower the activation level of the brake chopper. If set to 0, the value will be the highest one possible for the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 50)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2938</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.5.4 Group 3.3 Brake Resistor

#### P 3.3.1 Brake Resistor Test

Enables the brake resistor test. The drive conducts a test of brake resistor presence while the drive is coasted. Starting of the drive is prohibited until the test is completed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>430</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td></td></tr>
<tr><td>1</td><td>Enable brake chopper test run</td><td>Executes a test of the brake chopper and brake resistor to check if they are operational.</td></tr>
</table>
</div>

#### P 3.3.2 Brake Resistor Resistance

Set the resistance value of the brake resistor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2936</td><td><strong>Unit:</strong></td><td>Ω</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

#### P 3.3.3 Brake Resistor Power Limit

Set the power limit for resistor braking.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2937</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The parameter must be configured to set the expected average power dissipated in the brake resistor over a period of 120 s. To calculate the brake resistor power limit, use the following formula.

<span id="page-147"></span>

_U_<sup>2</sup> br<sup>×</sup><sup>_t_</sup> br<sup>(</sup><sup>_s_)</sup> _P_ br, avg( _W_ )= _R_ br( _Ω_ )× _T_ br( _s_ )

The following elements are used in the formula:

- Pbr, avg is the average power dissipated in the brake resistor.

- Rbr is the resistance of the brake resistor.

- tbr is the active breaking time within 120 s. (Tbr).

- Ubr is the DC link when the brake chopper is active. The correct value depends on the selection of parameter 2.2.1 Unit Voltage Class using the following table.

**Table 87: Power rating and voltage class setting**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Voltage range</strong></th><th><strong>Unit voltage class 380–500 V AC (3N05)</strong></th></tr>
<tr><td>Low voltage range</td><td>705</td></tr>
<tr><td>Medium voltage range</td><td>770</td></tr>
<tr><td>High voltage range (low brake level)</td><td>780</td></tr>
<tr><td>High voltage range (high brake level)</td><td>800</td></tr>
</table>
</div>

## 8.5.5 Group 3.4 Advanced Harmonic Filter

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

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

#### P 3.4.3 Thermal Switch Response

Select which function is activated if the thermal input indicates too high a temperature.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault, ramp to coast)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
</table>
</div>

<span id="page-148"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>3413</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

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

## 8.5.6 Group 3.5 Output Filter

#### P 3.5.1 Output Filter Type

Select the output filter type.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5501</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

<span id="page-149"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No output filter connected.</td></tr>
<tr><td>1</td><td>Sine-wave Filter</td><td>When using a sine-wave filter, the maximum output current of the drive might be reduced to protect the filter and drive. Check and correct the values for filter capacitance and inductance.</td></tr>
</table>
</div>

Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Basic I/O is called Basic I/O T13 in the selection list. For more information on selecting inputs and outputs, see <u>8.2.5 I/O Addressing.</u>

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
