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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Product</strong></th><th><strong>Firmware version</strong></th></tr>
<tr><td>iC7-Automation frequency converter (FC)</td><td>5.44.3 or newer</td></tr>
<tr><td>iC7-Automation system module (SM)</td><td>5.36.13 or newer</td></tr>
<tr><td>iC7-Automation enclosed drives (ED)</td><td>Refer to row 1 or 2 in this table, depending on the frequency con-verter or system module enclosed in the cabinet.</td></tr>
</table>
</div>

## 1.3 Overview of the Model Code

##### iC7-Automation model code

The basic structure of model codes for Danfoss iC7-Automation products is described in the example in Table 2.

Following is an example of Model Code Structure for iC7 series products **iC7-60FA3N05-43A0E20F1+ACBC+ALDC+BAPR+BDBA +BEF1+BF20+CAC0+CBR0+CCT0+DAAU+DD11+EA000001**

**Table 2: Example of a Final Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Model code</strong></th><th><strong>Function</strong></th></tr>
<tr><td>iC7-60</td><td>Product group: iC7-60</td></tr>
<tr><td>FA</td><td>Product category: Freq. converter, air-cooled</td></tr>
<tr><td>3N</td><td>Product type: 3~ (3 phase power supply)</td></tr>
<tr><td>05</td><td>Mains voltage: 380–500 V AC</td></tr>
<tr><td>43A0</td><td>Current rating: 43 A</td></tr>
<tr><td>E20</td><td>Protection rating: IP20/UL Open Type</td></tr>
<tr><td>F1</td><td>EMC category: C1 &amp; C2 category (built-in EMC filter)</td></tr>
<tr><td>+ACBC</td><td>Integrated brake chopper</td></tr>
</table>
</div>

<span id="page-8"></span>

**Table 2: Example of a Final Model Code -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Model code</strong></th><th><strong>Function</strong></th></tr>
<tr><td>+ALDC</td><td>DC terminals</td></tr>
<tr><td>+BAPR</td><td>Communication interface, X1/X2: Control board with PROFINET RT OS7PR</td></tr>
<tr><td>+BDBA</td><td>Standard I/O: 4xDI, 2xDI/O, 2xAI, 1xAO, 2xRO</td></tr>
<tr><td>+BEF1</td><td>Safe Torque Off, not upgradable</td></tr>
<tr><td>+BF20</td><td>Control Panel 2.8 OPX20</td></tr>
<tr><td>+CAC0</td><td>General Purpose I/O OC7C0 in slot A</td></tr>
<tr><td>+CBR0</td><td>Relay Option OC7R0 in slot B</td></tr>
<tr><td>+CCT0</td><td>Temperature Measurement OC7T0 in slot C</td></tr>
<tr><td>+DAAU</td><td>iC7-Automation</td></tr>
<tr><td>+DD11</td><td>Motion application added to application software</td></tr>
</table>
</div>

The model code is made up of a mandatory section that describes the basic power hardware (22 characters), and a section that indicates other feature categories (identified as a plus code). Selections in the mandatory part of the model code have fixed positions are introduced in <u>Table 3.</u>

**Table 3: Mandatory Elements in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Position</strong></th><th><strong>Example</strong></th><th><strong>Function</strong></th></tr>
<tr><td>1–6</td><td>iC7-60</td><td>Product group</td></tr>
<tr><td>7–8</td><td>FA</td><td>Product category</td></tr>
<tr><td>9–10</td><td>3N</td><td>Product type</td></tr>
<tr><td>11–12</td><td>05</td><td>Mains voltage</td></tr>
<tr><td>14–17</td><td>43A0</td><td>Current rating</td></tr>
<tr><td>18–20</td><td>E20</td><td>Protection rating</td></tr>
<tr><td>21–22</td><td>F1</td><td>EMC category</td></tr>
</table>
</div>

Further selections are indicated as fixed character strings with a plus sign (+) as the separator between each feature-specific string. The first 2 characters after the plus sign indicate the feature group, and the remaining characters indicate the selection. When configured, the codes are listed in alphabetical order. A standard selection is defined for the products, which is indicated in this guide in **bold** text, and is not shown in the model code. Only if another selection is made, it is shown in the model code.

