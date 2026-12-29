# 5.2 Parameter Group 12- Ethernet

## 5.2.1 12-0* IP Settings

### 12-00 IP Address Assignment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type: Uint8</strong></td><td>Change during operation: True</td><td></td><td></td></tr>
</table>
</div>

Select the method for assigning the IP address.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Manual</td><td>Set the IP address in parameter 12-01 IP Address.</td></tr>
<tr><td>[1]</td><td>DHCP</td><td>Assign the IP address via DHCP server.</td></tr>
<tr><td>[2]</td><td>BOOTP</td><td>Assign the IP address via BOOTP server.</td></tr>
<tr><td>[3]</td><td>Disable</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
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

<span id="page-83"></span>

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

<span id="page-84"></span>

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

## 5.2.2 12-1* Ethernet Link Parameters

The following applies for the whole parameter group:

- Index [0] is used for port 1, and index [1] is used for port 2.

- For EtherCat, index [0] is for the in-port, and index [1] is for the out-port.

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
<tr><td><strong>Default value:</strong></td><td>[1] On<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) VLT® AutomationDrive FC 301/FC 302 has no default value._

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

<span id="page-85"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Off</td><td></td></tr>
<tr><td>[1]*</td><td>On</td><td></td></tr>
</table>
</div>

### 12-13 Link Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) VLT® AutomationDrive F 301/FC 302 has not default value._

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, [0] None is shown.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[1]</td><td>10 Mbps</td><td></td></tr>
<tr><td>[2]</td><td>100 Mbps</td><td></td></tr>
</table>
</div>

### 12-14 Link Duplex

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Full duplex<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) VLT® AutomationDrive FC 301/FC 302 does not have a default value._

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Half duplex</td><td></td></tr>
<tr><td>[1]*</td><td>Full duplex</td><td></td></tr>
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

<span id="page-86"></span>

## 5.2.3 12-2* Process Data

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

### 12-21 Process Data Config Write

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
<tr><td>[177]</td><td>Compressor start max speed [RPM]</td><td>NOTE: This option is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.</td></tr>
<tr><td>[178]</td><td>Compressor start max speed [Hz]</td><td>NOTE: This option is only available in VLT® HVAC Drive FC 102 and VLT® AQUA Drive FC 202.</td></tr>
<tr><td>[302]</td><td>Minimum reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum reference</td><td></td></tr>
<tr><td>[311]</td><td>Jog speed [Hz]</td><td></td></tr>
<tr><td>[319]</td><td>Jog speed [RPM]</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 ramp up time</td><td></td></tr>
<tr><td>[342]</td><td>Ramp 1 ramp down time</td><td></td></tr>
<tr><td>[351]</td><td>Ramp 2 ramp up time</td><td></td></tr>
<tr><td>[352]</td><td>Ramp 2 ramp down time</td><td></td></tr>
<tr><td>[380]</td><td>Jog/homing ramp time jog ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Quick stop ramp time</td><td></td></tr>
<tr><td>[411]</td><td>Motor speed low limit [RPM]</td><td></td></tr>
<tr><td>[412]</td><td>Motor speed low limit [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Motor speed high limit [RPM]</td><td></td></tr>
<tr><td>[414]</td><td>Motor speed high limit [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Torque limit motor mode</td><td></td></tr>
<tr><td>[417]</td><td>Torque limit generator mode</td><td></td></tr>
<tr><td>[553]</td><td>Term. 29 high ref./feedb. value</td><td></td></tr>
</table>
</div>

<span id="page-87"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[702]</td><td>Speed PID proportional gain</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[703]</td><td>Speed PID integral time</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[704]</td><td>Speed PID feed forward factor</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[748]</td><td>PCD feed forward</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[890]</td><td>Bus jog 1speed</td><td></td></tr>
<tr><td>[891]</td><td>Bus jog 2 speed</td><td></td></tr>
<tr><td>[894]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[895]</td><td>Bus feedback 2</td><td></td></tr>
<tr><td>[896]</td><td>Bus feedback 3</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td></td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td></td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td></td></tr>
<tr><td>[1728]</td><td>SSI status bits</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>

### 12-22 Process Data Config Read

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-88"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[177]</td><td>Compressor start max speed [RPM]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[178]</td><td>Compressor start max speed [Hz]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[894]</td><td>Bus feedback 1</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[895]</td><td>Bus feedback 2</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[896]</td><td>Bus feedback 3</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1472]</td><td>Legacy alarm word</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1473]</td><td>Legacy warning word</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1474]</td><td>Leg. ext. status word</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td></td></tr>
<tr><td>[1501]</td><td>Running hours</td><td></td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td></td></tr>
<tr><td>[1583]</td><td>Motor Ud</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1584]</td><td>Motor Uq</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1585]</td><td>Motor Id</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1586]</td><td>Motor Iq</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1600]</td><td>Control word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference %</td><td></td></tr>
<tr><td>[1603]</td><td>Status word</td><td></td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td></td></tr>
</table>
</div>

