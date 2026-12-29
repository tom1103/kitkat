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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Master SAP</strong></th><th><strong>Slave SAP</strong></th><th><strong>Description</strong></th></tr>
<tr><td>50 (32H)</td><td>49 (31H)</td><td>Master Class 2: Initiate request</td></tr>
<tr><td>50 (32H)</td><td>0..48 (0..30H)</td><td>Master Class 2: Abort, read, write, data transfer</td></tr>
<tr><td>51 (33H)</td><td>50, 51 (32H, 33H)</td><td>Master Class 2: Alarm</td></tr>
<tr><td>51 (33H)</td><td>51 (33H)</td><td>Master Class 2: Read, write</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>DU byte</strong></th><th><strong>Value</strong></th><th><strong>Meaning</strong></th><th><strong>Speciﬁed</strong></th></tr>
<tr><td rowspan="13">0</td><td>Function number 0x48</td><td>Idle REQ, RES</td><td>–</td></tr>
<tr><td>0x51</td><td>Data transport REQ, RES</td><td>–</td></tr>
<tr><td>0x56</td><td>Resource manager REQ</td><td>–</td></tr>
<tr><td>0x57</td><td>Initiate REQ, RES</td><td>–</td></tr>
<tr><td>0x58</td><td>Abort REQ</td><td>–</td></tr>
<tr><td>0x5C</td><td>Alarm REQ, RES</td><td>–</td></tr>
<tr><td>0x5E</td><td>Read REQ, RES</td><td>–</td></tr>
<tr><td>0x5F</td><td>Write REQ, RES</td><td>–</td></tr>
<tr><td>0xD1</td><td>Data transport negative response</td><td>–</td></tr>
<tr><td>0xD7</td><td>Initiate negative response</td><td>–</td></tr>
<tr><td>0xDC</td><td>Alarm negative response</td><td>–</td></tr>
<tr><td>0xDE</td><td>Read negative response</td><td>–</td></tr>
<tr><td>0xDF</td><td>Write negative response</td><td>–</td></tr>
<tr><td>1</td><td>Always zero</td><td>Slot number</td><td>DP-V1</td></tr>
<tr><td>2</td><td>47</td><td>Index</td><td>DP-V1</td></tr>
<tr><td>3</td><td>xx</td><td>Data length</td><td>DP-V1</td></tr>
<tr><td>4..n</td><td></td><td>User data</td><td>PNO drive proﬁle V3.0</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2" colspan="4"><strong>PROFIBUS telegram header</strong></th><th colspan="6"><strong>Data unit</strong></th><th rowspan="2" colspan="2"><strong>PROFIBUS telegram trailer</strong></th></tr>
<tr><td colspan="4"><strong>DP-V1 command/response</strong></td><td colspan="2"><strong>PROFIdrive V3.0 parameter channel</strong></td></tr>
<tr><td></td><td></td><td></td><td></td><td>DU 0</td><td>DU 1</td><td>DU 2</td><td>DU 3</td><td>Req./Res. Header</td><td>Data</td><td></td><td></td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>DP-V1</strong></th><th><strong>Parameter response</strong></th><th><strong>Byte number</strong></th></tr>
<tr><td rowspan="3">Response header</td><td>Request reference mirrored</td><td>0</td></tr>
<tr><td>Response ID</td><td>1</td></tr>
<tr><td>Axis mirrored</td><td>2</td></tr>
<tr><td rowspan="5">Parameter values</td><td>Number of parameters</td><td>3</td></tr>
<tr><td>Format</td><td>4</td></tr>
<tr><td>Number of values</td><td>5</td></tr>
<tr><td>Values of error values</td><td>6</td></tr>
<tr><td>n'th parameter value</td><td>...</td></tr>
</table>
</div>

**Table 5.7 DP-V1 Parameter Response Telegram**

As the response telegram does not include parameter addressing information, the master must identify the structure of the response data from the request telegram.

### 5.2.9 Request/Response Attributes

Table 5.8 contains an overview of the possible attributes of the PROFIdrive parameter channel.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Data type<sup>1)</sup></strong></th><th colspan="2"><strong>Values</strong></th><th><strong>Remark</strong></th></tr>
<tr><td>Request reference</td><td>U8</td><td>0x01–0xFF</td><td>–</td><td>–</td></tr>
<tr><td rowspan="5">Request ID</td><td rowspan="5">U8</td><td>0x01</td><td>Request parameter value</td><td rowspan="5">Identiﬁcation of read or write request</td></tr>
<tr><td>0x02</td><td>Change parameter value</td></tr>
<tr><td>0x42</td><td>Change parameter non-volatile</td></tr>
<tr><td>0x51</td><td>Request parameter value double word</td></tr>
<tr><td>0x52</td><td>Change parameter value double word</td></tr>
</table>
</div>

