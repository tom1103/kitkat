# 5 BACnet Objects

## 5.1 Overview

The following objects are supported in iC7 drives with BACnet:

- <u>5.2 Device Object</u>

- <u>5.3 Network Port Object</u>

- <u>5.4 Analog Input Object</u>

- <u>5.5 Analog Output Object</u>

- <u>5.6 Analog Value Object</u>

- <u>5.7 Binary Input Object</u>

- <u>5.8 Binary Output Object</u>

- <u>5.9 Binary Value Object</u>

- <u>5.10 Event Enrollment Object</u>

- <u>5.11 Notification Class Object</u>

- <u>5.12 Schedule Object</u>

- <u>5.13 Calendar Object</u>

- <u>5.14 Trend Log Object</u>

## 5.2 Device Object

The Device object provides information about the device and its capabilities available to other devices on the networks. Before a BACnet device starts control-related communication with another device, it needs to obtain some of the information presented by the Device object of the other device.

The values in Table 28 are provided for reference only and represent a drive with the HVACR application software. Actual values depend on the drive configuration and application software.

**Table 28: Device Object Properties**

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|1|ObjectIdentifier|R|Object_Device:1|Not applicable|
|2|ObjectName|W|iC7-HVACR_1|1–50 characters<sup>(2)</sup>|
|3|ObjectType|R|Object Device|Not applicable|
|4|Description|W|The HVACR application software<br>equips the drive with control soft-<br>ware focused on fan, pump, and<br>compressor applications.|0–255 characters|
|5|VendorName|R|Danfoss Drives A/S|Not applicable|
|6|VendorIdentifier|R|190|Not applicable|
|7|ModelName|R|iC7-HVACR|Not applicable|
|8|FirmwareRevision|R|5.49.0|Varies based on software version.|
|9|AppSoftwareVersion|R|3.1.0|Varies based on software version.|
|10|ProtocolVersion|R|1|Not applicable|
|11|ProtocolRevision|R|24|Not applicable|

<span id="page-38"></span>

**Table 28: Device Object Properties -** (continued)

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|12|ProtocolServicesSupported|R|SeeBACnet Services<br>.|Not applicable|
|13|ProtocolObjectTypesSupported|R|SeeBACnet Objects<br>.|Not applicable|
|14|ObjectList|R|SeeBACnet Objects<br>.|Not applicable|
|15|MaxApduLengthAccepted|R|1476|Not applicable|
|16|SegmentationSupported|R|Segmented Both|Not applicable|
|17|MaxSegmentsAccepted|R|4|Not applicable|
|18|ApduSegmentTimeout|W|5000 ms|3.000–10.000|
|19|ApduTimeout|W|6000 ms|5000–65535|
|20|NumberOfApduRetries|W|3|1–255|
|21|DeviceAddressBinding|R|Detected device addresses|Not applicable|
|22|DatabaseRevision|R|0|Not applicable|
|23|SystemStatus|R|Operational|Operational or Non-operational|
|24|LocalDate|R|01/01/1990|Not applicable|
|25|LocalTime|R|00:00:00|Not applicable|
|26|DaylightSavingsStatus|W|FALSE|FALSE or TRUE|
|27|UtcOffset|W|0 s|-1440...1440<sup>(3)</sup>|
|28|LastRestartReason|R|Unknown|Not applicable|
|29|TimeOfDeviceRestart|R|01/01/1990<br>00:00:00|Not applicable|
|30|SerialNumber|R|Device serial number.|Not applicable|
|31|Location|W|Null|1–50 characters|
|32|Property List|R|Device Object Property List|Not applicable|

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

_3) Only multiples of 15 are accepted._

## 5.3 Network Port Object

A BACnet network port object (NPO) represents a physical or logical network port on a BACnet device and provides access to its configuration and properties. It is used to manage communication settings for each port, including addressing, data rates, and other parameters specific to the network type.

The properties of NPO objects IP Address, BACnetIpUdpPort, and IpDhcpEnable are writable through the BACnet/IP client and MyDrive® Insight.

In MyDrive® Insight, it is possible to write parameters on the fly and the changes are updated instantly. However, modifying the properties through BACnet requires additional steps to activate the changes.

After a successful write to the NPO properties, the event sets the Changes_Pending property to TRUE. A value written to the property becomes effective when the device receives a Reinitialize Device service request with a reinitialized device state of ACTIVATE_CHANGES or WARMSTART.

