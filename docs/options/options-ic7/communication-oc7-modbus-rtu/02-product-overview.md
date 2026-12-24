# 2 Product Overview

## 2.1 Modbus RTU Overview

Modbus RTU is a widely used communication protocol that defines how controllers (devices) communicate over a physical network, regardless of the type of network used. The communication process includes how the Modbus RTU responds to requests from another device, and how errors are detected and reported. It also establishes a common format for the layout and contents of telegram fields.

During communications over a Modbus RTU network, the protocol:

- determines how each controller learns its device address.

- recognizes a telegram addressed to it.

- determines which actions to take.

- extracts any data or other information contained in the telegram.

Modbus RTU follows a master-follower communication model. Only the master device can initiate communication, called a query. The follower devices respond to the request by either sending the required data or performing the requested action.

If a reply is required, the controller constructs the reply telegram and sends it. Controllers communicate using a master/follower technique in which only the master can initiate transactions (called queries). Followers respond by supplying the requested data to the master, or by acting as requested in the query. The master can address individual followers, or initiate a broadcast telegram to all followers. Followers return a response to queries that are addressed to them individually. No responses are returned to broadcast queries from the master.

The Modbus RTU protocol establishes the format for the master query by providing the following information:

- The device (or broadcast) address.

- A function code defining the requested action.

- Any data to be sent.

- An error-checking field.

Each device on the network has a unique address. The master includes this address in its message to ensure that only the intended follower responds.

When receiving a request from the master, the follower:

- detects if the message is addressed to it.

- understands the requested action.

- processes any data included in the message.

- builds and sends a reply message to the master, if needed.

The response telegram of the follower device is also constructed using the Modbus protocol. It contains fields confirming the action taken, any data to be returned, and an error-checking field. If an error occurs in receipt of the telegram, or if the follower is unable to perform the requested action, the follower constructs and sends an error message. Alternatively, a timeout occurs.

Fieldbus options for iC7 are integrated in the control board. Modbus RTU can be selected in the configurator when ordering a drive, or alternatively, it can be activated later.

**Table 3: Modbus Model Codes**

|**Model code**|**Description**|
|---|---|
|+BAMR|Modbus RTU|

<span id="page-10"></span>

**Table 4: Modbus RTU Features**

|**Feature**|**Technical data**|
|---|---|
|Cyclic response|5 ms response time per variable (read/write non-persistent storage)|
|Supported Modbus objects|Coils (1 bit): Read-write|
||Input register (16 bits): Read-only|
||Holding register (16 bits): Read-write|
|Configuration|MyDrive® Insight|

## 2.2 Communication Profiles and Objects

### 2.2.1 Overview

Communication profiles are selected in parameter Fieldbus Profile (parameter number 1301).

For Modbus, the fieldbus profile can also be selected via holding register location 1.

**Table 5: Communication Profiles and Supported Applications**

|**Product**|**Application software**|**Profiles**|
|---|---|---|
|iC7-Aqua|Aqua|l<br>iC Speed Profile|
|||l<br>PROFIdrive|
|iC7-HVACR|HVAC|l<br>iC Speed Profile|
|||l<br>PROFIdrive|

### 2.2.2 iC Speed Profile

#### 2.2.2.1 Overview

The iC Speed profile is used with the iC7 series motor applications. The iC Speed profile differs from the PROFIdrive profile, because it does not have a state machine. It is only controlled by the actual state 1/0 of the control bits, not the sequence in which they are manipulated.

#### 2.2.2.2 Control Word

**Table 6: iC Speed Profile Control Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0+1|Preset reference selector|00: Preset reference 1<br>01: Preset reference 2<br>10: Preset reference 3<br>11: Preset reference 4|
|2|Reserved|Reserved for future use.<br>Any control words sent to the device should keep this bit at 0 to ensure<br>compatibility with future extensions of the control word.|
|3|No coast/Coast|0: Causes the drive to immediately coast the motor.<br>1: No function.|
|4|No quick stop/Quick stop|0: Quick stops the drive and ramps down the motor speed to stop as de-<br>fined with the quick stop ramp parameter.<br>1: No function.|

<span id="page-11"></span>

