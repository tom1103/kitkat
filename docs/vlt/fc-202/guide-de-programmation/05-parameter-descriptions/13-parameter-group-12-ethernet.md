# 5.13 Parameter Group 12- Ethernet

## 5.13.1 12-0* IP Settings

### 12-00 IP Address Assignment

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type: Uint8</strong></td><td>Change during operation: True</td><td></td><td></td></tr>
</table>
</div>

![](../_img/p0263-05.png){width=362px}

Select the method for assigning the IP address.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Manual</td><td>Set the IP address in parameter 12-01 IP Address.</td></tr>
<tr><td>[1]</td><td>DHCP</td><td>Assign the IP address via DHCP server.</td></tr>
<tr><td>[2]</td><td>BOOTP</td><td>Assign the IP address via BOOTP server.</td></tr>
<tr><td>[3]</td><td>Disable</td><td></td></tr>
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
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configure the IP default gateway of the option. Read-only if parameter 12-00 IP Address Assignment set to [1] DHCP or [2] BOOTP. In a non-routed network, this address is set to the IP address of the I/O device.

### 12-04 DHCP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

<span id="page-264"></span>

|**Data type:<br>OctStr[4]<br>Change during operation:**||True|
|---|---|---|
||**NOTE:**A power cycle is necessary after setting the IP parameters manually.||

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

### 12-09 Physical Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 17</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[17]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the physical (MAC) address of the option.

## 5.13.2 12-1* Ethernet Link Parameters

### 12-10 Link Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No link</td><td><strong>Parameter type:</strong></td><td>Readout, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the link status of the Ethernet ports. Index [0] is used for port 1, and index [1] is used for port 2. For EtherCAT, index [0] is for the in-port, and index [1] is for the out-port.

<span id="page-265"></span>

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
<tr><td><strong>Default value:</strong></td><td>[1] On</td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Configures auto negotiation of Ethernet link parameters, for each port: ON or OFF. Link Speed and Link Duplex can be configured in parameter 12-13 Link Speed and parameter 12-14 Link Duplex.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0]</td><td>Off</td><td></td><td></td></tr>
<tr><td>[1]*</td><td>On</td><td></td><td></td></tr>
<tr><td><strong>12-13 Link Speed</strong></td><td></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Forces the link speed for each port in 10 Mbps or 100 Mbps. If parameter 12-12 Auto Negotiation is set to [0] On, this parameter is readonly and shows the actual link speed. If no link is present, None is shown.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0]*</td><td>None</td><td></td><td></td></tr>
<tr><td>[1]</td><td>10 Mbps</td><td></td><td></td></tr>
<tr><td>[2]</td><td>100 Mbps</td><td></td><td></td></tr>
<tr><td><strong>12-14 Link Duplex</strong></td><td></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong></td><td>[1] Full duplex</td><td><strong>Parameter type:</strong></td><td>Option, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Forces the duplex for each port to full or half duplex. If parameter 12-12 Auto Negotiation is set to [1] On, this parameter is read-only.

<span id="page-266"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option Name</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>[0] Half duplex</td><td></td><td></td></tr>
<tr><td>[1]* Full duplex</td><td></td><td></td></tr>
<tr><td><strong>12-18 Supervisor MAC</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> OctStr[6]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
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

## 5.13.3 12-2* Process Data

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
<tr><td>[177]</td><td>Compressor start max speed [RPM]</td><td></td></tr>
<tr><td>[178]</td><td>Compressor start max speed [Hz]</td><td></td></tr>
<tr><td>[302]</td><td>Minimum reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum reference</td><td></td></tr>
<tr><td>[311]</td><td>Jog speed [Hz]</td><td></td></tr>
<tr><td>[319]</td><td>Jog speed [RPM]</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 ramp up time</td><td></td></tr>
</table>
</div>

<span id="page-267"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
</table>
</div>

![](../_img/p0267-02.png){width=362px}

### 12-22 Process Data Config Read

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0267-05.png){width=701px}

<span id="page-268"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[177]</td><td>Compressor start max speed [RPM]</td><td></td></tr>
<tr><td>[178]</td><td>Compressor start max speed [Hz]</td><td></td></tr>
<tr><td>[894]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[895]</td><td>Bus feedback 2</td><td></td></tr>
<tr><td>[896]</td><td>Bus feedback 3</td><td></td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td></td></tr>
<tr><td>[1501]</td><td>Running hours</td><td></td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td></td></tr>
<tr><td>[1600]</td><td>Control word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference %</td><td></td></tr>
<tr><td>[1603]</td><td>Status word</td><td></td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td></td></tr>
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
<tr><td>[1626]</td><td>Power filtered [kW]</td><td></td></tr>
</table>
</div>