l When NPO updates are done using the Activate Changes service.

<span id="page-39"></span>

- The NPO Reliability property only supports the value NO_FAULT_DETECTED.

- When executing a power cycle or the Discard changes service when the Changes_Pending property is TRUE, the changes are discarded.

- The Discard Changes operation is used to cancel configuration changes made in the network port object properties which have not yet been activated. When the operation is performed, all pending changes are discarded, and the device retains the previously active configuration. The Discard Changes operation does not affect configuration parameters that have already been activated. The operation is allowed only when the motor is stopped, and the drive is in the idle state.

**Table 29: Network Port Object Properties**

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|1|StatusFlags|R|IN_ALARM – False<br>FAULT – False<br>OVERRIDDEN – False<br>OUT_OF_SERVICE - False|Not applicable|
|2|Reliability|R|NoFaultDetected|Not applicable|
|3|NetworkType|R|Ipv4|Not applicable|
|4|OutOfService|W|FALSE|FALSE|
|5|ProtocolLevel|R|BACnet Application|Not applicable|
|6|ChangesPending|R|FALSE|FALSE or TRUE|
|7|Description|W|Ethernet Port for BACnet commu-<br>nication|0–255 characters|
|8|NetworkNumber|R|0|Not applicable|
|9|NetworkNumberQuality|R|Unknown|Not applicable|
|10|Command|W|Idle|DiscardChanges|
|11|MacAddress|R|Drive X1/X2 port IP in MAC format|Not applicable|
|12|ApduLength|R|1476|Not applicable|
|13|BACnetIpMode|W|Normal|Normal, BBMD, FD|
|14|BACnetIpUdpPort|W|47808|Two ranges:<br>l<br>47808–47823<br>l<br>49152–65535|
|15|IpAddress|W|00:00:00:00|IPv4 Range|
|16|IpSubnetMask|W|00:00:00:00|IpSubnetMask Range|
|17|IpDefaultGateway|W|00:00:00:00|Not applicable|
|18|IpDnsServer|W|00:00:00:00|Not applicable|
|19|IpDhcpServer|R|00:00:00:00|Not applicable|
|20|IpDhcpEnable|W|FALSE|FALSE or TRUE|
|21|BbmdBroadcastDistributionTable|W|NULL|Not applicable|
|22|BbmdAcceptFdRegistrations|W|FALSE|FALSE or TRUE|
|23|BbmdForeignDeviceTable|R|NULL|Not applicable|
|24|FdBbmdAddress|W|NULL|Not applicable|
|25|FdSubscriptionLifetime|W|0|Not applicable|

<span id="page-40"></span>

**Table 29: Network Port Object Properties -** (continued)

|**Serial**<br>**number**|**Object property**|**Access**<sup>(1)</sup>|**Default value**|**Range**|
|---|---|---|---|---|
|26|IpDhcpLeaseTime|R|0|Not applicable|
|27|IpDhcpLeaseTimeRemaining|R|0|Not applicable|
|28|ObjectIdentifier|R|Network Port,1|Not applicable|
|29|ObjectName|W|Network Port Object|1–50 characters<sup>(2)</sup>|
|30|ObjectType|R|NETWORK_PORT|Not applicable|
|31|PropertyList|R|Network Port Object Property List|Not applicable|

_1)_ • . _R: Read-only_

• . _W: Writable_

_2) Allowed characters: printable and English upper and lowercase letters, punctuation marks, special characters, and mathematical symbols._

## 5.4 Analog Input Object

**Table 30: Analog Input Object Instances**

