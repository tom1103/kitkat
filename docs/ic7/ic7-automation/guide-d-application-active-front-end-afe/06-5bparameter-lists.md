# 6 5BParameter Lists

<span id="page-54"></span>

![](_img/p0054-02.png){width=92px}

## 6 Parameter Lists

## 6.1 How to Read Parameter Lists

The following chapters contain tables presenting the basic attributes of each parameter available in the application software. Each chapter represents a single subgroup within the menu structure.

The tables have the following format:

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|1.2.3.4.5|Parameter Name|1234|-10.0<sup>[1]</sup>|10.0<sup>[1]</sup>|0.0|Hz|0.01|Config|REAL|
|6.7.8|ArrayParameter Name|5678|0|5|[1,2]||1|Config|UINT|

[1]: Value depends on the power unit specification.

- Index: shows the location of the parameter within the menu structure.

- Name: shows the parameter name.

- Num: shows the parameter number.

- Min: shows the minimum value that the parameter can have. For arrays, the single given value applies to all array elements.

- Max: shows the maximum value that the parameter can have. For arrays, the single given value applies to all array elements.

- Default: shows the value that the parameter has with factory default settings. For arrays, each element value is shown comma-separated within square brackets.

- Unit: shows the unit symbol of the parameter. Nothing is shown if the parameter is unitless.

- Reso: shows the resolution or display/edit precision of the parameter.

- Handling Type: shows whether the converter handles the parameter as a constantly changing process value or an infrequently changed config(uration) value. Use this field as a guide for evaluating how often to write to parameters when creating custom fieldbus configurations.

- Data type: shows the IEC 61131 elementary data type of the parameter.

- Possible references within any field signify special conditions that are explained after the table.

### 6.1.1 Understanding Data Types

The following is an overview of the data types used in the iC7 application software. They are IEC 61131 elementary data types.

|**Data type**|**Description**|**Size (Bits)**|**Range**|
|---|---|---|---|
|BOOL|Boolean|1|0…1|
|INT|Integer|16|-32,768...32,767|
|DINT|Double Integer|32|-2,147,483,648 up to 2,147,483,647|
|USINT|Unsigned short integer|8|0 up to 255|
|UINT|Unsigned integer|16|0 up to 65,535|
|UDINT|Unsigned double integer|32|0 up to 4,294,967,295|

<span id="page-55"></span>

![](_img/p0055-02.png){width=92px}

