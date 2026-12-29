# 6.13 Parameter Group 12- Ethernet

## 6.13.1 12-0* IP Settings

### 12-00 IP Address Assignment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the method for assigning the IP address.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Manual</td><td>Set the IP address in parameter 12-01 IP Address.</td></tr>
<tr><td>[1]</td><td>DHCP</td><td>Assign the IP address via DHCP server.</td></tr>
<tr><td>[2]</td><td>BOOTP</td><td>Assign the IP address via BOOTP server.</td></tr>
<tr><td>[10]</td><td>DCP</td><td>Assign the IP address via DCP server.</td></tr>
<tr><td>[20]</td><td>From node ID</td><td></td></tr>
</table>
</div>

### 12-01 IP Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configure the IP address of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP, [2] BOOTP, or via DIP switches. In POWERLINK, the IP address follows the last by of parameter 12-60 Node ID and the 1st part is fixed to 192.168.100 (node ID).

### 12-02 Subnet Mask

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configure the IP subnet mask of the option. Read-only if parameter 12-00 IP Address Assignment is set to [1] DHCP or [2] BOOTP.

### 12-03 Default Gateway

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 4294967295</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

### 12-04 DHCP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
</table>
</div>

<span id="page-393"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<span id="page-394"></span>

This parameter is read-only. It shows the physical (MAC) address of the option.

## 6.13.2 12-1* Ethernet Link Parameters

### 12-10 Link Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No link</td><td><strong>Parameter type:</strong></td><td>Readout, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the link status of the Ethernet ports. Index [0] is used for port 1, and index [1] is used for port 2. For EtherCAT, index [0] is for the in-port, and index [1] is for the out-port.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No link</td></tr>
<tr><td>[1]</td><td>Link</td></tr>
</table>
</div>

### 12-11 Link Duration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeDifferenceWithDateIndication</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the duration of the present link on each port in dd:hh:mm:ss.

### 12-12 Auto Negotiation

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

### 12-13 Link Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, None is shown.

<span id="page-395"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0]</td><td>None</td><td></td><td></td></tr>
<tr><td>[1]</td><td>10 Mbps</td><td></td><td></td></tr>
<tr><td>[2]</td><td>100 Mbps</td><td></td><td></td></tr>
<tr><td>12-14 Link Duplex</td><td></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: In POWERLINK, this parameter is locked to half duplex.

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Half duplex</td><td></td></tr>
<tr><td>[1]</td><td>Full duplex</td><td></td></tr>
</table>
</div>

### 12-18 Supervisor MAC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[6]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

MAC addresses of currently active supervisors.

### 12-19 Supervisor IP Addr.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

IP addresses of currently active supervisors.

## 6.13.3 12-2* Process Data

### 12-20 Control Instance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 255</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the connection to the master.

- In Ethernet/IP: If no CIP connection is present, None is shown.

- In EtherCAT: If no connection is active, None is shown, otherwise it shows the active PDO.

<span id="page-396"></span>

l In POWERLINK: If no connection is active, None is shown, otherwise it shows the active PDO (23).

### 12-21 Process Data Config Write

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[109]</td><td>Mode of operation</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[302]</td><td>Minimum reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum reference</td><td></td></tr>
<tr><td>[311]</td><td>Jog speed [Hz]</td><td></td></tr>
<tr><td>[312]</td><td>Catch up/slow down value</td><td></td></tr>
<tr><td>[319]</td><td>Jog speed [RPM]</td><td></td></tr>
<tr><td>[321]</td><td>Touch target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[322]</td><td>Master scale numerator</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[323]</td><td>Master scale denominator</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[326]</td><td>Master Offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[328]</td><td>Master offset speed ref</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.2X or newer.</td></tr>
<tr><td>[330]</td><td>Min. speed ramp time</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 ramp up time</td><td></td></tr>
<tr><td>[342]</td><td>Ramp 1 ramp down time</td><td></td></tr>
<tr><td>[351]</td><td>Ramp 2 ramp up time</td><td></td></tr>
<tr><td>[352]</td><td>Ramp 2 ramp down time</td><td></td></tr>
<tr><td>[361]</td><td>Ramp 3 ramp up time</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
</table>
</div>

![](../_img/p0396-04.png){width=701px}

