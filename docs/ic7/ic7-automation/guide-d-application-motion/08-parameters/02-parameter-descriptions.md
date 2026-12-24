# 8.2 Parameter Descriptions

## 8.2.1 Reading the Parameter Table

The application guide includes parameter overview tables. The following descriptions explain how to read the parameters.

![](../_img/p0119-06.png){width=682px}

**Figure 110: Reading the Parameter Table**

<span id="page-120"></span>

|1|The parameter index and name. Parameter indices start|2<br>The parameter help text which is visible in the control|
|---|---|---|
||with a P. Screen indices start with an S.|panel and MyDrive® Insight.|
|3|The default setting from the factory.|4<br>The unit of the parameter.|
||If the parameter is a status readout parameter, the default||
||is NA.||
|5|The data type of the parameter. See8.2.2<br>Understanding|6<br>The type of parameter. Parameters have either defined|
||Data Types<br>.|ranges of values or selections. See 8.2.3<br>Understanding|
|||Parameter Types<br>.|
|7|The access type of the parameter. See8.2.4<br>Understanding|8<br>The unique parameter number, which is relevant for PLC|
||Access Types<br>.|programming.|

## 8.2.2 Understanding Data Types

The following table is an overview of the data types used in the iC7 application software.

**Table 68: Overview of data types**

