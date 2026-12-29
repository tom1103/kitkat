# Group 10 Connectivity

## Connectivity Overview

This section provides information about configuring and monitoring all types of communication interfaces as well as the communication and fieldbus protocols available. Following are the available interfaces:

- Communication interface X0 (service port)

- Communication interface X1/X2 (fieldbus ports)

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

<span id="page-347"></span>

Fully Qualified Domain Name. Consists of a host name label and at least 1 higher-level domain separated by the symbol "." with up to 240 characters in total. Each label contains upto 63 characters and starts with a lowercase letter and ends with alphanumeric lowercase character and have as interior characters only alphanumeric lowercase characters and '-'.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7036</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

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

<span id="page-348"></span>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Auto negotiation)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7047</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

![](../_img/p0348-34.png){width=701px}

<span id="page-349"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Auto negotiation</td><td>The drive handles the speed and duplex settings.</td></tr>
<tr><td>1</td><td>10 Mbps full duplex</td><td>10 Mbps with full duplex.</td></tr>
<tr><td>2</td><td>10 Mbps half duplex</td><td>10 Mbps with half duplex.</td></tr>
<tr><td>3</td><td>100 Mbps full duplex</td><td>100 Mbps with full duplex.</td></tr>
<tr><td>4</td><td>100 Mbps half duplex</td><td>100 Mbps with half duplex.</td></tr>
</table>
</div>

#### P 10.2.4.2.6 Enable Ethernet Port X0

Enable or disable Ethernet port X0. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public or unsecured area.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7053</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
<tr><td>2</td><td>Disabled</td><td>Disables the function.</td></tr>
</table>
</div>

### Group 10.2.5 Ethernet port X1

### Group 10.2.5.2 X1 Settings

#### P 10.2.5.2.5 Link Configuration X1

Select the configuration of the Ethernet link parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Auto negotiation)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7048</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Auto negotiation</td><td>The drive handles the speed and duplex settings.</td></tr>
<tr><td>1</td><td>10 Mbps full duplex</td><td>10 Mbps with full duplex.</td></tr>
<tr><td>2</td><td>10 Mbps half duplex</td><td>10 Mbps with half duplex.</td></tr>
<tr><td>3</td><td>100 Mbps full duplex</td><td>100 Mbps with full duplex.</td></tr>
<tr><td>4</td><td>100 Mbps half duplex</td><td>100 Mbps with half duplex.</td></tr>
</table>
</div>

#### P 10.2.5.2.6 Enable Ethernet Port X1

Enable or disable Ethernet port X1. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public or unsecured area.

<span id="page-350"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7054</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
<tr><td>2</td><td>Disabled</td><td>Disables the function.</td></tr>
</table>
</div>

### Group 10.2.6 Ethernet port X2

### Group 10.2.6.2 X2 Settings

#### P 10.2.6.2.5 Link Configuration X2

Select the configuration of the Ethernet link parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Auto negotiation)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7049</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Auto negotiation</td><td>The drive handles the speed and duplex settings.</td></tr>
<tr><td>1</td><td>10 Mbps full duplex</td><td>10 Mbps with full duplex.</td></tr>
<tr><td>2</td><td>10 Mbps half duplex</td><td>10 Mbps with half duplex.</td></tr>
<tr><td>3</td><td>100 Mbps full duplex</td><td>100 Mbps with full duplex.</td></tr>
<tr><td>4</td><td>100 Mbps half duplex</td><td>100 Mbps with half duplex.</td></tr>
</table>
</div>

#### P 10.2.6.2.6 Enable Ethernet Port X2

Enable or disable Ethernet port X2. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public or unsecured area.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7055</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
<tr><td>2</td><td>Disabled</td><td>Disables the function.</td></tr>
</table>
</div>

### Group 10.2.7 Port Mirroring

S 10.2.7 Port Mirroring

<span id="page-351"></span>

Enable/disable the port-mirroring function for network troubleshooting with a network analyzer tool.

![](../_img/p0351-02.png){width=618px}

**Figure 97: Port Mirroring**

#### Group 10.2.8 RS485 Port X4

S Screen Not Found. ID = 9801414

### Group 10.3 Protocols

#### Group 10.3.1 General Settings

##### P 10.3.1.2 Fieldbus Profile

Select the fieldbus profile. The selection affects the interpretation of the control word and status word.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>101;401</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1301</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>101</td><td>iC Speed Profile</td><td>The fieldbus control word and status word are interpretated according the iC Speed Profile definition.</td></tr>
<tr><td>201</td><td>PROFIdrive Standard Telegram 1</td><td>The fieldbus control word and status word are interpretated according to the PROFIdrive Standard Telegram 1 standard.</td></tr>
<tr><td>401</td><td>BACnet Profile</td><td>Select this profile when using BACnet.</td></tr>
</table>
</div>