**Table 6: iC Speed Profile Control Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|5|No hold/Hold output frequency|0: Hold the present output frequency (in Hz).<br>1: No function.|
|6|Start/No start|0: Stops the drive and ramps down the motor speed as defined with the<br>ramp-down parameter.<br>1: If the other starting conditions are fulfilled, this selection allows the<br>drive to start the motor.|
|7|Reset|0: No function.<br>0⇒1: Reset faults.<sup>(1)</sup>|
|8|Jog/No jog|0: No function.<br>1: Sets the output frequency to the jog speed defined with the jog speed<br>parameter.|
|9|Ramp select|0: Ramp 1 is active.<br>1: Ramp 2 is active.|
|10|Data valid|0: Ignore the current process data. This is linked to the submodule where<br>the CTW is present. If signals are to be covered, the CTW/STW profile (for<br>example, the iC Speed profile) must be part of the signals list.<br>1: Use process data (controlled by PLC).<br>Use the previously processed data when the data valid bit was true (no<br>control by PLC).|
|11|Reserved|Reserved for future use.|
|12|User-defined|These bits are reserved for application-specific advanced control. Select|
|13|User-defined|the valueCTW bit xfor any input parameter to use this signal for the acti-<br>vation of a selected function. For more information, refer to the_Parameter_|
|14|User-defined|_Descriptions_chapter in the application guide.|
|15|User-defined||

_1) Edge-triggered from 0 to 1 to reset the fault._

#### 2.2.2.3 Status Word

**Table 7: iC Speed Profile Status Word Bits**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Control ready|0 = The device controls are not ready and do not react to process data.<br>1 = The device controls are ready and react to process data.|
|1|Frequency converter ready|0 = The frequency converter is not ready for operation. This status does<br>not involve faults and warnings as they are indicated in their respective<br>bits elsewhere.<br>1 = The frequency converter is ready for operation.|
|2|Coast|0 = The frequency converter has an active coast signal and has released<br>the motor.<br>1 = There are no active coast signals, and the motor can start when a start<br>signal is given.|
|3|Fault|0 = There are no faults.<br>1 = A fault has occurred, and an acknowledge signal is required to re-es-<br>tablish operation.|

<span id="page-12"></span>

**Table 7: iC Speed Profile Status Word Bits -** (continued)

|**Bit number**|**Name**|**Description**|
|---|---|---|
|4|Reserved|Reserved.|
|5|Reserved|Reserved.|
|6|Reserved|Reserved.|
|7|Warning|0 = There are no warnings.<br>1 = A warning is active.|
|8|Speed=reference|0 = The motor runs, but the current speed is different from the current<br>speed reference, for example, while the speed ramps up or down during<br>start or stop.<br>1 = The current motor speed matches the current speed reference within<br>a given tolerance. The tolerance is product-specific.|
|9|Bus control/Local operation|0 = The device does not react on commands from the fieldbus, for 1 of the<br>following reasons:<br>l<br>CTW bit 10 = 0.<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|
|10|Frequency limit|0 = The output frequency has exceeded the defined motor limits.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group5.8.3<br>Speed Limits and Monitors.|
|11|Operation|0 = There are no active start requests, and the process does not run. The<br>motor is coasted and is not started.<br>1 = The process is running, and the motor can be running or start at any<br>time.|
|12|Reserved|Reserved.|
|13|Reserved|Reserved.|
|14|User-defined|These bits are reserved for application-specific advanced control. For|
|15|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|

### 2.2.3 PROFIdrive - Standard Telegram 1

#### 2.2.3.1 Overview

Standard telegram 1 is implemented according to PROFIdrive Application Class 1 profile as defined in the PROFIdrive standard and state machine diagram. It can be used with iC7 series motor applications.

<span id="page-13"></span>

#### 2.2.3.2 Control Word

