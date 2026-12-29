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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Interface X1/X2 MAC address</td><td>00:1B:08: xx:xx:xx</td><td>The MAC address of interface X1/X2. The value is read-only.</td></tr>
<tr><td rowspan="3">IPv4 addressing method</td><td>Disable</td><td>Only link-local IP address in the 169.254.xxx.xxx range is active.</td></tr>
<tr><td>Static IP</td><td>A static IP address is entered manually.</td></tr>
<tr><td>Automatic</td><td>IP address is assigned via a DHCP or BOOTP server.</td></tr>
<tr><td>Requested IPv4 ad-dress</td><td>xxx.xxx.xxx.xxx</td><td>If Automatic is selected as the IPv4 addressing method and no DHCP/BOOTP server is present, the X1/X2 interface automatically configures an IP address and subnet mask in the 169.254.xxx.xxx range.</td></tr>
</table>
</div>

<span id="page-34"></span>

**Table 24: IPv4 Settings -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Requested IPv4 sub-net mask</td><td>xxx.xxx.xxx.xxx</td><td>The requested IPv4 subnet mask for the interface.</td></tr>
<tr><td>Requested IPv4 gate-way address</td><td>xxx.xxx.xxx.xxx</td><td>Requested IPv4 gateway address for the interface.</td></tr>
<tr><td rowspan="2">Enable ACD</td><td>Enable</td><td rowspan="2">Request to enable or disable Address Conflict Detection for the inter-face.<br>The change does not take effect before a power cycle is performed. If no conflicts are detected, ACD activity shows 0. If an address conflict oc-curs, the ACD activity shows 1, and the IPv4 interface reverts to an auto-matically assigned IP address in the 169.254.xxx.xxx range.</td></tr>
<tr><td>Disable (default)</td></tr>
<tr><td>DNS server 1, 2</td><td>xxx.xxx.xxx.xxx</td><td>The user-requested Domain Name Server 1 for the interface (for manual IP addressing mode only).</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th><th><strong>Default value</strong></th><th><strong>Setting for BACnet</strong></th><th><strong>Minimum value</strong></th><th><strong>Maximum value</strong></th><th><strong>Unit</strong></th></tr>
<tr><td>10.3.7.2.1</td><td>Device Instance</td><td>7100</td><td>1</td><td>1</td><td>1</td><td>4194303</td><td>–</td></tr>
<tr><td>10.3.7.2.4</td><td>I-AM Service</td><td>7103</td><td>Send at Power-up</td><td>Send at Power-up</td><td>0</td><td>1</td><td>–</td></tr>
<tr><td>10.3.7.2.6</td><td>APDU Segment Timeout</td><td>7105</td><td>5000</td><td>5000</td><td>3000</td><td>10000</td><td>ms</td></tr>
<tr><td>10.3.7.2.7</td><td>APDU Timeout</td><td>7106</td><td>6000</td><td>6000</td><td>5000</td><td>65535</td><td>ms</td></tr>
<tr><td>10.3.7.2.8</td><td>Number Of APDU Retries</td><td>7109</td><td>3</td><td>3</td><td>0</td><td>255</td><td>–</td></tr>
</table>
</div>

<span id="page-35"></span>

**Table 26: BACnet Interface Parameters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index</strong></th><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th><th><strong>Default value</strong></th><th><strong>Setting for BACnet</strong></th><th><strong>Minimum value</strong></th><th><strong>Maximum value</strong></th><th><strong>Unit</strong></th></tr>
<tr><td>10.3.7.2.9</td><td>Daylight Saving Status</td><td>7107</td><td>False</td><td>False (Unchecked)</td><td>False</td><td>True</td><td>–</td></tr>
<tr><td>10.3.7.2.10</td><td>UTC Offset</td><td>7110</td><td>0</td><td>0</td><td>-1440</td><td>1440</td><td>min</td></tr>
<tr><td>10.3.7.2.12</td><td>BACnet Password</td><td>7112</td><td>Empty</td><td>–</td><td>–</td><td>–</td><td>–</td></tr>
<tr><td>10.3.7.2.13</td><td>BACnet/IP UDP Port</td><td>7113</td><td>47808</td><td>47808</td><td>47808</td><td>65535</td><td>–</td></tr>
<tr><td>10.3.7.2.14</td><td>BACnet Connection Timeout</td><td>6448</td><td>60.00</td><td>60.00</td><td>10.00</td><td>18000.00</td><td>s</td></tr>
<tr><td>10.3.7.2.16</td><td>BACnet Timeout Response</td><td>4587</td><td>Info</td><td>Info</td><td>1</td><td>10</td><td>–</td></tr>
</table>
</div>

