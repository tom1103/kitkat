# 6 EtherNet/IP Features

## 6.1 Supported CIP Objects

### 6.1.1 Overview

As in all implementations of CIP, EtherNet/IP shares the common object model. Objects are a common method to describe the specific application implemented in a device.

Data is structured in classes, instances, and attributes:

- A class is a group of objects with the same structure. These groups of objects within a class are called instances.

- Every instance provides the same data elements called attributes.

- Each class provides services to access data or to change the state of an object.

### 6.1.2 Class ID 0x01 Identity Object

**Table 32: Instance Attributes for Class ID 0x01 Identity Object**

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Vendor ID|UINT (97)|Danfoss Drives|
|2|Get|Device type|UINT (2)|Variable frequency drive|
|3|Get|Product code|UINT|CIP product code|
|4|Get|Revision|STRUCT|CIP revision|
|5|Get|Status|WORD|EtherNet/IP status word|
|6|Get|Serial number|UDINT|Serial number|
|7|Get|Product name|STRING|Name of iC7 application|
|8|Get|State|UINT|0 = N/A<br>1 = Device self-testing<br>2 = Standby<br>3 = Operational<br>4 = Major recoverable fault<br>5 = Major unrecoverable fault<br>6–254 = Reserved<br>255 = Default forget_attribute_all|

### 6.1.3 Supported Services in Class ID 0x01

**Table 33: Supported Services in Class ID 0x01**

|**Service**|**Value**|
|---|---|
|Reset Service Parameter|0 = Emulated Power Cycle|
||1 = Factory Reset|
|Flash LED Service Parameter|Duration in seconds.|
||Flashing red/green/off|

<span id="page-42"></span>

### 6.1.4 Class ID 0x04 Assembly Objects

**Table 34: Instance Attributes for Class ID 0x04 Assembly Objects**

|**Instance**|**Access**|**Name**|**Size**|**Description**|
|---|---|---|---|---|
|100|Set|[CTW], [REF]|4 bytes|Consuming assembly 100|
|130|Set|[STW], [MAV]|80 bytes|Consuming assembly 130|
|150|Get|Free configurable|4 bytes|Producing assembly 150|
|180|Get|Free configurable|80 bytes|Producing assembly 180|
|768|Set|Configuration|4 bytes|Configuration assembly 768 (for instance<br>100, 150)|
|769|Set|Configuration|80 bytes|Configuration assembly 769 (for instance<br>130, 180)|

### 6.1.5 Class ID 0x06 Connection Manager

**Table 35: Instance Attributes for Class ID 0x06 Connection Manager**

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Open requests|UINT|Number of forward open requests received.|
|2|Get|Open format rejects|UINT|Number of forward open requests rejected due<br>to bad format.|
|3|Get|Open resource rejects|UINT|Number of forward open requests rejected due<br>to lack of resources.|
|4|Get|Open other rejects|UINT|Number of forward open requests rejected due<br>to other reasons.|
|5|Get|Close requests|UINT|Number of forward close requests received.|
|6|Get|Close format requests|UINT|Number of forward close requests rejected due<br>to bad format.|
|7|Get|Close other requests|UINT|Number of forward close requests rejected due<br>to other reasons.|
|8|Get|Connection timeouts|UINT|Number of connection timeouts.|

<span id="page-43"></span>

### 6.1.6 Class ID 0x47 DLR (Device Level Ring)

**Table 36: Instance Attributes for Class ID 0x47 DLR (Device Level Ring)**

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Network topology|USINT|Current network topology mode:<br>0 = Linear<br>1 = Ring|
|2|Get|Network status|USINT|Status of network:<br>0 = Normal<br>1 = Ring fault<br>2 = Unexpected loop detected<br>3 = Partial network fault<br>4 = Rapid fault/restore cycle|
|10|Get|Active supervisor address|Struct of:|–|
|||Supervisor IP address|UDINT|A Value of 0 indicates that no IP Address<br>has been configured for the device.|
|||Supervisor MAC address|Array of 6 USINTs|Ethernet MAC address|
|12|Get|Capability flags|DWORD|DLR capabilities of the device.<br>iC7series drives are beacon-based nodes.|

### 6.1.7 Class ID 0x48 Quality of Service Object

**Table 37: Instance Attributes for Class ID 0x48 Quality of Service Object**

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get/Set|802.1Q tag en-<br>able|USINT|Enables or disables sending 802.1Q frames on CIP and<br>IEEE 1588 messages.<br>A value of 0 indicates tagged frames disabled. A value of<br>1 indicates tagged frames enabled.|
|4|Get/Set|DCSP urgent|USINT|DSCP value for CIP transport class 0/1 urgent priority<br>messages.|
|5|Get/Set|DCSP scheduled|USINT|DSCP value for CIP transport class 0/1 scheduled priority<br>messages.|
|6|Get/Set|DCSP high|USINT|DSCP value for CIP transport class 0/1 high priority mes-<br>sages.|
|7|Get/Set|DCSP low|USINT|DSCP value for CIP transport class 0/1 low-priority mes-<br>sages.|
|8|Get/Set|DCSP explicit|USINT|DSCP value for CIP explicit messages (transport class<br>2/3 and UCMM) and all other EtherNet/IP encapsulation<br>messages.|

<span id="page-44"></span>

### 6.1.8 Class ID 0xF5 TCP/IP Interface Object