<span id="page-397"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[362]</td><td>Ramp 3 ramp down time</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[380]</td><td>Jog/homing ramp time jog ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Quick stop ramp time</td><td></td></tr>
<tr><td>[411]</td><td>Motor speed low limit [RPM]</td><td></td></tr>
<tr><td>[412]</td><td>Motor speed low limit [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Motor speed high limit [RPM]</td><td></td></tr>
<tr><td>[414]</td><td>Motor speed high limit [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Torque limit motor mode</td><td></td></tr>
<tr><td>[417]</td><td>Torque limit generator mode</td><td></td></tr>
<tr><td>[482]</td><td>Power limit motor mode</td><td></td></tr>
<tr><td>[483]</td><td>Power limit generator mode</td><td></td></tr>
<tr><td>[491]</td><td>Positive speed limit [RPM]</td><td></td></tr>
<tr><td>[492]</td><td>Positive speed limit [Hz]</td><td></td></tr>
<tr><td>[493]</td><td>Negative speed limit [RPM]</td><td></td></tr>
<tr><td>[494]</td><td>Negative speed limit [Hz]</td><td></td></tr>
<tr><td>[495]</td><td>Positive torque limit</td><td></td></tr>
<tr><td>[496]</td><td>Negative torque limit</td><td></td></tr>
<tr><td>[553]</td><td>Term. 29 high ref./feedb. value</td><td></td></tr>
<tr><td>[558]</td><td>Term. 33 high ref./feedb. value</td><td></td></tr>
<tr><td>[590]</td><td>Digital &amp; relay bus control</td><td></td></tr>
<tr><td>[593]</td><td>Pulse out #27 bus control</td><td></td></tr>
<tr><td>[595]</td><td>Pulse out #29 bus control</td><td></td></tr>
<tr><td>[597]</td><td>Pulse out #30/6 bus control</td><td></td></tr>
<tr><td>[615]</td><td>Terminal 53 high ref./feedb. value</td><td></td></tr>
<tr><td>[625]</td><td>Terminal 54 high ref./feedb. value</td><td></td></tr>
<tr><td>[653]</td><td>Term 42 output bus ctrl</td><td></td></tr>
<tr><td>[663]</td><td>Terminal X30/8 bus control</td><td></td></tr>
<tr><td>[673]</td><td>Terminal X45/1 bus control</td><td></td></tr>
<tr><td>[683]</td><td>Terminal X45/3 bus control</td><td></td></tr>
<tr><td>[702]</td><td>Speed PID proportional gain</td><td></td></tr>
<tr><td>[703]</td><td>Speed PID integral time</td><td></td></tr>
<tr><td>[708]</td><td>Speed PID feed forward factor</td><td></td></tr>
<tr><td>[748]</td><td>PCD feed forward</td><td></td></tr>
<tr><td>[890]</td><td>Bus jog 1 speed</td><td></td></tr>
<tr><td>[891]</td><td>Bus jog 2 speed</td><td></td></tr>
</table>
</div>

![](../_img/p0397-02.png){width=720px}

<span id="page-398"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td></td></tr>
<tr><td>[1681]</td><td>Fieldbus sync. REF</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1683]</td><td>Fieldbus pos. REF</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td></td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td></td></tr>
<tr><td>[1688]</td><td>Fieldbus torque FF.</td><td></td></tr>
<tr><td>[1728]</td><td>SSI status bits</td><td></td></tr>
<tr><td>[1740]</td><td>Fieldbus sync. delta</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[1741]</td><td>Fieldbus profile velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1742]</td><td>Fieldbus velocity FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1743]</td><td>Fieldbus acceleration FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1744]</td><td>Fieldbus target velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1782]</td><td>Home position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
<tr><td>[1783]</td><td>Homing speed</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1788]</td><td>Master home position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1797]</td><td>Number of CAM cycles</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
</table>
</div>

<span id="page-399"></span>

