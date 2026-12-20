# Group 10 Connectivity

## Connectivity Overview

This section provides information about configuring and monitoring all types of communication interfaces as well as the communication and fieldbus protocols available. Following are the available interfaces:

- Communication interface X0

- Communication interface X1/X2

The following are the available network management protocol and fieldbus protocols:

- SNMP

- PROFINET

- MODBUS TCP

- EtherNet/IP

- EtherCAT

- OPC UA

For more information, refer to the related fieldbus guide.

## Group 10.2 Communication interfaces

### Group 10.2.1 Host Settings

P 10.2.1.1 Fully Qualified Domain Name

<span id="page-338"></span>

Fully Qualified Domain Name. Consists of a host name label and at least 1 higher-level domain separated by the symbol "." with up to 240 characters in total. Each label contains upto 63 characters and starts with a lowercase letter and ends with alphanumeric lowercase character and have as interior characters only alphanumeric lowercase characters and '-'.

|**Default Value:**|\*|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|7036|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

### Group 10.2.2 Ethernet Interface X0

#### S 10.2.2.1 IPv4 Settings

This menu enables IP configuration of the interface.

#### S 10.2.2.2 IPv4 Status

This menu contains information about the IP configuration of the interface.

### Interface X0 IPv4 Settings

The Ethernet Interface X0 IPv4 settings view contains the following fields:

- Interface X0 MAC address

- IPv4 addressing method

- Requested IPv4 address

- Requested IPv4 SUBNET mask

- Requested IPv4 gateway address

- Enable ACD

- DNS server 1

- DNS server 2

##### IMPORTANT:

To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### Interface X0 IPv4 Status

The Ethernet Interface X0 IPv4 status view contains the following fields:

- Interface X0 MAC address

- IPv4 addressing method

- Actual IPv4 address

- Actual IPv4 SUBNET mask

- Actual IPv4 gateway address

- DHCP server

- Actual DNS server 1

- Actual DNS server 2

- ACD activity

<span id="page-339"></span>

### Group 10.2.3 Ethernet Interface X1/X2 Settings

#### S 10.2.3.1 IPv4 Settings

This menu enables IP configuration of the interface.

#### S 10.2.3.2 IPv4 Status

This menu contains information about the IP configuration of the interface.

### Interface X1/X2 IPv4 Settings

The Ethernet Interface X1/X2 IPv4 settings view contains the following fields:

- Interface X1 MAC address

- IPv4 addressing method

- Requested IPv4 address

- Requested IPv4 SUBNET mask

- Requested IPv4 gateway address

- Enable ACD

- DNS server 1

- DNS server 2

##### IMPORTANT:

To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### Interface X1/X2 IPv4 Status

The Ethernet Interface X1/X2 IPv4 status view contains the following fields:

- Interface X1 MAC address

- IPv4 addressing method

- Actual IPv4 address

- Actual IPv4 SUBNET mask

- Actual IPv4 gateway address

- DHCP server

- Actual DNS server 1

- Actual DNS server 2

- ACD activity

### Group 10.2.4 Ethernet port X0

### Group 10.2.4.2 X0 Settings

#### P 10.2.4.2.5 Link Configuration X0

Select the configuration of the Ethernet link parameters.

|**Default Value:**|0 (Auto negotiation)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7047|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

![](../_img/p0339-34.png){width=720px}

<span id="page-340"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Auto negotiation|The drive handles the speed and duplex settings.|
|1|10 Mbps full duplex|10 Mbps with full duplex.|
|2|10 Mbps half duplex|10 Mbps with half duplex.|
|3|100 Mbps full duplex|100 Mbps with full duplex.|
|4|100 Mbps half duplex|100 Mbps with half duplex.|

#### P 10.2.4.2.6 Enable Ethernet Port X0

Enable or disable Ethernet port X0. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public or unsecured area.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7053|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Enabled|Enables the function.|
|2|Disabled|Disables the function.|

### Group 10.2.5 Ethernet port X1

### Group 10.2.5.2 X1 Settings

#### P 10.2.5.2.5 Link Configuration X1

Select the configuration of the Ethernet link parameters.

|**Default Value:**|0 (Auto negotiation)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7048|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Auto negotiation|The drive handles the speed and duplex settings.|
|1|10 Mbps full duplex|10 Mbps with full duplex.|
|2|10 Mbps half duplex|10 Mbps with half duplex.|
|3|100 Mbps full duplex|100 Mbps with full duplex.|
|4|100 Mbps half duplex|100 Mbps with half duplex.|

