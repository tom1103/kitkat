# 1 Introduction

## 1.1 Purpose of the Design Guide

This design guide introduces important aspects of the VLT® Advanced Harmonic Filters AHF 005/AHF 010 (referred to as AHF) for VLT® FC Series frequency converters. It describes harmonics and how to mitigate them, and it provides installation instructions and guidance on how to program the frequency converter.

The technical data and information on the connection conditions are on the nameplate and in the documentation.

Always observe the recommendations and instructions in this document.

[Danfoss technical documentation is also available online at danfoss.com.](https://www.danfoss.com)

## 1.2 Document Version

This manual is regularly reviewed and updated. All suggestions for improvement are welcome.

<u>Table 1</u> shows the document version.

**Table 1: Document Version**

|**Edition**|**Remarks**|
|---|---|
|AJ315930123484, document|l<br>Updated selection table for upgrade kit with built-in capacitor disconnect circuitry.|
|version 06|l<br>Updated selection for filters in 600 V and 690 V applications.|
||l<br>Transformer for fan control added.|
||l<br>Danfoss disconnectors removed.|
||l<br>Use of soft charge disconnectors in 690 V applications.|

## 1.3 Intended Use

The filters are components designed for installation in electrical systems or machinery.

When installing in machines, commissioning of the filters (that is starting of operation as directed) is prohibited until it is proven that the machine complies with the Machinery Directive 2006/42/EC. Observe EN 60204.

The VLT® Advanced Harmonic Filter AHF 005/AHF 010 is intended for use with:

- VLT® HVAC Drive FC 102

- VLT® Refrigeration Drive FC 103

- VLT® AQUA Drive FC 202

- VLT® AutomationDrive FC 301/FC 302

## 1.4 Abbreviations, Symbols, and Conventions

### 1.4.1 Abbreviations

**Table 2: Abbreviations**

|°C|Degrees Celsius|
|---|---|
|°F|Degrees Fahrenheit|
|A|Ampere/AMP|
|AC|Alternating current|
|AHF|Advanced Harmonic Filter|
|AWG|American wire gauge|

<span id="page-8"></span>

**Table 2: Abbreviations -** (continued)

|CDM|Complete drive module|
|---|---|
|DC|Direct current|
|DPF|Displacement power factor|
|EMC|Electromagnetic compatibility|
|fM,N|Nominal motor frequency|
|FC|Frequency converter|
|g|Ground gravity|
|HCS|Harmonic calculation software|
|IM,N|Nominal motor current|
|IINV|Rated inverter output current|
|Hz|Hertz|
|kHz|Kilohertz|
|kVAr|Kilo-volt-ampere reactive|
|LCP|Local control panel|
|m|Meter|
|mA|Milliampere|
|MCT|Motion control tool|
|mH|Millihenry inductance|
|min|Minute|
|ms|Millisecond|
|nF|Nanofarad|
|Nm|Newton meter|
|P|Active power|
|PCC|Point of common coupling|
|PDS|Power drive system|
|PELV|Protective extra low voltage|
|PF|Power factor|
|PM,N|Nominal motor power|
|PWHD|Partial weighted harmonic distortion|
|Q|Reactive power|
|RSCE|Short circuit ratio|
|RPM|Revolutions per minute|
|S|Apparent power|
|s|Second|
|TDD|Total demand distortion|
|THD|Total harmonic distortion|
|THDi|Total harmonic current distortion|

<span id="page-9"></span>

**Table 2: Abbreviations -** (continued)

|THDv|Total harmonic voltage distortion|
|---|---|
|TPF|True power factor|
|UM,N|Nominal motor voltage|
|V|Volts|

### 1.4.2 Conventions

- Numbered lists indicate procedures.

- Bulleted and dashed lists indicate listings of other information where the order of the information is not relevant.

- Bolded text indicates important information and section headings.

- Italicized text indicates the following:

   - ¢ Cross-reference.

   - ¢ Link.

   - ¢ Footnote.

   - ¢ Alarms/warnings

- Bolded and italicized text indicates the following:

   - ¢ Parameter name.

   - ¢ Parameter option.

   - ¢ Parameter group name.

- All dimensions in drawings are in metric values (imperial values in brackets).

- An asterisk (*) indicates the default setting of a parameter.

### 1.4.3 Safety Symbols

The following symbols are used in this guide:

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

Indicates information considered important, but not hazard-related (for example, messages relating to property damage).

## 1.5 Approvals and Certifications

### 1.5.1 Overview of Approvals and Certifications

VLT® Advanced Harmonic Filters AHF 005/AHF 010 are designed in compliance with the directives described in this section.

<span id="page-10"></span>

More approvals and certifications are available. Contact a local Danfoss partner.

### 1.5.2 CE Conformity and Labeling

The purpose of CE labeling is to avoid technical trade obstacles within EFTA and the EU. The EU has introduced the CE label as a simple way of showing whether a product complies with the relevant EU Directives and standards. The CE label says nothing about the specifications or quality of the product.

### 1.5.3 CE Mark

#### 1.5.3.1 Overview of CE Mark

![](_img/p0010-06.png){width=681px}

**Figure 1: CE mark**

The CE mark (Communauté Européenne) indicates that the product manufacturer conforms to all applicable EU Directives. The EU Directives applicable to the design and manufacture of drives are listed in <u>Table 3.</u>

**NOTICE**

The CE mark does not regulate the quality of the product. Technical specifications cannot be deduced from the CE mark.

**Table 3: EU Directives Applicable to Drives**

|**EU directive**|**Version**|
|---|---|
|Low Voltage Directive|2014/35/EU|
|EMC Directive|2014/30/EU|
|Machinery Directive<sup>(1)(1)</sup>|2014/42/EU|
|ErP Directive|2009/125/EU|
|ATEX Directive|2014/34/EU|
|RoHS Directive|2011/65/EU|

_1) Machinery Directive conformance is only required for drives with an integrated safety function._

