# 5 Parameter Access

## 5.1 Parameter Access in General

In an automated system, frequency converter parameters can be accessed either from the process controller (that is, PLC), or from various kinds of HMI equipment.

#### Parameter access from controllers and HMI

Parameters are located in 4 separate set-ups. Parameter access in the frequency converter is performed via several separated parameter channels. Use the separated channels individually to access a certain parameter set-up. Select the wanted set-up in parameter 0-11 Edit Set-up or parameter 9-70 Edit Set-up.

Using the above-mentioned mechanism allows reading or writing to and from parameters in a certain set-up from a master class 1, for example a PLC. It is also possible to access parameters simultaneously in a different set-up from a master class 2, for example a PC tool, without interfering with the set-up selection for the programming sources.

### 5.1.2 Read/Write in Double Word Format

The special request IDs 0X51 (read) and 0X52 (write) allow reading and writing to all parameters containing numeric values in a general format of double word. The value element must be right-aligned and unused MSBs filled with zeros.

> Example: Read of a parameter of type U8 is transmitted as **5 5** 00 00 00 xx, where xx is the value to be transmitted. The data type signaled by the telegram is 43h (dword).

### 5.1.3 PROFIBUS DP-V1

The acyclic DP-V1 transmission allows reading and writing parameter values, as well as reading a number of descriptive attributes for each parameter. Access to parameters via DP-V1 is described in chapter 5.2 DP-V1 Parameter Access.

Parameters can be accessed via:

- LCP.

### 5.1.4 PROFIBUS DP V0/PCV Channel

- FC Protocol on RS485 or USB.

- Cyclic data access on DP-V0 (PCV Channel).

- PROFIBUS master class 1.

- PROFIBUS master class 2 (3 connections possible).

**NOTICE**

**Although the parameter channels are separated, data conflict can occur when writing to parameters from an HMI unit into a set-up actively in use by the frequency converter or the process controller (for example a PLC).**

### 5.1.1 Data Store

Parameters write via the PCV channel (DP V0) is stored in RAM only. If data has to be stored in non-volatile memory, use parameter 9-71 Profibus Save Data Values for storing 1 or more set-ups.

Using DP-V1 access, store parameters either in RAM or non-volatile memory by selecting a specific write-request command. At any time, store non-stored data in nonvolatile memory by activating parameter 9-71 Profibus Save Data Values.

Parameter access via the PCV channel is performed using PROFIBUS DP V0 cyclic data exchange, where the PCV channel is part of the PPOs described in chapter 4.1 PPO Types. Using the PCV channel, it is possible to read and write parameter values, as well as read a number of descriptive attributes for each parameter. The functionality of the PCV channel is described in chapter 5.3 PCV Parameter Access.

**NOTICE**

**Object and data types common to both DP-V1 and PCV parameter access are listed in chapter 5 Parameter Access.**

## 5.2 DP-V1 Parameter Access

This section is useful for the developer with some experience in:

- PLC programs with PROFIBUS master class 1 functionality.

- PC applications with PROFIBUS master class 2 functionality.

For more detailed instructions in use of the DP-V1 function, refer to the PROFIBUS master manual from the PLC supplier.

<span id="page-28"></span>

### 5.2.1 PROFIBUS DP-V1 Introduction

The PROFIBUS DP extension DP-V1 offers acyclic communication in addition to the cyclic data communication of DP V0. This feature is possible using a DP master class 1 (for example, PLC), as well as a DP master class 2 (for example PC Tool).

Cyclic communication means that data transfer takes place continuously with a certain refresh rate. This function is the known DP V0 function normally used for quick updates of I/O process data.

Acyclic communication is a one-off data transfer event, used for read/write from and to parameters from process controllers, PC-based tools, or monitoring systems.

### 5.2.2 Features of a Master Class 1 Connection

- Cyclic data exchange (DP-V0).

- Acyclic read/write from and to parameters.

A master class 1 is used as the process controller (either PLC or PC-based), responsible for commands, speed reference, status of the application, and so on. The master class 1 acyclic connection can be used for general parameter access in the slaves. However, the acyclic connection is fixed and cannot be changed during operation.

