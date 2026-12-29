# 6.38 Parameter Group 43- Unit Readouts

## 6.38.1 Purpose of the Parameter Group

The parameters in this group provide readouts for monitoring the operation of drives in enclosure sizes D–F.

## 6.38.2 43-0* Component Status

NOTE: This parameter group is only available in FC 302:

This parameter group contains read-only information on hardware components in the power section. All parameters in this group are arrays:

- [0]: Power card 1 (the master power card in a parallel drive, or the only power card in a drive with a single inverter section).

- [1]: Power card 2 (inverter connection in a parallel drive).

<span id="page-728"></span>

- [2]: Power card 3 (inverter connection in a parallel drive).

- [3]: Power card 4 (inverter connection in a parallel drive).

- [4]: Power card 5 (rectifier connection in a parallel drive).

- [5]: Power card 6 (rectifier connection in a parallel drive).

- [6]: Power card 7 (rectifier connection in a parallel drive).

- [7]: Power card 8 (rectifier connection in a parallel drive).

- [8]: Inrush card (optional).

- [9]: Fan power card 1 (optional).

- [10]: Fan power card 2 (optional).

#### 43-00 Component Temp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [18]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the temperature of a system component. The elements of the array reference local PCB temperature sensor measurements. Parameter 16-31 System Temp uses all elements in this array to calculate the system temperature.

#### 43-01 Auxiliary Temp.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [18]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the temperature of an auxiliary component. The elements of the array reference the temperature measurements from the NTC temperature sensors connected to hardware components in the drive. Refer to the operating guide for specifications of temperature sensor placement.

#### 43-02 Component SW ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [18]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[18]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the software version of the installed option.

## 6.38.3 43-1* Power Card Status

NOTE: This parameter group is only available in FC 302.

This parameter group contains read-only information on hardware components in the power section. All parameters in this group are arrays:

- [0]: Power card 1 (the master power card in a parallel drive, or the only power card in a drive with a single inverter section).

- [1]: Power card 2 (inverter connection in a parallel drive).

- [2]: Power card 3 (inverter connection in a parallel drive).

- [3]: Power card 4 (inverter connection in a parallel drive).

<span id="page-729"></span>

- [4]: Power card 5 (rectifier connection in a parallel drive).

- [5]: Power card 6 (rectifier connection in a parallel drive).

- [6]: Power card 7 (rectifier connection in a parallel drive).

- [7]: Power card 8 (rectifier connection in a parallel drive).

#### 43-10 HS Temp. ph.U

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the heat sink temperature at the location of the phase U IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

#### 43-11 HS Temp. ph.V

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the heat sink temperature at the location of the phase V IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

#### 43-12 HS Temp. ph.W

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 °C</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>100</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the heat sink temperature at the location of the phase W IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

#### 43-13 PC Fan A Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the measured speed of fan A on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan A is in the backchannel (the external fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

#### 43-14 PC Fan B Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0729-21.png){width=720px}

<span id="page-730"></span>

Shows the measured speed of fan B on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan B is on the enclosure door (the internal fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

#### 43-15 PC Fan C Speed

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

## 6.38.4 43-2* Fan Pow.Card Status

**NOTICE**

This parameter group is only available in FC 302.

#### 43-20 FPC Fan A Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan A.

#### 43-21 FPC Fan B Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan B.

#### 43-22 FPC Fan C Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan C.

#### 43-23 FPC Fan D Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
</table>
</div>

<span id="page-731"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan D.

#### 43-24 FPC Fan E Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan E.

#### 43-25 FPC Fan F Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed of the power card fan F.

## 6.38.5 43-3* Warning Log

#### 43-30 Warning Log: Warning Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the warning number and look up its meaning in the chapter _Troubleshooting_ .

#### 43-31 Warning Log: Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View an extra description of the warning.

#### 43-32 Warning Log: Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the time when the logged event occurred. Time is measured in seconds from drive start-up.

#### 43-33 Warning Log: Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
</table>
</div>

<span id="page-732"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View at which date and time the logged event occurred.

#### 43-38 Warning Log: Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor speed value when the logged event occurred.

#### 43-39 Warning Log: Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View for how long the warning was active.

#### 43-40 Warning Log: Ext. Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the present reference value applied on impulse or analog basis when the logged event occurred.

#### 43-41 Warning Log: Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor frequency when the logged event occurred.

#### 43-42 Warning Log: Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor current measured when the logged event occurred.

#### 43-43 Warning Log: Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
</table>
</div>

![](../_img/p0732-19.png){width=701px}

<span id="page-733"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the motor voltage when the logged event occurred.

#### 43-44 Warning: DC Link Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the DC-link voltage when the logged event occurred.

#### 43-45 Warning Log: Control Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the control word sent from the drive when the logged event occurred.

#### 43-46 Warning Log: Status Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Date type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the status word sent from the drive when the logged event occurred.

#### 43-47 Warning Log: Torque

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Nm</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor torque when the logged event occurred.

#### 43-48 Warning Log: CBM Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual CBM value for this warning.

#### 43-49 Warning Log: CBM Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0733-20.png){width=720px}

<span id="page-734"></span>

View the CBM threshold for this warning.