|**ID**|**Object name**|**Unit**|**Cus-**<br>**tom**<br>**unit**<sup>(1)</sup>|**Present**<br>**value**<br>**access**<sup>(</sup><br>2)|**Para-**<br>**meter**<br>**num-**<br>**ber**|**Index**|**Available from**|
|---|---|---|---|---|---|---|---|
|AI:20|T33 Analog Input Value|V|Y|R|1611|9.3.4|Integrated I/O|
|AI:21|T34 Analog Input Value|V|Y|R|1612|9.3.5|Integrated I/O|
|AI:24|Integrated I/O T34 Temper-<br>ature Input|°C|N|R|1616|9.3.6|Integrated I/O|
|AI:2010<br>08|OC7T0: Temperature Input<br>T4|°C|N|R|4040|[201] 9.3.2|Temperature Measurement I/O|
|AI:2010<br>09|OC7T0: Temperature Input<br>T8|°C|N|R|4041|[201] 9.3.3|Temperature Measurement I/O|
|AI:2010<br>10|OC7T0: Temperature Input<br>T12|°C|N|R|4042|[201] 9.3.4|Temperature Measurement I/O|
|AI:2010<br>27|OC7T0: Temperature Input<br>T16|°C|N|R|4043|[201] 9.3.5|Temperature Measurement I/O|
|AI:2010<br>28|OC7T0: Temperature Input<br>T20|°C|N|R|4044|[201] 9.3.6|Temperature Measurement I/O|
|AI:2010<br>22|OC7C0: T2 Analog Input<br>Value|V|Y|R|1620|[201] 9.3.3|General Purpose I/O|
|AI:2010<br>23|OC7C0: T3 Analog Input<br>Value|V|Y|R|1621|[201] 9.3.4|General Purpose I/O|
|AI:2010<br>25|OC7C0: T2 Temperature<br>Value|°C|N|R|4966|[201] 9.3.6|General Purpose I/O|
|AI:2010<br>26|OC7C0: T3 Temperature<br>Value|°C|N|R|4967|[201] 9.3.7|General Purpose I/O|
|AI:2010<br>09|OC7T2: Temperature Input<br>T8|°C|N|R|4041|[201] 9.3.7|Temperature Analog I/O|

![](_img/p0040-09.png){width=701px}

<span id="page-41"></span>

iC7 Series BACnet/IP > Operating Guide > BACnet Objects

**Table 30: Analog Input Object Instances -** (continued)

|**ID**|**Object name**|**Unit**|**Cus-**<br>**tom**<br>**unit**<sup>(1)</sup>|**Present**<br>**value**<br>**access**<sup>(</sup><br>2)|**Para-**<br>**meter**<br>**num-**<br>**ber**|**Index**|**Available from**|
|---|---|---|---|---|---|---|---|
|AI:2010<br>10|OC7T2: Temperature Input<br>T12|°C|N|R|4042|[201] 9.3.9|Temperature Analog I/O|
|AI:2010<br>29|OC7T2: Temperature Input<br>T10|°C|N|R|8076|[201] 9.3.8|Temperature Analog I/O|
|AI:2010<br>30|OC7T2: T2 Analog Input<br>Value|V|Y|R|1620|201[9.3.1]|Temperature Analog I/O|
|AI:2010<br>31|OC7T2: T4 Analog Input<br>Value|V|Y|R|8055|[201] 9.3.2|Temperature Analog I/O|
|AI:2010<br>32|OC7T2: T6 Analog Input<br>Value|V|Y|R|8056|[201] 9.3.3|Temperature Analog I/O|

_1)_ • . _Y: Yes_

• . _N: No_

_2)_ • . _R: Read-only_

• . _W: Writable_

## 5.5 Analog Output Object

**Table 31: Analog Output Object Instances**

|**ID**|**Object name**|**Unit**|**Custom**<br>**unit**<sup>(1)</sup>|**Present**<br>**value**<br>**access**<sup>(2)</sup>|**Para-**<br>**meter**<br>**number**|**Index**|**Available from**|
|---|---|---|---|---|---|---|---|
|AO:0|Integrated I/O T31 Analog<br>Output|%|N|C|1613|9.3.3|Integrated I/O|
|AO:2010<br>03|OC7C0: T4 Analog Output<br>Value|–|N|C|1622|[201] 9.3.5|General Purpose I/O|
|AO:2010<br>04|OC7T2: T14 Analog Output<br>Value|–|N|C|8067|[201] 9.3.4|Temperature Analog I/O|
|AO:2010|OC7T2: T16 Analog Output|–|N|C|8068|[201] 9.3.5|Temperature Analog I/O|
|05|Value|||||||
|AO:2010<br>06|OC7T2: T18 Analog Output<br>Value|–|N|C|8073|[201] 9.3.6|Temperature Analog I/O|

_1)_ • . _Y: Yes_

• . _N: No_

_2)_ • . _R: Read-only_

• . _W: Writable_

• . _C: Commandable through the BACnet priority array_

## 5.6 Analog Value Object

All analog value objects are available from the iC7 drive integrated control board.

<span id="page-42"></span>

**Table 32: Analog Value Object Instances**