![](../_img/p0268-02.png){width=702px}

<span id="page-269"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1627]</td><td>Power filtered [hp]</td><td></td></tr>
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
<tr><td>[1652]</td><td>Feedback[unit]</td><td></td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td></td></tr>
<tr><td>[1654]</td><td>Feedback 1 [unit]</td><td></td></tr>
<tr><td>[1655]</td><td>Feedback 2 [unit]</td><td></td></tr>
<tr><td>[1656]</td><td>Feedback 3 [unit]</td><td></td></tr>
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
<tr><td>[1675]</td><td>Analog in X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td></td></tr>
</table>
</div>

![](../_img/p0269-02.png){width=701px}

<span id="page-270"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1678]</td><td>Analog out X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Analog out X45/3 [mA]</td><td></td></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td></td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1692]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1693]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td></td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td></td></tr>
<tr><td>[1696]</td><td>Maintenance word</td><td></td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td></td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1699]</td><td>Ext. status word 3</td><td></td></tr>
<tr><td>[1830]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[1831]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[1832]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[1833]</td><td>Analog out X42/7 [V]</td><td></td></tr>
<tr><td>[1834]</td><td>Analog out X42/9 [V]</td><td></td></tr>
<tr><td>[1835]</td><td>Analog out X42/11 [V]</td><td></td></tr>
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
<tr><td>[1850]</td><td>Sensorless readout [unit]</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
</table>
</div>

![](../_img/p0270-02.png){width=701px}

<span id="page-271"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[4589]</td><td>Cavitation [%]</td><td></td></tr>
<tr><td>[4901]</td><td>Autonomous status</td><td></td></tr>
<tr><td>[4902]</td><td>Autonomous capacitance value</td><td></td></tr>
<tr><td>[4911]</td><td>Baseline status</td><td></td></tr>
</table>
</div>

![](../_img/p0271-02.png){width=362px}

### 12-27 Primary Master

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter contains the valid IP addresses for the masters allowed to control this follower. If both indexes are set to 0.0.0.0, all masters have access.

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
<tr><td>[1]</td><td>Store edit setup</td><td></td></tr>
<tr><td>[2]</td><td>Store all setups</td><td></td></tr>
</table>
</div>

![](../_img/p0271-10.png){width=362px}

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

## 5.13.4 12-3* EtherNet/IP

### 12-30 Warning Parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
</table>
</div>

<span id="page-272"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the EtherNet/IP-specific 16-bit status word.

**Table 38: 16-Bit Status Word, EtherNet/IP**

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

#### Shows the reference source in instance 21/71.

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

<span id="page-273"></span>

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

## 5.13.5 12-4* Modbus TCP

### 12-40 Status Parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
</table>
</div>

<span id="page-274"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is read-only. It shows the Modbus TCP-specific 16-bit status word.

**Table 39: 16-Bit Status Word, Modbus TCP**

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

## 5.13.6 12-4* Fieldbus Extension

### 12-49 Ethernet Extended Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0hex</td><td><strong>Parameter type:</strong></td><td>Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0274-14.png){width=701px}

<span id="page-275"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter provides extra information from Ethernet-based communication.

## 5.13.7 12-7* BACnet

### 12-70 BACnet Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0hex</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the status of the BACnet IP option.

### 12-71 BACnet Datalink

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] BACnet/IP</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select which interface BACnet/IP should use. If [0] All datalinks is selected, the BACnet/IP automatically detects which BACnet layer to use.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>All datalinks</td><td></td></tr>
<tr><td>[1]*</td><td>BACnet/IP</td><td></td></tr>
<tr><td>[2]</td><td>BACnet Ethernet</td><td></td></tr>
</table>
</div>

![](../_img/p0275-11.png){width=362px}

### 12-72 BACnet UDP Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>47808</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Set the port number used for the UDP connection. The recommended port number is within the ranges 47808–47823 and 49152–65535.

### 12-75 BBMD IP Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 2147483647</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the IP address if the remote BBMD management device. If set to 0.0.0.0, the Foreign Device function is disabled.

