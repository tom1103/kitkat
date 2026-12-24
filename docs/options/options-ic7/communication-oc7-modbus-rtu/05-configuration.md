# 5 Configuration

## 5.1 Selecting the Fieldbus Profile

For more information about the available profiles for the application in use, see Communication Profiles and Objects.

1. Navigate to _Parameters_ > _Control Places_ > _Fieldbus Control_ > _Fieldbus Profile_ .

2. Select the fieldbus profile.

The selection affects the interpretation of the control word and status word. Selecting a profile may also automatically set specific values for certain parameters or affect control schemes. For details, refer to the application guide.

## 5.2 General Connectivity Settings

General connectivity settings are in parameter group _10 Connectivity_ > _Integrated Communication_ > _Protocols_ > _General Settings_ .

**Table 43: General Connectivity Parameters**

|**Parameter**|**Parameter**<br>**number**|**Value**|**Description**|
|---|---|---|---|
|Fieldbus Fault Response|1303|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault, coast<br>See Table<br>44<br>for descriptions of the events.|Select the behavior when a fieldbus fault,<br>for example, loss of I/O connection occurs.|
|No Fieldbus Connection<br>Response|1327|l<br>Info (default)<br>l<br>Warning<br>l<br>Fault, ramp to coast<br>l<br>Fault, coast<br>See Table<br>44<br>for descriptions of the events.|Select the response if there is no fieldbus<br>connection.|
|Process Data Timeout Time|1340|0.05–18000 s<br>(Default value: 1.00 s)|Set the timeout time. If process data is not<br>received within the time set, a process data<br>timeout is triggered.|
|Process Data Timeout<br>Response|1341|l<br>Info<br>l<br>Warning<br>l<br>Warning – Change Control Place<br>l<br>Warning – Change Control Place –<br>Persistent<br>l<br>Fault, ramp to coast<br>l<br>Fault (default)<br>See Table<br>45<br>for descriptions of the selec-<br>tions.|Select the response in case there is no field-<br>bus connection.|
|Process Data Timeout<br>Control Place|112|l<br>Local control (default)<br>l<br>Fieldbus control<br>l<br>I/O control<br>l<br>Advanced control<br>See table Table<br>45<br>for descriptions of the<br>control selections.|Set the control place dependency for Field-<br>bus Fault, Process Data Timeout. When en-<br>abled, these functions are active only in<br>the fieldbus control place. When disabled,<br>these functions are active regardless of the<br>control place.|

<span id="page-37"></span>

**Table 44: Event Descriptions**

|**Value**|**Description**|
|---|---|
|Info|The event is logged in the event log.|
|Warning|The drive issues a warning.|
|Fault, ramp to coast|The drive issues a fault, ramps down, and coasts.|
|Fault|The drive issues a fault and coasts the motor.|
|Warning – Change Control Place|The drive issues a warning. The control place changes to the selected alternative while the timeout<br>warning is active. The control place changes back to the original control place when fieldbus process<br>data returns.|
|Warning – Change Control Place<br>– Persistent|The drive issues a warning. The control place changes to the selected alternative if the timeout warn-<br>ing is active. The control place requires a reset command to change back to the original control place<br>after fieldbus process data returns.|

**Table 45: Control Place Descriptions**

|**Value**|**Description**|
|---|---|
|Local control|The drive is controlled by a connected control panel.|
|Fieldbus control|The drive is controlled via a fieldbus.|
|I/O control|The drive is controlled via I/O.|
|Advanced control|The drive is controlled via a combination of I/O and fieldbus.|

## 5.3 Reference Handling

The speed reference is scaled as a normalized relative value in percent (N2). The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

The drive can take negative reference contributions but is limited to output only positive references as these applications typically run in a forward direction. Reverse operation can only be achieved through coil or CTW. For more information about reference handling, refer to the application guide of the application in use.

## 5.4 Configuring the RS-485 Interface

1. Configure the RS-485 settings.

   - In MyDrive® Insight, go to _Setup and Service_ > _Interface configuration_ > _RS485 Port X4_ > _RS485 Settings_ .

   - In the control panel, navigate to parameter group 10.2 Communication Interfaces.

