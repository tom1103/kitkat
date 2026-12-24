# 1 Introduction

## 1.1 Purpose of the User Guide

The purpose of this guide is to provide guidance and an understanding of the cybersecurity measures and best practices. This guide applies to iC7-Automation Frequency Converters (FC), System Modules (SM), and Enclosed Drives (ED).

As a product supplier, Danfoss provides cybersecurity-related information for the use of iC7-Automation in general industrial environments, based on:

- IEC 62443-4-1:2018: Secure development and manufacturing processes.

The components selected for the system must be able to fulfill the requirements of the intended/Targeted Security level (SL-T), where SLT 0 is the lowest and SL-T 4 is the highest level.

The iC7-Automation for the general industry distinguishes between local and remote operation:

- Local operation is defined as the user interacting in physical proximity with the iC7-Automation. This can be the control panel or PC software tools.

- Remote operation is defined as an external controller, for example, a PLC interacting with the iC7-Automation via a fieldbus or other external interface.

## 1.2 Scope

This guide applies to the iC7-Automation products listed in Table 1.

**Table 1: Products and Firmware Versions Covered by the Guide**

|**Product**|**Firmware version**|
|---|---|
|iC7-Automation frequency converter (FC)|5.44.3 or newer|
|iC7-Automation system module (SM)|5.36.13 or newer|
|iC7-Automation enclosed drives (ED)|Refer to row 1 or 2 in this table, depending on the frequency con-<br>verter or system module enclosed in the cabinet.|

## 1.3 Overview of the Model Code

##### iC7-Automation model code

The basic structure of model codes for Danfoss iC7-Automation products is described in the example in Table 2.

Following is an example of Model Code Structure for iC7 series products **iC7-60FA3N05-43A0E20F1+ACBC+ALDC+BAPR+BDBA +BEF1+BF20+CAC0+CBR0+CCT0+DAAU+DD11+EA000001**

**Table 2: Example of a Final Model Code**

|**Model code**|**Function**|
|---|---|
|iC7-60|Product group: iC7-60|
|FA|Product category: Freq. converter, air-cooled|
|3N|Product type: 3~ (3 phase power supply)|
|05|Mains voltage: 380–500 V AC|
|43A0|Current rating: 43 A|
|E20|Protection rating: IP20/UL Open Type|
|F1|EMC category: C1 & C2 category (built-in EMC filter)|
|+ACBC|Integrated brake chopper|

<span id="page-8"></span>

**Table 2: Example of a Final Model Code -** (continued)

|**Model code**|**Function**|
|---|---|
|+ALDC|DC terminals|
|+BAPR|Communication interface, X1/X2: Control board with PROFINET RT OS7PR|
|+BDBA|Standard I/O: 4xDI, 2xDI/O, 2xAI, 1xAO, 2xRO|
|+BEF1|Safe Torque Off, not upgradable|
|+BF20|Control Panel 2.8 OPX20|
|+CAC0|General Purpose I/O OC7C0 in slot A|
|+CBR0|Relay Option OC7R0 in slot B|
|+CCT0|Temperature Measurement OC7T0 in slot C|
|+DAAU|iC7-Automation|
|+DD11|Motion application added to application software|

The model code is made up of a mandatory section that describes the basic power hardware (22 characters), and a section that indicates other feature categories (identified as a plus code). Selections in the mandatory part of the model code have fixed positions are introduced in <u>Table 3.</u>

**Table 3: Mandatory Elements in the Model Code**

|**Position**|**Example**|**Function**|
|---|---|---|
|1–6|iC7-60|Product group|
|7–8|FA|Product category|
|9–10|3N|Product type|
|11–12|05|Mains voltage|
|14–17|43A0|Current rating|
|18–20|E20|Protection rating|
|21–22|F1|EMC category|

Further selections are indicated as fixed character strings with a plus sign (+) as the separator between each feature-specific string. The first 2 characters after the plus sign indicate the feature group, and the remaining characters indicate the selection. When configured, the codes are listed in alphabetical order. A standard selection is defined for the products, which is indicated in this guide in **bold** text, and is not shown in the model code. Only if another selection is made, it is shown in the model code.

The feature category groups are introduced in <u>Table 4.</u>

**Table 4: Plus Code Groups in the Model Code**

|**Plus code group**|**Description**|
|---|---|
|+Axxx|Optional power hardware features|
|+Bxxx|Control hardware|
|+Cxxx|Control options|
|+Dxxx|Application software and additional functionality|
|+Exxx|Customized settings (for reference only)|

<span id="page-9"></span>

## 1.4 Trademarks

MyDrive® Insight is a trademark of Danfoss A/S.

MITRE®/CAPEC<sup>™</sup> is a trademark of MITRE Corporation.

Microsoft® and Windows® are registered trademarks of Microsoft Corporation in the United States and/or other countries.

## 1.5 Terms and Abbreviations

**Table 5: Terms and Abbreviation**

|**Term/abbreviation**|**Description**|
|---|---|
|ARP|Address Resolution Protocol|
|CAPEC|Common Attack Pattern Enumeration Classification|
|CR|Component Requirement|
|CS|Cyber Security|
|DoS|Denial of Service|
|DHCP|Dynamic Host Configuration Protocol|
|ED|Enclosed Drive|
|FC|Frequency Converter|
|FQDN|Fully Qualified Domain Name|
|FW|Firmware|
|HMI|Human-Machine Interface|
|HW|Hardware|
|ID|Identification|
|IT|Information Technology|
|LLDP|Link Layer Discovery Protocol|
|NXLog|A syslog server used to securely collect and store iC7 audit logs.|
|OEM|Original Equipment Manufacturer|
|OT|Operation Technology|
|PET|Polyethylene Terephthalate|
|RBAC|Role-based Access Control|
|SL-C|Security Level Capability|
|SNMP|Simple Network Management Protocol|
|SM|System Module|
|SW|Software|
|STO|Safe Torque Off|
|TCP|Transmission Control Protocol|
|TLS|Transport Layer Security|
|WORM|Write Once Read Many|

<span id="page-10"></span>

## 1.6 Extended Requirements

The IEC 62443 is the basis for industrial automation cybersecurity. If an issuer of certificates or approvals extends the requirements beyond this standard, the system integrator must take these additional requirements into account when preparing their cybersecurity documentation.

## 1.7 Document Version

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 6: Document and Software Versions**

|**Version**|**Remarks**|**Firmware/software version**|
|---|---|---|
|BC566935743528, version 0101|First release|For iC7-Automation frequency converters.<br>Firmware: 5.44.3 or newer.|
|||Software: iC7_Automation-2026.5.28-26A.1 or newer.|
|||For iC7-Automation system modules.|
|||Firmware: 5.36.13 or newer.|
|||Software: iC7_Automation_SM-2026.9.1-26B.4 or newer.|
|||For iC7-Automation enclosed drives, refer to row 1 and 2<br>depending on the frequency converter or system mod-<br>ule enclosed in the cabinet.|

<span id="page-11"></span>
