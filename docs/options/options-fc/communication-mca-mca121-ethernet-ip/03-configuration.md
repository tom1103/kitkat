# 3 Configuration

## 3.1 IP Settings

All IP-related parameters are in parameter group 12-0* IP Settings:

- Parameter 12-00 IP Address Assignment

- Parameter 12-01 IP Address

- Parameter 12-02 Subnet Mask

- Parameter 12-03 Default Gateway

- Parameter 12-04 DHCP Server

- Parameter 12-05 Lease Expires

- Parameter 12-06 Name Servers

- Parameter 12-07 Domain Name

- Parameter 12-08 Host Name

- Parameter 12-09 Physical Address

There are 2 ways of assigning IP addresses, see 3.2 <u>Assigning IP Addresses Manually</u> and 3.3 <u>Assigning IP Address Automatically.</u>

## 3.2 Assigning IP Addresses Manually

1. Set parameter 12-00 IP Address Assignment to [0] Manual.

2. Set parameter 12-01 IP Address to 192-168-0.xxx.<sup>(1)(1)</sup>

3. Set parameter 12-02 Subnet Mask to 255.255.255.0

4. Optionally, set parameter 12-03 Default Gateway.

5. Power cycle the drive.

## 3.3 Assigning IP Address Automatically

When assigning IP addresses automatically, parameters 12-01 IP Address to 12-03 Default Gateway become read-only parameters.

1. Set parameter 12-00 IP Address Assignment to [1] DHCP or [2] BOOTP.

## 3.4 DHCP/BOOTP Servers

When the IP address is assigned via DHCP/BOOTP server, the assigned IP address and subnet mask can be read out in parameter 12-01 IP Address and parameter 12-02 Subnet Mask.

Parameter 12-04 DHCP Server shows the IP address of the DHCP or BOOTP server found.

**For DHCP only:** Read out the remaining lease time in parameter 12-05 Lease Expires.

Parameter 12-09 Physical Address reads out the MAC address of the option, which is also printed on the label of the option. If using fixed leases with DHCP or BOOTP, the physical MAC address is linked with a fixed IP address.

NOTE: If no DHCP or BOOTP reply has been received after 4 attempts, for example, if the DHCP/BOOTP server has been powered off, the option falls back to the last good known IP address.

Parameter 12-03 Default Gateway is optional and only used in routed networks.

Parameters 12-06 Name Servers to parameter 12-08 Host Name are used with Domain Name Server systems and are all optional. If DHCP or BOOTP is selected as IP address assignment, the parameters are read only.

_1) Class C IP addresses are just examples. Any valid IP address can be entered._

<span id="page-13"></span>

## 3.5 Ethernet Link Parameters

The following parameters provide Ethernet link information:

- Parameter 12-10 Link Status

- Parameter 12-11 Link Duration

- Parameter 12-12 Auto Negotiation

- Parameter 12-13 Link Speed

- Parameter 12-14 Link Duplex

NOTE: The Ethernet link parameters are unique per port.

Parameter 12-10 Link Status and parameter 12-11 Link Duration show information on the link status per port. Parameter 12-10 Link Status shows [0] No Link or [1] Link according to the status of the present port.

Parameter 12-11 Link Duration shows the duration of the link on the present port. If the link is broken, the counter resets.

Parameter 12-12 Auto Negotiation is a feature that enables 2 connected Ethernet devices to select a common transmission parameter, such as speed and duplex mode. In this process, the connected devices first share their capabilities for these parameters and then select the fastest transmission mode that they both support. By default, this function is enabled. Incapability between the connected devices may lead to decreased communication performance. To avoid decreased performance, disable auto negotiation.

If parameter 12-12 Auto Negotiation is set to [0] Off, link speed and duplex mode can be configured manually in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

Parameter 12-13 Link Speed shows/sets the link speed per port. If no link is present, none is shown.

Parameter 12-14 Link Duplex shows/sets the duplex mode per port:

- Half duplex provides communication in both directions, but only in 1 direction at a time (not simultaneously).

- Full duplex allows communication in both directions, and unlike half duplex, it allows simultaneous communication in both directions.

## 3.6 Scanner Configuration

### 3.6.1 EDS File

Danfoss provides an English EDS (electronic datasheet) file covering all voltage and power sizes for offline configuration.

