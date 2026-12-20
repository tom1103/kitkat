# 6.12 Parameter Group 10- CAN Fieldbus

## 6.12.1 10-0* Common Settings

### 10-00 CAN Protocol

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

The options available depend on the installed option card.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|CANopen||
|[1]|DeviceNet||

### 10-01 Baud Rate Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the fieldbus transmission speed. The selection must correspond to the transmission speed of the master and of the other fieldbus nodes.

|**Option**|**Name**|**Description**|
|---|---|---|
|[16]|10 Kbps||
|[17]|20 Kbps||
|[18]|50 Kbps||
|[19]|100 Kbps||
|[20]|125 Kbps||
|[21]|250 Kbps||
|[22]|500 Kbps||

### 10-02 MAC ID

|**Default value:**|Size related|**Parameter type:**|Range, 1 - 127 N/A|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the station address. Every station connected to the same network must have an unambiguous address.

### 10-05 Readout Transmit Error Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0371-16.png){width=720px}

<span id="page-372"></span>

View the number of CAN control transmission errors since the last power-up.

### 10-06 Readout Receive Error Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

View the number of CAN control receipt errors since the last power-up.

### 10-07 Readout Bus Off Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

View the number of fieldbus off events since the last power-up.

## 6.12.2 10-1* DeviceNet

### 10-10 Process Data Type Selection

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the instance (telegram) for data transmission. The instances available depend on the setting of parameter 8-10 Control Word Profile. When parameter 8-10 Control Word Profile is set to [0] FC Profile, options [0] INSTANCE 100/150 and [1] INSTANCE 101/151 in this parameter are available. When parameter 8-10 Control Word Profile is set to [5] ODVA, options [2] INSTANCE 20/70 and [3] INSTANCE 21/71 in this parameter are available. Instances 100/150 and 101/151 are specific. Instances 20/70 and 21/71 are ODVA-specific AC motor profiles. For guidelines in telegram selection, refer to the VLT® DeciveNet MCA 104 Installation Guide.

NOTE: A change to this parameter is executed immediately.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Instance 100/150||
|[1]|Instance 101/151||
|[2]|Instance 20/70||
|[3]|Instance 21/71||
|[6]|Instance 102/152||

### 10-11 Process Data Config Write

|**Default value:**|–|**Parameter type:**|Option, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-373"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[109]|Mode of operation||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[312]|Catch up/slow down value||
|[319]|Jog speed [RPM]||
|[321]|Touch target||
|[322]|Master scale numerator||
|[323]|Master scale denominator||
|[326]|Master Offset||
|[328]|Master offset speed ref||
|[330]|Min. speed ramp time||
|[341]|Ramp 1 ramp up time||
|[342]|Ramp 1 ramp down time||
|[351]|Ramp 2 ramp up time||
|[352]|Ramp 2 ramp down time||
|[361]|Ramp 3 ramp up time||
|[362]|Ramp 3 ramp down time||
|[380]|Jog/homing ramp time jog ramp time||
|[381]|Quick stop ramp time||
|[411]|Motor speed low limit [RPM]||
|[412]|Motor speed low limit [Hz]||
|[413]|Motor speed high limit [RPM]||
|[414]|Motor speed high limit [Hz]||
|[416]|Torque limit motor mode||
|[417]|Torque limit generator mode||
|[482]|Power limit motor mode||
|[483]|Power limit generator mode||
|[491]|Positive speed limit [RPM]||
|[492]|Positive speed limit [Hz]||
|[493]|Negative speed limit [RPM]||
|[494]|Negative speed limit [Hz]||
|[495]|Positive torque limit||
|[496]|Negative torque limit||

![](../_img/p0373-02.png){width=720px}