##### P 10.3.1.3 Fieldbus Fault Response

Select the behavior when a fieldbus fault occurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Info)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1303</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-352"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

##### P 10.3.1.4 No Fieldbus Connection Response

Select the response in case there is no fieldbus connection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Info)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1327</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

##### P 10.3.1.6 Process Data Timeout Time

Set the timeout time. If process data is not received within the time set, a process data timeout is triggered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>60</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 18000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1340</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.1.12 Process Data Timeout Response

Select the response to a process data timeout.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Info)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1341</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>5</td><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active.<br>The control place will change back to the original one when the fieldbus process data returns.</td></tr>
</table>
</div>

<span id="page-353"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6</td><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

##### P 10.3.1.13 Process Data Timeout Control Place

Select the alternative control place to be used in case of a fieldbus timeout. This setting is only valid in case of timeout warning or info.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Local Control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>112</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Local Control</td><td>The drive is controlled by a connected control panel.</td></tr>
<tr><td>2</td><td>Fieldbus Control</td><td>The drive is controlled via a fieldbus.</td></tr>
<tr><td>3</td><td>I/O control</td><td>The drive is controlled via I/O.</td></tr>
<tr><td>4</td><td>Combined Control</td><td>The drive is controlled via a combination of I/O and fieldbus.</td></tr>
</table>
</div>

##### P 10.3.1.14 SNMP Agent

Activate the local SNMP Agent.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5907</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

Group 10.3.2 PROFINET

Group 10.3.2.1 Status

S 10.3.2.1.1 PROFINET Report

<span id="page-354"></span>

**Figure 98: Report**

[For more information, see iC7-Automation PROFINET Operating Guide.](https://assets.danfoss.com/documents/latest/353018/AQ408626183394en-000101.pdf)

#### Group 10.3.2.2 Configuration

##### P 10.3.2.2.1 Name of Station

Set the name of station. The PROFINET device is identified by its name of station. Each name must be unique in the network.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7080</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### Group 10.3.2.3 Diagnosis

##### P 10.3.2.3.1 Diagnostic Fault

Enables diagnostic fault. When disabled the device will not send any PROFINET diagnosis message with severity "Fault" when a fault is present on device.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7081</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

![](../_img/p0354-14.png){width=701px}

<span id="page-355"></span>

##### P 10.3.2.3.2 Diagnostic Warning

Enables diagnostic warning. When disabled the device will not send any PROFINET diagnosis message with severity "Maintenance required" when a warning is present on device.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7083</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

#### Group 10.3.3 Modbus

#### Group 10.3.3.2 Configuration

##### P 10.3.3.2.1 Persistent Storage

Select if persistent storage is active for Modbus writes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Disabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7061</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Modbus writings are not written to persistent storage.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Modbus writings are written to persistent storage.</td></tr>
</table>
</div>

##### P 10.3.3.2.3 Byte Order

Select the byte order.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Big Endian)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7062</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Big Endian</td><td>Byte order is defined as big-endian - The most significant value to the left.</td></tr>
<tr><td>1</td><td>Little Endian</td><td>Byte order is defined as little-endian - The least significant value to the left.</td></tr>
</table>
</div>

##### P 10.3.3.2.4 Word Order

Select the word order.

<span id="page-356"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Little Endian)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7063</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Big Endian</td><td>Byte order is defined as big-endian - The most significant value to the left.</td></tr>
<tr><td>1</td><td>Little Endian</td><td>Byte order is defined as little-endian - The least significant value to the left.</td></tr>
</table>
</div>

#### Group 10.3.4 EtherNet/IP

Group 10.3.4.1 Status

S 10.3.4.1.1 EtherNet/IP Report

![](../_img/p0356-07.png){width=388px}

**Figure 99: Report**

