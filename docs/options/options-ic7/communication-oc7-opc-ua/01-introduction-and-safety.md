# 1 Introduction and Safety

## 1.1 Purpose of the Guide

This operating guide provides information about configuring the system, controlling the drive, accessing parameters, configuring, troubleshooting, and some typical application examples. The operating guide is intended for use by qualified personnel, who are familiar with the iC7 drives, OPC UA technology, and the PC or PLC that is used as a controller in the system.

Read the instructions before configuring OPC UA and follow the procedures in this guide.

The OPC UA client shown in the examples in this guide is UaExpert. Instructions for using the different simulation tools are not in the scope of this guide. Refer to the documentation of the client in use for the instructions.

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
<tr><th><strong>Term</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>AddressSpace</td><td>Collection of information that an OPC UA Server makes visible to its clients.</td></tr>
<tr><td>Attribute</td><td>Data element of a node which can be read and written by a client.</td></tr>
<tr><td>BrowseName</td><td>Attribute of a node: Nodes have a BrowseName attribute that is used as a non-localized human-read-able name when browsing the AddressSpace to create paths out of BrowseNames.</td></tr>
<tr><td>Compute</td><td>The device using data from servers to aggregate information, for example a SCADA or cloud.</td></tr>
<tr><td>Endpoint</td><td>A physical address available on a network that allows clients to access 1 or more services provided by a server.</td></tr>
</table>
</div>

![](_img/p0007-25.png){width=720px}

<span id="page-8"></span>

**Table 1: Abbreviations -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Term</strong></th><th><strong>Definition</strong></th></tr>
<tr><td>Discovery</td><td>Mechanism which allows OPC UA clients to find OPC UA servers on the network.</td></tr>
<tr><td>DiscoveryUrl</td><td>A URL for a network endpoint that provides the information required to connect to a server.</td></tr>
<tr><td>DisplayName</td><td>Attribute of a node: a human-readable name that is used to identify the node during browsing oper-ations.</td></tr>
<tr><td>Information Model</td><td>Organizational framework that defines, characterizes, and relates information resources of a given system or set of systems.</td></tr>
<tr><td>Method</td><td>Callable software function that is a component of an object.</td></tr>
<tr><td>MyDrive® Insight</td><td>Commissioning tool</td></tr>
<tr><td>Namespace</td><td>A container for NodeIDs with commonalities. Typically used for companion specification content and other OPC specifications, for example, UA and/or DA.</td></tr>
<tr><td>Node</td><td>A fundamental component of an address space.</td></tr>
<tr><td>NodeId</td><td>A unique identifier assigned to every node (variables, methods, objects) in the address space. The NodeId is used by clients to access the node directly, for example, reading, writing and calling meth-ods.</td></tr>
<tr><td>Object</td><td>Node that represents a physical or abstract element of a system.</td></tr>
<tr><td>ObjectType</td><td>Node that represents the type definition for an object.</td></tr>
<tr><td>OPC UA</td><td>OPC Unified Architecture (OPC UA) is a machine-to-machine communication protocol used for in-dustrial automation and developed by the OPC Foundation.</td></tr>
<tr><td>Reference</td><td>Explicit relationship (a named pointer) from 1 node to another node.</td></tr>
<tr><td>SCADA</td><td>Supervisory Control And Data Acquisition, typically the machine-user interface.</td></tr>
<tr><td>Secure Channel</td><td>A logical connection between a single client and a single server.</td></tr>
<tr><td>Service</td><td>Client-callable operation in an OPC UA server.</td></tr>
<tr><td>Session</td><td>A long-term logical connection between a single client and a single server on OPC UA application level.</td></tr>
<tr><td>Variable</td><td>Node that contains a value.</td></tr>
</table>
</div>

## 1.7 Trademarks

OPC UA is a trademark of the OPC Foundation.

## 1.8 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Version</strong></th><th><strong>Remarks</strong></th></tr>
<tr><td>AQ513539982268, version 0201</td><td>User management information replaced with references to application guides with com-prehensive information on user management.</td></tr>
<tr><td>AQ513539982268, version 0101</td><td>First release.</td></tr>
</table>
</div>

<span id="page-9"></span>
