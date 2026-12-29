# 5.34 Parameter Group 43- Unit Readouts

## 5.34.1 43-0* Component Status

### 43-00 Component Temp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [18]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the temperature of a system component. The elements of the array reference local PCB temperature sensor measurements. Parameter 16-31 System Temp uses all elements in this array to calculate the system temperature.

<span id="page-638"></span>

### 43-01 Auxiliary Temp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [18]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the temperature of an auxiliary component. The elements of the array reference the temperature measurements from the NTC temperature sensors connected to hardware components in the drive. Refer to the operating guide for specifications of temperature sensor placement.

### 43-02 Component SW ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [18]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[18]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the software version of the installed option.

## 5.34.2 43-1* Power Card Status

### 43-10 HS Temp. ph.U

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the heat sink temperature at the location of the phase U IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

### 43-11 HS Temp. ph.V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the heat sink temperature at the location of the phase V IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

### 43-12 HS Temp. ph.W

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the heat sink temperature at the location of the phase W IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

### 43-13 PC Fan A Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-639"></span>

Shows the measured speed of fan A on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan A is in the backchannel (the external fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

### 43-14 PC Fan B Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the measured speed of fan B on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan B is on the enclosure door (the internal fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

### 43-15 PC Fan C Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Changing during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the measured speed of fan C on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan C is inside the enclosure (the mixing fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

## 5.34.3 43-2* Fan Pow.Card Status

### 43-20 FPC Fan A Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan A.

### 43-21 FPC Fan B Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan B.

### 43-22 FPC Fan C Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-640"></span>

Shows the speed of the power card fan C.

### 43-23 FPC Fan D Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan D.

### 43-24 FPC Fan E Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan E.

### 43-25 FPC Fan F Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan F.

## 5.34.4 43-3* Warning Log

### 43-30 Warning Log: Warning Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the warning number and look up its meaning in the chapter _Troubleshooting_ .

### 43-31 Warning Log: Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View an extra description of the warning.

### 43-32 Warning Log: Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the time when the logged event occurred. Time is measured in seconds from drive start-up.

<span id="page-641"></span>

### 43-33 Warning Log: Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View at which date and time the logged event occurred.

### 43-34 Warning Log: Setpoint

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ProcessCtrlUnit</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View an extra description of the error.

### 43-35 Warning Log: Feedback

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ProcessCtrlUnit</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

### 43-36 Warning Log: Current Demand

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

### 43-37 Warning Log: Process Ctrl Unit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>l/min</td><td></td></tr>
<tr><td>[11]</td><td>RPM</td><td></td></tr>
<tr><td>[12]</td><td>Pulse/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
</table>
</div>

![](../_img/p0641-11.png){width=702px}

<span id="page-642"></span>

- **Option Name Description** [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW [120] GPM [121] gal/s [122] gal/min [123] gal/h [124] CFM [125] ft<sup>3</sup> /s [126] ft<sup>3</sup> /s [127] ft<sup>3</sup> /h [130] lb/s [131] lb/min [132] lb/h [140] ft/s [141] ft/min [145] ft [160] °F [170] psi [171] lb/in<sup>2</sup> [172] in WG [173] ft WG

![](../_img/p0642-02.png){width=702px}

<span id="page-643"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[174] in Hg</td><td></td><td></td></tr>
<tr><td>[180] HP</td><td></td><td></td></tr>
<tr><td><strong>43-38 Warning Log: Speed</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong> All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong> Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor speed value when the logged event occurred.

### 43-39 Warning Log: Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View for how long the warning was active.

### 43-40 Warning Log: Ext. Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the present reference value applied on impulse or analog basis when the logged event occurred.

### 43-41 Warning Log: Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor frequency when the logged event occurred.

### 43-42 Warning Log: Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor current measured when the logged event occurred.

### 43-43 Warning Log: Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor voltage when the logged event occurred.

<span id="page-644"></span>

### 43-44 Warning: DC Link Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the DC-link voltage when the logged event occurred.

### 43-45 Warning Log: Control Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the control word sent from the drive when the logged event occurred.

### 43-46 Warning Log: Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Date type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the status word sent from the drive when the logged event occurred.

### 43-47 Warning Log: Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Nm</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor torque when the logged event occurred.

## 5.34.5 43-6* Audit Log

### 43-60 Audit Log: Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No event</td><td><strong>Parameter type:</strong></td><td>Readout, Array [100]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the event type of the logged alarm.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]*</td><td>No event</td></tr>
<tr><td>[1]</td><td>Factory reset event</td></tr>
<tr><td>[2]</td><td>Password changed</td></tr>
<tr><td>[3]</td><td>Boot mode activated</td></tr>
<tr><td>[4]</td><td>Sec. conf. uploaded</td></tr>
<tr><td>[5]</td><td>Sec. conf. applied</td></tr>
<tr><td>[6]</td><td>Successful login</td></tr>
</table>
</div>

![](../_img/p0644-18.png){width=701px}

<span id="page-645"></span>

|**Index**||**Name**|||
|---|---|---|---|---|
|[7]||Failed login (max no. of retries)|||
|[8]||Audit log buffer overrun|||
|**43-61 Audit Log:**|**Account**||||
|**Default value:**|0||**Parameter type:**|Readout, Array [100]|
|**Setup:**|All setups||**Conversion index:**|0|
|**Data type:**|VisStr[21]||**Change during operation:**|False|

View the account of the logged event.

### 43-62 Audit Log: Channel

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Local control panel (LCP)</td><td><strong>Parameter type:</strong></td><td>Readout, Array [100]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View which channel requested the logged event.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]*</td><td>Local control panel (LCP)</td></tr>
<tr><td>[1]</td><td>Serial RS-485 connection</td></tr>
<tr><td>[2]</td><td>USB</td></tr>
<tr><td>[3]</td><td>Fieldbus</td></tr>
<tr><td>[15]</td><td>Internal</td></tr>
<tr><td>[16]</td><td>Not applicable</td></tr>
</table>
</div>

### 43-63 Audit Log: Operating Seconds

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [100]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the operating seconds when the logged event occurred.

The operating seconds are measured from start-up of the drive. The operating seconds are available if the drive does not have a clock option or a manually set clock.

### 43-64 Audit Log: Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [100]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows when the logged event occurred. Date and time are available if the drive has a clock option installed or the clock of the drive was set manually.

<span id="page-646"></span>