<span id="page-374"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[553]|Term. 29 high ref./feedb. value||
|[558]|Term. 33 high ref./feedb. value||
|[590]|Digital & relay bus control||
|[593]|Pulse out #27 bus control||
|[595]|Pulse out #29 bus control||
|[597]|Pulse out #30/6 bus control||
|[615]|Terminal 53 high ref./feedb. value||
|[625]|Terminal 54 high ref./feedb. value||
|[653]|Term 42 output bus ctrl||
|[663]|Terminal X30/8 bus control||
|[673]|Terminal X45/1 bus control||
|[683]|Terminal X45/3 bus control||
|[702]|Speed PID proportional gain||
|[703]|Speed PID integral time||
|[708]|Speed PID feed forward factor||
|[748]|PCD feed forward||
|[890]|Bus jog 1 speed||
|[891]|Bus jog 2 speed||
|[1444]|d-axis reference gain||
|[1680]|Fieldbus CTW 1||
|[1681]|Fieldbus sync. REF||
|[1682]|Fieldbus REF 1||
|[1683]|Fieldbus pos. REF||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.0X or newer.|
|[1685]|FC port CTW 1||
|[1686]|FC port REF 1||
|[1688]|Fieldbus torque FF.||
|[1728]|SSI status bits||
|[1740]|Fieldbus sync. delta||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[1741]|Fieldbus profile velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1742]|Fieldbus velocity FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|

![](../_img/p0374-02.png){width=701px}

<span id="page-375"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1743]|Fieldbus acceleration FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1744]|Fieldbus target velocity|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1782]|Home position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1783]|Homing speed||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1788]|Master home position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1797]|Number of CAM cycles|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|10-12 Process Da|ta Config Read||
|**Default value:**|Size related|**Parameter type:**<br>Option, Array [4]|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint16|**Chagne during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|None||
|[15]|Readout: actual setup||
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1444]|d-axis reference gain||
|[1472]|Legacy alarm word||
|[1473]|Legacy warning word||
|[1474]|Leg. ext. status word||
|[1500]|Operating hours||
|[1501]|Running hours||
|[1502]|kWh counter||
|[1583]|Motor Ud|View the motor voltage on the d-axis. The value is a calculated|
|||<br>value used for controlling the motor.|

![](../_img/p0375-02.png){width=720px}

<span id="page-376"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1584]|Motor Uq|View the motor voltage on the q-axis. The value is a calculated<br>value used for controlling the motor.|
|[1585]|Motor Id|View the motor d-axis current measured as a mean value, IRMS.|
|[1586]|Motor Iq|View the motor q-axis current measured as a mean value, IRMS.|
|[1600]|Control word||
|[1601]|Reference [unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1605]|Main actual value [%]||
|[1606]|Actual position||
|[1607]|Target position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[1608]|Position error||
|[1609]|Custom readout||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||
|[1613]|Frequency||
|[1614]|Motor current||
|[1615]|Frequency [%]||
|[1616]|Torque [Nm]||
|[1617]|Speed [RPM]||
|[1618]|Motor thermal||
|[1619]|Thermistor sensor temperature||
|[1620]|Motor angle||
|[1621]|Torque [%] high res.||
|[1622]|Torque [%]||
|[1623]|Motor shaft power [kW]||
|[1624]|Calibrated stator resistance||
|[1625]|Torque [Nm] high||
|[1628]|Angle error||
|[1630]|DC link voltage||
|[1632]|Brake energy /s||
|[1633]|Brake energy average||
|[1634]|Heatsink temp.||
|[1635]|Inverter thermal||

![](../_img/p0376-02.png){width=701px}

