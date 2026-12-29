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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning. The motor can still be controlled, but with limited perfor-mance.</td></tr>
<tr><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original one when the fieldbus process data returns.</td></tr>
<tr><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
</table>
</div>

<span id="page-35"></span>

**Table 25: Event Descriptions for the Motion Application -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Fault, ramp to coast</td><td>The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.</td></tr>
<tr><td>Fault</td><td>The drive issues a fault and coasts the motor. Motor control is no longer possible.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Parameter number</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Fieldbus Watchdog Response</td><td>5244</td><td>• No response<br>• Info<br>• Warning (default)<br>• Fault<br>• Fault, open MCB<br>See Table 27 for descriptions of the events.</td><td>Select the converter response for the fieldbus watchdog event.</td></tr>
<tr><td>Fieldbus Watchdog Delay</td><td>5245</td><td>0.0–3000.0 s<br>(Default value: 5.00 s)</td><td>Set a delay for activating the fieldbus watchdog event.</td></tr>
<tr><td>Fieldbus Watchdog Start Delay</td><td>5246</td><td>0.0–3000.0 s<br>(Default value: 30.00 s)</td><td>Set a startup delay time for activat-ing the fieldbus watchdog event. The counter starts when the converter wakes up.</td></tr>
</table>
</div>

**Table 27: Event Descriptions**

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

## 5.5 Reference Handling

### 5.5.1 Industry and Motion Applications

The speed reference is scaled as a normalized relative value in percent (N2). The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

**Table 28: Reference Handling Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Parameter number</strong></th><th><strong>Unit</strong></th><th><strong>Range</strong></th></tr>
<tr><td>Nominal Speed</td><td>402</td><td>[RPM]</td><td>0–100000</td></tr>
<tr><td>Positive Speed Limit</td><td>1729</td><td>[RPM]</td><td>0–35400</td></tr>
<tr><td>Negative Speed Limit</td><td>1728</td><td>[RPM]</td><td>-35400–0</td></tr>
</table>
</div>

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
</table>
</div>

<span id="page-38"></span>

**Table 29: IPv4 Settings -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="2">Enable ACD</td><td>Enable</td><td rowspan="2">Request to enable or disable Address Conflict Detection for the inter-face.<br>The change does not take effect before a power cycle is performed. If no conflicts are detected, ACD activity shows 0. If an address conflict oc-curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-matically assigned IP address in the 169.254.xxx.xxx range.</td></tr>
<tr><td>Disable (default)</td></tr>
<tr><td>DNS server 1, 2</td><td>xxx.xxx.xxx.xxx</td><td>The user-requested Domain Name Server 1 for the interface (for manual IP addressing mode only).</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Valid frames on LAN A</td><td>Valid frames received on LAN A with a valid sequence number.</td></tr>
<tr><td>Valid frames on LAN B</td><td>Valid frames received on LAN B with a valid sequence number.</td></tr>
<tr><td>Duplicate frames on LAN A</td><td>Valid frames received on LAN A dropped by duplicate detection.</td></tr>
<tr><td>Duplicate frames on LAN B</td><td>Valid frames received on LAN B dropped by duplicate detection.</td></tr>
</table>
</div>

<span id="page-39"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Wrong LAN ID frames on LAN A</td><td>Valid frames received in LAN A with mismatching LAN ID.</td></tr>
<tr><td>Wrong LAN ID frames on LAN B</td><td>Valid frames received in LAN B with mismatching LAN ID.</td></tr>
<tr><td>Missing frames</td><td>The counter is incremented if there is a jump in the sequence number, indicative of frame drop in both LANs.</td></tr>
<tr><td>Out of sequence on LAN A</td><td>Valid and accepted frames received on LAN A with an unexpected sequence number.</td></tr>
<tr><td>Out of sequence on LAN B</td><td>Valid and accepted frames received on LAN B with an unexpected sequence number.</td></tr>
<tr><td>Out of sequence low on LAN A</td><td>Valid and accepted frames received on LAN A with a sequence number outside duplicate window.</td></tr>
<tr><td>Out of sequence low on LAN B</td><td>Valid and accepted frames received on LAN B with a sequence number outside duplicate window.</td></tr>
<tr><td>Warning count on LAN A</td><td>The counter is incremented if wrong frames or no PRP frames are received on LAN A.</td></tr>
<tr><td>Warning count on LAN B</td><td>The counter is incremented if wrong frames or no PRP frames are received on LAN B.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Persistent Storage</td><td>7061</td><td>• Disable<br>• Enable</td><td>Persistent Storage enables storing parameters written via Modbus in non-volatile memory.<br>IMPORTANT: Enabling Persistent Storage causes a decrease in Modbus communication performance.</td></tr>
<tr><td>Byte Order</td><td>7062</td><td>• Little Endian<br>• Big Endian (default)</td><td>Byte order of holding register.</td></tr>
<tr><td>Word Order</td><td>7063</td><td>• Little Endian (default)<br>• Big Endian</td><td>Word order when mapping parameters (for example, 32-bit REAL) in multiple registers.</td></tr>
</table>
</div>

<span id="page-42"></span>
