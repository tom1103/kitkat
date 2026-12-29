# 1 Introduction

## 1.1 Purpose of the Operating Guide

This guide provides basic knowledge required to use the VLT® Motion Control Tool MCT 10 with Danfoss drives. Familiarity with the following is assumed:

- MS®-Windows™ at user level.

- Setup, process knowledge, and operation of the drive.

- Use of and linkage with communication equipment.

The operating guide does not provide any detailed information regarding specific applications or possible solutions and related parameter combinations in the setup and use of a drive. Refer to the drive-related operating guide and design guide. Any update of the guide and instructions related to MCT 10 is available at <u>[https://www.danfoss.com.](https://www.danfoss.com)</u>

Familiarity with the PC or PLC master of the system is assumed. Issues regarding hardware or software produced by other manufacturers are beyond the scope of this guide and are not the responsibility of Danfoss.

Refer to the appropriate guides for more information about master-to-master communication, or communication to a non Danfoss follower.

## 1.2 Document and Software Version

This manual is regularly reviewed and updated. All suggestions for improvement are welcome.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Edition</strong></th><th><strong>Remarks</strong></th><th><strong>Software version</strong></th></tr>
<tr><td>AQ283728700891, version 13</td><td>Security Administration Tool added.</td><td>6.3X</td></tr>
</table>
</div>

## 1.3 Intended Use

The VLT® Motion Control Tool MCT 10 enables full system configuration and control. With MCT 10, it is possible to monitor the entire system more efficiently for faster diagnosis and better preventive maintenance.

Use cases of MCT 10:

- For planning a new communication network offline.

- For commissioning drives online.

- For easy replacement of drives.

- For easy expansion of networks with more drives.

- For backup of parameter settings of drives in a communication network.

- MCT 10 supports PROFIBUS DP-V1 communication via a master class 2 connection. This connection eliminates the need for an extra communication network.

The communication framework part of MCT 10 is handling the control of the fieldbuses. It provides enhanced capabilities allowing multiple concurrent fieldbus communications. Several fieldbuses can be configured and combined in the same network with MCT 10.

NOTE: If several fieldbuses are created with the same type, make sure that they are configured with different scan ranges.

## 1.4 Software Modules

The VLT® Motion Control Tool MCT 10 software is supplied in 2 modules:

- MCT 10 software for:

   - ¢ Setting the drive parameters.

<span id="page-14"></span>

- ¢ Copying parameter sets to and from the drive.

   - ¢ Documentation/printout of setup, including diagrams.

   - ¢ Servicing and fault analysis.

- APoss program for creating APoss programs.

## 1.5 Features of the VLT® Motion Control Tool MCT 10

- Project-oriented PC tool, 1 tool for all drive series.

- Links to all Windows™ applications possible.

- Supports Siemens CP PCMCIA- and PCI cards for PROFIBUS DP-V1 master class 2 connection.

- Supports standard interfaces: USB, RS-485, Ethernet TSC.

- Siemens PG/Field PGs already have the required hardware.

- Downwards compatibility with Dos-Dialog (*.mnu) and WinDialog (*.vlt).

- Windows™ Explorer-like interface for quick and easy start-up and navigation.

![](_img/p0014-13.png){width=682px}

**Figure 1: Connect up to 126 Nodes with a Repeater and up to 31 Nodes without a Repeater**

## 1.6 Versions

VLT® Motion Control Tool MCT 10 is available in 2 versions. Go to <u>[https://suite.mydrive.danfoss.com/ for more information and for](https://suite.mydrive.danfoss.com/)</u> downloading the program.

## 1.7 Further Information

The following guides related to VLT® Motion Control Tool MCT 10 are available:

- VLT® PROFIBUS DP-V1 MCA 101 Installation Guide

- Drive-specific design guides

[Refer to https://www.danfoss.com/en/about-danfoss/our-businesses/drives/](https://www.danfoss.com/en/about-danfoss/our-businesses/drives/) for more information.

It is also possible to find video training material on this site for operating the MCT 10.

<span id="page-15"></span>
