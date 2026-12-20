# 8.12 Group 10 Connectivity

## 8.12.1 Connectivity Overview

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

## 8.12.2 Group 10.2 Communication interfaces

### 8.12.2.1 Group 10.2.1 Host Settings

#### P 10.2.1.1 Fully Qualified Domain Name

Fully Qualified Domain Name. Consists of a host name label and at least 1 higher-level domain separated by the symbol "." with up to 240 characters in total. Each label contains upto 63 characters and starts with a lowercase letter and ends with alphanumeric lowercase character and have as interior characters only alphanumeric lowercase characters and '-'.

|**Default Value:**|\*|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|7036|**Unit:**|–|
|**Data Type:**|STRING|**Access Type:**|Read/Write|

![](../_img/p0408-26.png){width=701px}

<span id="page-409"></span>

### 8.12.2.2 Group 10.2.2 Ethernet Interface X0

#### S 10.2.2.1 IPv4 Settings

This menu enables IP configuration of the interface.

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

#### S 10.2.2.2 IPv4 Status

This menu contains information about the IP configuration of the interface.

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

### 8.12.2.3 Group 10.2.3 Ethernet Interface X1/X2 Settings

#### S 10.2.3.1 IPv4 Settings

This menu enables IP configuration of the interface.

The Ethernet Interface X0 IPv4 settings view contains the following fields:

- Interface X1/X2 MAC address

- IPv4 addressing method

- Requested IPv4 address

- Requested IPv4 SUBNET mask

- Requested IPv4 gateway address

- Enable ACD

- DNS server 1

<span id="page-410"></span>

- DNS server 2

IMPORTANT:

To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

#### S 10.2.3.2 IPv4 Status

This menu contains information about the IP configuration of the interface.

The Ethernet Interface X0 IPv4 status view contains the following fields:

- Interface X1/X2 MAC address

- IPv4 addressing method

- Actual IPv4 address

- Actual IPv4 SUBNET mask

- Actual IPv4 gateway address

- DHCP server

- Actual DNS server 1

- Actual DNS server 2

- ACD activity

### 8.12.2.4 Group 10.2.4 Ethernet port X0

#### 8.12.2.4.1 Group 10.2.4.2 X0 Settings

#### P 10.2.4.2.5 Link Configuration X0

Select the configuration of the Ethernet link parameters.

|**Default Value:**|0 (Auto negotiation)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7047|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Auto negotiation|The drive handles the speed and duplex settings.|
|1|10 Mbps full duplex|10 Mbps with full duplex.|
|2|10 Mbps half duplex|10 Mbps with half duplex.|
|3|100 Mbps full duplex|100 Mbps with full duplex.|
|4|100 Mbps half duplex|100 Mbps with half duplex.|

#### P 10.2.4.2.6 Enable Ethernet Port X0

Enable or disable Ethernet port X0. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public/unsecured area.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7053|**Unit:**|–|

![](../_img/p0410-26.png){width=701px}

<span id="page-411"></span>

|**Data Type:**<br>he following are the|DINT<br>selections for the parameter.|**Access Type:**|Read/Write|
|---|---|---|---|
|**Selection Number**|**Selection Name**|**Selection Description**||
|1|Enabled|Enables the function.||
|2|Disabled|Disables the function.||

The following are the selections for the parameter.

### 8.12.2.5 Group 10.2.5 Ethernet port X1

#### 8.12.2.5.1 Group 10.2.5.2 X1 Settings

P 10.2.5.2.5 Link Configuration X1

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

Enable or disable Ethernet port X1. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public/unsecured area.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7054|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Enabled|Enables the function.|
|2|Disabled|Disables the function.|

### 8.12.2.6 Group 10.2.6 Ethernet port X2

#### 8.12.2.6.1 Group 10.2.6.2 X2 Settings

P 10.2.6.2.5 Link Configuration X2

Select the configuration of the Ethernet link parameters.

<span id="page-412"></span>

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

Enable or disable Ethernet port X2. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public/unsecured area.

|**Default Value:**|1 (Enabled)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7055|**Unit:**|–|
|**Data Type:**|DINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Enabled|Enables the function.|
|2|Disabled|Disables the function.|

### 8.12.2.7 Group 10.2.7 Port Mirroring

#### S 10.2.7 Port Mirroring

Enable/disable the port-mirroring function for network troubleshooting with a network analyzer tool.

![](../_img/p0412-12.png){width=618px}

**Figure 138: Port Mirroring**

<span id="page-413"></span>

## 8.12.3 Group 10.3 Protocols

### 8.12.3.1 Group 10.3.1 General Settings

#### P 10.3.1.2 Fieldbus Profile

Select the fieldbus profile. The selection affects the interpretation of the control word and status word.

|**Default Value:**|101 (iC Speed Profile)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1301|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|101|iC Speed Profile|The fieldbus control word and status word are interpretated<br>according the iC Speed Profile definition.|
|102|iC Motion Profile|The fieldbus control word and status word are interpreted<br>according the iC Motion Profile definition.|
|201|PROFIdrive Standard Telegram 1|The fieldbus control word and status word are interpretated<br>according to the PROFIdrive Standard Telegram 1 standard.|
|302|CiA402 Velocity Mode|The fieldbus control word and status word are interpreted<br>according to the CiA402 Velocity Mode standard.|

