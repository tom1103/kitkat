# 5 Parameter Access

## 5.1 Overview

iC7 series supports access to parameters via Base Mode Parameter Access. The data mechanism transmits requests and replies acyclically. The requests and replies are transmitted by the Acyclic Data Exchange mechanism.

For detailed instructions on how to access parameters, refer to the documentation provided by the PLC manufacturer.

## 5.2 Parameter Access Handling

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

## 5.3 PROFIdrive Parameter Numbers

PROFIdrive specifies a list of standard PNUs and maps them to the areas defined in Table 26. For more details on PROFIdrive PNUs, refer to the latest version of the PROFIdrive standard.

The iC7 series supports all mandatory PNU objects and some optional and the device-specific parameter access range. The PROFIdrive parameters are not accessible via MyDrive® Insight or the control panel.

**Table 26: Supported PNUs**

|**PNU**|**Description**|
|---|---|
|922|Telegram selection|
|923|List of all parameters for signals|
|944|Fault message counter|
|947|Fault number|
|950|Scaling of the fault buffer|

<span id="page-41"></span>

**Table 26: Supported PNUs -** (continued)

|**PNU**|**Description**|
|---|---|
|964|Drive unit identification|
|965|Profile identification number|
|972|Drive reset|
|974|Base mode parameter access service identification|
|975|Drive object identification|
|976|Load device parameter set|
|977|Transfer in non-volatile memory (global)|
|980–989|Number list of defined parameters|
|60000|Velocity reference value|
|61000|NameOfStation (read only)|
|61001|IpOfStation (read only)|
|61002|MacOfStation (read only)|
|61003|DefaultGatewayOfStation (read only)|
|61004|SubnetMaskOfStation (read only)|

<span id="page-42"></span>
