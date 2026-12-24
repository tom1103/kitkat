# 5 Modbus Configuration

## 5.1 Selecting the Fieldbus Profile

For more information about the available profiles for the application in use, see Communication Profiles and Objects.

1. Navigate to Parameters > Control Places > Fieldbus Control > Fieldbus Profile.

2. Select the fieldbus profile.

The selection affects the interpretation of the control word and status word. Selecting a profile may also automatically set specific values for certain parameters or affect control schemes. For details, refer to the application guide.

## 5.2 Configuring Fieldbus Protection Settings for the Industry Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

**Table 22: Fieldbus Protection Setting Parameters for the Industry Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>23<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>23<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|

<span id="page-33"></span>

**Table 22: Fieldbus Protection Setting Parameters for the Industry Application -** (continued)

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>23<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place|112|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 23: Event Descriptions for the Industry Application**

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning. The motor can still be controlled, but with limited perfor-<br>mance.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control<br>Place - Persistent|The drive issues a warning, and the control place changes to the selected alternative while<br>the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

## 5.3 Configuring Fieldbus Protection Settings for the Motion Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

<span id="page-34"></span>

**Table 24: Fieldbus Protection Setting Parameters for the Motion Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>23<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>23<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>23<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place|112|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 25: Event Descriptions for the Motion Application**

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning. The motor can still be controlled, but with limited perfor-<br>mance.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place - Persistent|the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|

<span id="page-35"></span>

**Table 25: Event Descriptions for the Motion Application -** (continued)

|**Value**|**Description**|
|---|---|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

## 5.4 Configuring Fieldbus Protection Settings for the Active Front End Application

When using the iC7 series Active Front End application, the fieldbus profile is selected automatically.

1. Navigate to parameter group Parameters > Protections and Responses > Fieldbus Protections.

2. Configure fieldbus protection settings.

|**Table 26: Fieldbus Protection**|**Setting Parameters for the Active Front End Application<br>**|||
|---|---|---|---|
|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|Fieldbus Fault Response|1304|l<br>No response<br>l<br>Info<br>l<br>Warning<br>l<br>Fault (default)<br>l<br>Fault, open MCB<br>SeeTable<br>27<br>for descriptions of the<br>events.|Select the behavior when a fieldbus<br>fault, for example, loss of I/O connec-<br>tion occurs.|
|No Fieldbus Connection<br>Response|1305|l<br>No response (default)<br>l<br>Info<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>27<br>for descriptions of the<br>events.|Select the response if there is no field-<br>bus connection.|
|Process Data Timeout<br>Response|1306|l<br>No response<br>l<br>Info (default)<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>27<br>for descriptions of the<br>events.|Select the response to a process data<br>timeout.|
|Process Data Timeout<br>Delay|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set a delay for the triggering of the<br>Process Data Timeout event. If process<br>data has not been updated within this<br>delay time the event is triggered.|

<span id="page-36"></span>

**Table 26: Fieldbus Protection Setting Parameters for the Active Front End Application -** (continued)

|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Watchdog<br>Response|5244|l<br>No response<br>l<br>Info<br>l<br>Warning (default)<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>27<br>for descriptions of the<br>events.|Select the converter response for the<br>fieldbus watchdog event.|
|Fieldbus Watchdog Delay|5245|0.0–3000.0 s<br>(Default value: 5.00 s)|Set a delay for activating the fieldbus<br>watchdog event.|
|Fieldbus Watchdog Start<br>Delay|5246|0.0–3000.0 s<br>(Default value: 30.00 s)|Set a startup delay time for activat-<br>ing the fieldbus watchdog event. The<br>counter starts when the converter<br>wakes up.|

**Table 27: Event Descriptions**

|**Value**|**Description**|
|---|---|
|No response|–|
|Info|The event is logged in the event log.|
|Warning|The drive or power converter issues a warning.|
|Fault|The drive or power converter issues a fault and stops modulation.|
|Fault, open MCB|The drive or power converter issues a fault, stops modulation, and opens the main circuit<br>breaker.|

## 5.5 Reference Handling

### 5.5.1 Industry and Motion Applications

The speed reference is scaled as a normalized relative value in percent (N2). The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

