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

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [18]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the temperature of a system component. The elements of the array reference local PCB temperature sensor measurements. Parameter 16-31 System Temp uses all elements in this array to calculate the system temperature.

#### 43-01 Auxiliary Temp.

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [18]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the temperature of an auxiliary component. The elements of the array reference the temperature measurements from the NTC temperature sensors connected to hardware components in the drive. Refer to the operating guide for specifications of temperature sensor placement.

#### 43-02 Component SW ID

|**Default value:**|0|**Parameter type:**|Readout, Array [18]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[18]|**Change during operation:**|True|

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

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the heat sink temperature at the location of the phase U IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

#### 43-11 HS Temp. ph.V

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the heat sink temperature at the location of the phase V IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

#### 43-12 HS Temp. ph.W

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the heat sink temperature at the location of the phase W IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

#### 43-13 PC Fan A Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the measured speed of fan A on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan A is in the backchannel (the external fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

#### 43-14 PC Fan B Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0729-21.png){width=720px}

<span id="page-730"></span>

Shows the measured speed of fan B on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan B is on the enclosure door (the internal fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

#### 43-15 PC Fan C Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Changing during operation:**|True|

Shows the measured speed of fan C on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan C is inside the enclosure (the mixing fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

## 6.38.4 43-2* Fan Pow.Card Status

**NOTICE**

This parameter group is only available in FC 302.

#### 43-20 FPC Fan A Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan A.

#### 43-21 FPC Fan B Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan B.

#### 43-22 FPC Fan C Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan C.

#### 43-23 FPC Fan D Speed

|**Default value:**<br>0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|

<span id="page-731"></span>

|**Setup:**|All setups|**Conversion index:**|67|
|---|---|---|---|
|**Data type:**<br>hows the speed of<br>3-24 FPC Fan E S|Uint16<br>the power card fan D.<br>peed|**Change during operation:**|True|
|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan D.

#### 43-24 FPC Fan E Speed

Shows the speed of the power card fan E.

#### 43-25 FPC Fan F Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan F.

## 6.38.5 43-3* Warning Log

#### 43-30 Warning Log: Warning Number

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the warning number and look up its meaning in the chapter _Troubleshooting_ .

#### 43-31 Warning Log: Value

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|False|

View an extra description of the warning.

#### 43-32 Warning Log: Time

|**Default value:**|0 s|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the time when the logged event occurred. Time is measured in seconds from drive start-up.

#### 43-33 Warning Log: Date and Time

|**Default value:**<br>Size related|**Parameter type:**<br>Readout, Array [30]|
|---|---|

<span id="page-732"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**<br>iew at which date<br>3-38 Warning Lo|TimeOfDay<br>and time the logged event occurred.<br>g: Speed|**Change during operation:**|False|
|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [30]|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|False|

View at which date and time the logged event occurred.

#### 43-38 Warning Log: Speed

View the actual motor speed value when the logged event occurred.

#### 43-39 Warning Log: Duration

|**Default value:**|0 s|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

View for how long the warning was active.

#### 43-40 Warning Log: Ext. Reference

|**Default value:**|0%|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the present reference value applied on impulse or analog basis when the logged event occurred.

#### 43-41 Warning Log: Frequency

|**Default value:**|0 Hz|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the actual motor frequency when the logged event occurred.

#### 43-42 Warning Log: Current

|**Default value:**|0 A|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

View the motor current measured when the logged event occurred.

#### 43-43 Warning Log: Voltage

|**Default value:**|0 V|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|

![](../_img/p0732-19.png){width=701px}

<span id="page-733"></span>

|**Data type:**<br>Uint16|**Change during operation:**|False|
|---|---|---|

View the motor voltage when the logged event occurred.

#### 43-44 Warning: DC Link Voltage

|**Default value:**|0 V|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the DC-link voltage when the logged event occurred.

#### 43-45 Warning Log: Control Word

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

View the control word sent from the drive when the logged event occurred.

#### 43-46 Warning Log: Status Word

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Date type:**|V2|**Change during operation:**|False|

View the status word sent from the drive when the logged event occurred.

#### 43-47 Warning Log: Torque

|**Default value:**|0 Nm|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual motor torque when the logged event occurred.

#### 43-48 Warning Log: CBM Value

|**Default value:**|0%|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual CBM value for this warning.

#### 43-49 Warning Log: CBM Threshold

|**Default value:**|0%|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

![](../_img/p0733-20.png){width=720px}

<span id="page-734"></span>

View the CBM threshold for this warning.
