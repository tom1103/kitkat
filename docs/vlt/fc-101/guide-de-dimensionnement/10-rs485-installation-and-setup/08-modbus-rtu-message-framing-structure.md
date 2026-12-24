# 10.8 Modbus RTU Message Framing Structure

## 10.8.1 Modbus RTU Message Byte Format

The controllers are set up to communicate on the Modbus network using RTU (remote terminal unit) mode, with each byte in a telegram containing 2 4-bit hexadecimal characters. The format for each byte is shown in the following table.

**Table 52: Format for Each Byte**

|**Start bit**|**Data byte**|||**Stop/**<br>**parity**|**Stop**|
|---|---|---|---|---|---|

**Table 53: Byte Details**

|Coding system||8-bit binary, hexadecimal 0–9, A–F.<br>2 hexadecimal characters contained in each 8-bit field of the<br>telegram.||||
|---|---|---|---|---|---|
|Bits per byte||l<br>l<br>l<br>l|1 start bit.<br>8 data bits, least significant bit sent first.<br>1 bit for even/odd parity; no bit for no parity.<br>1 stop bit if parity is used; 2 bits if no parity.|||
|Error check field||Cyclic redundancy check (CRC).||||

## 10.8.2 Modbus RTU Telegram Structure

The transmitting device places a Modbus RTU telegram into a frame with a known beginning and ending point. This allows receiving devices to begin at the start of the telegram, read the address portion, determine which device is addressed (or all devices, if the telegram is broadcast), and to recognize when the telegram is completed. Partial telegrams are detected and errors set as a result. Characters for transmission must be in hexadecimal 00–FF format in each field. The drive continuously monitors the network bus, also during silent intervals. When the 1st field (the address field) is received, each drive or device decodes it to determine which device is being addressed. Modbus RTU telegrams addressed to 0 are broadcast telegrams. No response is allowed for broadcast telegrams. A typical telegram frame is shown in the following table.

<span id="page-115"></span>

**Table 54: Typical Modbus RTU Telegram Structure**

|**Start**|**Address**|**Function**|**Data**|**CRC check**|**End**|
|---|---|---|---|---|---|
|T1-T2-T3-T4|8 bits|8 bits|N x 8 bits|16 bits|T1-T2-T3-T4|

## 10.8.3 Start/Stop Field

Telegrams start with a silent period of at least 3.5 character intervals. The silent period is implemented as a multiple of character intervals at the selected network baud rate (shown as Start T1-T2-T3-T4). The 1st field to be transmitted is the device address. Following the last transmitted character, a similar period of at least 3.5 character intervals marks the end of the telegram. A new telegram can begin after this period.

Transmit the entire telegram frame as a continuous stream. If a silent period of more than 1.5 character intervals occurs before completion of the frame, the receiving device flushes the incomplete telegram and assumes that the next byte is the address field of a new telegram. Similarly, if a new telegram begins before 3.5 character intervals after a previous telegram, the receiving device considers it a continuation of the previous telegram. This behavior causes a timeout (no response from the follower), since the value in the final CRC field is not valid for the combined telegrams.

## 10.8.4 Address Field

The address field of a telegram frame contains 8 bits. Valid follower device addresses are in the range of 0–247 decimal. The individual follower devices are assigned addresses in the range of 1–247. 0 is reserved for broadcast mode, which all slaves recognize. A master addresses a follower by placing the follower address in the address field of the telegram. When the follower sends its response, it places its own address in this address field to let the master know which follower is responding.

## 10.8.5 Function Field

The function field of a telegram frame contains 8 bits. Valid codes are in the range of 1–FF. Function fields are used to send telegrams between master and follower. When a telegram is sent from a master to a follower device, the function code field tells the follower what kind of action to perform. When the follower responds to the master, it uses the function code field to indicate either a normal (errorfree) response, or that some kind of error occurred (called an exception response).

For a normal response, the follower simply echoes the original function code. For an exception response, the follower returns a code that is equivalent to the original function code with its most significant bit set to logic 1. In addition, the follower places a unique code into the data field of the response telegram. This code tells the master what kind of error occurred, or the reason for the exception. Also refer to _chapter Function Codes Supported by Modbus RTU_ and _chapter Modbus Exception Codes_ .

## 10.8.6 Data Field

The data field is constructed using sets of 2 hexadecimal digits, in the range of 00–FF hexadecimal. These digits are made up of 1 RTU character. The data field of telegrams sent from a master to a follower device contains additional information which the follower must use to perform accordingly.

The information can include items such as:

- Coil or register addresses.

- The quantity of items to be handled.

- The count of actual data bytes in the field.

## 10.8.7 CRC Check Field

Telegrams include an error-checking field, operating based on a cyclic redundancy check (CRC) method. The CRC field checks the contents of the entire telegram. It is applied regardless of any parity check method used for the individual characters of the telegram. The transmitting device calculates the CRC value and appends the CRC as the last field in the telegram. The receiving device recalculates a CRC during receipt of the telegram and compares the calculated value to the actual value received in the CRC field. 2 unequal values

<span id="page-116"></span>

result in bus timeout. The error-checking field contains a 16-bit binary value implemented as 2 8-bit bytes. After the implementation, the low-order byte of the field is appended first, followed by the high-order byte. The CRC high-order byte is the last byte sent in the telegram.

## 10.8.8 Coil Register Addressing

### 10.8.8.1 Introduction

In Modbus, all data is organized in coils and holding registers. Coils hold a single bit, whereas holding registers hold a 2 byte word (that is 16 bits). All data addresses in Modbus telegrams are referenced to 0. The 1st occurrence of a data item is addressed as item number 0. For example: The coil known as coil 1 in a programmable controller is addressed as coil 0000 in the data address field of a Modbus telegram. Coil 127 decimal is addressed as coil 007Ehex (126 decimal).

Holding register 40001 is addressed as register 0000 in the data address field of the telegram. The function code field already specifies a holding register operation. Therefore, the 4XXXX reference is implicit. Holding register 40108 is addressed as register 006Bhex (107 decimal).

### 10.8.8.2 Coil Register

**Table 55: Coil Register**

|**Coil number**|**Description**|**Signal direction**|
|---|---|---|
|1–16|Drive control word.|Master to follower|
|17–32|Drive speed or setpoint reference range 0x0– 0xFFFF (-200% ... ~200%).|Master to follower|
|33–48|Drive status word.|Follower to master|
|49–64|Open-loop mode: Drive output frequency.<br>Closed-loop mode: Drive feedback signal.|Follower to master|
|65|Parameter write control (master to follower).|Master to follower|
||0 = Parameter changes are written to the RAM of the drive.||
||1 = Parameter changes are written to the RAM and EEPROM of the drive.||
|66–65536|Reserved.|–|

### 10.8.8.3 Drive Control Word (FC Profile)

**Table 56: Drive Control Word (FC Profile)**

|**Coil**|**0**|**1**|
|---|---|---|
|01|Preset reference lsb||
|02|Preset reference msb||
|03|DC brake|No DC brake|
|04|Coast stop|No coast stop|
|05|Quick stop|No quick stop|
|06|Freeze frequency|No freeze frequency|
|07|Ramp stop|Start|
|08|No reset|Reset|
|09|No jog|Jog|
|10|Ramp 1|Ramp 2|
|11|Data not valid|Data valid|

<span id="page-117"></span>

**Table 56: Drive Control Word (FC Profile) - (continued)**

|**Coil**|**0**|**1**|
|---|---|---|
|12|Relay 1 off|Relay 1 on|
|13|Relay 2 off|Relay 2 on|
|14|Set up lsb||
|15|–||
|16|No reversing|Reversing|

### 10.8.8.4 Drive Status Word (FC Profile)

**Table 57: Drive Status Word (FC Profile)**

|**Coil**|**0**|**1**|
|---|---|---|
|33|Control not ready|Control ready|
|34|Drive not ready|Drive ready|
|35|Coast stop|Safety closed|
|36|No alarm|Alarm|
|37|Not used|Not used|
|38|Not used|Not used|
|39|Not used|Not used|
|40|No warning|Warning|
|41|Not at reference|At reference|
|42|Hand-on mode|Auto mode|
|43|Out of frequency range|In frequency range|
|44|Stopped|Running|
|45|Not used|Not used|
|46|No voltage warning|Voltage warning|
|47|Not in current limit|Current limit|
|48|No thermal warning|Thermal warning|

### 10.8.8.5 Address/Registers

**Table 58: Address/Registers**

|**Bus address**|**Bus register**<sup>(1)</sup>|**PLC register**|**Content**|**Access**|**Description**|
|---|---|---|---|---|---|
|0|1|40001|Reserved|–|Reserved for legacy frequency con-<br>verters VLT® 5000 and VLT® 2800.|
|1|2|40002|Reserved|–|Reserved for legacy frequency con-<br>verters VLT® 5000 and VLT® 2800.|
|2|3|40003|Reserved|–|Reserved for legacy frequency con-<br>verters VLT® 5000 and VLT® 2800.|
|3|4|40004|Free|–|–|
|4|5|40005|Free|–|–|

<span id="page-118"></span>

**Table 58: Address/Registers - (continued)**

|**Bus address**|**Bus register**<sup>(1)</sup>|**PLC register**|**Content**|**Access**|**Description**|
|---|---|---|---|---|---|
|5|6|40006|Modbus configu-<br>ration|Read/Write|TCP only. Reserved for Modbus TCP<br>(parameter12-28 Store Data Values<br>and parameter12-29 StoreAlways -<br>stored in, for example, EEPROM).|
|6|7|40007|Last fault code|Read only|Fault code received from parameter<br>database, refer to WHAT 38295 for<br>details.|
|7|8|40008|Last error register|Read only|Address of register with which last<br>error occurred, refer to WHAT 38296<br>for details.|
|8|9|40009|Index pointer|Read/Write|Sub-index of parameter to be ac-<br>cessed. Refer to WHAT 38297 for de-<br>tails.|
|9|10|40010|Parameter0-01<br>Language|Dependent on<br>parameter access|Parameter0-01 Language(Modbus<br>register = 10 parameter number) 20<br>bytes space reserved for parameter<br>in Modbus map.|
|19|20|40020|Free|–|–|
|29|30|40030|Parameter0-03<br>Regional Settings|Dependent on<br>parameter access|Parameter0-03 Regional Settings20<br>bytes space reserved for parameter<br>in Modbus map.|

_1) Value written in the Modbus RTU telegram must be 1 or less than the register number. For example, Read Modbus Register 1 by writing value 0 in the telegram._

## 10.8.9 Access via PCD Write/Read

The advantage of using the PCD write/read configuration is that the controller can write or read more data in 1 telegram. Up to 63 registers can be read or written to via the function code read holding register or write multiple registers in 1 telegram. The structure is also flexible so that only 2 registers can be written to and 10 registers can be read from the controller.

The PCD write list is data sent from the controller to the drive, the data includes control word, reference, and application-dependent data like minimum reference and ramp times, and so on.

**NOTICE**

The control word and reference is always sent in the list from the controller to the drive.

The PCD write list is set up in parameter 8-42 PCD Write Configuration.

The PCD read list is data sent from the drive to the controller like status word, main actual value, and application dependent data like running hours, motor current, and alarm word.

|**NOTICE**|
|---|

The status word and main actual value is always sent in the list from the drive to the controller.

<span id="page-119"></span>

![](../_img/p0119-01.png){width=684px}

**Figure 114: Accessing via PCD write/read**

**NOTICE**

The boxes marked in gray are not changeable, they are default values.

**NOTICE**

The 32-bit parameters must be mapped inside the 32-bit boundaries (PCD2 and PCD3, or PCD4 and PCD5, and so on), where the number is mapped twice to parameter 8-42 PCD Write Configurationor parameter 8-43 PCD Read Configuration.

## 10.8.10 How to Control the Drive

### 10.8.10.1 Introduction

This section describes codes which can be used in the function and data fields of a Modbus RTU telegram.

### 10.8.10.2 Function Codes Supported by Modbus RTU

Modbus RTU supports use of the following function codes in the function field of a telegram:

**Table 59: Function Codes**

|**Function**|**Function code (hex)**|
|---|---|
|Read coils|1|
|Read holding registers|3|
|Write single coil|5|
|Write single register|6|
|Diagnostics|8|
|Get comm. event counter|B|
|Write multiple coils|F|
|Write multiple registers|10|
|Report follower ID|11|

<span id="page-120"></span>

**Table 59: Function Codes - (continued)**

|**Function**|**Function code (hex)**|
|---|---|
|Read/write multiple registers|17|
|Encapsulated Interface Transport|2b|

**Table 60: Subfunction Code of Function Code 8**

|**Function**|**Function code**|**Subfunction code**|**Subfunction**|
|---|---|---|---|
|Diagnostics|8|1|Restart communication.|
|||2|Return diagnostic register.|
|||10|Clear counters and diagnostic register.|
|||11|Return bus message count.|
|||12|Return bus communication error count.|
|||13|Return follower error count.|
|||14|Return follower message count.|

### 10.8.10.3 Modbus Exception Codes

For a full explanation of the structure of an exception code response, refer to <u>10.8.5 Function Field.</u>

**Table 61: Modbus Exception Codes**

|**Code**|**Name**|**Meaning**|
|---|---|---|
|1|Illegal function|The function code received in the query is not an allowable action for the server (or follower). This<br>may be because the function code is only applicable to newer devices and was not implemented in<br>the unit selected. It could also indicate that the server (or follower) is in the wrong state to process<br>a request of this type, for example, because it is not configured and is being asked to return register<br>values.|
|2|Illegal data ad-<br>dress|The data address received in the query is not an allowable address for the server (or follower). More<br>specifically, the combination of reference number and transfer length is invalid. For a controller with<br>100 registers, a request with offset 96 and length 4 succeeds, while a request with offset 96 and<br>length 5 generates exception 02.|
|3|Illegal data<br>value|A value contained in the query data field is not an allowable value for server (or follower). This indi-<br>cates a fault in the structure of the remainder of a complex request, such as that the implied length<br>is incorrect. It does NOT mean that a data item submitted for storage in a register has a value out-<br>side the expectation of the application program, since the Modbus protocol is unaware of the signifi-<br>cance of any value of any register.|
|4|Follower de-<br>vice failure|An unrecoverable error occurred while the server (or follower) was attempting to perform the re-<br>quested action.|
