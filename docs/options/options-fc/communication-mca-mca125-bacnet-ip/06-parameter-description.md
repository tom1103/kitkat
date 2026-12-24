# 6 Parameter Description

## 6.1 8-7* BACnet

#### 8-70 BACnet Device Instance

|Default value:|1|Parameter type:|Range, 0 - 4194302|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|Uint32|Change during operation:|True|

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter a unique ID number for the BACnet device.

#### 8-72 MS/TP Max Masters

|Default value:|127|Parameter type:|Range, 1 - 127|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|Uint8|Change during operation:|True|

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define the address of the master which holds the highest address in this network. Decreasing this value optimizes polling for the token.

#### 8-73 MS/TP Max Info Frames

|Default value:|1|Parameter type:|Range, 1|- 65534|
|---|---|---|---|---|
|Setup:|1 setup|Conversion index:|0||
|Data type:|Uint16|Change during operation:|True||

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define how many info/data frames the device is allowed to send while holding the token.

#### 8-74 I-AM Service

|Default value:|[0] Send at power-up|Parameter type:|Option|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Choose whether the device should send the "I-Am" service message only at power-up or continuously with an interval of approximately 1 minute.

<span id="page-52"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|*[0]|Send at power-up||
|[1]|Continuously||

#### 8-75 Initialization Password

|Default value:|Size related|Parameter type:|Range, 1 - 20|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|VisStr [20]|Change during operation:|True|

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter the password needed for execution of Drive Re-initialization from BACnet.

#### 8-76 VFD Fault Code Mapping New

|Default value.|[0] Off|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|False|

NOTE: This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

If enabled, a new mapping method of the p-VFD fault codes according to the ASHRAE BACnet standard is used.

|**Option**|**Name**|**Description**|
|---|---|---|
|*[0]|Off||
|[1]|On||

#### 8-77 Custom Object List

|Default value:|0 N/A|Parameter type:|Array [30]|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|Uint16|Change during operation:|True|

Use this parameter for configuring custom analog value objects.

## 6.2 Parameter Group 12- Ethernet

### 6.2.1 12-0* IP Settings

#### 12-00 IP Address Assignment

|Default value:|–|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type: Uint8|Change during operation: True|||

![](_img/p0052-18.png){width=701px}

<span id="page-53"></span>

Select the method for assigning the IP address.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Manual|Set the IP address in parameter 12-01 IP Address .||
|[1]|DHCP|Assign the IP address via DHCP server.||
|[2]|BOOTP|Assign the IP address via BOOTP server.||
|[3]|Disable|||

#### 12-01 IP Address

|Default value:|0|Parameter type:|Range, 0 - 4294967295|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|OctStr[4]|Change during operation:|True|

Configure the IP address of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP, [2] BOOTP, or via DIP switches.

#### 12-02 Subnet Mask

|Default value:|0|Parameter type:|Range, 0 - 4294967295|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|OctStr[4]|Change during operation:|True|

Configure the IP subnet mask of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP or [2] BOOTP.

#### 12-03 Default Gateway

|Default value:|0|Parameter type:|Range, 0 - 4294967295|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|OctStr[4]|Change during operation:|True|

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

#### 12-04 DHCP Server

|Default value:|0|Parameter type:|Range, 0 - 2147483647|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|0|
|Data type:|OctStr[4]|Change during operation:|True|

NOTE: A power cycle is necessary after setting the IP parameters manually.

This parameter is read-only. It shows the IP address of the found DHCP or BOOTP server.

#### 12-05 Lease Expires

|Default value:|Size related|Parameter type:|Readout|
|---|---|---|---|
|Setup:|All setups|Conversion index:|0|

![](_img/p0053-17.png){width=720px}

<span id="page-54"></span>

|Data type:|TimeDifferenceWithDateIndication|Change during operation:<br>True|
|---|---|---|

This parameter is read-only. It shows the lease time for the current DHCP-assigned IP address.

#### 12-06 Name Servers

|Default value:|0|Parameter type:|Array [2]|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|OctStr[4]|Change during operation:|True|

IP addresses of the domain name servers. Can be automatically assigned when using DHCP.

#### 12-07 Domain Name

|Default value:|0|Parameter type:|Range, 0 - 48|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|VisStr[48]|Change during operation:|True|

Domain name of the attached network. Can be automatically assigned when using DHCP network.

#### 12-08 Host Name

|Default value:|0|Parameter type:|Range, 0 - 48|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|VisStr[48]|Change during operation:|True|

NOTE: The display of the drive only shows the 1st 19 characters, but the remaining characters are stored in the drive.

