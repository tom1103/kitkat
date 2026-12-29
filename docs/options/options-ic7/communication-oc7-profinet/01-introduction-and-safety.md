# 1 Introduction and Safety

## 1.1 Purpose of the Operating Guide

This operating guide provides information about configuring the system, controlling the drive or power converter, accessing parameters, programming, troubleshooting, and some typical application examples.

The operating guide is intended for use by qualified personnel, who are familiar with the iC7 drives and power converters, PROFINET technology, and the PC or PLC that is used as a master in the system.

Read the instructions before configuring PROFINET, and follow the procedures in this guide.

## 1.2 Additional Resources

Additional resources are available to help understand the features, and safely install and operate the iC7 series products:

- Safety guides, which provide important safety information related to installing iC7 series drives and power converters.

- Installation guides, which cover the mechanical and electrical installation of drives, power converters, or functional extension options.

- Design guides, which provide technical information to understand the capabilities of the iC7 series drives or power converters for integration into motor control and monitoring systems.

- Operating guides, which include instructions for control options, and other components for the drive.

- Application guides, which provide instructions on setting up the drive or power converter for a specific end use. Application guides for application software packages also provide an overview of the parameters and value ranges for operating the drives or power converters, configuration examples with recommended parameter settings, and troubleshooting steps.

- _Facts Worth Knowing about AC Drives_ [, available for download on www.danfoss.com.](https://www.danfoss.com)

- [Other supplemental publications, drawings, and guides are available at www.danfoss.com.](https://www.danfoss.com)

- For applicable standards and editions, refer to the product compliance documentation available at <u>[https://www.danfoss.com/en/](https://www.danfoss.com/en/service-and-support/documentation/) [service-and-support/documentation/](https://www.danfoss.com/en/service-and-support/documentation/) → _Certificates & declarations_ .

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

ISO warning symbol for general warnings ISO warning symbol for hot surfaces and burn hazard ISO warning symbol for high voltage and electric shock Symbol for indicating the required discharge time of the capacitors in the product ISO action symbol for referring to the instructions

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
<tr><td>AR</td><td>Application relations</td></tr>
<tr><td>BMPA</td><td>Base mode parameter access</td></tr>
<tr><td>CAN</td><td>Controller area network</td></tr>
<tr><td>CiA</td><td>CAN in Automation</td></tr>
<tr><td>CTW</td><td>Control word</td></tr>
<tr><td>DAP</td><td>Device access point</td></tr>
</table>
</div>

<span id="page-8"></span>

**Table 1: Abbreviations -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Abbreviation</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>DCP</td><td>Discovery and configuration protocol</td></tr>
<tr><td>DHCP</td><td>Dynamic host configuration protocol</td></tr>
<tr><td>DO</td><td>Drive object</td></tr>
<tr><td>DU</td><td>Drive unit</td></tr>
<tr><td>EMC</td><td>Electromagnetic compatibility</td></tr>
<tr><td>I/O</td><td>Input/Output</td></tr>
<tr><td>IP</td><td>Internet protocol</td></tr>
<tr><td>IRT</td><td>Isochronous real time</td></tr>
<tr><td>LED</td><td>Light-emitting diode</td></tr>
<tr><td>LLDP</td><td>Link layer discovery protocol</td></tr>
<tr><td>LSB</td><td>Least significant bit</td></tr>
<tr><td>MAP</td><td>Module access point</td></tr>
<tr><td>MAV</td><td>Main actual value</td></tr>
<tr><td>MRC</td><td>Media redundancy client</td></tr>
<tr><td>MRM</td><td>Media redundancy manager</td></tr>
<tr><td>MRP</td><td>Media redundancy protocol</td></tr>
<tr><td>MRV</td><td>Main reference value</td></tr>
<tr><td>MSB</td><td>Most significant bit</td></tr>
<tr><td>NAP</td><td>Network access point</td></tr>
<tr><td>PAP</td><td>Parameter access point</td></tr>
<tr><td>PC</td><td>Personal computer</td></tr>
<tr><td>PCD</td><td>Process channel data</td></tr>
<tr><td>PDEV</td><td>P-Device</td></tr>
<tr><td>PLC</td><td>Programmable logic controller</td></tr>
<tr><td>PNU</td><td>Parameter number</td></tr>
<tr><td>PPO</td><td>Process parameter object</td></tr>
<tr><td>REF</td><td>Reference</td></tr>
<tr><td>RFG</td><td>Ramp frequency generator</td></tr>
<tr><td>RT</td><td>Real time</td></tr>
<tr><td>SR</td><td>System redundancy</td></tr>
<tr><td>STW</td><td>Status word</td></tr>
</table>
</div>

## 1.7 Trademarks

PROFIBUS® and PROFINET® are registered trademarks of PROFIBUS and PROFINET International (PI).

PROFIdrive® is a registered trademark licensed by PROFIBUS and PROFINET International (PI).

<span id="page-9"></span>

## 1.8 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th></tr>
<tr><td>AQ408626183394,version 0301</td><td>Added information related to software release 26B and expanded the descriptions of the PROFIdrive-specific parameters in 5.4 PROFIdrive Parameter Numbers.</td></tr>
<tr><td>AQ408626183394, version 0201</td><td>Updated to include the Active Front End application, S2 redundancy, and parameter ac-cess handling.<br>Editorial changes.</td></tr>
<tr><td>AQ408626183394, version 0101</td><td>The information in this version applies to PROFINET RT OS7PR (+BAPR).</td></tr>
</table>
</div>

<span id="page-10"></span>
