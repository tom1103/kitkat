# 5.12 Parameter Group 10- CAN Fieldbus

## 5.12.1 10-0* Common Settings

### 10-00 CAN Protocol

|**Default value:**|[1] DeviceNet|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

![](../_img/p0252-11.png){width=362px}

View the active CAN protocol.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|DeviceNet||

![](../_img/p0252-14.png){width=362px}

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

<span id="page-253"></span>

### 10-02 MAC ID

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 63|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the station address. Every station connected to the same network must have an unambiguous address.

### 10-05 Readout Transmit Error Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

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

## 5.12.2 10-1* DeviceNet

### 10-10 Process Data Type Selection

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the instance (telegram) for data transmission. The instances available depend on the setting of parameter 8-10 Control Word Profile. When parameter 8-10 Control Word Profile is set to [0] FC Profile, options [0] INSTANCE 100/150 and [1] INSTANCE 101/151 in this parameter are available. When parameter 8-10 Control Word Profile is set to [5] ODVA, options [2] INSTANCE 20/70 and [3] INSTANCE 21/71 in this parameter are available. Instances 100/150 and 101/151 are specific. Instances 20/70 and 21/71 are ODVA-specific AC motor profiles. For guidelines in telegram selection, refer to the VLT® DeciveNet MCA 104 Installation Guide.

**NOTE:** A change to this parameter is executed immediately.

<span id="page-254"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Instance 100/150|||
|[1]|Instance 101/151|||
|[2]|Instance 20/70|||
|[3]|Instance 21/71|||
|[6]<br>**0-11 Process Da**|Instance 102/152<br>**ta Config Write**|||
|**Default value:**|–|**Parameter type:**|Option, Array [4]|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

### 10-11 Process Data Config Write

Select the process write data for I/O Assembly Instances 101/151. Elements [2] and [3] of this array can be selected. Elements [0] and [1] of the array are fixed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[177]|Compressor start at max speed [RPM]||
|[178]|Compressor start at max speed [Hz]||
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[319]|Jog speed [RPM]||
|[341]|Ramp 1 ramp up time||
|[342]|Ramp 1 ramp down time||
|[351]|Ramp 2 ramp up time||
|[352]|Ramp 2 ramp down time||
|[380]|Jog ramp time||
|[381]|Quick stop ramp time||
|[411]|Motor speed low limit [RPM]||
|[412]|Motor speed low limit [Hz]||
|[413]|Motor speed high limit [RPM]||
|[414]|Motor speed high limit [Hz]||
|[416]|Torque limit motor mode||
|[417]|Torque limit generator mode||
|[553]|Term. 29 high ref./feedb. value||
|[558]|Term. 33 high ref./feedb. value||
|[590]|Digital & relay bus control||
|[593]|Pulse out #27 bus control||
|[595]|Pulse out #29 bus control||

![](../_img/p0254-05.png){width=702px}

<span id="page-255"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[597]|Pulse out #30/6 bus control|||
|[615]|Terminal 53 high ref./feedb. value|||
|[625]|Terminal 54 high ref./feedb. value|||
|[653]|Terminal 42 output bus control|||
|[663]|Terminal X30/8 output bus control|||
|[673]|Terminal X45/1 bus control|||
|[683]|Terminal X45/3 bus control|||
|[890]|Bus jog 1 speed|||
|[891]|Bus jog 2 speed|||
|[894]|Bus feedback 1|||
|[895]|Bus feedback 2|||
|[896]|Bus feedback 3|||
|[1444]|d-axis reference gain|||
|[1680]|Fieldbus CTW 1|||
|[1682]|Fieldbus REF 1|||
|[1685]|FC port CTW 1|||
|[1686]|FC port REF 1|||
|**0-12 Process Da**<br>**Default value:**|**ta Config Read**<br>–|**Parameter type:**|Option, Array [4]|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

### 10-12 Process Data Config Read

Select the process read data for I/O Assembly Instances 101/151. Elements [2] and [3] of this array can be selected. Elements [0] and [1] of the array are fixed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[15]|Readout: actual setup||
|[177]|Compressor start max speed [RPM]||
|[178]|Compressor start max speed [Hz]||
|[894]|Bus feedback 1||
|[895]|Bus feedback 2||
|[896]|Bus feedback 3||
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1444]|d-axis reference gain||
|[1500]|Operating hours||

![](../_img/p0255-05.png){width=701px}

<span id="page-256"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1501]|Running hours||
|[1502]|kWh counter||
|[1600]|Control word||
|[1601]|Reference [unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1605]|Main actual value [%]||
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
|[1622]|Torque [%]||
|[1623]|Motor shaft power [kW]||
|[1624]|Calibrated stator resistance||
|[1626]|Power filtered [kW]||
|[1627]|Power filtered [hp]||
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

![](../_img/p0256-02.png){width=701px}

<span id="page-257"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[1650]|External reference|
|[1652]|Feedback[unit]|
|[1653]|Digi pot reference|
|[1654]|Feedback 1 [unit]|
|[1655]|Feedback 2 [unit]|
|[1656]|Feedback 3 [unit]|
|[1660]|Digital input|
|[1661]|Terminal 53 switch setting|
|[1662]|Analog input 53|
|[1663]|Terminal 54 switch setting|
|[1664]|Analog input 54|
|[1665]|Analog output 42 [mA]|
|[1666]|Digital output [bin]|
|[1667]|Freq. input #29 [Hz]|
|[1668]|Freq. input #33 [Hz]|
|[1669]|Pulse output #27 [Hz]|
|[1670]|Pulse output #29 [Hz]|
|[1671]|Relay output [bin]|
|[1672]|Counter A|
|[1673]|Counter B|
|[1675]|Analog in X30/11|
|[1676]|Analog in X30/12|
|[1677]|Analog out X30/8 [mA]|
|[1678]|Analog out X45/1 [mA]|
|[1679]|Analog out X45/3 [mA]|
|[1684]|Comm. option STW|
|[1685]|FC port CTW 1|
|[1687]|Bus readout alarm/warning|
|[1689]|Configurable alarm/warning word|
|[1690]|Alarm word|
|[1691]|Alarm word 2|
|[1692]|Alarm word|
|[1693]|Alarm word 2|
|[1694]|Ext. status word|
|[1695]|Ext. status word 2|
|[1696]|Maintenance word|
|[1697]|Alarm word 3|

