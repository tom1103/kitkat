# 5.13 Parameter Group 12- Ethernet

## 5.13.1 12-0* IP Settings

### 12-00 IP Address Assignment

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type: Uint8**|Change during operation: True|||

![](../_img/p0263-05.png){width=362px}

Select the method for assigning the IP address.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Manual|Set the IP address in parameter12-01 IP Address.|
|[1]|DHCP|Assign the IP address via DHCP server.|
|[2]|BOOTP|Assign the IP address via BOOTP server.|
|[3]|Disable||
|[10]|DCP|Assign the IP address via DCP server.|
|[20]|From node ID||

### 12-01 IP Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

Configure the IP address of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP, [2] BOOTP, or via DIP switches.

### 12-02 Subnet Mask

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

Configure the IP subnet mask of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP or [2] BOOTP.

### 12-03 Default Gateway

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

### 12-04 DHCP Server

|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|

<span id="page-264"></span>

|**Data ty**|**pe:**<br>OctStr[4]<br>**Change during operation:**|True|
|---|---|---|
||**NOTE:**A power cycle is necessary after setting the IP parameters manually.||

This parameter is read-only. It shows the IP address of the found DHCP or BOOTP server.

### 12-05 Lease Expires

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeDifferenceWithDateIndication|**Change during operation:**|True|

This parameter is read-only. It shows the lease time for the current DHCP-assigned IP address.

### 12-06 Name Servers

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

IP addresses of the domain name servers. Can be automatically assigned when using DHCP.

### 12-07 Domain Name

|**Default value:**|0|**Parameter type:**|Range, 0 - 48|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

Domain name of the attached network. Can be automatically assigned when using DHCP network.

### 12-09 Physical Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 17|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[17]|**Change during operation:**|True|

This parameter is read-only. It shows the physical (MAC) address of the option.

## 5.13.2 12-1* Ethernet Link Parameters

### 12-10 Link Status

|**Default value:**|[0] No link|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is read-only. It shows the link status of the Ethernet ports. Index [0] is used for port 1, and index [1] is used for port 2. For EtherCAT, index [0] is for the in-port, and index [1] is for the out-port.

<span id="page-265"></span>

|**Index**|**Description**|||
|---|---|---|---|
|[0]*|No link|||
|[1]|Link|||
|**2-11 Link Duration**<br>**Default value:**|Size related|**Parameter type:**|Readout, Array [2]|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeDifferenceWithDateIndication|**Change during operation:**|True|

### 12-11 Link Duration

Shows the duration of the present link on each port in dd:hh:mm:ss.

### 12-12 Auto Negotiation

|**Default value:**|[1] On|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Off|||
|[1]*|On|||
|**12-13 Link Speed**||||
|**Default value:**|[0] None|**Parameter type:**|Option, Array [2]|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, None is shown.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|None|||
|[1]|10 Mbps|||
|[2]|100 Mbps|||
|**12-14 Link Duplex**||||
|**Default value:**|[1] Full duplex|**Parameter type:**|Option, Array [2]|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

<span id="page-266"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Half duplex|||
|[1]*|Full duplex|||
|**12-18 Supervisor**|**MAC**|||
|**Default value:**|0|**Parameter type:**|Array [2]|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[6]|**Change during operation:**|True|

MAC addresses of currently active supervisors.

### 12-19 Supervisor IP Addr.

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

IP addresses of currently active supervisors.

## 5.13.3 12-2* Process Data

### 12-20 Control Instance

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 255|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is read-only. It shows the connection to the master.

- In Ethernet/IP: If no CIP connection is present, None is shown.

- In EtherCAT: If no connection is active, None is shown, otherwise it shows the active PDO.

### 12-21 Process Data Config Write

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|None|||
|[177]|Compressor start max speed [RPM]|||
|[178]|Compressor start max speed [Hz]|||
|[302]|Minimum reference|||
|[303]|Maximum reference|||
|[311]|Jog speed [Hz]|||
|[319]|Jog speed [RPM]|||
|[341]|Ramp 1 ramp up time|||

