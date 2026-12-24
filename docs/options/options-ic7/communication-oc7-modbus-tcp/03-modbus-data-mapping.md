# 3 Modbus Data Mapping

## 3.1 Mapping Modbus Coils

A Modbus coil is a single-bit binary data item which can be both read and written. Coils can be mapped to specific bits in a parameter by using the customization feature in MyDrive® Insight.

Only bit-type parameters can be mapped to coils. The source type must be INT, UINT, USINT DINT, UDINT, WORD, or BOOL.

1. In MyDrive® Insight, go to _Customization_ > _Live_ > _MODBUS_ > _Coils_ .

   - To add a single coil, click the _+ Add Item_ icon.

   - To map multiple coils to a single parameter, click the _– Add Multiple Items_ icon.

**Table 16: Coil Mapping Settings**

|**Column**|**Description**|
|---|---|
|Location|Refers to the coil number. Coils are mapped from address 00000–0FFFF.|
|Reference type|l<br>Terminal: Mapping a terminal on an option to a coil.<br>l<br>Parameter: Mapping a specific bit of a parameter to a coil.<br>l<br>Feature: Functions such as store and restore.|
|Reference|The name of the mapped parameter, feature, or event.|
|Source type|Data type of mapped parameter|
|Index|Index pointer for array parameters|
|Bit number|Mapped bit number of the selected parameter. 0 refers to the 1st bit.|
|Permissions|Setting Read/Write permissions for each coil.|
|Watchdog|Watchdog1: Process data timeout watchdog. Timeout time is configured in parameter<br>Process Data Timeout Delay (1340). The Watchdog timer is (re)triggered when writing to<br>the mapped coil or register.<br>Watchdog2: Not used|

## 3.2 Mapping Modbus Holding Registers

A Modbus holding register is a bit binary data item which can be both read and written. Registers can be mapped to a specific parameter by using the customization feature in MyDrive® Insight. The first 19 holding registers are pre-mapped or reserved and cannot be changed. From location 20 onwards, registers can be mapped freely.

NOTE: The parameter mapped to 1 register can only be remapped to another register.

**NOTICE**

A mismatch between the datatype and register type issues a warning of possible data loss.

|**Location**|**Reference type**|**Reference (parameter number)**|
|---|---|---|
|1|Parameter|Fieldbus Profile (1301)|
|2|Parameter|Fieldbus Control Word (1335)|
|3|Parameter|Fieldbus Main Reference (1339)|

<span id="page-25"></span>

|**Location**|**Reference type**|**Reference (parameter number)**|
|---|---|---|
|4|Parameter|Reserved|
|5|Parameter|Reserved|
|6|Parameter|Reserved|
|7|Parameter|Reserved|
|8|Parameter|Reserved|
|9|Parameter|Reserved|
|10|Parameter|Fieldbus Status Word (1307)|
|11|Parameter|Fieldbus Main Actual Value (1308)|
|12|Parameter|Reserved|
|13|Parameter|Reserved|
|14|Parameter|Reserved|
|15|Parameter|Reserved|
|16|Parameter|Reserved|
|17|Parameter|Reserved|
|18|Parameter|Reserved|
|19|Parameter|Reserved|
|20<br>…|...<br>…|...<br>...|

1. In MyDrive® Insight, go to _Customization_ > _Live_ > _MODBUS_ > _Holding Registers_ .

   - To add a single register, click the _+ Add Item_ icon.

   - To add multiple registers, click the _– Add Multiple Items_ icon.

**Table 17: Holding Register Settings**

|**Column**|**Description**|
|---|---|
|Location|Refers to the register number. Coils are mapped from address 00000–0FFFF.|
|Reference type|l<br>Terminal: Mapping a terminal on an option to a register.<br>l<br>Parameter: Mapping a parameter to a register.<br>l<br>Constant: Mapping a constant value to a register.<br>l<br>Feature: Mapping a register to a feature, for example, Factory restore.<br>l<br>Event: Mapping events to registers.|
|Reference|The name of the mapped parameter, feature, or event. Value forConstanttype.|
|Source type|Data type of mapped parameter.|
|Index|Index pointer for array parameters.|
|Length|Number of bytes for string-type parameters.|
|Register type|Data type of the mapped parameter. By default, the Customizer selects a regis-<br>ter type that matches the data type of the selected parameter.|
|Scaling|Scales the parameter value on the Modbus interface by dividing it by the scaling<br>value entered.|

<span id="page-26"></span>

