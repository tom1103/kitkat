# 4 Configuration

## 4.1 Selecting the Fieldbus Profile

For more information about the available profiles for the application in use, see Communication Profiles and Objects.

1. Navigate to Parameters > Control Places > Fieldbus Control > Fieldbus Profile.

2. Select the fieldbus profile.

The selection affects the interpretation of the control word and status word. Selecting a profile may also automatically set specific values for certain parameters or affect control schemes. For details, refer to the application guide.

## 4.2 Configuring the Ethernet Interface

The X1 and X2 interfaces are internally connected with an Ethernet switch and share the same physical MAC layer, and the same IP settings apply to both interfaces. IPv4 settings are configured in MyDrive® Insight or in the control panel.

1. Configure IPv4 settings.

   - In MyDrive® Insight, go to Setup and Service > Interface configuration > Interface X1/X2  > IPv4 settings.

   - In the control panel, navigate to parameter group Communication Interfaces.

IMPORTANT: To ensure that outgoing IP packets are routed correctly, configure the IP addresses of the X1/ X2 interfaces to a different subnet than the IP address of the X0 interface.

**Table 16: IPv4 Settings**

|**Function**|**Value**|**Description**|
|---|---|---|
|Interface X1/X2 MAC<br>address|00:1B:08: xx:xx:xx|The MAC address of interface X1/X2. The value is read-only.|
|IPv4 addressing|Disable|Only link-local IP address in the 169.254.xxx.xxx range is active.|
|method|Static IP|A static IP address is entered manually.|
||Automatic|IP address is assigned via a DHCP or BOOTP server.|
|Requested IPv4 ad-<br>dress|xxx.xxx.xxx.xxx|IfAutomaticis selected as the IPv4 addressing method and no DHCP/<br>BOOTP server is present, the X1/X2 interface automatically configures<br>an IP address and subnet mask in the 169.254.xxx.xxx range.|
|Requested IPv4 sub-<br>net mask|xxx.xxx.xxx.xxx|The requested IPv4 subnet mask for the interface.|
|Requested IPv4 gate-<br>way address|xxx.xxx.xxx.xxx|Requested IPv4 gateway address for the interface.|
|Enable ACD|Enable<br>Disable (default)|Request to enable or disable Address Conflict Detection for the inter-<br>face.<br>The change does not take effect before a power cycle is performed. If<br>no conflicts are detected, ACD activity shows 0. If an address conflict oc-<br>curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-<br>matically assigned IP address in the 169.254.xxx.xxx range.|
|DNS server 1, 2|xxx.xxx.xxx.xxx|The user-requested Domain Name Server 1 for the interface (for manual<br>IP addressing mode only).|

<span id="page-29"></span>

**Table 17: Ethernet Port Configuration (X1/X2)**

|**Parameter name**|**Parameter number**|**Selections**|**Description**|
|---|---|---|---|
|Link Configuration X1|7048|l<br>Auto negotiation|Configures the Ethernet link|
|Link Configuration X2|7049|l<br>10 Mbps full duplex<br>l<br>10 Mbps half duplex|parameter|
|||l<br>100 Mbps full duplex||
|||l<br>100 Mbps half duplex||

## 4.3 Configuring Fieldbus Protection Settings for the Industry Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

**Table 18: Fieldbus Protection Setting Parameters for the Industry Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|

<span id="page-30"></span>

**Table 18: Fieldbus Protection Setting Parameters for the Industry Application -** (continued)

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place|112|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 19: Event Descriptions for the Industry Application**

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning. The motor can still be controlled, but with limited perfor-<br>mance.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control<br>Place - Persistent|The drive issues a warning, and the control place changes to the selected alternative while<br>the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

## 4.4 Configuring Fieldbus Protection Settings for the Motion Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

<span id="page-31"></span>

**Table 20: Fieldbus Protection Setting Parameters for the Motion Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>19<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place|112|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 21: Event Descriptions for the Motion Application**

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning. The motor can still be controlled, but with limited perfor-<br>mance.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place - Persistent|the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|

