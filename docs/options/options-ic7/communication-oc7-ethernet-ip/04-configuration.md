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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Interface X1/X2 MAC address</td><td>00:1B:08: xx:xx:xx</td><td>The MAC address of interface X1/X2. The value is read-only.</td></tr>
<tr><td rowspan="3">IPv4 addressing method</td><td>Disable</td><td>Only link-local IP address in the 169.254.xxx.xxx range is active.</td></tr>
<tr><td>Static IP</td><td>A static IP address is entered manually.</td></tr>
<tr><td>Automatic</td><td>IP address is assigned via a DHCP or BOOTP server.</td></tr>
<tr><td>Requested IPv4 ad-dress</td><td>xxx.xxx.xxx.xxx</td><td>If Automatic is selected as the IPv4 addressing method and no DHCP/BOOTP server is present, the X1/X2 interface automatically configures an IP address and subnet mask in the 169.254.xxx.xxx range.</td></tr>
<tr><td>Requested IPv4 sub-net mask</td><td>xxx.xxx.xxx.xxx</td><td>The requested IPv4 subnet mask for the interface.</td></tr>
<tr><td>Requested IPv4 gate-way address</td><td>xxx.xxx.xxx.xxx</td><td>Requested IPv4 gateway address for the interface.</td></tr>
<tr><td rowspan="2">Enable ACD</td><td>Enable</td><td rowspan="2">Request to enable or disable Address Conflict Detection for the inter-face.<br>The change does not take effect before a power cycle is performed. If no conflicts are detected, ACD activity shows 0. If an address conflict oc-curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-matically assigned IP address in the 169.254.xxx.xxx range.</td></tr>
<tr><td>Disable (default)</td></tr>
<tr><td>DNS server 1, 2</td><td>xxx.xxx.xxx.xxx</td><td>The user-requested Domain Name Server 1 for the interface (for manual IP addressing mode only).</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning. The motor can still be controlled, but with limited perfor-mance.</td></tr>
<tr><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original one when the fieldbus process data returns.</td></tr>
<tr><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
<tr><td>Fault, ramp to coast</td><td>The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.</td></tr>
<tr><td>Fault</td><td>The drive issues a fault and coasts the motor. Motor control is no longer possible.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning. The motor can still be controlled, but with limited perfor-mance.</td></tr>
<tr><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original one when the fieldbus process data returns.</td></tr>
<tr><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
</table>
</div>

<span id="page-32"></span>

**Table 21: Event Descriptions for the Motion Application -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Fault, ramp to coast</td><td>The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.</td></tr>
<tr><td>Fault</td><td>The drive issues a fault and coasts the motor. Motor control is no longer possible.</td></tr>
</table>
</div>

## 4.5 Configuring Fieldbus Protection Settings for the Active Front End Application

When using the iC7 series Active Front End application, the fieldbus profile is selected automatically.

1. Navigate to parameter group Parameters > Protections and Responses > Fieldbus Protections.

2. Configure fieldbus protection settings.

|**Table 22: Fieldbus Protection**|**Setting Parameters for the Active Front End Application<br>**|||
|---|---|---|---|
|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|Fieldbus Fault Response|1304|l<br>No response<br>l<br>Info<br>l<br>Warning<br>l<br>Fault (default)<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the behavior when a fieldbus<br>fault, for example, loss of I/O connec-<br>tion occurs.|
|No Fieldbus Connection<br>Response|1305|l<br>No response (default)<br>l<br>Info<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response if there is no field-<br>bus connection.|
|Process Data Timeout<br>Response|1306|l<br>No response<br>l<br>Info (default)<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>23<br>for descriptions of the<br>events.|Select the response to a process data<br>timeout.|
|Process Data Timeout<br>Delay|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set a delay for the triggering of the<br>Process Data Timeout event. If process<br>data has not been updated within this<br>delay time the event is triggered.|

<span id="page-33"></span>

