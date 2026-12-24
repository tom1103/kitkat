# 5 Parameter Access

## 5.1 Overview

iC7 series supports access to parameters via Base Mode Parameter Access or via the free configurable submodule. The data mechanism transmits requests and replies acyclically. The requests and replies are transmitted by the Acyclic Data Exchange mechanism. The free configurable submodule replies cyclically based on parameter changes.

For detailed instructions on how to access parameters, refer to the documentation provided by the PLC manufacturer.

## 5.2 Parameter Access Handling via Base Mode Parameter Access

All parameters are structured based on where the information is located.

Application-related parameters are in 1 specific slot of the PROFINET configuration, where functional options are located in different slot configurations (see 2.8 <u>Functional Extension Options). This means that for every slot number the parameter request ID must match the</u> location of the current parameter. There are 2 ways to address the slot number in the drive system:

- Local

- Global

The differences in handling these requests are based on how the object ID in the BMPA access ways is handled.

##### Example of local slot assignment (ObjectID 0xB02E)

An iC7 drive is configured with the Industry application and a basic I/O option is installed in the drive. Parameter 2952 (6.1.1.3 Control Unit Temperature) is accessed via the slot for application module access point, slot 1.

Parameter 1617 (9.5.3.8 T34 Temperature Sensor Type) is a parameter in the basic I/O option. This parameter is accessed via the first available Option Module Access Point after the slot used for the application, slot 2. The access of the MAP ID to these 2 parameters is different and must be addressed accordingly when a BMPA request is executed.

##### Example of global slot assignment (ObjectID 0xB02F)

An iC7 drive is configured with the Industry application and a basic I/O option is installed in the drive. Parameter 2952 (6.1.1.3 Control Unit Temperature) is accessed via the slot for application module access point, slot 1.

Parameter 1617 (9.5.3.8 T34 Temperature Sensor Type) is a parameter located in the basic I/O option. This parameter is accessed via the 1st available Option Module Access Point after the slot used for the application, slot 2. The MAP ID to access these 2 parameters is identical. Typically the head module ID of the MAP is used. Even if the MAP ID is identical, the slot number location of each parameter still must be addressed in the request. Accessing a parameter located in a different slot does not lead to any error message on a request. It is therefore up to the user to verify that the correct slot number is accessed where the parameter is located.

## 5.3 Parameter Access via the Free Configurable Submodule

From software release 26B, parameters can also be read and written via the cyclic data channel using a free configurable submodule.

The _Configuration Input_ and _Configuration Output_ submodules are available for this purpose. Each submodule supports the assignment of up to 20 parameters in the respective input or output direction.

The assigned parameters are processed separately to minimize their impact on the cyclic data channel used for time-critical data communication. The minimum update interval for these parameters is 100 ms.

## 5.4 PROFIdrive Parameter Numbers

PROFIdrive specifies a list of standard PNUs and maps them to the areas defined in Table 26. For more details on PROFIdrive PNUs, refer to the latest version of the PROFIdrive standard.

The iC7 series supports all mandatory PNU objects and some optional and the device-specific parameter access range. The PROFIdrive parameters are not accessible via MyDrive® Insight or the control panel.

<span id="page-41"></span>

**Table 26: Supported PROFIdrive PNUs**

|**PNU**|**Significance**|**Data type**|**Description**|
|---|---|---|---|
|922|Telegram selection|Unsigned16|Returns the value of the currently selected standard telegram. The<br>value depends on the installed application. The following values<br>are currently available:<br>l<br>1 = PROFIdrive, Standard Telegram 1<br>l<br>1000 = iC-speed Profile<br>l<br>1012 = iC-AE Control<br>l<br>1013 = iC-hybrid Control<br>l<br>1053 = iC-motion Profile<br>l<br>1072 = iC-generic Profile<br>l<br>1080 = iC-NFE Control<br>l<br>1081 = iC-BCU Control|
|923|List of all parameters for signals|Array[n] Unsigned16|The parameter is an array in which each index represents a signal<br>number and the corresponding value specifies the associated pa-<br>rameter number. Unsupported standard signals (1–99) and gaps<br>between device-specific signals are assigned a value of 0.|
|944|Fault message counter|Unsigned16|The fault message counter increments whenever the fault buffer<br>changes. To ensure a consistent read, read the counter before and<br>after reading the fault buffer. If both counter values match, the<br>fault buffer remained unchanged during the read operation. If the<br>values differ, read the fault buffer again.|
|947|Fault number|Array[n] Unsigned16|The parameter consists of 64 array elements. Index 0 represents<br>the active, unacknowledged fault. Acknowledged faults are stored<br>at indices 1–64, with the most recent fault at index 1 and the old-<br>est fault at index 63.|
|950|Scaling of the fault buffer|Array[2] Unsigned16|The parameter specifies the structure of the fault buffer. Subindex<br>0 indicates the number of fault situations, and subindex 1 indi-<br>cates the number of fault messages per fault situation. The para-<br>meter is read-only.|
|964|Drive unit identification|Array[n] Unsigned16|An array is structured in the following way (index meaning):<br>l<br>0 = Manufacturer code (0x0080)<br>l<br>1 = Drive Unit Type – PROFINET device ID<br>l<br>2 = Control Card Software version – XXXYd (XX – major<br>revision, YY – minor revision)<br>l<br>3 = Firmware date (year) – YYYYd<br>l<br>4 = Firmware date (day/month) – DDMMd<br>l<br>5 = Number of Drive Objects – Number of drive axes|
|965|Profile identification number|OctetString2|2 bytes to identify the profile that is used. 1st – profile number;<br>PROFIdrive (3d). 2nd – profile version number; 4.2 (42d).|
|972|Drive reset|Unsigned16|Write a value of 1 to initiate a power-on reset. After the reset is<br>complete, the parameter automatically resets to 0.|

