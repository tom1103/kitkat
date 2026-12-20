# 6.13 Parameter Group 12- Ethernet

## 6.13.1 12-0* IP Settings

### 12-00 IP Address Assignment

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the method for assigning the IP address.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Manual|Set the IP address in parameter12-01 IP Address.|
|[1]|DHCP|Assign the IP address via DHCP server.|
|[2]|BOOTP|Assign the IP address via BOOTP server.|
|[10]|DCP|Assign the IP address via DCP server.|
|[20]|From node ID||

### 12-01 IP Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 4294967295|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

Configure the IP address of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP, [2] BOOTP, or via DIP switches. In POWERLINK, the IP address follows the last by of parameter 12-60 Node ID and the 1st part is fixed to 192.168.100 (node ID).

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

|**Default value:**<br>0|**Parameter type:**|Range, 0 - 2147483647|
|---|---|---|

<span id="page-393"></span>

|**Setup:**|2 setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

NOTE: A power cycle is necessary after setting the IP parameters manually.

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

### 12-08 Host Name

|**Default value:**|0|**Parameter type:**|Range, 0 - 48|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[48]|**Change during operation:**|True|

NOTE: The display of the drive only shows the 1st 19 characters, but the remaining characters are stored in the drive.

Logical (given) name of the option.

### 12-09 Physical Address

|**Default value:**|0|**Parameter type:**|Range, 0 - 17|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[17]|**Change during operation:**|True|

<span id="page-394"></span>

This parameter is read-only. It shows the physical (MAC) address of the option.

## 6.13.2 12-1* Ethernet Link Parameters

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

|**Default value:**|Size related|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[1]|On||

### 12-13 Link Speed

|**Default value:**|–|**Parameter type:**|Option, Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, None is shown.

<span id="page-395"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|None|||
|[1]|10 Mbps|||
|[2]|100 Mbps|||
|12-14 Link Duplex||||
|**Default value:**|–|**Parameter type:**|Option, Array [2]|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: In POWERLINK, this parameter is locked to half duplex.

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Half duplex|||
|[1]<br>2-18 Supervisor|Full duplex<br>MAC|||
|**Default value:**|0|**Parameter type:**|Array [2]|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[6]|**Change during operation:**|True|

### 12-18 Supervisor MAC

MAC addresses of currently active supervisors.

### 12-19 Supervisor IP Addr.

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|True|

IP addresses of currently active supervisors.

## 6.13.3 12-2* Process Data

### 12-20 Control Instance

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 255|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter is read-only. It shows the connection to the master.

- In Ethernet/IP: If no CIP connection is present, None is shown.

- In EtherCAT: If no connection is active, None is shown, otherwise it shows the active PDO.

<span id="page-396"></span>

l In POWERLINK: If no connection is active, None is shown, otherwise it shows the active PDO (23).

### 12-21 Process Data Config Write

|**Default value:**|Size related|**Parameter type:**<br>Option, Array [20]|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint16|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|None||
|[109]|Mode of operation|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[312]|Catch up/slow down value||
|[319]|Jog speed [RPM]||
|[321]|Touch target|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[322]|Master scale numerator|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[323]|Master scale denominator|NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[326]|Master Offset|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[328]|Master offset speed ref|NOTE:This option is only available in FC 302 with IMC software<br>version 48.2X or newer.|
|[330]|Min. speed ramp time||
|[341]|Ramp 1 ramp up time||
|[342]|Ramp 1 ramp down time||
|[351]|Ramp 2 ramp up time||
|[352]|Ramp 2 ramp down time||
|[361]|Ramp 3 ramp up time|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|

![](../_img/p0396-04.png){width=701px}

<span id="page-397"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[362]|Ramp 3 ramp down time||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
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

![](../_img/p0397-02.png){width=720px}

<span id="page-398"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1444]|d-axis reference gain||
|[1680]|Fieldbus CTW 1||
|[1681]|Fieldbus sync. REF||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1682]|Fieldbus REF 1||
|[1683]|Fieldbus pos. REF||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[1685]|FC port CTW 1||
|[1686]|FC port REF 1||
|[1688]|Fieldbus torque FF.||
|[1728]|SSI status bits||
|[1740]|Fieldbus sync. delta|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[1741]|Fieldbus profile velocity|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1742]|Fieldbus velocity FF.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1743]|Fieldbus acceleration FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1744]|Fieldbus target velocity|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1782]|Home position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1783]|Homing speed|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1788]|Master home position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1797]|Number of CAM cycles|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|

