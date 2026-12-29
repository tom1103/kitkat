# 6.12 PROFINET-specific Parameters

## 6.12.1 Setting Communication Parameters

Parameter group 12-0* IP Settings contains all basic communication parameters. All parameters are set to PROFINET standard value so that only a minimum change is necessary.

- Parameter 12-00 IP Address Assignment

- Parameter 12-01 IP Address

- Parameter 12-02 Subnet Mask

- Parameter 12-03 Default Gateway

- Parameter 12-04 DHCP Server

- Parameter 12-05 Lease Expires

- Parameter 12-06 Name Servers

- Parameter 12-07 Domain Name

<span id="page-97"></span>

- Parameter 12-08 Host Name

- Parameter 12-09 Physical Address

The PROFINET interface offers several ways of address assignment. Typically, DCP is used and then the PLC assigns the IP address, subnet mask, and other relevant parameters when the communication is established. The following examples show the settings if the PROFINET DCP assignment is used.

**Table 31: Setting up a Drive with Manually Assigned IP Address**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>12-00 IP Address Assignment</td><td>[10] DCP</td></tr>
<tr><td>12-01 IP Address</td><td>0.0.0.0 (from PLC)</td></tr>
<tr><td>12-02 Subnet Mask</td><td>0.0.0.0 (from PLC)</td></tr>
<tr><td>12-03 Default Gateway</td><td>0.0.0.0 (from PLC)</td></tr>
<tr><td>12-04 DHCP Server</td><td>(1)(1)</td></tr>
</table>
</div>

_1) The host name can be set via the LCP, through the DCP command, or by setting the DIP switches on the PROFINET interface._

**Table 32: Setting up a Drive with Automatically (BOOTP/DHCP) Assigned IP Address**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Value</strong></th></tr>
<tr><td>12-00 IP Address Assignment</td><td>[1] DHCP/[2] BOOTP</td></tr>
<tr><td>12-01 IP Address</td><td>Read only</td></tr>
<tr><td>12-02 Subnet Mask</td><td>Read only</td></tr>
<tr><td>12-03 Default Gateway</td><td>Read only</td></tr>
</table>
</div>

By IP address assigned by DHCP/BOOTP/DCP server, the assigned IP address and subnet mask can be read out in parameter 12-01 IP Address and parameter 12-02 Subnet Mask. In parameter 12-04 DHCP Server, the IP address of the found DHCP or BOOTP server is down.

For DHCP only: The remaining lease time can be read out in parameter 12-05 Lease Expires. If the lease time is set to 0, the time never expires.

Parameter 12-09 Physical Address reads out the MAC address of the option, which is also printed on the label of the option.

Parameter 12-03 Default Gateway is optional and only used in routed networks.

NOTE: It is only possible to assign valid class A, B, and C IP addresses to the option. The valid ranges are shown in <u>Table 31.</u>

**Table 33: Valid Ranges for IP Addresses**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Class</strong></th><th><strong>Range</strong></th></tr>
<tr><td>A</td><td>1.0.0.1–126.255.255.254</td></tr>
<tr><td>B</td><td>128.1.0.1–191.255.255.254</td></tr>
<tr><td>C</td><td>192.0.1.1–223.255.254.254</td></tr>
</table>
</div>

## 6.12.2 Ethernet Link Parameters

The following parameters provide Ethernet link information:

- Parameter 12-10 Link Status

- Parameter 12-11 Link Duration

- Parameter 12-12 Auto Negotiation

<span id="page-98"></span>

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