<span id="page-267"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[342]|Ramp 1 ramp down time|
|[351]|Ramp 2 ramp up time|
|[352]|Ramp 2 ramp down time|
|[380]|Jog/homing ramp time jog ramp time|
|[381]|Quick stop ramp time|
|[411]|Motor speed low limit [RPM]|
|[412]|Motor speed low limit [Hz]|
|[413]|Motor speed high limit [RPM]|
|[414]|Motor speed high limit [Hz]|
|[416]|Torque limit motor mode|
|[417]|Torque limit generator mode|
|[553]|Term. 29 high ref./feedb. value|
|[558]|Term. 33 high ref./feedb. value|
|[590]|Digital & relay bus control|
|[593]|Pulse out #27 bus control|
|[595]|Pulse out #29 bus control|
|[597]|Pulse out #30/6 bus control|
|[615]|Terminal 53 high ref./feedb. value|
|[625]|Terminal 54 high ref./feedb. value|
|[653]|Term 42 output bus ctrl|
|[663]|Terminal X30/8 bus control|
|[673]|Terminal X45/1 bus control|
|[683]|Terminal X45/3 bus control|
|[890]|Bus jog 1speed|
|[891]|Bus jog 2 speed|
|[894]|Bus feedback 1|
|[895]|Bus feedback 2|
|[896]|Bus feedback 3|
|[1444]|d-axis reference gain|
|[1680]|Fieldbus CTW 1|
|[1682]|Fieldbus REF 1|
|[1685]|FC port CTW 1|
|[1686]|FC port REF 1|

![](../_img/p0267-02.png){width=362px}

### 12-22 Process Data Config Read

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0267-05.png){width=701px}

<span id="page-268"></span>

|**Data type:**|Uint16|**Change during operation:**<br>True|
|---|---|---|
|**Option**|**Name**|**Description**|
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

![](../_img/p0268-02.png){width=702px}

<span id="page-269"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[1650]|External reference||
|[1652]|Feedback[unit]||
|[1653]|Digi pot reference||
|[1654]|Feedback 1 [unit]||
|[1655]|Feedback 2 [unit]||
|[1656]|Feedback 3 [unit]||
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
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||

![](../_img/p0269-02.png){width=701px}

<span id="page-270"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[1678]|Analog out X45/1 [mA]|
|[1679]|Analog out X45/3 [mA]|
|[1684]|Comm. option STW|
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

![](../_img/p0270-02.png){width=701px}

<span id="page-271"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[4589]|Cavitation [%]||
|[4901]|Autonomous status||
|[4902]|Autonomous capacitance value||
|[4911]|Baseline status||

![](../_img/p0271-02.png){width=362px}

### 12-27 Primary Master

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|False|

This parameter contains the valid IP addresses for the masters allowed to control this follower. If both indexes are set to 0.0.0.0, all masters have access.

### 12-28 Store Data Values

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter activates a function that stores all parameter values in the non-volatile memory (EEPROM) thus retaining parameter values at power-down. The parameter returns to [0] Off.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Store edit setup||
|[2]|Store all setups||

![](../_img/p0271-10.png){width=362px}

### 12-29 Store Always

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Activates a function that always stores received parameter data in the non-volatile memory (EEPROM).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|On||

## 5.13.4 12-3* EtherNet/IP

### 12-30 Warning Parameter

|**Default value:**<br>0|**Parameter type:**<br>Readout|
|---|---|

<span id="page-272"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type**|Uint32|**Change during operation:**|True|

This parameter is read-only. It shows the EtherNet/IP-specific 16-bit status word.

**Table 38: 16-Bit Status Word, EtherNet/IP**

|**Bit**|**Description**||
|---|---|---|
|0|Owned||
|1|Not used||
|2|Configured||
|3|Not used||
|4|Not used||
|5|Not used||
|6|Not used||
|7|Not used||
|8|Minor recoverable fault||
|9|Minor unrecoverable fault||
|10|Major recoverable fault||
|11|Major unrecoverable fault||
|12|Not used||
|13|Not used||
|14|Not used||
|15<br>**2-31 Net Reference**|Not used||
|**Default value:**<br>[0] Off|**Parameter type:**|Option|
|**Setup:**<br>2 setups|**Conversion index:**|–|
|**Data type:**<br>Uint8<br>hows the reference source in instance 21/71.|**Change during operation:**|True|
|**Option**<br>**Name**|**Description**||
|[0]*<br>Off|||
|[1]<br>On|||
|**2-32 Net Control**<br>**Default value:**<br>[0] Off|**Parameter type:**|Option|
|**Setup:**<br>2 setups|**Conversion index:**|–|
|**Data type:**<br>Uin8|**Change during operation:**|True|

### 12-31 Net Reference

#### Shows the reference source in instance 21/71.

### 12-32 Net Control

Shows the control source in instance 21/71.

<span id="page-273"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Off|||
|[1]|On|||
|**2-33 CIP Revision**<br>**Default value:**|Size related|**Parameter type:**|Readout, Array [2]|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

### 12-33 CIP Revision

This parameter is read-only. It shows the CIP version of the option software.

### 12-34 CIP Product Code

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is read-only. It shows the CIP product code.

### 12-35 EDS Parameter