Logical (given) name of the option.

#### 12-09 Physical Address

|Default value:|0|Parameter type:|Range, 0 - 17|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|VisStr[17]|Change during operation:|True|

This parameter is read-only. It shows the physical (MAC) address of the option.

### 6.2.2 12-1* Ethernet Link Parameters

The following applies for the whole parameter group:

- Index [0] is used for port 1, and index [1] is used for port 2.

- For EtherCat, index [0] is for the in-port, and index [1] is for the out-port.

#### 12-10 Link Status

|Default value:|[0] No link|Parameter type:|Readout, Array [2]|
|---|---|---|---|
|Setup:|All setups|Conversion index:|–|

![](_img/p0054-22.png){width=701px}

<span id="page-55"></span>

|Data type:<br>Uint8|Change during operation:<br>True|
|---|---|

This parameter is read-only. It shows the link status of the Ethernet ports. Index [0] is used for port 1, and index [1] is used for port 2. For EtherCAT, index [0] is for the in-port, and index [1] is for the out-port.

|**Index**|**Description**|
|---|---|
|[0]*|No link|
|[1]|Link|

#### 12-11 Link Duration

|Default value:|Size related|Parameter type:|Readout, Array [2]|
|---|---|---|---|
|Setup:|All setups|Conversion index:|0|
|Data type:|TimeDifferenceWithDateIndication|Change during operation:|True|

Shows the duration of the present link on each port in dd:hh:mm:ss.

#### 12-12 Auto Negotiation

|Default value:|[1] On<sup>(1)(1)</sup>|Parameter type:|Option, Array [2]|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

_1) VLT® AutomationDrive FC 301/FC 302 has no default value._

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[1]*|On||

#### 12-13 Link Speed

|Default value:|[0] None<sup>(1)(1)</sup>|Parameter type:|Option, Array [2]|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

_1) VLT® AutomationDrive F 301/FC 302 has not default value._

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, [0] None is shown.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[1]|10 Mbps||
|[2]|100 Mbps||

<span id="page-56"></span>

#### 12-14 Link Duplex

|Default value:|[1] Full duplex|Parameter type:|Option, Array [2]|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Half duplex||
|[1]*|Full duplex||

#### 12-18 Supervisor MAC

|Default value:|0|Parameter type:|Array [2]|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|0|
|Data type:|OctStr[6]|Change during operation:|True|

MAC addresses of currently active supervisors.

#### 12-19 Supervisor IP Addr.

|Default value:|0|Parameter type:|Array [2]|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|0|
|Data type:|OctStr[4]|Change during operation:|True|

IP addresses of currently active supervisors.

### 6.2.3 12-4* Fieldbus Extension

#### 12-49 Ethernet Extended Status

|Default value:|0hex|Parameter type:|Array [13]|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|Uint32|Change during operation:|True|

This parameter provides extra information from Ethernet-based communication.

**Table 28: Parameter Index**

|**ID**|**Description**|
|---|---|
|[0]|Number of times the options have gone into Data exchange since power-up.|
|[1]|Fieldbus cyclic update time in µSec (0=not set).|
|[2]|Total number of lost cyclic frames since power-up.|
|[3]|Number of lost cyclic frames since power-up while the motor has been running.|
|[4]|Reserved.|
|[5]|Control word timeout in µSec (set by the PLC, hardware configuration).|
|[6]|CPU load %.|

<span id="page-57"></span>

**Table 28: Parameter Index -** (continued)

|**ID**|**Description**|
|---|---|
|[7]|Reserved for future enhancements.|
|[8]|SPI error counter, errors since power-up (received from CC).|
|[9]|SPI error counter, error since power-up (received from IRT).|
|[10]|S2 IO controller switch counter (number of switches between primary and secondary).|
|[11]|S2 running on PLC1 counter in minutes.|
|[12]|S" running on PLC2 counter in minutes.|

### 6.2.4 12-7* BACnet

#### 12-70 BACnet Status

|Default value:|0hex|Parameter type:|Readout|
|---|---|---|---|
|Setup:|All setups|Conversion index:|0|
|Data type:|Uint32|Change during operation:|True|

This parameter shows the status of the BACnet IP option.

**Table 29: Bit Descriptions**