<span id="page-377"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1638]|SL controller state||
|[1639]|Control card temp.||
|[1642]|Service log counter||
|[1644]|Speed error [RPM]||
|[1645]|Motor phase U current||
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|External reference||
|[1651]|Pulse reference||
|[1652]|Feedback[Unit]||
|[1653]|Digi pot reference||
|[1657]|Feedback [RPM]||
|[1660]|Digital input||
|[1661]|Terminal 53 switch setting||
|[1662]|Analog input 53||
|[1663]|Terminal 54 switch setting||
|[1664]|Analog input 54||
|[1665]|Analog output 42 [mA]||
|[1666]|Digital output [bin]||
|[1667]|Freq. input #29 [Hz]||
|[1668]|Freq. input #33 [Hz]||
|[1669]|Pulse output #27 [Hz]||
|[1670]|Pulse output #29 [Hz]||
|[1671]|Relay output [bin]||
|[1672]|Counter A||
|[1673]|Counter B||
|[1674]|Prec. stop counter||
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1678]|Analog out X45/1 [mA]||
|[1679]|Analog out X45/3 [mA]||
|[1684]|Comm. option STW||
|[1687]|Bus readout alarm/warning||
|[1689]|Configurable alarm/warning word||
|[1690]|Alarm word||

<span id="page-378"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1691]|Alarm word 2||
|[1692]|Warning word||
|[1693]|Warning word 2||
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1696]|Maintenance word||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Ext. status word 3||
|[1728]|SSI status bits||
|[1766]|SSI status||
|[1767]|Raw inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abs. pos. high||
|[1804]|Mech brake count||
|[1820]|Commanded position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1821]|Master position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1823]|Virtual master pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1824]|Marker pos. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1825]|Latched actual pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1826]|Actual velocity [pu/s]||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1827]|Safe opt. est. speed||
|[1828]|Safe opt. meas. speed||
|[1829]|Safe opt. speed error||
|[1836]|Analog input X48/2 [mA]||
|[1837]|Temp. input X48/4||

![](../_img/p0378-02.png){width=701px}

<span id="page-379"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1838]|Temp. input X48/7||
|[1839]|Temp. input X48/10||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog input X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 digital output [bin]||
|[1847]|Last warning||
|[1848]|Last warning count||
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|[1864]|Power based speed limit||
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1889]|Mode of operation display||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1898]|Expected time to ramp down||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[1899]|Speed PID torque FF. [Nm]||
|[3421]|PCD 1 read from MCO||
|[3422]|PCD 2 read from MCO||
|[3423]|PCD 3 read from MCO||
|[3424]|PCD 4 read from MCO||
|[3425]|PCD 5 read from MCO||
|[3426]|PCD 6 read from MCO||
|[3427]|PCD 7 read from MCO||
|[3428]|PCD 8 read from MCO||
|[3429]|PCD 9 read from MCO||
|[3430]|PCD 10 read from MCO||
|[3440]|Digital inputs||
|[3441]|Digital outputs||
|[3450]|Actual position||

![](../_img/p0379-02.png){width=720px}

<span id="page-380"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3451]|Commanded position||
|[3452]|Actual master position||
|[3453]|Slave index position||
|[3454]|Master index position||
|[3455]|Curve position||
|[3456]|Track error||
|[3457]|Synchronizing error||
|[3458]|Actual velocity||
|[3459]|Actual master velocity||
|[3460]|Synchronizing status||
|[3461]|Axis status||
|[3462]|Program status||
|[3464]|MCO 302 status||
|[3465]|MCO 302 control||
|[3466]|SPI error counter||
|[3470]|MCO alarm word 1||
|[3471]|MCO alarm word 2||
|[4027]|Back EMF voltage||
|[4029]|B-EMF protection log readout||
|[4030]|Acc. delta speed||
|[4031]|Acc. delta time||
|[4032]|Dec. delta speed||
|[4033]|Dec. delta time||
|[4034]|Error code||
|[4035]|DS402 Qstop||
|[4036]|DS402 actual current||
|[4037]|Motor current||
|[4038]|Motor power||
|[4039]|Motor torque||
|[4280]|Safe option status||
|[4281]|Safe option status 2||
|[4282]|Safe control word||
|[4283]|Safe status word||
|[4285]|Active safe func.||
|[4287]|Time until manual reset||
|[4521]|Status||
|[4523]|Baseline failure||