<span id="page-31"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Data type<sup>1)</sup></strong></th><th colspan="2"><strong>Values</strong></th><th><strong>Remark</strong></th></tr>
<tr><td rowspan="4">Response ID</td><td rowspan="4">U8</td><td>0x01</td><td>Request parameter (+) Positive</td><td rowspan="4">Identiﬁcation of the response</td></tr>
<tr><td>0x02</td><td>Change parameter (+) Positive</td></tr>
<tr><td>0x81</td><td>Request parameter (-) Negative</td></tr>
<tr><td>0x82</td><td>Change parameter (-) Negative</td></tr>
<tr><td>Axis</td><td>U8</td><td>0x00–0xFF</td><td>Number (always 0)</td><td>–</td></tr>
<tr><td>Number of parameters</td><td>U8</td><td>0x01– 0x25</td><td>–</td><td>Limitation: DP-V1 telegram length</td></tr>
<tr><td rowspan="3">Attribute</td><td rowspan="3">U8</td><td>0x10</td><td>Value</td><td>–</td></tr>
<tr><td>0x20</td><td>Description</td><td>Data description</td></tr>
<tr><td>0x30</td><td>Text</td><td>–</td></tr>
<tr><td>Number of elements</td><td>U8</td><td>0x01– 0xFA</td><td>Quantity 1–234</td><td>Limitation: DP-V1 telegram length</td></tr>
<tr><td rowspan="2">Parameter number</td><td rowspan="2">U16</td><td>0x0001...</td><td>Number 1–65535</td><td>Parameter number</td></tr>
<tr><td>0xFFFF</td><td>–</td><td>–</td></tr>
<tr><td rowspan="2">Subindex</td><td rowspan="2">U16</td><td>0x0000</td><td>Number 0–65535</td><td>Array pointer</td></tr>
<tr><td>0xFFFF</td><td>–</td><td>–</td></tr>
<tr><td>Format</td><td>U8</td><td colspan="2">See Table 5.12</td><td>–</td></tr>
<tr><td>Number of values</td><td>U8</td><td>0x01– 0xEA</td><td>Quantity 0–234</td><td>Limitation: DP-V1 telegram length</td></tr>
<tr><td>Error number</td><td>U16</td><td>0x0000...</td><td>Error number</td><td>–</td></tr>
</table>
</div>

**Table 5.8 Overview: Possible Attributes of the PROFIdrive Parameter Channel**

1) U8 - Unsigned8, U16 - Unsigned16

