# 1 Introduction and Safety

## 1.1 Purpose of the Operating Guide

This operating guide provides information about configuring the system, controlling the drive or power converter, accessing parameters, programming, troubleshooting, and some typical application examples.

The operating guide is intended for use by qualified personnel, who are familiar with the iC7 drives and power converters, EtherCAT technology, and the PC or PLC that is used as a master in the system.

Read the instructions before configuring EtherCAT, and follow the procedures in this guide.

## 1.2 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 series products:

- Safety guides, which provide important safety information related to installing iC7 series drives and power converters.

- Installation guides, which cover the mechanical and electrical installation of drives, power converters, or functional extension options.

- Design guides, which provide technical information to understand the capabilities of the iC7 series drives or power converters for integration into motor control and monitoring systems.

- Operating guides, which include instructions for control options, and other components for the drive.

- Application guides, which provide instructions on setting up the drive or power converter for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives or power converters, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ [, available for download on www.danfoss.com.](https://www.danfoss.com)

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

[Latest versions of Danfoss product guides are available for download at https://www.danfoss.com/en/service-and-support/](https://www.danfoss.com/en/service-and-support/documentation/) <u>[documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

## 1.3 Safety Symbols

The following symbols are used in Danfoss documentation and products.

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

Indicates information considered important, but not hazard-related (for example, messages relating to property damage).

<span id="page-6"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>ISO warning symbol for general warnings</td></tr>
<tr><td></td><td>ISO warning symbol for hot surfaces and burn hazard</td></tr>
<tr><td></td><td>ISO warning symbol for high voltage and electric shock</td></tr>
<tr><td></td><td>Symbol for indicating the required discharge time of the capacitors in the product.</td></tr>
<tr><td></td><td>ISO action symbol for referring to the instructions</td></tr>
</table>
</div>

## 1.4 Qualified Personnel

Correct and reliable transport, storage, installation, operation, and maintenance are required for the trouble-free and safe operation of the product. Only qualified personnel are allowed to install and operate this equipment.

Qualified personnel are defined as trained staff, who are authorized to install, commission, and maintain equipment, systems, and circuits in accordance with pertinent laws and regulations. Also, the qualified personnel must be familiar with the instructions and safety measures described in this guide.

## 1.5 Safety Precautions

**DANGER**

##### HIGH VOLTAGE

Drives and power converters contain high voltage when connected to AC mains input, DC supply, or load sharing. Failure to perform installation, startup, and maintenance by qualified personnel can result in death or serious injury.

l Only qualified personnel are allowed to perform installation, startup, and maintenance.

**WARNING**

##### UNINTENDED START

When the drive or power converter is connected to the AC mains or connected on the DC terminals, the motor may start at any time, causing risk of death, serious injury, and equipment or property damage.

- Stop the drive or power converter before configuring parameters.

- Make sure that the drive or power converter cannot be started by an external switch, a fieldbus command, an input reference signal from the control panel, or after a cleared fault condition.

- Disconnect the drive or power converter from the mains whenever safety considerations make it necessary to avoid an unintended motor start.

- Check that the drive or power converter and any driven equipment are in operational readiness.

<span id="page-7"></span>

**WARNING**

##### DISCHARGE TIME

The drive or power converter contains DC-link capacitors, which can remain charged even when the drive or power converter is not powered. High voltage can be present even when the warning indicator lights are off. Failure to wait the specified time after power has been removed before performing service or repair work can result in death or serious injury.

- Stop the motor.

- Disconnect all power sources, including permanent magnet type motors.

- Wait for capacitors to discharge fully. The discharge time is specified on the drive or power converter product label.

- Measure the voltage level to verify full discharge.

**WARNING**

##### LEAKAGE CURRENT HAZARD

Leakage currents exceed 3.5 mA. Failure to ground the drive or power converter properly can result in death or serious injury.

- Ensure that the minimum size of the ground conductor complies with the local safety regulations for high touch current equipment.

**WARNING**

##### EQUIPMENT HAZARD

Contact with rotating shafts and electrical equipment can result in death or serious injury.

- Ensure that only trained and qualified personnel perform installation, start-up, and maintenance.

- Ensure that electrical work conforms to national and local electrical regulations.

- Follow the procedures in this guide.

**CAUTION**

##### INTERNAL FAILURE HAZARD

An internal failure in the drive or power converter can result in serious injury when the drive or power converter is not properly closed.

l Ensure that all safety covers are in place and securely fastened before applying power.

## 1.6 Abbreviations

**Table 1: Abbreviations**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>CE</td><td>European test and certification mark.</td></tr>
<tr><td>CiA</td><td>CAN in Automation</td></tr>
<tr><td>CiA 402</td><td>Device profile for drives and motion control.</td></tr>
<tr><td>CP</td><td>Control panel</td></tr>
<tr><td>CTW</td><td>Control word</td></tr>
<tr><td>DHCP</td><td>Dynamic host configuration protocol</td></tr>
</table>
</div>

<span id="page-8"></span>

**Table 1: Abbreviations -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>EMC</td><td>Electromagnetic compatibility</td></tr>
<tr><td>ESC</td><td>EtherCAT® Slave Controller</td></tr>
<tr><td>ESI</td><td>EtherCAT® slave information</td></tr>
<tr><td>ESM</td><td>EtherCAT® State Machine</td></tr>
<tr><td>ETG</td><td>EtherCAT® technology group</td></tr>
<tr><td>EtherCAT</td><td>Ethernet for Control Automation Technology</td></tr>
<tr><td>Firmware</td><td>Software in the unit. Firmware runs on the control board.</td></tr>
<tr><td>I/O</td><td>Input/Output</td></tr>
<tr><td>IP</td><td>Internet protocol</td></tr>
<tr><td>IPC</td><td>Industrial Personal Computer</td></tr>
<tr><td>LED</td><td>Light-emitting diode</td></tr>
<tr><td>LSB</td><td>Least significant bit</td></tr>
<tr><td>MAV</td><td>Main Actual Value</td></tr>
<tr><td>MRV</td><td>Main Reference Value</td></tr>
<tr><td>MSB</td><td>Most significant bit</td></tr>
<tr><td>PDO</td><td>Process Data Object (cyclic data access)</td></tr>
<tr><td>PELV</td><td>Protected extra low voltage.<br>Low Voltage Directive regarding voltage levels and distances between lines.</td></tr>
<tr><td>PLC</td><td>Programmable logic controller.<br>A programmable logic controller is a digital computer used for automation of electromechanical processes, such as control of machinery on factor assembly lines.</td></tr>
<tr><td>REF</td><td>Reference</td></tr>
<tr><td>RFG</td><td>Ramp frequency generator</td></tr>
<tr><td>RJ45</td><td>Registered Jack 45.<br>A variant of the 8P8C (Modular connector 8 Position 8 Contact) connector.</td></tr>
<tr><td>RPDO</td><td>Receive PDO</td></tr>
<tr><td>SDO</td><td>Service Data Object (acyclic data access)</td></tr>
<tr><td>STW</td><td>Status word</td></tr>
<tr><td>TPDO</td><td>Transmit PDO</td></tr>
<tr><td>vl</td><td>Velocity mode according to CiA 402</td></tr>
</table>
</div>

## 1.7 Trademarks

Beckhoff is a registered trademark of and licensed by Beckhoff Automation GmbH, Germany. CANopen® is a registered community trademark of CAN in Automation e.V.

CiA is a registered trademark of CAN in Automation e.V.

<span id="page-9"></span>

![](_img/p0009-01.png){width=701px}

EtherCAT® is a registered trademark and patented technology, licensed by Beckhoff Automation GmbH, Germany.

## 1.8 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th></tr>
<tr><td>AQ481922104455, version 0201</td><td>Updated to include the Active Front End application.</td></tr>
<tr><td>AQ481922104455, version 0101</td><td>First release.<br>The information in this version applies to iC7-Automation frequency converters (1.3– 1260 A).</td></tr>
</table>
</div>

<span id="page-10"></span>
