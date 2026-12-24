# 4 Configuration

## 4.1 Preparing for Configuration

Before starting the configuration, check that the BACnet license is installed in the drive and that the drive software is up-to-date.

1. Verify that the BACnet/IP (+BABI) license is installed in the drive.

   - In MyDrive® Insight, go to _Device Info_ .

   - In the control panel, go to _About this device_ .

|**Table 23: BACnet/IP License**|||
|---|---|---|
|**Protocol**|**Model code**|**Description**|
|BACnet/IP|+BABI|Enables standard BACnet/IP protocol<br>support, allowing the device to com-<br>municate with BACnet/IP clients such<br>as SCADA or PLC systems over Ether-<br>net.|

2. Make sure that the drive uses the latest software.

The latest software files are available on the product page on <u>[www.danfoss.com.](https://www.danfoss.com)</u>

IMPORTANT: Back up all parameters before updating drive software.

## 4.2 Configuring the Ethernet Interface

The X1 and X2 interfaces are internally connected with an Ethernet switch and share the same physical MAC layer, and the same IP settings apply to both interfaces. IPv4 settings are configured in MyDrive® Insight or in the control panel.

1. Configure IPv4 settings.

   - In MyDrive® Insight, go to Setup and Service > Interface configuration > Interface X1/X2  > IPv4 settings.

   - In the control panel, navigate to parameter group Communication Interfaces.

IMPORTANT: To ensure that outgoing IP packets are routed correctly, configure the IP addresses of the X1/X2 interfaces to a different subnet than the IP address of the X0 interface.

**Table 24: IPv4 Settings**

|**Function**|**Value**|**Description**|
|---|---|---|
|Interface X1/X2 MAC<br>address|00:1B:08: xx:xx:xx|The MAC address of interface X1/X2. The value is read-only.|
|IPv4 addressing|Disable|Only link-local IP address in the 169.254.xxx.xxx range is active.|
|method|Static IP|A static IP address is entered manually.|
||Automatic|IP address is assigned via a DHCP or BOOTP server.|
|Requested IPv4 ad-|xxx.xxx.xxx.xxx|IfAutomaticis selected as the IPv4 addressing method and no DHCP/|
|dress||BOOTP server is present, the X1/X2 interface automatically configures<br>an IP address and subnet mask in the 169.254.xxx.xxx range.|

<span id="page-34"></span>

**Table 24: IPv4 Settings -** (continued)

|**Function**|**Value**|**Description**|
|---|---|---|
|Requested IPv4 sub-<br>net mask|xxx.xxx.xxx.xxx|The requested IPv4 subnet mask for the interface.|
|Requested IPv4 gate-<br>way address|xxx.xxx.xxx.xxx|Requested IPv4 gateway address for the interface.|
|Enable ACD|Enable|Request to enable or disable Address Conflict Detection for the inter-|
||Disable (default)|face.<br>The change does not take effect before a power cycle is performed. If<br>no conflicts are detected, ACD activity shows 0. If an address conflict oc-<br>curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-<br>matically assigned IP address in the 169.254.xxx.xxx range.|
|DNS server 1, 2|xxx.xxx.xxx.xxx|The user-requested Domain Name Server 1 for the interface (for manual<br>IP addressing mode only).|

**Table 25: Ethernet Port Configuration (X1/X2)**

|**Parameter name**|**Parameter number**|**Selections**|**Description**|
|---|---|---|---|
|Link Configuration X1|7048|l<br>Auto negotiation|Configures the Ethernet link|
|Link Configuration X2|7049|l<br>10 Mbps full duplex<br>l<br>10 Mbps half duplex|parameter|
|||l<br>100 Mbps full duplex||
|||l<br>100 Mbps half duplex||

## 4.3 Configuring BACnet/IP Communication

1. Configure the BACnet/IP settings.

   - In MyDrive® Insight, go to _Setup and Service_ > _Parameter_ > _Live_ > _Connectivity_ > _Protocols_ > _BACnet_ > _Configuration_ .

   - In the control panel, navigate to parameter group 10.3.7.2 Configuration.

**Table 26: BACnet Interface Parameters**

|**Parameter**<br>**index**|**Parameter**<br>**name**|**Parameter**<br>**number**|**Default**<br>**value**|**Setting for**<br>**BACnet**|**Minimum**<br>**value**|**Maximum**<br>**value**|**Unit**|
|---|---|---|---|---|---|---|---|
|10.3.7.2.1|Device<br>Instance|7100|1|1|1|4194303|–|
|10.3.7.2.4|I-AM Service|7103|Send at<br>Power-up|Send at<br>Power-up|0|1|–|
|10.3.7.2.6|APDU<br>Segment<br>Timeout|7105|5000|5000|3000|10000|ms|
|10.3.7.2.7|APDU<br>Timeout|7106|6000|6000|5000|65535|ms|
|10.3.7.2.8|Number Of<br>APDU Retries|7109|3|3|0|255|–|

<span id="page-35"></span>

**Table 26: BACnet Interface Parameters -** (continued)

|**Parameter**<br>**index**|**Parameter**<br>**name**|**Parameter**<br>**number**|**Default**<br>**value**|**Setting for**<br>**BACnet**|**Minimum**<br>**value**|**Maximum**<br>**value**|**Unit**|
|---|---|---|---|---|---|---|---|
|10.3.7.2.9|Daylight<br>Saving<br>Status|7107|False|False<br>(Unchecked)|False|True|–|
|10.3.7.2.10|UTC Offset|7110|0|0|-1440|1440|min|
|10.3.7.2.12|BACnet<br>Password|7112|Empty|–|–|–|–|
|10.3.7.2.13|BACnet/IP<br>UDP Port|7113|47808|47808|47808|65535|–|
|10.3.7.2.14|BACnet<br>Connection<br>Timeout|6448|60.00|60.00|10.00|18000.00|s|
|10.3.7.2.16|BACnet<br>Timeout<br>Response|4587|Info|Info|1|10|–|

2. Configure the parameters for enabling the drive to respond to commands from the BACnet/IP client.

   - In MyDrive® Insight, go to _Setup and Service_ > _Parameter_ > _Live_ > _Application_ > _Control Places_ .

   - In the control panel, navigate to parameter group 5.5 Control Places.

**Table 27: BACnet/IP Response Parameters**

|**Parameter index**|**Parameter name**|**Default value**|**Setting for BACnet**|
|---|---|---|---|
|5.5.2.1|Control Place<br>Selection|Advanced Control|Advanced Control/Fieldbus Control|
|5.5.2.7|Fieldbus Speed<br>Reference Source|Fieldbus Reference,<br>None|Fieldbus Reference, None|
|5.5.4.1.2|Fieldbus Speed<br>Reference Logic|Source 1|Source 1|
|5.5.6.1.1|Advanced Start Input|Fieldbus Start, Inte-<br>grated I/O T13 Digital<br>Input|Fieldbus Start|
|5.5.6.1.2|Advanced Start Logic|OR|Source 1|
|5.5.6.1.3|Advanced Start<br>Backward Input|False, False|False, False|
|5.5.6.1.4|Advanced Start<br>Backward Logic|Source 1|Source 1|
|5.5.6.1.5|Advanced Stop Inverse<br>Input|Fieldbus stop, True|Fieldbus stop, True|
|5.5.6.1.6|Advanced Stop Inverse<br>Logic|Source 1|Source 1|
|5.5.6.1.7|Advanced Coast<br>Inverse Input|Fieldbus coast, True|Fieldbus coast, True|

<span id="page-36"></span>

**Table 27: BACnet/IP Response Parameters - (continued)**

|**Parameter index**|**Parameter name**|**Default value**|**Setting for BACnet**|
|---|---|---|---|
|5.5.6.1.8|Advanced Coast<br>Inverse Logic|Source 1|Source 1|
|5.5.6.1.9|Advanced Reversing<br>Input|Fieldbus reverse, False|Fieldbus reverse, False|
|5.5.6.1.10|Advanced Reverse<br>Logic|OR|OR|
|5.5.6.1.11|Advanced Reset Input|Fieldbus reset, Inte-<br>grated I/O T17 Digital<br>Input|Fieldbus reset, Integrated I/O T17 Digital Input|
|5.5.6.1.13|Advanced Start Mode|State High Start|State High Start|
|5.5.6.1.15|Fieldbus CTW Feature<br>Bits|Enabled|Enabled|
|5.5.6.2.1|Adv. Speed Reference<br>Source|Fieldbus reference,<br>Reference 1 input|Fieldbus reference|
|5.5.6.2.2|Adv. Speed Reference<br>Logic|Sum|Source 1|
|5.5.6.2.3|Adv. Speed Reference<br>Toggle Input|False|False|

Ü The BMS detects the device. Start Logic and Stop Logic are assigned automatically as Fieldbus Start and Fieldbus Stop if Fieldbus Control is selected as the control place.

If there is a problem in establishing the communication between the device and the BACnet/IP client, see <u>Troubleshooting.</u>

<span id="page-37"></span>
