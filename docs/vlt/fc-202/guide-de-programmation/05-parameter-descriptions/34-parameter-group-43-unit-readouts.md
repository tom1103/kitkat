# 5.34 Parameter Group 43- Unit Readouts

## 5.34.1 43-0* Component Status

### 43-00 Component Temp.

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [18]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the temperature of a system component. The elements of the array reference local PCB temperature sensor measurements. Parameter 16-31 System Temp uses all elements in this array to calculate the system temperature.

<span id="page-638"></span>

### 43-01 Auxiliary Temp.

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [18]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the temperature of an auxiliary component. The elements of the array reference the temperature measurements from the NTC temperature sensors connected to hardware components in the drive. Refer to the operating guide for specifications of temperature sensor placement.

### 43-02 Component SW ID

|**Default value:**|0|**Parameter type:**|Readout, Array [18]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[18]|**Change during operation:**|True|

Shows the software version of the installed option.

## 5.34.2 43-1* Power Card Status

### 43-10 HS Temp. ph.U

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the heat sink temperature at the location of the phase U IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

### 43-11 HS Temp. ph.V

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the heat sink temperature at the location of the phase V IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

### 43-12 HS Temp. ph.W

|**Default value:**|0 °C|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|100|
|**Data type:**|Int8|**Change during operation:**|True|

Shows the heat sink temperature at the location of the phase W IGBT power module. This measurement is not available in all enclosure sizes. Parameter 16-34 Heatsink Temp. uses the value in this parameter.

### 43-13 PC Fan A Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-639"></span>

Shows the measured speed of fan A on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan A is in the backchannel (the external fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

### 43-14 PC Fan B Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the measured speed of fan B on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan B is on the enclosure door (the internal fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

### 43-15 PC Fan C Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Changing during operation:**|True|

Shows the measured speed of fan C on the power card. Each power card has up to 3 fan connections. Place the fan in the drive according to the operating guide. A typical placement for fan C is inside the enclosure (the mixing fan). The value of this parameter is:

- The actual fan speed when there is a DC fan in the drive.

- Relative speed when there is an AC fan in the drive.

## 5.34.3 43-2* Fan Pow.Card Status

### 43-20 FPC Fan A Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan A.

### 43-21 FPC Fan B Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan B.

### 43-22 FPC Fan C Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-640"></span>

Shows the speed of the power card fan C.

### 43-23 FPC Fan D Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan D.

### 43-24 FPC Fan E Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan E.

### 43-25 FPC Fan F Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the speed of the power card fan F.

## 5.34.4 43-3* Warning Log

### 43-30 Warning Log: Warning Number

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the warning number and look up its meaning in the chapter _Troubleshooting_ .

### 43-31 Warning Log: Value

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|False|
|iew an extra descri<br>**3-32 Warning Lo**<br>**Default value:**|ption of the warning.<br>**g: Time**<br>0 s|**Parameter type:**|Readout, Array [30]|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View an extra description of the warning.

### 43-32 Warning Log: Time

View the time when the logged event occurred. Time is measured in seconds from drive start-up.

<span id="page-641"></span>

### 43-33 Warning Log: Date and Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

View at which date and time the logged event occurred.

### 43-34 Warning Log: Setpoint

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View an extra description of the error.

### 43-35 Warning Log: Feedback

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|
|**3-36 Warning Lo**<br>**Default value:**|**g: Current Demand**<br>0%|**Parameter type:**|Readout, Array [30]|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**<br>**3-37 Warning Lo**|Uint8<br>**g: Process Ctrl Unit**|**Change during operation:**|False|
|**Default value:**|[0] None|**Parameter type:**|Readout, Array [30]|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|None|||
|[1]|%|||
|[5]|PPM|||
|[10]|l/min|||
|[11]|RPM|||
|[12]|Pulse/s|||
|[20]|l/s|||
|[21]|l/min|||
|[22]|l/h|||
|[23]|m<sup>3</sup>/s|||
|[24]|m<sup>3</sup>/min|||

### 43-36 Warning Log: Current Demand

### 43-37 Warning Log: Process Ctrl Unit

![](../_img/p0641-11.png){width=702px}

<span id="page-642"></span>

- **Option Name Description** [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW [120] GPM [121] gal/s [122] gal/min [123] gal/h [124] CFM [125] ft<sup>3</sup> /s [126] ft<sup>3</sup> /s [127] ft<sup>3</sup> /h [130] lb/s [131] lb/min [132] lb/h [140] ft/s [141] ft/min [145] ft [160] °F [170] psi [171] lb/in<sup>2</sup> [172] in WG [173] ft WG

![](../_img/p0642-02.png){width=702px}

<span id="page-643"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[174]|in Hg|||
|[180]|HP|||
|**43-38 Warning L**|**og: Speed**|||
|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [30]|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual motor speed value when the logged event occurred.

### 43-39 Warning Log: Duration

|**Default value:**|0 s|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

View for how long the warning was active.

### 43-40 Warning Log: Ext. Reference

|**Default value:**|0%|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the present reference value applied on impulse or analog basis when the logged event occurred.

### 43-41 Warning Log: Frequency

|**Default value:**|0 Hz|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the actual motor frequency when the logged event occurred.

### 43-42 Warning Log: Current

|**Default value:**|0 A|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|False|

View the motor current measured when the logged event occurred.

### 43-43 Warning Log: Voltage

|**Default value:**|0 V|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|False|

View the motor voltage when the logged event occurred.

<span id="page-644"></span>

### 43-44 Warning: DC Link Voltage

|**Default value:**|0 V|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the DC-link voltage when the logged event occurred.

### 43-45 Warning Log: Control Word

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

View the control word sent from the drive when the logged event occurred.

### 43-46 Warning Log: Status Word

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Date type:**|V2|**Change during operation:**|False|

View the status word sent from the drive when the logged event occurred.

### 43-47 Warning Log: Torque

|**Default value:**|0 Nm|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual motor torque when the logged event occurred.

## 5.34.5 43-6* Audit Log

### 43-60 Audit Log: Event

|**Default value:**|[0] No event|**Parameter type:**|Readout, Array [100]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

View the event type of the logged alarm.

|**Index**|**Name**|
|---|---|
|[0]*|No event|
|[1]|Factory reset event|
|[2]|Password changed|
|[3]|Boot mode activated|
|[4]|Sec. conf. uploaded|
|[5]|Sec. conf. applied|
|[6]|Successful login|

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

|**Default value:**|[0] Local control panel (LCP)|**Parameter type:**|Readout, Array [100]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

View which channel requested the logged event.

|**Index**|**Name**|
|---|---|
|[0]*|Local control panel (LCP)|
|[1]|Serial RS-485 connection|
|[2]|USB|
|[3]|Fieldbus|
|[15]|Internal|
|[16]|Not applicable|

### 43-63 Audit Log: Operating Seconds

|**Default value:**|0 s|**Parameter type:**|Readout, Array [100]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the operating seconds when the logged event occurred.

The operating seconds are measured from start-up of the drive. The operating seconds are available if the drive does not have a clock option or a manually set clock.

### 43-64 Audit Log: Date and Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [100]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

This parameter shows when the logged event occurred. Date and time are available if the drive has a clock option installed or the clock of the drive was set manually.

<span id="page-646"></span>