<span id="page-42"></span>

**Table 26: Supported PROFIdrive PNUs -** (continued)

|**PNU**|**Significance**|**Data type**|**Description**|
|---|---|---|---|
|974|Base mode parameter access<br>service identification|Array[n] Unsigned16|Describes the features of the Base Mode Parameter Access service.<br>The array indices have the following meanings:<br>0 = Maximum block length<br>Specifies the maximum supported length, in bytes, of the parame-<br>ter request and response blocks. The value is determined by the<br>capabilities of the parameter manager. Limitations imposed by the<br>communication system should be included unless the communi-<br>cation system is outside the scope of the DO parameter manager.<br>1 = Maximum number of parameter requests per multi-parameter<br>request<br>Specifies the maximum number of parameter requests that can be<br>included in a multi-parameter request.<br>l<br>0 = Reserved.<br>l<br>1 = The parameter manager does not support the multi-<br>parameter access service.<br>l<br>>1 = Maximum number of parameter requests supported in a<br>multi-parameter request.<br>2 = Maximum latency per request (n × 10 ms)<br>Specifies the maximum time between a parameter request and its<br>response, excluding the transmission time on the communication<br>line, under worst-case conditions. The maximum latency is calcu-<br>lated by multiplying the value of this subindex by 10 ms.<br>A value of 0 indicates that no maximum latency is specified. For a<br>multi-parameter request, the specified maximum latency also in-<br>cludes the additional processing time required for the maximum<br>supported number of parameter requests.|
|975|Drive object identification|Array[n] Unsigned16|An array is structured in the following way (index meaning):<br>l<br>0 = Manufacturer code (0x0080)<br>l<br>1 = Drive object type module ID<br>l<br>2 = Application software version – XXXYd (XX – major revision,<br>YY – minor revision)<br>l<br>3 = Firmware date (year) – YYYYd<br>l<br>4 = Firmware date (day/month) – DDMMd<br>l<br>5 = Drive Object Type Class – Axis<br>l<br>6 = Drive Object Subclass 1 – Application Class<br>l<br>7 = Drive Object ID|
|976|Load device parameter set|Unsigned16|The following values are supported for this PNU:<br>l<br>1 = Restore all Drive Unit parameters to their factory default<br>settings.<br>l<br>2 = Restore application parameters to their default values<br>only.<br>l<br>3 = Restore communication parameters to their default values<br>only.<br>l<br>4 = Restore all stored data to its default values.<br>After the selected operation is complete, the parameter automati-<br>cally resets to 0.|

![](_img/p0042-03.png){width=701px}

<span id="page-43"></span>

**Table 26: Supported PROFIdrive PNUs -** (continued)

|**PNU**|**Significance**|**Data type**|**Description**|
|---|---|---|---|
|977|Transfer to non-volatile memory<br>(global)|Unsigned16|Write a value of 1 to save the complete parameter set to non-<br>volatile memory. After the save operation is complete, the para-<br>meter automatically resets to 0.|
|980–989|Number list of defined parame-<br>ters|Array[n] Unsigned16|980: List of all implemented parameter numbers in ascending or-<br>der. Parameter numbers 980–989 are not included. The value 0 in-<br>dicates the end of the list.<br>981–989: Not used. The length of each parameter is 1. The value 0<br>indicates an empty list.|
|60000|Velocity reference value|Float32|Defines the 100% reference speed for normalized N2/N4 speed<br>setpoint and actual-value signals.|

**Table 27: Table 27: Supported PROFIdrive PNUs for PROFINET Communication**

|**PNU**|**Significance**|**Data type**|**Description**|
|---|---|---|---|
|61000|NameOfStation (read<br>only)|OctetString[240] without<br>null termination|Indicates the station name of the device's PROFINET network in-<br>terface.|
|61001|IpOfStation (read only)|OctetString[4]|Indicates the IP address assigned to the device's PROFINET net-<br>work interface.|
|61002|MacOfStation (read only)|OctetString[6]|Indicates the MAC address of the device's PROFINET network in-<br>terface.|
|61003|DefaultGatewayOfSta-<br>tion (read only)|OctetString[4]|Indicates the default gateway address assigned to the device's<br>PROFINET network interface.|
|61004|SubnetMaskOfStation<br>(read only)|OctetString[4]|Indicates the subnet mask assigned to the device's PROFINET net-<br>work interface.|

<span id="page-44"></span>