![](../_img/p0257-02.png){width=702px}

<span id="page-258"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[1698]|Warning word 3|
|[1699]|Ext. status word 3|
|[1830]|Analog input X42/1|
|[1831]|Analog input X42/3|
|[1832]|Analog input X42/5|
|[1833]|Analog out X42/7 [V]|
|[1834]|Analog out X42/9 [V]|
|[1835]|Analog out X42/11 [V]|
|[1836]|Analog input X48/2[mA]|
|[1837]|Temp. input X48/4|
|[1838]|Temp. input X48/7|
|[1839]|Temp. input X48/10|
|[1840]|Analog input X49/1|
|[1841]|Analog input X49/3|
|[1842]|Analog input X49/5|
|[1843]|Analog out X49/7|
|[1844]|Analog out X49/9|
|[1845]|Analog out X49/11|
|[1846]|X49 Digital output [bin]|
|[1847]|Last warning|
|[1848]|Last warning count|
|[1850]|Sensorless readout [unit]|
|[1860]|Digital input 2|
|[1866]|Actual switching frequency|
|[1867]|Alarm word 4|
|[1868]|Warning word 4|
|[2792]|% of total capacity|
|[2795]|Advanced cascade relay output [bin]|
|[2796]|Extended cascade relay output [bin]|
|[2969]|Flow|
|[3421]|PCD 1 read from MCO|
|[3422]|PCD 2 read from MCO|
|[3423]|PCD 3 read from MCO|
|[3424]|PCD 4 read from MCO|
|[3425]|PCD 5 read from MCO|
|[3426]|PCD 6 read from MCO|
|[3427]|PCD 7 read from MCO|

![](../_img/p0258-02.png){width=702px}

<span id="page-259"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3428]|PCD 8 read from MCO||
|[3429]|PCD 9 read from MCO||
|[3430]|PCD 10 read from MCO||
|[4037]|Motor current||
|[4038]|Motor power||
|[4039]|Motor torque||
|[4521]|Status||
|[4523]|Baseline failure||
|[4589]|Cavitation [%]||
|[4590]|Stator [%]||
|[4591]|Load [%]||
|[4592]|Sensor 1 [%]||
|[4593]|Sensor 1 [unit]||
|[4594]|Sensor 2 [%]||
|[4595]|Sensor 3 [unit]||
|[4596]|Sensor 3 [%]||
|[4597]|Sensor 3 [unit]||
|[4598]|Sensor 4 [%]||
|[4599]|Sensor 4 [unit]||
|[4901]|Autonomous status||
|[4902]|Autonomous capacitance status||
|[4911]|Baseline status||

![](../_img/p0259-03.png){width=362px}

### 10-13 Warning Parameter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View a DeviceNet-specific warning word. One bit is assigned to every warning. Refer to the _VLT® DeviceNet MCA 104 Installation Guide_ for further information.

**Table 37: Warning Bits**

|**Bit**|**Description**|
|---|---|
|0|Bus not active|
|1|Explicit connection timeout|
|2|I/O connection|
|3|Retry limit reached|
|4|Actual is not updated|
|5|CAN bus off|

<span id="page-260"></span>

**Table 37: Warning Bits - (continued)**

|**Bit**||**Description**||
|---|---|---|---|
|6||I/O send error||
|7||Initialization error||
|8||No bus supply||
|9||Bus off||
|10||Error passive||
|11||Error warning||
|12||Duplicate MAC ID error||
|13||RX queue overrun||
|14||TX queue overrun||
|15||CAN overrun||
|**10-14 Net Referen**|**ce**|||
|**Default value:**|[0] Off|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|Select the reference|source in instances 21/71 and 20/70.|||
|**Option**|**Name**|**Description**||
|[0]*|Off|||
|[1]|On|||
|**10-15 Net Control**||||
|**Default value:**|[0] Off|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|<br>Select the control so|urce in instances 21/71 and 20/70.|||
|**Option**|**Name**|**Description**||
|[0]*|Off|||
|[1]|On|||
|5.12.3**10-2* CO**|**S Filters**|||
|**10-20 COS Filter 1**||||
|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-261"></span>

Sets up the filter mask for the status word. When operating in COS (change-of-state), it is possible to filter out bits in the status word that should not be sent if they change.

### 10-21 COS Filter 2

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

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

## 5.12.4 10-3* Parameter Access

This parameter group provides access to indexed parameters and defines programming setup.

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

<span id="page-262"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Deactivates the non-volatile storage function.|
|[1]|Store edit setup|Stores all parameter values from the active setups in the non-<br>volatile memory. The selection returns to[0] Offwhen all values<br>have been stored.|
|[2]<br>**0-32 Devicenet**|Store all setups<br>**Revision**|Stores all parameter values for all setups in the non-volatile<br>memory. The selection returns to[0] Offwhen all parameter<br>values have been stored.|
|**Default value:**|0|**Parameter type:**<br>Readout, Array [2]|
|**Setup:**|All setups|**Conversion index:**<br>0|
|**Data type:**|Uint16|**Change during operation:**<br>True|

### 10-32 Devicenet Revision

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

<span id="page-263"></span>