<span id="page-399"></span>

### 12-22 Process Data Config Read

|**Default value:**|–|**Parameter type:**<br>Option, Array [20]|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint16|**Change during operation:**<br>True|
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
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[1608]|Position error||
|[1609]|Custom readout||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||
|[1613]|Frequency||

<span id="page-400"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[1614]|Motor current|
|[1615]|Frequency [%]|
|[1616]|Torque [Nm]|
|[1617]|Speed [RPM]|
|[1618]|Motor thermal|
|[1619]|Thermistor sensor temperature|
|[1620]|Motor angle|
|[1621]|Torque [%] high res.|
|[1622]|Torque [%]|
|[1623]|Motor shaft power [kW]|
|[1624]|Calibrated stator resistance|
|[1625]|Torque [Nm] high|
|[1628]|Angle error|
|[1630]|DC link voltage|
|[1632]|Brake energy /s|
|[1633]|Brake energy average|
|[1634]|Heatsink temp.|
|[1635]|Inverter thermal|
|[1638]|SL controller state|
|[1639]|Control card temp.|
|[1642]|Service log counter|
|[1644]|Speed error [RPM]|
|[1645]|Motor phase U current|
|[1646]|Motor phase V current|
|[1647]|Motor phase W current|
|[1648]|Speed ref. after ramp [RPM]|
|[1650]|External reference|
|[1651]|Pulse reference|
|[1652]|Feedback[Unit]|
|[1653]|Digi pot reference|
|[1657]|Feedback [RPM]|
|[1660]|Digital input|
|[1661]|Terminal 53 switch setting|
|[1662]|Analog input 53|
|[1663]|Terminal 54 switch setting|
|[1664]|Analog input 54|
|[1665]|Analog output 42 [mA]|

<span id="page-401"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

<span id="page-402"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

<span id="page-403"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1889]|Mode of operation display|NOTE:This option is only available in FC 302 with IMC software|
|||version 48.8X or newer.|
|[1898]|Expected time to ramp down|NOTE:This option is only available in FC 302 with IMC software|
|||version 48.96 or newer.|
|[1899]|Speed PID torque FF. [Nm]||

### 12-23 Process Data Config Write Size

|**Default value:**|16|**Parameter type:**|Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter is only valid for EtherCat.

Use this parameter to configure the PCD write size in bits. Only values of multiples of 8 are valid.

### 12-24 Process Data Config Read Size

|**Default value:**|16|**Parameter type:**|Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

NOTE: This parameter is only valid for EtherCAT.

Use this parameter to configure the PCD read size in bits. Only values of multiples of 8 are valid.

### 12-27 Master Address

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|OctStr[4]|**Change during operation:**|False|

This parameter holds the valid ip addresses for masters that are allowed to control this follower. If both indexes are set to 0.0.0.0, all masters have access.

### 12-28 Store Data Values

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-404"></span>

This parameter activates a function that stores all parameter values in the non-volatile memory (EEPROM) thus retaining parameter values at power-down. The parameter returns to [0] Off.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Off|||
|[1]|Store all setups|||
|[2]|Store all setups|||
|2-29 Store Always<br>**Default value:**|[0] Off|**Parameter type:**|Option|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 12-29 Store Always

Activates a function that always stores received parameter data in the non-volatile memory (EEPROM).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|On||

## 6.13.4 12-3* EtherNet/IP

### 12-30 Warning Parameter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type**|Uint32|**Change during operation:**|True|

This parameter is read-only. It shows the EtherNet/IP-specific 16-bit status word.

**Table 43: 16-Bit Status Word, EtherNet/IP**

|**Bit**|**Description**|
|---|---|
|0|Owned|
|1|Not used|
|2|Configured|
|3|Not used|
|4|Not used|
|5|Not used|
|6|Not used|
|7|Not used|
|8|Minor recoverable fault|
|9|Minor unrecoverable fault|
|10|Major recoverable fault|
|11|Major unrecoverable fault|
|12|Not used|

<span id="page-405"></span>

**Table 43: 16-Bit Status Word, EtherNet/IP -** (continued)

|**Bit**|**Description**|
|---|---|
|13|Not used|
|14|Not used|
|15|Not used|

### 12-31 Net Reference

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**<br>hows the referenc|Uint8<br>e source in instance 21/71.|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Off|||
|[1]|On|||