<span id="page-38"></span>

**Table 46: RS-485 Parameters**

|**Parameter name**|**Value**|**Description**|
|---|---|---|
|Port Address|00:247|The address of the device.|
|Baud Rate|9600 bps<br>19200 bps|Baud rate setting for the interface.|
||38400 bps||
||57600 bps<br>76800 bps<br>115200 bps||
|Data Frame Settings|8 data bits, no parity, 1 stop bit<br>8 data bits, no parity, 2 stop bits<br>8 data bits, odd parity, 1 stop bit<br>8 data bits, even parity, 2 stop bits|Select the desired frame settings, including<br>number of data bits, parity, and number of<br>stop bits.|

## 5.5 Configuring Modbus Data Settings

Use MyDrive® Insight or the control panel to select persistent storage, and the byte and word order for Modbus communication.

1. Using MyDrive® Insight or the control panel, navigate to parameter group 10.3.3.2 Configuration.

|**Table 47: Parameters for Modbus Data Settings**||||
|---|---|---|---|
|**Parameter**<br>**name**|**Parameter**<br>**number**|**Value**|**Description**|
|Persistent|7061|l<br>Disable|Persistent Storage enables storing parameters written via|
|Storage||l<br>Enable|Modbus in non-volatile memory.|
||||IMPORTANT:EnablingPersistent Storagecauses a<br>decrease in Modbus communication performance.|
|Byte Order|7062|l<br>Little Endian<br>l<br>Big Endian (default)|Byte order of holding register.|
|Word Order|7063|l<br>Little Endian (default)<br>l<br>Big Endian|Word order when mapping parameters (for example, 32-bit<br>REAL) in multiple registers.|

## 5.6 Mapping Device Reset Operations and Store Settings Operation

Mapping the factory restore and store operations is done in MyDrive® Insight.

Both the _Device Reset Operations_ and _Store settings operation_ can be mapped with a coil or a holding register and are write-only functions. Attempting to read from them results in error code 11.

The operations have the following differences in the scope and trigger values:

- _Device Reset Operations_ : This operation applies to all settings except for communication settings. It is triggered by a value of 1 when mapped with a coil, or 3 when mapped with a holding register.

- _Store settings operations_ : This operation applies to all settings. It is triggered by a value of 1 when mapped with either a coil or a holding register.

<span id="page-39"></span>

NOTE: Software feature does not support Bitoffet, scaling and unit conversion.

1. In MyDrive® Insight, go to _Device_ > _Customization_ > _Modbus_ > _Holding Register_ and click Add (+) in live mode.

![](_img/p0039-03.png){width=638px}

**Figure 6: Adding a Holding Register**

2. Select from the following options.

   - To configure the device reset operation, select the following options:

   - Reference Type: _Feature_

   - Reference: _Device Reset Operations_

   - To configure the store settings operation, select the following options:

   - Reference Type: _Feature_

   - Reference: _Store settings operation_

**Figure 7: Selecting the Feature**

## 5.7 Event Log

The Event Log feature can be used to read the latest event list through Modbus. Each event includes the following information:

- TimeStamp provides the relative time stamp of the time when the logger is triggered.

- Type specifies if the event is active/inactive and if the event type is Fault, Info, or Warning.

   - ¢ If the event is active, the most significant bit is set to 1. If the most significant bit is set to 0, the event is inactive.

- Code provides the code of the event occurred.

Each event consists of the TimeStamp, type, and code. See Table 48.

<span id="page-40"></span>

**Table 48: Event Information**

|**Name**|**Size (bits)**|
|---|---|
|TimeStamp|64 bits|
|Type|16 bits|
||The most significant bit: 15th bit|
||1: Active event|
||0: Inactive event|
||The least significant bits (its 0–3) specify the event type:|
||100: Fault|
||011: Warning|
||010: Info|
||The remaining bits are reserved.|
|Code|16 bits|

## 5.8 Parameter Channel

### 5.8.1 Overview

In the Modbus parameter channel concept, each channel consists of a configuration section (including slot, parameter number, index) and a value section (the actual parameter value). These 2 parts are paired using an index number, which acts as a unique identifier for each channel instance. This pairing is managed and configured using the Customizer in MyDrive® Insight.