![](../_img/p0088-02.png){width=701px}

<span id="page-89"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1606]</td><td>Actual position</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1608]</td><td>Position error</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1609]</td><td>Custom readout</td><td></td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td></td></tr>
<tr><td>[1612]</td><td>Motor voltage</td><td></td></tr>
<tr><td>[1613]</td><td>Frequency</td><td></td></tr>
<tr><td>[1614]</td><td>Motor current</td><td></td></tr>
<tr><td>[1615]</td><td>Frequency [%]</td><td></td></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Speed [RPM]</td><td></td></tr>
<tr><td>[1618]</td><td>Motor thermal</td><td></td></tr>
<tr><td>[1619]</td><td>Thermistor sensor temperature</td><td></td></tr>
<tr><td>[1620]</td><td>Motor angle</td><td></td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td></td></tr>
<tr><td>[1623]</td><td>Motor shaft power [kW]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td></td></tr>
<tr><td>[1625]</td><td>Torque [Nm]</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1626]</td><td>Power filtered [kW]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1627]</td><td>Power filtered [hp]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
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
</table>
</div>

![](../_img/p0089-02.png){width=720px}

<span id="page-90"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>External reference</td><td></td></tr>
<tr><td>[1651]</td><td>Pulse reference</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1652]</td><td>Feedback[unit]</td><td></td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td></td></tr>
<tr><td>[1654]</td><td>Feedback 1 [unit]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1655]</td><td>Feedback 2 [unit]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1656]</td><td>Feedback 3 [unit]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1660]</td><td>Digital input</td><td></td></tr>
<tr><td>[1661]</td><td>Terminal 53 switch setting</td><td></td></tr>
<tr><td>[1662]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[1663]</td><td>Terminal 54 switch setting</td><td></td></tr>
<tr><td>[1664]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[1665]</td><td>Analog output 42 [mA]</td><td></td></tr>
<tr><td>[1666]</td><td>Digital output [bin]</td><td></td></tr>
<tr><td>[1667]</td><td>Freq. input #29 [Hz]</td><td></td></tr>
<tr><td>[1668]</td><td>Freq. input #33 [Hz]</td><td></td></tr>
<tr><td>[1669]</td><td>Pulse output #27 [Hz]</td><td></td></tr>
<tr><td>[1670]</td><td>Pulse output #29 [Hz]</td><td></td></tr>
<tr><td>[1671]</td><td>Relay output [bin]</td><td></td></tr>
<tr><td>[1672]</td><td>Counter A</td><td></td></tr>
<tr><td>[1673]</td><td>Counter B</td><td></td></tr>
<tr><td>[1674]</td><td>Prec. stop counter</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1675]</td><td>Analog in X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td></td></tr>
<tr><td>[1678]</td><td>Analog out X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Analog out X45/3 [mA]</td><td></td></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td></td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td>NOTE: This option is only available in FC 102.</td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
</table>
</div>

![](../_img/p0090-02.png){width=701px}

<span id="page-91"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td>NOTE: This option is only available in FC 202 and FC 302.</td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1692]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1693]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td></td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td></td></tr>
<tr><td>[1696]</td><td>Maintenance word</td><td></td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td></td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1699]</td><td>Ext. status word 3</td><td>NOTE: This option is only available in FC 202 and FC 302.</td></tr>
<tr><td>[1728]</td><td>SSI status bits</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1766]</td><td>SSI status</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1767]</td><td>Raw inc. quad counter</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1768]</td><td>Raw abs. pos. low</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1769]</td><td>Raw abs. pos. high</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1804]</td><td>Mech brake count</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1827]</td><td>Safe opt. est. speed</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1828]</td><td>Safe opt. meas. speed</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1829]</td><td>Safe opt. speed error</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1830]</td><td>Analog input X42/1</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1831]</td><td>Analog input X42/3</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1832]</td><td>Analog input X42/5</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1833]</td><td>Analog out X42/7 [V]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
</table>
</div>