**Table 8: Control Word Bits in PROFIdrive Standard Telegram 1**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|On-Off|0: Off.<br>1: On.|
|1|Coast stop|0: Coast stop.<br>1: No coast stop.|
|2|Quick stop|0: Quick stop.<br>1: No quick stop.|
|3|Operation|0: Disable operation.<br>1: Enable operation.|
|4|Ramp generator|0: Reset ramp generator. The output of the RFG is set to 0. The drive decel-<br>erates along the current limit or along the voltage limit of the DC link.<br>1: Enable ramp generator (RFG).|
|5|Freeze|0: Freeze ramp generator. Freezes the present output frequency (in Hz).<br>1: Unfreeze ramp generator.|
|6|Enable setpoint|0: Disable setpoint.<br>1: Enable setpoint.|
|7|Fault acknowledge|0: No function.<br>0⇒1: Acknowledge faults.<sup>(1)</sup>|
|8|Jog 1|0: Jog 1 off.<br>1: Jog 1 on.<br>Operation is enabled, drive is at standstill, and STW1 bit 4, 5, 6: 0. The<br>drive runs up along the ramp to jogging setpoint 1.|
|9|Jog 2|0: Jog 2 off.<br>1: Jog 2 on.<br>Operation is enabled, drive is at standstill, and STW1 bit 4, 5, 6: 0. The<br>drive runs up along the ramp to jogging setpoint 2.|
|10|Control by PLC|0: Ignores the current process data. This is linked to a submodule where<br>the CTW is present. If signals are to be covered, the CTW/STW profile (for<br>example, the iC Speed Profile) must be part of the signals list.<br>1: Uses process data (controlled by PLC).|
|11|–|Reserved|
|12|User-defined|These bits are reserved for application-specific advanced control. For|
|13|User-defined|more information, refer to the_Parameter Descriptions_chapter in the appli-<br>cation guide.|
|14<br>15|User-defined<br>User-defined||

_1) Acknowledging is edge-triggered, when changing from logic 0 to logic 1._

<span id="page-14"></span>

#### 2.2.3.3 Status Word

**Table 9: Status Word Bits in PROFIdrive Standard Telegram 1**

|**Bit number**|**Name**|**Description**|
|---|---|---|
|0|Ready to switch on|0 = Not ready to switch on.<br>1 = Ready to switch on.|
|1|Ready to operate|0 = Not ready to operate.<br>1 = Ready to operate.|
|2|Operation enabled|0 = Operation disabled.<br>1 = Operation enabled.|
|3|Operation fault|0 = No fault.<br>1 = Fault present.|
|4|Coast stop|0 = Coast stop activated (OFF2).<br>1 = Coast stop not activated (No OFF2).|
|5|Quick stop|0 = Quick stop activated (OFF3).<br>1 = Quick stop not activated (No OFF3).|
|6|Switching on inhibited|0 = Switching on not inhibited.<br>1 = Switching on inhibited.|
|7|Warning|0 = There are no warnings.<br>1 = A warning has occurred.|
|8|Speed=reference/Speed<>reference|0 = The motor runs, but the current speed is different from the current<br>speed reference. This can happen, for example, when the speed ramps up<br>or down during start or stop.<br>1 = The current motor speed matches the current speed reference within<br>a given tolerance. The tolerance is product specific.|
|9|Bus control/Local operation|0 = The device does not react on commands from fieldbus, because of<br>one of the following reasons:<br>l<br>CTW bit 10 = 0.<br>l<br>HMI is in local mode.<br>l<br>MyDrive® Insight has taken control.<br>l<br>Control places do not include fieldbus.<br>1 = The device is controlled and reacting to I/O and process data.|
|10|Frequency limit ok/Out of frequency limit|0 = The output frequency has exceeded the defined motor limits given by<br>parameters.<br>1 = The output frequency is within the defined motor limits.<br>The speed limits are set with the parameters in parameter group5.8.3<br>Speed Limits and Monitors.|
|11|User-defined|These bits enable the mapping of application functionality of the drive to|
|12|User-defined|the status word. Mapping is done through parameters. For more informa-<br>i f  h_P Dii_h i h lii id|
|13|User-defined|ton, reer to te_arameter escrptons_capter n te appcaton gue.|
|14|User-defined||
|15|User-defined||

<span id="page-15"></span>

#### 2.2.3.4 PROFIdrive State Machine

In the PROFIdrive control profile, the control bits perform different functions:

- 0–3 perform the basic startup and power-down functions.

- 4–10 perform application-oriented control.

- 12–15 can be configured for different purposes.

See <u>Figure 1</u> for the basic state transition diagram, where control bits 0–3 control the transitions and the corresponding status bit indicates the actual state. The black dots indicate the priority of the control signals. Fewer dots indicate lower priority, and more dots indicate higher priority.

The general state diagram is defined in the PROFIdrive standard.

![](_img/p0015-08.png){width=682px}

**Figure 1: General State Diagram**

## 2.3 Network Topology

Communication interface X4 is used for the RS-485 fieldbus connection.

RS-485 is a 2-wire bus interface compatible with multi-drop network topology, that is, nodes can be connected as a bus, or via drop cables from a common trunk line.