#### P 10.2.5.2.6 Enable Ethernet Port X1

Enable or disable Ethernet port X1. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public or unsecured area.

<span id="page-341"></span>

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7054|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Enabled|Enables the function.|
|2|Disabled|Disables the function.|

### Group 10.2.6 Ethernet port X2

### Group 10.2.6.2 X2 Settings

#### P 10.2.6.2.5 Link Configuration X2

Select the configuration of the Ethernet link parameters.

|**Default Value:**|0 (Auto negotiation)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7049|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Auto negotiation|The drive handles the speed and duplex settings.|
|1|10 Mbps full duplex|10 Mbps with full duplex.|
|2|10 Mbps half duplex|10 Mbps with half duplex.|
|3|100 Mbps full duplex|100 Mbps with full duplex.|
|4|100 Mbps half duplex|100 Mbps with half duplex.|

#### P 10.2.6.2.6 Enable Ethernet Port X2

Enable or disable Ethernet port X2. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public or unsecured area.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7055|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Enabled|Enables the function.|
|2|Disabled|Disables the function.|

### Group 10.2.7 Port Mirroring

S 10.2.7 Port Mirroring

<span id="page-342"></span>

Enable/disable the port-mirroring function for network troubleshooting with a network analyzer tool.

![](../_img/p0342-02.png){width=618px}

**Figure 98: Port Mirroring**

### Group 10.2.8 RS485 Port X4

S Screen Not Found. ID = 9801414

## Group 10.3 Protocols

### Group 10.3.1 General Settings

P 10.3.1.2 Fieldbus Profile

Select the fieldbus profile. The selection affects the interpretation of the control word and status word.

|**Default Value:**|101;401|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1301|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|101|iC Speed Profile|The fieldbus control word and status word are interpretated<br>according the iC Speed Profile definition.|
|201|PROFIdrive Standard Telegram 1|The fieldbus control word and status word are interpretated<br>according to the PROFIdrive Standard Telegram 1 standard.|
|401|BACnet Profile|Select this profile when using BACnet.|

#### P 10.3.1.3 Fieldbus Fault Response

Select the behavior when a fieldbus fault occurs.

|**Default Value:**|1 (Info)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1303|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-343"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 10.3.1.4 No Fieldbus Connection Response

Select the response in case there is no fieldbus connection.

|**Default Value:**|1 (Info)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1327|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 10.3.1.6 Process Data Timeout Time

Set the timeout time. If process data is not received within the time set, a process data timeout is triggered.

|**Default Value:**|60|**Parameter Type:**|Range (0 — 18000)|
|---|---|---|---|
|**Parameter Number:**|1340|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 10.3.1.12 Process Data Timeout Response

Select the response to a process data timeout.

|**Default Value:**|1 (Info)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1341|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|5|Warning - Change Control Place|The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active.<br>The control place will change back to the original one when the<br>fieldbus process data returns.|

<span id="page-344"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|6|Warning - Change Control Place - Persistent|The drive issues a warning, and the control place changes to|
|||the selected alternative while the timeout warning is active. The|
|||control place requires a reset command to change back to the|
|||original one after the fieldbus process data returns.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 10.3.1.13 Process Data Timeout Control Place

Select the alternative control place to be used in case of a fieldbus timeout. This setting is only valid in case of timeout warning or info.

