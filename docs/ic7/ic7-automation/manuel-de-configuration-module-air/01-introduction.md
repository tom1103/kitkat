# 1 Introduction

## 1.1 Purpose of this Design Guide

This design guide is intended for qualified personnel, such as:

- Project and systems engineers.

- Design consultants.

- Application and product specialists.

The design guide provides technical information to understand the capabilities of the iC7 drives for integration into motor control and monitoring systems. Its purpose is to provide design considerations and planning data for integration of the drive into a system. It caters for selection of drives and options for a diversity of applications and installations. Reviewing the detailed product information in the design stage enables developing a well-conceived system with optimal functionality and efficiency.

This guide is targeted at a worldwide audience. Therefore, wherever occurring, both SI and imperial units are shown.

## 1.2 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 products:

- Safety guides, which provide important safety information related to installing iC7 drives.

- Installation guides, which cover the mechanical and electrical installation of drives, or functional extension options.

- Operating guides, which include instructions for control options and other components for the drive.

- Application guides, which provide instructions on setting up the drive for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ [, available for download on www.danfoss.com.](https://www.danfoss.com)

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

Latest versions of Danfoss product guides are available for download at www.danfoss.com/en/service-and-support/documentation/.

## 1.3 Planning and Design Support Materials

### 1.3.1 Overview

Danfoss provides access to comprehensive product information that supports throughout the product lifecycle.

All iC7 series design guides, installation guides, safety guides, operating guides, and application guides are available for download at <u>www.danfoss.com. It is also possible to order printed guides.</u>

For each iC7 drive or power converter, 2D and 3D drawings, and wiring diagrams are available in standard file formats. EPLAN files with macros, technical data, and 3D models are also provided to support in the system design.

EPLAN files with macros are available for download from the EPLAN Data Portal at <u>[www.eplandataportal.com. The configurator in EPLAN](https://www.eplandataportal.com)</u> Electric P8 provides access to Danfoss drive data, optimizes system design by automating the EDZ file generation, and ensures precise specifications.

Configuration files for drives or power converters are also available. MyDrive® Suite provides tools that support the entire lifecycle of the product, from system design to service. MyDrive® Suite is available at suite.mydrive.danfoss.com/.

[The Danfoss product configurator (available at https://store.danfoss.com) helps in the product selection, and when the process has been](https://store.danfoss.com) completed, the tool provides a list of relevant documentation and accessories.

Detailed product information can also be accessed by reading the 2D code on the product label.

<span id="page-12"></span>

### 1.3.2 Locating Support Information

Additional information is available on the company website.

1. Go to www.danfoss.com.

2. Select _Products_ .

3. Select _Drives_ .

4. Select the product series, for example _Low-voltage drives_ or _System modules_ .

5. Select the product series (for example, iC7).
ÜThe browser opens the product page, which provides links to documents, drawings, and software of the product.

## 1.4 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome. The original language of this guide is English.

**Table 1: Version History**

|**Version**|**Remarks**|
|---|---|
|172F6361A|Design Guide created based on the previous Operating Guide 139Z6812C.|
|172F6361B|Information on using 6 system modules in parallel.<br>Information on the new LCL filter variant LCL11W.<br>Other small changes throughout the guide.|
|172F6361C|Information on a new voltage class 07.<br>Information on a new product variant non-regenerative NFE module.<br>Information on the new LC filter variant LC11W.|
||Other small changes throughout the guide.|
|172F6361D|Complete data on the non-regenerative NFE module.|

## 1.5 Abbreviations

**Table 2: Abbreviations, Acronyms, and Symbols**

|**Term**|**Definition**|
|---|---|
|AC|Alternating current|
|AFE|Active front-end|
|AI|Analog input|
|AO|Analog output|
|BCU|Brake chopper|
|DC|Direct current|
|DI|Digital input|
|DO|Digital output|
|EMC|Electromagnetic compatibility|
|EN|European standards|
|ESD|Electrostatic discharge|
|GC|Grid converter|

<span id="page-13"></span>

**Table 2: Abbreviations, Acronyms, and Symbols -** (continued)

|**Term**|**Definition**|
|---|---|
|GND|Ground|
|I|Current|
|IEC|International Electrotechnical Commission|
|INU|Inverter|
|I/O|Input/output|
|IP|Ingress protection|
|IT|Isolé terre|
|LC|Inductor-capacitor|
|LED|Light-emitting diode|
|L/R|Time constant for a DC circuit|
|NC|Normally closed|
|NEMA|National Electrical Manufacturers Association|
|NFE|Non-regenerative front-end|
|NO|Normally open|
|PCB|Printed circuit board|
|PE|Protective earth|
|RMS|Root mean square|
|RTC|Real-time clock|
|SPD|Surge-protection device|
|STO|Safe torque off|
|U|Voltage|

## 1.6 Recommended Disposal

When the product reaches the end of its service life, its primary components can be recycled.

Before the materials can be removed, the product must be disassembled. Product parts and materials can be dismantled and separated. Generally, all metals, such as steel, aluminum, copper and its alloys, and precious metals can be recycled as material. Plastics, rubber, and cardboard can be used in energy recovery. Printed circuit boards and large electrolytic capacitors with a diameter of over 2.5 cm (1 in) need further treatment according to IEC 62635 guidelines. To ease recycling, plastic parts are marked with an appropriate identification code.

Contact the local Danfoss office for further information on environmental aspects and recycling instructions for professional recyclers. End-of-life treatment must follow international and local regulations.

All products are designed and manufactured in accordance with Danfoss company guidelines on prohibited and restricted substances. A list of these substances is available at <u>www.danfoss.com.</u>

This symbol on the product indicates that it must not be disposed of as household waste. Do not dispose of equipment containing electrical components together with domestic waste.

It must be handed over to the applicable take-back scheme for the recycling of electrical and electronic equipment.

- Dispose of the product through channels provided for this purpose.

- Comply with all local and currently applicable laws and regulations.

![](_img/p0013-12.png){width=720px}

<span id="page-14"></span>