<span id="page-381"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4589]|Cavitation [%]||
|[4590]|Stator [%]||
|[4591]|Load [%]||
|[4592]|Sensor 1 [%]||
|[4593]|Sensor 1 [unit]||
|[4594]|Sensor 2 [%]||
|[4595]|Sensor 2 [unit]||
|[4596]|Sensor 3 [%]||
|[4597]|Sensor 3 [unit]||
|[4598]|Sensor 4 [%]||
|[4599]|Sensor 4 [unit]||
|[4901]|Autonomous status||
|[4902]|Autonomous capacitance value||
|[4911]|Baseline status||

### 10-13 Warning Parameter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View a DeviceNet-specific warning word. One bit is assigned to every warning. Refer to the _VLT® DeviceNet MCA 104 Installation Guide_ for further information.

**Table 42: Warning Bits**

|**Bit**|**Description**|
|---|---|
|0|Bus not active|
|1|Explicit connection timeout|
|2|I/O connection|
|3|Retry limit reached|
|4|Actual is not updated|
|5|CAN bus off|
|6|I/O send error|
|7|Initialization error|
|8|No bus supply|
|9|Bus off|
|10|Error passive|
|11|Error warning|
|12|Duplicate MAC ID error|
|13|RX queue overrun|

<span id="page-382"></span>

**Table 42: Warning Bits -** (continued)

|**Bit**|**Description**|
|---|---|
|14|TX queue overrun|
|15|CAN overrun|

### 10-14 Net Reference

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the reference source in instances 21/71 and 20/70.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Off|||
|[1]<br>0-15 Net Control|On|||
|**Default value:**|[0] Off|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 10-15 Net Control

Select the control source in instances 21/71 and 20/70.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|On||

## 6.12.3 10-2* COS Filters

### 10-20 COS Filter 1

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Sets up the filter mask for the status word. When operating in COS (change-of-state), it is possible to filter out bits in the status word that should not be sent if they change.

### 10-21 COS Filter 2

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-383"></span>

Sets up the filter mask for the main actual value. When operating in COS (change-of-state), it is possible to filter out bits in the main actual value that should not be sent if they change.

### 10-22 COS Filter 3

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Sets up the filter mask for PCD 3. When operating in COS (change-of-state), it is possible to filter out bits in PCD 3 that should not be sent if they change.

### 10-23 COS Filter 4

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Sets up the filter mask for PCD 4. When operating in COS (change-of-state), it is possible to filter out bits in PCD 4 that should not be sent if they change.

## 6.12.4 10-3* Parameter Access

### 10-30 Array Index

|**Default value:**|0|**Parameter type:**|Range, 0 - 255|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

View array parameters. This parameter is only valid when a VLT® DeviceNet MCA 104 is installed.

### 10-31 Store Data Value

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is used to activate a function that stores all parameter values in the non-volatile memory. The changed parameter values are retained at power-down.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Deactivates the non-volatile storage function.|
|[1]|Store all setups|Stores all parameter values from the active setups in the non-<br>volatile memory. The selection returns to[0] Offwhen all values<br>have been stored.|
|[2]|Store all setups|Stores all parameter values for all setups in the non-volatile<br>memory. The selection returns to[0] Offwhen all parameter<br>values have been stored.|

<span id="page-384"></span>

### 10-32 Devicenet Revision

|**Default value:**|0|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

The DeviceNet revision number. This parameter is used for EDS file creation.

### 10-33 Store Always

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data value:**|Uint8|**Change during operation:**|True|

This parameter is used to select whether parameter data received via the DeviceNet option should always be stored in non-volatile memory.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Deactivates non-volatile storage of data.|
|[1]|On|Stores parameter data received via VLT® DeviceNet MCA 104 in|
|||EEPROM non-volatile memory as default.|

### 10-34 DeviceNet Product Code

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Use this parameter for reading out the actual DeviceNet product code.

### 10-39 Devicenet F Parameters

