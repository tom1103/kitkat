# Parameter Descriptions

## Reading the Parameter Table

The application guide includes parameter overview tables. The following descriptions explain how to read the parameters.

<span id="page-92"></span>

![](../_img/p0092-01.png){width=682px}

**Figure 75: Reading the Parameter Table**

|1|The parameter index and name. Parameter indices start<br>with a P. Screen indices start with an S.|2<br>The parameter help text which is visible in the control<br>panel and MyDrive® Insight.|
|---|---|---|
|3|The default setting from the factory.|4<br>The unit of the parameter.|
||If the parameter is a status readout parameter, the default<br>is NA.||
|5|The data type of the parameter. See<br>Understanding Data|6<br>The type of parameter. Parameters have either defined|
||Types<br>.|ranges of values or selections. See <br>Understanding<br>Parameter Types<br>.|
|7|The access type of the parameter. See<br>Understanding|8<br>The unique parameter number, which is relevant for PLC|
||Access Types<br>.|programming.|

## Understanding Data Types

The following table is an overview of the data types used in the iC7 application software.

**Table 22: Overview of data types**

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
|DWORD|Bit string of length 32|32|0–4 294 967 295 (32#00000000-32#FFFFFFFF)|
|STRING|Sequence of characters|N/A|1 byte per character|
|ULINT|Unsigned long integer|64|0–18 446 744 073 709 551 615|
|DATE_AND_TIME|Date and time information|64|N/A|

## Understanding Parameter Types

The following table lists the different types of parameters.

<span id="page-93"></span>

**Table 23: Parameter Types and Descriptions**

|**Parameter Type**|**Description**|
|---|---|
|Selection|The parameter provides of a list of value selections.|
||For some parameters, the contents of the list depend on the hardware configuration. In such cases,<br>the selections cannot be shown in the application guide.|
|Range (0–255)|The value of the parameter is within the specified range. In this example, the parameter can have any<br>value between 0 and 255.|
|Range (*–*)|The value of the parameter can be set within the full range of the data type REAL. See<br>Understand-<br>ing Data Types<br>.|
|Range (0–*)|The value of the parameter can be set within the upper range of the data type REAL. See<br>Under-<br>standing Data Types<br>.|
|Range (Unit dependent)|The range depends on the selected unit, and is visible in MyDrive Insight and the control panel.|

## Understanding Access Types

The following table lists the different parameter access types.

**Table 24: Parameter Types and Descriptions**

|**Access Type**|**Description**|
|---|---|
|Read/Write|The parameter information can be read or changed.|
|Read only|The parameter information can only be read.|
|Read/Conditional Write|The parameter information can be read and changed. The parameter settings cannot be modified<br>when the drive is running. The drive must be coasted to modify parameter values.|