|**Data type**|**Description**|**Size (Bits)**|**Range**|
|---|---|---|---|
|BOOL|Boolean|1|0–1|
|INT|Integer|16|-32 768 … 32 767|
|DINT|Double integer|32|-2 147 483 648 … 2 147 483 647|
|USINT|Unsigned short integer|8|0–255|
|UINT|Unsigned integer|16|0–65 535|
|UDINT|Unsigned double integer|32|0–4 294 967 295|
|REAL|Real numbers|32|-3.402823466 E+38 (approximately 7 digits) …<br>-1.175494351 E-38 (approximately 7 digits) and<br>+1.175494351 E-38 (approximately 7 digits) …<br>+3.402823466 E+38 (approximately 7 digits)|
|WORD|Bit string of length 16|16|0–65 535 (16#00–16#FFFF)|
|STRING|Sequence of characters|N/A|1 byte per character|
|ULINT|Unsigned long integer|64|0–18 446 744 073 709 551 615|
|DATE_AND_TIME|Date and time information|64|N/A|

## 8.2.3 Understanding Parameter Types

The following table lists the different types of parameters.

**Table 69: Parameter Types and Descriptions**

|**Parameter Type**|**Description**|
|---|---|
|Selection|The parameter provides of a list of value selections.|
||For some parameters, the contents of the list depend on the hardware configuration. In such cases,<br>the selections cannot be shown in the application guide.|
|Range (0–255)|The value of the parameter is within the specified range. In this example, the parameter can have any<br>value between 0 and 255.|
|Range (*–*)|The value of the parameter can be set within the full range of the data type REAL. See8.2.2<br>Under-<br>standing Data Types<br>.|

![](../_img/p0120-10.png){width=701px}

<span id="page-121"></span>

**Table 69: Parameter Types and Descriptions -** (continued)

|**Parameter Type**|**Description**|
|---|---|
|Range (0–*)|The value of the parameter can be set within the upper range of the data type REAL. See8.2.2<br>Under-|
||standing Data Types<br>.|
|Range (Unit dependent)|The range depends on the selected unit, and is visible in MyDrive Insight and the control panel.|

## 8.2.4 Understanding Access Types

The following table lists the different parameter access types.

**Table 70: Parameter Types and Descriptions**

|**Access Type**|**Description**|
|---|---|
|Read/Write|The parameter information can be read or changed.|
|Read only|The parameter information can only be read.|
|Read/Conditional Write|The parameter information can be read and changed. The parameter settings cannot be modified<br>when the drive is running. The drive must be coasted to modify parameter values.|

## 8.2.5 I/O Addressing

The selection numbers for the input/output parameter selection lists consist of the slot number and the terminal number. Basic I/O is in slot 101. For additional I/O options, the slot number is 20X where X depends on the physical placing of the option board in the drive. For details, see the _iC7 Functional Extensions Operating Guide_ .

For example, the selection for Basic I/O T13 Digital Input is 10113 (Slot number 101 - Terminal number 13).

The following table shows the selection numbers for all Basic I/O terminals:

**Table 71: Basic I/O Selections**

|**Selection**|**Number**|
|---|---|
|Basic I/O T13 Digital Input|10113|
|Basic I/O T14 Digital Input|10114|
|Basic I/O T15 Digital Input|10115|
|Basic I/O T16 Digital Input|10116|
|Basic I/O T17 Digital Input|10117|
|Basic I/O T18 Digital Input|10118|
|Basic I/O Relay T2|10102|
|Basic I/O Relay T5|10105|
|Basic I/O T15 Digital Output|10115|
|Basic I/O T16 Digital Output|10116|
|Basic I/O T13 Pulse Input|10113|
|Basic I/O T14 Pulse Input|10114|
|Basic I/O T15 Pulse Input|10115|
|Basic I/O T16 Pulse Input|10116|
|Basic I/O T17 Pulse Input|10117|
|Basic I/O T18 Pulse Input|10118|
|Basic I/O T33 Analog Input|10133|

<span id="page-122"></span>

**Table 71: Basic I/O Selections -** (continued)

|**Selection**|**Number**|
|---|---|
|Basic I/O T34 Analog Input|10134|
|Basic I/O T15 Pulse Output|10115|
|Basic I/O T16 Pulse Output|10116|
|Basic I/O T31 Analog Output|10131|

The following table shows the selection numbers for the Relay Option OC7R0:

**Table 72: Relay Selections**

|**Selection**|**Number**|
|---|---|
|[20X] Relay T2|20X02|
|[20X] Relay T5|20X05|
|[20X] Relay T8|20X08|

The following table shows the selection number for the General Purpose I/O OC7C0 option:

**Table 73: General Purpose I/O Selections**

|**Selection**|**Number**|
|---|---|
|[20X] General Purpose I/O T11 Digital Input|20X11|
|[20X] General Purpose I/O T12 Digital Input|20X12|
|[20X] General Purpose I/O T13 Digital Input|20X13|
|[20X] General Purpose I/O T7 Digital Output|20X07|
|[20X] General Purpose I/O T8 Digital Output|20X08|
|[20X] General Purpose I/O T2 Analog Input|20X02|
|[20X] General Purpose I/O T3 Analog Input|20X03|
|[20X] General Purpose I/O T11 Pulse Input|20X11|
|[20X] General Purpose I/O T12 Pulse Input|20X12|
|[20X] General Purpose I/O T13 Pulse Input|20X13|
|[20X] General Purpose I/O T4 Analog Output|20X04|
|[20X] General Purpose I/O T7 Pulse Output|20X07|
|[20X] General Purpose I/O T8 Pulse Output|20X08|

The following table shows the selection numbers for Temperature Measurement OC7T0 option:

**Table 74: Temperature Measurement Selections**

|**Selection**|**Number**|
|---|---|
|[20X] Temp. Meas. T4|20X04|
|[20X] Temp. Meas. T8|20X08|
|[20X] Temp. Meas. T12|20X12|
|[20X] Temp. Meas. T16|20X16|
|[20X] Temp. Meas. T20|20X20|

<span id="page-123"></span>

The following table shows the selection numbers for Digital 230 V AC Input OC7D0 option:

**Table 75: Digital 230 V AC Input Selections**

|**Selection**|**Number**|
|---|---|
|[20X] Digital 230 V AC T1 Digital Input|20X01|
|[20X] Digital 230 V AC T2 Digital Input|20X02|
|[20X] Digital 230 V AC T3 Digital Input|20X03|
|[20X] Digital 230 V AC T4 Digital Input|20X04|
|[20X] Digital 230 V AC T5 Digital Input|20X05|

The following table shows the selection numbers for fieldbus control and status word bits:

**Table 76: Control and Status Word Selections**

|**Selection**|**Number**|
|---|---|
|CTW1 Bit 12|6412|
|CTW1 Bit 13|6413|
|CTW1 Bit 14|6414|
|CTW1 Bit 15|6415|
|CTW2 Bit 0|6501|
|CTW2 Bit 1|6502|
|CTW2 Bit 2|6503|
|CTW2 Bit 3|6504|
|CTW2 Bit 4|6505|
|CTW2 Bit 5|6506|
|CTW2 Bit 6|6507|
|CTW2 Bit 7|6508|
|CTW2 Bit 8|6509|
|CTW2 Bit 9|6510|
|CTW2 Bit 10|6511|
|CTW2 Bit 11|6512|
|CTW2 Bit 12|6513|
|CTW2 Bit 13|6514|
|CTW2 Bit 14|6515|
|CTW2 Bit 15|6516|
|STW1 bit 14|6614|
|STW1 bit 15|6615|
|STW2 bit 0|6701|
|STW2 bit 1|6701|
|STW2 bit 2|6701|
|STW2 bit 3|6701|

<span id="page-124"></span>

**Table 76: Control and Status Word Selections -** (continued)

|**Selection**|**Number**|
|---|---|
|STW2 bit 4|6701|
|STW2 bit 5|6701|
|STW2 bit 6|6701|
|STW2 bit 7|6701|
|STW2 bit 8|6701|
|STW2 bit 9|6701|
|STW2 bit 10|6701|
|STW2 bit 11|6701|
|STW2 bit 12|6701|
|STW2 bit 13|6701|
|STW2 bit 14|6701|
|STW2 bit 15|6701|

The following table shows the selection numbers for Logic virtual digital I/Os:

**Table 77: Logic Virtual Digital I/O Selections**

|**Selection**|**Number**|
|---|---|
|Logic Digital I/O 1|8101|
|Logic Digital I/O 2|8102|
|Logic Digital I/O 3|8103|
|Logic Digital I/O 4|8104|