|**Default value:**|0|**Parameter type:**|Readout, Array [1000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Use this parameter to configure the drive via DeviceNet and build the EDS file.

## 6.12.5 10-5* CANopen

### 10-50 Process Data Config Write

|**Default value:**|–|**Parameter type:**|Option, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

Only elements [2] and [3] of this array can be selected. [0] and [1] are fixed.

<span id="page-385"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[109]|Mode of operation||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.8X or newer.|
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[312]|Catch up/slow down value||
|[319]|Jog speed [RPM]||
|[321]|Touch target||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.0X or newer.|
|[322]|Master scale numerator||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[323]|Master scale denominator||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.X11X or newer.|
|[326]|Master Offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[328]|Master offset speed ref||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[330]|Min. speed ramp time||
|[341]|Ramp 1 ramp up time||
|[342]|Ramp 1 ramp down time||
|[351]|Ramp 2 ramp up time||
|[352]|Ramp 2 ramp down time||
|[361]|Ramp 3 ramp up time||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.7X or newer.|
|[362]|Ramp 3 ramp down time||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[380]|Jog/homing ramp time jog ramp time||
|[381]|Quick stop ramp time||
|[411]|Motor speed low limit [RPM]||
|[412]|Motor speed low limit [Hz]||

![](../_img/p0385-02.png){width=720px}

<span id="page-386"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[413]|Motor speed high limit [RPM]||
|[414]|Motor speed high limit [Hz]||
|[416]|Torque limit motor mode||
|[417]|Torque limit generator mode||
|[482]|Power limit motor mode||
|[483]|Power limit generator mode||
|[491]|Positive speed limit [RPM]||
|[492]|Positive speed limit [Hz]||
|[493]|Negative speed limit [RPM]||
|[494]|Negative speed limit [Hz]||
|[495]|Positive torque limit||
|[496]|Negative torque limit||
|[553]|Term. 29 high ref./feedb. value||
|[558]|Term. 33 high ref./feedb. value||
|[590]|Digital & relay bus control||
|[593]|Pulse out #27 bus control||
|[595]|Pulse out #29 bus control||
|[597]|Pulse out #30/6 bus control||
|[615]|Terminal 53 high ref./feedb. value||
|[625]|Terminal 54 high ref./feedb. value||
|[653]|Term 42 output bus ctrl||
|[663]|Terminal X30/8 bus control||
|[673]|Terminal X45/1 bus control||
|[683]|Terminal X45/3 bus control||
|[702]|Speed PID proportional gain||
|[703]|Speed PID integral time||
|[708]|Speed PID feed forward factor||
|[748]|PCD feed forward||
|[890]|Bus jog 1 speed||
|[891]|Bus jog 2 speed||
|[1680]|Fieldbus CTW 1||
|[1681]|Fieldbus sync. REF||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.3X or newer.|
|[1682]|Fieldbus REF 1||

<span id="page-387"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1683]|Fieldbus pos. REF||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[1685]|FC port CTW 1||
|[1686]|FC port REF 1||
|[1688]|Fieldbus torque FF.||
|[1728]|SSI status bits||
|[1740]|Fieldbus sync. delta||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[1741]|Fieldbus profile velocity|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1742]|Fieldbus velocity FF.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1743]|Fieldbus acceleration FF.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1744]|Fieldbus target velocity|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1782]|Home position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1783]|Homing speed|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1788]|Master home position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1797]|Number of CAM cycles||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|10-51 Process Da|ta Config Read||
|**Default value:**|–|**Parameter type:**<br>Option, Array [8]|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint16|**Change during operation:**<br>True|

![](../_img/p0387-02.png){width=720px}

<span id="page-388"></span>

