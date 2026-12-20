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

|**Unit type**|**Speed relation**|
|---|---|
|Dimensionless||
|Speed||
|Flow, volume||
|Flow, mass|Linear|
|Velocity||
|Length||
|Temperature||
|Pressure|Quadratic|
|Power|Cubic|

## 0-30 Unit for User-defined Readout

|**Default value:**|[0] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-62"></span>

It is possible to program a value to be shown in the display of the LCP. The value has a linear, squared, or cubed relation to speed. This relation depends on the unit type selected. The actual calculated value can be read in parameter 16-09 Custom Readout, and/or shown in the display by selecting [16-09] Custom Readout in parameter 0-20 Display Line 1.1 Small to parameter 0-24 Display Line 3 Large.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|%||
|[5]|PPM||
|[10]|1/min||
|[11]|rpm||
|[12]|Pulse/s||
|[20]|l/s||
|[21]|l/min||
|[22]|l/h||
|[23]|m<sup>3</sup>/s||
|[24]|m<sup>3</sup>/min||
|[25]|m<sup>3</sup>/h||
|[30]|kg/s||
|[31]|kg/min||
|[32]|kg/h||
|[33]|t/min||
|[34]|t/h||
|[40]|m/s||
|[41]|m/min||
|[45]|m||
|[60]|°C||
|[70]|mbar||
|[71]|bar||
|[72]|Pa||
|[73]|kPa||
|[74]|m WG||
|[80]|kW||
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||

<span id="page-63"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|ft/s||
|[141]|ft/min||
|[145]|ft||
|[160]|°F||
|[170]|psi||
|[171]|lb/in<sup>2</sup>||
|[172]|in WG||
|[173]|ft WG||
|[176]|kpsi||
|[177]|MPa||
|[178]|kBar||
|[180]|hp||

## 0-31 Min Value of User-defined Readout

|**Default value:**|0 CustomReadoutUnit|**Parameter type:**|Range, -999999.99|
|---|---|---|---|
||||CustomReadoutUnit - par. 0-32|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter sets the minimum value of the custom-defined readout (occurs at 0 speed). It is only possible to set different from 0 when selecting a linear unit in parameter 0-30 Unit for User-defined Readout. For quadratic and cubic units, the minimum value is 0.

## 0-32 Custom Readout Max Value

|**Default value:**|100 CustomReadoutUnit|**Parameter type:**|Range, par. 0-31 -999999.99|
|---|---|---|---|
||||CustomReadoutUnit|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter sets the maximum value to be shown when the speed of the motor has reached the set value for parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz] (depends on setting in parameter 0-02 Motor Speed Unit).

## 0-33 Source of User-defined Readout

|**Default value:**|[240] Default source|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../../_img/p0063-10.png){width=720px}

<span id="page-64"></span>

|**Data type:**<br>Uint8|**Change during operation:**<br>True|
|---|---|

Enter the source of the user-defined readout.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[105]|Torque related to rated|||
|[143]|PID Clamped Output 4–20mA|||
|[240]*<br>-34 System Use|Default Source<br>Notification Text|||
|**Default value:**|Size related|**Parameter type:**|Range, 0 - 250|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[240]|**Change during operation:**|True|

## 0-34 System Use Notification Text

Enter a text notifying users about the need for authorization to operate the device and informing about the liability of actions taken.

## Parameter 0-37 Display Text 1

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 25|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Enter a text which can be viewed in the graphical display by selecting [37] Display Text 1 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-38 Display Text 2

|**Default value:**|Size related|**Parameter type:**|Range, 0–25|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Enter a text which can be viewed in the graphical display by selecting [38] Display Text 2 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-39 Display Text 3

|**Default value:**<br>0|**Parameter type:**<br>Range, 0–25|
|---|---|

<span id="page-65"></span>

|**Setup:**|1 setup|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Enter a text which can be viewed in the graphical display by selecting [39] Display Text 3 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large