**Table 28: Reference Handling Parameters**

|**Parameter**|**Parameter number**|**Unit**|**Range**|
|---|---|---|---|
|Nominal Speed|402|[RPM]|0–100000|
|Positive Speed Limit|1729|[RPM]|0–35400|
|Negative Speed Limit|1728|[RPM]|-35400–0|

For some applications, reversing is not wanted.

<span id="page-37"></span>

![](_img/p0037-01.png){width=682px}

**Figure 10: Example of Fieldbus Speed Reference in iC7-Automation**

### 5.5.2 Active Front End Application

For the Active Front End application, the Main Reference [REF] and Main Actual Value [MAV] are tied to the DC-link voltage of the converter. Both of these signals are interfaced as 32-bit floating-point values. They are expressed in % of the Grid Nominal Voltage parameter (parameter number 6537).

## 5.6 Configuring the Ethernet Interface

The X1 and X2 interfaces are internally connected with an Ethernet switch and share the same physical MAC layer, and the same IP settings apply to both interfaces. IPv4 settings are configured in MyDrive® Insight or in the control panel.

1. Configure IPv4 settings.

   - In MyDrive® Insight, go to Setup and Service > Interface configuration > Interface X1/X2  > IPv4 settings.

   - In the control panel, navigate to parameter group Communication Interfaces.

IMPORTANT: To ensure that outgoing IP packets are routed correctly, configure the IP addresses of the X1/ X2 interfaces to a different subnet than the IP address of the X0 interface.

**Table 29: IPv4 Settings**

|**Function**|**Value**|**Description**|
|---|---|---|
|Interface X1/X2 MAC<br>address|00:1B:08: xx:xx:xx|The MAC address of interface X1/X2. The value is read-only.|
|IPv4 addressing|Disable|Only link-local IP address in the 169.254.xxx.xxx range is active.|
|method|Static IP|A static IP address is entered manually.|
||Automatic|IP address is assigned via a DHCP or BOOTP server.|
|Requested IPv4 ad-<br>dress|xxx.xxx.xxx.xxx|IfAutomaticis selected as the IPv4 addressing method and no DHCP/<br>BOOTP server is present, the X1/X2 interface automatically configures<br>an IP address and subnet mask in the 169.254.xxx.xxx range.|
|Requested IPv4 sub-<br>net mask|xxx.xxx.xxx.xxx|The requested IPv4 subnet mask for the interface.|
|Requested IPv4 gate-<br>way address|xxx.xxx.xxx.xxx|Requested IPv4 gateway address for the interface.|

<span id="page-38"></span>

**Table 29: IPv4 Settings -** (continued)

|**Function**|**Value**|**Description**|
|---|---|---|
|Enable ACD|Enable|Request to enable or disable Address Conflict Detection for the inter-|
||Disable (default)|face.<br>The change does not take effect before a power cycle is performed. If<br>no conflicts are detected, ACD activity shows 0. If an address conflict oc-<br>curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-<br>matically assigned IP address in the 169.254.xxx.xxx range.|
|DNS server 1, 2|xxx.xxx.xxx.xxx|The user-requested Domain Name Server 1 for the interface (for manual<br>IP addressing mode only).|

**Table 30: Ethernet Port Configuration (X1/X2)**

|**Parameter name**|**Parameter number**|**Selections**|**Description**|
|---|---|---|---|
|Link Configuration X1|7048|l<br>Auto negotiation|Configures the Ethernet link|
|Link Configuration X2|7049|l<br>10 Mbps full duplex<br>l<br>10 Mbps half duplex|parameter|
|||l<br>100 Mbps full duplex||
|||l<br>100 Mbps half duplex||

## 5.7 Configuring Parallel Redundancy Protocol

The parallel Redundancy Protocol (PRP) is based on the parallel transmission of information by sending duplicate frames to 2 independent network infrastructures known as LAN A and LAN B. Each PRP node has a connection to each of the networks called double attached nodes (DAN) in PRP terminology.

PRP is implemented in the end devices only. The Ethernet switches in the network have no specific PRP capabilities. Standard devices with a single network interface are referred to as single attached nodes (SAN) and can by default be connected directly to 1 of the 2 networks. Alternatively, a SAN can be connected via a redundancy box (RedBox) that connects 1 or more SANs to both LAN A and LAN B networks.