### 5.2.11 Request ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>0x01</td><td>Request parameter.</td></tr>
<tr><td>0x02</td><td>Change parameter (data is NOT stored in non-volatile memory, lost at power cycle).</td></tr>
<tr><td>0x42</td><td>Change parameter non-volatile (data is stored in non-volatile memory).</td></tr>
<tr><td>0x51</td><td>Request parameter value double word. All parameters are formatted and transferred as double word size, regardless of the actual data type.</td></tr>
<tr><td>0x52</td><td>Change parameter value double word. All parameters must be formatted and sent as double word size, regardless of data type.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Subindex</strong></th><th><strong>Description</strong></th><th><strong>Data type</strong></th></tr>
<tr><td>1</td><td>Identiﬁer ID</td><td>V2</td></tr>
<tr><td>2</td><td>Number of array elements or length or string</td><td>U16</td></tr>
<tr><td>3</td><td>Standardization factor</td><td>Float</td></tr>
<tr><td>4</td><td>Variable attribute</td><td>Octet string 2</td></tr>
<tr><td>5</td><td>Reserved</td><td>Octet string 4</td></tr>
<tr><td>6</td><td>Name</td><td>Visible string 16</td></tr>
<tr><td>7</td><td>Lower limit</td><td>Octet string 4</td></tr>
<tr><td>8</td><td>Upper limit</td><td>Octet string 4</td></tr>
<tr><td>9</td><td>Reserved</td><td>Octet string 2</td></tr>
<tr><td>10</td><td>ID extension</td><td>V2</td></tr>
<tr><td>11</td><td>PCD reference parameter</td><td>U16</td></tr>
<tr><td>12</td><td>PCD normalization</td><td>V2</td></tr>
<tr><td>0</td><td>Complete description</td><td>Octet string 46</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>15</td><td>Reserved.</td></tr>
<tr><td>14</td><td>Array.</td></tr>
<tr><td>13</td><td>Parameter value can be reset only.</td></tr>
<tr><td>12</td><td>Parameter has been changed from factory setting.</td></tr>
<tr><td>11</td><td>Reserved.</td></tr>
<tr><td>10</td><td>Additional text array available.</td></tr>
<tr><td>9</td><td>Parameter is read-only.</td></tr>
<tr><td>8</td><td>Standardization factor and variable attribute not relevant.</td></tr>
<tr><td>0–7</td><td>Data type.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Data type</strong></th></tr>
<tr><td>3</td><td>Integer16</td></tr>
<tr><td>4</td><td>Integer32</td></tr>
<tr><td>5</td><td>Unsigned8</td></tr>
<tr><td>6</td><td>Unsigned16</td></tr>
<tr><td>7</td><td>Unsigned32</td></tr>
<tr><td>9</td><td>Visible string</td></tr>
<tr><td>10</td><td>Octet string (byte string)</td></tr>
<tr><td>33</td><td>N2 (standardised value)</td></tr>
<tr><td>35</td><td>V2 (bit sequence)</td></tr>
<tr><td>44</td><td>Error</td></tr>
<tr><td>54</td><td>Time diﬀerence without date indication</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fault code</strong></th><th><strong>Description</strong></th><th><strong>More Info</strong></th></tr>
<tr><td>0x00</td><td>Unknown parameter.</td><td>0</td></tr>
<tr><td>0x01</td><td>Parameter is read-only.</td><td>Subindex</td></tr>
<tr><td>0x02</td><td>Value out of range due to maximum/minimum value.</td><td>Subindex</td></tr>
<tr><td>0x03</td><td>Wrong subindex.</td><td>Subindex</td></tr>
<tr><td>0x04</td><td>Parameter is no array.</td><td>0</td></tr>
<tr><td>0x05</td><td>Wrong data type (wrong data length).</td><td>0</td></tr>
<tr><td>0x06</td><td>This parameter may not be set, only reset.</td><td>Subindex</td></tr>
<tr><td>0x07</td><td>Descriptive element is read-only.</td><td>Subindex</td></tr>
<tr><td>0x09</td><td>No description available (only value).</td><td>0</td></tr>
<tr><td>0x0b</td><td>Process control not possible.</td><td>0</td></tr>
<tr><td>0x0f</td><td>No text array available (only value).</td><td>0</td></tr>
<tr><td>0x11</td><td>Not possible in current state.</td><td>0</td></tr>
<tr><td>0x14</td><td>Value out of range due to frequency converter state/conﬁguration.</td><td>Subindex</td></tr>
<tr><td>0x15</td><td>Reply too long (more than 240 bytes).</td><td>0</td></tr>
<tr><td>0x16</td><td>Wrong parameter address (unknown or unsupported value for attribute, element, parameter number, or subindex, or illegal combination).</td><td>0</td></tr>
<tr><td>0x17</td><td>Illegal format (for writing).</td><td>0</td></tr>
<tr><td>0x18</td><td>Value amount not consistent.</td><td>0</td></tr>
<tr><td>0x65</td><td>Wrong axis: Action not possible with this axis.</td><td>–</td></tr>
<tr><td>0x66</td><td>Unknown service request.</td><td>–</td></tr>
<tr><td>0x67</td><td>This service is not possible with multi-parameter access.</td><td>–</td></tr>
<tr><td>0x68</td><td>Parameter value cannot be read from bus.</td><td>–</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Request</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>No request.</td></tr>
<tr><td>1</td><td>Request parameter value.</td></tr>
<tr><td>2</td><td>Change parameter value (word).</td></tr>
<tr><td>3</td><td>Change parameter value (long word).</td></tr>
<tr><td>4</td><td>Request description element.</td></tr>
<tr><td>5</td><td>Change description element.</td></tr>
<tr><td>6</td><td>Request parameter value (array).</td></tr>
<tr><td>7</td><td>Change parameter value (array word).</td></tr>
<tr><td>8</td><td>Change parameter value (array long word).</td></tr>
<tr><td>9</td><td>Request number of array elements.</td></tr>
<tr><td>10–15</td><td>Not used.</td></tr>
</table>
</div>

#### Response

When the slave rejects a request from the master, the RC word in the PPO-read indicates the rejection by assuming the value 7. Bytes 7 and 8 in the PVA element carry the fault number.

