# 3 Configuration

## 3.1 IP Addresses

### 3.1.1 IP Settings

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

There are 2 ways of assigning IP addresses, see 3.1.2 <u>Assigning IP Addresses Manually</u> and 3.1.3 <u>Assigning IP Address Automatically.</u>

It is only possible to assign valid class A, B, and C IP addresses to the option.

**Table 2: Valid Ranges of IP Addresses**

|**Class**|**Range**|
|---|---|
|A|1.0.0.1–126.255.255.254|
|B|128.1.0.1–191.255.255.254|
|C|192.0.1.1–223.255.254.254|

### 3.1.2 Assigning IP Addresses Manually

1. Set parameter 12-00 IP Address Assignment to [0] Manual.

2. Set parameter 12-01 IP Address to 192-168-0.xxx.<sup>(1)(1)</sup>

3. Set parameter 12-02 Subnet Mask to 255.255.255.0

4. Optionally, set parameter 12-03 Default Gateway.

5. Power cycle the drive.

### 3.1.3 Assigning IP Address Automatically

When assigning IP addresses automatically, parameters 12-01 IP Address to 12-03 Default Gateway become read-only parameters.

1. Set parameter 12-00 IP Address Assignment to [1] DHCP or [2] BOOTP.

### 3.1.4 DHCP/BOOTP Servers

When the IP address is assigned via DHCP/BOOTP server, the assigned IP address and subnet mask can be read out in parameter 12-01 IP Address and parameter 12-02 Subnet Mask.

Parameter 12-04 DHCP Server shows the IP address of the DHCP or BOOTP server found.

**For DHCP only:** Read out the remaining lease time in parameter 12-05 Lease Expires.

<span id="page-13"></span>

Parameter 12-09 Physical Address reads out the MAC address of the option, which is also printed on the label of the option. If using fixed leases with DHCP or BOOTP, the physical MAC address is linked with a fixed IP address.

NOTE: If no DHCP or BOOTP reply has been received after 4 attempts, for example, if the DHCP/BOOTP server has been powered off, the option falls back to the last good known IP address.

Parameter 12-03 Default Gateway is optional and only used in routed networks.

Parameters 12-06 Name Servers to parameter 12-08 Host Name are used with Domain Name Server systems and are all optional. If DHCP or BOOTP is selected as IP address assignment, the parameters are read only.

## 3.2 Ethernet Link Parameters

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

## 3.3 Scanners

### 3.3.1 Scanner Configuration

A system file, for example, EDS or GSD, is not required for configuring a scanner to communicate with the drive. The drive is handled as a generic device and is configured directly in the scanner. 3.3.2 <u>Configuring a Modicon Scanner</u> shows an example of configuring a scanner.

<span id="page-14"></span>

### 3.3.2 Configuring a Modicon Scanner

This example uses the Unity Pro tool from Group Schneider to configure the PLC. The example shows how to set up the protocol and assign I/O mapping to the internal memory of the PLC.

1. In the _Project Browser_ window, right-click _Networks_ and select _New Network_ .

![](_img/p0014-04.png){width=638px}

**Figure 1: Adding a New Network**

2. Assign a name to the new network in the field _Change Name_ .

![](_img/p0014-07.png){width=638px}

**Figure 2: Adding a Name to the New Network**

3. Click _OK_ .

<span id="page-15"></span>

- The new network name shows up under _Networks_ .

4. Click _Networks_ in the _Project Browser_ window to show the main configuration window.

![](_img/p0015-03.png){width=638px}

**Figure 3: Main Configuration Window**

**Table 3: Menu Settings for the Configuration**

|**Menu**|**Menu point**|**Settings**|
|---|---|---|
|Model family|Model family|NOE 0100, NOE 0110|
|Model utilities|I/O scanning|Yes|
||Global data|No|
||Address server|No|
|IP address configuration|Configured/From a server|Configured|
||IP address|192.168.001.020|
||Subnet mask|255.255.255.0|
||Gateway address|0.0.0.0|
|Ethernet configuration|Ethernet configuration|Ethernet II|

5. In the _Configuration_ tab, click _Configured_ .

6. Enter the IP address and subnetwork mask in the respective fields.

   - The protocol is assigned to the scanner.

<span id="page-16"></span>

7. Select the scanner and select the _Function_ menu.

8. Select _ETH TCP II_ to enable the Ethernet.

   - The _Net Link_ menu appears.

9. In the _Net Link_ field, select Danfoss.

![](_img/p0016-05.png){width=584px}

**Figure 4: Net Link Field**

**Table 4: Menu Settings**

|**Menu**|**Menu point**|**Setting**|
|---|---|---|
|Function|Function|ETH TCP IP|
|Net link|Net link|Danfoss|

   - The Danfoss protocol is assigned to the scanner.

10. To configure the scanner to read and write holding registers of the drive, select the Danfoss network.

11. Select the _IO Scanning_ tab.

   - The scanning list appears.

12. Fill out of the list as shown in Figure 5 and Figure 6. Use the information shown in Table 5.

<span id="page-17"></span>

![](_img/p0017-02.png){width=606px}

**Figure 5: Scanning List**

![](_img/p0017-04.png){width=638px}

**Figure 6: IO Scanning List**

<span id="page-18"></span>

**Table 5: Menu Settings**

|**Menu**|**Menu point**|**Setting**|
|---|---|---|
|I/O scanning|IP address|192.168.001.030|
||Unit ID|255|
||Health timeout|1500|
||Repetitive rate|60|
||RD master object|%MW100|
||RD slave index|2910|
||RD length|10 or 20|
||Last value|Hold last|
||VR master object|%MW200|
||VR slave index|2810|
||VR length|10 or 20|
||Description|–|

-  The configuration copies the information stored from %MW200 to %MW209 (10 PCD) or %MW219 (20 PCD) in the PLC to the holding register 2810–2910 (10 PCD) or 2810–2920 (20 PCD) of the drive. The configuration reads the holding registers 2910–2919 (10 PCD) or 2910–2920 (20 PCD) of the drive to the PLC memory %MW100 to %MW109 (10 PCD) or %MW119 (20 PCD).

<span id="page-19"></span>
