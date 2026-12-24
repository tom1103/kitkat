# 1 Introduction

## 1.1 Purpose of the Manual

This installation guide provides information for quick installation of a VLT<sup>®</sup> CANopen MCA 105 interface in the VLT<sup>®</sup> frequency converter.

The installation guide is intended for use by qualified personnel. Users are assumed to be familiar with the VLT<sup>®</sup> frequency converter, with CANopen technology, and with the PC or PLC that is used as a master in the system. Read the instructions before installation and ensure that instructions for safe installation are observed.

VLT<sup>®</sup> is a registered trademark.

## 1.2 Additional Resources

Resources available for the frequency converters and optional equipment:

- The VLT<sup>®</sup> AutomationDrive FC 301/FC 302 Operating Instructions provide the necessary information for getting the frequency converter up and running.

- The VLT<sup>®</sup> AutomationDrive FC 301/FC 302 Design Guide provides detailed information about capabilities and functionality to design motor control systems.

- The VLT<sup>®</sup> AutomationDrive FC 301/FC 302 Programming Guide provides greater detail on working with parameters and many application examples.

- The VLT<sup>®</sup> CANopen MCA 105 Installation Guide provides information about installing the CANopen and troubleshooting.

- The VLT<sup>®</sup> CANopen MCA 105 Programming Guide provides information about configuring the system, controlling the frequency converter, parameter access, programming, troubleshooting, as well as some typical application examples.

Supplementary publications and manuals are available [from Danfoss. See vlt-drives.danfoss.com/Support/Technical-](http://vlt-drives.danfoss.com/Support/Technical-Documentation/) [Documentation/ for listings.](http://vlt-drives.danfoss.com/Support/Technical-Documentation/)

## 1.3 Product Overview

### 1.3.1 Intended Use

This installation guide relates to the CANopen interface. Ordering numbers:

- 130B1103 (uncoated)

- 130B1205 (coated)

CANopen is a low-level network that standardises only communications between industrial devices (sensors, limit switches, motor controls) and high-level devices (controllers). Configure CANopen systems to operate in a master-slave or in a distributed control architecture using peer-to-peer communication.

The CANopen interface is designed to communicate with any master abiding by the CANopen standard.

VLT<sup>®</sup> CANopen MCA 105 is intended for use with VLT<sup>®</sup> AutomationDrive FC 301/FC 302.

### 1.3.2 Items Supplied

When the fieldbus option is not factory mounted, the following items are supplied:

   - Fieldbus option and connector.

   - LCP cradle.

   - Front covers (in various sizes).

   - Stickers.

   - Accessories bag (including EMC bracket).

   - Installation guide.

- 1.4 Approvals and Certifications

![](_img/p0004-33.png){width=312px}

More approvals and certifications are available. For more information, contact a Danfoss local partner.

<span id="page-5"></span>

## 1.5 Disposal

Do not dispose of equipment containing electrical components together with domestic waste. Collect it separately in accordance with local and currently valid legislation.

#### Conventions

Numbered lists indicate procedures. Bullet lists indicate other information and descriptions of illustrations.

Italicised text indicates:

- Cross-reference.

- Link.

- Parameter name.

## 1.6 Symbols, Abbreviations, and Conventions

|**Abbreviation**|**Definition**|
|---|---|
|CAN|Controller area network|
|CiA|CAN in automation|
|COB|Communication object|
|COB-ID|Communication object identifier|
|CTW|Control word|
|EDS|Electronic data sheet|
|EMC|Electromagnetic compatibility|
|EMCY|Emergency message|
|I/O|Input/output|
|LCP|Local control panel|
|LED|Light emitting diode|
|LSB|Least significant bit|
|MAV|Main actual value (actual output)|
|MRV|Main reference value|
|MSB|Most significant bit|
|NMT|Network management|
|N/A|Not applicable|
|OD|Object directory|
|PCD|Process data|
|PDO|Process data object|
|PLC|Programmable logic controller|
|PNU|Parameter number|
|RPDO|Receive process data object|
|RPM|Revolutions per minute; unit for the speed of a<br>revolving motor|
|RTR|Remote transmission request frame|
|RX|Receive data|
|STW|Status word|
|SDO|Service data object|
|SYNC|Object for synchronisation of process data|
|TPDO|Transmit process data object|
|TX|Transmit data|

- Footnote.

- Parameter group.

- Parameter option.

- Alarms/warnings.

**Table 1.1 Symbols and Abbreviations**

<span id="page-6"></span>
