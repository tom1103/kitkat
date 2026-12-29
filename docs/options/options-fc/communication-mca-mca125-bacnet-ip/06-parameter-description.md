# 6 Parameter Description

## 6.1 8-7* BACnet

#### 8-70 BACnet Device Instance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>1</td><td>Parameter type:</td><td>Range, 0 - 4194302</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint32</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter a unique ID number for the BACnet device.

#### 8-72 MS/TP Max Masters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>127</td><td>Parameter type:</td><td>Range, 1 - 127</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define the address of the master which holds the highest address in this network. Decreasing this value optimizes polling for the token.

#### 8-73 MS/TP Max Info Frames

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>1</td><td>Parameter type:</td><td>Range, 1 - 65534</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define how many info/data frames the device is allowed to send while holding the token.

#### 8-74 I-AM Service

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[0] Send at power-up</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Choose whether the device should send the "I-Am" service message only at power-up or continuously with an interval of approximately 1 minute.

<span id="page-52"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>*[0]</td><td>Send at power-up</td><td></td></tr>
<tr><td>[1]</td><td>Continuously</td><td></td></tr>
</table>
</div>

#### 8-75 Initialization Password

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>Size related</td><td>Parameter type:</td><td>Range, 1 - 20</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>VisStr [20]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter the password needed for execution of Drive Re-initialization from BACnet.

#### 8-76 VFD Fault Code Mapping New

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value.</td><td>[0] Off</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

If enabled, a new mapping method of the p-VFD fault codes according to the ASHRAE BACnet standard is used.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>*[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

#### 8-77 Custom Object List

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0 N/A</td><td>Parameter type:</td><td>Array [30]</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Use this parameter for configuring custom analog value objects.

## 6.2 Parameter Group 12- Ethernet

### 6.2.1 12-0* IP Settings

#### 12-00 IP Address Assignment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>–</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type: Uint8</td><td>Change during operation: True</td><td></td><td></td></tr>
</table>
</div>

![](_img/p0052-18.png){width=701px}

<span id="page-53"></span>

Select the method for assigning the IP address.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Manual</td><td>Set the IP address in parameter 12-01 IP Address.</td></tr>
<tr><td>[1]</td><td>DHCP</td><td>Assign the IP address via DHCP server.</td></tr>
<tr><td>[2]</td><td>BOOTP</td><td>Assign the IP address via BOOTP server.</td></tr>
<tr><td>[3]</td><td>Disable</td><td></td></tr>
</table>
</div>

#### 12-01 IP Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 4294967295</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[4]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Configure the IP address of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP, [2] BOOTP, or via DIP switches.

#### 12-02 Subnet Mask

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 4294967295</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[4]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Configure the IP subnet mask of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP or [2] BOOTP.

#### 12-03 Default Gateway

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 4294967295</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[4]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

#### 12-04 DHCP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 2147483647</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[4]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: A power cycle is necessary after setting the IP parameters manually.

This parameter is read-only. It shows the IP address of the found DHCP or BOOTP server.

#### 12-05 Lease Expires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>Size related</td><td>Parameter type:</td><td>Readout</td></tr>
<tr><td>Setup:</td><td>All setups</td><td>Conversion index:</td><td>0</td></tr>
</table>
</div>

![](_img/p0053-17.png){width=720px}

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Data type:</td><td>TimeDifferenceWithDateIndication</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the lease time for the current DHCP-assigned IP address.

#### 12-06 Name Servers

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Array [2]</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[4]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

IP addresses of the domain name servers. Can be automatically assigned when using DHCP.

#### 12-07 Domain Name

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 48</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>VisStr[48]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Domain name of the attached network. Can be automatically assigned when using DHCP network.

#### 12-08 Host Name

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 48</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>VisStr[48]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: The display of the drive only shows the 1st 19 characters, but the remaining characters are stored in the drive.

Logical (given) name of the option.

#### 12-09 Physical Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 17</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>VisStr[17]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the physical (MAC) address of the option.

### 6.2.2 12-1* Ethernet Link Parameters

The following applies for the whole parameter group:

- Index [0] is used for port 1, and index [1] is used for port 2.

- For EtherCat, index [0] is for the in-port, and index [1] is for the out-port.

#### 12-10 Link Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[0] No link</td><td>Parameter type:</td><td>Readout, Array [2]</td></tr>
<tr><td>Setup:</td><td>All setups</td><td>Conversion index:</td><td>–</td></tr>
</table>
</div>

![](_img/p0054-22.png){width=701px}

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the link status of the Ethernet ports. Index [0] is used for port 1, and index [1] is used for port 2. For EtherCAT, index [0] is for the in-port, and index [1] is for the out-port.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No link</td></tr>
<tr><td>[1]</td><td>Link</td></tr>
</table>
</div>

#### 12-11 Link Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>Size related</td><td>Parameter type:</td><td>Readout, Array [2]</td></tr>
<tr><td>Setup:</td><td>All setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>TimeDifferenceWithDateIndication</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Shows the duration of the present link on each port in dd:hh:mm:ss.

#### 12-12 Auto Negotiation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[1] On<sup>(1)(1)</sup></td><td>Parameter type:</td><td>Option, Array [2]</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

_1) VLT® AutomationDrive FC 301/FC 302 has no default value._

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]*</td><td>On</td><td></td></tr>
</table>
</div>