The content of the RC portion of the PCA word for a response is listed in Table 5.16.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Response</strong></th><th><strong>Function</strong></th></tr>
<tr><td>0</td><td>No response.</td></tr>
<tr><td>1</td><td>Transfer parameter value (word).</td></tr>
<tr><td>2</td><td>Transfer parameter value (long word).</td></tr>
<tr><td>3</td><td>Transfer description element.</td></tr>
<tr><td>4</td><td>Transfer parameter value (array word).</td></tr>
<tr><td>5</td><td>Transfer parameter value (array long word).</td></tr>
<tr><td>6</td><td>Transfer number of array elements.</td></tr>
<tr><td>7</td><td>Request rejected (including fault number, see Table 5.17).</td></tr>
<tr><td>8</td><td>Not serviceable by PCV interface.</td></tr>
<tr><td>9</td><td>Not used.</td></tr>
<tr><td>10</td><td>Not used.</td></tr>
<tr><td>11</td><td>Not used.</td></tr>
<tr><td>12</td><td>Not used.</td></tr>
<tr><td>13–15</td><td>Not used.</td></tr>
</table>
</div>

**Table 5.16 Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fault number</strong></th><th><strong>Interpretation</strong></th></tr>
<tr><td>0</td><td>Illegal PNU.</td></tr>
<tr><td>1</td><td>Parameter value cannot be changed.</td></tr>
<tr><td>2</td><td>Upper or lower limit exceeded.</td></tr>
<tr><td>3</td><td>Subindex corrupted.</td></tr>
<tr><td>4</td><td>No array.</td></tr>
<tr><td>5</td><td>Data type false.</td></tr>
<tr><td>6</td><td>Cannot be set by user (reset only).</td></tr>
<tr><td>7</td><td>Description element cannot be changed.</td></tr>
<tr><td>8</td><td>IR required PPO-write not available.</td></tr>
<tr><td>9</td><td>Description data not available.</td></tr>
<tr><td>10</td><td>Access group.</td></tr>
<tr><td>11</td><td>No parameter write access.</td></tr>
<tr><td>12</td><td>Key word missing.</td></tr>
<tr><td>13</td><td>Text in cyclic transmission not readable.</td></tr>
<tr><td>14</td><td>Name in cyclic transmission not readable.</td></tr>
<tr><td>15</td><td>Text array not available.</td></tr>
<tr><td>16</td><td>PPO-write missing.</td></tr>
<tr><td>17</td><td>Request temporarily rejected.</td></tr>
<tr><td>18</td><td>Other fault.</td></tr>
<tr><td>19</td><td>Data in cyclic transmission not readable.</td></tr>
<tr><td>130</td><td>There is no bus access to the parameter called.</td></tr>
<tr><td>131</td><td>Data change is not possible because factory set-up is selected.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data type</strong></th><th><strong>Short name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>I2</td><td>Integer 16</td></tr>
<tr><td>4</td><td>I4</td><td>Integer 32</td></tr>
<tr><td>5</td><td>–</td><td>Unsigned 8</td></tr>
<tr><td>6</td><td>O2</td><td>Unsigned 16</td></tr>
<tr><td>7</td><td>O4</td><td>Unsigned 32</td></tr>
<tr><td>9</td><td>–</td><td>Visible string</td></tr>
<tr><td>10</td><td>–</td><td>Byte string</td></tr>
<tr><td>33</td><td>N2</td><td>Standardized value (16 bit)</td></tr>
<tr><td>35</td><td>V2</td><td>Bit sequence</td></tr>
<tr><td>54</td><td>–</td><td>Time diﬀerence without date indication</td></tr>
</table>
</div>

|**Physical**|**Size**|**SI unit name**|**SI unit**|**Conver-**|**Conver-**|7|O4|Unsigned|
|---|---|---|---|---|---|---|---|---|
|**quantity**|**index**<br>0|No dimension<br>Second|**symbol**<br>s|**sion**<br>**index**<br>0<br>-1<br>-2|**sion**<br>**factor**<br>1<br>0.1<br>0.01|9<br>10<br>33<br>35<br>54|–<br>–<br>N2<br>V2<br>–|Visible stri<br>Byte string<br>Standardiz<br>Bit sequen<br>Time diﬀer<br>indication|
|Time|4|Millisecond<br>Minute<br>Hour<br>Day<br>Watt hour|ms<br>min<br>h<br>d<br>Wh|-3<br>70<br>74<br>77<br>0|0.001<br>60<br>3600<br>86400<br>1|**Table 5.19 Supported Data Types**<br>5.4.4 Standardized Value|||
|Energy|8|Kilowatt hour|kWh|3|1000||||