A total of 32 nodes can be connected to 1 network segment. Repeaters divide network segments.

IMPORTANT: Each repeater functions as a node within the segment in which it is installed. Each node connected within a given network must have a unique node address across all segments.

<span id="page-16"></span>

**NOTICE**

Installing drives or power converters of different current ratings in line topology may result in unwanted power-off behavior.

- Mount the drives or power converters with the longest discharge time first in the line topology. In normal operation, the drives or power converters with bigger current ratings have a longer discharge time.

## 2.4 Modbus RTU Message Framing Structure

### 2.4.1 Modbus RTU Telegram Structure

The transmitting device places a Modbus RTU telegram into a frame with a known beginning and ending point. This allows receiving devices to begin at the start of the telegram, read the address portion, determine which device is addressed (or all devices, if the telegram is broadcast), and to recognize when the telegram is completed. Partial telegrams are detected and errors set as a result. Characters for transmission must be in hexadecimal 00–FF format in each field. The drive continuously monitors the network bus, also during silent intervals. When the 1st field (the address field) is received, each drive or device decodes it to determine which device is being addressed. Modbus RTU telegrams addressed to 0 are broadcast telegrams. No response is allowed for broadcast telegrams. A typical telegram frame is shown in the following table.

**Table 10: Typical Modbus RTU Telegram Structure**

|**Start**|**Address**|**Function**|**Data**|**CRC check**|**End**|
|---|---|---|---|---|---|
|T1-T2-T3- T4|8 bits|8 bits|N x 8 bits|16 bits|T1-T2-T3- T4|

### 2.4.2 Start/Stop Field

Telegrams start with a silent period of at least 3.5 character intervals. The silent period is implemented as a multiple of character intervals at the selected network baud rate (shown as Start T1-T2-T3-T4). The 1st field to be transmitted is the device address. Following the last transmitted character, a similar period of at least 3.5 character intervals marks the end of the telegram. A new telegram can begin after this period.

Transmit the entire telegram frame as a continuous stream. If a silent period of more than 1.5 character intervals occurs before completion of the frame, the receiving device flushes the incomplete telegram and assumes that the next byte is the address field of a new telegram. Similarly, if a new telegram begins before 3.5 character intervals after a previous telegram, the receiving device considers it a continuation of the previous telegram. This behavior causes a timeout (no response from the follower), since the value in the final CRC field is not valid for the combined telegrams.

### 2.4.3 Address Field

The address field of a telegram frame contains 8 bits. Valid follower device addresses are in the range of 0–247 decimal. The individual follower devices are assigned addresses in the range of 1–247. 0 is reserved for broadcast mode, which all followers recognize. A master addresses a follower by placing the follower address in the address field of the telegram. When the follower sends its response, it places its own address in this address field to let the master know which follower is responding.

### 2.4.4 Function Field

The function field of a telegram frame contains 8 bits. Valid codes are in the range of 1–FF. Function fields are used to send telegrams between master and follower. When a telegram is sent from a master to a follower device, the function code field tells the follower what kind of action to perform. When the follower responds to the master, it uses the function code field to indicate either a normal (error free) response, or that some kind of error occurred (called an exception response).

For a normal response, the follower simply echoes the original function code. For an exception response, the follower returns a code that is equivalent to the original function code with its most significant bit set to logic 1. In addition, the follower places a unique code into the data field of the response telegram. This code tells the master what kind of error occurred, or the reason for the exception. Also refer to <u>2.5.3.1 Supported Modbus RTU Function Codes and 2.5.6.1 Typical Response Codes.</u>

<span id="page-17"></span>

### 2.4.5 Data Field

The data field is constructed using sets of 2 hexadecimal digits, in the range of 00–FF hexadecimal. These digits are made up of 1 RTU character. The data field of telegrams sent from a master to a follower device contains additional information which the follower must use to perform accordingly.

The information can include items such as:

- Coil or register addresses.

- The quantity of items to be handled.

- The count of actual data bytes in the field.

### 2.4.6 CRC Check Field

Telegrams include an error-checking field, operating based on a cyclic redundancy check (CRC) method. The CRC field checks the contents of the entire telegram. It is applied regardless of any parity check method used for the individual characters of the telegram. The transmitting device calculates the CRC value and appends the CRC as the last field in the telegram. The receiving device recalculates a CRC during receipt of the telegram and compares the calculated value to the actual value received in the CRC field. 2 unequal values result in bus timeout. The error-checking field contains a 16-bit binary value implemented as 2 8-bit bytes. After the implementation, the low-order byte of the field is appended first, followed by the high-order byte. The CRC high-order byte is the last byte sent in the telegram.

