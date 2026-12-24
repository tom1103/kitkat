# 5.2 Parameter Group 12- Ethernet

## 5.2.1 12-0* IP Settings

### 12-00 IP Address Assignment

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type: Uint8**|Change during operation: True|||

Select the method for assigning the IP address.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Manual|Set the IP address in parameter12-01 IP Address.|
|[1]|DHCP|Assign the IP address via DHCP server.|
|[2]|BOOTP|Assign the IP address via BOOTP server.|
|[3]|Disable|NOTE: This option is only available in FC 102 and FC 202.|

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
|**Setup:**|1 setup<sup>(1)(1)</sup>|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

_1) VLT® AQUA Drive FC 202 has 2 setups._

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

<span id="page-83"></span>

### 12-04 DHCP Server

|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

NOTE: This parameter is only available for VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

NOTE: A power cycle is necessary after setting the IP parameters manually.

This parameter is read-only. It shows the IP address of the found DHCP or BOOTP server.

### 12-05 Lease Expires

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeDifferenceWithDateIndication|**Change during operation:**|True|

NOTE: This parameter is only available for VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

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

### 12-08 Host Name

|**Default value:**|0|**Parameter type:**|Range, 0 - 48|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

NOTE: The display of the drive only shows the 1st 19 characters, but the remaining characters are stored in the drive.

<span id="page-84"></span>

Logical (given) name of the option.

### 12-09 Physical Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 17|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[17]|**Change during operation:**|True|

This parameter is read-only. It shows the physical (MAC) address of the option.

## 5.2.2 12-1* Ethernet Link Parameters

The following applies for the whole parameter group:

- Index [0] is used for port 1, and index [1] is used for port 2.

- For EtherCat, index [0] is for the in-port, and index [1] is for the out-port.

### 12-10 Link Status

|**Default value:**|[0] No link|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is read-only. It shows the link status of the Ethernet ports. Index [0] is used for port 1, and index [1] is used for port 2. For EtherCAT, index [0] is for the in-port, and index [1] is for the out-port.

|**Index**|**Description**|
|---|---|
|[0]*|No link|
|[1]|Link|

### 12-11 Link Duration

|**Default value:**|Size related|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeDifferenceWithDateIndication|**Change during operation:**|True|

Shows the duration of the present link on each port in dd:hh:mm:ss.

### 12-12 Auto Negotiation

|**Default value:**|[1] On<sup>(1)(1)</sup>|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) VLT® AutomationDrive FC 301/FC 302 has no default value._

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

<span id="page-85"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[1]*|On||

### 12-13 Link Speed

|**Default value:**|[0] None<sup>(1)(1)</sup>|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) VLT® AutomationDrive F 301/FC 302 has not default value._

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, [0] None is shown.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|10 Mbps||
|[2]|100 Mbps||

### 12-14 Link Duplex

|**Default value:**|[1] Full duplex<sup>(1)(1)</sup>|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) VLT® AutomationDrive FC 301/FC 302 does not have a default value._

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Half duplex||
|[1]*|Full duplex||

### 12-18 Supervisor MAC

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[6]|**Change during operation:**|True|

MAC addresses of currently active supervisors.

### 12-19 Supervisor IP Addr.

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

IP addresses of currently active supervisors.

<span id="page-86"></span>

## 5.2.3 12-2* Process Data

### 12-20 Control Instance

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 255|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is read-only. It shows the connection to the master.

- In Ethernet/IP: If no CIP connection is present, None is shown.

- In EtherCAT: If no connection is active, None is shown, otherwise it shows the active PDO.

### 12-21 Process Data Config Write

|**Default value:**|–|**Parameter type:**<br>Option, Array [20]|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint16|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|None||
|[177]|Compressor start max speed [RPM]||
|||NOTE: This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[178]|Compressor start max speed [Hz]||
|||NOTE: This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[319]|Jog speed [RPM]||
|[341]|Ramp 1 ramp up time||
|[342]|Ramp 1 ramp down time||
|[351]|Ramp 2 ramp up time||
|[352]|Ramp 2 ramp down time||
|[380]|Jog/homing ramp time jog ramp time||
|[381]|Quick stop ramp time||
|[411]|Motor speed low limit [RPM]||
|[412]|Motor speed low limit [Hz]||
|[413]|Motor speed high limit [RPM]||
|[414]|Motor speed high limit [Hz]||
|[416]|Torque limit motor mode||
|[417]|Torque limit generator mode||
|[553]|Term. 29 high ref./feedb. value||

<span id="page-87"></span>