|**Default value:**|0|**Parameter type:**|Readout, Array [1000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is used to configure the drive via DeviceNet and build the EDS-file.

### 12-37 COS Inhibit Timer

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Read-only change-of-state inhibit timer. If the option is configured for COS operation, this inhibit timer can be configured in the forward open telegram to prevent the continuously changing PCD data from generating extensive network traffic. The inhibit time is in ms. 0 = disabled.

### 12-38 COS Filter

|**Default value:**|0|**Parameter type:**|Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Change-of-state PCD filters. Sets up a filter mask for each word of process data when operating in COS mode. Single bits in the PCDs can be filtered in/out.

## 5.13.5 12-4* Modbus TCP

### 12-40 Status Parameter

|**Default value:**<br>0|**Parameter type:**<br>Readout|
|---|---|

<span id="page-274"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is read-only. It shows the Modbus TCP-specific 16-bit status word.

**Table 39: 16-Bit Status Word, Modbus TCP**

|**Bit**|**Description**|**Bit = [0]**|**Bit = [1]**|
|---|---|---|---|
|0|Link status port 1|Disconnected|Connected|
|1|Link status port 2|Disconnected|Connected|
|2|Link speed|0/10 Mbps|100 Mbps|
|3|Link duplex|Half|Full|
|4|Port 502 communication|No|Yes|
|5|UNUSED|–|–|
|6|Valid IP address|No|Yes|
|7|Modbus timeout (30 s)|No|Yes|
|8|Duplicate IP|No|Yes|
|9|Register 7 error|No|Yes|
|10|FTP server|Disabled|Enabled|
|11|HTTP server|Disabled|Enabled|
|12|SMTP server|Disabled|Enabled|
|13|Cable diagnosis|Disabled|Enabled|
|14|Auto crossover|Disabled|Enabled|
|15|IPMG|Disabled|Enabled|

### 12-41 Slave Message Count

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is read-only. It shows the number of Modbus messages received and processed by the follower drive.

### 12-42 Slave Exception Message Count

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is read-only. It shows the number of Modbus messages for which the follower has sent an exception response.

## 5.13.6 12-4* Fieldbus Extension

### 12-49 Ethernet Extended Status

|**Default value:**|0hex|**Parameter type:**|Array [8]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|

![](../_img/p0274-14.png){width=701px}

<span id="page-275"></span>

|**Data type:**<br>Uint32|**Change during operation:**|True|
|---|---|---|

This parameter provides extra information from Ethernet-based communication.

## 5.13.7 12-7* BACnet

### 12-70 BACnet Status

|**Default value:**|0hex|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the status of the BACnet IP option.

### 12-71 BACnet Datalink

|**Default value:**|[1] BACnet/IP|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select which interface BACnet/IP should use. If [0] All datalinks is selected, the BACnet/IP automatically detects which BACnet layer to use.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|All datalinks||
|[1]*|BACnet/IP||
|[2]|BACnet Ethernet||

![](../_img/p0275-11.png){width=362px}

### 12-72 BACnet UDP Port

|**Default value:**|47808|**Parameter type:**|Range, 1|- 65535|
|---|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|False||

Set the port number used for the UDP connection. The recommended port number is within the ranges 47808–47823 and 49152–65535.

### 12-75 BBMD IP Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

Set the IP address if the remote BBMD management device. If set to 0.0.0.0, the Foreign Device function is disabled.

### 12-76 BBMD Port

|**Default value:**|47808|**Parameter type:**|Range, 1|- 65535|
|---|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|True||

Set the port number of the BBMD management device that handles the broadcast messages.

<span id="page-276"></span>

### 12-77 BBMD Reg. Interval

|**Default value:**|10 s|**Parameter type:**|Range,|1 - 65535 s|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|False||

Sets the registration interval at which the drive re-registers itself in the remote BBMD. The interval is set in seconds.

### 12-78 Device ID Conflict Detection

|**Default value:**|0 min|**Parameter type:**|Range, 0 - 525600 min|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|70|
|**Data type:**|Uint32|**Change during operation:**|True|

Set the time in minutes that should pass between a device ID conflict and the logging of the conflict. If the parameter is set to 0, logging is disabled.

### 12-79 Message Counter

|**Default value:**|0|**Parameter type:**|Readout, Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|
|**Index**||**Description**||
|[0]||Total number of received and sent messages||
|[1]||Total number of received bus messages||
|[2]||Total number of sent messages||
|[3]||Total number of error messages||
|[4]||Total number of retired (timed out) messages||
|[5]||Total number of control word timeout error messages on an object.||

## 5.13.8 12-8* Other Ethernet Services

### 12-80 FTP Server

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0276-12.png){width=362px}

Enables/disables the built-in FTP server.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Disabled|Disable the built-in FTP server.||
|[1]|Enabled|Enable the built-in FTP server.||
|[2]|Enabled with TLS|||
|**2-81 HTTP Server**<br>**Default value:**|[0] Disabled|**Parameter type:**|Option|