<span id="page-32"></span>

**Table 21: Event Descriptions for the Motion Application -** (continued)

|**Value**|**Description**|
|---|---|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

## 4.5 Configuring Fieldbus Protection Settings for the Active Front End Application

When using the iC7 series Active Front End application, the fieldbus profile is selected automatically.

1. Navigate to parameter group Parameters > Protections and Responses > Fieldbus Protections.

2. Configure fieldbus protection settings.

|**Table 22: Fieldbus Protection**|**Setting Parame**|**ters for the Active Front End Application**<br>||
|---|---|---|---|
|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|Fieldbus Fault Response|1304|l<br>No response<br>l<br>Info<br>l<br>Warning<br>l<br>Fault (default)<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the behavior when a fieldbus<br>fault, for example, loss of I/O connec-<br>tion occurs.|
|No Fieldbus Connection<br>Response|1305|l<br>No response (default)<br>l<br>Info<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response if there is no field-<br>bus connection.|
|Process Data Timeout<br>Response|1306|l<br>No response<br>l<br>Info (default)<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response to a process data<br>timeout.|
|Process Data Timeout<br>Delay|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set a delay for the triggering of the<br>Process Data Timeout event. If process<br>data has not been updated within this<br>delay time the event is triggered.|

<span id="page-33"></span>

**Table 22: Fieldbus Protection Setting Parameters for the Active Front End Application -** (continued)

|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Watchdog<br>Response|5244|l<br>No response<br>l<br>Info<br>l<br>Warning (default)<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the converter response for the<br>fieldbus watchdog event.|
|Fieldbus Watchdog Delay|5245|0.0–3000.0 s<br>(Default value: 5.00 s)|Set a delay for activating the fieldbus<br>watchdog event.|
|Fieldbus Watchdog Start<br>Delay|5246|0.0–3000.0 s<br>(Default value: 30.00 s)|Set a startup delay time for activat-<br>ing the fieldbus watchdog event. The<br>counter starts when the converter<br>wakes up.|

**Table 23: Event Descriptions**

|**Value**|**Description**|
|---|---|
|No response|–|
|Info|The event is logged in the event log.|
|Warning|The drive or power converter issues a warning.|
|Fault|The drive or power converter issues a fault and stops modulation.|
|Fault, open MCB|The drive or power converter issues a fault, stops modulation, and opens the main circuit<br>breaker.|

## 4.6 Configuring EtherNet/IP Scanner

Danfoss provides an electronic data sheet (EDS), which contains the necessary information for the offline configuration of EtherNet/IP communication.

1. Download the EDS files from <u>www.danfoss.com/en/products/dds/low-voltage-drives/ic7-drives/ic7-automation/#tab-software.</u>

Each iC7 series application requires its own EDS file. Check that the EDS file version is compatible with the firmware version.

2. To configure a drive with EtherNet/IP for operation with a PLC system, install the EDS file.

## 4.7 Configuring Rockwell Scanner