|**Option**|**Name**|**Description**|||
|---|---|---|---|---|
|[558]|Term. 33 high ref./feedb. value||||
|[590]|Digital & relay bus control||||
|[593]|Pulse out #27 bus control||||
|[595]|Pulse out #29 bus control||||
|[597]|Pulse out #30/6 bus control||||
|[615]|Terminal 53 high ref./feedb. value||||
|[625]|Terminal 54 high ref./feedb. value||||
|[653]|Term 42 output bus ctrl||||
|[663]|Terminal X30/8 bus control||||
|[673]|Terminal X45/1 bus control||||
|[683]|Terminal X45/3 bus control||||
|[702]|Speed PID proportional gain||NOTE: This option is only available in FC 302.||
|[703]|Speed PID integral time||NOTE: This option is only available in FC 302.||
|[704]|Speed PID feed forward factor||NOTE: This option is only available in FC 302.||
|[748]|PCD feed forward||NOTE: This option is only available in FC 302.||
|[890]|Bus jog 1speed||||
|[891]|Bus jog 2 speed||||
|[894]|Bus feedback 1||||
|[895]|Bus feedback 2||||
|[896]|Bus feedback 3||||
|[1444]|d-axis reference gain||||
|[1680]|Fieldbus CTW 1||||
|[1682]|Fieldbus REF 1||||
|[1685]|FC port CTW 1||||
|[1686]|FC port REF 1||||
|[1728]|SSI status bits||NOTE: This option is only available in FC 302.||

### 12-22 Process Data Config Read

|**Default value:**|–|**Parameter type:**||Option, Array [20]|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**||–|
|**Data type:**|Uint16|**Change during operation:**||True|

<span id="page-88"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[15]|Readout: actual setup||
|[177]|Compressor start max speed [RPM]|NOTE: This option is only available in FC 102 and FC 202.|
|[178]|Compressor start max speed [Hz]||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[894]|Bus feedback 1||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[895]|Bus feedback 2||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[896]|Bus feedback 3|NOTE: This option is only available in FC 102 and FC 202.|
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1444]|d-axis reference gain||
|[1472]|Legacy alarm word||
|||NOTE: This option is only available in FC 302.|
|[1473]|Legacy warning word|NOTE: This option is only available in FC 302.|
|[1474]|Leg. ext. status word|NOTE: This option is only available in FC 302.|
|[1500]|Operating hours||
|[1501]|Running hours||
|[1502]|kWh counter||
|[1583]|Motor Ud||
|||NOTE: This option is only available in FC 302.|
|[1584]|Motor Uq||
|||NOTE: This option is only available in FC 302.|
|[1585]|Motor Id||
|||NOTE: This option is only available in FC 302.|
|[1586]|Motor I||
||q|NOTE: This option is only available in FC 302.|
|[1600]|Control word||
|[1601]|Reference [unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1605]|Main actual value [%]||

![](../_img/p0088-02.png){width=701px}

<span id="page-89"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1606]|Actual position||
|||NOTE: This option is only available in FC 302.|
|[1608]|Position error||
|||NOTE: This option is only available in FC 302.|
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
|[1625]|Torque [Nm]||
|||NOTE: This option is only available in FC 302.|
|[1626]|Power filtered [kW]||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[1627]|Power filtered [hp]||
|||NOTE: This option is only available in FC 102 and FC 202.|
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

![](../_img/p0089-02.png){width=720px}

<span id="page-90"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|External reference||
|[1651]|Pulse reference||
|||NOTE: This option is only available in FC 302.|
|[1652]|Feedback[unit]||
|[1653]|Digi pot reference||
|[1654]|Feedback 1 [unit]||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[1655]|Feedback 2 [unit]||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[1656]|Feedback 3 [unit]||
|||NOTE: This option is only available in FC 102 and FC 202.|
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
|[1674]|Prec. stop counter|NOTE: This option is only available in FC 302.|
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1678]|Analog out X45/1 [mA]||
|[1679]|Analog out X45/3 [mA]||
|[1684]|Comm. option STW||
|[1685]|FC port CTW 1||
|||NOTE: This option is only available in FC 102.|
|[1687]|Bus readout alarm/warning||

![](../_img/p0090-02.png){width=701px}

<span id="page-91"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1689]|Configurable alarm/warning word||
|||NOTE: This option is only available in FC 202 and FC 302.|
|[1690]|Alarm word||
|[1691]|Alarm word 2||
|[1692]|Alarm word||
|[1693]|Alarm word 2||
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1696]|Maintenance word||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Ext. status word 3||
|||NOTE: This option is only available in FC 202 and FC 302.|
|[1728]|SSI status bits||
|||NOTE: This option is only available in FC 302.|
|[1766]|SSI status||
|||NOTE: This option is only available in FC 302.|
|[1767]|Raw inc. quad counter||
|||NOTE: This option is only available in FC 302.|
|[1768]|Raw abs. pos. low|NOTE: This option is only available in FC 302.|
|[1769]|Raw abs. pos. high|NOTE: This option is only available in FC 302.|
|[1804]|Mech brake count||
|||NOTE: This option is only available in FC 302.|
|[1827]|Safe opt. est. speed||
|||NOTE: This option is only available in FC 302.|
|[1828]|Safe opt. meas. speed||
|||NOTE: This option is only available in FC 302.|
|[1829]|Safe opt. speed error|NOTE: This option is only available in FC 302.|
|[1830]|Analog input X42/1|NOTE: This option is only available in FC 102 and FC 202.|
|[1831]|Analog input X42/3|NOTE: This option is only available in FC 102 and FC 202.|
|[1832]|Analog input X42/5|NOTE: This option is only available in FC 102 and FC 202.|
|[1833]|Analog out X42/7 [V]||
|||NOTE: This option is only available in FC 102 and FC 202.|