#### 12-13 Link Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[0] None<sup>(1)(1)</sup></td><td>Parameter type:</td><td>Option, Array [2]</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

_1) VLT® AutomationDrive F 301/FC 302 has not default value._

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, [0] None is shown.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>10 Mbps</td><td></td></tr>
<tr><td>[2]</td><td>100 Mbps</td><td></td></tr>
</table>
</div>

<span id="page-56"></span>

#### 12-14 Link Duplex

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[1] Full duplex</td><td>Parameter type:</td><td>Option, Array [2]</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Half duplex</td><td></td></tr>
<tr><td>[1]*</td><td>Full duplex</td><td></td></tr>
</table>
</div>

#### 12-18 Supervisor MAC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Array [2]</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[6]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

MAC addresses of currently active supervisors.

#### 12-19 Supervisor IP Addr.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Array [2]</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[4]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

IP addresses of currently active supervisors.

### 6.2.3 12-4* Fieldbus Extension

#### 12-49 Ethernet Extended Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0hex</td><td>Parameter type:</td><td>Array [13]</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint32</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

This parameter provides extra information from Ethernet-based communication.

**Table 28: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Number of times the options have gone into Data exchange since power-up.</td></tr>
<tr><td>[1]</td><td>Fieldbus cyclic update time in µSec (0=not set).</td></tr>
<tr><td>[2]</td><td>Total number of lost cyclic frames since power-up.</td></tr>
<tr><td>[3]</td><td>Number of lost cyclic frames since power-up while the motor has been running.</td></tr>
<tr><td>[4]</td><td>Reserved.</td></tr>
<tr><td>[5]</td><td>Control word timeout in µSec (set by the PLC, hardware configuration).</td></tr>
<tr><td>[6]</td><td>CPU load %.</td></tr>
</table>
</div>

<span id="page-57"></span>

**Table 28: Parameter Index -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[7]</td><td>Reserved for future enhancements.</td></tr>
<tr><td>[8]</td><td>SPI error counter, errors since power-up (received from CC).</td></tr>
<tr><td>[9]</td><td>SPI error counter, error since power-up (received from IRT).</td></tr>
<tr><td>[10]</td><td>S2 IO controller switch counter (number of switches between primary and secondary).</td></tr>
<tr><td>[11]</td><td>S2 running on PLC1 counter in minutes.</td></tr>
<tr><td>[12]</td><td>S" running on PLC2 counter in minutes.</td></tr>
</table>
</div>

### 6.2.4 12-7* BACnet

#### 12-70 BACnet Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0hex</td><td>Parameter type:</td><td>Readout</td></tr>
<tr><td>Setup:</td><td>All setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint32</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

This parameter shows the status of the BACnet IP option.

**Table 29: Bit Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit number</strong></th><th><strong>Description</strong></th><th><strong>Value = 0</strong></th><th><strong>Value = 1</strong></th><th><strong>Comment</strong></th></tr>
<tr><td>0</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>1</td><td>Duplicate device in-stance detection</td><td>Not detected</td><td>Detected</td><td>–</td></tr>
<tr><td>2</td><td>Invalid DIP switch setting</td><td>Not detected</td><td>Detected</td><td>Read as 0.</td></tr>
<tr><td>3</td><td>Reserve</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>4</td><td>Link on port 1</td><td>No link</td><td>Link</td><td>–</td></tr>
<tr><td>5</td><td>Link on port 2</td><td>No link</td><td>Link</td><td>–</td></tr>
<tr><td>6</td><td>W34 source alarm</td><td>No error/alarm</td><td>Error or alarm</td><td>Mapped to alarm word and alarm word 2.</td></tr>
<tr><td>7</td><td>W34 IP conflict</td><td>No conflict</td><td>Conflict detected</td><td>–</td></tr>
<tr><td>8</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>9</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>10</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>11</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>12</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>13</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>14</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
<tr><td>15</td><td>Reserved</td><td>–</td><td>–</td><td>Read as 0.</td></tr>
</table>
</div>

