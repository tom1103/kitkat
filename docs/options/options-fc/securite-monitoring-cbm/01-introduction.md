# 1 Introduction

## 1.1 Purpose of the Guide

This guide provides information on working with condition-based monitoring parameters on VLT® FC series drives.

The guide provides an overview of parameters and value ranges for operating the drive. Installation and operating instructions are not in scope for this guide.

## 1.2 Intended Audience

The intended audience of this guide is trained personnel, automation engineers, and programmers with experience in operating with parameters, and with basic knowledge of Danfoss AC drives.

## 1.3 Safety Symbols

The following symbols are used in this guide:

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

Indicates information considered important, but not hazard-related (for example, messages relating to property damage).

## 1.4 Additional Resources

Additional resources are available for better understanding of related information.

Technical documentation for various product options is available at <u>[www.danfoss.com.](https://www.danfoss.com/en/service-and-support/documentation/)</u>

## 1.5 Reading the Parameter Table

This programming guide includes parameter and options tables. These descriptions explain how to read the parameter and options tables.

||2|3<br>346.10|
|---|---|---|
|1||30bu|
|4|5|6<br>e|

**Figure 1: Parameter Table Overview**

<span id="page-10"></span>

- **1** Indicates the factory setting

- **3** Indicates the manner of parameter setups. _All setups_ means that the parameter can be set individually in each of the 4 setups. For example, 1 single parameter can have 4 different data values. _1 setup_ indicates that the data value is the same in all setups.

- **5** Indicates the different data types for the parameters.

- **2** Indicates whether the parameter type is option or range.

- **4** Reference to the conversion index. Parameter values are transferred as whole numbers only. Conversion factors are therefore used to transfer decimals. If a value is transferred as 100 and a conversion index of -1, the real value is 10.0. See Table 1 for more details.

   - Indicates whether the parameter value can be changed while the drive is in operation. _False_ indicates that the drive must be stopped before a change can be made.

- **6**

**Table 1: Conversion Table**

|**Conversion index**|**Conversion factor**|
|---|---|
|100|1|
|75|3600000|
|74|3600|
|70|60|
|67|1/60|
|6|1000000|
|5|100000|
|4|10000|
|3|1000|
|2|100|
|1|10|
|0|1|
|-1|0.1|
|-2|0.01|
|-3|0.001|
|-4|0.0001|
|-5|0.00001|
|-6|0.000001|

**Table 2: Data type**

|**Data type**|**Description**|**Type**|
|---|---|---|
|2|Integer 8|Int8|
|3|Integer 16|Int16|
|4|Integer 32|Int32|
|5|Unsigned 8|Uint8|
|6|Unsigned 16|Uint16|
|7|Unsigned 32|Uint32|
|9|Visible string|VisStr|
|33|Normalized value 2 bytes|N2|

<span id="page-11"></span>

**Table 2: Data type - (continued)**

|**Data type**|**Description**|**Type**|
|---|---|---|
|35|Bit sequence of 16 boolean variables|V2|
|54|Time difference w/o date|TimD|

<span id="page-12"></span>