|**ID**|**Object name**|**Unit**|**Custom**<br>**unit**<sup>(1)</sup>|**Present**<br>**value**<br>**access**<sup>(2)</sup>|**Parameter**<br>**number**|**Index**|
|---|---|---|---|---|---|---|
|AV:1|Fieldbus Speed Reference 1|%|N|C|1611|9.3.4|
|AV:3|Actual Motor Speed|%|N|R|1612|9.3.5|
|AV:5|Motor Current|A|N|R|1620|9.3.3|
|AV:6|Motor Shaft Power|kW|N|R|1621|9.3.4|
|AV:7|Fieldbus Process Reference|%|N|C|1616|9.3.6|
|AV:15|Motor Thermal Load (ETR)|%|N|R|2951|4.1.16|
|AV:16|Line-To-Line Voltage (RMS)|V|N|R|9040|1.1.2|
|AV:17|L1-L2 Line Voltage (RMS)|V|N|R|9048|1.1.3|
|AV:18|L2-L3 Line Voltage (RMS)|V|N|R|9049|1.1.4|
|AV:19|L3-L1 Line Voltage (RMS)|V|N|R|9050|1.1.5|
|AV:20|Control Unit On Time|h|N|R|2000|6.5.1|
|AV:21|Power Unit On Time|h|N|R|2001|6.5.2|
|AV:22|Active Running Hours|h|N|R|2009|6.5.9|
|AV:23|Energy Consumption|kWH|N|R|2002|6.5.3|
|AV:24|Motor Voltage|V|N|R|9005|4.1.6|
|AV:25|Output Frequency|Hz|N|R|9015|5.8.1.3|
|AV:26|Relative Motor Torque|%|N|R|1708|4.1.12|
|AV:27|DC-link Voltage|V|N|R|9044|2.1.3|
|AV:28|Heat Sink Temperature|°C|N|R|2950|2.1.15|
|AV:29|Drive Thermal Load|%|N|R|2.1.21|6547|
|AV:30|Multi Zone Reference 1|–|N|W|6383|5.10.8.1|
|AV:32|Feedback 1 Value|–|N|R|6080|5.10.1.6|
|AV:33|Wet Bulb Temperature|°C|N|R|6427|5.10.1.15|
|AV:34|Dew Point|°C|N|R|6431|5.10.1.16|
|AV:35|Multi Zone Reference 2|–|N|W|6384|5.10.8.2|
|AV:37|Feedback 2 Value|–|N|R|6085|5.10.1.7|
|AV:40|Multi Zone Reference 3|–|N|W|6285|5.10.8.3|
|AV:42|Feedback 3 Value|–|N|R|6104|5.10.1.8|
|AV:47|Control Unit Temperature|°C|N|R|2952|6.1.1.3|
|AV:49|Control Place Selection|–|N|W|114|5.5.2.1|
|AV:51|Last Fault Number|–|N|R|1610|6.1.1.1|
|AV:52|Process Controller Start Speed|Hz|N|W|6056|5.10.3.24|
|AV:53|On Reference Tolerance|%|N|W|6050|5.10.2.1|
|AV:54|Proportional Gain|–|N|W|6065|5.10.5.1|
|AV:55|Integral Time|s|N|W|6058|5.10.5.2|

<span id="page-43"></span>

**Table 32: Analog Value Object Instances -** (continued)

