# 1 Introduction

## 1.1 Purpose of the Manual

The VLT<sup>®</sup> DeviceNet MCA 104 Programming Guide provides information about configuring the system, controlling the frequency converter, parameter access, programming, troubleshooting, and some typical application examples. The programming guide is intended for use by qualified personnel who are familiar with the VLT<sup>®</sup> frequency converter, with DeviceNet technology, and with the PC or PLC that is used as a master in the system. Read the instructions before programming and follow the procedures in this manual.

#### VLT<sup>®</sup> is a registered trademark.

## 1.2 Additional Resources

Resources available for the VLT<sup>®</sup> frequency converter and optional equipment:

- The VLT<sup>®</sup> Operating Instructions provide the necessary information for getting the VLT<sup>®</sup> frequency converter up and running.

- The VLT<sup>®</sup> Design Guide provides detailed information about capabilities and functionality to design motor control systems.

- The VLT<sup>®</sup> Programming Guide provides greater detail on working with parameters and many application examples.

- The VLT<sup>®</sup> DeviceNet MCA 104 Installation Guide provides information about installing the DeviceNet and troubleshooting.

- The VLT<sup>®</sup> DeviceNet MCA 104 Programming Guide provides information about configuring the system, controlling the VLT<sup>®</sup> frequency converter, parameter access, programming, troubleshooting, and some typical application examples.

Supplementary publications and manuals are available [from Danfoss. See vlt-drives.danfoss.com/Support/Technical-](http://vlt-drives.danfoss.com/Support/Technical-Documentation/) [Documentation/ for listings.](http://vlt-drives.danfoss.com/Support/Technical-Documentation/)

## 1.3 Document and Software Version

This manual is regularly reviewed and updated. All suggestions for improvement are welcome. Table 1.1 shows the document version and the corresponding software version.

## 1.4 Product Overview

This programming guide relates to the DeviceNet interface. Ordering number:

- 130B1102 (non-coated version).

- 130B1210 (conformal coated version).

DeviceNet is a low-level network that standardizes communications between industrial devices (sensors, limit switches, motor controls) and high-level devices (controllers). DeviceNet follows the Open Systems Interconnection (OSI) model and is based on CAN technology for media access control and physical signaling. DeviceNet systems can be configured to operate in a master/slave or a distributed control architecture using peer-to-peer communication. Up to 63 nodes in a multidrop network topology are supported. By using the same cable for communication, communication options can be powered directly from the bus. Nodes can be removed or inserted without powering down the network. Each node on the network has its own unique media access control identifier (MAC ID) to distinguish it on the network. The access control is based on the CSMA/CA (carrier sense multiple access/collision avoidance) principle, meaning that all nodes may have access to the network at the same time. When 2 nodes attempt to get control of the network bus simultaneously, the CAN protocol resolves the issue by arbitration. In this way, collisions on the network are avoided.

DeviceNet defines device profiles for devices belonging to specific classes. For other devices, define a custom class to make it DeviceNet compatible. All the above enhances the interchangeability and interoperability of the network.

![](_img/p0005-23.png){width=307px}

**Illustration 1.1 Topology**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Edition</strong></th><th><strong>Remarks</strong></th><th><strong>Software version</strong></th></tr>
<tr><td>MG92F1xx</td><td>First edition.</td><td>4.4x</td></tr>
</table>
</div>

**Table 1.1 Document and Software Version**

<span id="page-6"></span>

VLT<sup>®</sup> DeviceNet MCA 104 is designed to communicate with any master abiding by the DeviceNet standard. It is intended for use with:

   - VLT<sup>®</sup> HVAC Drive FC 102

   - VLT<sup>®</sup> AQUA Drive FC 202

   - VLT<sup>®</sup> AutomationDrive FC 301/FC 302

- 1.5 Approvals and Certifications

![](_img/p0006-08.png){width=312px}

More approvals and certifications are available. For more information, contact a local Danfoss partner.

## 1.6 Symbols, Abbreviations and Conventions

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Deﬁnition</strong></th></tr>
<tr><td>SINT</td><td>Signed integer</td></tr>
<tr><td>STW</td><td>Status word</td></tr>
<tr><td>VSD</td><td>Variable speed drive</td></tr>
<tr><td>UDINT</td><td>Unsigned double integer</td></tr>
<tr><td>UNIT</td><td>Unsigned integer</td></tr>
<tr><td>USINT</td><td>Unsigned short integer</td></tr>
</table>
</div>

**Table 1.2 Symbols and Abbreviations**

#### Conventions

Numbered lists indicate procedures. Bullet lists indicate other information.

Italicized text indicates:

- Cross reference.

- Link.

- Parameter name.

- Parameter group name.

- Parameter option.

- Footnote.

|**Abbreviation**|**Definition**|
|---|---|
|ACK|ACKnowledge|
|BOC|Bus off counter|
|BOOL|Boolean expression|
|CAN|Controller area network|
|CSMA/CA|Carrier sense multiple access/collision avoidance|
|COS|Change of state|
|CTW|Control word|
|EDS|Electronic data sheet|
|EMC|Electromagnetic compatibility|
|ETR|Electronic thermal relay|
|FIFO|First in first out|
|HF|High frequency|
|HPFB|High performance fieldbus|
|I/O|Input/output|
|ISO|International standards organization|
|LCD|Liquid crystal display|
|LED|Light emitting diode|
|LSB|Least significant bit|
|MAC ID|Media access control identifier|
|MAV|Main actual value|
|MRV|Main reference value|
|MSB|Most significant bit|
|N/A|Not applicable|
|ODVA|Open DeviceNet Vendor Association|
|OSI|Open systems interconnection|
|PC|Personal computer|
|PCD|Process data|
|PIW|Peripheral input word|
|PLC|Programmable logic control|
|PNU|Parameter number|
|PPO|Parameter-process data object|
|QW|Peripheral output word|

<span id="page-7"></span>
