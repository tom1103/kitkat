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

|ISO warning symbol for general warnings|
|---|
|ISO warning symbol for hot surfaces and burn hazard|
|ISO warning symbol for high voltage and electric shock|
|Symbol for indicating the required discharge time of the capacitors in the product.|
|ISO action symbol for referring to the instructions|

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

|**Term**|**Definition**|
|---|---|
|AddressSpace|Collection of information that an OPC UA Server makes visible to its clients.|
|Attribute|Data element of a node which can be read and written by a client.|
|BrowseName|Attribute of a node: Nodes have a BrowseName attribute that is used as a non-localized human-read-<br>able name when browsing the AddressSpace to create paths out of BrowseNames.|
|Compute|The device using data from servers to aggregate information, for example a SCADA or cloud.|
|Endpoint|A physical address available on a network that allows clients to access 1 or more services provided by<br>a server.|

![](_img/p0007-25.png){width=720px}

<span id="page-8"></span>

**Table 1: Abbreviations -** (continued)

|**Term**|**Definition**|
|---|---|
|Discovery|Mechanism which allows OPC UA clients to find OPC UA servers on the network.|
|DiscoveryUrl|A URL for a network endpoint that provides the information required to connect to a server.|
|DisplayName|Attribute of a node: a human-readable name that is used to identify the node during browsing oper-<br>ations.|
|Information Model|Organizational framework that defines, characterizes, and relates information resources of a given<br>system or set of systems.|
|Method|Callable software function that is a component of an object.|
|MyDrive® Insight|Commissioning tool|
|Namespace|A container for NodeIDs with commonalities. Typically used for companion specification content and<br>other OPC specifications, for example, UA and/or DA.|
|Node|A fundamental component of an address space.|
|NodeId|A unique identifier assigned to every node (variables, methods, objects) in the address space. The<br>NodeId is used by clients to access the node directly, for example, reading, writing and calling meth-<br>ods.|
|Object|Node that represents a physical or abstract element of a system.|
|ObjectType|Node that represents the type definition for an object.|
|OPC UA|OPC Unified Architecture (OPC UA) is a machine-to-machine communication protocol used for in-<br>dustrial automation and developed by the OPC Foundation.|
|Reference|Explicit relationship (a named pointer) from 1 node to another node.|
|SCADA|Supervisory Control And Data Acquisition, typically the machine-user interface.|
|Secure Channel|A logical connection between a single client and a single server.|
|Service|Client-callable operation in an OPC UA server.|
|Session|A long-term logical connection between a single client and a single server on OPC UA application<br>level.|
|Variable|Node that contains a value.|

## 1.7 Trademarks

OPC UA is a trademark of the OPC Foundation.

## 1.8 Version History

This guide is regularly reviewed and updated. All suggestions for improvement are welcome.

The original language of this guide is English.

**Table 2: Version History**

|**Version**|**Remarks**|
|---|---|
|AQ513539982268, version 0201|User management information replaced with references to application guides with com-|
||prehensive information on user management.|
|AQ513539982268, version 0101|First release.|

<span id="page-9"></span>