## 2.5 Modbus Features

### 2.5.1 Data Objects

**Table 11: Supported Object Types**

|**Object type**|**Access**|**Size**|
|---|---|---|
|Coil|Read/write|1 bit|
|Input register|Read only|16 bits|
|Holding register|Read/write|16 bits|

**Table 12: Modbus RTU Frame Components**

|**Component**|**Size (bytes)**|**Description**|
|---|---|---|
|Follower Address|1|Identifies the target device.|
|Function Code|1|Specifies the operation, for example, read/write.|
|Data Field|0–252|Variable length depending on function and data.|
|CRC|2|Cyclic Redundancy Check for error detection.|

- Minimum frame size: 4 bytes, for example, a simple read with no data.

- Maximum frame size: 256 bytes (1 + 1 + 252 + 2)

### 2.5.2 Follower Address

FollowerAddress is the address of the device. It can take a value from 0 to 247; addresses from 248 to 255 are reserved.

<span id="page-18"></span>

### 2.5.3 Function Codes

#### 2.5.3.1 Supported Modbus RTU Function Codes

The function code of a message frame contains 8 bits. Valid codes are in the range of 1–FF. Use function codes to send messages between client and server. When a message is sent from a client to a server device, the function code tells the server which action to perform. When the server responds to the client, it uses the function code to indicate either a normal (error-free) response, or that some error occurred (called an exception response). For a normal response, the server echoes the original function code. For an exception response, the server returns a code that is equivalent to the original function code with its most significant bit set to logic 1. Furthermore, the server places a unique code into the data field of the response message. It tells the client which error occurred, or the reason for the exception.

**Table 13: Supported Function Codes**

|**Function**|**code**|**Object type**|**Access type**|**Address range**|
|---|---|---|---|---|
|**Dec**|**Hex**||||
|1|1|Read coils|Discrete (1 bit)|00001–09999|
|3|3|Read multiple holding registers|Register (16 bit)|40001–49999|
|4|4|Read input registers|Register (16 bit)|30001–39999|
|5|5|Write single coils|Discrete (1 bit)|00001–09999|
|6|6|Write single holding register|Register (16 bit)|40001–49999|
|15|F|Write multiple coils|Discrete (1 bit)|00001–09999|
|16|10|Write multiple holding registers|Register (16 bit)|40001–49999|
|23|17|Read/write multiple registers|Register (16 bit)|40001–49999|
|43|28|Read device ident|MEI|–|

#### 2.5.3.2 Read Coil Status (01 hex)

##### Description

This function reads the ON/OFF status of discrete outputs (coils) in the drive. Broadcast is never supported for reads.

##### Query

The query telegram specifies the starting coil and quantity of coils to be read. Coil addresses start at 0, that is, coil 33 is addressed as 32.

Example: request to read coils 33–48 (status word) from follower device 01.

**Table 14: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|01 (read coils)|
|Starting address HI|00|
|Starting address LO|20 (32 decimals) coil 33|
|Number of points HI|00|
|Number of points LO|10 (16 decimals)|
|Error check (CRC)|–|

Response

<span id="page-19"></span>

iC7 Series Modbus RTU > Operating Guide > Product Overview

The coil status in the response telegram is packed as 1 coil per bit of the data field. Status is indicated as: 1 = ON; 0 = OFF. The lsb of the 1st data byte contains the coil addressed in the query. The other coils follow toward the high-order end of this byte, and from low order to high order in subsequent bytes.

If the returned coil quantity is not a multiple of 8, the remaining bits in the final data byte are padded with values 0 (toward the highorder end of the byte). The byte count field specifies the number of complete bytes of data.

**Table 15: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|01 (read coils)|
|Byte count|02 (2 bytes of data)|
|Data (coils 40–33)|07|
|Data (coils 48–41)|06 (STW = 0607hex)|
|Error check (CRC)|–|

NOTE: Coils and registers are addressed explicitly with an offset of -1 in Modbus. For example, coil 33 is addressed as coil 32.

#### 2.5.3.3 Read Holding Registers (03 hex)

##### Description

This function reads the contents of holding registers in the follower.

##### Query

