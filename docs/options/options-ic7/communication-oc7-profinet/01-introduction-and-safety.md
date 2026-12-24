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

|**Abbreviation**|**Definition**|
|---|---|
|AR|Application relations|
|BMPA|Base mode parameter access|
|CAN|Controller area network|
|CiA|CAN in Automation|
|CTW|Control word|
|DAP|Device access point|

<span id="page-8"></span>

**Table 1: Abbreviations -** (continued)

|**Abbreviation**|**Definition**|
|---|---|
|DCP|Discovery and configuration protocol|
|DHCP|Dynamic host configuration protocol|
|DO|Drive object|
|DU|Drive unit|
|EMC|Electromagnetic compatibility|
|I/O|Input/Output|
|IP|Internet protocol|
|IRT|Isochronous real time|
|LED|Light-emitting diode|
|LLDP|Link layer discovery protocol|
|LSB|Least significant bit|
|MAP|Module access point|
|MAV|Main actual value|
|MRC|Media redundancy client|
|MRM|Media redundancy manager|
|MRP|Media redundancy protocol|
|MRV|Main reference value|
|MSB|Most significant bit|
|NAP|Network access point|
|PAP|Parameter access point|
|PC|Personal computer|
|PCD|Process channel data|
|PDEV|P-Device|
|PLC|Programmable logic controller|
|PNU|Parameter number|
|PPO|Process parameter object|
|REF|Reference|
|RFG|Ramp frequency generator|
|RT|Real time|
|SR|System redundancy|
|STW|Status word|

## 1.7 Trademarks

PROFIBUS® and PROFINET® are registered trademarks of PROFIBUS and PROFINET International (PI).

PROFIdrive® is a registered trademark licensed by PROFIBUS and PROFINET International (PI).

<span id="page-9"></span>

## 1.8 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

|**Version**|**Remarks**|
|---|---|
|AQ408626183394,version 0301|Added information related to software release 26B and expanded the descriptions of the|
||PROFIdrive-specific parameters in5.4<br>PROFIdrive Parameter Numbers<br>.|
|AQ408626183394, version 0201|Updated to include the Active Front End application, S2 redundancy, and parameter ac-<br>cess handling.|
||Editorial changes.|
|AQ408626183394, version 0101|The information in this version applies to PROFINET RT OS7PR (+BAPR).|

<span id="page-10"></span>