The frequency reference value transmits to the frequency converter in the form of a 16-bit word. The value transmits in integers (0–32767). The value 16384 (4000 hex) corresponds to 100%. Negative numbers are formed with the aid of the 2s complement. 0%=0 (0h), 100%=2<sup>14</sup> (4000 h)

|||Megawatt hour<br>Milliwatt<br>Watt|MWh<br>mW<br>W|6<br>-3<br>0|10 6<br>0.001<br>1|||
|---|---|---|---|---|---|---|---|
|Power|9|Kilowatt<br>Megawatt|kW<br>MW|3<br>6|1000<br>10 6|||
|Rotation|11|Rotation per<br>minute<br>Newton meter|RPM<br>Nm|67<br>0|1<br>1|Data type<br>Range|N2<br>-200% to +200%|
|Torque|16|Kilo newton<br>meter|kNm|3|1000|Resolution<br>Length|2 -14 =0.0061%<br>2 bytes|
|Tempera-|17|Degree celsius|ºC|0|1|||
|ture||Millivolt|mV|-3|0.001|**Table 5.20 N2 Data Type**||
|Voltage|21|Volt|V|0|1|||

Msb is the first bit after the sign bit in the first byte.

|||Kilovolt<br>Milliampere|kV<br>mA|3<br>-3|1000<br>0.001|**•**|Sign bit = 0 = positive number.|||
|---|---|---|---|---|---|---|---|---|---|
|Current|22|Ampere<br>Kilo ampere<br>Milliohm|A<br>kA<br>m Ω|0<br>3<br>-3|1<br>1000<br>0.001|**•**<br>**Bit**|Sign bit = 1 = negative number.|**Byte 1**|**Byte 2**|
|Resistance|23|Kiloohm<br>Ohm|k Ω<br>Ω|0<br>3|1<br>1000|**7**<br>**8**||2 14<br>SIGN|2 6<br>2 7|
|Ratio|24|Percent|%|0|1|**6**||2 13|2 5|
|Relative|27|Percent|%|0|1|||||
|change||Hertz<br>Kilohertz|Hz<br>kHz|0<br>3|1<br>1000|**5**<br>**4**<br>**3**||2 12<br>2 11<br>2 10|24<br>2 3<br>2 2|
|Frequency|28|Megahertz<br>Gigahertz|MHz<br>GHz|6<br>9|10 6<br>10 9|**2**<br>**1**||2 9<br>2|2 1<br>2 0|

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Byte 1</strong></th><th><strong>Byte 2</strong></th></tr>
<tr><td><strong>8</strong></td><td>SIGN</td><td>2<sup>7</sup></td></tr>
<tr><td><strong>7</strong></td><td>2<sup>14</sup></td><td>2<sup>6</sup></td></tr>
<tr><td><strong>6</strong></td><td>2<sup>13</sup></td><td>2<sup>5</sup></td></tr>
<tr><td><strong>5</strong></td><td>2<sup>12</sup></td><td>24</td></tr>
<tr><td><strong>4</strong></td><td>2<sup>11</sup></td><td>2<sup>3</sup></td></tr>
<tr><td><strong>3</strong></td><td>2<sup>10</sup></td><td>2<sup>2</sup></td></tr>
<tr><td><strong>2</strong></td><td>2<sup>9</sup></td><td>2<sup>1</sup></td></tr>
<tr><td><strong>1</strong></td><td>2</td><td>2<sup>0</sup></td></tr>
</table>
</div>

**Table 5.18 Size Index and Conversion Index**

**Table 5.21 Notation is 2s Complement**

<span id="page-37"></span>

#### Bit sequence

16 boolean values for control and presentation of user functions.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Byte 1</strong></th><th><strong>Byte 2</strong></th></tr>
<tr><td><strong>8</strong></td><td>15</td><td>7</td></tr>
<tr><td><strong>7</strong></td><td>14</td><td>6</td></tr>
<tr><td><strong>6</strong></td><td>13</td><td>5</td></tr>
<tr><td><strong>5</strong></td><td>12</td><td>4</td></tr>
<tr><td><strong>4</strong></td><td>11</td><td>3</td></tr>
<tr><td><strong>3</strong></td><td>10</td><td>2</td></tr>
<tr><td><strong>2</strong></td><td>9</td><td>1</td></tr>
<tr><td><strong>1</strong></td><td>8</td><td>0</td></tr>
</table>
</div>

**Table 5.22 Notation is Binary**

<span id="page-38"></span>