Shows the reference source in instance 21/71.

### 12-32 Net Control

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uin8|**Change during operation:**|True|
|hows the control s<br>**Option**|ource in instance 21/71.<br>**Name**|**Description**||
|[0]*|Off|||
|[1]|On|||

Shows the control source in instance 21/71.

### 12-33 CIP Revision

|**Default value:**|Size related|**Parameter type:**|Readout, Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is read-only. It shows the CIP version of the option software.

### 12-34 CIP Product Code

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is read-only. It shows the CIP product code.

<span id="page-406"></span>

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

## 6.13.5 12-4* Modbus TCP

### 12-40 Status Parameter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter is read-only. It shows the Modbus TCP-specific 16-bit status word.

**Table 44: 16-Bit Status Word, Modbus TCP**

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

<span id="page-407"></span>

**Table 44: 16-Bit Status Word, Modbus TCP -** (continued)

|**Bit**|**Description**|**Bit = [0]**|**Bit = [1]**|
|---|---|---|---|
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

## 6.13.6 12-4* Fieldbus Extension

### 12-49 Ethernet Extended Status

|**Default value:**|0hex|**Parameter type:**|Array [20], Array [16] for IMC|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter provides extra information from Ethernet-based communication.

## 6.13.7 12-5* EtherCAT

12-50 Configured Station Alias

|**Default value:**|0|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-408"></span>

Changes are first active after a power cycle. If the DIP switches are all set to ON or all to OFF, the display setting has priority over the DIP switch. Otherwise, the DIP switch settings have priority over the parameter. In this case, the parameter reflects the setting of the DIP switches. Changes to the DIP switch setting are active after a power-up.

### 12-51 Configured Station Address

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the configured station address. The parameter can only be set by the master at power-up.

### 12-59 EtherCAT Status

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter contains status information on the EtherCAT interface. Each of the 32 bits is linked to a status information of the EtherCAT interface.

- Bits 0–7 contain information from ESC register 0x0130 (AL status).

- Bits 8–15 are reserved for future use.

- Bits 16–27 contain information from the ESC register 0x0110 and 0x0111 (DL status).

- Bits 28–31 are reserved for future use.

**Table 45: Bit Interpretation**

|**Bit**|**Description**|**Bit = [0]**|**Bit = [1]**|
|---|---|---|---|
|0|EtherCAT statemachine state|–|Init State|
|1|EtherCAT statemachine state|–|Pre-OP|
|2|EtherCAT statemachine state|–|Safe-OP|
|3|EtherCAT statemachine state|–|Reserved|
|4|Reserved|–|–|
|5|Reserved|–|–|
|6|Reserved|–|–|
|7|Reserved|–|–|
|8|Reserved|–|–|
|9|Reserved|–|–|
|10|Reserved|–|–|
|11|Reserved|–|–|
|12|Reserved|–|–|
|13|Reserved|–|–|
|14|Reserved|–|–|
|15|Reserved|–|–|

<span id="page-409"></span>

**Table 45: Bit Interpretation -** (continued)

|**Bit**|**Description**|**Bit = [0]**|**Bit = [1]**|
|---|---|---|---|
|16|PDI operational|EEPROM not loaded, PDI not<br>operational|EEPROM loaded correctly, PDI<br>operational|
|17|PDI watchdog status|Watchdog expired|Watchdog reloaded|
|18|Enhanced link detection|Deactivated for all ports|Activated for all ports|
|19|–|–|Reserved|
|20|Physical link on port 0|No link|Link detected|
|21|Physical link on port 1|No link|Link detected|
|22|Reserved|–|–|
|23|Reserved|–|–|
|24|Loop port 0|Open|Closed|
|25|Communication on port 0|No stable communication|Communication established|
|26|Loop port 1|Open|Closed|
|27|Communication on port 1|No stable communication|Communication established|
|28|Reserved|–|–|
|29|Reserved|–|–|
|30|Reserved|–|–|
|31|Reserved|–|–|

## 6.13.8 12-6* Ethernet POWERLINK

### 12-60 Node ID

|**Default value:**|1|**Parameter type:**|Range, 1 - 239|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the node ID in this parameter or alternatively in the hardware switch. To adjust the node ID in this parameter, set the hardware switch to 0 or to 255 (all switches set to [ON] or to [OFF]). Otherwise, this parameter shows the actual setting of the switch. The settings of this parameter take effect at the next power-up cycle.

