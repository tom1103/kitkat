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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7036</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Auto negotiation)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7047</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

#### P 10.2.4.2.6 Enable Ethernet Port X0

Enable or disable Ethernet port X0. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public/unsecured area.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Enabled)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7053</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0410-26.png){width=701px}

<span id="page-411"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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

### 8.12.2.5 Group 10.2.5 Ethernet port X1

#### 8.12.2.5.1 Group 10.2.5.2 X1 Settings

P 10.2.5.2.5 Link Configuration X1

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

Enable or disable Ethernet port X1. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public/unsecured area.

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

### 8.12.2.6 Group 10.2.6 Ethernet port X2

#### 8.12.2.6.1 Group 10.2.6.2 X2 Settings

P 10.2.6.2.5 Link Configuration X2

Select the configuration of the Ethernet link parameters.

<span id="page-412"></span>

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

Enable or disable Ethernet port X2. Disabling Ethernet ports in a product is a best practice for security, network stability, and resource management, particularly when the device is physically accessible to unauthorized individuals or located in a public/unsecured area.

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>101 (iC Speed Profile)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1301</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>101</td><td>iC Speed Profile</td><td>The fieldbus control word and status word are interpretated according the iC Speed Profile definition.</td></tr>
<tr><td>102</td><td>iC Motion Profile</td><td>The fieldbus control word and status word are interpreted according the iC Motion Profile definition.</td></tr>
<tr><td>201</td><td>PROFIdrive Standard Telegram 1</td><td>The fieldbus control word and status word are interpretated according to the PROFIdrive Standard Telegram 1 standard.</td></tr>
<tr><td>302</td><td>CiA402 Velocity Mode</td><td>The fieldbus control word and status word are interpreted according to the CiA402 Velocity Mode standard.</td></tr>
</table>
</div>

#### P 10.3.1.3 Fieldbus Fault Response

Select the behavior when a fieldbus fault occurs.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Info)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1303</td><td><strong>Unit:</strong></td><td>–</td></tr>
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

#### P 10.3.1.4 No Fieldbus Connection Response

Select the response in case there is no fieldbus connection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Info)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1327</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-414"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>3</td><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 10.3.1.6 Process Data Timeout Time

Set the timeout time. If process data is not received within the time set, a process data timeout is triggered.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 18000)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>1340</td><td><strong>Unit:</strong></td><td>s</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 10.3.1.12 Process Data Timeout Response

Select the response to a process data timeout.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>10 (Fault)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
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
<tr><td>6</td><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to<br>the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
<tr><td>9</td><td>Fault, ramp to coast</td><td>Issues a fault, ramps down, and coast.</td></tr>
<tr><td>10</td><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
</table>
</div>

#### P 10.3.1.13 Process Data Timeout Control Place

Select the alternative control place to be used in case of a fieldbus timeout. This setting is only valid in case of timeout warning or info.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Local Control)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>112</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-415"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1</td><td>Local Control</td><td>The drive is controlled by a connected control panel.</td></tr>
<tr><td>2</td><td>Fieldbus control</td><td>The drive is controlled via a fieldbus.</td></tr>
<tr><td>3</td><td>I/O control</td><td>The drive is controlled via I/O.</td></tr>
<tr><td>4</td><td>Combined control</td><td>The drive is controlled via a combination of I/O and fieldbus.</td></tr>
</table>
</div>

#### P 10.3.1.14 SNMP Agent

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

8.12.3.2 Group 10.3.2 PROFINET

8.12.3.2.1 Group 10.3.2.1 Status S 10.3.2.1.1 PROFINET Report

<span id="page-416"></span>

**Figure 139: Report**

[For more information, see iC7-Automation PROFINET Operating Guide.](https://assets.danfoss.com/documents/latest/353018/AQ408626183394en-000101.pdf)

#### 8.12.3.2.2 Group 10.3.2.2 Configuration

#### P 10.3.2.2.1 Name of Station

Set the name of station. The PROFINET device is identified by its name of station. Each name must be unique in the network.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7080</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### 8.12.3.2.3 Group 10.3.2.3 Diagnosis

#### P 10.3.2.3.1 Diagnostic Fault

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

![](../_img/p0416-14.png){width=701px}

<span id="page-417"></span>

#### P 10.3.2.3.2 Diagnostic Warning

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

### 8.12.3.3 Group 10.3.3 Modbus

#### 8.12.3.3.1 Group 10.3.3.2 Configuration

#### P 10.3.3.2.1 Persistent Storage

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

#### P 10.3.3.2.3 Byte Order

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

#### P 10.3.3.2.4 Word Order

Select the word order.

<span id="page-418"></span>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7084</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

### 8.12.3.6 Group 10.3.6 OPC UA

8.12.3.6.1 Group 10.3.6.1 Status

S 10.3.6.1.1 OPC UA Report

![](../_img/p0419-13.png){width=342px}

For further information, see <u>[iC7 Series OPC UA Operating Guide.](https://assets.danfoss.com/documents/latest/519002/AQ513539982268en-000101.pdf)</u>

**Figure 142: Report**

#### 8.12.3.6.2 Group 10.3.6.2 Configuration

P 10.3.6.2.1 Interface Selection

Select Interface for OPC UA.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (X0)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7086</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-420"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>No Interface for OPC UA.</td></tr>
<tr><td>1</td><td>X0</td><td>X0 Interface for OPC UA.</td></tr>
<tr><td>2</td><td>X1/X2</td><td>X1/X2 Interface for OPC UA.</td></tr>
</table>
</div>

#### P 10.3.6.2.2 Reverse Connect URL

Set OPC UA reverse connection URL. Clear to remove the reverse connection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7085</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-421"></span>