The query telegram specifies the starting register and quantity of registers to be read. Register addresses start at 0, that is, registers 1–4 are addressed as 0–3.

Example: read parameter 5.8.3.3 Maximum Speed Limit (parameter number 1722), mapped as 2 consecutive floating points to holding registers 3029 and 3030.

**Table 16: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|03 (Read holding registers)|
|Starting address HI|0B (Register address 3029)|
|Starting address LO|D5 (Register address 3029)|
|Number of points HI|00|
|Number of points LO|02 – (5.8.3.3 Maximum Speed Limitis 32 bits long, that is, 2 regis-<br>ters.)|
|Error check (CRC)|–|

##### Response

The register data in the response telegram is packed as 2 bytes per register, with the binary contents right justified within each byte. For each register, the 1st byte contains the high-order bits, and the 2nd contains the low-order bits.

Example: 00004248 = 50 Hz as 32-bit floating point with little-endian byte swap.

<span id="page-20"></span>

**Table 17: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|03|
|Byte count|04|
|Data HI (register 3030)|00|
|Data LO (register 3030)|00|
|Data HI (register 3031)|42|
|Data LO (register 3031)|48|
|Error check (CRC)|–|

#### 2.5.3.4 Read Input Registers (04 hex)

##### Description

This function reads the binary contents of input registers in the follower.

##### Query

The query message specifies the starting register and the quantity of registers to be read. Register addresses start at 0, that is, registers 1– 4 are addressed as 0–3.

Example: read parameter 5.8.3.3 Maximum Speed Limit (parameter number 1722), mapped as 2 consecutive floating points to holding registers 20 and 21.

**Table 18: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|1|
|Function|04 (read input registers)|
|Starting address HI|0B (register address 3029)|
|Starting address LO|D5 (register address 3029)|
|Number of points HI|0|
|Number of points LO|Parameter5.8.3.3 Maximum Speed Limit(parameter number<br>1722), mapped as 2 consecutive floating points to holding regis-<br>ters 20 and 21.|
|Error check (CRC)|-–|

##### Response

The register data in the response message are packed as 2 bytes per register, with the binary contents right justified within each byte. For each register, the 1st byte contains the high order bits and the 2nd contains the low-order bits.

Example: hex 00004248 = 50 Hz as 32-bit floating point with little-endian byte swap.

**Table 19: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|1|
|Function|4|
|Byte count|4|

<span id="page-21"></span>

**Table 19: Response -** (continued)

|**Field name**|**Example (hex)**|
|---|---|
|Data HI (register 3030)|0|
|Data LO (register 3030)|0|
|Data HI (register 3031)|42|
|Data LO (register 3031)|48|
|Error check (CRC)|–|

#### 2.5.3.5 Write Single Coil (05 hex)

##### Description

This function writes the coil to either ON or OFF. When broadcast, the function writes the same coil references in all attached followers.

##### Query

The query telegram specifies the coil 65 (parameter write control) to be written. Coil addresses start at 0, that is, coil 65 is addressed as 64. Write data = 00 00 hex (OFF) or FF 00 hex (ON).

**Table 20: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|05 (write single coil)|
|Coil address HI|00|
|Coil address LO|40 (64 decimal) Coil 65|
|Write data HI|FF|
|Write data LO|00 (FF 00 = ON)|
|Error check (CRC)|–|

##### Response

The normal response is an echo of the query, returned after the coil state has been written.

**Table 21: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|05|
|Write data HI|FF|
|Write data LO|00|
|Quantity of coils HI|00|
|Quantity of coils LO|01|
|Error check (CRC)|–|

#### 2.5.3.6 Write Single Holding Register (06 hex)

##### Description

This function presets a value into a single holding register.

<span id="page-22"></span>

##### Query

The query telegram specifies the register reference to be preset. Register addresses start at 0, that is, register 1 is addressed as 0.

Example: set parameter 5.4.2.16 Operation Mode (parameter number 2500), mapped as Single Unsigned to holding register 1000 to Process Control (value 21 decimal).

**Table 22: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|06|
|Starting address HI|03 (register address 999)|
|Starting address LO|E7 (register address 999)|
|Preset data HI|00|
|Preset data LO|15|
|Error check (CRC)|–|

##### Response

The normal response is an echo of the query, returned after the register contents have been passed.

**Table 23: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|06|
|Register address HI|03|
|Register address LO|E7|
|Preset data HI|00|
|Preset data LO|15|
|Error check (CRC)|–|