Only elements [2] and [3] of this array can be selected. [0] and [1] are fixed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[15]|Readout: actual setup||
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1444]|d-axis reference gain||
|[1472]|Legacy alarm word||
|[1473]|Legacy warning word||
|[1474]|Leg. ext. status word||
|[1500]|Operating hours||
|[1501]|Running hours||
|[1502]|kWh counter||
|[1583]|Motor Ud|View the motor voltage on the d-axis. The value is a calculated<br>value for controlling the motor.|
|[1584]|Motor Uq|View the motor voltage on the q-axis. The value is a calculated<br>value for controlling the motor.|
|[1585]|Motor Id|View the motor d-axis current measured as a mean value, IRMS.|
|[1586]|Motor Iq|View the motor q-axis current measured as a mean value, IRMS.|
|[1600]|Control word||
|[1601]|Reference [unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1605]|Main actual value [%]||
|[1606]|Actual position||
|[1607]|Target position||
|[1608]|Position error||
|[1609]|Custom readout||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||
|[1613]|Frequency||
|[1614]|Motor current||
|[1615]|Frequency [%]||
|[1616]|Torque [Nm]||
|[1617]|Speed [RPM]||
|[1618]|Motor thermal||

![](../_img/p0388-03.png){width=701px}

<span id="page-389"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1619]|Thermistor sensor temperature||
|[1620]|Motor angle||
|[1621]|Torque [%] high res.||
|[1622]|Torque [%]||
|[1623]|Motor shaft power [kW]||
|[1624]|Calibrated stator resistance||
|[1625]|Torque [Nm] high||
|[1628]|Angle error||
|[1630]|DC link voltage||
|[1632]|Brake energy /s||
|[1633]|Brake energy average||
|[1634]|Heatsink temp.||
|[1635]|Inverter thermal||
|[1638]|SL controller state||
|[1639]|Control card temp.||
|[1642]|Service log counter||
|[1644]|Speed error [RPM]||
|[1645]|Motor phase U current||
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|External reference||
|[1651]|Pulse reference||
|[1652]|Feedback[Unit]||
|[1653]|Digi pot reference||
|[1657]|Feedback [RPM]||
|[1660]|Digital input||
|[1661]|Terminal 53 switch setting||
|[1662]|Analog input 53||
|[1663]|Terminal 54 switch setting||
|[1664]|Analog input 54||
|[1665]|Analog output 42 [mA]||
|[1666]|Digital output [bin]||
|[1667]|Freq. input #29 [Hz]||
|[1668]|Freq. input #33 [Hz]||
|[1669]|Pulse output #27 [Hz]||
|[1670]|Pulse output #29 [Hz]||

<span id="page-390"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1671]|Relay output [bin]||
|[1672]|Counter A||
|[1673]|Counter B||
|[1674]|Prec. stop counter||
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1678]|Analog out X45/1 [mA]||
|[1679]|Analog out X45/3 [mA]||
|[1684]|Comm. option STW||
|[1687]|Bus readout alarm/warning||
|[1689]|Configurable alarm/warning word||
|[1690]|Alarm word||
|[1691]|Alarm word 2||
|[1692]|Warning word||
|[1693]|Warning word 2||
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1696]|Maintenance word||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Extended status word 3||
|[1728]|SSI status bits||
|[1766]|SSI status||
|[1767]|Raw inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abs. pos. high||
|[1804]|Mech brake count||
|[1820]|Commanded position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1821]|Master position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1823]|Virtual master pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|

![](../_img/p0390-02.png){width=701px}

<span id="page-391"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1824]|Marker pos. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1825]|Latched actual pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1826]|Actual velocity [pu/s]||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.8X or newer.|
|[1827]|Safe opt. est. speed||
|[1828]|Safe opt. meas. speed||
|[1829]|Safe opt. speed error||
|[1836]|Analog input X48/2 [mA]||
|[1837]|Temp. input X48/4||
|[1838]|Temp. input X48/7||
|[1839]|Temp. input X48/10||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog input X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 digital output [bin]||
|[1847]|Last warning||
|[1848]|Last warning counter||
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|[1864]|Power based speed limit||
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1889]|Mode of operation display|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1898]|Expected time to ramp down|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[1899]|Speed PID torque FF. [Nm]||

![](../_img/p0391-02.png){width=720px}

<span id="page-392"></span>
