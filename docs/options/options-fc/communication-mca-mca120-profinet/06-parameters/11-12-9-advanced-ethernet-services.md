# 6.11 12-9* Advanced Ethernet Services

### 12-90 Cable Diagnostics

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables/disables the advanced cable diagnosis function. If enabled, the distance to cable errors can be read out in parameter 12-93 Cable Error Length. The parameter resumes to the default setting [0] Disable after the diagnostics have finished.

NOTE: The cable diagnostics function is only issued on ports where there is no link (see parameter 12-10 Link Status).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled||

### 12-91 Auto Cross Over

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: Disabling of the auto-crossover function requires crossed Ethernet cables for daisy-chaining the options.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

### 12-92 IGMP Snooping

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enabling the IGMP snooping function prevents flooding of the Ethernet protocol stack. Multicast packets are only forwarded to ports that are a member of the multicast group.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|The IGMP snooping function is disabled.|
|[1]*|Enabled|The IGMP snooping function is enabled.|

### 12-93 Cable Error Length

|**Default value:**<br>0|**Parameter type:**<br>Array [2]|
|---|---|

<span id="page-94"></span>

|**Setup:**|1 setup|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

If cable diagnostics is enabled in parameter 12-90 Cable Diagnostic, the built-in switch is possible via time domain reflectometry (TDR). This is a measurement technique which detects common cabling problems such as open circuits, short circuits, and impedance mismatches or breaks in transmission cables. The distance from the option to the error is shown in meters with an accuracy of ±2 m (6.6 ft). The value 0 means no errors detected.

### 12-94 Broadcast Storm Protection

|**Default value:**|-1%|**Parameter type:**|Range, -1 - 20%|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|True|

The built-in switch is capable of protecting the switch system from receiving too many broadcast packages, which can use up network resources. The value indicates a percentage of the total bandwidth that is allowed for broadcast messages. Example: OFF means that the filter is disabled - all broadcast messages are passed through. The value 0% means that no broadcast messages are passed through. A value of 10% means that 10% of the total bandwidth is allowed for broadcast messages. If the amount of broadcast messages exceeds the 10% threshold, they are blocked.

### 12-95 Inactivity Timeout

|**Default value:**|120|**Parameter type:**|Range, 0 - 3600|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Applies to parameter 12-94 Broadcast Storm Protection, if the broadcast storm protection also includes multicast telegrams.

### 12-96 Port Config

|**Default value:**|–<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) In VLT® HVAC Drive FC 102, the default value is [0] Normal._

Enable or disable the port-mirroring function. The function is used for troubleshooting with a network analyzer tool.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Normal/Disable||
|[1]|Mirror port 1 to 2||
|[2]|Mirror port 2 to 1||
|[10]|Port 1 disabled||
|[11]|Port 2 disabled||

<span id="page-95"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[254]|Mirror int. port to 1|NOTE:This option is only available in FC 202.|
|[255]|Mirror int. port to 2|NOTE:This option is only available in FC 202.|

### 12-97 QoS Priority

|**Default value:**|Size related|**Parameter type:**|Array [7]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Int8|**Change during operation:**|True|

Each index sets the DSCP value of different types of QoS prioritized messages.

**Table 28: Parameter Index**

|**Index**|**Value**|
|---|---|
|[0]|59|
|[1]|47|
|[2]|55|
|[3]|47|
|[4]|43|
|[5]|31|
|[6]|27|

### 12-98 Interface Counters

|**Default value:**|4000<sup>(1)(1)</sup>|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

_1) For VLT® HVAC Drive FC 102, the default value is 0._

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 29: Parameter Indices**

|**Index**|**Description**|
|---|---|
|[0]|Octet received on the interface.|
|[1]|Unicast packets received on the interface.|
|[2]|Non-unicast packets received on the interface|
|[3]|Inbound packets received on the interface, but discarded.|
|[4]|Inbound packets that contain errors.|
|[5]|Incound packets with unknown protocol.|
|[6]|Octet sent on the interface.|

<span id="page-96"></span>

**Table 29: Parameter Indices -** (continued)

|**Index**|**Description**|
|---|---|
|[7]|Unicast packets sent on the interface.|
|[8]|Non-unicast packets sent on the interface.|
|[9]|Outbound packets discarded.|
|[10]|Outbound packets that contain errors.|

### 12-99 Media Counters

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter is read-only. Advanced interface counters from a built-in switch can be used for low-level troubleshooting. The parameter shows a sum of port 1 + port 2.

**Table 30: Parameter Indices**

|**Index**|**Description**|
|---|---|
|[0]|Alignment errors|
|[1]|FCS errors|
|[2]|Single collisions|
|[3]|Multiple collisions|
|[4]|SQE test errors|
|[5]|Deferred transmissions|
|[6]|Late collisions|
|[7]|Excessive collisions|
|[8]|MAC transmit errors|
|[9]|Carrier sense errors|
