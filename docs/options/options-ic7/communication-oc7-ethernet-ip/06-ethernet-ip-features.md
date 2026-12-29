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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Vendor ID</td><td>UINT (97)</td><td>Danfoss Drives</td></tr>
<tr><td>2</td><td>Get</td><td>Device type</td><td>UINT (2)</td><td>Variable frequency drive</td></tr>
<tr><td>3</td><td>Get</td><td>Product code</td><td>UINT</td><td>CIP product code</td></tr>
<tr><td>4</td><td>Get</td><td>Revision</td><td>STRUCT</td><td>CIP revision</td></tr>
<tr><td>5</td><td>Get</td><td>Status</td><td>WORD</td><td>EtherNet/IP status word</td></tr>
<tr><td>6</td><td>Get</td><td>Serial number</td><td>UDINT</td><td>Serial number</td></tr>
<tr><td>7</td><td>Get</td><td>Product name</td><td>STRING</td><td>Name of iC7 application</td></tr>
<tr><td>8</td><td>Get</td><td>State</td><td>UINT</td><td>0 = N/A<br>1 = Device self-testing<br>2 = Standby<br>3 = Operational<br>4 = Major recoverable fault<br>5 = Major unrecoverable fault<br>6–254 = Reserved<br>255 = Default for get_attribute_all</td></tr>
</table>
</div>

### 6.1.3 Supported Services in Class ID 0x01

**Table 33: Supported Services in Class ID 0x01**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Service</strong></th><th><strong>Value</strong></th></tr>
<tr><td>Reset Service Parameter</td><td>0 = Emulated Power Cycle<br>1 = Factory Reset</td></tr>
<tr><td>Flash LED Service Parameter</td><td>Duration in seconds.<br>Flashing red/green/off</td></tr>
</table>
</div>

<span id="page-42"></span>

### 6.1.4 Class ID 0x04 Assembly Objects

**Table 34: Instance Attributes for Class ID 0x04 Assembly Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Instance</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Size</strong></th><th><strong>Description</strong></th></tr>
<tr><td>100</td><td>Set</td><td>[CTW], [REF]</td><td>4 bytes</td><td>Consuming assembly 100</td></tr>
<tr><td>130</td><td>Set</td><td>[STW], [MAV]</td><td>80 bytes</td><td>Consuming assembly 130</td></tr>
<tr><td>150</td><td>Get</td><td>Free configurable</td><td>4 bytes</td><td>Producing assembly 150</td></tr>
<tr><td>180</td><td>Get</td><td>Free configurable</td><td>80 bytes</td><td>Producing assembly 180</td></tr>
<tr><td>768</td><td>Set</td><td>Configuration</td><td>4 bytes</td><td>Configuration assembly 768 (for instance 100, 150)</td></tr>
<tr><td>769</td><td>Set</td><td>Configuration</td><td>80 bytes</td><td>Configuration assembly 769 (for instance 130, 180)</td></tr>
</table>
</div>

### 6.1.5 Class ID 0x06 Connection Manager

**Table 35: Instance Attributes for Class ID 0x06 Connection Manager**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Open requests</td><td>UINT</td><td>Number of forward open requests received.</td></tr>
<tr><td>2</td><td>Get</td><td>Open format rejects</td><td>UINT</td><td>Number of forward open requests rejected due to bad format.</td></tr>
<tr><td>3</td><td>Get</td><td>Open resource rejects</td><td>UINT</td><td>Number of forward open requests rejected due to lack of resources.</td></tr>
<tr><td>4</td><td>Get</td><td>Open other rejects</td><td>UINT</td><td>Number of forward open requests rejected due to other reasons.</td></tr>
<tr><td>5</td><td>Get</td><td>Close requests</td><td>UINT</td><td>Number of forward close requests received.</td></tr>
<tr><td>6</td><td>Get</td><td>Close format requests</td><td>UINT</td><td>Number of forward close requests rejected due to bad format.</td></tr>
<tr><td>7</td><td>Get</td><td>Close other requests</td><td>UINT</td><td>Number of forward close requests rejected due to other reasons.</td></tr>
<tr><td>8</td><td>Get</td><td>Connection timeouts</td><td>UINT</td><td>Number of connection timeouts.</td></tr>
</table>
</div>