#### 2.5.3.7 Write Multiple Coils (0F hex)

##### Description

This function writes each coil in a sequence of coils to either on or off. When broadcasting, the function writes the same coil references in all attached followers.

##### Query

The query telegram specifies the coils 17–32 (speed setpoint) to be written.

NOTE: Coil addresses start at 0, that is, coil 17 is addressed as 16.

**Table 24: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|0F (write multiple coils)|
|Coil address HI|00|

<span id="page-23"></span>

|**Field name**|**Example (hex)**|
|---|---|
|Coil address LO|10 (coil address 17)|
|Quantity of coils HI|00|
|Quantity of coils LO|10 (16 coils)|
|Byte count|02|
|Write data HI (Coils 8–1)|20|
|Write data LO (Coils 16–9)|00 (reference = 2000 hex)|
|Error check (CRC)|–|

##### Response

The normal response returns the follower address, function code, starting address, and quantity of coils written.

**Table 25: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01 (drive address)|
|Function|0F (write multiple coils)|
|Coil address HI|00|
|Coil address LO|10 (coil address 17)|
|Quantity of coils HI|00|
|Quantity of coils LO|10 (16 coils)|
|Error check (CRC)|–|

#### 2.5.3.8 Write Multiple Holding Registers (10 hex)

##### Description

This function presets values into a sequence of holding registers.

##### Query

The query telegram specifies the register references to be written.

Example: set parameter 4.2.2.3 Nominal Current (parameter number 400), mapped as 2 consecutive floating points to holding register 1500 to 7.38 A.

**Table 26: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|10|
|Starting address HI|05|
|Starting address LO|DB|
|Number of registers HI|00|
|Number of registers LO|02|
|Byte count|04|
|Write data HI (Register 4: 1049)|28|

<span id="page-24"></span>

|**Field name**|**Example (hex)**|
|---|---|
|Write data LO (Register 4: 1049)|F6|
|Write data HI (Register 4: 1050)|40|
|Write data LO (Register 4: 1050)|40|
|Error check (CRC)|–|

##### Response

The normal response returns the follower address, function code, starting address, and quantity of registers preset.

**Table 27: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|10|
|Starting address HI|05|
|Starting address LO|DB|
|Number of registers HI|00|
|Number of registers LO|02|
|Error check (CRC)|–|

#### 2.5.3.9 Read/Write Multiple Registers (17 hex)

##### Description

This function code performs a combination of 1 read operation and 1 write operation of holding registers in a single Modbus transaction. The write operation is performed before the read operation.

##### Query

The query message specifies the starting address and number of holding registers to be read as well as the starting address, number of holding registers, and the data to be written. Holding registers are addressed starting at 0.

Example: request to set parameter 4.2.2.2 Motor Current to 738 (7.38 A) and read parameter 5.8.3.1 Maximum Speed Limit which has the value 50000 (50 Hz). Both parameters are mapped as Two Consecutive Float, little-endian byte swap.

**Table 28: Query**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|17|
|Reading starting address HI|0B (Register 3030)|
|Reading starting address LO|D5 (Register 3030)|
|Quantity to read HI|00|
|Quantity to read LO|02 (Parameter5.8.3.1 Maximum Speed Limitis 32 bits long, that is,<br>2 registers.)|
|Write starting address HI|05 (Register 1500)|
|Write starting address LO|DB (Regster1500)|
|Quantity to write HI|00|

<span id="page-25"></span>

|**Field name**|**Example (hex)**|
|---|---|
|Quantity to write LO|02|
|Write byte count|04|
|Write registers value HI|04|
|Write registers value LO|28|
|Write registers value HI|F6|
|Write registers value LO|40|
|Error check (CRC)|–|

##### Response

The normal response contains the data from the group of registers that were read. The byte count field specifies the quantity of bytes to follow in the read data field.

**Table 29: Response**

|**Field name**|**Example (hex)**|
|---|---|
|Follower address|01|
|Function|17|
|Byte count|04|
|Read registers value HI|00|
|Read registers value LO|00|
|Read registers value HI|42|
|Read registers value LO|48|
|Error check (CRC)|–|

#### 2.5.3.10 Read Device Identity (2B HEX)

The Read Device Identity function code is for tunneling service requests through Modbus PNUs. iC7 series drives support Modbus Encapsulated Interface (MEI) type 14 for transmitting device identification information. All information used to generate the reply is read from related manifest items.