### 12-76 BBMD Port

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>47808</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the port number of the BBMD management device that handles the broadcast messages.

<span id="page-276"></span>

### 12-77 BBMD Reg. Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 65535 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Sets the registration interval at which the drive re-registers itself in the remote BBMD. The interval is set in seconds.

### 12-78 Device ID Conflict Detection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 min</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 525600 min</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>70</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the time in minutes that should pass between a device ID conflict and the logging of the conflict. If the parameter is set to 0, logging is disabled.

### 12-79 Message Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [6]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Total number of received and sent messages</td></tr>
<tr><td>[1]</td><td>Total number of received bus messages</td></tr>
<tr><td>[2]</td><td>Total number of sent messages</td></tr>
<tr><td>[3]</td><td>Total number of error messages</td></tr>
<tr><td>[4]</td><td>Total number of retired (timed out) messages</td></tr>
<tr><td>[5]</td><td>Total number of control word timeout error messages on an object.</td></tr>
</table>
</div>

## 5.13.8 12-8* Other Ethernet Services

### 12-80 FTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0276-12.png){width=362px}

Enables/disables the built-in FTP server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td>Disable the built-in FTP server.</td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable the built-in FTP server.</td></tr>
<tr><td>[2]</td><td>Enabled with TLS</td><td></td></tr>
</table>
</div>

### 12-81 HTTP Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
</table>
</div>

![](../_img/p0276-16.png){width=701px}

<span id="page-277"></span>

|**Setup:**|2 setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|
|Enables/disables th<br>**Option**|e built-in HTTP (web) server.<br>**Name**|**Description**||
|[0]*|Disabled|Disable the built-in HTTP (web|) server.|
|[1]|Enabled|Enable the built-in HTTP (web)|server.|
|**12-82 SMTP Service**||||
|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**<br>Enables/disables th<br>|Uint8<br>e built-in SMTP (e-mail) service on the option.<br>|**Change during operation:**<br>|True|
|**Option**|**Name**|**Description**||
|[0]*|Disabled|Disable the SMTP (e-mail) service on the option.||
|[1]|Enabled|Enable the SMTP (e-mail) service on the option.||
|**12-83 SNMP Agent**||||
|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|Use this parameter<br>**Option**|to either enable or disable the SNMP agent.<br>**Name**|**Description**||
|[0]|Disabled|Disable the SNMP agent.||
|[1]*|Enabled|Enable the SNMP agent.||
|**12-84 Address Conflict Detection**||||
|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**<br>Use this parameter|Uint8<br>to detect and resolve IP address conflict.|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Disabled|||
|[1]*|Enabled|||
|**12-85 ACD Last Conflict**||||
|**Default value:**|0|**Parameter type:**|Range, 0 - 2147483647|
|**Setup:**|2 setups|**Comversion index:**|0|

<span id="page-278"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>OctStr[35]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The name of the IP address causing the most recent address conflict.

### 12-86 NTP Host Server

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 48</td></tr>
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
<tr><td><strong>Default value:</strong></td><td>4000</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for configuring the TCP port number for the transparent socket channel. Configuring the TCP port number enables transparent sending of FC telegrams on Ethernet via TCP. If the parameter is set to 0 (default value), the function is disabled.

## 5.13.9 12-9* Advanced Ethernet Services

### 12-90 Cable Diagnostics

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables/disables advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

**NOTE:** The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td></td></tr>
</table>
</div>

### 12-91 MDI-X

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0278-18.png){width=701px}

<span id="page-279"></span>

**NOTE:** Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disables the automatic cross-over function.</td></tr>
<tr><td>[1]*</td><td>Enabled</td><td>Enables the automatic cross-over function.</td></tr>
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

### 12-96 Port Config

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disable</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disable</td><td></td></tr>
<tr><td>[1]</td><td>Mirror port 1 to 2</td><td></td></tr>
<tr><td>[2]</td><td>Mirror port 2 to 1</td><td></td></tr>
<tr><td>[10]</td><td>Port 1 disabled</td><td></td></tr>
<tr><td>[11]</td><td>Port 2 disabled</td><td></td></tr>
</table>
</div>

![](../_img/p0279-14.png){width=701px}

<span id="page-280"></span>

### 12-97 QoS Priority

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [7]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Each index sets the DSCP value of different types of QoS prioritized messages.

### 12-98 Interface Counters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [11]</td></tr>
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