|**Data type**|**Description**|**Size (Bits)**|**Range**|
|---|---|---|---|
|REAL|Real numbers|32|-3.402823466 E+38 (approximately 7 digits) up to -<br>1.175494351E-38 (approximately 7 digits) and<br>+1.175494351 E-38 (approximately7 digits) up to<br>+3.402823466 E+38(approximately7 digits)|
|WORD|Bit string of length 16|16|0...65,535 (16#00...16#FFFF)|
|STRING|Sequence of characters|N/A|1 Byte per character|
|ULINT|Unsigned long integer|64|0-**-**18446744073709551615|
|DATE_AND_TIME|Date and time<br>information|64|N/A|

## 6.2 Monitoring

### 6.2.1 Basic Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.1.1|Grid Voltage|9040|0.0|3.4e+38|0.0|V|0.01|Process|REAL|
|1.1.2|Grid Frequency|9041|-3.4e+38|3.4e+38|0.0|Hz|0.01|Process|REAL|
|1.1.3|DC-link Voltage|9044|0.0|3.4e+38|0.0|V|0.01|Process|REAL|
|1.1.4|Application Status Word 1|6201|0x0|0xffff|0x0||1|Process|WORD|
|1.1.5|Application Status Word 2|6202|0x0|0xffff|0x0||1|Process|WORD|
|1.1.6|Fault Status Word 1|6203|0x0|0xffffffff|0x0||1|Process|DWORD|
|1.1.7|Fault Status Word 2|6204|0x0|0xffff|0x0||1|Process|WORD|
|1.1.8|WarningStatus Word 1|6205|0x0|0xffffffff|0x0||1|Process|DWORD|
|1.1.9|WarningStatus Word 2|6206|0x0|0xffff|0x0||1|Process|WORD|
|1.1.10|Last Fault Number|1610|0|65535|0||1|Process|UINT|
|1.1.11|Last WarningNumber|1609|0|65535|0||1|Process|UINT|
|1.1.12|Grid Control Status Word|6540|0x0|0xffff|0x0||1|Process|WORD|
|1.1.13|Grid Control Ready Status<br>Word|5096|0x0|0xffff|0x0||1|Process|WORD|
|1.1.14|Application Ready Status<br>Word|6525|0x0|0xffff|0x0||1|Process|WORD|

### 6.2.2 Control Mode and Reference Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|1.2.1|Reactive Current Ref. Act.|2875|-3.4e+38|3.4e+38|0.0|%|0.1|Process|REAL|
|1.2.2|DC-link Voltage Ref. %<br>Actual|6543|0.0|1000.0|105.0|%|0.01|Process|REAL|

### 6.2.3 Limit Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|1.3.1|Current Limit(Actl.)|2882|0.0|1000.0|300.0|%|0.1|Process|REAL|

<span id="page-56"></span>

![](_img/p0056-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.3.2|Neg. Active Current Limit<br>(Actl.)|2878|-1000.0|0.0|-300.0|%|0.1|Process|REAL|
||Pos. Active Current Limit|||||||Process||
|1.3.3|(Actl.)|2880|0.0|1000.0|300.0|%|0.1||REAL|
||Neg. Active Power Limit|||||||Process||
|1.3.4|(Actl.)|2879|-1000.0|0.0|-300.0|%|0.1||REAL|
||Pos. Active Power Limit|||||||Process||
|1.3.5|(Actl.)|2881|0.0|1000.0|300.0|%|0.1||REAL|

### 6.2.4 Start and Stop Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.4.1|Pre-Charge Active|6561|0|1|0||1|Process|INT|
|1.4.2|Pre-Charge Ready|6562|0|1|0||1|Process|INT|
|1.4.3|MCB Close Active|171|0|1|0||1|Process|INT|
|1.4.4|MCB Feedback|172|0|1|0||1|Process|INT|

### 6.2.5 Control Place Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.5.1|Active Control Place|113|0|3|0||1|Process|UINT|
|1.5.2|FB ForcingRequested|116|0|1|0||1|Process|BOOL|
|1.5.3|I/O ForcingRequested|117|0|1|0||1|Process|BOOL|
|1.5.4|Local Control Forcing<br>Requested|124|0|1|0||1|Process|BOOL|

### 6.2.6

### Converter Output Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.6.1|Converter Output Current|9000|0.0|3.4e+38|0.0|A|0.01|Process|REAL|
|1.6.2|Converter Output Current %|9001|0.0|200.0|0.0|%|0.01|Process|REAL|
|1.6.3|Converter Output Voltage|9005|0.0|3.4e+38|0.0|V|0.01|Process|REAL|

### 6.2.7 Grid Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.7.1|Grid Frequency|9041|-3.4e+38|3.4e+38|0.0|Hz|0.01|Process|REAL|
|1.7.2|Grid Voltage|9040|0.0|3.4e+38|0.0|V|0.01|Process|REAL|
|1.7.3|Grid Voltage Imbalance|9047|0.0|100.0|0.0|%|0.1|Process|REAL|
|1.7.4|Grid Current|9060|0.0|3.4e+38|0.0|A|0.1|Process|REAL|
|1.7.5|Grid Current %|9061|-1000.0|1000.0|0.0|%|0.1|Process|REAL|
|1.7.6|Grid Active Current %|9062|-1000.0|1000.0|0.0|%|0.01|Process|REAL|
|1.7.7|Grid Reactive Current %|9063|-300.0|300.0|0.0|%|0.1|Process|REAL|

<span id="page-57"></span>

![](_img/p0057-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.7.8|Grid Active Power|9064|-3.4e+38|3.4e+38|0.0|kW|0.01|Process|REAL|
|1.7.9|Grid Active Power %|9065|-1000.0|1000.0|0.0|%|0.1|Process|REAL|
|1.7.10|Grid Reactive Power %|9052|-1000.0|1000.0|0.0|%|0.1|Process|REAL|
|1.7.11|L1-L2 Line Voltage(RMS)|9048|0.0|3.4e+38|0.0|V|0.01|Process|REAL|
|1.7.12|L2-L3 Line Voltage(RMS)|9049|0.0|3.4e+38|0.0|V|0.01|Process|REAL|
|1.7.13|L3-L1 Line Voltage(RMS)|9050|0.0|3.4e+38|0.0|V|0.01|Process|REAL|

### 6.2.8 DC-Link Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|1.8.1|DC-link Voltage|9044|0.0|3.4e+38|0.0|V|0.01|Process|REAL|
|1.8.2|DC-link Voltage %|6542|0.0|5000.0|0.0|%|0.01|Process|REAL|

### 6.2.9 Converter Control Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.9.1|Actual SwitchingFrequency|2923|0.0|16000.0|0.0|Hz|0.01|Process|REAL|
|1.9.2|Modulation Index|5101|0.0|2.0|0.0||0.01|Process|REAL|
|1.9.3|Control Unit Temperature|2952|-50.0|200.0|0.0|°C|0.01|Process|REAL|

### 6.2.10 Protection Monitoring 6.2.10.1 Measured Temp. Protection Status

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.10.1.1|Protection 1 Temp.|5200|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.2|Protection 2 Temp.|5201|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.3|Protection 3 Temp.|5202|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.4|Protection 4 Temp.|5203|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.5|Protection 5 Temp.|5204|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.6|Protection 6 Temp.|5205|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.7|Protection 7 Temp.|5273|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.8|Protection 8 Temp.|5274|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.9|Protection 9 Temp.|5275|-300.0|300.0|0.0|°C|0.01|Process|REAL|
|1.10.1.10|Protection 10 Temp.|5276|-300.0|300.0|0.0|°C|0.01|Process|REAL|

### 6.2.11 Power Unit Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|1.11.1|Power Capacity|2836|0.0|100.0|100.0|%|1|Process|REAL|
|1.11.2|Unit Nominal Voltage|2830|0.0|3.4e+38|400.0|V|0.01|Config|REAL|

<span id="page-58"></span>

![](_img/p0058-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.11.3|Unit Nominal Current|2831|0.0|3.4e+38|23.0|A|0.01|Config|REAL|
|1.11.4|Heat Sink Temperature|2950|-50.0|200.0|0.0|°C|0.01|Process|REAL|
|1.11.5|Active Power Unit Mask|249|0x0|0xffffffff|0x0||1|Process|DWORD|

### 6.2.12 Cooling Fan Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|1.12.1|Main Fan Speed|2931|0|32767|0|RPM|1|Process|INT|
|1.12.2|Internal Fan Speed|2926|0|32767|0|RPM|1|Process|INT|

### 6.2.13 Fieldbus Process Data Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.13.1|Fieldbus Control Word|1335|0x0|0xffff|0x4||1|Process|WORD|
|1.13.2|FB Status Word|1307|0x0|0xffff|0x0||1|Process|WORD|
|1.13.3|FB DC-link Voltage Ref.|6533|100.0|150.0|105.0|%|0.01|Process|REAL|

### 6.2.14 Logic Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|1.14.1|Logic DC-link Voltage<br>Reference|21115|100|150|105|%|0.01|Process|REAL|
|1.14.2|Logic State|21094|-|-|0||1|Process|UINT|
||Logic Time in Current|||360000||||Process||
|1.14.3|State|21095|0|00|0|s|1 s||UINT|
|1.14.4|Logic RunningMode|21091|0|2|0|-|1|Config|UINT|

### 6.2.15 I/O and Relay Status

This group appears only if an I/O and Relay Option OC7C1 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

Refer to 6.6.1.1 I/O and Relay Status for the content of this menu.

### 6.2.16 Temperature Measurement Status

This group appears only if a Temperature Measurement Option OC7T0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

Refer to 6.6.2.1 Temperature Measurement Status for the content of this menu.

<span id="page-59"></span>

![](_img/p0059-02.png){width=92px}

### 6.2.17 Voltage Measurement Status

This group appears only if a Voltage Measurement Option OC7V0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

Refer to 6.6.3.1 Voltage Measurement Status for the content of this menu.

## 6.3 Parameters

### 6.3.1 Basic Parameters

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.1.1|Grid Nominal Frequency|6536|0.0|2000.0|50.0|Hz|0.01|Config|REAL|
|2.1.2|Grid Nominal Voltage|6537|-3.4e+38|3.4e+38|690.0|V|0.01|Config|REAL|
|2.1.3|Grid Nominal Current|6538|-3.4e+38|3.4e+38|416.0|A|0.01|Config|REAL|
|2.1.4|Grid Voltage Feedback<br>Source|6539|0|2|0||1|Config|UINT|
|2.1.5|Filter Voltage Feedback<br>Source|6541|0|2|0||1|Config|UINT|
|2.1.6|Unit Voltage Class|2832|1|4|1||1|Config|UINT|
|2.1.7|Overload Mode|2833|0|3|2||1|Config|UINT|
|2.1.8|Current/Power Positive<br>Direction|2947|0|1|1||1|Config|UINT|
|2.1.9|ParallelingSync. Mode|9654|0|2|0||1|Config|UINT|

### 6.3.2 Control Mode and References 6.3.2.1 Grid Current Reference

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.2.1.1|Reactive Current Ref.|233|-300.0|300.0|0.0|%|0.1|Config|REAL|

#### 6.3.2.2 DC-link Voltage Reference

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.2.2.1|DC-link Voltage Ref. Source|2916|0|3|0||1|Config|UINT|
|2.2.2.2|DC-link Voltage Ref.|2910|100.0|150.0|105.0|%|0.01|Config|REAL|
|2.2.2.3|DC-link Voltage DroopGain|2912|0.0|100.0|0.0|%|0.01|Config|REAL|
|2.2.2.4|DC-link Voltage Ref. Filter Tc|2894|0.0|1.0|0.05|s|0.01|Config|REAL|
|2.2.2.5|DC-link Voltage Ref. Float<br>Filter Tc|2895|0.0|1.0|0.05|s|0.01|Config|REAL|
|2.2.2.6|DC-link Voltage Ref. Mode|2888|0|65535|0||1|Config|UINT|

<span id="page-60"></span>

![](_img/p0060-02.png){width=92px}

### 6.3.3 Limits

#### 6.3.3.1 Grid Current Limit

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.3.1.1|Neg. Active Current Limit|2855|-1000.0|0.0|-300.0|%|0.01|Config|REAL|
|2.3.1.2|Pos. Active Current Limit|2858|0.0|1000.0|300.0|%|0.01|Config|REAL|

#### 6.3.3.2 Grid Power Limit

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.3.2.1|Neg. Active Power Limit|2862|-1000.0|0.0|-300.0|%|0.01|Config|REAL|
|2.3.2.2|Pos. Active Power Limit|2865|0.0|1000.0|300.0|%|0.01|Config|REAL|

### 6.3.4 Digital and Analog Inputs 6.3.4.1 Digital Inputs

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.4.1.1|Run Enable Input|103|0|29999|1||1|Config|UINT|
|2.4.1.2|External Event 1 Input|4557|0|29999|0||1|Config|UINT|
|2.4.1.3|External Event 2 Input|4560|0|29999|0||1|Config|UINT|
|2.4.1.4|CoolingMonitor Input|2400|0|29999|1||1|Config|UINT|
|2.4.1.5|Force I/O Control Input|4513|0|29999|0||1|Config|UINT|
|2.4.1.6|Force FB Control Input|4511|0|29999|0||1|Config|UINT|
|2.4.1.7|I/O Start Input|200|0|29999|0||1|Config|UINT|
|2.4.1.8|I/O StopInput|201|0|29999|1||1|Config|UINT|
|2.4.1.9|I/O Reset Input|203|0|29999|0||1|Config|UINT|
|2.4.1.10|Switch On Enable Input|4728|0|29999|10114||1|Config|UINT|
|2.4.1.11|Pre Charge Request Inp.|6567|0|29999|10115||1|Config|UINT|
|2.4.1.12|MCB Close Enable Input|6557|0|29999|1||1|Config|UINT|
|2.4.1.13|MCB Feedback Close Input|6552|0|29999|10116||1|Config|UINT|
|2.4.1.14|MCB Feedback Open Input|6553|0|29999|0||1|Config|UINT|
|2.4.1.15|MCB Tripped Input|6554|0|29999|0||1|Config|UINT|
|2.4.1.16|Quick StopInput|212|0|29999|1||1|Config|UINT|
|2.4.1.17|Quick StopInput 2|5104|0|29999|1||1|Config|UINT|
|2.4.1.18|Input Section Overtemp.<br>Input|5310|0|29999|1||1|Config|UINT|

### 6.3.5 Digital and Analog Outputs 6.3.5.1 Digital Outputs

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.5.1.1|ReadyOutput|205|0|65535|0||1|Config|UINT|

<span id="page-61"></span>

![](_img/p0061-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.5.1.2|Run Output|206|0|65535|0||1|Config|UINT|
|2.5.1.3|Static Fault Output|208|0|65535|0||1|Config|UINT|
|2.5.1.4|Static WarningOutput|209|0|65535|0||1|Config|UINT|
|2.5.1.5|TogglingFault Output|5180|0|65535|0||1|Config|UINT|
|2.5.1.6|TogglingWarningOutput|5181|0|65535|0||1|Config|UINT|
|2.5.1.7|FB CTW Bit 12 Output|5193|0|29999|0||1|Config|UINT|
|2.5.1.8|FB CTW Bit 13 Output|5194|0|29999|0||1|Config|UINT|
|2.5.1.9|FB CTW Bit 14 Output|5198|0|29999|0||1|Config|UINT|
|2.5.1.10|FB CTW Bit 15 Output|5191|0|29999|0||1|Config|UINT|
|2.5.1.11|DC-link Voltage Superv.<br>Output|5157|0|65535|0||1|Config|UINT|
|2.5.1.12|DC-link Voltage Superv.<br>Limit|5158|0.0|1500.0|500.0|V|0.01|Config|REAL|
|2.5.1.13|Local Control Active Output|5178|0|65535|0||1|Config|UINT|
|2.5.1.14|I/O Control Active Output|5177|0|65535|0||1|Config|UINT|
|2.5.1.15|Fieldbus Control Active<br>Output|5197|0|65535|0||1|Config|UINT|
|2.5.1.16|Active Event 1 Output|5189|0|65535|0||1|Config|UINT|
|2.5.1.17|Event 1 Number|5188|0|65535|0||1|Config|UINT|
|2.5.1.18|Active Event 2 Output|5190|0|65535|0||1|Config|UINT|
|2.5.1.19|Event 2 Number|5290|0|65535|0||1|Config|UINT|
|2.5.1.20|No WarningOutput|217|0|65535|0||1|Config|UINT|
|2.5.1.21|No Fault Output|218|0|65535|0||1|Config|UINT|
|2.5.1.22|Local Control Forcing<br>Requested Output|125|0|29999|0||1|Config|UINT|
|2.5.1.23|I/O Forcing Requested<br>Output|121|0|65535|0||1|Config|UINT|
|2.5.1.24|FB Forcing Requested<br>Output|120|0|65535|0||1|Config|UINT|

#### 6.3.5.2 Analog outputs

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.5.2.1|Output Current Output|2453|0|65535|0||1|Config|UINT|
|2.5.2.2|Absolute Active Power<br>Output|2456|0|65535|0||1|Config|UINT|
|2.5.2.3|Active Power Output|2455|0|65535|0||1|Config|UINT|
|2.5.2.4|Active Power Output Max.|2458|-10000.0|10000.0|3000.0|kW|0.01|Config|REAL|
|2.5.2.5|Active Power Output Min.|2459|-10000.0|10000.0|-3000.0|kW|0.01|Config|REAL|
|2.5.2.6|DC-link Voltage Output|2454|0|65535|0||1|Config|UINT|
|2.5.2.7|DC-link Voltage Output Max.|2460|100.0|150.0|120.0|%|1|Config|REAL|
|2.5.2.8|DC-link Voltage Output Min.|2461|0.0|100.0|0.0|%|1|Config|REAL|

<span id="page-62"></span>

![](_img/p0062-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.5.2.9|Main Fan Speed Output|2462|0|65535|0||1|Config|UINT|
|2.5.2.10|Main Fan Speed Output<br>Max.|2463|0.0|10000.0|10000.0|RPM|1|Config|REAL|
|2.5.2.11|Main Fan Speed Output Min.|2464|0.0|10000.0|0.0|RPM|1|Config|REAL|

### 6.3.6 Start and Stop Settings

#### 6.3.6.1 Start Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.6.1.1|Start Delay|4718|0.0|10.0|0.0|s|0.01|Config|REAL|
|2.6.1.2|Run Enable Input|103|0|29999|1||1|Config|UINT|
|2.6.1.3|Switch On Enable Input|4728|0|29999|10114||1|Config|UINT|

#### 6.3.6.2 Quick Stop

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.6.2.1|Quick StopInput|212|0|29999|1||1|Config|UINT|
|2.6.2.2|Quick StopInput 2|5104|0|29999|1||1|Config|UINT|
|2.6.2.3|Quick StopResponse|4587|0|11|10||1|Config|UINT|

#### 6.3.6.3 Pre Charge

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.6.3.1|Pre-Charge Request Output|6563|0|29999|10102||1|Config|UINT|
|2.6.3.2|Pre-Charge ReadyLevel|6566|80.0|120.0|80.0|%|0.01|Config|REAL|
|2.6.3.3|Pre Charge Request Inp.|6567|0|29999|10115||1|Config|UINT|
|2.6.3.4|Pre-Charge Allowed Output|6569|0|29999|0||1|Config|UINT|
|2.6.3.5|Pre-Charge Allowed Level|5510|30.0|3.4e+38|50.0|%|1|Config|REAL|

#### 6.3.6.4 Main Circuit Breaker

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.6.4.1|MCB Close Output|6551|0|29999|10105||1|Config|UINT|
|2.6.4.2|MCB Feedback Close Input|6552|0|29999|10116||1|Config|UINT|
|2.6.4.3|MCB Feedback Open Input|6553|0|29999|0||1|Config|UINT|
|2.6.4.4|MCB Tripped Input|6554|0|29999|0||1|Config|UINT|
|2.6.4.5|MCB Close Pulse Output|6555|0|29999|0||1|Config|UINT|
|2.6.4.6|MCB Open Pulse Output|6556|0|29999|0||1|Config|UINT|
|2.6.4.7|MCB Close Enable Input|6557|0|29999|1||1|Config|UINT|
|2.6.4.8|MCB Feedback Fault Delay|6558|0.0|5.0|2.0|s|0.01|Config|REAL|

<span id="page-63"></span>

![](_img/p0063-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.6.4.9|MCB ClosingMode|6559|0|3|0||1|Config|UINT|
|2.6.4.10|MCB OpeningMode|6560|0|3|0||1|Config|UINT|

#### 6.3.6.5 LCL-Filter Energization

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.6.5.1|Filter Voltage RampTime|5161|0.0|10000.0|0.1|s|0.01|Config|REAL|
|2.6.5.2|Max. Filter Energization<br>Time|5162|0.1|50.0|10.0|s|0.1|Config|REAL|

### 6.3.7 Control Places

#### 6.3.7.1 Control Place Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.7.1.1|Control Place Selection|114|1|3|3||1|Config|UINT|
|2.7.1.2|Force FB Control Input|4511|0|29999|0||1|Config|UINT|
|2.7.1.3|Force I/O Control Input|4513|0|29999|0||1|Config|UINT|
|2.7.1.4|Control Place ForcingMode|1972|0|3|0||1|Config|UINT|
|2.7.1.5|Control Place Independent<br>Reset|109|0|1|0||1|Config|BOOL|
|2.7.1.6|Control Place Release Mode|4800|0|1|1||1|Config|BOOL|
|2.7.1.7|Control Place Forcing<br>Priority|4732|1|3|[1,3,2]||1|Config|UINT|

#### 6.3.7.2 Local Control

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.7.2.1|Local Control Mode|107|0|2|0||1|Config|UINT|
|2.7.2.2|Continue Operation in Local<br>Control|108|0|1|0||1|Config|BOOL|

#### 6.3.7.3 I/O Control

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.7.3.1|I/O Start Input|200|0|29999|0||1|Config|UINT|
|2.7.3.2|I/O StopInput|201|0|29999|1||1|Config|UINT|
|2.7.3.3|I/O Reset Input|203|0|29999|0||1|Config|UINT|
|2.7.3.4|I/O Start Mode|213|0|2|0||1|Config|UINT|
|2.7.3.5|Continue Operation in I/O<br>Control|5111|0|1|0||1|Config|BOOL|

<span id="page-64"></span>

![](_img/p0064-02.png){width=92px}

#### 6.3.7.4 Fieldbus Control

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.7.4.1|Continue Operation in|5112|0|1|0||1|Config|BOOL|
||Fieldbus Control|||||||||
|2.7.4.2|Fieldbus Start Mode|5114|0|1|1||1|Config|UINT|

### 6.3.8 Converter Control

#### 6.3.8.1 Modulation

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.8.1.1|Switching Frequency|2920|-1.67e+8|16777216<br>.0|1000.0|kHz|0.01|Config|REAL|
|2.8.1.2|Modulator Options|5093|0x0|0xffff|0x0||1|Config|WORD|
|2.8.1.3|Modulator Type|5100|1|6|1||1|Config|UDINT|

#### 6.3.8.2 Advanced Grid Control

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.8.2.1|Active Current Kp|2868|0.0|1000.0|100.0|%|0.01|Config|REAL|
|2.8.2.2|Active Current Ti|2869|0.0|1000.0|100.0|%|0.01|Config|REAL|
|2.8.2.3|Grid PLL Tc|9659|0.01|1.0|0.1|s|0.01|Config|REAL|
|2.8.2.4|Active DampingKp|2871|0.0|10000.0|100.0|%|0.01|Config|REAL|
|2.8.2.5|Reactive Current Kp|2849|0.001|1000.0|100.0|%|1|Config|REAL|
|2.8.2.6|Reactive Current Ti|2850|0.0|1000.0|100.0|%|1|Config|REAL|
|2.8.2.7|Grid Control Options|9658|0x0|0xffff|0x0||1|Config|WORD|
|2.8.2.8|ParallelingSync. Run Kp|9655|0.0|1000.0|0.1||0.01|Config|REAL|
|2.8.2.9|ParallelingSync. StopKp|9656|0.0|1000.0|0.4||0.01|Config|REAL|
|2.8.2.10|ParallelingSync. Shift Kp|9657|0.0|1000.0|100.0|%|0.01|Config|REAL|
|2.8.2.11|Harmonic Current Control<br>Gain|6519|0.0|1000.0|0.0|%|0.01|Config|REAL|

#### 6.3.8.3 Advanced DC-link Control

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.8.3.1|DC-link Voltage Ctrl. Kp|2902|0.0|1000.0|100.0|%|0.01|Config|REAL|
|2.8.3.2|DC-link Voltage Ctrl. Ti|2903|0.0|1000.0|100.0|%|0.01|Config|REAL|
|2.8.3.3|DC-link Voltage Ctrl. Td|2907|0.0|1000.0|100.0|%|0.01|Config|REAL|
|2.8.3.4|DC-link Voltage Droop. Tc|5095|0.0|1.0|0.05|s|0.01|Config|REAL|

<span id="page-65"></span>

![](_img/p0065-02.png){width=92px}

#### 6.3.8.4 Power Unit Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.8.4.1|Power Unit Enable Mask|2835|0x0|0xffff|0xffff||1|Config|WORD|
|2.8.4.2|DC-link Voltage<br>Measurement Corr. Gain|6535|-1.0|1.0|0.0|%|0.01|Config|REAL|
|2.8.4.3|DC-link Voltage<br>Measurement Corr. Offset|6534|-5.0|5.0|0.0|V|0.01|Config|REAL|
|2.8.4.4|HF DC-link Filter Mode|2944|0|2|2||1|Config|UINT|

#### 6.3.8.5 Cooling Fan Control

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.8.5.1|Main Fan Minimum Speed|2932|0.0|100.0|0.0|%|0.1|Config|REAL|
|2.8.5.2|Internal Fan Minimum<br>Speed|2928|0|100|0|%||Config|REAL|
|2.8.5.3|Main Fan OperatingMode|2949|0|2|0|||Config|UINT|

#### 6.3.8.6 LCL-Filter

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.8.6.1|LCL Filter L1|2904|0.0|1.0|0.000104|μH|0.01|Config|REAL|
|2.8.6.2|LCL Filter Cf|2905|0.0|1.0|0.000082<br>5|μF|0.01|Config|REAL|
|2.8.6.3|LCL Filter L2|2906|0.0|1.0|0.00004|μH|0.01|Config|REAL|

### 6.3.9 Protections and Responses 6.3.9.1 General Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.1.1|Retryafter Fault|2927|0|1|1||1|Config|BOOL|

#### 6.3.9.2 Misc. Responses

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.2.1|DC-link Voltage Ripple<br>Response|2929|0|2|1||1|Config|UDINT|
|2.9.2.2|LCL Fan Fail Response|2941|0|11|10||1|Config|UINT|

#### 6.3.9.3 External Event

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.3.1|External Event 1 Input|4557|0|29999|0||1|Config|UINT|
|2.9.3.2|External Event 1 Response|4559|0|11|10||1|Config|UINT|

<span id="page-66"></span>

![](_img/p0066-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.3.3|External Event 2 Input|4560|0|29999|0||1|Config|UINT|
|2.9.3.4|External Event 2 Response|4562|0|11|10||1|Config|UINT|

#### 6.3.9.4 Cooling Monitor

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.4.1|CoolingMonitor Input|2400|0|29999|1||1|Config|UINT|
|2.9.4.2|CoolingMonitor Fault Delay|2401|0.0|300.0|10.0|s|0.01|Config|REAL|
|2.9.4.3|CoolingMonitor Response|2402|0|3|0||1|Config|UINT|

#### 6.3.9.5 Measured Temp. Protection

##### 6.3.9.5.1 Temp. 1 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.1.1|Temp. 1 Input|5206|0|29999|0||1|Config|UINT|
|2.9.5.1.2|Temp. 1 Limit 1|5207|-300.0|300.0|120.0|°C|0.01|Config|REAL|
|2.9.5.1.3|Temp. 1 Limit 2|5208|-300.0|300.0|150.0|°C|0.01|Config|REAL|
|2.9.5.1.4|Temp. 1 Limit 2 Response|5209|3|11|11||1|Config|UINT|

##### 6.3.9.5.2 Temp. 2 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.2.1|Temp. 2 Input|5210|0|29999|0||1|Config|UINT|
|2.9.5.2.2|Temp. 2 Limit 1|5211|-300.0|300.0|120.0|°C|0.01|Config|REAL|
|2.9.5.2.3|Temp. 2 Limit 2|5212|-300.0|300.0|150.0|°C|0.01|Config|REAL|
|2.9.5.2.4|Temp. 2 Limit 2 Response|5213|3|11|11||1|Config|UINT|

##### 6.3.9.5.3 Temp. 3 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.3.1|Temp. 3 Input|5214|0|29999|0||1|Config|UINT|
|2.9.5.3.2|Temp. 3 Limit 1|5215|-300.0|300.0|120.0|°C|0.01|Config|REAL|
|2.9.5.3.3|Temp. 3 Limit 2|5216|-300.0|300.0|150.0|°C|0.01|Config|REAL|
|2.9.5.3.4|Temp. 3 Limit 2 Response|5217|3|11|11||1|Config|UINT|

##### 6.3.9.5.4 Temp. 4 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.5.4.1|Temp. 4 Input|5218|0|29999|0||1|Config|UINT|
|2.9.5.4.2|Temp. 4 Limit 1|5219|-300.0|300.0|120.0|°C|0.01|Config|REAL|

<span id="page-67"></span>

![](_img/p0067-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.5.4.3|Temp. 4 Limit 2|5220|-300.0|300.0|150.0|°C|0.01|Config|REAL|
|2.9.5.4.4|Temp. 4 Limit 2 Response|5221|3|11|11||1|Config|UINT|

##### 6.3.9.5.5 Temp. 5 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.5.1|Temp. 5 Input|5222|0|29999|0||1|Config|UINT|
|2.9.5.5.2|Temp. 5 Limit 1|5223|-300.0|300.0|120.0|°C|0.01|Config|REAL|
|2.9.5.5.3|Temp. 5 Limit 2|5224|-300.0|300.0|150.0|°C|0.01|Config|REAL|
|2.9.5.5.4|Temp. 5 Limit 2 Response|5225|3|11|11||1|Config|UINT|

##### 6.3.9.5.6 Temp. 6 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.6.1|Temp. 6 Input|5226|0|29999|0||1|Config|UINT|
|2.9.5.6.2|Temp. 6 Limit 1|5227|-300.0|300.0|120.0|°C|0.01|Config|REAL|
|2.9.5.6.3|Temp. 6 Limit 2|5228|-300.0|300.0|150.0|°C|0.01|Config|REAL|
|2.9.5.6.4|Temp. 6 Limit 2 Response|5229|3|11|11||1|Config|UINT|

##### 6.3.9.5.7 Temp. 7 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.7.1|Temp. 7 Input|5239|0|29999|0||1|Config|UINT|
|2.9.5.7.2|Temp. 7 Limit 1|5243|-300.0|300.0|120.0|°C|1|Config|REAL|
|2.9.5.7.3|Temp. 7 Limit 2|5269|-300.0|300.0|150.0|°C|1|Config|REAL|
|2.9.5.7.4|Temp. 7 Limit 2 Response|5235|3|11|11||1|Config|UINT|

##### 6.3.9.5.8 Temp. 8 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.8.1|Temp. 8 Input|5240|0|29999|0||1|Config|UINT|
|2.9.5.8.2|Temp. 8 Limit 1|5247|-300.0|300.0|120.0|°C|1|Config|REAL|
|2.9.5.8.3|Temp. 8 Limit 2|5270|-300.0|300.0|150.0|°C|1|Config|REAL|
|2.9.5.8.4|Temp. 8 Limit 2 Response|5236|3|11|11||1|Config|UINT|

##### 6.3.9.5.9 Temp. 9 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.5.9.1|Temp. 9 Input|5241|0|29999|0||1|Config|UINT|
|2.9.5.9.2|Temp. 9 Limit 1|5249|-300.0|300.0|120.0|°C|1|Config|REAL|

<span id="page-68"></span>

![](_img/p0068-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.5.9.3|Temp. 9 Limit 2|5271|-300.0|300.0|150.0|°C|1|Config|REAL|
|2.9.5.9.4|Temp. 9 Limit 2 Response|5237|3|11|11||1|Config|UINT|

##### 6.3.9.5.10 Temp. 10 Protection

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.10.1|Temp. 10 Input|5242|0|29999|0||1|Config|UINT|
|2.9.5.10.2|Temp. 10 Limit 1|5268|-300.0|300.0|120.0|°C|1|Config|REAL|
|2.9.5.10.3|Temp. 10 Limit 2|5272|-300.0|300.0|150.0|°C|1|Config|REAL|
|2.9.5.10.4|Temp. 10 Limit 2 Response|5238|3|11|11||1|Config|UINT|

##### 6.3.9.5.11 Common

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.5.11.1|Meas. Valid Range|5230|-300.0|300.0|[200,-50]|°C|0.01|Config|REAL|
|2.9.5.11.2|Meas. Out of Range<br>Response|5231|0|11|3||1|Config|UINT|

#### 6.3.9.6 Thermistor Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.6.1|Thermistor Monitoring<br>Response|5232|0|11|10||1|Config|UINT|
|2.9.6.2|Thermistor Monitor 1 Input|1520|0|29999|0||1|Config|UINT|
|2.9.6.3|Thermistor Monitor 2 Input|1522|0|29999|0||1|Config|UINT|
|2.9.6.4|Thermistor Monitor 3 Input|1524|0|29999|0||1|Config|UINT|

#### 6.3.9.7 Fieldbus Protections

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.7.1|Fieldbus Fault Response|1304|0|11|10||1|Config|UINT|
|2.9.7.2|No Fieldbus Connection<br>Response|1305|0|11|0||1|Config|UINT|
|2.9.7.3|Process Data Timeout<br>Response|1306|1|11|1||1|Config|UINT|
|2.9.7.4|Process Data Timeout Delay|1340|50.0|3.4e+38|1000.0|s|0.01|Config|REAL|
|2.9.7.5|Fieldbus Watchdog<br>Response|5244|0|11|3||1|Config|UINT|
|2.9.7.6|Fieldbus WatchdogDelay|5245|0.0|3000.0|5.0|s|0.01|Config|REAL|
|2.9.7.7|Fieldbus Watchdog Start<br>Delay|5246|0.0|3000.0|30.0|s|0.01|Config|REAL|

<span id="page-69"></span>

![](_img/p0069-01.png){width=92px}

#### Application Guide

#### 6.3.9.8 HMI Connection Loss

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.8.1|HMI Connection Loss|5420|0|11|10||1|Config|UINT|
|**6.3.9.9**|**Cooling Fa**|**n Supe **|**rvision**|||||||
|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|2.9.9.1|Main Fan Fail Response|2939|0|11|3||1|Config|UINT|
|2.9.9.2|Internal Fan Fail Response|2940|0|11|3||1|Config|UINT|

#### 6.3.9.10 Grid Frequency Supervision

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.10.1|High Freq. Instant Fault<br>Limit|2840|0.0|590.0|66.0|Hz|0.01|Config|REAL|
|2.9.10.2|Low Freq. Instant Fault Limit|2841|0.0|590.0|45.0|Hz|0.01|Config|REAL|

#### 6.3.9.11 Grid Voltage Supervision

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.11.1|Grid Overvoltage Instant<br>Fault Limit|2842|-1000.0|1000.0|115.0|%|0.01|Config|REAL|
|2.9.11.2|Grid Undervoltage Instant<br>Fault Limit|2843|-1000.0|1000.0|80.0|%|0.01|Config|REAL|

#### 6.3.9.12 Missing Grid Phase

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.12.1|Phase Fault Limit Run|266|0.0|100.0|10.0|%|0.01|Config|REAL|
|2.9.12.2|Phase Fault Limit Stop|264|0.0|100.0|60.0|%|0.01|Config|REAL|
|2.9.12.3|Phase Fault Delay|265|0.0|100.0|0.1|s|0.01|Config|REAL|

#### 6.3.9.13 Pre Charge Monitoring

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.9.13.1|Max. Pre-Charge Time|6564|5.0|50.0|20.0|s|0.01|Config|REAL|
|2.9.13.2|Min. Pre-Charge Time|6565|0.0|5.0|0.5|s|0.01|Config|REAL|
|2.9.13.3|Ext. Pre-Charge Monitor<br>Response|6568|0|11|0||1|Config|UINT|

#### 6.3.9.14 Input Section Over Temperature

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|2.9.14.1|Input Section Overtemp.|5310|0|29999|1||1|Config|UINT|

<span id="page-70"></span>

![](_img/p0070-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
||Input|||||||||
|2.9.14.2|Input Section Overtemp.<br>Response|5311|0|10|3||1|Config|UINT|

### 6.3.10 Logic Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handlin**<br>**g Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|2.10.1|Logic User Parameter 1|380|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.2|Logic User Parameter 2|381|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.3|Logic User Parameter 3|382|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.4|Logic User Parameter 4|383|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.5|Logic User Parameter 5|384|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.6|Logic User Parameter 6|385|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.7|Logic User Parameter 7|386|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.8|Logic User Parameter 8|387|-30000000|30000000|0||0.0001|Config|REAL|
|2.10.9|Logic Process Input 1|360|-30000000|30000000|0||0.0001|Process|REAL|
|2.10.10|Logic Process Input 2|361|-30000000|30000000|0||0.0001|Process|REAL|
|2.10.11|Logic Process Input 3|362|-30000000|30000000|0||0.0001|Process|REAL|
|2.10.12|Logic Process Input 4|363|-30000000|30000000|0||0.0001|Process|REAL|
|2.10.13|Logic Process Output 1|370|-30000000|30000000|0||0.0001|Process|REAL|
|2.10.14|Logic Process Output 2|371|-30000000|30000000|0||0.0001|Process|REAL|
|2.10.15|Logic Process Output 3|372|-30000000|30000000|0||0.0001|Process|REAL|
|2.10.16|Logic Process Output 4|373|-30000000|30000000|0||0.0001|Process|REAL|

## 6.4 Maintenance & Service

### 6.4.1 Software Information

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|3.1.1|Application Version|151|||||1|Config|STRING|

### 6.4.2 Events

#### 6.4.2.1 Active Events

This is an active events screen shown only in the control panel. With MyDrive® Insight, the same information is available in the “Events” screen. Check the available information via the control panel or MyDrive® Insight.

#### 6.4.2.2 All Events

This is the event history screen shown only in the control panel. With MyDrive® Insight, the same information is available in the “Events” screen. Check the available information via the control panel or MyDrive® Insight.

<span id="page-71"></span>

![](_img/p0071-02.png){width=92px}

#### 6.4.2.3 Event Simulation

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|3.2.3.1|Simulate PersistingEvent|1401|0|10|0||1|Config|UINT|
|3.2.3.2|Simulate Event Number|1402|0|65535|5260||1|Config|UINT|

### 6.4.3 Operational Counters

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|3.3.1|Control Unit On Time|2000|0|4.29e+9|0|h|1|Process|UDINT|
|3.3.2|Power Unit On Time|2001|0|4.29e+9|0|h|1|Process|UDINT|
|3.3.3|EnergyConsumption|2002|-|-|-|kWh|1|Process|ULINT|
|3.3.4|Ground Faults|2004|0|50000|0||1|Process|UINT|
|3.3.5|Overvoltage Faults|2005|0|50000|0||1|Process|UINT|
|3.3.6|Overcurrent Faults|2006|0|50000|0||1|Process|UINT|
|3.3.7|Short Circuit Faults|2007|0|50000|0||1|Process|UINT|
|3.3.8|Number Of Starts|2008|0|4.29e+9|0||1|Process|UDINT|
|3.3.9|Active RunningHours|2009|0|4.29e+9|0|h|1|Process|UDINT|
|3.3.10|Flash 0 Wear Counter|2100|0|4.29e+9|0||1|Config|UDINT|
|3.3.11|Flash 1 Wear Counter|2101|0|4.29e+9|0||1|Config|UDINT|

### 6.4.4 Backup & Restore

#### 6.4.4.1 Backup

This is a menu screen for creating parameter backups from the control panel. With MyDrive® Insight, similar options are available via the “Backup” button within the “Parameters” screen. Check the available settings via the control panel or MyDrive® Insight.

#### 6.4.4.2 Restore

This is a menu for restoring parameter backups from the control panel. With MyDrive® Insight, similar options are available via the “Restore” button within the “Parameters” screen. Check the available settings via the control panel or MyDrive® Insight.

### 6.4.5 Expert Tools

#### 6.4.5.1 Cybersecurity

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|3.5.1.1|Max. Login Attempts|5900|3|255|10||1|Config|USINT|
|3.5.1.2|Max. Login Cooldown Time|5901|10|86400|300|s|1|Config|UDINT|
|3.5.1.3|SecurityEvent LogIP|5902|||||1|Config|STRING|
|3.5.1.4|SecurityEvent LogPort|5903|0|65535|6514||1|Config|UINT|
|3.5.1.5|System Use Notification|5908|||||1|Config|STRING|

<span id="page-72"></span>

![](_img/p0072-02.png){width=92px}

#### 6.4.5.2 Troubleshooting

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|3.5.2.1|Force Recommissioning|5904|0|1|0||1|Config|BOOL|
|3.5.2.2|Save Diagnostic Log|5905|0|1|0||1|Config|BOOL|
|3.5.2.3|Service Access|5906|0|1|0||1|Config|USINT|

## 6.5 Device Settings

### 6.5.1 Date & Time

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Reso**|**Handling**<br>**Type**|**Data Type**|
|---|---|---|---|---|---|---|---|---|
|5.1.1|Date and Time|2800|-|-|-|1|Config|DATE_AND_TIME|
|5.1.2|Time Mode|6232|0|1|0|1|Config|UINT|
|5.1.3|NTP Server 1|6233|0.0.0.0|255.255.255.255|-|1|Config|STRING|
|5.1.4|NTP Server 2|6234|0.0.0.0|255.255.255.255|-|1|Config|STRING|

### 6.5.2 Control Panel

#### 6.5.2.1 Readout Screen 1

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|5.2.1.1|Readout Field 1.1|305|0|4.29e+9|9044||1|Config|UDINT|
|5.2.1.2|Readout Field 1.2|301|0|4.29e+9|0||1|Config|UDINT|
|5.2.1.3|Readout Field 1.3|302|0|4.29e+9|0||1|Config|UDINT|
|5.2.1.4|Readout Field 1.4|303|0|4.29e+9|0||1|Config|UDINT|
|5.2.1.5|Readout Field 1.5|304|0|4.29e+9|0||1|Config|UDINT|

#### 6.5.2.2 Readout Screen 2

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|5.2.2.1|Readout Field 2.1|310|0|4.29e+9|9044||1|Config|UDINT|
|5.2.2.2|Readout Field 2.2|311|0|4.29e+9|9040||1|Config|UDINT|
|5.2.2.3|Readout Field 2.3|312|0|4.29e+9|9041||1|Config|UDINT|
|5.2.2.4|Readout Field 2.4|313|0|4.29e+9|2950||1|Config|UDINT|
|5.2.2.5|Readout Field 2.5|314|0|4.29e+9|2952||1|Config|UDINT|

## 6.6 Option Board Settings

### 6.6.1 I/O and Relay

This group and its subgroups appear only if an I/O and Relay Option OC7C1 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

<span id="page-73"></span>

![](_img/p0073-02.png){width=92px}

#### 6.6.1.1 I/O and Relay Status

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.3.1|Digital Input Bit Word|1614|0x0|0xffff|0x0||1|Process|WORD|
|9.3.2|Digital Output Bit Word|1615|0x0|0xffff|0x0||1|Process|WORD|
|9.3.3|T31 AnalogOutput Value|1613|-20.0|20.0|0.0||0.01|Process|REAL|
|9.3.4|T33 AnalogInput Value|1611|-20.0|20.0|0.0||0.01|Process|REAL|
|9.3.5|T34 AnalogInput Value|1612|-20.0|20.0|0.0||0.01|Process|REAL|

#### 6.6.1.2 Digital Inputs/Outputs

##### 6.6.1.2.1 Input T13

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.1.1|T13 Terminal Mode|2015|0|3|0||1|Config|UINT|
|9.4.1.2|T13 Signal Inversion|2291|0|1|0||1|Config|UINT|
|9.4.1.3|T13 Standard Debounce<br>FilteringTime|2024|0.0|0.1|0.0|ms|1|Config|REAL|

### 6.6.1.2.2

### Input T14

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.2.1|T14 Terminal Mode|2016|0|3|0||1|Config|UINT|
|9.4.2.2|T14 Signal Inversion|2292|0|1|0||1|Config|UINT|
|9.4.2.3|T14 Standard Debounce<br>FilteringTime|2029|0.0|0.1|0.0|ms|1|Config|REAL|

##### 6.6.1.2.3 Input T15

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.3.1|T15 Terminal Mode|2022|0|3|0||1|Config|UINT|
|9.4.3.2|T15 Signal Inversion|2295|0|1|0||1|Config|UINT|
|9.4.3.3|T15 Standard Debounce<br>FilteringTime|2297|0.0|0.1|0.0|ms|1|Config|REAL|

##### 6.6.1.2.4 Input T16

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.4.1|T16 Terminal Mode|2298|0|3|0||1|Config|UINT|
|9.4.4.2|T16 Signal Inversion|2296|0|1|0||1|Config|UINT|
|9.4.4.3|T16 Standard Debounce<br>FilteringTime|2260|0.0|0.1|0.0|ms|1|Config|REAL|

<span id="page-74"></span>

![](_img/p0074-01.png){width=92px}

#### Application Guide

##### 6.6.1.2.5 Input T17

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.5.1|T17 Terminal Mode|2017|0|3|0||1|Config|UINT|
|9.4.5.2|T17 Signal Inversion|2293|0|1|0||1|Config|UINT|
|9.4.5.3|T17 Standard Debounce<br>FilteringTime|2034|0.0|0.1|0.0|ms|1|Config|REAL|

##### 6.6.1.2.6 Input T18

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.6.1|T18 Terminal Mode|2018|0|3|0||1|Config|UINT|
|9.4.6.2|T18 Signal Inversion|2294|0|1|0||1|Config|UINT|
|9.4.6.3|T18 Standard Debounce<br>FilteringTime|2039|0.0|0.1|0.0|ms|1|Config|REAL|

##### 6.6.1.2.7 Output T21

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|9.4.7.1|T21 Terminal Mode|4015|0|1|0||1|Config|UINT|
|9.4.7.2|T21 Digital Output Type|4013|0|3|3||1|Config|UINT|

##### 6.6.1.2.8 Output T22

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|9.4.8.1|T22 Terminal Mode|4016|0|1|0||1|Config|UINT|
|9.4.8.2|T22 Digital Output Type|4014|0|3|3||1|Config|UINT|

#### 6.6.1.3 Analog Inputs/Outputs

##### 6.6.1.3.1 Output T31

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.5.1.1|T31 Terminal Mode|2019|0|5|0||1|Config|UINT|
|9.5.1.2|T31 Terminal Type|2284|0|2|1||1|Config|UINT|
|9.5.1.3|T31 Minimum Value|2283|-20.0|20.0|0.0||0.01|Config|REAL|
|9.5.1.4|T31 Maximum Value|2282|-20.0|20.0|10.0||0.01|Config|REAL|

##### 6.6.1.3.2 Input T33

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.5.2.1|T33 Terminal Mode|2020|0|6|0||1|Config|UINT|
|9.5.2.2|T33 Terminal Type|2273|1|2|1||0.01|Config|UINT|
|9.5.2.3|T33 Minimum Value|2272|-20.0|20.0|0.0||0.01|Config|REAL|

<span id="page-75"></span>

![](_img/p0075-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.5.2.4|T33 Maximum Value|2271|-20.0|20.0|10.0||0.01|Config|REAL|
|9.5.2.5|T33 Filter Time|2270|0.0|60.0|0.0|ms|1|Config|REAL|
||T33 Live Zero Threshold|||||||||
|9.5.2.6|Value|2274|-20.0|20.0|-10.0||0.01|Config|REAL|
|9.5.2.7|T33 Live Zero Timeout Value|2275|0.0|60.0|0.0|s|0.01|Config|REAL|

##### 6.6.1.3.3 Input T34

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.5.3.1|T34 Terminal Mode|2021|0|6|0||1|Config|UINT|
|9.5.3.2|T34 Terminal Type|2279|1|2|1||0.01|Config|UINT|
|9.5.3.3|T34 Minimum Value|2278|-20.0|20.0|0.0||0.01|Config|REAL|
|9.5.3.4|T34 Maximum Value|2277|-20.0|20.0|10.0||0.01|Config|REAL|
|9.5.3.5|T34 Filter Time|2276|0.0|60.0|0.0|ms|1|Config|REAL|
|9.5.3.6|T34 Live Zero Threshold<br>Value|2280|-20.0|20.0|-10.0||0.01|Config|REAL|
|9.5.3.7|T34 Live Zero Timeout Value|2281|0.0|60.0|0.0|s|0.01|Config|REAL|

### 6.6.2 Temperature Measurement

This group and its subgroups appear only if a Temperature Measurement Option OC7T0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

#### 6.6.2.1 Temperature Measurement Status

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.3.2|T4 Temperature Value|4040|-1000.0|1000.0|0.0|°C|1|Process|REAL|
|9.3.3|T8 Temperature Value|4041|-1000.0|1000.0|0.0|°C|1|Process|REAL|
|9.3.4|T12 Temperature Value|4042|-1000.0|1000.0|0.0|°C|1|Process|REAL|
|9.3.5|T16 Temperature Value|4043|-1000.0|1000.0|0.0|°C|1|Process|REAL|
|9.3.6|T20 Temperature Value|4044|-1000.0|1000.0|0.0|°C|1|Process|REAL|

#### 6.6.2.2 Temperature Inputs

##### 6.6.2.2.1 Input T4

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.1.1|T4 Terminal Mode|4045|0|7|0||1|Config|UINT|
|9.4.1.2|T4 Connection Type|4046|0|4|0||1|Config|UINT|
|9.4.1.3|T4 Temperature Sensor Type|4047|0|19|0||1|Config|UINT|
|9.4.1.4|T4 Offset|4048|-50.0|50.0|0.0|°C|1|Config|REAL|

<span id="page-76"></span>

![](_img/p0076-01.png){width=92px}

#### Application Guide

##### 6.6.2.2.2 Input T8

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.2.1|T8 Terminal Mode|4049|0|7|0||1|Config|UINT|
|9.4.2.2|T8 Connection Type|4050|0|4|0||1|Config|UINT|
|9.4.2.3|T8 Temperature Sensor Type|4051|0|19|0||1|Config|UINT|
|9.4.2.4|T8 Offset|4052|-50.0|50.0|0.0|°C|1|Config|REAL|

##### 6.6.2.2.3 Input T12

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.3.1|T12 Terminal Mode|4053|0|7|0||1|Config|UINT|
|9.4.3.2|T12 Connection Type|4054|0|4|0||1|Config|UINT|
||T12 Temperature Sensor|||||||||
|9.4.3.3|Type|4055|0|19|0||1|Config|UINT|
|9.4.3.4|T12 Offset|4056|-50.0|50.0|0.0|°C|1|Config|REAL|

##### 6.6.2.2.4 Input T16

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.4.1|T16 Terminal Mode|2298|0|7|0||1|Config|UINT|
|9.4.4.2|T16 Connection Type|4058|0|4|0||1|Config|UINT|
||T16 Temperature Sensor|||||||||
|9.4.4.3|Type|4059|0|19|0||1|Config|UINT|
|9.4.4.4|T16 Offset|4060|-50.0|50.0|0.0|°C|1|Config|REAL|

##### 6.6.2.2.5 Input T20

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.5.1|T20 Terminal Mode|4017|0|7|0||1|Config|UINT|
|9.4.5.2|T20 Connection Type|4062|0|4|0||1|Config|UINT|
||T20 Temperature Sensor|||||||||
|9.4.5.3|Type|4063|0|19|0||1|Config|UINT|
|9.4.5.4|T20 Offset|4064|-50.0|50.0|0.0|°C|1|Config|REAL|

### 6.6.3 Voltage Measurement

This group and its subgroups appear only if a Voltage Measurement Option OC7V0 is included in the converter. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

#### 6.6.3.1 Voltage Measurement Status

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|9.3.1|X52 Voltage|4086|0.0|10000.0|0.0|V|0.1|Process|REAL|

<span id="page-77"></span>

![](_img/p0077-01.png){width=92px}

#### Application Guide

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.3.2|X52 Frequency|4087|-400.0|400.0|0.0|Hz|0.01|Process|REAL|
|9.3.3|X52 Phase Diff.|4088|-180.0|180.0|0.0|°|1|Process|REAL|
|9.3.4|X52 Voltage L1|4082|-10000.0|10000.0|0.0|V|0.1|Process|REAL|
|9.3.5|X52 Voltage L3|4083|-10000.0|10000.0|0.0|V|0.1|Process|REAL|
|9.3.6|X53 Voltage|4089|0.0|10000.0|0.0|V|0.1|Process|REAL|
|9.3.7|X53 Frequency|4090|-400.0|400.0|0.0|Hz|0.01|Process|REAL|
|9.3.8|X53 Phase Diff.|4091|-180.0|180.0|0.0|°|1|Process|REAL|
|9.3.9|X53 Voltage L1|4084|-10000.0|10000.0|0.0|V|0.1|Process|REAL|
|9.3.10|X53 Voltage L3|4085|-10000.0|10000.0|0.0|V|0.1|Process|REAL|

#### 6.6.3.2 Voltage Input X52

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.4.1|X52 Terminal Mode|4099|0|2|0||1|Config|UINT|
|9.4.2|X52 Terminal Voltage Range|4100|1.0|3.4e+38|1.0|V|0.1|Config|REAL|
|9.4.3|X52 Meas. Transformer Grid-<br>Side Voltage|4101|1.0|1e+05|1.0|V|0.1|Config|REAL|
|9.4.4|X52 Meas. Transformer<br>Converter-Side Voltage|4102|1.0|1000.0|1.0|V|0.1|Config|REAL|
|9.4.5|X52 Meas. Transformer<br>Phase Shift|4103|-180.0|180.0|0.0|°|1|Config|REAL|

#### 6.6.3.3 Voltage Input X53

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|9.5.1|X53 Terminal Mode|4104|0|2|0||1|Config|UINT|
|9.5.2|X53 Terminal Voltage Range|4105|1.0|3.4e+38|1.0|V|0.1|Config|REAL|
|9.5.3|X53 Meas. Transformer Grid-<br>Side Voltage|4106|1.0|1e+05|1.0|V|0.1|Config|REAL|
|9.5.4|X53 Meas. Transformer<br>Converter-Side Voltage|4107|1.0|1000.0|1.0|V|0.1|Config|REAL|
|9.5.5|X53 Meas. Transformer<br>Phase Shift|4108|-180.0|180.0|0.0|°|1|Config|REAL|

## 6.7 Connectivity

### 6.7.1 Integrated Communication

#### 6.7.1.1 Communication interfaces

##### 6.7.1.1.1 Host Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|10.2.1.1|Fully Qualified Domain<br>Name|7036|-|-|-||1|Config|STRING|

<span id="page-78"></span>

![](_img/p0078-02.png){width=92px}

##### 6.7.1.1.2 Ethernet Interface X0

### 6.7.1.1.2.1 IPv4 Settings

This is a menu screen for enabling IP configuration of the X0 interface. Check the available settings via the control panel or MyDrive® Insight.

**Note:** To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### 6.7.1.1.2.2 IPv4 Status

This is a menu screen containing information about the IP configuration of the X0 interface. Check the available information via the control panel or MyDrive® Insight.

##### 6.7.1.1.3 Ethernet Interface X1/X2 Settings

### 6.7.1.1.3.1 IPv4 Settings

This is a menu screen for enabling IP configuration of the X1/X2 interface. Check the available settings via the control panel or MyDrive® Insight.

**Note:** To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### 6.7.1.1.3.2 IPv4 Status

This is a menu screen containing information about the IP configuration of the X1/X2 interface. Check the available information via the control panel or MyDrive® Insight.

##### 6.7.1.1.4 Ethernet port X0

### 6.7.1.1.4.1

**X0 Settings**

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|10.2.4.2.5|Link configuration X0|7047|0|4|0||1|Config|USINT|

##### 6.7.1.1.5 Ethernet port X1

### 6.7.1.1.5.1 X1 Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|10.2.5.2.5|Link Configuration X1|7048|0|4|0||1|Config|USINT|

##### 6.7.1.1.6 Ethernet port X2

### 6.7.1.1.6.1 X2 Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|10.2.6.2.5|Link Configuration X1|7049|0|4|0||1|Config|USINT|

<span id="page-79"></span>

![](_img/p0079-02.png){width=92px}

##### 6.7.1.1.7 Port Mirroring

This is a menu screen for enabling and disabling the port-mirroring function for network troubleshooting with a network analyzer tool. Check the available configurations via the control panel or MyDrive® Insight.

#### 6.7.1.2 Protocols

##### 6.7.1.2.1 PROFINET®

### 6.7.1.2.1.1 Status

### 6.7.1.2.1.1.1 PROFINET® Report

This is the PROFINET® report screen showing active PROFINET® connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

### 6.7.1.2.1.2 Configuration

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|10.3.2.2.1|Name of Station|7080|-|-|-||1|Config|STRING|

### 6.7.1.2.1.3 Diagnosis

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|10.3.2.3.1|Diagnostic Fault|7081|0|1|1||1|Config|BOOL|
|10.3.2.3.2|Diagnostic Warning|7083|0|1|1||1|Config|BOOL|

##### 6.7.1.2.2 Modbus® TCP

### 6.7.1.2.2.1 Configuration

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|10.3.3.2.1|Persistent Storage|7061|0|1|0||1|Config|BOOL|
|10.3.3.2.3|Byte Order|7062|0|1|0||1|Config|USINT|
|10.3.3.2.4|Word Order|7063|0|1|1||1|Config|USINT|

##### 6.7.1.2.3 EtherNet/IP

### 6.7.1.2.3.1 Status

### 6.7.1.2.3.1.1 EtherNet/IP Report

This is the EtherNet/IP report screen showing active EtherNet/IP connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

##### 6.7.1.2.4 EtherCAT®

### 6.7.1.2.4.1 Status

### 6.7.1.2.4.1.1 EtherCAT Report

This is the EtherCAT report screen showing active EtherCAT connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

<span id="page-80"></span>

![](_img/p0080-01.png){width=92px}

#### Application Guide

### 6.7.1.2.4.2 Configuration

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|10.3.5.1|Device ID|7084|0|65535|0||1|Config|UINT|

##### 6.7.1.2.5 General Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**|**Data**|
|---|---|---|---|---|---|---|---|---|---|
|||||||||**Type **|**Type **|
|10.3.6.1|SNMP Agent|5907|0|1|1||1|Config|BOOL|

### 6.7.2 RS-485 Communication OC7F3

This group and its subgroups appear only if an RS-485 Communication Option OC7F3 is included in the drive. This menu appears as many times as there are these option boards in the system. Each menu and its parameters have the suffix of their option slot.

#### 6.7.2.1 RS-485 Settings

This is a menu screen for enabling RS-485 Communication settings. The configurable parameters are port address, baud rate, data frame settings, and line termination. These settings can be configured via the control panel or MyDrive® Insight.

#### 6.7.2.2 Modbus Settings

|**Index**|**Name**|**Num**|**Min**|**Max**|**Default**|**Unit**|**Reso**|**Handling**<br>**Type **|**Data**<br>**Type **|
|---|---|---|---|---|---|---|---|---|---|
|-|Persistent Storage|7061|0|1|0||1|Config|BOOL|
|-|Byte Order|7062|0|1|0||1|Config|USINT|
|-|Word Order|7063|0|1|1||1|Config|USINT|