<span id="page-43"></span>

### 6.1.6 Class ID 0x47 DLR (Device Level Ring)

**Table 36: Instance Attributes for Class ID 0x47 DLR (Device Level Ring)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Network topology</td><td>USINT</td><td>Current network topology mode:<br>0 = Linear<br>1 = Ring</td></tr>
<tr><td>2</td><td>Get</td><td>Network status</td><td>USINT</td><td>Status of network:<br>0 = Normal<br>1 = Ring fault<br>2 = Unexpected loop detected<br>3 = Partial network fault<br>4 = Rapid fault/restore cycle</td></tr>
<tr><td rowspan="3">10</td><td rowspan="3">Get</td><td>Active supervisor address</td><td>Struct of:</td><td>–</td></tr>
<tr><td>Supervisor IP address</td><td>UDINT</td><td>A Value of 0 indicates that no IP Address has been configured for the device.</td></tr>
<tr><td>Supervisor MAC address</td><td>Array of 6 USINTs</td><td>Ethernet MAC address</td></tr>
<tr><td>12</td><td>Get</td><td>Capability flags</td><td>DWORD</td><td>DLR capabilities of the device.<br>iC7series drives are beacon-based nodes.</td></tr>
</table>
</div>

### 6.1.7 Class ID 0x48 Quality of Service Object

**Table 37: Instance Attributes for Class ID 0x48 Quality of Service Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get/Set</td><td>802.1Q tag en-able</td><td>USINT</td><td>Enables or disables sending 802.1Q frames on CIP and IEEE 1588 messages.<br>A value of 0 indicates tagged frames disabled. A value of 1 indicates tagged frames enabled.</td></tr>
<tr><td>4</td><td>Get/Set</td><td>DCSP urgent</td><td>USINT</td><td>DSCP value for CIP transport class 0/1 urgent priority messages.</td></tr>
<tr><td>5</td><td>Get/Set</td><td>DCSP scheduled</td><td>USINT</td><td>DSCP value for CIP transport class 0/1 scheduled priority messages.</td></tr>
<tr><td>6</td><td>Get/Set</td><td>DCSP high</td><td>USINT</td><td>DSCP value for CIP transport class 0/1 high priority mes-sages.</td></tr>
<tr><td>7</td><td>Get/Set</td><td>DCSP low</td><td>USINT</td><td>DSCP value for CIP transport class 0/1 low-priority mes-sages.</td></tr>
<tr><td>8</td><td>Get/Set</td><td>DCSP explicit</td><td>USINT</td><td>DSCP value for CIP explicit messages (transport class 2/3 and UCMM) and all other EtherNet/IP encapsulation messages.</td></tr>
</table>
</div>

<span id="page-44"></span>

### 6.1.8 Class ID 0xF5 TCP/IP Interface Object