![](../_img/p0091-02.png){width=720px}

<span id="page-92"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1834]|Analog out X42/9 [V]||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[1835]|Analog out X42/11 [V]||
|||NOTE: This option is only available in FC 102 and FC 202.|
|[1836]|Analog input X48/2[mA]||
|[1837]|Temp. input X48/4||
|[1838]|Temp. input X48/7||
|[1839]|Temp. input X48/10||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog out X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 Digital output [bin]||
|[1847]|Last warning||
|[1848]|Last warning count||
|[1850]|Sensorless readout [unit]|NOTE: This option is only available in FC 102 and FC 202.|
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|||NOTE: This option is only available in FC 302.|
|[1864]|Power based speed limit||
|||NOTE: This option is only available in FC 302.|
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1899]|Speed PID torque FF [Nm]|NOTE: This option is only available in FC 302.|

### 12-27 Primary Master

NOTE: In VLT® AutomationDrive FC 301/FC 302, this parameter is called Master Address.

|**Default value:**|0|**Parameter type:**|Range, Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True<sup>(1)(1)</sup>|

_1) In VLT® Aqua Drive FC 202 and VLT® AutomationDrive FC 301/FC 302, change during operation=false._

<span id="page-93"></span>

Holds the valid ip addresses for masters that are allowed to control this slave. If both indexes are set to 0.0.0.0 all masters have access.

### 12-28 Store Data Values

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter activates a function that stores all parameter values in the non-volatile memory (EEPROM) thus retaining parameter values at power-down. The parameter returns to [0] Off.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Store all setups<sup>(1)(1)</sup>||
|[2]|Store all setups||

_1) In VLT® AQUA Drive FC 202, this option is called Store edit setup._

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

## 5.2.4 12-3* EtherNet/IP

### 12-30 Warning Parameter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type**|Uint32|**Change during operation:**|True|

This parameter is read-only. It shows the EtherNet/IP-specific 16-bit status word.

**Table 12: 16-Bit Status Word, EtherNet/IP**

|**Bit**|**Description**|
|---|---|
|0|Owned|
|1|Not used|
|2|Configured|
|3|Not used|
|4|Not used|
|5|Not used|

<span id="page-94"></span>

**Table 12: 16-Bit Status Word, EtherNet/IP -** (continued)

|**Bit**|**Description**|
|---|---|
|6|Not used|
|7|Not used|
|8|Minor recoverable fault|
|9|Minor unrecoverable fault|
|10|Major recoverable fault|
|11|Major unrecoverable fault|
|12|Not used|
|13|Not used|
|14|Not used|
|15|Not used|

### 12-31 Net Reference

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Shows the reference source in instance 21/71.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Off|Reference from the network is not active.||
|[1]|On|Reference from the network is active.||

### 12-32 Net Control

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uin8|**Change during operation:**|True|

Shows the control source in instance 21/71.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Control via the network is not active.|
|[1]|On|Control via the network is active.|
|12-33 CIP Revision|||

|**Default value:**|Size related|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is read-only. It shows the CIP version of the option software.

<span id="page-95"></span>

### 12-34 CIP Product Code

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is read-only. It shows the CIP product code.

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

## 5.2.5 12-8* Other Ethernet Services

### 12-80 FTP Server

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables the built-in FTP server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in FTP server.|
|[1]|Enabled|Enable the built-in FTP server.|
|[2]|Enabled with TLS||

NOTE: This option is only available in FC 102 and FC 202.

### 12-81 HTTP Server

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0095-18.png){width=720px}

<span id="page-96"></span>

Enables/disables the built-in HTTP (web) server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in HTTP (web) server.|
|[1]|Enabled|Enable the built-in HTTP (web) server.|
|12-82 SMTP Service|||
|**Default value:**|[0] Disabled|**Parameter type:**<br>Option|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|Enables/disables the b<br>**Option**|uilt-in SMTP (e-mail) service on the option.<br>**Name**|**Description**|
|[0]*|Disabled|Disable the SMTP (e-mail) service on the option.|
|[1]|Enabled|Enable the SMTP (e-mail) service on the option.|