|**Bit number**|**Description**|**Value = 0**|**Value = 1**|**Comment**|
|---|---|---|---|---|
|0|Reserved|–|–|Read as 0.|
|1|Duplicate device in-<br>stance detection|Not detected|Detected|–|
|2|Invalid DIP switch setting|Not detected|Detected|Read as 0.|
|3|Reserve|–|–|Read as 0.|
|4|Link on port 1|No link|Link|–|
|5|Link on port 2|No link|Link|–|
|6|W34 source alarm|No error/alarm|Error or alarm|Mapped to alarm word<br>and alarm word 2.|
|7|W34 IP conflict|No conflict|Conflict detected|–|
|8|Reserved|–|–|Read as 0.|
|9|Reserved|–|–|Read as 0.|
|10|Reserved|–|–|Read as 0.|
|11|Reserved|–|–|Read as 0.|
|12|Reserved|–|–|Read as 0.|
|13|Reserved|–|–|Read as 0.|
|14|Reserved|–|–|Read as 0.|
|15|Reserved|–|–|Read as 0.|

#### 12-71 BACnet Datalink

Default value: [1] BACnet/IP

Parameter type: Option

<span id="page-58"></span>

|Setup:|2 setups|Conversion index:|–|
|---|---|---|---|
|Data type:|Uint8|Change during operation:|True|

Select which interface BACnet/IP should use. If [0] All datalinks is selected, the BACnet/IP automatically detects which BACnet layer to use.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|All datalinks|Enables BACnet over IP and BACnet over Ethernet.|
|[1]*|BACnet/IP|Enables BACnet over IP and disables BACnet over Ethernet.|
|[2]|BACnet Ethernet|Enables BACnet over Ethernet and disables BACnet over IP.|

#### 12-72 BACnet UDP Port

|Default value:|47808|Parameter type:|Range, 1|- 65535|
|---|---|---|---|---|
|Setup:|2 setups|Conversion index:|0||
|Data type:|Uint16|Change during operation:|False||

Set the port number used for the UDP connection. The recommended port number is within the ranges 47808–47823 and 49152–65535.

#### 12-75 BBMD IP Address

|Default value:|0|Parameter type:|Range, 0 - 2147483647|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|OctStr[4]|Change during operation:|True|

Set the IP address if the remote BBMD management device. If set to 0.0.0.0, the Foreign Device function is disabled.

#### 12-76 BBMD Port

|Default value:|47808|Parameter type:|Range, 1|- 65535|
|---|---|---|---|---|
|Setup:|2 setups|Conversion index:|0||
|Data type:|Uint16|Change during operation:|True||

Set the port number of the BBMD management device that handles the broadcast messages.

#### 12-77 BBMD Reg. Interval

|Default value:|10 s|Parameter type:|Range,|1 - 65535 s|
|---|---|---|---|---|
|Setup:|1 setup|Conversion index:|0||
|Data type:|Uint16|Change during operation:|False||

Sets the registration interval at which the drive re-registers itself in the remote BBMD. The interval is set in seconds.

#### 12-78 Device ID Conflict Detection

|Default value:|0 min|Parameter type:|Range, 0 - 525600 min|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|70|
|Data type:|Uint32|Change during operation:|True|

![](_img/p0058-18.png){width=701px}

<span id="page-59"></span>

Set the time in minutes that should pass between a device ID conflict and the logging of the conflict. If the parameter is set to 0, logging is disabled.

#### 12-79 Message Counter

|Default value:|0|Parameter type:|Readout, Array [6]|
|---|---|---|---|
|Setup:|All setups|Conversion index:|0|
|Data type:|Uint32|Change during operation:|True|
|**Index**||**Description**||
|[0]||Total number of received and sent messages||
|[1]||Total number of received bus messages||
|[2]||Total number of sent messages||
|[3]||Total number of error messages||
|[4]||Total number of retired (timed out) messages||
|[5]||Total number of control word timeout error messages on an object.||

### 6.2.5 12-8* Other Ethernet Services

#### 12-80 FTP Server

|Default value:|[0] Disabled|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Enables/disables the built-in FTP server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in FTP server.|
|[1]|Enabled|Enable the built-in FTP server.|
|[2]|Enabled with TLS||

#### 12-81 HTTP Server

|Default value:|[0] Disabled|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Enables/disables the built-in HTTP (web) server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in HTTP (web) server.|
|[1]|Enabled|Enable the built-in HTTP (web) server.|

<span id="page-60"></span>

#### 12-82 SMTP Service

|Default value:|[0] Disabled|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Enables/disables the built-in SMTP (e-mail) service on the option.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]*|Disabled|Disable the SMTP (e-mail) service on the option.||
|[1]|Enabled|Enable the SMTP (e-mail) service on the option.||

#### 12-83 SNMP Agent

|Default value:|[1] Enabled|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Use this parameter to either enable or disable the SNMP agent.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Disabled|Disable the SNMP agent.||
|[1]*|Enabled|Enable the SNMP agent.||