**Table 38: Instance Attributes for Class ID 0xF5 TCP/IP Interface Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Status</td><td>DWORD</td><td>Interface status</td></tr>
<tr><td>2</td><td>Get</td><td>Config. capability</td><td>DWORD</td><td>Interface capability flags</td></tr>
<tr><td>3</td><td>Get/Set</td><td>Config control</td><td>DWORD</td><td>Interface control flags</td></tr>
<tr><td rowspan="3">4</td><td rowspan="3">Get</td><td>Physical link object</td><td>Struct of:</td><td>–</td></tr>
<tr><td>Path size</td><td>UINT</td><td>Size of path</td></tr>
<tr><td>Path</td><td>Padded EPATH</td><td>Logical segments identifying the physical link object.</td></tr>
<tr><td rowspan="7">5</td><td rowspan="7">Get/Set</td><td>Interface config:</td><td>Struct of:</td><td>TCP/IP network interface configuration</td></tr>
<tr><td>IP address</td><td>UDINT</td><td>The device IP address</td></tr>
<tr><td>Network mask</td><td>UDINT</td><td>The device network mask</td></tr>
<tr><td>Gateway address</td><td>UDINT</td><td>Default gateway address</td></tr>
<tr><td>Name server</td><td>UDINT</td><td>Primary name server</td></tr>
<tr><td>Name server 2</td><td>UDINT</td><td>Secondary name server</td></tr>
<tr><td>Domain name</td><td>STRING</td><td>Default domain name</td></tr>
<tr><td>6</td><td>Get/Set</td><td>Host name</td><td>STRING</td><td>Host name</td></tr>
<tr><td>8</td><td>Get/Set</td><td>TTL value</td><td>USINT</td><td>Time-to-Live value for IP multicast packets. The default value is 1.</td></tr>
<tr><td rowspan="3">9</td><td rowspan="3">Get/Set</td><td>Multicast config</td><td>Struct of:</td><td>–</td></tr>
<tr><td>Num Mcast</td><td>UINT</td><td>Number of IP multicast addresses to allo-cate for EtherNet/IP.</td></tr>
<tr><td>Multicast start ad-dress</td><td>UDINT</td><td>Starting multicast address from which to begin allocation, A block of Num Mcast ad-dresses is allocated starting with this ad-dress.</td></tr>
<tr><td>10</td><td>Get/Set</td><td>Select ACD</td><td>BOOL</td><td>Enable ACD:<br>0 = Disabled (default)<br>1 = Enabled</td></tr>
<tr><td rowspan="4">11</td><td rowspan="4">Get</td><td>Last conflict de-tected</td><td>Struct of:</td><td>–</td></tr>
<tr><td>ACD activity</td><td>USINT</td><td>State of ACD activity when the last conflict was detected.</td></tr>
<tr><td>Remote MAC</td><td>Array of 6 USINT</td><td>MAC address of a remote node from the ARP PDU in which a conflict was detected.</td></tr>
<tr><td>ArpPdu</td><td>Array of 28 USINT</td><td>Copy of the raw ARP PDU in which a con-flict was detected.</td></tr>
<tr><td>13</td><td>Get/Set</td><td>Encap. inactivity timeout</td><td></td><td>Number of seconds of inactivity before the TCP connection is closed.</td></tr>
</table>
</div>

<span id="page-45"></span>

### 6.1.9 Class ID 0xF6 Link Object

3 instances of the link object are implemented:

- Instance 1 relates to the internal interface of the option after the built-in switch.

- Instance 2 relates to Ethernet port X1.

- Instance 3 relates to Ethernet port X2.

**Table 39: Instance Attributes for Class ID 0xF6 Link Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>1</td><td>Get</td><td>Interface speed</td><td>UDINT</td><td>Interface speed in Mbps</td></tr>
<tr><td>2</td><td>Get</td><td>Interface flags</td><td>DWORD</td><td>Interface status flags</td></tr>
<tr><td>3</td><td>Get</td><td>Physical address</td><td>ARRAY of 6 USINTs</td><td>MAC layer address</td></tr>
<tr><td rowspan="12">4</td><td rowspan="12">Get</td><td>Interface counters</td><td>Struct of:</td><td>–</td></tr>
<tr><td>In octets</td><td>UDINT</td><td>Octets received on the interface.</td></tr>
<tr><td>In Ucast packets</td><td>UDINT</td><td>Unicast packets received on the interface.</td></tr>
<tr><td>In NUcast packets</td><td>UDINT</td><td>Non-unicast packets received on the inter-face.</td></tr>
<tr><td>In discards</td><td>UDINT</td><td>Inbound packets are received on the inter-face but discarded.</td></tr>
<tr><td>In errors</td><td>UDINT</td><td>Inbound packets that contain errors (does not include In Discards).</td></tr>
<tr><td>In unknown protos</td><td>UDINT</td><td>Inbound packets with unknown protocol.</td></tr>
<tr><td>Out octets</td><td>UDINT</td><td>Octets sent on the interface.</td></tr>
<tr><td>Out Ucast packets</td><td>UDINT</td><td>Unicast packets sent on the interface.</td></tr>
<tr><td>Out NUcast packets</td><td>UDINT</td><td>Non-unicast packets sent on the interface.</td></tr>
<tr><td>Out discards</td><td>UDINT</td><td>Outbound packets discarded.</td></tr>
<tr><td>Out errors</td><td>UDINT</td><td>Outbound packets that contain errors.</td></tr>
</table>
</div>