|**ID**|**Object name**|**Unit**|**Custom**<br>**unit**<sup>(1)</sup>|**Present**<br>**value**<br>**access**<sup>(2)</sup>|**Parameter**<br>**number**|**Index**|
|---|---|---|---|---|---|---|
|AV:56|Derivative Time|s|N|W|6068|5.10.5.5|
|AV:57|Derivative Gain|–|N|W|6069|5.10.5.6|
|AV:59|Process Controller Output|–|N|R|6075|5.10.1.2|
|AV:61|Fault Status Word 1|–|N|R|6203|5.1.5|
|AV:66|Warning Status Word 1|–|N|R|6205|5.1.8|
|AV:70|Feedback Value|–|N|R|6090|5.10.1.4|
|AV:71|Converted Signal 1|m<sup>3</sup>/h|Y|R|6700|5.35.1.1|
|AV:76|Converted Signal 2|m<sup>3</sup>/h|Y|R|6701|5.35.1.2|
|AV:77|Converted Signal 3|m<sup>3</sup>/h|Y|R|6702|5.35.1.3|
|AV:153|MPC Status|–|N|R|5367|5.31.2.1.1|
|AV:154|Number of Fixed-Speed Pumps Running|–|N|R|5331|5.31.2.1.2|
|AV:155|Fixed-Speed Pump 1 Status|–|N|R|5340|5.31.2.1.3|
|AV:156|Fixed-Speed Pump 2 Status|–|N|R|5341|5.31.2.1.4|
|AV:157|Fixed-Speed Pump 3 Status|–|N|R|5342|5.31.2.1.5|
|AV:158|Fixed-Speed Pump 4 Status|–|N|R|5343|5.31.2.1.6|
|AV:159|Fixed-Speed Pump 5 Status|–|N|R|5344|5.31.2.1.7|
|AV:163|Fixed-Speed Pump 1 Running Hours|–|N|W|5350|5.31.2.1.8|
|AV:164|Fixed-Speed Pump 2 Running Hours|–|N|W|5351|5.31.2.1.9|
|AV:165|Fixed-Speed Pump 3 Running Hours|–|N|W|5352|5.31.2.1.10|
|AV:166|Fixed-Speed Pump 4 Running Hours|–|N|W|5353|5.31.2.1.11|
|AV:167|Fixed-Speed Pump 5 Running Hours|–|N|W|5354|5.31.2.1.12|
|AV:171|Fixed-Speed Pump 1 Number of Starts|–|N|R|5357|5.31.2.1.13|
|AV:172|Fixed-Speed Pump 2 Number of Starts|–|N|R|5358|5.31.2.1.14|
|AV:173|Fixed-Speed Pump 3 Number of Starts|–|N|R|5359|5.31.2.1.15|
|AV:174|Fixed-Speed Pump 4 Number of Starts|–|N|R|5360|5.31.2.1.16|
|AV:175|Fixed-Speed Pump 5 Number of Starts|–|N|R|5361|5.31.2.1.17|

_1)_ • . _Y: Yes_

• . _N: No_

_2)_ • . _R: Read-only_

- . _W: Writable_

• . _C: Commandable through the BACnet priority array_

IMPORTANT: The properties Reliability, Fault High Limit, Fault Low Limit, and Reliability Evaluation Inhibit are available for analog value instances AV1, AV3, AV7, AV15, AV26, AV28, AV30, AV32, AV33, AV34, AV35, AV37, AV40, AV42, AV47, AV49, AV52, AV53, AV54, AV55, AV56, AV57, AV59, and AV70.

- The supported reliability values are NO_FAULT_DETECTED, UNDER_RANGE, and OVER_RANGE.

- The event state property always shows the value as Normal.

<span id="page-44"></span>

## 5.7 Binary Input Object

**Table 33: Binary Input Object Instances**

|**ID**|**Object name**|**Present**<br>**value**<br>**access**<sup>(1)</sup>|**Parameter**<br>**number**|**Index**|**Available from**|
|---|---|---|---|---|---|
|BI:0|Integrated I/O T13 Digital Input|R|1614|9.3.1|Integrated I/O|
|BI:1|Integrated I/O T14 Digital Input|R|1614|9.3.1|Integrated I/O|
|BI:2|Integrated I/O T15 Digital Input|R|1614|9.3.1|Integrated I/O|
|BI:3|Integrated I/O T16 Digital Input|R|1614|9.3.1|Integrated I/O|
|BI:4|Integrated I/O T17 Digital Input|R|1614|9.3.1|Integrated I/O|
|BI:5|Integrated I/O T18 Digital Input|R|1614|9.3.1|Integrated I/O|
|BI:201007|OC7C0: T11 Digital Input|R|1614|[201] 9.3.1|General Purpose I/O|
|BI:201008|OC7C0: T12 Digital Input|R|1614|[201] 9.3.1|General Purpose I/O|
|BI:201009|OC7C0: T13 Digital Input|R|1614|[201] 9.3.1|General Purpose I/O|

_1) R: Read-only_

## 5.8 Binary Output Object

**Table 34: Binary Output Object Instances**