[For further information, see iC7-Automation EtherNet/IP Operating Guide.](https://assets.danfoss.com/documents/latest/352904/AQ456329199699en-000101.pdf)

<span id="page-357"></span>

#### Group 10.3.5 EtherCAT

#### Group 10.3.5.1 Status

##### S 10.3.5.2.1 EtherCAT Report

[For more information, see iC7-Automation EtherCAT Operating Guide.](https://assets.danfoss.com/documents/latest/407031/AQ481922104455en-000101.pdf)

#### Group 10.3.5.2 Configuration

##### P 10.3.5.2.1 Device ID

The EtherCAT Explicit Device Identification is an optional feature for identifying an EtherCAT slave explictly. If set, the value must be unique within a network configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7084</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### Group 10.3.7 BACnet

#### Group 10.3.7.1 Status

##### P 10.3.7.1.1 Total Messages

For every message, whether it is transmitted or received, this counter increments by 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6250</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.1.2 Transmitted Messages

For every transmitted message this counter increments by 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6251</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.1.3 Received Messages

For every received message this counter increments by 1, whether or not the message is valid.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6252</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.1.4 Valid Received Messages

For every received valid message this counter increments by 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6253</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0357-23.png){width=720px}

<span id="page-358"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.1.5 Invalid Received Messages

For every received invalid message this counter increments by 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 4294967295)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6254</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### Group 10.3.7.2 Configuration

##### P 10.3.7.2.1 Device Instance

Device instance for BACnet.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 4194303)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7100</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.2 Max Manager

The maximum number of managers that can be configured in the BACnet network.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>32</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 127)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7101</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.3 Max Info Frames

The maximum number of information frames that a BACnet device can send or receive in a single transmission.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (1 — 255)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7102</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.4 "I-AM" Service

Select whether the device sends the "I-Am" service message only at powerup or continuously with an interval of approximately 1 min.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Send at Power-up)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7103</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Send at Power-up</td><td>Sending the BACnet I am service message at power-up.</td></tr>
<tr><td>1</td><td>Continuously</td><td>Sending the BACnet I am service message continuously.</td></tr>
</table>
</div>

P 10.3.7.2.6 APDU Segment Timeout

<span id="page-359"></span>

Enter the wait time for a device to acknowledge the transmitted segment.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>5000</td><td><strong>Parameter Type:</strong></td><td>Range (3000 — 10000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7105</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.7 APDU Timeout

Set the wait time for a device to receive a response after a message sent.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>6000</td><td><strong>Parameter Type:</strong></td><td>Range (5000 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7106</td><td><strong>Unit:</strong></td><td>ms</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.8 Number Of APDU Retries

Set the maximum number of times the system attempts to resend an APDU if an acknowledge is not received.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>3</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 255)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7109</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.9 Daylight Saving Status

Indicates whether daylight savings time is in effect at the BACnet device location.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Range (False — True)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7107</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.10 UTC Offset

Set time zone adjustment from Coordinated Universal Time (UTC). The adjustment is measured in minutes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (-1440 — 1440)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7110</td><td><strong>Unit:</strong></td><td>min</td></tr>
<tr><td><strong>Data Type:</strong></td><td>INT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.11 Character Format

Represents the character format of BACnet. The only supported values are 0 = ANSI_X34/UTF8 and 5 =ISO8859.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (ANSI_X3.4/UTF8)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7111</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>ANSI_X3.4/UTF8</td><td></td></tr>
<tr><td>5</td><td>ISO8859</td><td></td></tr>
</table>
</div>

![](../_img/p0359-20.png){width=720px}

<span id="page-360"></span>

##### P 10.3.7.2.12 BACnet Password

Set the password needed to control the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7112</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.13 BACnet/IP UDP Port

Set the UDP port for BACnet/IP. It is recommended to use a port number in the range of 47808-47823 or 49152-65535.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>47808</td><td><strong>Parameter Type:</strong></td><td>Range (47808 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7113</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.14 BACnet Connection Timeout

Set the BACnet timeout time. If BACnet data is not received within the time set, a BACnet connection timeout is triggered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>60</td><td><strong>Parameter Type:</strong></td><td>Range (10 — 18000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6448</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

##### P 10.3.7.2.15 BACnet Timeout Control Place

Select the alternative control place to be used in case of BACnet timeout. This setting is only valid in case of a timeout warning or info.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Local Control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4877</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Local Control</td><td>The drive is controlled by a connected control panel.</td></tr>
<tr><td>2</td><td>Fieldbus Control</td><td>The drive is controlled via a fieldbus.</td></tr>
<tr><td>3</td><td>I/O control</td><td>The drive is controlled via I/O.</td></tr>
<tr><td>4</td><td>Combined Control</td><td>The drive is controlled via a combination of I/O and fieldbus.</td></tr>
</table>
</div>

##### P 10.3.7.2.16 BACnet Timeout Response

Select the response to a BACnet data timeout.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Info)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4587</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-361"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>5</td><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active.<br>The control place will change back to the original one when the fieldbus process data returns.</td></tr>
<tr><td>6</td><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

<span id="page-362"></span>