<span id="page-46"></span>

**Table 39: Instance Attributes for Class ID 0xF6 Link Object -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="13">5</td><td rowspan="13">Get</td><td>Media counters</td><td>Struct of:</td><td>–</td></tr>
<tr><td>Alignment errors</td><td>UDINT</td><td>Frames received that are not an integral number of octets in length.</td></tr>
<tr><td>FCS errors</td><td>UDINT</td><td>Frames received that do not pass the FCS check.</td></tr>
<tr><td>Single collisions</td><td>UDINT</td><td>Successfully transmitted frames which ex-perienced exactly 1 collision.</td></tr>
<tr><td>Multiple collisions</td><td>UDINT</td><td>Successfully transmitted frames which ex-perienced more than 1 collision.</td></tr>
<tr><td>SQE test errors</td><td>UDINT</td><td>Number of times an SQE test error message is generated.</td></tr>
<tr><td>Deferred transmis-sions</td><td>UDINT</td><td>Frames for which the 1st transmission at-tempt is delayed because the medium is busy.</td></tr>
<tr><td>Late collisions</td><td>UDINT</td><td>Number of times a collision is detected later than 512 bit times into the transmis-sion of a packet.</td></tr>
<tr><td>Excessive collisions</td><td>UDINT</td><td>Frames for which transmission fails due to excessive collisions.</td></tr>
<tr><td>MAC transmit errors</td><td>UDINT</td><td>Frames for which transmission fails due to an internal MAC sub layer transmit error.</td></tr>
<tr><td>Carrier sense errors</td><td>UDINT</td><td>Times that the carrier sense condition was lost or never asserted when attempting to transmit a frame.</td></tr>
<tr><td>Frame too long</td><td>UDINT</td><td>Frames received that exceed the maximum allowed frame size.</td></tr>
<tr><td>MAC receive errors</td><td>UDINT</td><td>Frames for which reception on an interface fails due to an internal MAC sub layer re-ceive error.</td></tr>
<tr><td rowspan="3">6</td><td rowspan="3">Set</td><td>Interface control</td><td>Struct of:</td><td>–</td></tr>
<tr><td>Control bits</td><td>WORD</td><td>Interface control bits</td></tr>
<tr><td>Forces interface speed</td><td>UINT</td><td>The speed at which the interface is forced to operate (speed in Mbps).</td></tr>
<tr><td>7</td><td>Get</td><td>Interface type</td><td>SHORT_STRING</td><td>Type of interface:<br>1 = internal<br>2 = twisted pair</td></tr>
<tr><td>8</td><td>Get</td><td>Interface state</td><td>USINT</td><td>Current state of the interface:<br>0 = Unknown state<br>1 = Operational<br>2 = Disabled</td></tr>
</table>
</div>

<span id="page-47"></span>

iC7-Automation EtherNet/IP > Operating Guide > EtherNet/IP Features

**Table 39: Instance Attributes for Class ID 0xF6 Link Object -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Attribute</strong></th><th><strong>Access</strong></th><th><strong>Name</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>9</td><td>Get/Set</td><td>Admin state</td><td></td><td>Administrative state:<br>1 = Enable<br>2 = Disable</td></tr>
<tr><td>10</td><td>Get</td><td>Interface label</td><td>SHORT_STRING</td><td>Human readable identification</td></tr>
<tr><td>11</td><td>Get</td><td>Interface capabilities</td><td>Struct of:</td><td>Interface speed and Duplex mode</td></tr>
</table>
</div>

<span id="page-48"></span>

![](_img/p0048-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