### 12-22 Process Data Config Read

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1472]</td><td>Legacy alarm word</td><td></td></tr>
<tr><td>[1473]</td><td>Legacy warning word</td><td></td></tr>
<tr><td>[1474]</td><td>Leg. ext. status word</td><td></td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td></td></tr>
<tr><td>[1501]</td><td>Running hours</td><td></td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td></td></tr>
<tr><td>[1583]</td><td>Motor Ud</td><td>View the motor voltage on the d-axis. The value is a calculated value for controlling the motor.</td></tr>
<tr><td>[1584]</td><td>Motor Uq</td><td>View the motor voltage on the q-axis. The value is a calculated value for controlling the motor.</td></tr>
<tr><td>[1585]</td><td>Motor Id</td><td>View the motor d-axis current measured as a mean value, IRMS.</td></tr>
<tr><td>[1586]</td><td>Motor Iq</td><td>View the motor q-axis current measured as a mean value, IRMS.</td></tr>
<tr><td>[1600]</td><td>Control word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference %</td><td></td></tr>
<tr><td>[1603]</td><td>Status word</td><td></td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td></td></tr>
<tr><td>[1606]</td><td>Actual position</td><td></td></tr>
<tr><td>[1607]</td><td>Target position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[1608]</td><td>Position error</td><td></td></tr>
<tr><td>[1609]</td><td>Custom readout</td><td></td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td></td></tr>
<tr><td>[1612]</td><td>Motor voltage</td><td></td></tr>
<tr><td>[1613]</td><td>Frequency</td><td></td></tr>
</table>
</div>

<span id="page-400"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1614]</td><td>Motor current</td><td></td></tr>
<tr><td>[1615]</td><td>Frequency [%]</td><td></td></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Speed [RPM]</td><td></td></tr>
<tr><td>[1618]</td><td>Motor thermal</td><td></td></tr>
<tr><td>[1619]</td><td>Thermistor sensor temperature</td><td></td></tr>
<tr><td>[1620]</td><td>Motor angle</td><td></td></tr>
<tr><td>[1621]</td><td>Torque [%] high res.</td><td></td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td></td></tr>
<tr><td>[1623]</td><td>Motor shaft power [kW]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td></td></tr>
<tr><td>[1625]</td><td>Torque [Nm] high</td><td></td></tr>
<tr><td>[1628]</td><td>Angle error</td><td></td></tr>
<tr><td>[1630]</td><td>DC link voltage</td><td></td></tr>
<tr><td>[1632]</td><td>Brake energy /s</td><td></td></tr>
<tr><td>[1633]</td><td>Brake energy average</td><td></td></tr>
<tr><td>[1634]</td><td>Heatsink temp.</td><td></td></tr>
<tr><td>[1635]</td><td>Inverter thermal</td><td></td></tr>
<tr><td>[1638]</td><td>SL controller state</td><td></td></tr>
<tr><td>[1639]</td><td>Control card temp.</td><td></td></tr>
<tr><td>[1642]</td><td>Service log counter</td><td></td></tr>
<tr><td>[1644]</td><td>Speed error [RPM]</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td></td></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>External reference</td><td></td></tr>
<tr><td>[1651]</td><td>Pulse reference</td><td></td></tr>
<tr><td>[1652]</td><td>Feedback[Unit]</td><td></td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td></td></tr>
<tr><td>[1657]</td><td>Feedback [RPM]</td><td></td></tr>
<tr><td>[1660]</td><td>Digital input</td><td></td></tr>
<tr><td>[1661]</td><td>Terminal 53 switch setting</td><td></td></tr>
<tr><td>[1662]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[1663]</td><td>Terminal 54 switch setting</td><td></td></tr>
<tr><td>[1664]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[1665]</td><td>Analog output 42 [mA]</td><td></td></tr>
</table>
</div>

<span id="page-401"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1666]|Digital output [bin]||
|[1667]|Freq. input #29 [Hz]||
|[1668]|Freq. input #33 [Hz]||
|[1669]|Pulse output #27 [Hz]||
|[1670]|Pulse output #29 [Hz]||
|[1671]|Relay output [bin]||
|[1672]|Counter A||
|[1673]|Counter B||
|[1674]|Prec. stop counter||
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1678]|Analog out X45/1 [mA]||
|[1679]|Analog out X45/3 [mA]||
|[1684]|Comm. option STW||
|[1687]|Bus readout alarm/warning||
|[1689]|Configurable alarm/warning word||
|[1690]|Alarm word||
|[1691]|Alarm word 2||
|[1692]|Warning word||
|[1693]|Warning word 2||
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1696]|Maintenance word||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Ext. status word 3||
|[1728]|SSI status bits||
|[1766]|SSI status||
|[1767]|Raw inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abs. pos. high||
|[1804]|Mech brake count||
|[1820]|Commanded position||

