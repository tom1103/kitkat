# 7.7 36BConnectivity

<span id="page-156"></span>

![](../_img/p0156-02.png){width=92px}

### 7.6.3.3 Voltage Input X53

### P9.5.1 X53 Terminal Mode No. 4104

Select the operation mode of terminals on connector X53.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Inactive|Connector X53 does not measure anything.|
|1|AC Voltage|Connector X53 is configured to measure AC voltage.|
|2|DC Voltage|Connector X53 is configured to measure DC voltage.|

### P9.5.2 X53 Terminal Voltage Range

### No. 4105

Set the terminal voltage range for voltage measurement option connector X53.

### P9.5.3 X53 Meas. Transformer Grid-Side Voltage No. 4106

Set the grid-side winding nominal voltage of measurement transformer connected to voltage measurement option X53.

### P9.5.4 X53 Meas. Transformer Converter-Side Voltage No. 4107

Set the converter-side winding nominal voltage of measurement transformer connected to voltage measurement option X53.

### P9.5.5 X53 Meas. Transformer Phase Shift No. 4108

Set the phase shift of converter-side voltage to grid-side voltage of measurement transformer connected to voltage measurement option X53. Positive values (counterclockwise) phase-lead. Negative values (clockwise) phase-lag.

## 7.7 Connectivity

This section provides information about configuring and monitoring all types of communication interfaces as well as the communication and fieldbus protocols available. Following are the available interfaces:

- Communication interface X0 (service port).

- Communication interface X1/X2 (fieldbus ports).

- Attached communication options.

The availability of different fieldbus protocols depends on the product.

## 7.7.1 Integrated Communication

### 7.7.1.1 Communication interfaces

#### 7.7.1.1.1 Host Settings

### P10.1.1.1.1 Fully Qualified Domain Name No. 7036

Fully Qualified Domain Name. Consists of a host name label and at least 1 higher-level domain separated by the symbol "." with up to 240 characters in total. Each label contains up to 63 characters, starts with a lowercase letter and ends with alphanumeric lowercase character, and has as interior characters only alphanumeric lowercase characters and '-'.

<span id="page-157"></span>

![](../_img/p0157-02.png){width=92px}

#### 7.7.1.1.2 Ethernet Interface X0

### 7.7.1.1.2.1.1 IPv4 Settings

This is a menu screen for enabling IP configuration of the X0 interface. Check the available settings via the control panel or MyDrive® Insight.

**Note:** To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### 7.7.1.1.2.1.2 IPv4 Status

This is a menu screen containing information about the IP configuration of the X0 interface. Check the available information via the control panel or MyDrive® Insight.

#### 7.7.1.1.3 Ethernet Interface X1/X2 Settings

### 7.7.1.1.3.1.1 IPv4 Settings

This is a menu screen for enabling IP configuration of the X1/2 interface. Check the available settings via the control panel or MyDrive® Insight.

**Note:** To ensure that outgoing IP packets are routed correctly, configure the IP address of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

### 7.7.1.1.3.1.2 IPv4 Status

This is a menu screen containing information about the IP configuration of the X1/X2 interface. Check the available information via the control panel or MyDrive® Insight.

#### 7.7.1.1.4 Ethernet port X0

### 7.7.1.1.4.1 X0 Settings

### P10.1.1.4.1.1 Link configuration X0 No. 7047

Select the configuration of the Ethernet link parameters.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Auto negotiation||
|1|10 Mbps full duplex||
|2|10 Mbps half duplex||
|3|100 Mbps full duplex||
|4|100 Mbps half duplex||

#### 7.7.1.1.5 Ethernet port X1

### 7.7.1.1.5.1 X1 Settings

### P10.1.1.5.1.1 Link Configuration X1 No. 7048

Select the configuration of the Ethernet link parameters.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Auto negotiation||
|1|10 Mbps full duplex||

<span id="page-158"></span>

![](../_img/p0158-01.png){width=92px}

#### Application Guide

|**No.**|**Name**|**Description**|
|---|---|---|
|2|10 Mbps half duplex||
|3|100 Mbps full duplex||
|4|100 Mbps half duplex||

#### 7.7.1.1.6 Ethernet port X2

### 7.7.1.1.6.1 X2 Settings

### P10.1.1.6.1.1 Link Configuration X2 No. 7049

Select the configuration of the Ethernet link parameters.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Auto negotiation||
|1|10 Mbps full duplex||
|2|10 Mbps half duplex||
|3|100 Mbps full duplex||
|4|100 Mbps half duplex||

#### 7.7.1.1.7 Port Mirroring

This is a menu screen for enabling and disabling the port-mirroring function for network troubleshooting with a network analyzer tool. Check the available configurations via the control panel or MyDrive® Insight.

### 7.7.1.2 Protocols

### 7.7.1.2.1.1 PROFINET®

### 7.7.1.2.1.1.1 Status

### 7.7.1.2.1.1.1.1 PROFINET® Report

This is the PROFINET® report screen showing active PROFINET® connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

### 7.7.1.2.1.1.2 Configuration

### P10.1.2.1.2.1 Name of Station No. 7080

Set the name of station. The PROFINET® device is identified by its name of station. Each name must be unique in the network.

### 7.7.1.2.1.1.3 Diagnosis

### P10.1.2.1.3.1 Diagnostic Fault

### No. 7081

Enables diagnostic faults. When disabled, the device does not send any PROFINET® diagnosis messages of "Fault" severity when a fault is present on the device.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled|Fault diagnosis messages are not sent.|
|1|Enabled|Fault diagnosis messages are sent.|