1. In MyDrive® Insight, go to Interface configuration > Ethernet Redundancy > PRP > Settings to configure PRP settings.

|**Function**|**Value**|**Description**|
|---|---|---|
|PRP Interface|l<br>Disabled (default)|Enables or disables PRP on the X1/X2 interface.|
||l<br>Enabled X1/X2||
|Enable VLAN|l<br>Disabled (default)|Enables or disables the transmissions of VLAN ID in the PRP supervision|
||l<br>Enabled|frames.|
|VLAN id|0–65535|VLAN ID used in PRP supervision frames when VLAN is enabled.|

2. In MyDrive® Insight, go to Interface configuration > Ethernet Redundancy > PRP > Status to check PRP status.

|**Function**|**Description**|
|---|---|
|Valid frames on LAN A|Valid frames received on LAN A with a valid sequence number.|
|Valid frames on LAN B|Valid frames received on LAN B with a valid sequence number.|
|Duplicate frames on LAN A|Valid frames received on LAN A dropped by duplicate detection.|
|Duplicate frames on LAN B|Valid frames received on LAN B dropped by duplicate detection.|

<span id="page-39"></span>

|**Function**|**Description**|
|---|---|
|Wrong LAN ID frames on LAN A|Valid frames received in LAN A with mismatching LAN ID.|
|Wrong LAN ID frames on LAN B|Valid frames received in LAN B with mismatching LAN ID.|
|Missing frames|The counter is incremented if there is a jump in the sequence number, indicative<br>of frame drop in both LANs.|
|Out of sequence on LAN A|Valid and accepted frames received on LAN A with an unexpected sequence<br>number.|
|Out of sequence on LAN B|Valid and accepted frames received on LAN B with an unexpected sequence<br>number.|
|Out of sequence low on LAN A|Valid and accepted frames received on LAN A with a sequence number outside<br>duplicate window.|
|Out of sequence low on LAN B|Valid and accepted frames received on LAN B with a sequence number outside<br>duplicate window.|
|Warning count on LAN A|The counter is incremented if wrong frames or no PRP frames are received on<br>LAN A.|
|Warning count on LAN B|The counter is incremented if wrong frames or no PRP frames are received on<br>LAN B.|

IMPORTANT: When configuring PRP, it is important to notice the assignment of the Ethernet ports:

¢ X1 = LAN A

¢ X2 = LAN B

<span id="page-40"></span>

![](_img/p0040-01.png){width=638px}

*Figure 11: Example of Parallel Redundancy*

## 5.8 Configuring Modbus Unit Identifier

In Modbus TCP, the device is addressed by its IP address, and the server ID is replaced by a single-byte unit identifier.

IMPORTANT: Value 255 (0xFF) must be used for the Modbus unit identifier (client ID).

When configuring the Modbus PLC client, a server ID, or a server address is used to address the serial Modbus RTU devices in the range of 1–247.

In Modbus TCP, an IP address and a single-byte unit identifier are used to address the device.

## 5.9 Configuring Modbus Data Settings

Use MyDrive® Insight or the control panel to select persistent storage and the byte and word order for Modbus communication.

1. Using MyDrive® Insight or the control panel, navigate to parameter group Modbus TCP > Configuration.

<span id="page-41"></span>

**Table 31: Parameters for Modbus Data Settings**

|**Parameter**|**Parameter**|**Value**|**Description**|
|---|---|---|---|
|**name**|**number**|||
|Persistent|7061|l<br>Disable|Persistent Storage enables storing parameters written via|
|Storage||l<br>Enable|Modbus in non-volatile memory.|
||||IMPORTANT:EnablingPersistent Storagecauses a<br>decrease in Modbus communication performance.|
|Byte Order|7062|l<br>Little Endian<br>l<br>Big Endian (default)|Byte order of holding register.|
|Word Order|7063|l<br>Little Endian (default)<br>l<br>Big Endian|Word order when mapping parameters (for example, 32-bit<br>REAL) in multiple registers.|

<span id="page-42"></span>