#### P 10.3.1.3 Fieldbus Fault Response

Select the behavior when a fieldbus fault occurs.

|**Default Value:**|1 (Info)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1303|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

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

<span id="page-414"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 10.3.1.6 Process Data Timeout Time

Set the timeout time. If process data is not received within the time set, a process data timeout is triggered.

|**Default Value:**|1|**Parameter Type:**|Range (0 — 18000)|
|---|---|---|---|
|**Parameter Number:**|1340|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|

#### P 10.3.1.12 Process Data Timeout Response

Select the response to a process data timeout.

|**Default Value:**|10 (Fault)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1341|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Info|The event is logged in the event log.|
|3|Warning|The drive issues a warning.|
|5|Warning - Change Control Place|The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active.<br>The control place will change back to the original one when the<br>fieldbus process data returns.|
|6|Warning - Change Control Place - Persistent|The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active. The<br>control place requires a reset command to change back to the<br>original one after the fieldbus process data returns.|
|9|Fault, ramp to coast|Issues a fault, ramps down, and coast.|
|10|Fault|The drive issues a fault and coasts the motor.|

#### P 10.3.1.13 Process Data Timeout Control Place

Select the alternative control place to be used in case of a fieldbus timeout. This setting is only valid in case of timeout warning or info.

|**Default Value:**|1 (Local Control)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|112|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

<span id="page-415"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|1|Local Control|The drive is controlled by a connected control panel.|
|2|Fieldbus control|The drive is controlled via a fieldbus.|
|3|I/O control|The drive is controlled via I/O.|
|4|Combined control|The drive is controlled via a combination of I/O and fieldbus.|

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

8.12.3.2 Group 10.3.2 PROFINET

8.12.3.2.1 Group 10.3.2.1 Status S 10.3.2.1.1 PROFINET Report

<span id="page-416"></span>

**Figure 139: Report**

[For more information, see iC7-Automation PROFINET Operating Guide.](https://assets.danfoss.com/documents/latest/353018/AQ408626183394en-000101.pdf)

#### 8.12.3.2.2 Group 10.3.2.2 Configuration

#### P 10.3.2.2.1 Name of Station

Set the name of station. The PROFINET device is identified by its name of station. Each name must be unique in the network.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>7080|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read/Write|

#### 8.12.3.2.3 Group 10.3.2.3 Diagnosis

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

![](../_img/p0416-14.png){width=701px}

<span id="page-417"></span>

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

### 8.12.3.3 Group 10.3.3 Modbus

#### 8.12.3.3.1 Group 10.3.3.2 Configuration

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

<span id="page-418"></span>

|**Default Value:**|1 (Little Endian)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7063|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|Big Endian|Byte order is defined as big-endian - The most significant value to<br>the left.|
|1|Little Endian|Byte order is defined as little-endian - The least significant value to<br>the left.|

### 8.12.3.4 Group 10.3.4 EtherNet/IP

8.12.3.4.1 Group 10.3.4.1 Status

S 10.3.4.1.1 EtherNet/IP Report

![](../_img/p0418-07.png){width=388px}

**Figure 140: Report**

[For further information, see iC7-Automation EtherNet/IP Operating Guide.](https://assets.danfoss.com/documents/latest/352904/AQ456329199699en-000101.pdf)

<span id="page-419"></span>

### 8.12.3.5 Group 10.3.5 EtherCAT

#### 8.12.3.5.1 Group 10.3.5.1 Status

S 10.3.5.1 EtherCAT Report

**Figure 141: Report**

[For more information, see iC7-Automation EtherCAT Operating Guide.](https://assets.danfoss.com/documents/latest/407031/AQ481922104455en-000101.pdf)

#### 8.12.3.5.2 Group 10.3.5.2 Configuration

#### P 10.3.5.2.1 Device ID

The EtherCAT Explicit Device Identification is an optional feature for identifying an EtherCAT slave explictly. If set, the value must be unique within a network configuration.

|**Default Value:**|0|**Parameter Type:**|Range (0 — 65535)|
|---|---|---|---|
|**Parameter Number:**|7084|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

### 8.12.3.6 Group 10.3.6 OPC UA

8.12.3.6.1 Group 10.3.6.1 Status

S 10.3.6.1.1 OPC UA Report

![](../_img/p0419-13.png){width=342px}

For further information, see <u>[iC7 Series OPC UA Operating Guide.](https://assets.danfoss.com/documents/latest/519002/AQ513539982268en-000101.pdf)</u>

**Figure 142: Report**

#### 8.12.3.6.2 Group 10.3.6.2 Configuration

P 10.3.6.2.1 Interface Selection

Select Interface for OPC UA.

|**Default Value:**|1 (X0)|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|7086|**Unit:**|–|
|**Data Type:**|USINT|**Access Type:**|Read/Write|

<span id="page-420"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|None|No Interface for OPC UA.|
|1|X0|X0 Interface for OPC UA.|
|2|X1/X2|X1/X2 Interface for OPC UA.|

#### P 10.3.6.2.2 Reverse Connect URL

Set OPC UA reverse connection URL. Clear to remove the reverse connection.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>7085|**Unit:**|–|
|**Data Type:**<br>STRING|**Access Type:**|Read/Write|

<span id="page-421"></span>
