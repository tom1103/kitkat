# 6.11 12-9* Advanced Ethernet Services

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
</table>
</div>

<span id="page-94"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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
</table>
</div>

<span id="page-95"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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

**Table 28: Parameter Index**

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

**Table 29: Parameter Indices**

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
</table>
</div>

<span id="page-96"></span>

**Table 29: Parameter Indices -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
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

**Table 30: Parameter Indices**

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
