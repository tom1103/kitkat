# 6.2.5 0-3* LCP Custom Readout

It is possible to customize the display elements for various purposes:

- Custom readout. Value proportional to speed (linear, squared, or cubed depending on the unit selected in parameter 0-30 Custom Readout Unit).

- Display text. Text string stored in a parameter.

<span id="page-61"></span>

## Custom readout

The calculated value to be shown is based on the settings in:

- Parameter 0-30 Custom Readout Unit.

- Parameter 0-31 Custom Readout Min Value (linear only).

- Parameter 0-32 Custom Readout Max Value.

- Parameter 4-13 Motor Speed High Limit [RPM].

- Parameter 4-14 Motor Speed High Limit [Hz].

- Actual speed.

![](../../_img/p0061-09.png){width=682px}

**Figure 30: Custom Readout**

The relation depends on the type of unit selected in parameter 0-30 Custom Readout Unit.

**Table 10: Speed Relations for Different Unit Types**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Unit type</strong></th><th><strong>Speed relation</strong></th></tr>
<tr><td>Dimensionless</td><td rowspan="7">Linear</td></tr>
<tr><td>Speed</td></tr>
<tr><td>Flow, volume</td></tr>
<tr><td>Flow, mass</td></tr>
<tr><td>Velocity</td></tr>
<tr><td>Length</td></tr>
<tr><td>Temperature</td></tr>
<tr><td>Pressure</td><td>Quadratic</td></tr>
<tr><td>Power</td><td>Cubic</td></tr>
</table>
</div>

## 0-30 Unit for User-defined Readout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-62"></span>

It is possible to program a value to be shown in the display of the LCP. The value has a linear, squared, or cubed relation to speed. This relation depends on the unit type selected. The actual calculated value can be read in parameter 16-09 Custom Readout, and/or shown in the display by selecting [16-09] Custom Readout in parameter 0-20 Display Line 1.1 Small to parameter 0-24 Display Line 3 Large.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>1/min</td><td></td></tr>
<tr><td>[11]</td><td>rpm</td><td></td></tr>
<tr><td>[12]</td><td>Pulse/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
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
</table>
</div>

<span id="page-63"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[176]</td><td>kpsi</td><td></td></tr>
<tr><td>[177]</td><td>MPa</td><td></td></tr>
<tr><td>[178]</td><td>kBar</td><td></td></tr>
<tr><td>[180]</td><td>hp</td><td></td></tr>
</table>
</div>

## 0-31 Min Value of User-defined Readout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 CustomReadoutUnit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.99 CustomReadoutUnit - par. 0-32</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter sets the minimum value of the custom-defined readout (occurs at 0 speed). It is only possible to set different from 0 when selecting a linear unit in parameter 0-30 Unit for User-defined Readout. For quadratic and cubic units, the minimum value is 0.

## 0-32 Custom Readout Max Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 CustomReadoutUnit</td><td><strong>Parameter type:</strong></td><td>Range, par. 0-31 -999999.99 CustomReadoutUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter sets the maximum value to be shown when the speed of the motor has reached the set value for parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz] (depends on setting in parameter 0-02 Motor Speed Unit).

## 0-33 Source of User-defined Readout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[240] Default source</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../../_img/p0063-10.png){width=720px}

<span id="page-64"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the source of the user-defined readout.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[105]</td><td>Torque related to rated</td><td></td></tr>
<tr><td>[143]</td><td>PID Clamped Output 4–20mA</td><td></td></tr>
<tr><td>[240]*</td><td>Default Source</td><td></td></tr>
</table>
</div>

## 0-34 System Use Notification Text

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 250</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[240]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text notifying users about the need for authorization to operate the device and informing about the liability of actions taken.

## Parameter 0-37 Display Text 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text which can be viewed in the graphical display by selecting [37] Display Text 1 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-38 Display Text 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 25</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text which can be viewed in the graphical display by selecting [38] Display Text 2 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-39 Display Text 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0–25</td></tr>
</table>
</div>

<span id="page-65"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[25]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a text which can be viewed in the graphical display by selecting [39] Display Text 3 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large