2. Configure the parameters for enabling the drive to respond to commands from the BACnet/IP client.

   - In MyDrive® Insight, go to _Setup and Service_ > _Parameter_ > _Live_ > _Application_ > _Control Places_ .

   - In the control panel, navigate to parameter group 5.5 Control Places.

**Table 27: BACnet/IP Response Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index</strong></th><th><strong>Parameter name</strong></th><th><strong>Default value</strong></th><th><strong>Setting for BACnet</strong></th></tr>
<tr><td>5.5.2.1</td><td>Control Place Selection</td><td>Advanced Control</td><td>Advanced Control/Fieldbus Control</td></tr>
<tr><td>5.5.2.7</td><td>Fieldbus Speed Reference Source</td><td>Fieldbus Reference, None</td><td>Fieldbus Reference, None</td></tr>
<tr><td>5.5.4.1.2</td><td>Fieldbus Speed Reference Logic</td><td>Source 1</td><td>Source 1</td></tr>
<tr><td>5.5.6.1.1</td><td>Advanced Start Input</td><td>Fieldbus Start, Inte-grated I/O T13 Digital Input</td><td>Fieldbus Start</td></tr>
<tr><td>5.5.6.1.2</td><td>Advanced Start Logic</td><td>OR</td><td>Source 1</td></tr>
<tr><td>5.5.6.1.3</td><td>Advanced Start Backward Input</td><td>False, False</td><td>False, False</td></tr>
<tr><td>5.5.6.1.4</td><td>Advanced Start Backward Logic</td><td>Source 1</td><td>Source 1</td></tr>
<tr><td>5.5.6.1.5</td><td>Advanced Stop Inverse Input</td><td>Fieldbus stop, True</td><td>Fieldbus stop, True</td></tr>
<tr><td>5.5.6.1.6</td><td>Advanced Stop Inverse Logic</td><td>Source 1</td><td>Source 1</td></tr>
<tr><td>5.5.6.1.7</td><td>Advanced Coast Inverse Input</td><td>Fieldbus coast, True</td><td>Fieldbus coast, True</td></tr>
</table>
</div>

<span id="page-36"></span>

**Table 27: BACnet/IP Response Parameters - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter index</strong></th><th><strong>Parameter name</strong></th><th><strong>Default value</strong></th><th><strong>Setting for BACnet</strong></th></tr>
<tr><td>5.5.6.1.8</td><td>Advanced Coast Inverse Logic</td><td>Source 1</td><td>Source 1</td></tr>
<tr><td>5.5.6.1.9</td><td>Advanced Reversing Input</td><td>Fieldbus reverse, False</td><td>Fieldbus reverse, False</td></tr>
<tr><td>5.5.6.1.10</td><td>Advanced Reverse Logic</td><td>OR</td><td>OR</td></tr>
<tr><td>5.5.6.1.11</td><td>Advanced Reset Input</td><td>Fieldbus reset, Inte-grated I/O T17 Digital Input</td><td>Fieldbus reset, Integrated I/O T17 Digital Input</td></tr>
<tr><td>5.5.6.1.13</td><td>Advanced Start Mode</td><td>State High Start</td><td>State High Start</td></tr>
<tr><td>5.5.6.1.15</td><td>Fieldbus CTW Feature Bits</td><td>Enabled</td><td>Enabled</td></tr>
<tr><td>5.5.6.2.1</td><td>Adv. Speed Reference Source</td><td>Fieldbus reference, Reference 1 input</td><td>Fieldbus reference</td></tr>
<tr><td>5.5.6.2.2</td><td>Adv. Speed Reference Logic</td><td>Sum</td><td>Source 1</td></tr>
<tr><td>5.5.6.2.3</td><td>Adv. Speed Reference Toggle Input</td><td>False</td><td>False</td></tr>
</table>
</div>

Ü The BMS detects the device. Start Logic and Stop Logic are assigned automatically as Fieldbus Start and Fieldbus Stop if Fieldbus Control is selected as the control place.

If there is a problem in establishing the communication between the device and the BACnet/IP client, see <u>Troubleshooting.</u>

<span id="page-37"></span>