Declarations of conformity are available on request.

#### 1.5.3.2 Low Voltage Directive

Drives are classified as electronic components and must be CE-labeled in accordance with the Low Voltage Directive. The directive applies to all electrical equipment in the 50–1000 V AC and the 75–1500 V DC voltage ranges.

The directive mandates that the equipment design must ensure the safety and health of people and livestock, and the preservation of material by ensuring the equipment is properly installed, maintained, and used as intended. Danfoss CE labels comply with the Low Voltage Directive, and Danfoss provides a declaration of conformity upon request.

#### 1.5.3.3 EMC Directive

The purpose of the EMC (electromagnetic compatibility) Directive is to reduce electromagnetic interference and enhance immunity of electrical equipment and installations. The basic protection requirement of the EMC Directive states that devices that generate electromagnetic interference (EMI), or whose operation could be affected by EMI, must be designed to limit the generation of electromagnetic interference and shall have a suitable degree of immunity to EMI when properly installed, maintained, and used as intended. Electrical equipment devices used alone or as part of a system must bear the CE mark. Systems do not require the CE mark, but must comply with the basic protection requirements of the EMC Directive.

<span id="page-11"></span>

#### 1.5.3.4 Machinery Directive

The aim of the Machinery Directive is to ensure personal safety and avoid property damage to mechanical equipment used in its intended application. The Machinery Directive applies to a machine consisting of an aggregate of interconnected components or devices of which at least 1 is capable of mechanical movement. Drives with an integrated functional safety function must comply with the Machinery Directive. Drives without a functional safety function do not fall under the Machinery Directive. If a drive is integrated into a machinery system, Danfoss can provide information on safety aspects relating to the drive. When drives are used in machines with at least 1 moving part, the machine manufacturer must provide a declaration stating compliance with all relevant statutes and safety measures.

#### 1.5.3.5 ErP Directive

The ErP directive is the European Ecodesign Directive for energy-related products. The directive sets ecodesign requirements for energyrelated products, including frequency converters. The directive aims at increasing energy eficiency and the level of protection of the environment, while increasing the security of the energy supply. Environmental impact of energy-related products includes energy consumption throughout the entire product life cycle.

The RCM Mark label indicates compliance with the applicable technical standards for electromagnetic compatibility (EMC). An RCM Mark label is required for placing electrical and electronic devices on the market in Australia and New Zealand. The RCM Mark regulatory arrangements only deal with conducted and radiated emission. For frequency converters, the emission limits specified in EN/IEC 61800-3 apply. A declaration of conformity can be provided on request.

### 1.5.4 UL Compliance

![](_img/p0011-07.png){width=681px}

**Figure 2: UL**

**NOTICE**

The VLT® Advanced Harmonic Filter AHF 005/AHF 010 460 V/60 Hz and 600 V/60 Hz types are UL-listed at UL file no. E134261 (NMMS.E134261).