### 12-81 HTTP Server

![](../_img/p0276-16.png){width=701px}

<span id="page-277"></span>

|**Setup:**|2 setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|
|Enables/disables th<br>**Option**|e built-in HTTP (web) server.<br>**Name**|**Description**||
|[0]*|Disabled|Disable the built-in HTTP (web|) server.|
|[1]|Enabled|Enable the built-in HTTP (web)|server.|
|**12-82 SMTP Serv**|**ice**|||
|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**<br>Enables/disables th<br>|Uint8<br>e built-in SMTP (e-mail) service on the option.<br>|**Change during operation:**<br>|True|
|**Option**|**Name**|**Description**||
|[0]*|Disabled|Disable the SMTP (e-mail) serv|ice on the option.|
|[1]|Enabled|Enable the SMTP (e-mail) servi|ce on the option.|
|**12-83 SNMP Age**|**nt**|||
|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|Use this parameter<br>**Option**|to either enable or disable the SNMP agent.<br>**Name**|**Description**||
|[0]|Disabled|Disable the SNMP agent.||
|[1]*|Enabled|Enable the SNMP agent.||
|**12-84 Address C**|**onflict Detection**|||
|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**<br>Use this parameter|Uint8<br>to detect and resolve IP address conflict.|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Disabled|||
|[1]*|Enabled|||
|**12-85 ACD Last C**|**onflict**|||
|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|**Setup:**|2 setups|**Comversion index:**|0|

<span id="page-278"></span>

|**Data type:**<br>he name of the IP a<br>**2-86 NTP Host S**|OctStr[35]<br>ddress causing the most recent address conflict.<br>**erver**|**Change during operation:**|True|
|---|---|---|---|
|**Default value:**|0|**Parameter type:**|Range, 0 - 48|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

The name of the IP address causing the most recent address conflict.

### 12-86 NTP Host Server

Enter the IPv4/IPv6 address, the FQDN, or the hostname of the NTP server.

### 12-87 SNTP Time Sync

|**Default value:**|60 min|**Parameter type:**|Range, 1 - 65535 min|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Synchronize the clock via NTP at a defined interval.

### 12-89 Transparent Socket Channel Port

|**Default value:**|4000|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Use this parameter for configuring the TCP port number for the transparent socket channel. Configuring the TCP port number enables transparent sending of FC telegrams on Ethernet via TCP. If the parameter is set to 0 (default value), the function is disabled.

## 5.13.9 12-9* Advanced Ethernet Services

### 12-90 Cable Diagnostics

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

**NOTE:** The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Disabled|||
|[1]|Enabled|||
|**2-91 MDI-X**<br>**Default value:**|[1] Enabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|

### 12-91 MDI-X

![](../_img/p0278-18.png){width=701px}

<span id="page-279"></span>

**NOTE:** Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

|**Option**||**Name**||**Description**|
|---|---|---|---|---|
|[0]||Disabled||Disables the automatic cross-over function.|
|[1]*<br>**2-92 IGMP Snoo**|**ping**|Enabled||Enables the automatic cross-over function.|
|**Default value:**|[1] Enabled||**Parameter type:**|Option|
|**Setup:**|2 setups||**Conversion index:**|–|
|**Data type:**|Uint8||**Change during oper**|**ation:**<br>True|

### 12-92 IGMP Snooping

Enabling the IGMP snooping function prevents flooding of the Ethernet protocol stack. Multicast packets are only forwarded to ports that are a member of the multicast group.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|The IGMP snooping function is disabled.|
|[1]*|Enabled|The IGMP snooping function is enabled.|

### 12-93 Cable Error Length

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

If cable diagnostics is enabled in parameter 12-90 Cable Diagnostic, the built-in switch is possible via time domain reflectometry (TDR). This is a measurement technique which detects common cabling problems such as open circuits, short circuits, and impedance mismatches or breaks in transmission cables. The distance from the option to the error is shown in meters with an accuracy of ±2 m (6.6 ft). The value 0 means no errors detected.

### 12-96 Port Config

|**Default value:**|[0] Disable|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disable||
|[1]|Mirror port 1 to 2||
|[2]|Mirror port 2 to 1||
|[10]|Port 1 disabled||
|[11]|Port 2 disabled||

![](../_img/p0279-14.png){width=701px}

<span id="page-280"></span>

### 12-97 QoS Priority

|**Default value:**|Size related|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|True|

Each index sets the DSCP value of different types of QoS prioritized messages.

### 12-98 Interface Counters

|**Default value:**|0|**Parameter type:**|Readout, Array [11]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

### 12-99 Media Counters

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.