<span id="page-402"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1821]</td><td>Master position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1823]</td><td>Virtual master pos.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1824]</td><td>Marker pos. offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[1825]</td><td>Latched actual pos.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[1826]</td><td>Actual velocity [pu/s]</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1827]</td><td>Safe opt. est. speed</td><td></td></tr>
<tr><td>[1828]</td><td>Safe opt. meas. speed</td><td></td></tr>
<tr><td>[1829]</td><td>Safe opt. speed error</td><td></td></tr>
<tr><td>[1836]</td><td>Analog input X48/2 [mA]</td><td></td></tr>
<tr><td>[1837]</td><td>Temp. input X48/4</td><td></td></tr>
<tr><td>[1838]</td><td>Temp. input X48/7</td><td></td></tr>
<tr><td>[1839]</td><td>Temp. input X48/10</td><td></td></tr>
<tr><td>[1840]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Analog input X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 digital output [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>Last warning</td><td></td></tr>
<tr><td>[1848]</td><td>Last warning counter</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1861]</td><td>Temp. input X48 max</td><td></td></tr>
<tr><td>[1864]</td><td>Power based speed limit</td><td></td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
</table>
</div>

<span id="page-403"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1889]</td><td>Mode of operation display</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1898]</td><td>Expected time to ramp down</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[1899]</td><td>Speed PID torque FF. [Nm]</td><td></td></tr>
</table>
</div>

### 12-23 Process Data Config Write Size

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>16</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only valid for EtherCat.

Use this parameter to configure the PCD write size in bits. Only values of multiples of 8 are valid.

### 12-24 Process Data Config Read Size

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>16</td><td><strong>Parameter type:</strong></td><td>Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only valid for EtherCAT.

Use this parameter to configure the PCD read size in bits. Only values of multiples of 8 are valid.

### 12-27 Master Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter holds the valid ip addresses for masters that are allowed to control this follower. If both indexes are set to 0.0.0.0, all masters have access.

### 12-28 Store Data Values

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-404"></span>

This parameter activates a function that stores all parameter values in the non-volatile memory (EEPROM) thus retaining parameter values at power-down. The parameter returns to [0] Off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Store all setups</td><td></td></tr>
<tr><td>[2]</td><td>Store all setups</td><td></td></tr>
</table>
</div>

### 12-29 Store Always

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Activates a function that always stores received parameter data in the non-volatile memory (EEPROM).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

## 6.13.4 12-3* EtherNet/IP

### 12-30 Warning Parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the EtherNet/IP-specific 16-bit status word.

**Table 43: 16-Bit Status Word, EtherNet/IP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Owned</td></tr>
<tr><td>1</td><td>Not used</td></tr>
<tr><td>2</td><td>Configured</td></tr>
<tr><td>3</td><td>Not used</td></tr>
<tr><td>4</td><td>Not used</td></tr>
<tr><td>5</td><td>Not used</td></tr>
<tr><td>6</td><td>Not used</td></tr>
<tr><td>7</td><td>Not used</td></tr>
<tr><td>8</td><td>Minor recoverable fault</td></tr>
<tr><td>9</td><td>Minor unrecoverable fault</td></tr>
<tr><td>10</td><td>Major recoverable fault</td></tr>
<tr><td>11</td><td>Major unrecoverable fault</td></tr>
<tr><td>12</td><td>Not used</td></tr>
</table>
</div>

<span id="page-405"></span>

**Table 43: 16-Bit Status Word, EtherNet/IP -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>13</td><td>Not used</td></tr>
<tr><td>14</td><td>Not used</td></tr>
<tr><td>15</td><td>Not used</td></tr>
</table>
</div>

### 12-31 Net Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the reference source in instance 21/71.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

### 12-32 Net Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uin8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the control source in instance 21/71.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>On</td><td></td></tr>
</table>
</div>

### 12-33 CIP Revision

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the CIP version of the option software.

### 12-34 CIP Product Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the CIP product code.

<span id="page-406"></span>