![](../_img/p0091-02.png){width=720px}

<span id="page-92"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1834]</td><td>Analog out X42/9 [V]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1835]</td><td>Analog out X42/11 [V]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1836]</td><td>Analog input X48/2[mA]</td><td></td></tr>
<tr><td>[1837]</td><td>Temp. input X48/4</td><td></td></tr>
<tr><td>[1838]</td><td>Temp. input X48/7</td><td></td></tr>
<tr><td>[1839]</td><td>Temp. input X48/10</td><td></td></tr>
<tr><td>[1840]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Analog out X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 Digital output [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>Last warning</td><td></td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td></td></tr>
<tr><td>[1850]</td><td>Sensorless readout [unit]</td><td>NOTE: This option is only available in FC 102 and FC 202.</td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1861]</td><td>Temp. input X48 max</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1864]</td><td>Power based speed limit</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[1899]</td><td>Speed PID torque FF [Nm]</td><td>NOTE: This option is only available in FC 302.</td></tr>
</table>
</div>

### 12-27 Primary Master

NOTE: In VLT® AutomationDrive FC 301/FC 302, this parameter is called Master Address.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True<sup>(1)(1)</sup></td></tr>
</table>
</div>

_1) In VLT® Aqua Drive FC 202 and VLT® AutomationDrive FC 301/FC 302, change during operation=false._

<span id="page-93"></span>

Holds the valid ip addresses for masters that are allowed to control this slave. If both indexes are set to 0.0.0.0 all masters have access.

### 12-28 Store Data Values

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter activates a function that stores all parameter values in the non-volatile memory (EEPROM) thus retaining parameter values at power-down. The parameter returns to [0] Off.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Store all setups<sup>(1)(1)</sup></td><td></td></tr>
<tr><td>[2]</td><td>Store all setups</td><td></td></tr>
</table>
</div>

_1) In VLT® AQUA Drive FC 202, this option is called Store edit setup._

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

## 5.2.4 12-3* EtherNet/IP

### 12-30 Warning Parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the EtherNet/IP-specific 16-bit status word.

**Table 12: 16-Bit Status Word, EtherNet/IP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Owned</td></tr>
<tr><td>1</td><td>Not used</td></tr>
<tr><td>2</td><td>Configured</td></tr>
<tr><td>3</td><td>Not used</td></tr>
<tr><td>4</td><td>Not used</td></tr>
<tr><td>5</td><td>Not used</td></tr>
</table>
</div>

<span id="page-94"></span>

**Table 12: 16-Bit Status Word, EtherNet/IP -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>6</td><td>Not used</td></tr>
<tr><td>7</td><td>Not used</td></tr>
<tr><td>8</td><td>Minor recoverable fault</td></tr>
<tr><td>9</td><td>Minor unrecoverable fault</td></tr>
<tr><td>10</td><td>Major recoverable fault</td></tr>
<tr><td>11</td><td>Major unrecoverable fault</td></tr>
<tr><td>12</td><td>Not used</td></tr>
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
<tr><td>[0]*</td><td>Off</td><td>Reference from the network is not active.</td></tr>
<tr><td>[1]</td><td>On</td><td>Reference from the network is active.</td></tr>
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
<tr><td>[0]*</td><td>Off</td><td>Control via the network is not active.</td></tr>
<tr><td>[1]</td><td>On</td><td>Control via the network is active.</td></tr>
<tr><td>12-33 CIP Revision</td><td></td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the CIP version of the option software.

<span id="page-95"></span>

### 12-34 CIP Product Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the CIP product code.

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

## 5.2.5 12-8* Other Ethernet Services

### 12-80 FTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables the built-in FTP server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in FTP server.|
|[1]|Enabled|Enable the built-in FTP server.|
|[2]|Enabled with TLS||

NOTE: This option is only available in FC 102 and FC 202.

### 12-81 HTTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0095-18.png){width=720px}

<span id="page-96"></span>