|**ID**|**Object name**|**Present**<br>**value**<br>**access**<sup>(1)</sup>|**Parameter**<br>**number**|**Index**|**Available from**|
|---|---|---|---|---|---|
|BO:0|Integrated I/O T15 Digital Output|C|1615|9.3.2|Integrated I/O|
|BO:1|Integrated I/O T16 Digital Output|C|1615|9.3.2|Integrated I/O|
|BO:4|Integrated I/O Relay T2|C|1615|[201] 9.3.2|Integrated I/O|
|BO:5|Integrated I/O Relay T5|C|1615|9.3.2 [201]|Integrated I/O|
|BO:201002|OC7C0: T7 Digital Output|C|1615|9.3.2 [201]|General Purpose I/O|
|BO:201003|OC7C0: T8 Digital Output|C|1615|9.3.2 [201]|General Purpose I/O|
|BO:201006|OC7R0: Relay Terminal 2|C|4909|9.3.1 [201]|Relay|
|BO:201007|OC7R0: Relay Terminal 5|C|4909|9.3.1 [201]|Relay|
|BO:201008|OC7R0: Relay Terminal 8|C|4909|9.3.1 [201]|Relay|

_1) C: Commandable through BACnet priority array_

## 5.9 Binary Value Object

All Binary Value objects are available from the integrated control board of the drive.

**Table 35: Binary Value Object Instances**

|**ID**|**Object name**|**Present value**<br>|**Parameter**|**Index**|
|---|---|---|---|---|
|||**access**<sup>(1)</sup>|**number**||
|BV:1|Fieldbus Start|C|1335|5.27.1.42|
|BV:3|Fault Acknowledge|C|1307|5.27.1.50|
|BV:5|Drive Ready Status|R|1307|5.27.1.50|

![](_img/p0044-13.png){width=701px}

<span id="page-45"></span>

**Table 35: Binary Value Object Instances -** (continued)

|**ID**|**Object name**|**Present value**<br>**access**<sup>(1)</sup>|**Parameter**<br>**number**|**Index**|
|---|---|---|---|---|
|BV:6|Local/Remote Control|R|1307|5.27.1.50|
|BV:21|Warning Active|R|1307|5.27.1.50|
|BV:22|Active Faults|R|1307|5.27.1.50|
|BV:24|Coast|C|1335|5.27.1.42|
|BV:25|Fieldbus Reverse|W|1335|5.27.1.42|
|BV:31|On Reference|R|1307|5.27.1.50|
|BV:32|Fieldbus Control|R|1307|5.27.1.50|
|BV:33|Running|R|1307|5.27.1.50|
|BV:34|Ramp Select|C|1335|5.27.1.42|
|BV:41|Sleep Mode Status|R|–|–|
|BV:44|Drive Interlocked|R|–|–|
|BV:47|End of Curve Status|R|–|–|
|BV:49|No-Flow Status|R|–|–|
|BV:50|Dry-Run Status|R|–|–|
|BV:51|Fire Mode Activation|C|–|–|
|BV:52|Fire Mode Active|R|5.37.1.1|6810|
|BV:53|Fire Mode Was Active|R|-|-|
|BV:62|STW1 Bit 14|R|1307|5.27.1.50|
|BV:63|STW1 Bit 15|R|1307|5.27.1.50|
|BV:64|STW2 Bit 0|R|1344|5.27.1.90|
|BV:65|STW2 Bit 1|R|1344|5.27.1.90|
|BV:66|STW2 Bit 2|R|1344|5.27.1.90|
|BV:67|STW2 Bit 3|R|1344|5.27.1.90|
|BV:68|STW2 Bit 4|R|1344|5.27.1.90|
|BV:69|STW2 Bit 5|R|1344|5.27.1.90|
|BV:70|STW2 Bit 6|R|1344|5.27.1.90|
|BV:71|STW2 Bit 7|R|1344|5.27.1.90|
|BV:72|STW2 Bit 8|R|1344|5.27.1.90|
|BV:73|STW2 Bit 9|R|1344|5.27.1.90|
|BV:74|STW2 Bit 10|R|1344|5.27.1.90|
|BV:75|STW2 Bit 11|R|1344|5.27.1.90|
|BV:76|STW2 Bit 12|R|1344|5.27.1.90|
|BV:77|STW2 Bit 13|R|1344|5.27.1.90|
|BV:78|STW2 Bit 14|R|1344|5.27.1.90|
|BV:79|STW2 Bit 15|R|1344|5.27.1.90|
|BV:80|Control Word 1 Bit 12|W|1335|5.27.1.42|

<span id="page-46"></span>

**Table 35: Binary Value Object Instances -** (continued)