### 5.2.3 Features of a Master Class 2 Connection

- Initiate/abort acyclic connection.

- Acyclic read/write from and to parameters.

The master class 2 acyclic connection is typically used for configuration or commissioning tools for easy access to each parameter in any slave in the system. The acyclic connection can be dynamically established (initiated) or removed (aborted) even when a master class 1 is active on the network.

### 5.2.4 Services Overview

![](_img/p0028-16.png){width=313px}

**Table 5.1 Services Overview**

### 5.2.5 Principle of Data Exchange by PROFIBUS DP-V1

In a DP cycle, the master class 1 (MC1) first updates the cyclic process data for all slaves in the system. The MC1 then sends 1 acyclic message to 1 slave. If a master class 2 (MC2) is connected, the MC1 hands over the bus rights to MC2. MC2 is then allowed to send 1 acyclic message to 1 slave. The token is then handed back to the MC1, and a new DP cycle begins.

![](_img/p0028-20.png){width=307px}

**Illustration 5.1 DP Cycle**

- MC: Master class.

- C1...Cn: Cyclic data.

- AC1: Acyclic data master class 1.

- AC2: Acyclic data master class 2.

PROFIBUS DP services are activated via specific service access points (SAP). Table 5.2 shows the SAP specified for acyclic communication.

<span id="page-29"></span>

|**Master**<br>**SAP**|**Slave SAP**|**Description**|
|---|---|---|
|50 (32H)|49 (31H)|Master Class 2: Initiate request|
|50 (32H)|0..48 (0..30H)|Master Class 2: Abort, read, write,<br>data transfer|
|51 (33H)|50, 51 (32H,<br>33H)|Master Class 2: Alarm|
|51 (33H)|51 (33H)|Master Class 2: Read, write|

**Table 5.2 Service Access Points (SAP)**

### 5.2.6 DP-V1 Features for Parameter Access

This section describes how to use DP-V1 for accessing frequency converter parameters.

The standard PROFIBUS DP-V1 read and write services are not sufficient for accessing the many parameters and attributes in the frequency converter. For this reason, the PROFIdrive parameter channel is defined. Using this parameter read/write is performed by addressing a single DP-V1 object in the frequency converter as shown in the example, Table 5.3.

For a detailed description of the DP-V1 command handling, refer to the PROFIBUS DP-V1 Design Guide.

#### Example

Slot=0 Index=47

![](_img/p0029-11.png){width=313px}

### 5.2.7 DP-V1 Read/Write Services

Table 5.4 shows the content of the DP-V1 command/ response headers and their possible attributes.

|**DU byte **|**Value**|**Meaning**|**Specified**|
|---|---|---|---|
|0|Function<br>number<br>0x48|Idle REQ, RES|–|
||0x51|Data transport<br>REQ, RES|–|
||0x56|Resource manager<br>REQ|–|
||0x57|Initiate REQ, RES|–|
||0x58|Abort REQ|–|
||0x5C|Alarm REQ, RES|–|
||0x5E|Read REQ, RES|–|
||0x5F|Write REQ, RES|–|
||0xD1|Data transport<br>negative response|–|
||0xD7|Initiate negative<br>response|–|
||0xDC|Alarm negative<br>response|–|
||0xDE|Read negative<br>response|–|
||0xDF|Write negative<br>response|–|
|1|Always zero|Slot number|DP-V1|
|2|47|Index|DP-V1|
|3|xx|Data length|DP-V1|
|4..n||User data|PNO drive profile<br>V3.0|

**Table 5.4 DP-V1 Command/Response Headers**

### 5.2.8 DP-V1 Acyclic Parameter Channel

**Table 5.3 General Structure for Telegram**

Use the DP-V1 command/response part for the standard DP-V1 read/write on slot 0, index 47 data block.

Use the PROFIdrive V3 parameter channel to access specific parameter data in the frequency converter.

Use the PROFIdrive parameter channel for read and write access to parameter values and attributes.

- Parameter values of simple variable, array, and visible string.

- Parameter description elements such as type and minimum/maximum value.

- Descriptive text for parameter values.

- Access to multiple parameters in 1 telegram is also possible.

Table 5.5 shows the structure of the PROFIdrive parameter channel.