### 12-83 SNMP Agent

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter to either enable or disable the SNMP agent.

|**Option**<br>**Name**|**Description**|
|---|---|
|[0]<br>Disabled|Disable the SNMP agent.|
|[1]*<br>Enabled|Enable the SNMP agent.|
|12-84 Address Conflict Detection||

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter to detect and resolve IP address conflict.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

### 12-85 ACD Last Conflict

|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|---|
|**Setup:**|2 setups|**Comversion index:**|0|
|**Data type:**|OctStr[35]|**Change during operation:**|True|

![](../_img/p0096-12.png){width=701px}

<span id="page-97"></span>

The name of the IP address causing the most recent address conflict.

### 12-86 NTP Host Server

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

Enter the IPv4/IPv6 address, the FQDN, or the hostname of the NTP server.

### 12-87 SNTP Time Sync

|**Default value:**|60 min|**Parameter type:**|Range,|1 - 65535 min|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|True||

Synchronize the clock via NTP at a defined interval.

### 12-89 Transparent Socket Channel Port

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Configures the TCP port number for the transient socket channel. This enables FC telegrams to be sent transiently on Ethernet via TCP. 0 indicates that the function is disabled.

## 5.2.6 12-9* Advanced Ethernet Services

### 12-90 Cable Diagnostics

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables the advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

NOTE: The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

### 12-91 Auto Cross Over

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|

![](../_img/p0097-19.png){width=720px}

<span id="page-98"></span>

|**Data type:**|Uint8|**Change during operation:**|True|
|---|---|---|---|

NOTE: Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Disabled|||
|[1]*|Enabled|||

### 12-92 IGMP Snooping

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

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

### 12-94 Broadcast Storm Protection

|**Default value:**|-1%|**Parameter type:**|Range, -1 - 20%|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|True|

The built-in switch is capable of protecting the switch system from receiving too many broadcast packages, which can use up network resources. The value indicates a percentage of the total bandwidth that is allowed for broadcast messages. Example: OFF means that the filter is disabled - all broadcast messages are passed through. The value 0% means that no broadcast messages are passed through. A value of 10% means that 10% of the total bandwidth is allowed for broadcast messages. If the amount of broadcast messages exceeds the 10% threshold, they are blocked.

### 12-95 Inactivity Timeout

|**Default value:**<br>120|**Parameter type:**|Range, 0 - 3600|
|---|---|---|

<span id="page-99"></span>

|**Setup:**|2 setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

Applies to parameter 12-94 Broadcast Storm Protection, if the broadcast storm protection also includes multicast telegrams.

### 12-96 Port Config

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) In VLT® HVAC Drive FC 102, the default value is [0] Normal._

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Normal/Disable||
|[1]|Mirror port 1 to 2||
|[2]|Mirror port 2 to 1||
|[10]|Port 1 disabled||
|[11]|Port 2 disabled||
|[254]|Mirror int. port to 1|NOTE: This option is only available in FC 202.|
|[255]|Mirror int. port to 2||
|||NOTE: This option is only available in FC 202.|

### 12-97 QoS Priority

|**Default value:**|Size related|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|True|

Each index sets the DSCP value of different types of QoS prioritized messages.

**Table 13: Parameter Index**

|**Index**|**Value**|
|---|---|
|[0]|59|
|[1]|47|
|[2]|55|
|[3]|47|
|[4]|43|
|[5]|31|
|[6]|27|

<span id="page-100"></span>

### 12-98 Interface Counters

|**Default value:**|4000<sup>(1)(1)</sup>|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102, the default value is 0._

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 14: Parameter Indices**

|**Index**|**Description**|
|---|---|
|[0]|Octet received on the interface.|
|[1]|Unicast packets received on the interface.|
|[2]|Non-unicast packets received on the interface|
|[3]|Inbound packets received on the interface, but discarded.|
|[4]|Inbound packets that contain errors.|
|[5]|Incound packets with unknown protocol.|
|[6]|Octet sent on the interface.|
|[7]|Unicast packets sent on the interface.|
|[8]|Non-unicast packets sent on the interface.|
|[9]|Outbound packets discarded.|
|[10]|Outbound packets that contain errors.|

### 12-99 Media Counters

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 15: Parameter Indices**

|**Index**|**Description**|
|---|---|
|[0]|Alignment errors|
|[1]|FCS errors|
|[2]|Single collisions|
|[3]|Multiple collisions|
|[4]|SQE test errors|
|[5]|Deferred transmissions|
|[6]|Late collisions|
|[7]|Excessive collisions|

<span id="page-101"></span>

**Table 15: Parameter Indices -** (continued)

|**Index**|**Description**|
|---|---|
|[8]|MAC transmit errors|
|[9]|Carrier sense errors|

<span id="page-102"></span>