|**ID**|**Object name**|**Present value**<br>**access**<sup>(1)</sup>|**Parameter**<br>**number**|**Index**|
|---|---|---|---|---|
|BV:81|Control Word 1 Bit 13|W|1335|5.27.1.42|
|BV:82|Control Word 1 Bit 14|W|1335|5.27.1.42|
|BV:83|Control Word 1 Bit 15|W|1335|5.27.1.42|
|BV:84|Control Word 2 Bit 0|W|1347|5.27.1.89|
|BV:85|Control Word 2 Bit 1|W|1347|5.27.1.89|
|BV:86|Control Word 2 Bit 2|W|1347|5.27.1.89|
|BV:87|Control Word 2 Bit 3|W|1347|5.27.1.89|
|BV:88|Control Word 2 Bit 4|W|1347|5.27.1.89|
|BV:89|Control Word 2 Bit 5|W|1347|5.27.1.89|
|BV:90|Control Word 2 Bit 6|W|1347|5.27.1.89|
|BV:91|Control Word 2 Bit 7|W|1347|5.27.1.89|
|BV:92|Control Word 2 Bit 8|W|1347|5.27.1.89|
|BV:93|Control Word 2 Bit 9|W|1347|5.27.1.89|
|BV:94|Control Word 2 Bit 10|W|1347|5.27.1.89|
|BV:95|Control Word 2 Bit 11|W|1347|5.27.1.89|
|BV:96|Control Word 2 Bit 12|W|1347|5.27.1.89|
|BV:97|Control Word 2 Bit 13|W|1347|5.27.1.89|
|BV:98|Control Word 2 Bit 14|W|1347|5.27.1.89|
|BV:99|Control Word 2 Bit 15|W|1347|5.27.1.89|

_1)_ • . _R: Read-only_

• . _W: Writable_

• . _C: Commandable through BACnet priority array_

## 5.10 Event Enrollment Object

**Table 36: Event Enrollment Object Instances**

|**Object ID**|**Object name**|
|---|---|
|EE:0|Event Enrollment Object 0|
|EE:1|Event Enrollment Object 1|
|EE:2|Event Enrollment Object 2|
|EE:3|Event Enrollment Object 3|
|EE:4|Event Enrollment Object 4|
|EE:5|Event Enrollment Object 5|
|EE:6|Event Enrollment Object 6|
|EE:7|Event Enrollment Object 7|
|EE:8|Event Enrollment Object 8|
|EE:9|Event Enrollment Object 9|
|EE:10|Event Enrollment Object 10|

<span id="page-47"></span>

**Table 36: Event Enrollment Object Instances -** (continued)

|**Object ID**|**Object name**|
|---|---|
|EE:11|Event Enrollment Object 11|
|EE:12|Event Enrollment Object 12|
|EE:13|Event Enrollment Object 13|

## 5.11 Notification Class Object

**Table 37: Notification Class Object Instances**

|**Object ID**|**Object name**|
|---|---|
|NC:0|Notification Class Object 0|
|NC:1|Notification Class Object 1|
|NC:2|Notification Class Object 2|
|NC:3|Notification Class Object 3|
|NC:4|Notification Class Object 4|
|NC:5|Notification Class Object 5|
|NC:6|Notification Class Object 6|

## 5.12 Schedule Object

**Table 38: Schedule Object Instances**

|**Object ID**|**Object name**|
|---|---|
|SO:0|Schedule Object 0|
|SO:1|Schedule Object 1|
|SO:2|Schedule Object 2|
|SO:3|Schedule Object 3|
|SO:4|Schedule Object 4|
|SO:5|Schedule Object 5|

## 5.13 Calendar Object

**Table 39: Calendar Object Instances**

|**Object ID**|**Object name**|
|---|---|
|CO:0|Calendar Object 0|
|CO:1|Calendar Object 1|
|CO:2|Calendar Object 2|
|CO:3|Calendar Object 3|
|CO:4|Calendar Object 4|
|CO:5|Calendar Object 5|

<span id="page-48"></span>

## 5.14 Trend Log Object

**Table 40: Trend Log Object Instances**

|**Object ID**|**Object name**|
|---|---|
|TL:0|Trend Log Object 0|
|TL:1|Trend Log Object 1|
|TL:2|Trend Log Object 2|
|TL:3|Trend Log Object 3|
|TL:4|Trend Log Object 4|
|TL:5|Trend Log Object 5|
|TL:6|Trend Log Object 6|

<span id="page-49"></span>