To configure a Rockwell (Allen-Bradley) scanner to operate with an EtherNet/IP device, the EDS file must be installed using the EDS hardware installation tool. For instructions, see the application guide <u>[iC7 Integration into Rockwell Automation Studio 5000.](https://assets.danfoss.com/documents/latest/458363/AB501135116041en-000101.pdf)</u>

## 4.8 Configuring EtherNet/IP Connections

1. Configure I/O connection settings.

For details about the I/O connection settings between the drive and Rockwell Scanner, see the application guide <u>[iC7](https://assets.danfoss.com/documents/latest/458363/AB501135116041en-000101.pdf) [Integration into Rockwell Automation Studio 5000.](https://assets.danfoss.com/documents/latest/458363/AB501135116041en-000101.pdf)</u>

2. Configure Class-1 connection settings.

<span id="page-34"></span>

The class-1 connection is a cyclic I/O connection using TCP transport. The EtherNet/IP interface supports 1 Class-1 connection, but several listen-only connections can be established if multicast is selected as the transport type. The connection is established with a forward open command. See <u>Table 24</u> for more information.

I/O assembly instances are defined process control objects with defined content comprising control and status information.

**Table 24: Assembly Instance Options**

|**Instance**|**Direction**|**Size**|**Data**|
|---|---|---|---|
|100|Originator→Target|4 bytes|l<br>Control word<br>l<br>Reference|
|110<sup>(1)(1)</sup>|Originator→Target|6 bytes|l<br>Control word<br>l<br>DC link reference %|
|130|Originator→Target|80 bytes|Freely selectable|
|150|Target→Originator|4 bytes|l<br>Status word<br>l<br>Main actual value|
|160<sup>(1)</sup>|Target→Originator|6 bytes|l<br>Status word<br>l<br>DC link actual value %|
|180|Target→Originator|80 bytes|Freely selectable|

_1) Available only in the Active Front End application._

**Table 25: Supported Connections**

|**Connection point**|**Type**|**Description**|
|---|---|---|
|EO 100/150|Exclusive Owner|The device is controlled by 1 scanner in this assembly.|
|EO 110/160<sup>(1)</sup>|||
|EO 130/180|||
|IO 100|Input Only|The scanner receives input data from the device. The data is|
|IO 130||not sent to the device.|
|LO 150|Listen Only|A Listen Only connection can be attached to an existing Ex-|
|LO 180||clusive Owner or Input Only connection.|

_1) Available only in the Active Front End application._

**Table 26: Supported Transport Types**

|**Direction**|**Transport type**|
|---|---|
|Originator→Target|Point-to-point|
|Target→Originator|l<br>Point-to-point|
||l<br>Multicast|
|Trigger|Cyclic|
|Packet rate|1 ms minimum supported|

3. Configure Class-3 connection settings.

<span id="page-35"></span>

Class-3 Connection is a cyclic connection using UDP transport. The EtherNet/IP interface supports a maximum of 6 Class-3 connections. This type of connection is used for explicit messaging. The connection is established with a forward opencommand.

**Table 27: Class-3 Connection Parameters**

|**Connection name**|**Message parameters**|
|---|---|
|Given name for the connection|Service code|
||Class|
||Instance|
||Attribute|
||Member|
||Request data|

4. Configure UCMM settings.

The Unconnected Messages, UCMM is an acyclic connection using TCP transport. This connection is used for explicit messaging. The connection is established on-the-fly and does not require a forward open-command.

**Table 28: UCMM Connection Parameters**

|**Connection name**|**Message parameters**|
|---|---|
|Unconnected messages, UCMM|Service code|
||Class|
||Instance|
||Attribute|
||Member|
||Request data|

For information on accessing CIP objects explicitly, see <u>6.1.1 Overview.</u>

## 4.9 Reference Handling

### 4.9.1 Industry and Motion Applications

The speed reference is scaled as a normalized relative value in percent (N2). The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

**Table 29: Reference Handling Parameters**

|**Parameter**|**Parameter number**|**Unit**|**Range**|
|---|---|---|---|
|Nominal Speed|402|[RPM]|0–100000|
|Positive Speed Limit|1729|[RPM]|0–35400|
|Negative Speed Limit|1728|[RPM]|-35400–0|

<span id="page-36"></span>

For some applications, reversing is not wanted.

![](_img/p0036-02.png){width=682px}

**Figure 10: Example of Fieldbus Speed Reference in iC7-Automation**

### 4.9.2 Active Front End Application

For the Active Front End application, the Main Reference [REF] and Main Actual Value [MAV] are tied to the DC-link voltage of the converter. Both of these signals are interfaced as 32-bit floating-point values. They are expressed in % of the Grid Nominal Voltage parameter (parameter number 6537).

<span id="page-37"></span>
