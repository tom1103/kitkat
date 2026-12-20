# 1 Introduction

## 1.1 Purpose of the Manual

The VLT<sup>®</sup> PROFIBUS DP MCA 101 Programming Guide provides information about:

- Configuring the system.

- Controlling the frequency converter.

- Parameter access.

- Programming.

- Troubleshooting.

- Typical application examples.

The programming guide is intended for use by qualified personnel familiar with the VLT<sup>®</sup> frequency converter, with PROFIBUS technology, and with the PC or PLC used as a master in the system.

Read the instructions before programming and follow the procedures in this manual.

## 1.3 Document and Software Version

This manual is regularly reviewed and updated. All suggestions for improvement are welcome. Table 1.1 shows the document version and the corresponding software version.

|**Edition**|**Remarks**|**Software**|
|---|---|---|
|||**version**|
|MG37G2xx|**•** Information about VLT<sup>®</sup>DriveMotor|5.20|
||FCP 106/FCM 106 added.||
||**•** <sup>New feature for fast PCD communi-</sup>||
||cation for MCO 305.||

**Table 1.1 Document and Software Version**

## 1.4 Product Overview

### 1.4.1 Features of PROFIBUS DP-V1

VLT<sup>®</sup> is a registered trademark.

## 1.2 Additional Resources

**Resources available for the frequency converters and optional equipment:**

- The VLT<sup>®</sup> Operating Instructions provide the necessary information for getting the frequency converter up and running.

- The VLT<sup>®</sup> Design Guide provides detailed information about capabilities and functionality to design motor control systems.

- The VLT<sup>®</sup> Programming Guide provides greater detail on working with parameters and many application examples.

- The VLT<sup>®</sup> PROFIBUS DP MCA 101 Installation Guide provides information about installing the PROFIBUS and troubleshooting.

- The VLT<sup>®</sup> PROFIBUS DP MCA 101 Programming Guide provides information about configuring the system, controlling the frequency converter, parameter access, programming, troubleshooting, and some typical application examples.

Supplementary publications and manuals are available [from Danfoss. See vlt-drives.danfoss.com/Support/Technical-](http://vlt-drives.danfoss.com/Support/Technical-Documentation/) [Documentation/ for listings.](http://vlt-drives.danfoss.com/Support/Technical-Documentation/)

- 2 different state machines can be selected: PROFIdrive profile or Danfoss FC profile.

- Communication using PROFIBUS DP-V1, master class 1, and master class 2.

- Backward compatibility: New protocol extensions retain all the functions of the previous versions.

- Intelligent base for future technologies such as OPC, FDT/DTM, PROFINET.

- Bus timeout reaction.

- PLC/CPU stop reaction.

- 8 PPO types available.

- Numerous relevant process data (PCD) types available.

- Automatic detection of baud rate and PPO type.

- Extended diagnosis available.

- Alarms and warnings available as text messages within the PLC.

- Configuration via MCT 10 Set-up Software.

- Equally long bus cycle time configurable in PLC system.

- Improved network efficiency, since the cyclic parameter channel is no longer required.

- Short bus cycle times compared to industrial Ethernet.

- Backwards compatibility with DP.

<span id="page-6"></span>

### 1.4.2 Technical Overview

### PROFIBUS

PROFIBUS is an international standard for fieldbus communication in automation technology (IEC 61158 and IEC 61784). The member companies of the PROFIBUS International User Community support the standard.

For information about PROFIBUS and downloads for PROFIBUS DP and the PROFIdrive profile, refer to [www.Profibus.com.](http://www.Profibus.com)

### PROFIBUS DP-V1

The PROFIBUS DP protocol enables communication between PROFIBUS masters and slaves.

Configure communication via MCT 10 Set-up Software.

### Cyclic/acyclic communication

- PLC communicates with telegrams of constant length.

- Fits time-critical requirements.

for general parameter access as an alternative to the PCV parameter channel.

![](_img/p0006-14.png){width=308px}

**Illustration 1.2  PROFIBUS DP-V1**

- Cyclic transmission via PPO types.

- Extended diagnosis.

![](_img/p0006-18.png){width=306px}

The PROFIBUS DP extension DP-V1 allows acyclic as well as cyclic data communication. This feature can be used by a DP master class 1, for example PLC, as well as a DP master class 2, for example PC tool.

- 1.5 Approvals and Certifications

![](_img/p0006-21.png){width=312px}

More approvals and certifications are available. For more information, contact a local Danfoss partner.

**Illustration 1.1 PROFIBUS DP-V0**

Features of a master class 1 connection:

- Cyclic data exchange (DP-V0).

- Acyclic read/write on parameters.

- Extended diagnosis.

The acyclic connection is fixed and cannot be changed during operation.

Features of a master class 2 connection:

- Initiate/abort acyclic connection.

- Acyclic read/write on parameters.

The acyclic connection can be established (initiated) or removed (aborted) dynamically even when a master class 1 is active on the network. Use the DP-V1 acyclic connection

<span id="page-7"></span>

## 1.6 Symbols, Abbreviations, and Conventions

|CAN|Controller area network|
|---|---|
|CTW|Control word|
|DP|Distributed periphery|
|DTM||
|DU|Data unit|
|EEPROM|Electrical erasable programmable read-only memory|
|EMC|Electromagnetic compatibility|
|FDT|Field device tool|
|HMI||
|IND|Sub index|
|LCD|Liquid crystal display|
|LCP|Local control panel|
|LED|Light emitting diode|
|MAV|Main actual value|
|MC1|Master class 1|
|MC2|Master class 2|
|MRV|Main reference value|
|OPC||
|PC|Personal computer|
|PCD|Process data|
|PCA|Parameter characteristics|
|PCV|Parameter characteristics value|
|PDU|Protocol data unit|
|PLC|Programmable logic control|
|PNU|Parameter number|
|PPO|Parameter-process data|
|PVA|Parameter value|
|RC|Request/response characteristics|
|SAP|Service access point|
|SMP|Spontaneous message|
|STW|Status word|

**Table 1.2 Symbols and Abbreviations**

### Conventions

Numbered lists indicate procedures.

Bullet lists indicate other information and description of illustrations. Italicized text indicates:

- Cross-reference.

- Link.

- Footnote.

- Parameter name.

- Parameter group name.

- Parameter option.

* indicates a default setting in a parameter.

<span id="page-8"></span>