The feature category groups are introduced in <u>Table 4.</u>

**Table 4: Plus Code Groups in the Model Code**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Plus code group</strong></th><th><strong>Description</strong></th></tr>
<tr><td>+Axxx</td><td>Optional power hardware features</td></tr>
<tr><td>+Bxxx</td><td>Control hardware</td></tr>
<tr><td>+Cxxx</td><td>Control options</td></tr>
<tr><td>+Dxxx</td><td>Application software and additional functionality</td></tr>
<tr><td>+Exxx</td><td>Customized settings (for reference only)</td></tr>
</table>
</div>

<span id="page-9"></span>

## 1.4 Trademarks

MyDrive® Insight is a trademark of Danfoss A/S.

MITRE®/CAPEC<sup>™</sup> is a trademark of MITRE Corporation.

Microsoft® and Windows® are registered trademarks of Microsoft Corporation in the United States and/or other countries.

## 1.5 Terms and Abbreviations

**Table 5: Terms and Abbreviation**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term/abbreviation</strong></th><th><strong>Description</strong></th></tr>
<tr><td>ARP</td><td>Address Resolution Protocol</td></tr>
<tr><td>CAPEC</td><td>Common Attack Pattern Enumeration Classification</td></tr>
<tr><td>CR</td><td>Component Requirement</td></tr>
<tr><td>CS</td><td>Cyber Security</td></tr>
<tr><td>DoS</td><td>Denial of Service</td></tr>
<tr><td>DHCP</td><td>Dynamic Host Configuration Protocol</td></tr>
<tr><td>ED</td><td>Enclosed Drive</td></tr>
<tr><td>FC</td><td>Frequency Converter</td></tr>
<tr><td>FQDN</td><td>Fully Qualified Domain Name</td></tr>
<tr><td>FW</td><td>Firmware</td></tr>
<tr><td>HMI</td><td>Human-Machine Interface</td></tr>
<tr><td>HW</td><td>Hardware</td></tr>
<tr><td>ID</td><td>Identification</td></tr>
<tr><td>IT</td><td>Information Technology</td></tr>
<tr><td>LLDP</td><td>Link Layer Discovery Protocol</td></tr>
<tr><td>NXLog</td><td>A syslog server used to securely collect and store iC7 audit logs.</td></tr>
<tr><td>OEM</td><td>Original Equipment Manufacturer</td></tr>
<tr><td>OT</td><td>Operation Technology</td></tr>
<tr><td>PET</td><td>Polyethylene Terephthalate</td></tr>
<tr><td>RBAC</td><td>Role-based Access Control</td></tr>
<tr><td>SL-C</td><td>Security Level Capability</td></tr>
<tr><td>SNMP</td><td>Simple Network Management Protocol</td></tr>
<tr><td>SM</td><td>System Module</td></tr>
<tr><td>SW</td><td>Software</td></tr>
<tr><td>STO</td><td>Safe Torque Off</td></tr>
<tr><td>TCP</td><td>Transmission Control Protocol</td></tr>
<tr><td>TLS</td><td>Transport Layer Security</td></tr>
<tr><td>WORM</td><td>Write Once Read Many</td></tr>
</table>
</div>

<span id="page-10"></span>

## 1.6 Extended Requirements

The IEC 62443 is the basis for industrial automation cybersecurity. If an issuer of certificates or approvals extends the requirements beyond this standard, the system integrator must take these additional requirements into account when preparing their cybersecurity documentation.

## 1.7 Document Version

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 6: Document and Software Versions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th><th><strong>Firmware/software version</strong></th></tr>
<tr><td rowspan="3">BC566935743528, version 0101</td><td rowspan="3">First release</td><td>For iC7-Automation frequency converters.<br>Firmware: 5.44.3 or newer.<br>Software: iC7_Automation-2026.5.28-26A.1 or newer.</td></tr>
<tr><td>For iC7-Automation system modules.<br>Firmware: 5.36.13 or newer.<br>Software: iC7_Automation_SM-2026.9.1-26B.4 or newer.</td></tr>
<tr><td>For iC7-Automation enclosed drives, refer to row 1 and 2 depending on the frequency converter or system mod-ule enclosed in the cabinet.</td></tr>
</table>
</div>

<span id="page-11"></span>