Enables/disables the built-in HTTP (web) server.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled|Disable the built-in HTTP (web) server.|
|[1]|Enabled|Enable the built-in HTTP (web) server.|
|12-82 SMTP Service|||
|**Default value:**|[0] Disabled|**Parameter type:**<br>Option|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|Enables/disables the b<br>**Option**|uilt-in SMTP (e-mail) service on the option.<br>**Name**|**Description**|
|[0]*|Disabled|Disable the SMTP (e-mail) service on the option.|
|[1]|Enabled|Enable the SMTP (e-mail) service on the option.|

### 12-83 SNMP Agent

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

![](../_img/p0096-12.png){width=701px}

<span id="page-97"></span>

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

## 5.2.6 12-9* Advanced Ethernet Services

### 12-90 Cable Diagnostics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables the advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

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
</table>
</div>

![](../_img/p0097-19.png){width=720px}

<span id="page-98"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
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
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The built-in switch is capable of protecting the switch system from receiving too many broadcast packages, which can use up network resources. The value indicates a percentage of the total bandwidth that is allowed for broadcast messages. Example: OFF means that the filter is disabled - all broadcast messages are passed through. The value 0% means that no broadcast messages are passed through. A value of 10% means that 10% of the total bandwidth is allowed for broadcast messages. If the amount of broadcast messages exceeds the 10% threshold, they are blocked.

### 12-95 Inactivity Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>120</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600</td></tr>
</table>
</div>

<span id="page-99"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Applies to parameter 12-94 Broadcast Storm Protection, if the broadcast storm protection also includes multicast telegrams.

### 12-96 Port Config

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) In VLT® HVAC Drive FC 102, the default value is [0] Normal._

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Normal/Disable</td><td></td></tr>
<tr><td>[1]</td><td>Mirror port 1 to 2</td><td></td></tr>
<tr><td>[2]</td><td>Mirror port 2 to 1</td><td></td></tr>
<tr><td>[10]</td><td>Port 1 disabled</td><td></td></tr>
<tr><td>[11]</td><td>Port 2 disabled</td><td></td></tr>
<tr><td>[254]</td><td>Mirror int. port to 1</td><td>NOTE: This option is only available in FC 202.</td></tr>
<tr><td>[255]</td><td>Mirror int. port to 2</td><td>NOTE: This option is only available in FC 202.</td></tr>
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

**Table 13: Parameter Index**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Value</strong></th></tr>
<tr><td>[0]</td><td>59</td></tr>
<tr><td>[1]</td><td>47</td></tr>
<tr><td>[2]</td><td>55</td></tr>
<tr><td>[3]</td><td>47</td></tr>
<tr><td>[4]</td><td>43</td></tr>
<tr><td>[5]</td><td>31</td></tr>
<tr><td>[6]</td><td>27</td></tr>
</table>
</div>

<span id="page-100"></span>

### 12-98 Interface Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>4000<sup>(1)(1)</sup></td><td><strong>Parameter type:</strong></td><td>Readout, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

_1) For VLT® HVAC Drive FC 102, the default value is 0._

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 14: Parameter Indices**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Octet received on the interface.</td></tr>
<tr><td>[1]</td><td>Unicast packets received on the interface.</td></tr>
<tr><td>[2]</td><td>Non-unicast packets received on the interface</td></tr>
<tr><td>[3]</td><td>Inbound packets received on the interface, but discarded.</td></tr>
<tr><td>[4]</td><td>Inbound packets that contain errors.</td></tr>
<tr><td>[5]</td><td>Incound packets with unknown protocol.</td></tr>
<tr><td>[6]</td><td>Octet sent on the interface.</td></tr>
<tr><td>[7]</td><td>Unicast packets sent on the interface.</td></tr>
<tr><td>[8]</td><td>Non-unicast packets sent on the interface.</td></tr>
<tr><td>[9]</td><td>Outbound packets discarded.</td></tr>
<tr><td>[10]</td><td>Outbound packets that contain errors.</td></tr>
</table>
</div>

### 12-99 Media Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 15: Parameter Indices**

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
</table>
</div>

<span id="page-101"></span>

**Table 15: Parameter Indices -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[8]</td><td>MAC transmit errors</td></tr>
<tr><td>[9]</td><td>Carrier sense errors</td></tr>
</table>
</div>

<span id="page-102"></span>