<span id="page-30"></span>

PROFIBUS DP-V1 telegram for read/write from or to a frequency converter parameter:

The DP-V1 parameter response telegram consists of 2 data blocks:

- A response header, which indicates:

|**PROFIBUS**|**Data**|**unit**|||||**PROFIBUS**|
|---|---|---|---|---|---|---|---|
|**telegram**|**DP-V**|**1**|||**PROFIdrive**|**V3.0**|**telegram**|
|**header**|**comm**|**and/**|**respo**|**nse**|**parameter**||**trailer**|
||||||**channel**|||
||DU<br>0|DU<br>1|DU<br>2|DU<br>3|Req./Res.<br>Header|Data||

**Table 5.5 Structure of the PROFIdrive Parameter Channel**

Table 5.6 shows the principle structure of the PROFIdrive parameter channel.

The DP-V1 parameter request telegram consists of 3 data blocks:

- A request header, which defines the request (read or write), and the number of parameters to access. The master sets the request reference, and uses this information to evaluate the response.

- An address field where all addressing attributes of the wanted parameters are defined.

- A data field where all parameter data values is placed.

|**DP-V1**|**Parameter request**|**Byte number**|
|---|---|---|
|Request|Request reference|0|
|header|Request ID|1|
||Axis|2|
|Address field|Number of parameters|3|
||Attribute|4|
||Number of elements|5|
||Parameter number|6|
|||7|
||Sub index|8|
|||9|
||n'th parameter number|4+6*(n-1)|
|||...|
|Data field|Data format|4+6*n|
||Number of values|(4+6*n)+1|
||Values|(4+6*n)+2|
||n'th data value|...|

**Table 5.6 Principle Structure of the PROFIdrive Parameter Channel**

   - If the request is performed without errors (response ID).

   - The number of parameters.

   - The request reference set by the master within the corresponding request.

- A data field, where the requested data are placed. If 1 or more internal requests have failed, a fault code is placed instead of the data values.

|**DP-V1**|**Parameter response**|**Byte**<br>**number**|
|---|---|---|
|Response header|Request reference mirrored|0|
||Response ID|1|
||Axis mirrored|2|
|Parameter values|Number of parameters|3|
||Format|4|
||Number of values|5|
||Values of error values|6|
||n'th parameter value|...|

**Table 5.7 DP-V1 Parameter Response Telegram**

As the response telegram does not include parameter addressing information, the master must identify the structure of the response data from the request telegram.

### 5.2.9 Request/Response Attributes

Table 5.8 contains an overview of the possible attributes of the PROFIdrive parameter channel.

|**Field**|**Data**<br>**type**<sup>**1)**</sup>|**Values**||**Remark**|
|---|---|---|---|---|
|Request<br>reference|U8|0x01–0xFF|–|–|
|Request ID|U8|0x01|Request<br>parameter value|Identification<br>of read or|
|||0x02|Change<br>parameter value|write request|
|||0x42|Change<br>parameter non-<br>volatile||
|||0x51|Request<br>parameter value<br>double word||
|||0x52|Change<br>parameter value<br>double word||

<span id="page-31"></span>

|**Field**|**Data**<br>**type**<sup>**1)**</sup>|**Values**||**Remark**|
|---|---|---|---|---|
|Response|U8|0x01|Request|Identification|
|ID|||parameter (+)<br>Positive|of the<br>response|
|||0x02|Change<br>parameter (+)<br>Positive||
|||0x81|Request<br>parameter (-)<br>Negative||
|||0x82|Change<br>parameter (-)<br>Negative||
|Axis|U8|0x00–0xFF|Number (always<br>0)|–|
|Number of<br>parameters|U8|0x01–<br>0x25|–|Limitation:<br>DP-V1<br>telegram<br>length|
|Attribute|U8|0x10|Value|–|
|||0x20|Description|Data<br>description|
|||0x30|Text|–|
|Number of<br>elements|U8|0x01–<br>0xFA|Quantity 1–234|Limitation:<br>DP-V1<br>telegram<br>length|
|Parameter<br>number|U16|0x0001...|Number 1–65535|Parameter<br>number|
|||0xFFFF|–|–|
|Subindex|U16|0x0000|Number 0–65535|Array pointer|
|||0xFFFF|–|–|
|Format|U8|SeeTable 5|.12|–|
|Number of<br>values|U8|0x01–<br>0xEA|Quantity 0–234|Limitation:<br>DP-V1<br>telegram<br>length|
|Error<br>number|U16|0x0000...|Error number|–|

**Table 5.8 Overview: Possible Attributes of the PROFIdrive Parameter Channel**

1) U8 - Unsigned8, U16 - Unsigned16

### 5.2.11 Request ID

|0x01|Request parameter.|
|---|---|
|0x02|Change parameter (data is NOT stored in non-volatile<br>memory, lost at power cycle).|
|0x42|Change parameter non-volatile (data is stored in non-<br>volatile memory).|
|0x51|Request parameter value double word. All parameters are<br>formatted and transferred as double word size, regardless<br>of the actual data type.|
|0x52|Change parameter value double word. All parameters<br>must be formatted and sent as double word size,<br>regardless of data type.|

**Table 5.9 Defined Request Identification**

### 5.2.12 Response ID

The response ID indicates if the read or write request was successfully performed in the frequency converter. If the response is negative, the request is answered as negative (first bit=1), and a fault code is entered per partial response instead of the value.

### 5.2.13 Axis

Set the axis attribute to 0.

### 5.2.14 Number of Parameters

For multi-parameter requests that specify the number of the parameter address and/or parameter value areas. For a single request, the number is 1.

### 5.2.15 Attribute

The attribute determines which data to access. The frequency converter responds to the attributes value (10 H), description (20 H), and text (30 H).

### 5.2.16 Attribute Value (10 H)

The attribute value allows reading or writing of parameter values.

### 5.2.10 Request Reference

Unique identification of request/response pair for the master. The master changes the request reference with each new request. The slave mirrors the request reference in the response.

<span id="page-32"></span>

### 5.2.17 Attribute Description (20 H)

The attribute description allows access to the parameter description. It is possible to read out 1 single description element, or all elements for 1 parameter in 1 telegram. Table 5.10 provides an overview of the existing parameter description, which exists for each parameter in the frequency converter.

|**Subindex **|**Description**|**Data type**|
|---|---|---|
|1|Identifier ID|V2|
|2|Number of array<br>elements or length or<br>string|U16|
|3|Standardization factor|Float|
|4|Variable attribute|Octet string 2|
|5|Reserved|Octet string 4|
|6|Name|Visible string 16|
|7|Lower limit|Octet string 4|
|8|Upper limit|Octet string 4|
|9|Reserved|Octet string 2|
|10|ID extension|V2|
|11|PCD reference parameter|U16|
|12|PCD normalization|V2|
|0|Complete description|Octet string 46|

**Table 5.10 Parameter Description Elements (all Elements are Read-only)**

Table 5.11 explains each description element.

#### Standardization factor

Conversion factor for scaling a given parameter value to standard SI units.

For example, if the given value is in mV, the standardization factor is 1000, which converts the given value to V. The standardization factor is in float format.

#### Variable attribute

Consists of 2 bytes. The first byte contains the variable index, which defines the physical unit of the parameter (for example A, V).

The second byte is the conversion index, which is a scaling factor for the parameter. All parameters accessible by PROFIBUS are organized and transmitted as real numbers. The conversion index defines a factor for conversion of the actual value to a standard physical unit. A conversion index of -1 means that the actual value must be divided by 10 to become a standard physical unit, for example V.

#### Name

Contains the parameter name, limited to 16 characters, for example language for parameter 0-01 Language. This text is available in the language selected in parameter 0-01 Language.

#### Lower limit

Contains the minimum value of the parameter. Format is 32 bit signed.

#### Upper limit

Contains the maximum value of the parameter. Format is 32 bit signed.

#### ID extension

Not supported.

#### Identifier ID

|**Bit**|**Description**|
|---|---|
|15|Reserved.|
|14|Array.|
|13|Parameter value can be reset only.|
|12|Parameter has been changed from factory setting.|
|11|Reserved.|
|10|Additional text array available.|
|9|Parameter is read-only.|
|8|Standardization factor and variable attribute not<br>relevant.|
|0–7|Data type.|

**Table 5.11 Extra Characteristics of a Parameter**

#### Number of array elements

- Contains the number of array elements, if the parameter is an array.

- Contains the string length, if the parameter value is a string.

- Contains a 0 if the parameter is neither.

#### PCD reference parameter

Process data may be scaled by a parameter, for example the maximum reference of 0x4000 (in %) depends on the setting of parameter X.

To enable the master to calculate the real value of the process data, it has to know the value of parameter X. Therefore the process data must deliver a reference to parameter X.

#### Field PCD normalization

The field PCD normalization must express the value that shows the 100%. Thus, the normalization delivered back must be the set bit 15 and a value of 0xe (14, 2<sup>14</sup> =0x4000), and the result must be 0x800e.

#### Complete description

Returns the complete parameter description with the fields 1–12 in order. Length=46 byte.

### 5.2.18 Attribute Text (30 H)

For some frequency converter parameters, a descriptive text is available, which can be read using this attribute. A bit set in the identifier (ID) parameter description element indicates the availability of a text description for a parameter. The description element can be read out by the

<span id="page-33"></span>

description attribute (20 H) subindex=1. If bit 10 is set, a descriptive text exists for each value of the parameter. As an example, parameter 0-01 Language has settings 0–5. For each of these values, a specific text exists: 0=English, 2=Deutsch, and so on.

### 5.2.19 Format

Specifies the format type for each parameter (word, byte, and so on), see Table 5.12.

### 5.2.20 Supported Data types

|**Value**|**Data type**|
|---|---|
|3|Integer16|
|4|Integer32|
|5|Unsigned8|
|6|Unsigned16|
|7|Unsigned32|
|9|Visible string|
|10|Octet string (byte string)|
|33|N2 (standardised value)|
|35|V2 (bit sequence)|
|44|Error|
|54|Time difference without date indication|

**Table 5.12 Supported Data Types**

### 5.2.21 Value

The value field contains the parameter value of the request. When the response is negative, the field contains a corresponding fault code. If the values consist of an odd number of bytes, a 0-byte is appended to maintain the word structure of the telegrams.

For a positive partial response, the parameter value field contains the following attributes:

- Format = Data type or byte, word, double word.

- Number of values = Actual number of values.

- Value = Parameter value.

For a negative partial response, the parameter value field contains the following:

### 5.2.22 Fault Codes for Drive Profile V 3.0

When the parameter request is invalid, the frequency converter returns a corresponding fault code. Table 5.13 lists the full range of fault codes.

|**Fault**<br>**code**|**Description**|**More Info**|
|---|---|---|
|0x00|Unknown parameter.|0|
|0x01|Parameter is read-only.|Subindex|
|0x02|Value out of range due to maximum/<br>minimum value.|Subindex|
|0x03|Wrong subindex.|Subindex|
|0x04|Parameter is no array.|0|
|0x05|Wrong data type (wrong data length).|0|
|0x06|This parameter may not be set, only reset.|Subindex|
|0x07|Descriptive element is read-only.|Subindex|
|0x09|No description available (only value).|0|
|0x0b|Process control not possible.|0|
|0x0f|No text array available (only value).|0|
|0x11|Not possible in current state.|0|
|0x14|Value out of range due to frequency<br>converter state/configuration.|Subindex|
|0x15|Reply too long (more than 240 bytes).|0|
|0x16|Wrong parameter address (unknown or<br>unsupported value for attribute, element,<br>parameter number, or subindex, or illegal<br>combination).|0|
|0x17|Illegal format (for writing).|0|
|0x18|Value amount not consistent.|0|
|0x65|Wrong axis: Action not possible with this<br>axis.|–|
|0x66|Unknown service request.|–|
|0x67|This service is not possible with multi-<br>parameter access.|–|
|0x68|Parameter value cannot be read from bus.|–|

**Table 5.13 Fault Codes for DP-V1 Parameter Requests**

## 5.3 PCV Parameter Access

The PROFINET cyclic data exchange performs parameter access via the PCV channel. The PCV channel forms part of the PPOs described in chapter 4 Control.

- Format = Error (44H).

- Number of values = 1.

- Value = Error value = Error number.

Use the PCV channel to read and write parameter values, and read status for descriptive attributes of each parameter.

### 5.3.1 PCA Handling

The PCA part of PPO types 1, 2, and 5 performs several tasks. Using PCA, the master controls and supervises parameters and requests a response from the slave. Then the slave responds to a request from the master. Requests and responses are a handshake procedure and cannot be

<span id="page-34"></span>

batched. Therefore, when the master sends out a read/ write request, it must wait for the response before it sends a new request. The request or response data value is limited to maximum 4 bytes (see RC characteristics in Table 5.14), which implies that text strings are not transferable. For further information, see chapter 7 Application Examples.

### 5.3.2 PCA - Parameter Characteristics

![](_img/p0034-05.png){width=313px}

**Table 5.14 PCA - Parameter Characteristics**

- RC: Request/response characteristics (range 0–15).

- SMP: Spontaneous message (not supported).

- PNU: Parameter no. (range 1–1999).

### 5.3.3 Request/Response Handling

The RC portion of the PCA word defines:

- The requests issued from the master to the slave.

- Other portions of the PCV involved:

   - PVA: The PVA portion transmits wordsize parameter values in bytes 7 and 8, while long word size values require bytes 5–8 (32 bits).

   - IND: When the response/request contains array elements, the IND carries the array subindex. When parameter descriptions are involved, the IND holds the record subindex of the parameter description.

### 5.3.4 RC Content

#### Request

The content of the RC portion of the PCA word for a request is listed in Table 5.15.

|**Request**|**Function**|
|---|---|
|0|No request.|
|1|Request parameter value.|
|2|Change parameter value (word).|
|3|Change parameter value (long word).|
|4|Request description element.|
|5|Change description element.|
|6|Request parameter value (array).|
|7|Change parameter value (array word).|
|8|Change parameter value (array long word).|
|9|Request number of array elements.|
|10–15|Not used.|

#### Response

When the slave rejects a request from the master, the RC word in the PPO-read indicates the rejection by assuming the value 7. Bytes 7 and 8 in the PVA element carry the fault number.

The content of the RC portion of the PCA word for a response is listed in Table 5.16.

|**Response**|**Function**|
|---|---|
|0|No response.|
|1|Transfer parameter value (word).|
|2|Transfer parameter value (long word).|
|3|Transfer description element.|
|4|Transfer parameter value (array word).|
|5|Transfer parameter value (array long word).|
|6|Transfer number of array elements.|
|7|Request rejected (including fault number, see<br>Table 5.17).|
|8|Not serviceable by PCV interface.|
|9|Not used.|
|10|Not used.|
|11|Not used.|
|12|Not used.|
|13–15|Not used.|

**Table 5.16 Response**

|**Fault**<br>**number**|**Interpretation**|
|---|---|
|0|Illegal PNU.|
|1|Parameter value cannot be changed.|
|2|Upper or lower limit exceeded.|
|3|Subindex corrupted.|
|4|No array.|
|5|Data type false.|
|6|Cannot be set by user (reset only).|
|7|Description element cannot be changed.|
|8|IR required PPO-write not available.|
|9|Description data not available.|
|10|Access group.|
|11|No parameter write access.|
|12|Key word missing.|
|13|Text in cyclic transmission not readable.|
|14|Name in cyclic transmission not readable.|
|15|Text array not available.|
|16|PPO-write missing.|
|17|Request temporarily rejected.|
|18|Other fault.|
|19|Data in cyclic transmission not readable.|
|130|There is no bus access to the parameter called.|
|131|Data change is not possible because factory set-up is<br>selected.|

**Table 5.17 Fault Numbers**

**Table 5.15 Request**

<span id="page-35"></span>

### 5.3.5 Example

#### This example shows

- How to use PPO type 1 to change the ramp-up time to 10 s in parameter 3-41 Ramp 1 Ramp Up Time.

- How to command a start and speed reference of 50%.

Frequency converter parameter settings:

- Parameter 8-50 Coasting Select: [1] Bus. Parameter 8-10 Control Word Profile: [1] PROFIdrive profile.

These values are for bytes 9 and 10 in chapter 5.3.5 Example. Quick stop: 0000 0100 0110 1111=046F hex. Stop: 0000 0100 0011 1111=043F hex.

## 5.4 PROFIBUS DP Parameter and Data Type

### 5.4.1 Parameter Description

PROFIBUS DP has a number of description attributes. Read/ write on parameter description is performed in the PCV part using the RC commands 4 and 5, and the subindex of the wanted description element. **5 5**

#### 5.3.5.1 PCV

#### PCA parameter characteristics

PCA part (byte 1–2).

The RC part tells what the PCV part must be used for. The functions available are listed in chapter 5.3.1 PCA Handling.

When a parameter is changed, select value 2 or 3. In this example, 3 is selected because parameter 3-41 Ramp 1 Ramp Up Time covers a long word (32 bits). Parameter 3-41 Ramp 1 Ramp Up Time = 155 hex: In this example, bytes 1 and 2 are set to 3155. See the values for bytes 1 and 2 in chapter 5.3.5 Example.

#### IND (bytes 3–4)

Used when reading/changing parameters with subindex, for example parameter 9-15 PCD Write Configuration. In the example, bytes 3 and 4 are set to 00 hex. See the values for bytes 3 and 4 in chapter 5.3.5 Example.

#### PVA (bytes 5–8)

Change the data value of parameter 3-41 Ramp 1 Ramp Up Time to 10.00 s. The value transmitted must be 1000, because the conversion index for parameter 3-41 Ramp 1 Ramp Up Time is 2. Therefore, the value received by the frequency converter is divided by 100, such that the frequency converter perceives 1000 as 10.00. Bytes 5–8 = 1000 = 03E8 hex. See chapter 5.4 PROFIBUS DP Parameter and Data Type. See the values for bytes 5–8 in chapter 5.3.5 Example.

#### 5.3.5.2 PCD

Control word (CTW) according to PROFIdrive profile: Control words consist of 16 bits. The meaning of each bit is explained in chapter 4.4.1 Control Word According to PROFIdrive Profile (CTW) and chapter 4.4.2 Status Word According to PROFIdrive Profile (STW). The following bit pattern sets all necessary start commands: 0000 0100 0111 1111=047F hex.<sup>1)</sup> 0000 0100 0111 1110=047E hex.<sup>1)</sup> 0000 0100 0111 1111=047F hex.

- 1) For restart after power-up:

   - Set bits 1 and 2 of the CTW to 1.

   - Toggle bit 0 0–1.

<span id="page-36"></span>

### 5.4.2 Size Attribute

### 5.4.3 Object and Data Types Supported

Find the size index and the conversion index for each parameter from the parameter list in the respective operating instructions. See also size and conversion indices in Table 5.18.

|**Data type**|**Short name**|**Description**|
|---|---|---|
|3|I2|Integer 16|
|4|I4|Integer 32|
|5|–|Unsigned 8|
|6|O2|Unsigned 16|
|7|O4|Unsigned 32|
|9|–|Visible string|
|10|–|Byte string|
|33|N2|Standardized value (16 bit)|
|35|V2|Bit sequence|
|54|–|Time difference without date<br>indication|

|**Physical**|**Size**|**SI unit name**|**SI unit**|**Conver-**|**Conver-**|7|O4<br>Unsigned|
|---|---|---|---|---|---|---|---|
|**quantity**|**index**||**symbol**|**sion**|**sion**|9|–<br>Visible stri|
|||||**index**|**factor**|10|–<br>Byte strin|
||0|No dimension||||33|N2<br>Standardiz|
|||Second|s|0<br>|1<br>|35|V2<br>Bit sequen|
|||||-1<br>|0.1<br>|54|–<br>Time diffe|
|||||-2|0.01||indication|
|Time|4|Millisecond|ms|-3|0.001|||
|||Minute<br>Hour|min<br>h|70<br>74|60<br>3600|**Table 5.19**|**Supported Data Types**|
|||Day|d|77|86400|5.4.4 Sta|ndardized Value|
|||Watt hour|Wh|0|1|||
|Energy|8|Kilowatt hour<br>Megawatt hour|kWh<br>MWh|3<br>6|1000<br>10<sup>6</sup>|The frequen<br>converter in|cy reference value transmits t<br>the form of a 16-bit word. Th|
|||Milliwatt|mW|-3|0.001|in integers|(0–32767). The value 16384 (4|
|Power|9|Watt<br>Kilowatt<br>Megawatt|W<br>kW<br>MW|0<br>3<br>6|1<br>1000<br>10<sup>6</sup>|correspond<br>the aid of t<br>0%=0 (0h),|s to 100%. Negative numbers<br>he 2s complement.<br>100%=2<sup>14</sup>(4000 h)|
|Rotation|11|Rotation per|RPM|67|1|||
|||minute||||Data type|N2|
|||Newton meter|Nm|0|1|Range|-200% to +200%|
|Torque|16|Kilo newton<br>meter|kNm|3|1000|Resolution<br>|2<sup>-14</sup>=0.0061%<br>|
|Tempera-|17|Degree celsius|ºC|0|1|Length|2 bytes|
|ture||||||**Table 5.20**|**N2 Data Type**|
|||Millivolt|mV|-3|0.001|||
|Voltage|21|Volt<br>Kilovolt|V<br>kV|0<br>3|1<br>1000|Msb is the i        i|first bit after the sign bit in th i|
|||Milliampere|mA|-3|0.001|**•**<br>Si|gn bit = 0 = positive number.|
|Current|22|Ampere<br>Kilo ampere|A<br>kA|0<br>3|1<br>1000|<br>**•**<br>Si|<br>gn bit = 1 = negative number.|
|||Milliohm|mΩ|-3|0.001|**Bit**|**Byte 1**<br>**Byte**|
|Resistance|23|Ohm|Ω|0|1|**8**|SIGN<br>2<sup>7</sup>|
|||Kiloohm|kΩ|3|1000|**7**|<sup>14</sup><br><sup>6</sup>|
|Ratio|24|Percent|%|0|1|**6**|2<br>2<br><sup>13</sup><br><sup>5</sup>|
|Relative|27|Percent|%|0|1||2<br>2|
|change||||||**5**|2<sup>12</sup><br>24|
|||Hertz|Hz|0|1|**4**|2<sup>11</sup><br>2<sup>3</sup>|
|||Kilohertz|kHz|3|1000|**3**|2<sup>10</sup><br>2<sup>2</sup>|
|Frequency|28|Megahertz|MHz|6|10<sup>6</sup>|**2**|2<sup>9</sup><br>2<sup>1</sup>|
|||Gigahertz|GHz|9|10<sup>9</sup>|**1**|2<br>2<sup>0</sup>|

The frequency reference value transmits to the frequency converter in the form of a 16-bit word. The value transmits in integers (0–32767). The value 16384 (4000 hex) corresponds to 100%. Negative numbers are formed with the aid of the 2s complement. 0%=0 (0h), 100%=2<sup>14</sup> (4000 h)

Msb is the first bit after the sign bit in the first byte.

|**Bit**|**Byte 1**|**Byte 2**|
|---|---|---|
|**8**|SIGN|2<sup>7</sup>|
|**7**|2<sup>14</sup>|2<sup>6</sup>|
|**6**|2<sup>13</sup>|2<sup>5</sup>|
|**5**|2<sup>12</sup>|24|
|**4**|2<sup>11</sup>|2<sup>3</sup>|
|**3**|2<sup>10</sup>|2<sup>2</sup>|
|**2**|2<sup>9</sup>|2<sup>1</sup>|
|**1**|2|2<sup>0</sup>|

**Table 5.18 Size Index and Conversion Index**

**Table 5.21 Notation is 2s Complement**

<span id="page-37"></span>

#### Bit sequence

16 boolean values for control and presentation of user functions.

|**Bit**|**Byte 1**|**Byte 2**|
|---|---|---|
|**8**|15|7|
|**7**|14|6|
|**6**|13|5|
|**5**|12|4|
|**4**|11|3|
|**3**|10|2|
|**2**|9|1|
|**1**|8|0|

**Table 5.22 Notation is Binary**

<span id="page-38"></span>
