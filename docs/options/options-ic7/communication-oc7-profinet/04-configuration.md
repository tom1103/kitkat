# 4 Configuration

## 4.1 Selecting the Fieldbus Profile

For more information about the available profiles for the application in use, see Communication Profiles and Objects.

1. Navigate to Parameters > Control Places > Fieldbus Control > Fieldbus Profile.

2. Select the fieldbus profile.

The selection affects the interpretation of the control word and status word. Selecting a profile may also automatically set specific values for certain parameters or affect control schemes. For details, refer to the application guide.

## 4.2 Configuring the Ethernet Interface

The X1 and X2 interfaces are internally connected with an Ethernet switch and share the same physical MAC layer, and the same IP settings apply to both interfaces. IPv4 settings are configured in MyDrive® Insight or in the control panel.

1. Configure IPv4 settings.

   - In MyDrive® Insight, go to Setup and Service > Interface configuration > Interface X1/X2 > IPv4 settings.

   - In the control panel, navigate to parameter group Communication Interfaces.

**Table 18: IPv4 Settings**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Interface X1/X2 MAC address</td><td>00:1B:08:xx:xx:xx</td><td>The MAC address of interface X1/X2. The value is read-only.</td></tr>
<tr><td rowspan="4">IPv4 addressing method</td><td>Disable</td><td>Only link-local IP address in the 169.254.xxx.xxx range is active.</td></tr>
<tr><td>Static IP</td><td>A static IP address is entered manually.</td></tr>
<tr><td>Automatic</td><td>IP address is assigned via a DHCP or BOOTP server.</td></tr>
<tr><td>DCP (default)</td><td>DCP is used with PROFINET where a PLC assigns the IP address, subnet mask, and other relevant parameters.</td></tr>
<tr><td>Requested IPv4 ad-dress</td><td>xxx.xxx.xxx.xxx</td><td>If Automatic is selected as the IPv4 addressing method and no DHCP/BOOTP server is present, the X1/X2 interface automatically configures an IP address and subnet mask in the 169.254.xxx.xxx range.</td></tr>
<tr><td>Requested IPv4 sub-net mask</td><td>xxx.xxx.xxx.xxx</td><td>The requested IPv4 subnet mask for the interface.</td></tr>
<tr><td>Requested IPv4 gate-way address</td><td>xxx.xxx.xxx.xxx</td><td>Requested IPv4 gateway address for the interface.</td></tr>
<tr><td rowspan="2">Enable ACD</td><td>Enable</td><td rowspan="2">Request to enable or disable Address Conflict Detection for the inter-face.<br>The change does not take effect before a power cycle is performed. If no conflicts are detected, ACD activity shows 0. If an address conflict oc-curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-matically assigned IP address in the 169.254.xxx.xxx range.<br>The recommended setting for PROFINET is Disable.</td></tr>
<tr><td>Disable (default)</td></tr>
<tr><td>DNS server 1, 2</td><td>xxx.xxx.xxx.xxx</td><td>The user-requested Domain Name Server 1 for the interface (for manual IP addressing mode only).</td></tr>
</table>
</div>

<span id="page-34"></span>

## 4.3 Configuring Fieldbus Protection Settings for the Industry Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

**Table 19: Fieldbus Protection Setting Parameters for the Industry Application**

|**Parameter**|**Parameter number**|**Value**||**Description**|
|---|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>l<br>l<br>l<br>See Table 20 for descriptions<br>of the events.|Info (default)<br>Warning<br>Fault, ramp to coast<br>Fault|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection|1327|l|Info (default)|Select the response in case|
|Response||l<br>l<br>l<br>See Table 20 for descriptions<br>of the events.|Warning<br>Fault, ramp to coast<br>Fault|there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)||Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|
|Process Data Timeout|1341|l|Info (default)|Select the response to a|
|Response||l<br>l<br>l<br>l<br>l<br>See Table 20 for descriptions<br>of the events.|Warning<br>Warning - Change<br>Control Place<br>Warning - Change<br>Control Place - Persistent<br>Fault, Ramp to Coast<br>Fault, coast|process data timeout.|
|Process Data Timeout|112|l|Local control|Select the alternative con-|
|Control Place||l<br>l<br>l|Fieldbus control<br>I/O control<br>Advanced control|trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 20: Event Descriptions for the Industry Application**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning. The motor can still be controlled, but with limited perfor-mance.</td></tr>
</table>
</div>

<span id="page-35"></span>

**Table 20: Event Descriptions for the Industry Application -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Warning - Change Control Place</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original one when the fieldbus process data returns.</td></tr>
<tr><td>Warning - Change Control Place - Persistent</td><td>The drive issues a warning, and the control place changes to the selected alternative while the timeout warning is active. The control place requires a reset command to change back to the original one after the fieldbus process data returns.</td></tr>
<tr><td>Fault, ramp to coast</td><td>The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.</td></tr>
<tr><td>Fault</td><td>The drive issues a fault and coasts the motor. Motor control is no longer possible.</td></tr>
</table>
</div>

