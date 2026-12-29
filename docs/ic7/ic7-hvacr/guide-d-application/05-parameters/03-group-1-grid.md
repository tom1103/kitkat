# Group 1 Grid

## Grid Overview

This parameter group contains parameters for configuring and monitoring the energy source of the drive system. Typically, the energy source is the grid. The menu also allows configuring grid protection settings and viewing the condition of the grid.

## Group 1.1 Grid Status

#### P 1.1.1 Grid Frequency

Shows the actual grid frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9041</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.2 Line-To-Line Voltage (RMS)

Shows the average line-to-line voltage (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9040</td><td><strong>Unit:</strong></td><td>V</td></tr>
</table>
</div>

![](../_img/p0097-19.png){width=720px}

<span id="page-98"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.3 L1-L2 Line Voltage (RMS)

Shows the L1-L2 line voltage (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9048</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.4 L2-L3 Line Voltage (RMS)

Shows the L2-L3 line voltage (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9049</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.5 L3-L1 Line Voltage (RMS)

Shows the L3-L1 line voltage (RMS).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9050</td><td><strong>Unit:</strong></td><td>V</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.6 Grid Voltage Imbalance

Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9047</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.7 Total Harmonic Distortion Voltage (THDv)

Shows the total harmonic distortion of the grid voltage (THDv) in %.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9046</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.8 Grid Current

Shows the current at the point of common coupling.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9060</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

<span id="page-99"></span>

#### P 1.1.9 Grid Current %

Shows the current at the point of common coupling in % of grid nominal current. The grid nominal current is defined in Grid Settings.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9061</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.10 Grid Active Current %

Shows the active current in % of grid nominal current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9062</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.11 Grid Reactive Current %

Shows the reactive current in % of grid nominal current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-300 — 300)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9063</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.12 Grid Active Power

Shows the active power at the point of grid connection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9064</td><td><strong>Unit:</strong></td><td>kW</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.13 Grid Active Power %

Shows the grid active power in % of grid nominal power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9065</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.14 Grid Reactive Power

Shows the grid reactive power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9051</td><td><strong>Unit:</strong></td><td>kVA</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.15 Grid Reactive Power %

Shows the grid reactive power in % of grid nominal power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1000 — 1000)</td></tr>
</table>
</div>

<span id="page-100"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>9052</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

P 1.1.16 Grid Power Factor

Shows the grid power factor.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-1 — 1)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9053</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.25 Phase 1 grid current (RMS)

Shows the grid current (RMS) of phase 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9066</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.26 Phase 2 grid current (RMS)

Shows the grid current (RMS) of phase 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9067</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.27 Phase 3 grid current (RMS)

Shows the grid current (RMS) of phase 3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9068</td><td><strong>Unit:</strong></td><td>A</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.28 Total Harmonic Current (THC)

Shows the total harmonic current (THC) of the grid current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9069</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 1.1.29 Total Harmonic Distortion Current (THDi)

Shows the total harmonic distortion of the grid currents relative to the fundamental current. At partial load a higher percentage of distortion is expected.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 100)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9090</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

![](../_img/p0100-19.png){width=701px}

<span id="page-101"></span>

## Group 1.2 Grid Settings

### P 1.2.1 Grid Type

Select the grid type of the supply system. If set to "As grid type", the selection affects the setting of "1.2.2 RFI filter" and "2.2.1.7 HF DC-link Filter Mode".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (TN)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2942</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>TN</td><td>Drive connected to a TN grid.</td></tr>
<tr><td>1</td><td>TT</td><td>Drive connected to a TT grid.</td></tr>
<tr><td>2</td><td>IT</td><td>Drive connected to a IT grid.</td></tr>
<tr><td>3</td><td>HRG</td><td>Drive connected to a High Resistance Grid (HRG).</td></tr>
<tr><td>4</td><td>Grounded Delta</td><td>Drive is connected to a grounded delta grid.</td></tr>
</table>
</div>

### P 1.2.2 RFI Filter Mode

Select the Radio Frequency Interference (RFI) filter mode.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2943</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Filter inactive</td><td>The filter is inactive.</td></tr>
<tr><td>1</td><td>Filter active</td><td>The filter is active.</td></tr>
<tr><td>2</td><td>Filter matches grid type selection</td><td>The filter is set according to the selected grid type.</td></tr>
</table>
</div>

## Group 1.3 Grid Protection

### P 1.3.1 Invalid Frequency Response

Select the response after detecting an invalid grid frequency.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2337</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-102"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and stops.</td></tr>
<tr><td>2</td><td>Automatically derate</td><td>The drive continues operation with derated performance.</td></tr>
</table>
</div>

### P 1.3.2 Missing Grid Phase Response

Select the response after detecting a missing grid phase.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>2 (Automatically derate)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2338</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Fault</td><td>The drive issues a fault and stops.</td></tr>
<tr><td>2</td><td>Automatically derate</td><td>The drive continues operation with derated performance.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
</table>
</div>

### P 1.3.3 Undervoltage Protection

Enables the undervoltage protection. The drive trips when the grid voltage is 20% below the selected voltage class level. The voltage class is defined with parameter "2.2.1.1 Unit Voltage Class".

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2344</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

### P 1.3.9 Grid Voltage Imbalance Response

Select the mode of grid imbalance protection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Fault or Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>9056</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Off</td><td>Disables the protection.</td></tr>
<tr><td>1</td><td>Fault or Warning</td><td>Issues a warning or fault if a grid voltage imbalance is detected.</td></tr>
<tr><td>2</td><td>Automatically derate</td><td>The drive continues operation with derated performance.</td></tr>
</table>
</div>

![](../_img/p0102-17.png){width=701px}

<span id="page-103"></span>

### P 1.3.10 Grid Spike Response

Select the response to grid voltage spike monitoring. If large spikes occur, the response protects the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3 (Warning)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2342</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
</table>
</div>
