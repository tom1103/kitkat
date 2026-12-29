# 6.8 12-1* Ethernet Link Parameters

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

<span id="page-89"></span>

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

![](../_img/p0089-18.png){width=720px}

<span id="page-90"></span>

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
