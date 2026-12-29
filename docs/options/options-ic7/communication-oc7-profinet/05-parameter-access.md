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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PNU</strong></th><th><strong>Significance</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>922</td><td>Telegram selection</td><td>Unsigned16</td><td>Returns the value of the currently selected standard telegram. The value depends on the installed application. The following values are currently available:<br>• 1 = PROFIdrive, Standard Telegram 1<br>• 1000 = iC-speed Profile<br>• 1012 = iC-AE Control<br>• 1013 = iC-hybrid Control<br>• 1053 = iC-motion Profile<br>• 1072 = iC-generic Profile<br>• 1080 = iC-NFE Control<br>• 1081 = iC-BCU Control</td></tr>
<tr><td>923</td><td>List of all parameters for signals</td><td>Array[n] Unsigned16</td><td>The parameter is an array in which each index represents a signal number and the corresponding value specifies the associated pa-rameter number. Unsupported standard signals (1–99) and gaps between device-specific signals are assigned a value of 0.</td></tr>
<tr><td>944</td><td>Fault message counter</td><td>Unsigned16</td><td>The fault message counter increments whenever the fault buffer changes. To ensure a consistent read, read the counter before and after reading the fault buffer. If both counter values match, the fault buffer remained unchanged during the read operation. If the values differ, read the fault buffer again.</td></tr>
<tr><td>947</td><td>Fault number</td><td>Array[n] Unsigned16</td><td>The parameter consists of 64 array elements. Index 0 represents the active, unacknowledged fault. Acknowledged faults are stored at indices 1–64, with the most recent fault at index 1 and the old-est fault at index 63.</td></tr>
<tr><td>950</td><td>Scaling of the fault buffer</td><td>Array[2] Unsigned16</td><td>The parameter specifies the structure of the fault buffer. Subindex 0 indicates the number of fault situations, and subindex 1 indi-cates the number of fault messages per fault situation. The para-meter is read-only.</td></tr>
<tr><td>964</td><td>Drive unit identification</td><td>Array[n] Unsigned16</td><td>An array is structured in the following way (index meaning):<br>• 0 = Manufacturer code (0x0080)<br>• 1 = Drive Unit Type – PROFINET device ID<br>• 2 = Control Card Software version – XXXYd (XX – major revision, YY – minor revision)<br>• 3 = Firmware date (year) – YYYYd<br>• 4 = Firmware date (day/month) – DDMMd<br>• 5 = Number of Drive Objects – Number of drive axes</td></tr>
<tr><td>965</td><td>Profile identification number</td><td>OctetString2</td><td>2 bytes to identify the profile that is used. 1st – profile number; PROFIdrive (3d). 2nd – profile version number; 4.2 (42d).</td></tr>
<tr><td>972</td><td>Drive reset</td><td>Unsigned16</td><td>Write a value of 1 to initiate a power-on reset. After the reset is complete, the parameter automatically resets to 0.</td></tr>
</table>
</div>

<span id="page-42"></span>

**Table 26: Supported PROFIdrive PNUs -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PNU</strong></th><th><strong>Significance</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>974</td><td>Base mode parameter access service identification</td><td>Array[n] Unsigned16</td><td>Describes the features of the Base Mode Parameter Access service. The array indices have the following meanings:<br>0 = Maximum block length<br>Specifies the maximum supported length, in bytes, of the parame-ter request and response blocks. The value is determined by the capabilities of the parameter manager. Limitations imposed by the communication system should be included unless the communi-cation system is outside the scope of the DO parameter manager. 1 = Maximum number of parameter requests per multi-parameter request<br>Specifies the maximum number of parameter requests that can be included in a multi-parameter request.<br>• 0 = Reserved.<br>• 1 = The parameter manager does not support the multi-parameter access service.<br>• &gt;1 = Maximum number of parameter requests supported in a multi-parameter request.<br>2 = Maximum latency per request (n × 10 ms)<br>Specifies the maximum time between a parameter request and its response, excluding the transmission time on the communication line, under worst-case conditions. The maximum latency is calcu-lated by multiplying the value of this subindex by 10 ms.<br>A value of 0 indicates that no maximum latency is specified. For a multi-parameter request, the specified maximum latency also in-cludes the additional processing time required for the maximum supported number of parameter requests.</td></tr>
<tr><td>975</td><td>Drive object identification</td><td>Array[n] Unsigned16</td><td>An array is structured in the following way (index meaning):<br>• 0 = Manufacturer code (0x0080)<br>• 1 = Drive object type module ID<br>• 2 = Application software version – XXXYd (XX – major revision, YY – minor revision)<br>• 3 = Firmware date (year) – YYYYd<br>• 4 = Firmware date (day/month) – DDMMd<br>• 5 = Drive Object Type Class – Axis<br>• 6 = Drive Object Subclass 1 – Application Class<br>• 7 = Drive Object ID</td></tr>
<tr><td>976</td><td>Load device parameter set</td><td>Unsigned16</td><td>The following values are supported for this PNU:<br>• 1 = Restore all Drive Unit parameters to their factory default settings.<br>• 2 = Restore application parameters to their default values only.<br>• 3 = Restore communication parameters to their default values only.<br>• 4 = Restore all stored data to its default values.<br>After the selected operation is complete, the parameter automati-cally resets to 0.</td></tr>
</table>
</div>

![](_img/p0042-03.png){width=701px}

<span id="page-43"></span>

**Table 26: Supported PROFIdrive PNUs -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PNU</strong></th><th><strong>Significance</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>977</td><td>Transfer to non-volatile memory (global)</td><td>Unsigned16</td><td>Write a value of 1 to save the complete parameter set to non-volatile memory. After the save operation is complete, the para-meter automatically resets to 0.</td></tr>
<tr><td>980–989</td><td>Number list of defined parame-ters</td><td>Array[n] Unsigned16</td><td>980: List of all implemented parameter numbers in ascending or-der. Parameter numbers 980–989 are not included. The value 0 in-dicates the end of the list.<br>981–989: Not used. The length of each parameter is 1. The value 0 indicates an empty list.</td></tr>
<tr><td>60000</td><td>Velocity reference value</td><td>Float32</td><td>Defines the 100% reference speed for normalized N2/N4 speed setpoint and actual-value signals.</td></tr>
</table>
</div>

**Table 27: Table 27: Supported PROFIdrive PNUs for PROFINET Communication**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PNU</strong></th><th><strong>Significance</strong></th><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>61000</td><td>NameOfStation (read only)</td><td>OctetString[240] without null termination</td><td>Indicates the station name of the device's PROFINET network in-terface.</td></tr>
<tr><td>61001</td><td>IpOfStation (read only)</td><td>OctetString[4]</td><td>Indicates the IP address assigned to the device's PROFINET net-work interface.</td></tr>
<tr><td>61002</td><td>MacOfStation (read only)</td><td>OctetString[6]</td><td>Indicates the MAC address of the device's PROFINET network in-terface.</td></tr>
<tr><td>61003</td><td>DefaultGatewayOfSta-tion (read only)</td><td>OctetString[4]</td><td>Indicates the default gateway address assigned to the device's PROFINET network interface.</td></tr>
<tr><td>61004</td><td>SubnetMaskOfStation (read only)</td><td>OctetString[4]</td><td>Indicates the subnet mask assigned to the device's PROFINET net-work interface.</td></tr>
</table>
</div>

<span id="page-44"></span>