#### 12-71 BACnet Datalink

Default value: [1] BACnet/IP

Parameter type: Option

<span id="page-58"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Select which interface BACnet/IP should use. If [0] All datalinks is selected, the BACnet/IP automatically detects which BACnet layer to use.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>All datalinks</td><td>Enables BACnet over IP and BACnet over Ethernet.</td></tr>
<tr><td>[1]*</td><td>BACnet/IP</td><td>Enables BACnet over IP and disables BACnet over Ethernet.</td></tr>
<tr><td>[2]</td><td>BACnet Ethernet</td><td>Enables BACnet over Ethernet and disables BACnet over IP.</td></tr>
</table>
</div>

#### 12-72 BACnet UDP Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>47808</td><td>Parameter type:</td><td>Range, 1 - 65535</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>False</td></tr>
</table>
</div>

Set the port number used for the UDP connection. The recommended port number is within the ranges 47808–47823 and 49152–65535.

#### 12-75 BBMD IP Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 2147483647</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[4]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Set the IP address if the remote BBMD management device. If set to 0.0.0.0, the Foreign Device function is disabled.

#### 12-76 BBMD Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>47808</td><td>Parameter type:</td><td>Range, 1 - 65535</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Set the port number of the BBMD management device that handles the broadcast messages.

#### 12-77 BBMD Reg. Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>10 s</td><td>Parameter type:</td><td>Range, 1 - 65535 s</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>False</td></tr>
</table>
</div>

Sets the registration interval at which the drive re-registers itself in the remote BBMD. The interval is set in seconds.

#### 12-78 Device ID Conflict Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0 min</td><td>Parameter type:</td><td>Range, 0 - 525600 min</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>70</td></tr>
<tr><td>Data type:</td><td>Uint32</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

![](_img/p0058-18.png){width=701px}

<span id="page-59"></span>

Set the time in minutes that should pass between a device ID conflict and the logging of the conflict. If the parameter is set to 0, logging is disabled.

#### 12-79 Message Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Readout, Array [6]</td></tr>
<tr><td>Setup:</td><td>All setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint32</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Total number of received and sent messages</td></tr>
<tr><td>[1]</td><td>Total number of received bus messages</td></tr>
<tr><td>[2]</td><td>Total number of sent messages</td></tr>
<tr><td>[3]</td><td>Total number of error messages</td></tr>
<tr><td>[4]</td><td>Total number of retired (timed out) messages</td></tr>
<tr><td>[5]</td><td>Total number of control word timeout error messages on an object.</td></tr>
</table>
</div>

### 6.2.5 12-8* Other Ethernet Services

#### 12-80 FTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[0] Disabled</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in FTP server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the built-in FTP server.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the built-in FTP server.</td></tr>
<tr><td>[2]</td><td>Enabled with TLS</td><td></td></tr>
</table>
</div>

#### 12-81 HTTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[0] Disabled</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in HTTP (web) server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the built-in HTTP (web) server.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the built-in HTTP (web) server.</td></tr>
</table>
</div>

<span id="page-60"></span>

#### 12-82 SMTP Service

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[0] Disabled</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in SMTP (e-mail) service on the option.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the SMTP (e-mail) service on the option.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the SMTP (e-mail) service on the option.</td></tr>
</table>
</div>

#### 12-83 SNMP Agent

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[1] Enabled</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Use this parameter to either enable or disable the SNMP agent.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disable the SNMP agent.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>Enable the SNMP agent.</td></tr>
</table>
</div>

#### 12-84 Address Conflict Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[1] Enabled</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Use this parameter to detect and resolve IP address conflict.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

#### 12-85 ACD Last Conflict

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Range, 0 - 2147483647</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Comversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>OctStr[35]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

The name of the IP address causing the most recent address conflict.

#### 12-86 NTP Host Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Array [2]</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
</table>
</div>

![](_img/p0060-15.png){width=701px}

<span id="page-61"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Data type:</td><td>VisStr[48]</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Enter the IPv4/IPv6 address, the FQDN, or the hostname of the NTP server.

#### 12-87 SNTP Time Sync

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>60 min</td><td>Parameter type:</td><td>Range, 1 - 65535 min</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Synchronize the clock via NTP at a defined interval.

#### 12-89 Transparent Socket Channel Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>4000</td><td>Parameter type:</td><td>Range, 0 - 65535</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Configures the TCP port number for the transient socket channel. This enables FC telegrams to be sent transiently on Ethernet via TCP. 0 indicates that the function is disabled.

### 6.2.6 12-9* Advanced Ethernet Services