**Table 17: Holding Register Settings -** (continued)

|**Column**|**Description**|
|---|---|
|Unit|Unit of the mapped parameter|
|Permissions|Setting Read/Write permissions for each register.|
|Watchdog|Watchdog1: Process data timeout watchdog. Timeout time is configured in pa-<br>rameterProcess Data Timeout Time (1340). The Watchdog timer is triggered<br>when writing to the mapped coil or register.<br>Watchdog2: Not used|

Mapping parameter of the REAL 32-bit datatype results in 2 consecutive register mappings.

**Table 18: Example of a Holding Register Mapping**

|**Location**|**Reference type**|**Reference (parameter**<br>**number)**|**Source type**|**Register type**|
|---|---|---|---|---|
|20|Parameter|Motor Current (9000)|REAL|Two Consecutive Float-<br>ing point|
|22|Parameter|Heat Sink Temperature|REAL|Two Consecutive Float-|
|...|...|(2950)<br>...|...|ing point<br>...|

Events from the device event log can be mapped into holding registers, starting from the most recent event. Each Event results in six consecutive register mappings.

**Table 19: Example of an Event Register Mapping**

|**Register**|**Description**|**Format**|
|---|---|---|
|n|Timestamp|Seconds/milliseconds [SS.SSS]<sup>(1)(1)</sup>|
|n+1||Hours/Minutes [HHMM]<sup>(1)</sup>|
|n+2||Month/Day [MMDD]<sup>(1)</sup>|
|n+3||Year [YYYY]<sup>(1)</sup>|
|n+4|Event Type|l<br>MSB: 0 = Inactive event.<br>l<br>MSB: 1 = Active event.<br>l<br>LSB: 010 = Info.|
|||l<br>LSB: 011 = Warning.<br>l<br>LSB: 100 = Fault.|
|n+5|Event Code|See the application guide for the applica-<br>tion software in use.|

_1) Readable in hexadecimal format_

## 3.3 Mapping Modbus Input Registers

A Modbus input register is a 16-bit read-only value.

Input registers can be mapped to specific parameters by using the customization feature in MyDrive® Insight.

1. In MyDrive® Insight, go to _Customization_ > _Live_ > _MODBUS_ > _Coils_ .

   - To add a single register, click the _+ Add Item_ icon.

   - To add multiple registers, click the _– Add Multiple Items_ icon.

<span id="page-27"></span>

**Table 20: Coil Mapping Settings**

|**Column**|**Description**|
|---|---|
|Location|Refers to the coil number. Coils are mapped from address 00000–0FFFF.|
|Reference type|l<br>Parameter: Mapping a register to a parameter.<br>l<br>Constant: Mapping a register to a constant value.<br>l<br>Event: Mapping events to registers.|
|Reference|The name of the mapped parameter, feature, or event. Value forConstanttype.|
|Source type|Data type of mapped parameter|
|Index|Index pointer for array parameters.|
|Length|Length as number of bytes for string-type parameters.|
|Register type|Data type of the mapped parameter.<br>By default, the Customizer selects a register type that matches the data type of the se-<br>lected parameter.|
|Scaling|Scales the parameter value on the Modbus interface by dividing it by the scaling value en-<br>tered.|
|Unit|Unit of the mapped parameter.|

## 3.4 Setting Permissions

Permissions can be set either in the _Permissions_ column in the mapping view, or in the _Permissions_ view in MyDrive® Insight.

1. In MyDrive® Insight, go to _Customization_ > _Live_ > _MODBUS_ > _Permissions_ .

2. Set the Read/Write permission for coils and registers:

   - By using the _Permissions_ column in the mapping view.

   - By using the _Permissions_ view in MyDrive® Insight.

IMPORTANT: Individual settings for each coil or register overwrite the default selection ALL. If the permission is not set for a specific coil, or register, the selection ALL is predominant.

## 3.5 Saving Modbus Configuration to a Device

After the Modbus mapping is finalized, the configuration can be saved as a new project or added to an existing MyDrive® Insight project.

1. To save a configuration, click the _Save_ icon.

2. To deploy a configuration directly into a device, click the _Download_ icon to create and save an export package (*.vpkg).

3. After exporting the configuration, update and power cycle the device with the exported software package.

**Table 21: Example of an Export Package**

|Package name|###|
|---|---|
|(Default: Fully Qualified Domain Name)||
|Package version|###|
|(Default: 1.0.0)||

<span id="page-28"></span>