|**Default Value:**|1 (Local Control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|112|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Local Control|The drive is controlled by a connected control panel.|
|2|Fieldbus Control|The drive is controlled via a fieldbus.|
|3|I/O control|The drive is controlled via I/O.|
|4|Combined Control|The drive is controlled via a combination of I/O and fieldbus.|

#### P 10.3.1.14 SNMP Agent

Activate the local SNMP Agent.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|5907|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

Group 10.3.2 PROFINET

Group 10.3.2.1 Status

S 10.3.2.1.1 PROFINET Report

<span id="page-345"></span>

**Figure 99: Report**

[For more information, see iC7-Automation PROFINET Operating Guide.](https://assets.danfoss.com/documents/latest/353018/AQ408626183394en-000101.pdf)

### Group 10.3.2.2 Configuration

#### P 10.3.2.2.1 Name of Station

Set the name of station. The PROFINET device is identified by its name of station. Each name must be unique in the network.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>7080|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read/Write|

### Group 10.3.2.3 Diagnosis

#### P 10.3.2.3.1 Diagnostic Fault

Enables diagnostic fault. When disabled the device will not send any PROFINET diagnosis message with severity "Fault" when a fault is present on device.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7081|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

![](../_img/p0345-14.png){width=720px}

<span id="page-346"></span>

#### P 10.3.2.3.2 Diagnostic Warning

Enables diagnostic warning. When disabled the device will not send any PROFINET diagnosis message with severity "Maintenance required" when a warning is present on device.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7083|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Disables the function.|
|1|Enabled|Enables the function.|

### Group 10.3.3 Modbus

### Group 10.3.3.2 Configuration

#### P 10.3.3.2.1 Persistent Storage

Select if persistent storage is active for Modbus writes.

|**Default Value:**|0 (Disabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7061|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Disabled|Modbus writings are not written to persistent storage.|
|1|Enabled|Modbus writings are written to persistent storage.|

#### P 10.3.3.2.3 Byte Order

Select the byte order.

|**Default Value:**|0 (Big Endian)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7062|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Big Endian|Byte order is defined as big-endian - The most significant value to<br>the left.|
|1|Little Endian|Byte order is defined as little-endian - The least significant value to<br>the left.|

#### P 10.3.3.2.4 Word Order

Select the word order.

<span id="page-347"></span>

|**Default Value:**|1 (Little Endian)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7063|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Big Endian|Byte order is defined as big-endian - The most significant value to<br>the left.|
|1|Little Endian|Byte order is defined as little-endian - The least significant value to<br>the left.|

Group 10.3.4 EtherNet/IP

Group 10.3.4.1 Status

S 10.3.4.1.1 EtherNet/IP Report

![](../_img/p0347-07.png){width=388px}

**Figure 100: Report**

[For further information, see iC7-Automation EtherNet/IP Operating Guide.](https://assets.danfoss.com/documents/latest/352904/AQ456329199699en-000101.pdf)

<span id="page-348"></span>

### Group 10.3.5 EtherCAT

### Group 10.3.5.1 Status

#### S 10.3.5.2.1 EtherCAT Report

[For more information, see iC7-Automation EtherCAT Operating Guide.](https://assets.danfoss.com/documents/latest/407031/AQ481922104455en-000101.pdf)

### Group 10.3.5.2 Configuration

#### P 10.3.5.2.1 Device ID

The EtherCAT Explicit Device Identification is an optional feature for identifying an EtherCAT slave explictly. If set, the value must be unique within a network configuration.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7084|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### Group 10.3.7 BACnet

### Group 10.3.7.1 Status

#### P 10.3.7.1.1 Total Messages

For every message, whether it is transmitted or received, this counter increments by 1.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|6250|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

#### P 10.3.7.1.2 Transmitted Messages

For every transmitted message this counter increments by 1.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|6251|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

#### P 10.3.7.1.3 Received Messages

For every received message this counter increments by 1, whether or not the message is valid.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|6252|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

#### P 10.3.7.1.4 Valid Received Messages

For every received valid message this counter increments by 1.

|**Default Value:**<br>0|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|
|**Parameter Number:**<br>6253|**Unit:**|–|

![](../_img/p0348-23.png){width=701px}

<span id="page-349"></span>

|**Data Type:**<br>UDINT<br>10.3.7.1.5 Invalid Received Messages<br>or every received invalid message this counter increments by 1.|**Access Type:**|Read/Write|
|---|---|---|
|**Default Value:**<br>0|**Parameter Type:**|Range (0 — 4294967295)|
|**Parameter Number:**<br>6254|**Unit:**|–|
|**Data Type:**<br>UDINT|**Access Type:**|Read/Write|

#### P 10.3.7.1.5 Invalid Received Messages

For every received invalid message this counter increments by 1.

### Group 10.3.7.2 Configuration

#### P 10.3.7.2.1 Device Instance

Device instance for BACnet.

|**Default Value:**|1|**Parameter Type:**|Range (1 — 4194303)|
|---|---|---|---|
|**Parameter Number:**|7100|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read/Write|

#### P 10.3.7.2.2 Max Manager

The maximum number of managers that can be configured in the BACnet network.

|**Default Value:**|32|**Parameter Type:**|Range (0 — 127)|
|---|---|---|---|
|**Parameter Number:**|7101|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

#### P 10.3.7.2.3 Max Info Frames

The maximum number of information frames that a BACnet device can send or receive in a single transmission.

|**Default Value:**|1|**Parameter Type:**|Range (1 — 255)|
|---|---|---|---|
|**Parameter Number:**|7102|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

#### P 10.3.7.2.4 "I-AM" Service

Select whether the device sends the "I-Am" service message only at powerup or continuously with an interval of approximately 1 min.

|**Default Value:**|0 (Send at Power-up)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7103|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Send at Power-up|Sending the BACnet I am service message at power-up.|
|1|Continuously|Sending the BACnet I am service message continuously.|

P 10.3.7.2.6 APDU Segment Timeout

<span id="page-350"></span>

Enter the wait time for a device to acknowledge the transmitted segment.

|**Default Value:**|5000|**Parameter Type:**|Range (3000 — 10000)|
|---|---|---|---|
|**Parameter Number:**|7105|**Unit:**|ms|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 10.3.7.2.7 APDU Timeout

Set the wait time for a device to receive a response after a message sent.

|**Default Value:**|6000|**Parameter Type:**|Range (5000 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7106|**Unit:**|ms|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

#### P 10.3.7.2.8 Number Of APDU Retries

Set the maximum number of times the system attempts to resend an APDU if an acknowledge is not received.

|**Default Value:**|3|**Parameter Type:**|Range (0 — 255)|
|---|---|---|---|
|**Parameter Number:**|7109|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

#### P 10.3.7.2.9 Daylight Saving Status

Indicates whether daylight savings time is in effect at the BACnet device location.

|**Default Value:**|False|**Parameter Type:**|Range (False — True)|
|---|---|---|---|
|**Parameter Number:**|7107|**Unit:**|–|
|**Data Type:**|BOOL|**Access Type:**|Read/Write|

#### P 10.3.7.2.10 UTC Offset

Set time zone adjustment from Coordinated Universal Time (UTC). The adjustment is measured in minutes.

|**Default Value:**|0|**Parameter Type:**|Range (-1440 — 1440)|
|---|---|---|---|
|**Parameter Number:**|7110|**Unit:**|min|
|**Data Type:**|INT|**Access Type:**|Read/Write|

#### P 10.3.7.2.11 Character Format

Represents the character format of BACnet. The only supported values are 0 = ANSI_X34/UTF8 and 5 =ISO8859.

|**Default Value:**|0 (ANSI_X3.4/UTF8)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7111|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|ANSI_X3.4/UTF8||
|5|ISO8859||

![](../_img/p0350-20.png){width=701px}

<span id="page-351"></span>

### P 10.3.7.2.12 BACnet Password

Set the password needed to control the drive.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>7112|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read/Write|

### P 10.3.7.2.13 BACnet/IP UDP Port

Set the UDP port for BACnet/IP. It is recommended to use a port number in the range of 47808-47823 or 49152-65535.

|**Default Value:**|47808|**Parameter Type:**|Range (47808 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7113|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### P 10.3.7.2.14 BACnet Connection Timeout

Set the BACnet timeout time. If BACnet data is not received within the time set, a BACnet connection timeout is triggered.

|**Default Value:**|60|**Parameter Type:**|Range (10 — 18000)|
|---|---|---|---|
|**Parameter Number:**|6448|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

### P 10.3.7.2.15 BACnet Timeout Control Place

Select the alternative control place to be used in case of BACnet timeout. This setting is only valid in case of a timeout warning or info.

|**Default Value:**|1 (Local Control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4877|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Local Control|The drive is controlled by a connected control panel.|
|2|Fieldbus Control|The drive is controlled via a fieldbus.|
|3|I/O control|The drive is controlled via I/O.|
|4|Combined Control|The drive is controlled via a combination of I/O and fieldbus.|

### P 10.3.7.2.16 BACnet Timeout Response

Select the response to a BACnet data timeout.

|**Default Value:**|1 (Info)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|4587|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-352"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|5|Warning - Change Control Place|The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active.<br>The control place will change back to the original one when the<br>fieldbus process data returns.|
|6|Warning - Change Control Place - Persistent|The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active. The<br>control place requires a reset command to change back to the<br>original one after the fieldbus process data returns.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

<span id="page-353"></span>