[The EDS file can be downloaded from: www.danfoss.com.](https://www.danfoss.com/en/service-and-support/downloads/dds/fieldbus-configuration-files/#tab-downloads)

### 3.6.2 Configuring a Rockwell Master

To configure a Rockwell (Allen-Bradley) scanner to operate with an EtherNet/IP device, install the EDS file using the EDS hardware installation tool.

1. In _Rockwell EDS Hardware Installation Tool_ , go to _Tools_ > _EDS Hardware Installation Tool_ .

<span id="page-14"></span>

![](_img/p0014-01.png){width=284px}

2. Click _Next_ to start the EDS wizard tool.

![](_img/p0014-04.jpg){width=529px}

3. Select _Register a directory of EDS files_ and click _Next_ to register the directory containing the EDS files.

<span id="page-15"></span>

![](_img/p0015-01.png){width=638px}

4. Select the directory containing the EDS files and click _Next_ to test for errors in each of the EDS files.

![](_img/p0015-03.jpg){width=638px}

5. Optional: It is possible to change the icon associated with a device. Click the device, click _Change icon_ > _Next_ .

<span id="page-16"></span>

![](_img/p0016-01.png){width=638px}

6. Click _Finish_ after completion of the EDS wizard.

![](_img/p0016-03.jpg){width=638px}

### 3.6.3 Configuration Example with a Rockwell Scanner

The following example sets up the configuration between a Rockwell scanner and a VLT® drive, where the I/O assembly 100/150 is used.

<span id="page-17"></span>

![](_img/p0017-01.png){width=682px}

**Figure 1: Configuration Example Between a Rockwell Scanner and a VLT® Drive**

The scanner sends 2 words. The 1st word is the control word (CTW) of the drive, and the 2nd word is the main reference value (MRV). The drive sends 2 words to the scanner. The 1st word is the status word (STW), and the 2nd word is the main actual value (MAV), which is the actual speed.

The drive has the IP address 192.168.0.121, and the data is updated cyclical every 20 ms in each direction (RPI = 20 ms). To get the best network performance, the data is sent unicast between the scanner and the drive.

<span id="page-18"></span>

![](_img/p0018-01.jpg){width=465px}

|e30be162.10|
|---|

**Figure 2: Adding a Drive to the Scanner**

<span id="page-19"></span>

![](_img/p0019-01.png){width=682px}

**Figure 3: Limiting the Number of Devices in the Catalog View**

![](_img/p0019-03.png){width=682px}

**Figure 4: Naming the Drive and Assigning the IP Address**

<span id="page-20"></span>

![](_img/p0020-01.png){width=682px}

**Figure 5: Selecting the Change Option in the Module Definition Part**

<span id="page-21"></span>

VLT® EtherNet/IP MCA 121 > Programming Guide > Configuration

![](_img/p0021-01.jpg){width=682px}

*Figure 6: Changing the Settings*

**Figure 7: Changing the Connection Properties**

<span id="page-22"></span>

![](_img/p0022-01.png){width=682px}

**Figure 8: Setting the RPI, Input Type, and Input Trigger**

![](_img/p0022-03.png){width=682px}

**Figure 9: Actual Values of the Drive**

<span id="page-23"></span>

![](_img/p0023-01.png){width=682px}

**Figure 10: Online IP Address Settings of the Drive**

![](_img/p0023-03.png){width=682px}

**Figure 11: Online Port Configuration of the Drive**

<span id="page-24"></span>

![](_img/p0024-01.png){width=682px}

**Figure 12: Drive Successfully Created in Hardware Configuration**

<span id="page-25"></span>

![](_img/p0025-01.png){width=682px}

**Figure 13: Tags for the Drive Created in the Controller Tags-window**

## 3.7 IP Traffic

The use of Ethernet-based network for industrial automation purposes requires careful and thorough network design. Especially the use of active network components like switches and routers requires detailed know-how about the behavior of IP traffic.

##### Multicast/unicast

Multicast traffic is addressed to several recipients. Each host processes the received multicast packet to determine if it is the target for the packet. If not, the IP package is discarded. This causes an excessive network load of each node in the network since they are flooded with multicast packages. The nature of EtherNet/IP traffic is that all originator-to-target is unicast (point-to-point), but target-to-originator traffic is optional multicast. This enables several listen-only connections to a single host. The VLT® EtherNet/IP MCA 121 supports both multicast and unicast traffic.

In switched networks, hosts also have the risk of becoming flooded with multicast traffic. A switch usually forwards traffic by MAC address tables built by looking into the source address field of all the frames that it receives. A multicast MAC address is never used as a source address for a packet. Such addresses do not appear in the MAC address table, and the switch has no method for learning them, so it forwards all multicast traffic to all connected hosts.

##### IGMP

IGMP (Internet Group Management Protocol) is an integrated part of IP. It allows hosts to join or leave a multicast host group. Group membership information is exchanged between a specific host and the nearest multicast router.

For EtherNet/IP networks, the switches used must support IGMP snooping. IGMP snooping enables the switch to listen in on the IGMP conversation between hosts and routers. The switch then recognizes which hosts are members of which groups, thus being able to forward multicast traffic only to the appropriate hosts.

##### Redundancy

For an Ethernet network to function properly, only 1 active path can exist between 2 nodes. Spanning-tree protocol is a link management protocol that provides path redundancy while preventing undesirable loops in the network. When loops occur, some switches see stations appearing on both sides. This condition confuses the forwarding algorithm and allows duplicate frames to be forwarded.

<span id="page-26"></span>
