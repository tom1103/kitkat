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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Deﬁnition</strong></th></tr>
<tr><td>CAN</td><td>Controller area network</td></tr>
<tr><td>CiA</td><td>CAN in automation</td></tr>
<tr><td>COB</td><td>Communication object</td></tr>
<tr><td>COB-ID</td><td>Communication object identiﬁer</td></tr>
<tr><td>CTW</td><td>Control word</td></tr>
<tr><td>EDS</td><td>Electronic data sheet</td></tr>
<tr><td>EMC</td><td>Electromagnetic compatibility</td></tr>
<tr><td>EMCY</td><td>Emergency message</td></tr>
<tr><td>I/O</td><td>Input/output</td></tr>
<tr><td>LCP</td><td>Local control panel</td></tr>
<tr><td>LED</td><td>Light emitting diode</td></tr>
<tr><td>LSB</td><td>Least signiﬁcant bit</td></tr>
<tr><td>MAV</td><td>Main actual value (actual output)</td></tr>
<tr><td>MRV</td><td>Main reference value</td></tr>
<tr><td>MSB</td><td>Most signiﬁcant bit</td></tr>
<tr><td>NMT</td><td>Network management</td></tr>
<tr><td>N/A</td><td>Not applicable</td></tr>
<tr><td>OD</td><td>Object directory</td></tr>
<tr><td>PCD</td><td>Process data</td></tr>
<tr><td>PDO</td><td>Process data object</td></tr>
<tr><td>PLC</td><td>Programmable logic controller</td></tr>
<tr><td>PNU</td><td>Parameter number</td></tr>
<tr><td>RPDO</td><td>Receive process data object</td></tr>
<tr><td>RPM</td><td>Revolutions per minute; unit for the speed of a revolving motor</td></tr>
<tr><td>RTR</td><td>Remote transmission request frame</td></tr>
<tr><td>RX</td><td>Receive data</td></tr>
<tr><td>STW</td><td>Status word</td></tr>
<tr><td>SDO</td><td>Service data object</td></tr>
<tr><td>SYNC</td><td>Object for synchronisation of process data</td></tr>
<tr><td>TPDO</td><td>Transmit process data object</td></tr>
<tr><td>TX</td><td>Transmit data</td></tr>
</table>
</div>

- Footnote.

- Parameter group.

- Parameter option.

- Alarms/warnings.

**Table 1.1 Symbols and Abbreviations**

<span id="page-6"></span>