**Table 38: Instance Attributes for Class ID 0xF5 TCP/IP Interface Object**

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Status|DWORD|Interface status|
|2|Get|Config. capability|DWORD|Interface capability flags|
|3|Get/Set|Config control|DWORD|Interface control flags|
|4|Get|Physical link object|Struct of:|–|
|||Path size|UINT|Size of path|
|||Path|Padded EPATH|Logical segments identifying the physical<br>link object.|
|5|Get/Set|Interface config:|Struct of:|TCP/IP network interface configuration|
|||IP address|UDINT|The device IP address|
|||Network mask|UDINT|The device network mask|
|||Gateway address|UDINT|Default gateway address|
|||Name server|UDINT|Primary name server|
|||Name server 2|UDINT|Secondary name server|
|||Domain name|STRING|Default domain name|
|6|Get/Set|Host name|STRING|Host name|
|8|Get/Set|TTL value|USINT|Time-to-Live value for IP multicast packets.<br>The default value is 1.|
|9|Get/Set|Multicast config|Struct of:|–|
|||Num Mcast|UINT|Number of IP multicast addresses to allo-<br>cate for EtherNet/IP.|
|||Multicast start ad-<br>dress|UDINT|Starting multicast address from which to<br>begin allocation, A block of Num Mcast ad-<br>dresses is allocated starting with this ad-<br>dress.|
|10|Get/Set|Select ACD|BOOL|Enable ACD:<br>0 = Disabled (default)<br>1 = Enabled|
|11|Get|Last conflict de-<br>tected|Struct of:|–|
|||ACD activity|USINT|State of ACD activity when the last conflict<br>was detected.|
|||Remote MAC|Array of 6 USINT|MAC address of a remote node from the<br>ARP PDU in which a conflict was detected.|
|||ArpPdu|Array of 28 USINT|Copy of the raw ARP PDU in which a con-<br>flict was detected.|
|13|Get/Set|Encap. inactivity<br>timeout||Number of seconds of inactivity before the<br>TCP connection is closed.|

<span id="page-45"></span>

### 6.1.9 Class ID 0xF6 Link Object

3 instances of the link object are implemented:

- Instance 1 relates to the internal interface of the option after the built-in switch.

- Instance 2 relates to Ethernet port X1.

- Instance 3 relates to Ethernet port X2.

**Table 39: Instance Attributes for Class ID 0xF6 Link Object**

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|1|Get|Interface speed|UDINT|Interface speed in Mbps|
|2|Get|Interface flags|DWORD|Interface status flags|
|3|Get|Physical address|ARRAY of 6 USINTs|MAC layer address|
|4|Get|Interface counters|Struct of:|–|
|||In octets|UDINT|Octets received on the interface.|
|||In Ucast packets|UDINT|Unicast packets received on the interface.|
|||In NUcast packets|UDINT|Non-unicast packets received on the inter-<br>face.|
|||In discards|UDINT|Inbound packets are received on the inter-<br>face but discarded.|
|||In errors|UDINT|Inbound packets that contain errors (does<br>not include In Discards).|
|||In unknown protos|UDINT|Inbound packets with unknown protocol.|
|||Out octets|UDINT|Octets sent on the interface.|
|||Out Ucast packets|UDINT|Unicast packets sent on the interface.|
|||Out NUcast packets|UDINT|Non-unicast packets sent on the interface.|
|||Out discards|UDINT|Outbound packets discarded.|
|||Out errors|UDINT|Outbound packets that contain errors.|

<span id="page-46"></span>

**Table 39: Instance Attributes for Class ID 0xF6 Link Object -** (continued)

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|5|Get|Media counters|Struct of:|–|
|||Alignment errors|UDINT|Frames received that are not an integral<br>number of octets in length.|
|||FCS errors|UDINT|Frames received that do not pass the FCS<br>check.|
|||Single collisions|UDINT|Successfully transmitted frames which ex-<br>perienced exactly 1 collision.|
|||Multiple collisions|UDINT|Successfully transmitted frames which ex-<br>perienced more than 1 collision.|
|||SQE test errors|UDINT|Number of times an SQE test error message<br>is generated.|
|||Deferred transmis-<br>sions|UDINT|Frames for which the 1st transmission at-<br>tempt is delayed because the medium is<br>busy.|
|||Late collisions|UDINT|Number of times a collision is detected<br>later than 512 bit times into the transmis-<br>sion of a packet.|
|||Excessive collisions|UDINT|Frames for which transmission fails due to<br>excessive collisions.|
|||MAC transmit errors|UDINT|Frames for which transmission fails due to<br>an internal MAC sub layer transmit error.|
|||Carrier sense errors|UDINT|Times that the carrier sense condition was<br>lost or never asserted when attempting to<br>transmit a frame.|
|||Frame too long|UDINT|Frames received that exceed the maximum<br>allowed frame size.|
|||MAC receive errors|UDINT|Frames for which reception on an interface<br>fails due to an internal MAC sub layer re-<br>ceive error.|
|6|Set|Interface control|Struct of:|–|
|||Control bits|WORD|Interface control bits|
|||Forces interface<br>speed|UINT|The speed at which the interface is forced<br>to operate (speed in Mbps).|
|7|Get|Interface type|SHORT_STRING|Type of interface:<br>1 = internal<br>2 = twisted pair|
|8|Get|Interface state|USINT|Current state of the interface:<br>0 = Unknown state|
|||||1 = Operational<br>2 = Disabled|

<span id="page-47"></span>

iC7-Automation EtherNet/IP > Operating Guide > EtherNet/IP Features

**Table 39: Instance Attributes for Class ID 0xF6 Link Object -** (continued)

|**Attribute**|**Access**|**Name**|**Data type**|**Description**|
|---|---|---|---|---|
|9|Get/Set|Admin state||Administrative state:|
|||||1 = Enable|
|||||2 = Disable|
|10|Get|Interface label|SHORT_STRING|Human readable identification|
|11|Get|Interface capabilities|Struct of:|Interface speed and Duplex mode|

<span id="page-48"></span>

![](_img/p0048-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