**Table 30: Request Structure**

|Function code|0x2B|
|---|---|
|MEI type|0x0E|
|MEI type specific data|Object ID|
||SeeTable<br>31<br>.|

**Table 31: Object IDs**

|**Object ID**|**Object name/description**|**Type**|**M/O**|**Category**|
|---|---|---|---|---|
|0x00|VendorName|ASCII String|Mandatory|Basic|
|0x01|ProductCode|ASCII String|Mandatory||
|0x02|MajorMinorRevision|ASCII String|Mandatory||

<span id="page-26"></span>

**Table 31: Object IDs -** (continued)

|**Object ID**|**Object name/description**|**Type**|**M/O**|**Category**|
|---|---|---|---|---|
|0x03|VendoreUrl|ASCII String|Optional|Regular|
|0x04|ProductName|ASCII String|Optional||
|0x05|ModelName|ASCII String|Optional||
|0x06|UserApplicationName|ASCII String|Optional||
|0x07–0x7F|Reserved|–|Optional|Extended|
|0x80–0xFF|Private objects can be defined op-<br>tionally. The range 0x80–0xFF is<br>product-dependent.|Device-dependent|Optional||

### 2.5.4 Data Field

The data field is a crucial part of the message frame. It contains the actual information being transmitted between devices. Its structure and content vary depending on the function code used in the message.

- Read requests include starting address and quantity.

- Write requests include starting address, quantity, byte count, and values.

- Can be up to 252 bytes.

### 2.5.5 Cyclic Redundancy Check (CRC)

The Cyclic Redundancy Check (CRC) in Modbus RTU is a 16-bit checksum used to detect errors in transmitted messages. It ensures that the data received by a follower or master device is exactly what was sent.

- 16-bit checksum (2 bytes).

- Ensures message integrity.

- Calculated using a standard Modbus polynomial.

### 2.5.6 Error Handling

#### 2.5.6.1 Typical Response Codes

In Modbus RTU communication, the follower device sends responses to the master device requests. Typical response codes include:

- Success response: The follower device successfully processes the request and returns the requested data or confirmation. This includes the function code and the relevant data or status.

- Error response: If the follower device encounters an error, it sends an exception response. The function code in the response is the original function code plus 0x80, followed by an exception code indicating the error type. Common exception codes include:

   - **01: Illegal Function** : The function code is not supported.

   - **02: Illegal Data Address** : The data address is not valid.

   - **03: Illegal Data Value** : The data value is not allowable.

   - **04: Follower Device Failure** : An unrecoverable error has occurred.

For more information about the exception codes, see <u>Table 32.</u>

<span id="page-27"></span>

**Table 32: Modbus Exception Codes**

|**Code**|**Name**|**Meaning**|
|---|---|---|
|01|Illegal function|The function code received in the query is not an allowable action for the server (or follower). This may<br>be because the function code is only applicable to newer devices and was not implemented in the unit<br>selected. It could also indicate that the server (or follower) is in the wrong state to process a request of<br>this type, for example, because it is not configured and is being asked to return register values.|
|02|Illegal data ad-<br>dress|The data address received in the query is not an allowable address for the server (or follower). More<br>specifically, the combination of reference number and transfer length is invalid. For a controller with<br>100 registers, a request with offset 96 and length 4 succeeds, while a request with offset 96 and length<br>5 generates exception 02.|
|03|Illegal data value|A value contained in the query data field is not an allowable value for the server (or follower). This indi-<br>cates a fault in the structure of the remainder of a complex request, such as that the implied length is<br>incorrect. It does not mean that a data item submitted for storage in a register has a value outside the<br>expectation of the application program, since the Modbus protocol is unaware of the significance of<br>any value of any register.|
|04|Follower device<br>failure|An unrecoverable error occurred while the server (or follower) was attempting to perform the re-<br>quested action. If the code occurs while accessing the parameter values in the drive, detailed informa-<br>tion about the latest exception can be read from Holding Register 0007. This register may contain 1 of<br>the detailed error codes regarding the latest Modbus exception.|

#### 2.5.6.2 Error Handling and CRC Calculation

Each frame includes a 2-byte CRC value for error detection, computed using a polynomial algorithm to ensure data integrity during communication. Proper CRC handling is crucial for reliable Modbus operations, preventing data corruption and ensuring accurate device control.

<span id="page-28"></span>