## 4.4 Configuring Fieldbus Protection Settings for the Motion Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

**Table 21: Fieldbus Protection Setting Parameters for the Motion Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>20<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>20<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|

<span id="page-36"></span>

**Table 21: Fieldbus Protection Setting Parameters for the Motion Application -** (continued)

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>20<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place|112|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|

**Table 22: Event Descriptions for the Motion Application**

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

## 4.5 Configuring Fieldbus Protection Settings for the Active Front End Application

When using the iC7 series Active Front End application, the fieldbus profile is selected automatically.

1. Navigate to parameter group Parameters > Protections and Responses > Fieldbus Protections.

2. Configure fieldbus protection settings.

<span id="page-37"></span>

**Table 23: Fieldbus Protection Setting Parameters for the Active Front End Application**

|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1304|l<br>No response<br>l<br>Info<br>l<br>Warning<br>l<br>Fault (default)<br>l<br>Fault, open MCB<br>SeeTable<br>24<br>for descriptions of the<br>events.|Select the behavior when a fieldbus<br>fault, for example, loss of I/O connec-<br>tion occurs.|
|No Fieldbus Connection<br>Response|1305|l<br>No response (default)<br>l<br>Info<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>24<br>for descriptions of the<br>events.|Select the response if there is no field-<br>bus connection.|
|Process Data Timeout<br>Response|1306|l<br>No response<br>l<br>Info (default)<br>l<br>Warning<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>24<br>for descriptions of the<br>events.|Select the response to a process data<br>timeout.|
|Process Data Timeout<br>Delay|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set a delay for the triggering of the<br>Process Data Timeout event. If process<br>data has not been updated within this<br>delay time the event is triggered.|
|Fieldbus Watchdog<br>Response|5244|l<br>No response<br>l<br>Info<br>l<br>Warning (default)<br>l<br>Fault<br>l<br>Fault, open MCB<br>SeeTable<br>24<br>for descriptions of the<br>events.|Select the converter response for the<br>fieldbus watchdog event.|
|Fieldbus Watchdog Delay|5245|0.0–3000.0 s<br>(Default value: 5.00 s)|Set a delay for activating the fieldbus<br>watchdog event.|
|Fieldbus Watchdog Start<br>Delay|5246|0.0–3000.0 s<br>(Default value: 30.00 s)|Set a startup delay time for activat-<br>ing the fieldbus watchdog event. The<br>counter starts when the converter<br>wakes up.|

<span id="page-38"></span>

**Table 24: Event Descriptions**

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

## 4.6 Configuring Name of Station

1. Navigate to parameter Name of Station (7080).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th><th><strong>Value</strong></th><th><strong>Additional information</strong></th></tr>
<tr><td>Name of Station</td><td>7080</td><td>Accepted characters:<br>• Lower case letters (a–z)<br>• Numbers (0–9)<br>• Special characters: dash (–), full stop (.)<br>The value can be up to 127 characters or digits in total. The maximum length for each component separated by a full stop or dash is 63 characters or digits. Spaces are not allowed.</td><td>Each PROFINET device has a unique Name of Station.</td></tr>
</table>
</div>

## 4.7 GSDML File (Device Description File)

To configure a PROFINET controller, the configuration tool needs a GSDML file for each type of device in the network. The GSDML file is a PROFINET xml file containing the necessary communication setup data for a device. Each product in the iC7 series has a unique GSDML file.

[Download the GSDML files for the iC7 series from https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-](https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/) <u>[configuration-files/. Check that the GSDML file version is compatible with the firmware version.](https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/)</u>

## 4.8 Reference Handling

### 4.8.1 Industry and Motion Applications

The speed reference is scaled as a normalized relative value in percent (N2). The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

<span id="page-39"></span>

iC7-Automation PROFINET > Operating Guide > Configuration

**Table 25: Reference Handling Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Parameter number</strong></th><th><strong>Unit</strong></th><th><strong>Range</strong></th></tr>
<tr><td>Nominal Speed</td><td>402</td><td>[RPM]</td><td>0–100000</td></tr>
<tr><td>Positive Speed Limit</td><td>1729</td><td>[RPM]</td><td>0–35400</td></tr>
<tr><td>Negative Speed Limit</td><td>1728</td><td>[RPM]</td><td>-35400–0</td></tr>
</table>
</div>

For some applications, reversing is not wanted.

![](_img/p0039-04.png){width=682px}

**Figure 12: Example of Fieldbus Speed Reference in iC7-Automation**

### 4.8.2 Active Front End Application

For the Active Front End application, the Main Reference [REF] and Main Actual Value [MAV] are tied to the DC-link voltage of the converter. Both of these signals are interfaced as 32-bit floating-point values. They are expressed in % of the Grid Nominal Voltage parameter (parameter number 6537).

<span id="page-40"></span>
