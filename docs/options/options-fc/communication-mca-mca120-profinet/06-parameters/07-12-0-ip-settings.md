# 6.7 12-0* IP Settings

### 12-00 IP Address Assignment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type: Uint8</strong></td><td>Change during operation: True</td><td></td><td></td></tr>
</table>
</div>

Select the method for assigning the IP address.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Manual|Set the IP address in parameter12-01 IP Address.|
|[1]|DHCP|Assign the IP address via DHCP server.|
|[2]|BOOTP|Assign the IP address via BOOTP server.|
|[3]|Disable||

NOTE: This option is only available in FC 102 and FC 202.

### 12-01 IP Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configure the IP address of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP, [2] BOOTP, or via DIP switches.

### 12-02 Subnet Mask

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configure the IP subnet mask of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP or [2] BOOTP.

<span id="page-87"></span>

### 12-03 Default Gateway

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup<sup>(1)(1)</sup></td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) VLT® AQUA Drive FC 202 has 2 setups._

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

### 12-04 DHCP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available for VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

NOTE: A power cycle is necessary after setting the IP parameters manually.

This parameter is read-only. It shows the IP address of the found DHCP or BOOTP server.

### 12-05 Lease Expires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeDifferenceWithDateIndication</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available for VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.

This parameter is read-only. It shows the lease time for the current DHCP-assigned IP address.

### 12-06 Name Servers

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

IP addresses of the domain name servers. Can be automatically assigned when using DHCP.

### 12-07 Domain Name

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 48</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[48]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-88"></span>

Domain name of the attached network. Can be automatically assigned when using DHCP network.

### 12-08 Host Name

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 48</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[48]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: The display of the drive only shows the 1st 19 characters, but the remaining characters are stored in the drive.

Logical (given) name of the option.

### 12-09 Physical Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 17</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[17]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the physical (MAC) address of the option.