## 1.6 Safety

### 1.6.1 General Safety Principles

If handled improperly, drives have the potential for fatal injury as they contain high-voltage components. Only qualified personnel are allowed to install and operate the equipment. Do not attempt repair work without first removing power from the drive and waiting the designated amount of time for stored electrical energy to dissipate.

Strict adherence to safety precautions and notices is mandatory for safe operation of the drive and filter.

### 1.6.2 Qualified Personnel

Correct and reliable transport, storage, installation, operation, and maintenance are required for the trouble free and safe operation of the filter. Only qualified personnel are allowed to install or operate this equipment.

Qualified personnel are defined as trained staff, who are authorized to install, commission, and maintain equipment, systems, and circuits in accordance with pertinent laws and regulations. Also, the qualified personnel must be familiar with the instructions and safety measures described in this manual.

<span id="page-12"></span>

**WARNING**

##### IMPROPER INSTALLATION

Improper installation of the filter or the frequency converter may cause death, serious injury, or equipment failure.

l Follow this design guide and install according to National and Local Electrical Codes.

**WARNING**

##### HIGH VOLTAGE

Filters contain high voltage when connected to AC mains input. Failure to perform installation, start-up, and maintenance by qualified personnel can result in death or serious injury.

- Only qualified personnel must perform installation, start-up, and maintenance.

l Never work on a filter in operation.

**WARNING**

##### DISCHARGE TIME

The VLT® Advanced Harmonic Filters AHF 005/AHF 010 contain capacitors. The capacitors can remain charged even when the filter is not powered. Failure to wait the specified time after power has been removed before performing service or repair work can result in death or serious injury.

- Stop the frequency converter and the motor.

- Disconnect AC mains, permanent magnet type motors, remote DC-link supplies including battery backups, UPS, and DC-link connections to other frequency converters.

- Wait the required time specified on the nameplate, ensuring that the capacitors are discharged fully, before performing any service or repair work on the filter.

- Before performing any service or repair work on the filter, ensure that the voltage is 0 between the filter terminals X3.1, X3.2, and X3.3, and between the filter terminals X4.1, X4.2, and X4.3.

**WARNING**

##### ELECTRICAL HAZARD

When measuring on live filters, observe the valid national regulations for the prevention of accidents (for example VBG 4).

The electrical installation must be carried out according to the appropriate regulations (for example, cable cross sections, fuses, and PE connection). When using the filters with frequency converters without safe separation from the supply line (to VDE 0100), include all control wiring in further protective measures (for example, double insulated or shielded, grounded, and insulated). Improper installation of the filter may cause electrical shock injury.

**CAUTION**

##### HOT SURFACE

When in use, the filter surface becomes hot.

l Do not touch the filter during operation.

<span id="page-13"></span>

**CAUTION**

##### OVERTEMPERATURE

Overtemperature damages the filter chokes. To prevent overtemperature:

l Use temperature switches, see 4.2.3.1 <u>Overview of Overtemperature Protection.</u>

l Perform an immediate stop or a controlled ramp down within 30 s.

**CAUTION**

##### PROTECTIVE DEVICES

Equip systems where filters are installed with extra monitoring and protective devices according to the valid safety regulations, for example, rules on technical tools and regulations for the prevention of accidents.

**CAUTION**

Non-authorized removal of required cover, inappropriate use, incorrect installation, or operation create the risk of severe injury to persons or damage to material assets.

l To avoid the risk, only let authorized and qualified personnel handle the VLT® Advanced Harmonic Filter AHF 005/AHF 010.

**NOTICE**

The filters shown in this design guide are specially designed and tested for operation with Danfoss frequency converters, see <u>1.3 Intended Use. Danfoss takes no responsibility for the use of the filters with third-party frequency converters.</u>

**NOTICE**

##### REPAIR OF FILTER

Only Danfoss authorized, qualified personnel are allowed to repair the VLT® Advanced Harmonic Filter AHF 005/AHF 010. See _chapter 8 Spare Parts_ for more details.

**NOTICE**

Commissioning is only allowed when there is compliance with the EMC Directive 2014/30/EU.

The filters meet the requirements of the Low Voltage Directive 2014/35/EU.

**NOTICE**

Protect the filter from inappropriate loads, particularly during transport and handling. Components are not allowed to be bent. Do not alter the distance in between isolation. Avoid touching electronic components and contacts.

<span id="page-14"></span>
