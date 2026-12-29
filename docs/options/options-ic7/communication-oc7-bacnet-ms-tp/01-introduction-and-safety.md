# 1 Introduction and Safety

## 1.1 Purpose of the Operating Guide

This operating guide provides information about BACnet MS/TP configuration, supported BACnet objects and services, diagnostics, and troubleshooting for iC7 drives.

The operating guide is intended for use by qualified personnel, who are familiar with the iC7 drives and power converters, BACnet MS/TP technology, MyDrive® Insight, and the SCADA or PLC that is used as a client in the system.

Read the instructions before configuring BACnet MS/TP, and follow the procedures in this guide.

[The BACnet Protocol Implementation Conformance Statement (PICS) is available for download at BACnet Testing Laboratories (btl.org).](https://btl.org/)

## 1.2 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 series products:

- Safety guides, which provide important safety information related to installing iC7 series drives and power converters.

- Installation guides, which cover the mechanical and electrical installation of drives, power converters, or functional extension options.

- Design guides, which provide technical information to understand the capabilities of the iC7 series drives or power converters for integration into motor control and monitoring systems.

- Operating guides, which include instructions for control options, and other components for the drive.

- Application guides, which provide instructions on setting up the drive or power converter for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives or power converters, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ , available for download on <u>[www.danfoss.com.](https://www.danfoss.com)</u>

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

- For applicable standards and editions, refer to the product compliance documentation available at <u>[https://www.danfoss.com/en/](https://www.danfoss.com/en/service-and-support/documentation/) [service-and-support/documentation/](https://www.danfoss.com/en/service-and-support/documentation/) → _Certificates & declarations_ .

- [Latest versions of Danfoss product guides are available for download at https://www.danfoss.com/en/service-and-support/](https://www.danfoss.com/en/service-and-support/documentation/) <u>[documentation/.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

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
<tr><td></td><td>Symbol for indicating the required discharge time of the capacitors in the product</td></tr>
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
<tr><td>ACD</td><td>Address Conflict Detection</td></tr>
<tr><td>AI</td><td>Analog Input</td></tr>
<tr><td>AO</td><td>Analog Output</td></tr>
<tr><td>APDU</td><td>Application Protocol Data Unit</td></tr>
<tr><td>AV</td><td>Analog Value</td></tr>
<tr><td>B-AAC</td><td>BACnet Advanced Application Controller</td></tr>
</table>
</div>

<span id="page-8"></span>

**Table 1: Abbreviations -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>BACnet MS/TP</td><td>BACnet Master-Slave/Token-Passing</td></tr>
<tr><td>B-ASC</td><td>BACnet Application-Specific Controller</td></tr>
<tr><td>BBMD</td><td>BACnet Broadcast Management Device</td></tr>
<tr><td>BDT</td><td>Broadcast Distribution Table</td></tr>
<tr><td>BI</td><td>Binary Input</td></tr>
<tr><td>BIBB</td><td>BACnet Interoperability Building Blocks</td></tr>
<tr><td>BMS</td><td>Building management system</td></tr>
<tr><td>BO</td><td>Binary Output</td></tr>
<tr><td>BOOTP</td><td>Bootstrap Protocol</td></tr>
<tr><td>BV</td><td>Binary Value</td></tr>
<tr><td>CO</td><td>Exception calendar</td></tr>
<tr><td>COS</td><td>Change of state</td></tr>
<tr><td>COV</td><td>Change of value</td></tr>
<tr><td>CSV</td><td>Character string value</td></tr>
<tr><td>CTW</td><td>Control word</td></tr>
<tr><td>DCC</td><td>Device Communication Control</td></tr>
<tr><td>DHCP</td><td>Dynamic Host Configuration Protocol</td></tr>
<tr><td>DNS</td><td>Domain Name System</td></tr>
<tr><td>EE</td><td>Event enrollment</td></tr>
<tr><td>EMC</td><td>Electromagnetic compatibility</td></tr>
<tr><td>FC</td><td>Frequency converter</td></tr>
<tr><td>FD</td><td>Foreign Device</td></tr>
<tr><td>FDR</td><td>Foreign Device Registration</td></tr>
<tr><td>FDT</td><td>Foreign Device Table</td></tr>
<tr><td>HF</td><td>High Frequency</td></tr>
<tr><td>HMI</td><td>Human Machine Interface</td></tr>
<tr><td>HVACR</td><td>Heating, Ventilation, Air Conditioning, and Refrigeration</td></tr>
<tr><td>I/O</td><td>Input/output</td></tr>
<tr><td>LAN</td><td>Local area network</td></tr>
<tr><td>LCP</td><td>Local control panel</td></tr>
<tr><td>LED</td><td>Light-emitting diode</td></tr>
<tr><td>Lsb</td><td>Least significant bit</td></tr>
<tr><td>MAC</td><td>Media Access Control</td></tr>
<tr><td>MAV</td><td>Main actual value (actual output)</td></tr>
<tr><td>MPC</td><td>Maximum Payload Capacity (BACnet/Networking context)</td></tr>
<tr><td>MRV</td><td>Main reference value</td></tr>
</table>
</div>

<span id="page-9"></span>

**Table 1: Abbreviations -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>Msb</td><td>Most significant bit</td></tr>
<tr><td>MSV</td><td>Multi-state value</td></tr>
<tr><td>N/A</td><td>Not applicable</td></tr>
<tr><td>NC</td><td>Notification class</td></tr>
<tr><td>NPO</td><td>Network Port Object</td></tr>
<tr><td>PC</td><td>Personal computer</td></tr>
<tr><td>PDU</td><td>Protocol Data Unit</td></tr>
<tr><td>PICS</td><td>Protocol Implementation Conformance Statement</td></tr>
<tr><td>PLC</td><td>Programmable logic controller</td></tr>
<tr><td>PNU</td><td>Parameter number</td></tr>
<tr><td>REF</td><td>Reference (=MRV)</td></tr>
<tr><td>RMS</td><td>Root Mean Square</td></tr>
<tr><td>RTC</td><td>Real-time clock</td></tr>
<tr><td>SCADA</td><td>Supervisory Control and Data Acquisition</td></tr>
<tr><td>SO</td><td>Schedule object</td></tr>
<tr><td>STW</td><td>Status word</td></tr>
<tr><td>TL</td><td>Trend log</td></tr>
<tr><td>TTL</td><td>Time To Live</td></tr>
<tr><td>UDP</td><td>User Datagram Protocol</td></tr>
<tr><td>UTC</td><td>Coordinated Universal Time</td></tr>
</table>
</div>

## 1.7 Trademarks

BACnet™ is a registered trademark of American Society of Heating, Refrigerating and Air-Conditioning Engineers (ASHRAE).

## 1.8 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th></tr>
<tr><td>AQ528743911395, version 0201</td><td>Added information about Advanced Application Controller (AAC) features.</td></tr>
<tr><td>AQ528743911395, version 0101</td><td>First release.</td></tr>
</table>
</div>

<span id="page-10"></span>