### 12-35 EDS Parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [1000]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is used to configure the drive via DeviceNet and build the EDS-file.

### 12-37 COS Inhibit Timer

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Read-only change-of-state inhibit timer. If the option is configured for COS operation, this inhibit timer can be configured in the forward open telegram to prevent the continuously changing PCD data from generating extensive network traffic. The inhibit time is in ms. 0 = disabled.

### 12-38 COS Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Change-of-state PCD filters. Sets up a filter mask for each word of process data when operating in COS mode. Single bits in the PCDs can be filtered in/out.

## 6.13.5 12-4* Modbus TCP

### 12-40 Status Parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the Modbus TCP-specific 16-bit status word.

**Table 44: 16-Bit Status Word, Modbus TCP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Bit = [0]</strong></th><th><strong>Bit = [1]</strong></th></tr>
<tr><td>0</td><td>Link status port 1</td><td>Disconnected</td><td>Connected</td></tr>
<tr><td>1</td><td>Link status port 2</td><td>Disconnected</td><td>Connected</td></tr>
<tr><td>2</td><td>Link speed</td><td>0/10 Mbps</td><td>100 Mbps</td></tr>
<tr><td>3</td><td>Link duplex</td><td>Half</td><td>Full</td></tr>
<tr><td>4</td><td>Port 502 communication</td><td>No</td><td>Yes</td></tr>
<tr><td>5</td><td>UNUSED</td><td>–</td><td>–</td></tr>
<tr><td>6</td><td>Valid IP address</td><td>No</td><td>Yes</td></tr>
<tr><td>7</td><td>Modbus timeout (30 s)</td><td>No</td><td>Yes</td></tr>
</table>
</div>

<span id="page-407"></span>

**Table 44: 16-Bit Status Word, Modbus TCP -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Bit = [0]</strong></th><th><strong>Bit = [1]</strong></th></tr>
<tr><td>8</td><td>Duplicate IP</td><td>No</td><td>Yes</td></tr>
<tr><td>9</td><td>Register 7 error</td><td>No</td><td>Yes</td></tr>
<tr><td>10</td><td>FTP server</td><td>Disabled</td><td>Enabled</td></tr>
<tr><td>11</td><td>HTTP server</td><td>Disabled</td><td>Enabled</td></tr>
<tr><td>12</td><td>SMTP server</td><td>Disabled</td><td>Enabled</td></tr>
<tr><td>13</td><td>Cable diagnosis</td><td>Disabled</td><td>Enabled</td></tr>
<tr><td>14</td><td>Auto crossover</td><td>Disabled</td><td>Enabled</td></tr>
<tr><td>15</td><td>IPMG</td><td>Disabled</td><td>Enabled</td></tr>
</table>
</div>

### 12-41 Slave Message Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the number of Modbus messages received and processed by the follower drive.

### 12-42 Slave Exception Message Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the number of Modbus messages for which the follower has sent an exception response.

## 6.13.6 12-4* Fieldbus Extension

### 12-49 Ethernet Extended Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0hex</td><td><strong>Parameter type:</strong></td><td>Array [20], Array [16] for IMC</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter provides extra information from Ethernet-based communication.

## 6.13.7 12-5* EtherCAT

12-50 Configured Station Alias

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-408"></span>

Changes are first active after a power cycle. If the DIP switches are all set to ON or all to OFF, the display setting has priority over the DIP switch. Otherwise, the DIP switch settings have priority over the parameter. In this case, the parameter reflects the setting of the DIP switches. Changes to the DIP switch setting are active after a power-up.

### 12-51 Configured Station Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the configured station address. The parameter can only be set by the master at power-up.

### 12-59 EtherCAT Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter contains status information on the EtherCAT interface. Each of the 32 bits is linked to a status information of the EtherCAT interface.

- Bits 0–7 contain information from ESC register 0x0130 (AL status).

- Bits 8–15 are reserved for future use.

- Bits 16–27 contain information from the ESC register 0x0110 and 0x0111 (DL status).

- Bits 28–31 are reserved for future use.