#### 12-90 Cable Diagnostics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[0] Disabled</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Enables/disables advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

NOTE: The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

#### 12-91 Auto Cross Over

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>[1] Enabled</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

NOTE: Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

<span id="page-62"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

#### 12-93 Cable Error Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Array [2]</td></tr>
<tr><td>Setup:</td><td>1 setup</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint16</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

If cable diagnostics is enabled in parameter 12-90 Cable Diagnostic, the built-in switch is possible via time domain reflectometry (TDR). This is a measurement technique which detects common cabling problems such as open circuits, short circuits, and impedance mismatches or breaks in transmission cables. The distance from the option to the error is shown in meters with an accuracy of ±2 m (6.6 ft). The value 0 means no errors detected.

#### 12-96 Port Config

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>–</td><td>Parameter type:</td><td>Option</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>–</td></tr>
<tr><td>Data type:</td><td>Uint8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Normal/Disable</td><td></td></tr>
<tr><td>[1]</td><td>Mirror port 1 to 2</td><td></td></tr>
<tr><td>[2]</td><td>Mirror port 2 to 1</td><td></td></tr>
<tr><td>[10]</td><td>Port 1 disabled</td><td></td></tr>
<tr><td>[11]</td><td>Port 2 disabled</td><td></td></tr>
<tr><td>[254]</td><td>Mirror int. port to 1</td><td></td></tr>
<tr><td>[255]</td><td>Mirror int. port to 2</td><td></td></tr>
</table>
</div>

#### 12-97 QoS Priority

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>Size related</td><td>Parameter type:</td><td>Array [7]</td></tr>
<tr><td>Setup:</td><td>2 setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Int8</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

Each index sets the DSCP value of different types of QoS prioritized messages.

**Table 30: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Value</strong></th></tr>
<tr><td>[0]</td><td>59</td></tr>
<tr><td>[1]</td><td>47</td></tr>
<tr><td>[2]</td><td>55</td></tr>
</table>
</div>

<span id="page-63"></span>

**Table 30: Parameter Index -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Value</strong></th></tr>
<tr><td>[3]</td><td>47</td></tr>
<tr><td>[4]</td><td>43</td></tr>
<tr><td>[5]</td><td>31</td></tr>
<tr><td>[6]</td><td>27</td></tr>
</table>
</div>

#### 12-98 Interface Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>4000<sup>(1)(1)</sup></td><td>Parameter type:</td><td>Readout, Array [20]</td></tr>
<tr><td>Setup:</td><td>All setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint32</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102, the default value is 0._

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 31: Parameter Indices**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Octet received on the interface.</td></tr>
<tr><td>[1]</td><td>Unicast packets received on the interface.</td></tr>
<tr><td>[2]</td><td>Non-unicast packets received on the interface</td></tr>
<tr><td>[3]</td><td>Inbound packets received on the interface, but discarded.</td></tr>
<tr><td>[4]</td><td>Inbound packets that contain errors.</td></tr>
<tr><td>[5]</td><td>Incound packets with unknown protocol.</td></tr>
<tr><td>[6]</td><td>Octet sent on the interface.</td></tr>
<tr><td>[7]</td><td>Unicast packets sent on the interface.</td></tr>
<tr><td>[8]</td><td>Non-unicast packets sent on the interface.</td></tr>
<tr><td>[9]</td><td>Outbound packets discarded.</td></tr>
<tr><td>[10]</td><td>Outbound packets that contain errors.</td></tr>
</table>
</div>

#### 12-99 Media Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Default value:</td><td>0</td><td>Parameter type:</td><td>Readout, Array [10]</td></tr>
<tr><td>Setup:</td><td>All setups</td><td>Conversion index:</td><td>0</td></tr>
<tr><td>Data type:</td><td>Uint32</td><td>Change during operation:</td><td>True</td></tr>
</table>
</div>

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 32: Parameter Indices**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Alignment errors</td></tr>
<tr><td>[1]</td><td>FCS errors</td></tr>
</table>
</div>

<span id="page-64"></span>

**Table 32: Parameter Indices -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[2]</td><td>Single collisions</td></tr>
<tr><td>[3]</td><td>Multiple collisions</td></tr>
<tr><td>[4]</td><td>SQE test errors</td></tr>
<tr><td>[5]</td><td>Deferred transmissions</td></tr>
<tr><td>[6]</td><td>Late collisions</td></tr>
<tr><td>[7]</td><td>Excessive collisions</td></tr>
<tr><td>[8]</td><td>MAC transmit errors</td></tr>
<tr><td>[9]</td><td>Carrier sense errors</td></tr>
</table>
</div>

<span id="page-65"></span>
