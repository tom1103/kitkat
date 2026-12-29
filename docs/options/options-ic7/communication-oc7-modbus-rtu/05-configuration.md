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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Info</td><td>The event is logged in the event log.</td></tr>
<tr><td>Warning</td><td>The drive issues a warning.</td></tr>
<tr><td>Fault, ramp to coast</td><td>The drive issues a fault, ramps down, and coasts.</td></tr>
<tr><td>Fault</td><td>The drive issues a fault and coasts the motor.</td></tr>
<tr><td>Warning – Change Control Place</td><td>The drive issues a warning. The control place changes to the selected alternative while the timeout warning is active. The control place changes back to the original control place when fieldbus process data returns.</td></tr>
<tr><td>Warning – Change Control Place<br>– Persistent</td><td>The drive issues a warning. The control place changes to the selected alternative if the timeout warn-ing is active. The control place requires a reset command to change back to the original control place after fieldbus process data returns.</td></tr>
</table>
</div>

**Table 45: Control Place Descriptions**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Local control</td><td>The drive is controlled by a connected control panel.</td></tr>
<tr><td>Fieldbus control</td><td>The drive is controlled via a fieldbus.</td></tr>
<tr><td>I/O control</td><td>The drive is controlled via I/O.</td></tr>
<tr><td>Advanced control</td><td>The drive is controlled via a combination of I/O and fieldbus.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Port Address</td><td>00:247</td><td>The address of the device.</td></tr>
<tr><td>Baud Rate</td><td>9600 bps<br>19200 bps<br>38400 bps<br>57600 bps<br>76800 bps<br>115200 bps</td><td>Baud rate setting for the interface.</td></tr>
<tr><td>Data Frame Settings</td><td>8 data bits, no parity, 1 stop bit<br>8 data bits, no parity, 2 stop bits<br>8 data bits, odd parity, 1 stop bit<br>8 data bits, even parity, 2 stop bits</td><td>Select the desired frame settings, including number of data bits, parity, and number of stop bits.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Name</strong></th><th><strong>Size (bits)</strong></th></tr>
<tr><td>TimeStamp</td><td>64 bits</td></tr>
<tr><td>Type</td><td>16 bits<br>The most significant bit: 15th bit<br>1: Active event<br>0: Inactive event<br>The least significant bits (its 0–3) specify the event type:<br>100: Fault<br>011: Warning<br>010: Info<br>The remaining bits are reserved.</td></tr>
<tr><td>Code</td><td>16 bits</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field name</strong></th><th><strong>Description</strong></th><th><strong>Number of registers</strong></th></tr>
<tr><td>Slot number</td><td>Identifies the slot number of the drive or module.<br>This information is useful for systems with multiple slots or with a modular con-figuration. In drives with multiple option slots, slot number 101 refers to the Ba-sic I/O and 201 refers to functional extension options.</td><td>1</td></tr>
<tr><td>Parameter number</td><td>Specifies the unique identifier for the parameter to be accessed. This maps to the internal parameter of the drive.</td><td>1</td></tr>
<tr><td>Index</td><td>Indicates the array index for parameters that support array instances.</td><td>1</td></tr>
<tr><td>Parameter channel value</td><td>The parameter value field holds the actual data associated with the parameter defined in the setup (that is, slot, parameter number, and index). It is the source value that users read from or write to the drive.</td><td>2</td></tr>
</table>
</div>

<span id="page-41"></span>

There are 2 main ways to group parameter configurations and values:

- Grouping based on parameter channels: In this method each channel consumes 3 consecutive registers for configuration and 2 consecutive registers for value in a split manner. For details, see Table 50.

- Grouping based on parameter values: In this method each channel consumes 3 consecutive registers for configuration and 2 consecutive registers for value in a subsequent manner. For details, see Table 51.

**Table 50: Parameter Channel Grouping**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Channel number</strong></th><th><strong>Register address</strong></th><th><strong>Description</strong></th><th><strong>Value</strong></th></tr>
<tr><td rowspan="3">Ch-01</td><td>40000</td><td>Slot number</td><td>101</td></tr>
<tr><td>40001</td><td>Parameter number</td><td>405</td></tr>
<tr><td>40002</td><td>Index</td><td>0</td></tr>
<tr><td rowspan="3">Ch-02</td><td>40003</td><td>Slot number</td><td>101</td></tr>
<tr><td>40004</td><td>Parameter number</td><td>400</td></tr>
<tr><td>40005</td><td>Index</td><td>0</td></tr>
<tr><td rowspan="3">Ch-03</td><td>40006</td><td>Slot number</td><td>101</td></tr>
<tr><td>40007</td><td>Parameter number</td><td>402</td></tr>
<tr><td>40008</td><td>Index</td><td>0</td></tr>
<tr><td rowspan="2">Ch-01</td><td>40009</td><td rowspan="2">Value</td><td rowspan="2">Value in MyDrive® Insight parameter 405</td></tr>
<tr><td>40010</td></tr>
<tr><td rowspan="2">Ch-02</td><td>40011</td><td rowspan="2">Value</td><td rowspan="2">Value in MyDrive® Insight parameter 400</td></tr>
<tr><td>40012</td></tr>
<tr><td rowspan="2">Ch-03</td><td>40013</td><td rowspan="2">Value</td><td rowspan="2">Value in MyDrive® Insight parameter 402</td></tr>
<tr><td>40014</td></tr>
</table>
</div>

**Table 51: Parameter Value Grouping**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Channel number</strong></th><th><strong>Register address</strong></th><th><strong>Description</strong></th><th><strong>Value</strong></th></tr>
<tr><td rowspan="5">Ch-01</td><td>40000</td><td>Slot number</td><td>101</td></tr>
<tr><td>40001</td><td>Parameter number</td><td>405</td></tr>
<tr><td>40002</td><td>Index</td><td>0</td></tr>
<tr><td>40003</td><td rowspan="2">Value</td><td rowspan="2">Value in MyDrive® Insight parameter 405</td></tr>
<tr><td>40004</td></tr>
<tr><td rowspan="5">Ch-02</td><td>40005</td><td>Slot number</td><td>101</td></tr>
<tr><td>40006</td><td>Parameter number</td><td>400</td></tr>
<tr><td>40007</td><td>Index</td><td>0</td></tr>
<tr><td>40008</td><td rowspan="2">Value</td><td rowspan="2">Value in MyDrive® Insight parameter 400</td></tr>
<tr><td>40009</td></tr>
</table>
</div>

<span id="page-42"></span>

**Table 51: Parameter Value Grouping -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Channel number</strong></th><th><strong>Register address</strong></th><th><strong>Description</strong></th><th><strong>Value</strong></th></tr>
<tr><td rowspan="5">Ch-03</td><td>40010</td><td>Slot number</td><td>101</td></tr>
<tr><td>40011</td><td>Parameter number</td><td>402</td></tr>
<tr><td>40012</td><td>Index</td><td>0</td></tr>
<tr><td>40013</td><td rowspan="2">Value</td><td rowspan="2">Value in MyDrive® Insight parameter 402</td></tr>
<tr><td>40014</td></tr>
</table>
</div>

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