The parameter channel index number ensures that the configuration and value registers are logically linked, even if they are physically separated in the Modbus address space. This allows flexible grouping and organization of parameter channels based on system requirements.

The following function codes are supported by the parameter channel configuration:

1. Read multiple holding registers (03).

2. Write single holding register (06).

3. Write multiple holding registers (16).

4. Read/write multiple registers (23).

**Table 49: Parameter Channel Configuration**

|**Field name**|**Description**|**Number of registers**|
|---|---|---|
|Slot number|Identifies the slot number of the drive or module.<br>This information is useful for systems with multiple slots or with a modular con-<br>figuration. In drives with multiple option slots, slot number 101 refers to the Ba-<br>sic I/O and 201 refers to functional extension options.|1|
|Parameter number|Specifies the unique identifier for the parameter to be accessed. This maps to<br>the internal parameter of the drive.|1|
|Index|Indicates the array index for parameters that support array instances.|1|
|Parameter channel value|The parameter value field holds the actual data associated with the parameter<br>defined in the setup (that is, slot, parameter number, and index). It is the source<br>value that users read from or write to the drive.|2|

<span id="page-41"></span>

There are 2 main ways to group parameter configurations and values:

- Grouping based on parameter channels: In this method each channel consumes 3 consecutive registers for configuration and 2 consecutive registers for value in a split manner. For details, see Table 50.

- Grouping based on parameter values: In this method each channel consumes 3 consecutive registers for configuration and 2 consecutive registers for value in a subsequent manner. For details, see Table 51.

**Table 50: Parameter Channel Grouping**

|**Channel number**|**Register address**|**Description**|**Value**|
|---|---|---|---|
|Ch-01|40000|Slot number|101|
||40001|Parameter number|405|
||40002|Index|0|
|Ch-02|40003|Slot number|101|
||40004|Parameter number|400|
||40005|Index|0|
|Ch-03|40006|Slot number|101|
||40007|Parameter number|402|
||40008|Index|0|
|Ch-01|40009|Value|Value in MyDrive® Insight parameter 405|
||40010|||
|Ch-02|40011|Value|Value in MyDrive® Insight parameter 400|
||40012|||
|Ch-03|40013|Value|Value in MyDrive® Insight parameter 402|
||40014|||

**Table 51: Parameter Value Grouping**

|**Channel number**|**Register address**|**Description**|**Value**|
|---|---|---|---|
|Ch-01|40000|Slot number|101|
||40001|Parameter number|405|
||40002|Index|0|
||40003|Value|Value in MyDrive® Insight parameter 405|
||40004|||
|Ch-02|40005|Slot number|101|
||40006|Parameter number|400|
||40007|Index|0|
||40008<br>40009|Value|Value in MyDrive® Insight parameter 400|

<span id="page-42"></span>

**Table 51: Parameter Value Grouping -** (continued)

|**Channel number**|**Register address**|**Description**|**Value**|
|---|---|---|---|
|Ch-03|40010|Slot number|101|
||40011|Parameter number|402|
||40012|Index|0|
||40013|Value|Value in MyDrive® Insight parameter 402|
||40014|||

### 5.8.2 Configuring the Parameter Channel

1. Power up the drive.

2. Launch MyDrive® Insight.

NOTE: Configuring the parameter channel requires MyDrive® Insight version 2.20 or higher.

3. Configure the RS-485 interface. See <u>5.4 Configuring the RS-485 Interface.</u>

4. Connect the drive in MyDrive® Insight and go to _Customization_ > _Live_ > _Modbus_ > _Holding Registers_ > _Add Register_ > _Reference Type_ > _Select Parameter Channel_ .

![](_img/p0042-09.png){width=304px}

**Figure 8: Selecting the Parameter Channel**

5. Select _Configuration_ for the channel configuration.

![](_img/p0042-13.png){width=297px}

**Figure 9: Selecting the Configuration**

6. Select _Value_ for the channel value.

<span id="page-43"></span>

![](_img/p0043-01.png){width=638px}

**Figure 10: Selecting the Value**

<span id="page-44"></span>
