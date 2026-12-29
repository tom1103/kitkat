# 7.3.1 Basic Parameters

This group contains a collection of the basic parameters needed to get the converter operational. Grid nominal values, converter nominal values, feedback sources for grid and filter voltages, overload mode, current/power positive direction and paralleling synchronization handling are configured in this group.

## P2.1.1 Grid Nominal Frequency No. 6536

Set the nominal grid voltage frequency for grid control in Hz.

## P2.1.2 Grid Nominal Voltage No. 6537

Set the nominal grid voltage for grid control in V. It is automatically updated if parameter **Unit Voltage Class (No. 2832)** is changed.

## P2.1.3 Grid Nominal Current No. 6538

Set the nominal grid current for grid control.

## P2.1.4 Grid Voltage Feedback Source

## No. 6539

Set the grid external voltage measurement configuration. Informs whether grid voltage measurement can be utilized in grid control. AFE can utilize the grid voltage feedback for the following operations:

- monitoring of the grid voltage and frequency

- to help AFE to better handle grid voltage dips without tripping

- to help AFE to better handle resonance damping (in some special scenarios)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Number</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>-</td></tr>
<tr><td>1</td><td>X52</td><td>Channel X52 on the voltage measurement option is used for feedback.</td></tr>
<tr><td>2</td><td>X53</td><td>Channel X53 on the voltage measurement option is used for feedback.</td></tr>
</table>
</div>

**NOTICE**

This function requires that a Voltage Measurement option board (OC7V0) is installed in the converter.

AFE can also utilize grid voltage feedback for the line filter (LCL) energization. AFE can charge the filter capacitors and synchronize to the voltage measured from the other side of the main circuit breaker. This way the inrush currents and voltage transients typically occurring after the breaker closes are effectively avoided. To enable the filter energization feature, Grid Voltage Feedback Source must be selected and MCB Closing Mode must be set to LCL Filter Energized ( **No. 6559** ).

<span id="page-96"></span>

![](../../_img/p0096-02.png){width=92px}

![](../../_img/p0096-03.png){width=472px}

Figure 49. AFE with filter voltage feedback and grid voltage feedback measured by Voltage Measurement option.

## P2.1.5 Filter Voltage Feedback Source

## No. 6541

Set the filter external voltage measurement configuration. Informs whether filter voltage measurement can be utilized in grid control.

|**Number**|**Name**|**Description**|
|---|---|---|
|0|Disabled|-|
|1|X52|Channel X52 on the voltage measurement option is used for feedback.|
|2|X53|Channel X53 on the voltage measurement option is used for feedback.|
|||**NOTICE**|
||This function requires that a voltage measurement option board (OC7V0) is installed in the converter.||

## P2.1.6 Unit Voltage Class No. 2832

Select the unit voltage class to optimize the performance of the converter. Each power unit is rated for a wide voltage range which the converter can operate in. This parameter is used to specify a narrower band within that range to determine optimized values for the nominal voltage and current of the unit. Set this parameter according to the AC mains voltage. The selected voltage class can be seen from readout parameter **Unit Nominal Voltage (No. 2830)** .

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Low-voltage range</td><td>Unit nominal voltage and current are set according to the lowest end of the unit’s voltage range.<br>• For example, for T5-units this range is 380–440 V AC.<br>• For example, for T7-units this range is 525–550 V AC.</td></tr>
<tr><td>2</td><td>Mid-voltage range</td><td>Unit nominal voltage and current are set according to the middle of the unit’s voltage range.<br>• For example, for T5-units this range is 440–480 V AC.<br>• For example, for T7-units this range is 550–600 V AC.</td></tr>
<tr><td>3</td><td>High-voltage range</td><td>Unit nominal voltage and current are set according to the highest end of the unit’s voltage range.<br>• For example, for T5-units this range is 480–500 V AC.<br>• For example, for T7-units this range is 600–690 V AC.</td></tr>
</table>
</div>

<span id="page-97"></span>

![](../../_img/p0097-01.png){width=92px}

## Application Guide

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>4</td><td>Wide-voltage range</td><td>Unit nominal voltage and current are set according to the unit’s whole voltage range.<br>• For example, for T5-units this range is 380–500 V AC.<br>• For example, for T7-units this range is 525–690 V AC.</td></tr>
</table>
</div>

## P2.1.7 Overload Mode No. 2833

Select the overload mode. Overloading mode selects an overtemperature protection profile for the converter, effecting current limits, and protection activation times. With a higher overloading mode, the converter operates in a greater degree of overloading before protections take effect. Specific limits and activation delays depend on the conditions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Automatic</td><td>The converter automatically determines whether to use the Low or High Overload Mode.</td></tr>
<tr><td>1</td><td>Low overload (LO)</td><td>The converter uses the lower overloading profile. Overtemperature protection is activated with a lesser degree of overload.</td></tr>
<tr><td>2</td><td>High overload (HO1)</td><td>The converter uses a higher overloading profile. Overtemperature protection is activated with a higher degree of overload.</td></tr>
<tr><td>3</td><td>High overload increased duty (HO2)</td><td>The converter uses the highest overloading profile. Overtemperature protection is activated with the highest degree of overload.</td></tr>
</table>
</div>

## P2.1.8 Current/Power Positive Direction No. 2947 Select the sign convention to be used for current and power.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>From DC link to Grid</td><td>Current and power are positive when flowing from DC link side to grid side.</td></tr>
<tr><td>1</td><td>From Grid to DC Link</td><td>Current and power are positive when flowing from grid side to DC link side.</td></tr>
</table>
</div>

**P2.1.9 Paralleling Sync. Mode No. 9654** Enable synchronization controller for parallel-connected converters without galvanic isolation to reduce circulating common mode current.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>No.</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>1</td><td>Enabled</td><td></td></tr>
</table>
</div>