**Table 45: Bit Interpretation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Bit = [0]</strong></th><th><strong>Bit = [1]</strong></th></tr>
<tr><td>0</td><td>EtherCAT statemachine state</td><td>–</td><td>Init State</td></tr>
<tr><td>1</td><td>EtherCAT statemachine state</td><td>–</td><td>Pre-OP</td></tr>
<tr><td>2</td><td>EtherCAT statemachine state</td><td>–</td><td>Safe-OP</td></tr>
<tr><td>3</td><td>EtherCAT statemachine state</td><td>–</td><td>Reserved</td></tr>
<tr><td>4</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>5</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>6</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>7</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>8</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>9</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>10</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>11</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>12</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>13</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>14</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>15</td><td>Reserved</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-409"></span>

**Table 45: Bit Interpretation -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th><strong>Bit = [0]</strong></th><th><strong>Bit = [1]</strong></th></tr>
<tr><td>16</td><td>PDI operational</td><td>EEPROM not loaded, PDI not operational</td><td>EEPROM loaded correctly, PDI operational</td></tr>
<tr><td>17</td><td>PDI watchdog status</td><td>Watchdog expired</td><td>Watchdog reloaded</td></tr>
<tr><td>18</td><td>Enhanced link detection</td><td>Deactivated for all ports</td><td>Activated for all ports</td></tr>
<tr><td>19</td><td>–</td><td>–</td><td>Reserved</td></tr>
<tr><td>20</td><td>Physical link on port 0</td><td>No link</td><td>Link detected</td></tr>
<tr><td>21</td><td>Physical link on port 1</td><td>No link</td><td>Link detected</td></tr>
<tr><td>22</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>23</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>24</td><td>Loop port 0</td><td>Open</td><td>Closed</td></tr>
<tr><td>25</td><td>Communication on port 0</td><td>No stable communication</td><td>Communication established</td></tr>
<tr><td>26</td><td>Loop port 1</td><td>Open</td><td>Closed</td></tr>
<tr><td>27</td><td>Communication on port 1</td><td>No stable communication</td><td>Communication established</td></tr>
<tr><td>28</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>29</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>30</td><td>Reserved</td><td>–</td><td>–</td></tr>
<tr><td>31</td><td>Reserved</td><td>–</td><td>–</td></tr>
</table>
</div>

## 6.13.8 12-6* Ethernet POWERLINK

### 12-60 Node ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 239</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the node ID in this parameter or alternatively in the hardware switch. To adjust the node ID in this parameter, set the hardware switch to 0 or to 255 (all switches set to [ON] or to [OFF]). Otherwise, this parameter shows the actual setting of the switch. The settings of this parameter take effect at the next power-up cycle.

### 12-62 SDO Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15000 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2000000000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is the SDO Timeout in ms. The value of this parameter is read during communication initialization into Object 1300h.

### 12-63 Basic Ethernet Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>5000.000 ms</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2000000.000 ms</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
</table>
</div>

![](../_img/p0409-12.png){width=720px}

<span id="page-410"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is the basic Ethernet timeout in ms. This parameter is mapped to Object 1F99h. If the POWERLINK interface does not receive a SoC frame within the specified time, the interface shifts to standard Ethernet mode. This feature is available from version 2.00 of the POWERLINK interface.

### 12-66 Threshold

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>15</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter holds 6 threshold values. If 1 of these thresholds are exceeded, the POWERLINK interface exits operational mode. The parameters are set to optimal settings and should not be changed. The actual value of the counters can be read out via parameter 12-67 Threshold Counters.

### 12-67 Threshold Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter holds 6 counters. The counter reflects the actual value in the POWERLINK interface. Counters increase with a count of 8 at detection of an error and decrease with a count of 1 when no errors are detected. The values are read-only.

### 12-68 Cumulative Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Loss of SoC Cumulative. This parameter reflects the value in object 1C0Bh, sub-index 1.

### 12-69 Ethernet POWERLINK Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows various status and error conditions for the Ethernet POWERLINK connection.

## 6.13.9 12-8* Other Ethernet Services

### 12-80 FTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-411"></span>

Enables/disables the built-in FTP server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

### 12-81 HTTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in HTTP (web) server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the built-in HTTP (web) server.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the built-in HTTP (web) server.</td></tr>
</table>
</div>