### 12-62 SDO Timeout

|**Default value:**|15000 ms|**Parameter type:**|Range, 0 - 2000000000 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is the SDO Timeout in ms. The value of this parameter is read during communication initialization into Object 1300h.

### 12-63 Basic Ethernet Timeout

|**Default value:**|5000.000 ms|**Parameter type:**|Range, 0 - 2000000.000 ms|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|

![](../_img/p0409-12.png){width=720px}

<span id="page-410"></span>

|**Data type:**<br>Uint32|**Change during operation:**<br>True|
|---|---|

This parameter is the basic Ethernet timeout in ms. This parameter is mapped to Object 1F99h. If the POWERLINK interface does not receive a SoC frame within the specified time, the interface shifts to standard Ethernet mode. This feature is available from version 2.00 of the POWERLINK interface.

### 12-66 Threshold

|**Default value:**|15|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter holds 6 threshold values. If 1 of these thresholds are exceeded, the POWERLINK interface exits operational mode. The parameters are set to optimal settings and should not be changed. The actual value of the counters can be read out via parameter 12-67 Threshold Counters.

### 12-67 Threshold Counters

|**Default value:**|0|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter holds 6 counters. The counter reflects the actual value in the POWERLINK interface. Counters increase with a count of 8 at detection of an error and decrease with a count of 1 when no errors are detected. The values are read-only.

### 12-68 Cumulative Counters

|**Default value:**|0|**Parameter type:**|Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Loss of SoC Cumulative. This parameter reflects the value in object 1C0Bh, sub-index 1.

### 12-69 Ethernet POWERLINK Status

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows various status and error conditions for the Ethernet POWERLINK connection.

## 6.13.9 12-8* Other Ethernet Services

### 12-80 FTP Server

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-411"></span>

Enables/disables the built-in FTP server.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Disabled|||
|[1]<br>2-81 HTTP Server|Enabled|||
|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**<br>nables/disables the b|Uint8<br>uilt-in HTTP (web) server.|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Disabled|Disable the built-in HTTP (web|) server.|
|[1]<br>2-82 SMTP Service|Enabled|Enable the built-in HTTP (web)|server.|
|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 12-81 HTTP Server

Enables/disables the built-in HTTP (web) server.

### 12-82 SMTP Service

Enables/disables the built-in SMTP (e-mail) service on the option.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the SMTP (e-mail) service on the option.|
|[1]|Enabled|Enable the SMTP (e-mail) service on the option.|
|12-83 SNMP Agent|||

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

![](../_img/p0411-12.png){width=720px}

<span id="page-412"></span>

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

## 6.13.10 12-9* Advanced Ethernet Services

### 12-90 Cable Diagnostics

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

<span id="page-413"></span>

NOTE: The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

### 12-91 Auto Cross Over

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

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

|**Default value:**<br>-1%<br>**Parameter type:**|Range, -1 - 20%|
|---|---|

<span id="page-414"></span>

|**Setup:**|2 setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Int8|**Change during operation:**|True|

The built-in switch is capable of protecting the switch system from receiving too many broadcast packages, which can use up network resources. The value indicates a percentage of the total bandwidth that is allowed for broadcast messages. Example: OFF means that the filter is disabled - all broadcast messages are passed through. The value 0% means that no broadcast messages are passed through. A value of 10% means that 10% of the total bandwidth is allowed for broadcast messages. If the amount of broadcast messages exceeds the 10% threshold, they are blocked.

### 12-95 Inactivity Timeout

|**Default value:**|120|**Parameter type:**|Range, 0 - 3600|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Applies to parameter 12-94 Broadcast Storm Protection, if the broadcast storm protection also includes multicast telegrams.

### 12-96 Port Config

|**Default value:**|[0] Normal|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Normal||
|[1]|Mirror port 1 to 2||
|[2]|Mirror port 2 to 1||
|[10]|Port 1 disabled||
|[11]|Port 2 disabled||
|[254]|Mirror int. port to 1|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X.|
|[255]|Mirror int. port to 2|NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X.|

### 12-97 QoS Priority

|**Default value:**|Size related|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|True|

Each index sets the DSCP value of different types of QoS prioritized messages.

<span id="page-415"></span>

### 12-98 Interface Counters

|**Default value:**|4000|**Parameter type:**|Readout, Array [20]|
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

**Table 46: Parameter Indices**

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
|[8]|MAC transmit errors|
|[9]|Carrier sense errors|