#### 12-84 Address Conflict Detection

|Default value:|[1] Enabled|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Use this parameter to detect and resolve IP address conflict.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

#### 12-85 ACD Last Conflict

|Default value:|0|Parameter type:|Range, 0 - 2147483647|
|---|---|---|---|
|Setup:|2 setups|Comversion index:|0|
|Data type:|OctStr[35]|Change during operation:|True|

The name of the IP address causing the most recent address conflict.

#### 12-86 NTP Host Server

|Default value:|0|Parameter type:|Array [2]|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|

![](_img/p0060-15.png){width=701px}

<span id="page-61"></span>

|Data type:<br>VisStr[48]|Change during operation:<br>True|
|---|---|

Enter the IPv4/IPv6 address, the FQDN, or the hostname of the NTP server.

#### 12-87 SNTP Time Sync

|Default value:|60 min|Parameter type:|Range, 1 - 65535 min|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|Uint16|Change during operation:|True|

Synchronize the clock via NTP at a defined interval.

#### 12-89 Transparent Socket Channel Port

|Default value:|4000|Parameter type:|Range, 0 - 65535|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|0|
|Data type:|Uint16|Change during operation:|True|

Configures the TCP port number for the transient socket channel. This enables FC telegrams to be sent transiently on Ethernet via TCP. 0 indicates that the function is disabled.

### 6.2.6 12-9* Advanced Ethernet Services

#### 12-90 Cable Diagnostics

|Default value:|[0] Disabled|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Enables/disables advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

NOTE: The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

#### 12-91 Auto Cross Over

|Default value:|[1] Enabled|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

NOTE: Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

<span id="page-62"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

#### 12-93 Cable Error Length

|Default value:|0|Parameter type:|Array [2]|
|---|---|---|---|
|Setup:|1 setup|Conversion index:|0|
|Data type:|Uint16|Change during operation:|True|

If cable diagnostics is enabled in parameter 12-90 Cable Diagnostic, the built-in switch is possible via time domain reflectometry (TDR). This is a measurement technique which detects common cabling problems such as open circuits, short circuits, and impedance mismatches or breaks in transmission cables. The distance from the option to the error is shown in meters with an accuracy of ±2 m (6.6 ft). The value 0 means no errors detected.

#### 12-96 Port Config

|Default value:|–|Parameter type:|Option|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|–|
|Data type:|Uint8|Change during operation:|True|

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Normal/Disable||
|[1]|Mirror port 1 to 2||
|[2]|Mirror port 2 to 1||
|[10]|Port 1 disabled||
|[11]|Port 2 disabled||
|[254]|Mirror int. port to 1||
|[255]|Mirror int. port to 2||

#### 12-97 QoS Priority

|Default value:|Size related|Parameter type:|Array [7]|
|---|---|---|---|
|Setup:|2 setups|Conversion index:|0|
|Data type:|Int8|Change during operation:|True|

Each index sets the DSCP value of different types of QoS prioritized messages.

**Table 30: Parameter Index**

|**Index**|**Value**|
|---|---|
|[0]|59|
|[1]|47|
|[2]|55|

<span id="page-63"></span>

**Table 30: Parameter Index -** (continued)

|**Index**|**Value**|
|---|---|
|[3]|47|
|[4]|43|
|[5]|31|
|[6]|27|

#### 12-98 Interface Counters

|Default value:|4000<sup>(1)(1)</sup>|Parameter type:|Readout, Array [20]|
|---|---|---|---|
|Setup:|All setups|Conversion index:|0|
|Data type:|Uint32|Change during operation:|True|

_1) For VLT® HVAC Drive FC 102, the default value is 0._

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 31: Parameter Indices**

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

#### 12-99 Media Counters

|Default value:|0|Parameter type:|Readout, Array [10]|
|---|---|---|---|
|Setup:|All setups|Conversion index:|0|
|Data type:|Uint32|Change during operation:|True|

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 32: Parameter Indices**

|**Index**|**Description**|
|---|---|
|[0]|Alignment errors|
|[1]|FCS errors|

<span id="page-64"></span>

**Table 32: Parameter Indices -** (continued)

|**Index**|**Description**|
|---|---|
|[2]|Single collisions|
|[3]|Multiple collisions|
|[4]|SQE test errors|
|[5]|Deferred transmissions|
|[6]|Late collisions|
|[7]|Excessive collisions|
|[8]|MAC transmit errors|
|[9]|Carrier sense errors|

<span id="page-65"></span>