### P10.1.2.1.3.2 Diagnostic Warning

### No. 7083

<span id="page-159"></span>

![](../_img/p0159-02.png){width=92px}

Enables diagnostic warnings. When disabled, the device does not send any PROFINET® diagnosis messages of "Maintenance required" severity when a warning is present on the device.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled|Warningdiagnosis messages are not sent.|
|1|Enabled|Warningdiagnosis messages are sent.|

### 7.7.1.2.1.2 Modbus® TCP

### 7.7.1.2.1.2.1 Configuration

### P10.1.2.2.1.1 Persistent Storage No. 7061

Select if persistent storage is active for Modbus® writes.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled|When writing to configuration parameters via a Modbus®protocol, the latest<br>written value is not stored to memory. If the converter is rebooted the latest written<br>value is lost.|
|1|Enabled|When writing to configuration parameters via a Modbus®protocol, the latest<br>written value is stored to memory. If the converter is rebooted the latest written<br>value is retained.|

**P10.1.2.2.1.2 Byte Order** Select the byte order.

### No. 7062

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Big Endian|• Decreasing byte order.<br>• The value being read/written starts from the most significant byte and ends with<br>the least significant byte of the source value.|
|1|Little Endian|• Increasing byte order.<br>• The value being read/written starts from the least significant byte and ends with<br>the most significant byte of the source value.|

### P10.1.2.2.1.3 Word Order Select the word order.

### No. 7063

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Big Endian|• Decreasing word order.<br>• The value being read/written starts from the most significant word and ends with<br>the least significant word of the source value.|
|1|Little Endian|• Increasing word order.<br>• The value being read/written starts from the least significant word and ends with<br>the most significant word of the source value.|

### 7.7.1.2.1.3 PROFINET®

### 7.7.1.2.1.3.1 Status

### 7.7.1.2.1.3.1.1 EtherNet/IP Report

This is the EtherNet/IP report screen showing active EtherNet/IP connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

<span id="page-160"></span>

![](../_img/p0160-02.png){width=92px}

### 7.7.1.2.1.4 EtherCAT®

### 7.7.1.2.1.4.1 Status

### 7.7.1.2.1.4.1.1 EtherCAT Report

This is the EtherCAT report screen showing active EtherCAT connection and configuration information. Check the available information via the control panel or MyDrive® Insight.

### 7.7.1.2.1.4.2 Configuration

**P10.3.5.1 Device ID**

### No. 7084

The EtherCAT Explicit Device Identification is an optional feature for identifying an EtherCAT follower explicitly. If set, the value must be unique within a network configuration.

### 7.7.1.2.1.5 General Settings

### P10.3.6.1 SNMP Agent No. 5907

Activates the local SNMP Agent.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled|SNMP Agent disabled.|
|1|Enabled|SNMP Agent enabled.|

## 7.7.2 RS-485 Communication OC7F3

This group contains parameters for setting up an RS-485 Communication to the drive. This menu and the associated parameters appear if an RS-485 Communication OC7F3 option board is connected to the drive.

### 7.7.2.1 RS-485 Settings

This is a menu screen for enabling RS-485 Communication settings. The configurable parameters are port address, baud rate, data frame settings, and line termination. These settings can be configured via the control panel or MyDrive® Insight. The supported selections are presented in the following table.

|**Name**|**Description**|
|---|---|
|Port Address|Set the port address of the RS-485 Communication interface between 0…247.|
|Baud Rate|Set the baud rate for the RS-485 Communication interface. Supported baud rates are:<br>1200,2400,4800,9600,19200,38400,57600 and 115200.|
||Set the desired frame settings, including number of data bits, parity, and<br>number of stop bits. Supported settings are:|
|Data Frame Settings|524289: 8 data bits, None parity, 1 stop bit<br>524290: 8 data bits, None parity, 2 stop bits<br>524545: 8 data bits, Odd parity, 1 stop bit|
||524801: 8 data bits,Evenparity,1 stopbit.|
|Line Termination|Enable or disable use of line termination resistor. This should be enabled only on last<br>drive in the RS-485 bus.|

<span id="page-161"></span>

![](../_img/p0161-02.png){width=92px}

### 7.7.2.2 Modbus® Settings

#### 7.7.2.2.1 Persistent Storage No. 7061

Select if persistent storage is active for Modbus® writes.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Disabled|When writing to configuration parameters via a Modbus® protocol, the latest<br>written value is not stored to memory. If the drive is rebooted, the latest written<br>value is lost.|
|1|Enabled|When writing to configuration parameters via a Modbus® protocol, the latest<br>written value is stored to memory. If the drive is rebooted, the latest written value is<br>retained.|

#### 7.7.2.2.2 Byte Order No. 7062 Select the byte order.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Big Endian|• Decreasing byte order.<br>• The value being read/written starts from the most significant byte and ends with<br>the least significant byte of the source value.|
|1|Little Endian|• Increasing byte order.|
|||• The value being read/written starts from the least significant byte and ends with<br>the most significant byte of the source value.|

#### 7.7.2.2.3 Word Order No. 7061 Select the word order.

|**No.**|**Name**|**Description**|
|---|---|---|
|0|Big Endian|• Decreasing word order.<br>• The value being read/written starts from the most significant word and ends with<br>the least significant word of the source value.|
|1|Little Endian|• Increasing word order.<br>• The value being read/written starts from the least significant word and ends with<br>the most significant word of the source value.|