### 12-82 SMTP Service

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in SMTP (e-mail) service on the option.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the SMTP (e-mail) service on the option.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the SMTP (e-mail) service on the option.</td></tr>
<tr><td>12-83 SNMP Agent</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to either enable or disable the SNMP agent.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0] Disabled</td><td>Disable the SNMP agent.</td></tr>
<tr><td>[1]* Enabled</td><td>Enable the SNMP agent.</td></tr>
<tr><td>12-84 Address Conflict Detection</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0411-12.png){width=720px}

<span id="page-412"></span>

Use this parameter to detect and resolve IP address conflict.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

### 12-85 ACD Last Conflict

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Comversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[35]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The name of the IP address causing the most recent address conflict.

### 12-86 NTP Host Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[48]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the IPv4/IPv6 address, the FQDN, or the hostname of the NTP server.

### 12-87 SNTP Time Sync

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 min</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 65535 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Synchronize the clock via NTP at a defined interval.

### 12-89 Transparent Socket Channel Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configures the TCP port number for the transient socket channel. This enables FC telegrams to be sent transiently on Ethernet via TCP. 0 indicates that the function is disabled.

## 6.13.10 12-9* Advanced Ethernet Services

### 12-90 Cable Diagnostics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

<span id="page-413"></span>

NOTE: The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

### 12-91 Auto Cross Over

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

### 12-92 IGMP Snooping

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enabling the IGMP snooping function prevents flooding of the Ethernet protocol stack. Multicast packets are only forwarded to ports that are a member of the multicast group.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>The IGMP snooping function is disabled.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>The IGMP snooping function is enabled.</td></tr>
</table>
</div>

### 12-93 Cable Error Length

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

If cable diagnostics is enabled in parameter 12-90 Cable Diagnostic, the built-in switch is possible via time domain reflectometry (TDR). This is a measurement technique which detects common cabling problems such as open circuits, short circuits, and impedance mismatches or breaks in transmission cables. The distance from the option to the error is shown in meters with an accuracy of ±2 m (6.6 ft). The value 0 means no errors detected.

### 12-94 Broadcast Storm Protection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>-1%</td><td><strong>Parameter type:</strong></td><td>Range, -1 - 20%</td></tr>
</table>
</div>

<span id="page-414"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The built-in switch is capable of protecting the switch system from receiving too many broadcast packages, which can use up network resources. The value indicates a percentage of the total bandwidth that is allowed for broadcast messages. Example: OFF means that the filter is disabled - all broadcast messages are passed through. The value 0% means that no broadcast messages are passed through. A value of 10% means that 10% of the total bandwidth is allowed for broadcast messages. If the amount of broadcast messages exceeds the 10% threshold, they are blocked.

### 12-95 Inactivity Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>120</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Applies to parameter 12-94 Broadcast Storm Protection, if the broadcast storm protection also includes multicast telegrams.

### 12-96 Port Config

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Normal</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Normal</td><td></td></tr>
<tr><td>[1]</td><td>Mirror port 1 to 2</td><td></td></tr>
<tr><td>[2]</td><td>Mirror port 2 to 1</td><td></td></tr>
<tr><td>[10]</td><td>Port 1 disabled</td><td></td></tr>
<tr><td>[11]</td><td>Port 2 disabled</td><td></td></tr>
<tr><td>[254]</td><td>Mirror int. port to 1</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X.</td></tr>
<tr><td>[255]</td><td>Mirror int. port to 2</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X.</td></tr>
</table>
</div>

### 12-97 QoS Priority

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Each index sets the DSCP value of different types of QoS prioritized messages.

<span id="page-415"></span>

### 12-98 Interface Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>4000</td><td><strong>Parameter type:</strong></td><td>Readout, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

### 12-99 Media Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 46: Parameter Indices**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Alignment errors</td></tr>
<tr><td>[1]</td><td>FCS errors</td></tr>
<tr><td>[2]</td><td>Single collisions</td></tr>
<tr><td>[3]</td><td>Multiple collisions</td></tr>
<tr><td>[4]</td><td>SQE test errors</td></tr>
<tr><td>[5]</td><td>Deferred transmissions</td></tr>
<tr><td>[6]</td><td>Late collisions</td></tr>
<tr><td>[7]</td><td>Excessive collisions</td></tr>
<tr><td>[8]</td><td>MAC transmit errors</td></tr>
<tr><td>[9]</td><td>Carrier sense errors</td></tr>
</table>
</div>
