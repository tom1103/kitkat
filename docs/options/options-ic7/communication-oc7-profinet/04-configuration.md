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

|**Table 18: IPv4 Settings**<br>|||
|---|---|---|
|**Function**|**Value**|**Description**|
|Interface X1/X2 MAC<br>address|00:1B:08:xx:xx:xx|The MAC address of interface X1/X2. The value is read-only.|
|IPv4 addressing<br>|Disable|Only link-local IP address in the 169.254.xxx.xxx range is active.|
|method|Static IP|A static IP address is entered manually.|
||Automatic|IP address is assigned via a DHCP or BOOTP server.|
||DCP (default)|DCP is used with PROFINET where a PLC assigns the IP address, subnet<br>mask, and other relevant parameters.|
|Requested IPv4 ad-<br>dress|xxx.xxx.xxx.xxx|IfAutomaticis selected as the IPv4 addressing method and no DHCP/<br>BOOTP server is present, the X1/X2 interface automatically configures<br>an IP address and subnet mask in the 169.254.xxx.xxx range.|
|Requested IPv4 sub-<br>net mask|xxx.xxx.xxx.xxx|The requested IPv4 subnet mask for the interface.|
|Requested IPv4 gate-<br>way address|xxx.xxx.xxx.xxx|Requested IPv4 gateway address for the interface.|
|Enable ACD|Enable<br>Disable (default)|Request to enable or disable Address Conflict Detection for the inter-<br>face.<br>The change does not take effect before a power cycle is performed. If<br>no conflicts are detected, ACD activity shows 0. If an address conflict oc-<br>curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-<br>matically assigned IP address in the 169.254.xxx.xxx range.<br>The recommended setting for PROFINET isDisable.|
|DNS server 1, 2|xxx.xxx.xxx.xxx|The user-requested Domain Name Server 1 for the interface (for manual<br>IP addressing mode only).|

<span id="page-34"></span>

## 4.3 Configuring Fieldbus Protection Settings for the Industry Application

1. Navigate to Connectivity > Protocols > General Settings.

2. Configure fieldbus protection settings.

**Table 19: Fieldbus Protection Setting Parameters for the Industry Application**

|**Parameter**|**Parameter number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>20<br> for descriptions<br>of the events.|Select the behavior when a<br>fieldbus fault, for example<br>loss of I/O connection oc-<br>curs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault<br>SeeTable<br>20<br> for descriptions<br>of the events.|Select the response in case<br>there is no fieldbus connec-<br>tion.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If<br>process data is not re-<br>ceived within the time set, a<br>process data timeout is trig-<br>gered.|
|Process Data Timeout<br>Response|1341|l<br>Info (default)<br>l<br>Warning<br>l<br>Warning - Change<br>Control Place<br>l<br>Warning - Change<br>Control Place - Persistent<br>l<br>Fault, Ramp to Coast<br>l<br>Fault, coast<br>SeeTable<br>20<br> for descriptions<br>of the events.|Select the response to a<br>process data timeout.|
|Process Data Timeout<br>Control Place<br>**able 20: Event Descriptions for t**|112<br>**he Industry Application**|l<br>Local control<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control|Select the alternative con-<br>trol place to be used in case<br>of fieldbus timeout. This is<br>only valid if there is a time-<br>out warning or info.|
|**Value**|**Description**|||
|Info|The event is logged in the|event log.||
|Warning|The drive issues a warnin<br>mance.|g. The motor can still be controlled,|but with limited perfor-|

**Table 20: Event Descriptions for the Industry Application**

<span id="page-35"></span>

**Table 20: Event Descriptions for the Industry Application -** (continued)

|**Value**|**Description**|
|---|---|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place - Persistent|the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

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

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning. The motor can still be controlled, but with limited perfor-<br>mance.|
|Warning - Change Control|The drive issues a warning, and the control place changes to the selected alternative while|
|Place|the timeout warning is active. The control place changes back to the original one when<br>the fieldbus process data returns.|
|Warning - Change Control<br>Place - Persistent|The drive issues a warning, and the control place changes to the selected alternative while<br>the timeout warning is active. The control place requires a reset command to change back<br>to the original one after the fieldbus process data returns.|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts. Motor control is no longer possible.|
|Fault|The drive issues a fault and coasts the motor. Motor control is no longer possible.|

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

|**Value**|**Description**|
|---|---|
|No response|–|
|Info|The event is logged in the event log.|
|Warning|The drive or power converter issues a warning.|
|Fault|The drive or power converter issues a fault and stops modulation.|
|Fault, open MCB|The drive or power converter issues a fault, stops modulation, and opens the main circuit<br>breaker.|

## 4.6 Configuring Name of Station

1. Navigate to parameter Name of Station (7080).

|**Parameter**|**Parameter**|**Value**|**Additional information**|
|---|---|---|---|
|**name**|**number**|||
|Name of|7080|Accepted characters:|Each PROFINET device has a|
|Station||l<br>Lower case letters (a–z)<br>l<br>Numbers (0–9)<br>l<br>Special characters: dash (–), full stop (.)<br>The value can be up to 127 characters or digits in<br>total. The maximum length for each component<br>separated by a full stop or dash is 63 characters or<br>digits. Spaces are not allowed.|unique Name of Station.|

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

|**Parameter**|**Parameter number**|**Unit**|**Range**|
|---|---|---|---|
|Nominal Speed|402|[RPM]|0–100000|
|Positive Speed Limit|1729|[RPM]|0–35400|
|Negative Speed Limit|1728|[RPM]|-35400–0|

For some applications, reversing is not wanted.

![](_img/p0039-04.png){width=682px}

**Figure 12: Example of Fieldbus Speed Reference in iC7-Automation**

### 4.8.2 Active Front End Application

For the Active Front End application, the Main Reference [REF] and Main Actual Value [MAV] are tied to the DC-link voltage of the converter. Both of these signals are interfaced as 32-bit floating-point values. They are expressed in % of the Grid Nominal Voltage parameter (parameter number 6537).

<span id="page-40"></span>
