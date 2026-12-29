# 1 Introduction

## 1.1 Purpose of the Programming Guide

This programming guide provides information about configuring the system, controlling the drive, accessing parameters, programming, and troubleshooting.

The programming guide is intended for use by qualified personnel familiar with VLT® drives, with Modbus TCP technology, and with the PC or PLC used as a master in the system.

Read the instructions before programming and follow the procedures in this guide.

## 1.2 Trademarks

VLT® is a registered trademark for Danfoss A/S.

Ethernet® is a registered trademark of Xerox Corporation.

MODBUS® is a registered trademark of Schneider Electric USA, Inc.

## 1.3 Additional Resources

Resources available for the drives and for optional equipment:

- The drive-specific operating guide of the relevant drive provides the necessary information for getting the drive ready for operation.

- The drive-specific design guide of the relevant drive provides detailed information about capabilities and functionality to design motor control systems.

- The drive-specific programming guide of the relevant drive provides greater details on working with parameters.

- The _<u>[VLT® Ethernet Fieldbuses MCA 12X Installation Guide](https://assets.danfoss.com/documents/latest/352884/AN412852397617en-000101.pdf)</u>_ provides information about installing and troubleshooting the Modbus TCP interface.

- The _VLT® Modbus TCP Programming Guide_ provides information about configuring the system, programming, and troubleshooting.

- The _<u>[VLT® Motion Control Tool MCT 10 Operating Guide](https://assets.danfoss.com/documents/latest/516929/AQ283728700891en-001201.pdf)</u>_ provides information for installation and use of the software on a PC.

- [Supplementary publications and guides are available from Danfoss. See www.danfoss.com](https://www.danfoss.com/en/search/?filter=type%3Adocumentation%2CdocumentationSegment%3Adds%2CdocumentationLanguage%3Aen_en%2CdocumentationArchived%3Afalse&pageSize=10) for listings.

## 1.4 Document and Software Versions

This manual is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 1: Document and Software Versions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Edition</strong></th><th><strong>Remarks</strong></th><th><strong>Software version</strong></th></tr>
<tr><td>AU538129377712, version 0101</td><td>New programming guide based on the VLT® Modbus TCP Operating Guide.</td><td>7.00</td></tr>
</table>
</div>

## 1.5 Intended Use

This installation guide relates to the Modbus TCP interface.

Code number:

- 130B1196 (uncoated)

- 130B1296 (conformal coated)

<span id="page-8"></span>

The VLT® Modbus TCP MCA 122 interface is designed to communicate with any system complying with the Modbus Messaging on TCP/IP Implementation Guide V1.0b and Modbus Application Protocol Specification V1.1b standard. The MCA 122 option is tested to conform to the Modbus standards and is certified towards conformance test level version 3.

VLT® Modbus TCP MCA 122 is intended for use with:

- VLT® HVAC Drive FC 102.

- VLT® Refrigeration Drive FC 103.

- VLT® AQUA Drive FC 202.

- VLT® AutomationDrive FC 301/FC 302.

<span id="page-9"></span>