**Table 22: Fieldbus Protection Setting Parameters for the Active Front End Application -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Parameter number</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Fieldbus Watchdog Response</td><td>5244</td><td>• No response<br>• Info<br>• Warning (default)<br>• Fault<br>• Fault, open MCB<br>See Table 23 for descriptions of the events.</td><td>Select the converter response for the fieldbus watchdog event.</td></tr>
<tr><td>Fieldbus Watchdog Delay</td><td>5245</td><td>0.0–3000.0 s<br>(Default value: 5.00 s)</td><td>Set a delay for activating the fieldbus watchdog event.</td></tr>
<tr><td>Fieldbus Watchdog Start Delay</td><td>5246</td><td>0.0–3000.0 s<br>(Default value: 30.00 s)</td><td>Set a startup delay time for activat-ing the fieldbus watchdog event. The counter starts when the converter wakes up.</td></tr>
</table>
</div>

**Table 23: Event Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>No response</td><td>–</td></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive or power converter issues a warning.</td></tr>
<tr><td>Fault</td><td>The drive or power converter issues a fault and stops modulation.</td></tr>
<tr><td>Fault, open MCB</td><td>The drive or power converter issues a fault, stops modulation, and opens the main circuit breaker.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Connection point</strong></th><th><strong>Type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>EO 100/150</td><td rowspan="3">Exclusive Owner</td><td rowspan="3">The device is controlled by 1 scanner in this assembly.</td></tr>
<tr><td>EO 110/160<sup>(1)</sup></td></tr>
<tr><td>EO 130/180</td></tr>
<tr><td>IO 100</td><td rowspan="2">Input Only</td><td rowspan="2">The scanner receives input data from the device. The data is not sent to the device.</td></tr>
<tr><td>IO 130</td></tr>
<tr><td>LO 150</td><td rowspan="2">Listen Only</td><td rowspan="2">A Listen Only connection can be attached to an existing Ex-clusive Owner or Input Only connection.</td></tr>
<tr><td>LO 180</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Connection name</strong></th><th><strong>Message parameters</strong></th></tr>
<tr><td rowspan="6">Given name for the connection</td><td>Service code</td></tr>
<tr><td>Class</td></tr>
<tr><td>Instance</td></tr>
<tr><td>Attribute</td></tr>
<tr><td>Member</td></tr>
<tr><td>Request data</td></tr>
</table>
</div>

4. Configure UCMM settings.

The Unconnected Messages, UCMM is an acyclic connection using TCP transport. This connection is used for explicit messaging. The connection is established on-the-fly and does not require a forward open-command.

**Table 28: UCMM Connection Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Connection name</strong></th><th><strong>Message parameters</strong></th></tr>
<tr><td rowspan="6">Unconnected messages, UCMM</td><td>Service code</td></tr>
<tr><td>Class</td></tr>
<tr><td>Instance</td></tr>
<tr><td>Attribute</td></tr>
<tr><td>Member</td></tr>
<tr><td>Request data</td></tr>
</table>
</div>

For information on accessing CIP objects explicitly, see <u>6.1.1 Overview.</u>

## 4.9 Reference Handling

### 4.9.1 Industry and Motion Applications

The speed reference is scaled as a normalized relative value in percent (N2). The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

**Table 29: Reference Handling Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Parameter number</strong></th><th><strong>Unit</strong></th><th><strong>Range</strong></th></tr>
<tr><td>Nominal Speed</td><td>402</td><td>[RPM]</td><td>0–100000</td></tr>
<tr><td>Positive Speed Limit</td><td>1729</td><td>[RPM]</td><td>0–35400</td></tr>
<tr><td>Negative Speed Limit</td><td>1728</td><td>[RPM]</td><td>-35400–0</td></tr>
</table>
</div>

<span id="page-36"></span>

For some applications, reversing is not wanted.

![](_img/p0036-02.png){width=682px}

**Figure 10: Example of Fieldbus Speed Reference in iC7-Automation**

### 4.9.2 Active Front End Application

For the Active Front End application, the Main Reference [REF] and Main Actual Value [MAV] are tied to the DC-link voltage of the converter. Both of these signals are interfaced as 32-bit floating-point values. They are expressed in % of the Grid Nominal Voltage parameter (parameter number 6537).

<span id="page-37"></span>
