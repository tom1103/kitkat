# 4 Control

## 4.1 Modbus TCP Function Codes for Function and Data Fields

Modbus TCP supports the use of the following function codes in the function field of a message.

**Table 6: Function Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Function code</strong></th></tr>
<tr><td>Read holding registers</td><td>3 hex</td></tr>
<tr><td>Write single register</td><td>6 hex</td></tr>
<tr><td>Write multiple registers</td><td>10 hex</td></tr>
<tr><td>Get comm. event counter</td><td>B hex</td></tr>
<tr><td>Report follower ID</td><td>11 hex</td></tr>
<tr><td>Read/write multiple registers</td><td>17 hex</td></tr>
</table>
</div>

**Table 7: Sub-function Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Function code</strong></th><th><strong>Sub-function code</strong></th><th><strong>Sub-function</strong></th></tr>
<tr><td rowspan="7">Diagnostics</td><td rowspan="7">8</td><td>1</td><td>Restart communication.</td></tr>
<tr><td>2</td><td>Return diagnostic register.</td></tr>
<tr><td>10</td><td>Clear counters and diagnostic register.</td></tr>
<tr><td>11</td><td>Return bus message count.</td></tr>
<tr><td>12</td><td>Return bus communication er-ror count.</td></tr>
<tr><td>13</td><td>Return bus exception error count.</td></tr>
<tr><td>14</td><td>Return slave message count.</td></tr>
</table>
</div>

## 4.2 Modbus TCP Message Framing Structure

### 4.2.1 Handling of Object Messages

Messaging is supported in both peer-to-peer and client/server configured networks. In both cases, object messages are communicated serially in the "data" portion of the Modbus protocol of each message transaction. A message consists of the MBAP header followed by the PDU (protocol data unit). The MBAP header consists of 7 bytes.

**Table 8: MBAP Header**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Size (bytes)</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Transaction identifier</td><td>2</td><td>Used to match the response with the re-quest.</td></tr>
<tr><td>Protocol identifier</td><td>2</td><td>Always 0x0000 for Modbus TCP.</td></tr>
<tr><td>Length</td><td>2</td><td>Number of remaining bytes in the message (unit identifier + PDU).</td></tr>
<tr><td>Unit identifier</td><td>1</td><td>Used for bridging to serial devices (like Modbus RTU). Usually, set to 0xFF or 0x01.</td></tr>
</table>
</div>

<span id="page-20"></span>

**Table 9: PDU (Protocol Data Unit)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Size (bytes)</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Function code</td><td>1</td><td>Defines the Modbus operation, for exam-ple, 0x03 for Read Holding Registers.</td></tr>
<tr><td>Data</td><td>Variable</td><td>Depends on the function, for example, reg-ister address, quantity, and values.</td></tr>
</table>
</div>

Example: Modbus TCP request frame

Reading Holding Registers (function code 0x03) request:

**Table 10: Example, Modbus TCP Frame**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Field</strong></th><th><strong>Value</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Transaction ID</td><td>0x0001</td><td>–</td></tr>
<tr><td>Protocol ID</td><td>0x0000</td><td>Always 0</td></tr>
<tr><td>Length</td><td>0x0006</td><td>6 bytes to follow (1 byte unit + 5 bytes PDU)</td></tr>
<tr><td>Unit ID</td><td>0x01</td><td>Follower address</td></tr>
<tr><td>Function code</td><td>0x03</td><td>Read holding registers</td></tr>
<tr><td>Starting address</td><td>0x000A</td><td>Start at register 10</td></tr>
<tr><td>Quantity</td><td>0x0002</td><td>Read 2 registers</td></tr>
</table>
</div>

The frame will be 00 01 00 00 00 06 01 03 00 0A 00 02.

### 4.2.2 Function Codes

The function code of a message frame contains 8 bits. Valid codes are in the range of 1–FF. Use function codes to send messages between client and server. When a message is sent from a client to a server device, the function code tells the server which action to perform. When the server responds to the client, it uses the function code to indicate either a normal (error-free) response, or that some error occurred (called an exception response). For a normal response, the server echoes the original function code. For an exception response, the server returns a code that is equivalent to the original function code with its most significant bit set to logic 1. Furthermore, the server places a unique code into the data field of the response message. It tells the client which error occurred, or the reason for the exception.

### 4.2.3 Data Field

The data field is constructed using sets of 2 hexadecimal digits in the range of 00–FF hexadecimal. These digits are made up of 1 TCP character. The data field of messages sent from a client to a server device contains extra information, which the server must use to act as defined by the function code. It can include items such as coil, or register addresses, the quantity of items to be handled, and the count of actual data bytes in the field.

### 4.2.4 Parameter Handling

The PNU (parameter number) is translated from the register address contained in the Modbus read or write message. The parameter number is translated to Modbus as (10 x parameter number) decimal.

##### Examples

- Reading parameter 3-12 Catch up/Slow Down Value (16 bit): The holding register 3120 holds the values of the parameters. A value of 1352 (decimal) means that the parameter is set to 12.52%.

- Reading parameter 3-14 Preset Relative Reference (32 bit): The holding registers 3410 and 3411 hold the parameters’ values. A value of 11300 (decimal) means that the parameter is set to 1113.00.

<span id="page-21"></span>

For information on the parameters, size, and conversion index, see the programming guide of the drive.

### 4.2.5 Storage of Data

The coil 65 decimal determines whether data written to the drive is stored in EEPROM and RAM (coil 65 = 1), or only in RAM (coil 65 = 0).

### 4.2.6 Parameter Index

Some parameters in the drive are array parameters, for example, parameter 12-21 Process Data Write. Since Modbus does not support arrays in the holding registers, the drive has reserved the holding register 9 as a pointer to the array. Before reading or writing an array parameter, set the holding register 009 or 008. Setting the holding register to the value of 2 causes all following read/write to array parameters to be to the index 2.

**Example:** Set parameter 12-21 Process Data Write index 2 to the value [1613] Frequency.

1. Write [2] to parameter index register 009 or 008.

2. Write [1613] to holding register 12210 or 12209.

3. Write [0] to parameter index register 009 to set it back to default 0.

NOTE:

- The device uses a finite state machine. If index 009 is not reset, the device assumes that an indexed parameter is still being addressed. Any subsequent access to a non-indexed register is interpreted incorrectly and issues _Modbus Exception Code 4 Slave Device Failure_ .

- After a power cycle, register 009 (parameter index) is reset to its default value of 0.

### 4.2.7 Text Blocks

Parameters stored as text strings are accessed in the same way as the other parameters. The maximum text block size is 20 characters. If a read request for a parameter is for more characters than the parameter stores, the response is truncated. If the read request for a parameter is for fewer characters than the parameter stores, the response is space filled.

### 4.2.8 Conversion Factor

A parameter value can only be transferred as a whole number. To transfer decimals, use a conversion factor.

### 4.2.9 Modbus Exception Codes

For a full explanation of the structure of an exception code response, refer to 4.2.1 <u>Handling of Object Messages.</u>

**Table 11: Modbus Exception Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Name</strong></th><th><strong>Meaning</strong></th></tr>
<tr><td>1</td><td>Illegal function</td><td>The function code received in the query is not an allowable action for the server (or follower). This may be because the function code is only applicable to newer devices and was not implemented in the unit selected. It could also indicate that the server (or follower) is in the wrong state to process<br>a request of this type, for example, because it is not configured and is being asked to return register values.</td></tr>
<tr><td>2</td><td>Illegal data ad-dress</td><td>The data address received in the query is not an allowable address for the server (or follower). More specifically, the combination of reference number and transfer length is invalid. For a controller with 100 registers, a request with offset 96 and length 4 succeeds, while a request with offset 96 and length 5 generates exception 02.</td></tr>
</table>
</div>

<span id="page-22"></span>

**Table 11: Modbus Exception Codes -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Name</strong></th><th><strong>Meaning</strong></th></tr>
<tr><td>3</td><td>Illegal data value</td><td>A value contained in the query data field is not an allowable value for server (or follower). This indi-cates a fault in the structure of the remainder of a complex request, such as that the implied length is incorrect. It does NOT mean that a data item submitted for storage in a register has a value out-side the expectation of the application program, since the Modbus protocol is unaware of the signifi-cance of any value of any register.</td></tr>
<tr><td>4</td><td>Follower de-vice failure</td><td>An unrecoverable error occurred while the server (or follower) was attempting to perform the re-quested action.</td></tr>
</table>
</div>

### 4.2.10 Register Addresses

**Table 12: Register Addresses**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>Holding registers</strong></th></tr>
<tr><td><strong>Modbus register number</strong></td><td><strong>Description</strong></td></tr>
<tr><td>00001–00006</td><td>Reserved</td></tr>
<tr><td>00007</td><td>Last error code from an FC data object interface</td></tr>
<tr><td>00008</td><td>Reserved</td></tr>
<tr><td>00009</td><td>Parameter index</td></tr>
<tr><td>00010–00099</td><td>000 parameter group (parameters 001 through 099)</td></tr>
<tr><td>00100–00199</td><td>100 parameter group (parameters 100 through 199)</td></tr>
<tr><td>00200–00299</td><td>200 parameter group (parameters 200 through 299)</td></tr>
<tr><td>...</td><td>...</td></tr>
<tr><td>02810–02873</td><td>Write data block (PCD write via parameter 8-42 PCD Write Configuration)</td></tr>
<tr><td>02910–02973</td><td>Read data block (PCD read via parameter 8-43 PCD Read Configuration)</td></tr>
<tr><td>...</td><td>...</td></tr>
<tr><td>00300–00399</td><td>300 parameter group (parameters 300 through 399)</td></tr>
<tr><td>00400–00499</td><td>400 parameter group (parameters 400 through 499)</td></tr>
<tr><td>...</td><td>...</td></tr>
<tr><td>28000–28999</td><td>2800 parameter group (parameters 2800 through 2899)</td></tr>
<tr><td>...</td><td>...</td></tr>
<tr><td>50000</td><td>Control word (CTW)</td></tr>
<tr><td>50010</td><td>Bus reference (ref)</td></tr>
<tr><td>50200</td><td>Status word (STW)</td></tr>
<tr><td>50210</td><td>Main actual value (MAV)</td></tr>
</table>
</div>

<span id="page-23"></span>

## 4.3 PROFIdrive Control Profile

### 4.3.1 Overview of PROFIdrive Control Profile

This section describes the functionality of the control word and status word in the PROFIdrive profile. Select this profile by setting parameter 8-10 Control Word Profile.

### 4.3.2 Control Word According to PROFIdrive Profile (CTW)

The control word is used to send commands from a master, for example, a PC, to a follower.

**Table 13: Control Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>OFF 1</td><td>ON 1</td></tr>
<tr><td>01</td><td>OFF 2</td><td>ON 2</td></tr>
<tr><td>02</td><td>OFF 3</td><td>ON 3</td></tr>
<tr><td>03</td><td>Coasting</td><td>No coasting</td></tr>
<tr><td>04</td><td>Quick stop</td><td>Ramp</td></tr>
<tr><td>05</td><td>Hold frequency output</td><td>Use ramp</td></tr>
<tr><td>06</td><td>Ramp stop</td><td>Start</td></tr>
<tr><td>07</td><td>No function</td><td>Reset</td></tr>
<tr><td>08</td><td>Jog 1 OFF</td><td>Jog 1 ON</td></tr>
<tr><td>09</td><td>Jog 2 OFF</td><td>Jog 2 ON</td></tr>
<tr><td>10</td><td>Data invalid</td><td>Data valid</td></tr>
<tr><td>11</td><td>No function</td><td>Slow down</td></tr>
<tr><td>12</td><td>No function</td><td>Catch up</td></tr>
<tr><td>13</td><td>Parameter setup</td><td>Selection lsb</td></tr>
<tr><td>14</td><td>Parameter setup</td><td>Selection msb</td></tr>
<tr><td>15</td><td>No function</td><td>Reverse</td></tr>
</table>
</div>

### 4.3.3 Explanation of the Control Word Bits

##### Bit 00, OFF 1/ON 1

Normal ramp stops using the ramp times of the actual selected ramp.

- Bit 00 = 0 leads to stop and activation of the output relay 1 or 2 if the output frequency is 0 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relay.

- Bit 00 = 1 means that the drive is in State 1 _Switching on inhibited_ .

##### Bit 01, OFF 2/ON 2

Coasting stop.

- Bit 01= 0 leads to a coasting stop and activation of the output relay 1 or 2 if the output frequency is 0 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relay.

- Bit 01 = 1 means that the drive is in State 1, _Switching on inhibited_ .

<span id="page-24"></span>

##### Bit 02, OFF 3/ON 3

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time.

- Bit 02 = 0 leads to a quick stop and activation of the output relay 1 or 2 if the output frequency is 0 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relay.

- Bit 02 = 1 means that the drive is in State 1, _Switching on inhibited_ .

##### Bit 03, Coasting/No Coasting

- Bit 03 = 0 leads to a stop.

- Bit 03 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-50 Coasting Select determines how bit 03 is linked with the corresponding function of the digital inputs.

##### Bit 04, Quick Stop/Ramp

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time.

- Bit 04 = 0 leads to a quick stop.

- Bit 04 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-51 Quick Stop Select determines how bit 04 is linked with the corresponding function of the digital inputs.

##### Bit 05, Hold Frequency Output/Use Ramp

- Bit 05 = 0 maintains the current output frequency even if the reference value is modified.

- Bit 05 = 1 means that the drive can perform its regulating function again. Operation occurs according to the respective reference values.

##### Bit 06, Ramp Stop/Start

Normal ramp stop using the ramp times of the actual ramp as selected. Additionally, activation of the output relay 1 and 4 if the output frequency is 50 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relays.

- Bit 06 = 0 leads to a stop in which the motor speed is ramped down to stop via the selected ramp-down parameter.

- Bit 06 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-53 Start Select determines how bit 06 is linked with the corresponding functions of the digital inputs.

##### Bit 07, No Function/Reset

Reset after switching off. Acknowledges event in fault buffer.

- Bit 01 = 0 means that no reset occurs.

- Bit 07 = 1 means that a reset occurs after switching off.

##### Bit 08, Jog 1 OFF/ON

Activation of the preprogrammed speed in parameter 8-90 Bus Jog 1 Speed. Jog 1 is only possible if bit 04=0 and bits 00–03 are set to 1.

<span id="page-25"></span>

##### Bit 09, Jog 2 OFF/ON

Activation of the preprogrammed speed in parameter 8-91 Bus Jog 2 Speed. Jog 2 is only possible if bit 04=0 and bits 00–03 are set to 1.

##### Bit 10, Data Invalid/Valid

This bit tells the drive whether the control word should be used or ignored.

- Bit 10 = 0 ignores the control word giving the opportunity to turn off the control word when updating/reading parameters.

- Bit 10 = 1 uses the control word. This function is relevant because the control word is always contained in the telegram, regardless of the type of telegram.

##### Bit 11, No Function/Slow Down

This bit is used to reduce the speed reference value by the amount given in parameter 3-12 Catch Up/Slow Down Value.

- Bit 11 = 0 means that no modification of the reference value occurs.

- Bit 11 = 1 means that the reference value is reduced.

##### Bit 12, No Function/Catch Up

This bit is used to increase the speed reference value by the amount given in parameter 3-12 Catch Up/Slow Down Value.

- Bit 12 = 0 meas that no modification of the reference value occurs.

- Bit 12 = 1 means that the reference value is increased.

If both slowing down and accelerating are activated (bits 11 and 12 are set to 1), slowing down has priority, meaning that the speed reference value is reduced.

##### Bits 13/14, Setup Selection

Bits 13 and 14 are used for selecting between the 4 parameter setups according to the table below. The function is only possible if [9] Multi set-up has been selected in parameter 0-10 Active Set-up. The selection in parameter 8-55 Set-up Select determines how bits 13 and 14 are linked with the corresponding function of the digital inputs. Changing the setup while the drive is running is only possible if the setups have been linked in parameter 0-12 This Set-up Linked to.

**Table 14: Parameter Setups**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Setup</strong></th><th><strong>Bit 13</strong></th><th><strong>Bit 13</strong></th></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>1</td><td>0</td></tr>
<tr><td>3</td><td>0</td><td>1</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

##### Bit 15, No Function/Reverse

- Bit 15 = 0 means no reversing.

- Bit 15 = 1 means reversing is active.

NOTE: In the factory setting, reversing is set to [0] Digital input in parameter 8-54 Reversing Select.

NOTE: Bit 15 only activates reversing when [1] Bus, [2] Logic AND, or [3] Logic OR is selected.

<span id="page-26"></span>

### 4.3.4 Status Word According to PROFIdrive Profile (STW)

The status word is used to notify a master, for example, a PC, about the status of a follower.

**Table 15: Status Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>01</td><td>Drive not ready</td><td>Drive ready</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td></tr>
<tr><td>04</td><td>OFF 2</td><td>ON 2</td></tr>
<tr><td>05</td><td>OFF 3</td><td>ON 3</td></tr>
<tr><td>06</td><td>Start possible</td><td>Start not possible</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td></tr>
<tr><td>08</td><td>Speed ≠ reference</td><td>Speed = reference</td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of frequency limit</td><td>Frequency limit OK</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td></tr>
<tr><td>12</td><td>Drive OK</td><td>Stopped, autostart</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td></tr>
<tr><td>15</td><td>Timer OK</td><td>Timer exceeded</td></tr>
</table>
</div>

### 4.3.5 Explanation of the Status Word Bits

### Bit 00, Control not Ready/Control Ready

- Bit 00 = 0 means that either bit 00, 01, or 02 of the control word is 0, or the drive is switched off (tripped).

- Bit 00 = 1 means that the drive control is ready, but there is not necessarily power supply to the unit present. For example, this situation could occur if 24 V external supply of the control system is used.

### Bit 01, Drive not Ready/Drive Ready

Same meaning as bit 00, however, there is a supply of the power unit. The drive is ready when it receives the necessary start signals.

### Bit 02, Coasting/Enable

- Bit 02 = 0 means that either bit 00, 01, or 02 of the control word is 0, or the drive is switched off (tripped).

- Bit 02 = 1 means that the drive can start the motor when a start command is given.

### Bit 03, No Error/Trip

- Bit 03 = 0 means that there are no error conditions in the drive.

- Bit 03 = 1 means that the drive has tripped and requires a reset signal before it can start.

### Bit 04, OFF 2/ON 2

- Bit 04 = 0 means that the control word bit 01 is 0.

- Bit 04 = 1 means that the control word bit 01 is 1.

<span id="page-27"></span>

### Bit 05, OFF 3/ON 3

- Bit 05 = 0 means that control word bit 2 is 0.

- Bit 05 = 1 means that control word bit 2 is 1.

### Bit 06, Start Possible/Start not Possible

If PROFIdrive has been selected in parameter 8-10 Control Word Profile, bit 06 is 1 after a switch-off acknowledgment, after activation of OFF 2 or OFF 3, and after switching on the mains voltage. _Start not possible_ is reset if control bit 00 is set to 0 and bits 01, 02, and 10 are set to 1.

### Bit 07, No Warning/Warning

- Bit 07 = 0 means that there are no warnings.

- Bit 07 = 1 means that a warning has occurred.

### Bit 08, Speed ≠ Reference/Speed = Reference

- Bit 08 = 0 means that the current motor speed deviates from the set speed reference value. This situation may occur, for example, when the speed is changed during start/stop through ramp up/ramp down.

- Bit 08 = 1 means that the current motor speed corresponds to the set speed reference value.

### Bit 09, Local Operation/Bus Control

- Bit 09 = 0 indicates that the drive has been stopped via the [ _Stop_ ] key on the LCP, or that [0] Linked to hand/auto or [2] Local has been selected in parameter 3-13 Reference Site.

- Bit 09 = 1 means that the drive can be controlled via fieldbus/serial communication.

### Bit 10, Out of Frequency Limit/Frequency Limit OK

- Bit 10 = 0 indicates that the output frequency is outside the limits set in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.

- Bit 10 = 1 means that the output frequency is within the indicated limits.

### Bit 11, No Operation/In Operation

- Bit 11 = 0 means that the motor does not run.

- Bit 11 = 1 means that the drive has a start signal, or the output frequency is > 0 Hz.

### Bit 12, Drive OK/Stopped, Autostart

- Bit 12 = 0 means that there is no temporary overloading of the inverter.

- Bit 12 = 1 means that the inverter has stopped due to overloading. However, the drive has not switched off (trip) and will start again after the overloading has ended.

### Bit 13, Voltage OK/Voltage Exceeded

- Bit 13 = 0 means that the voltage limits of the drive are not exceeded.

- Bit 13 = 1 means that the direct voltage in the DC link of the drive is too low or too high.

### Bit 14, Torque OK/Torque Exceeded

- Bit 14 = 0 means that the motor torque is below the limits set in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.

- Bit 14 = 1 means that the limit selected in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode is exceeded. The nominal torque can be read in parameter 16-16 Torque [Nm].

<span id="page-28"></span>

### Bit 15, Timer OK/Timer Exceeded

- Bit 15 = 0 indicates that the timers for the motor thermal protection and thermal drive protection have not exceeded 100%.

- Bit 15 = 1 indicates that 1 of the timers has exceeded 100%.

### 4.3.6 PROFIdrive State/Transition Diagram

In the PROFIdrive control profile, the control bits 0–3 perform the basic start-up/power-down functions, whereas the control bits 4–15 perform application-oriented control.

Refer to Figure 7 to see the basic state/transition diagram where control bits 0–3 control the transitions and the corresponding status bit indicates the actual state. The black bullets indicate the priority of the control signals, where fewer bullets indicate lower priority, and more bullets indicate highter priority.

![](_img/p0028-07.png){width=682px}

**Figure 7: PROFIdrive State/Transition Diagram**

## 4.4 Danfoss FC Control Profile

### 4.4.1 Control Word According to Danfoss FC Control Profile

![](_img/p0028-11.png){width=682px}

**Figure 8: Parameter 8-10 Control Word Profile set to [1] FC Profile**

<span id="page-29"></span>

**Table 16: Control Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit value=0</strong></th><th><strong>Bit value=1</strong></th></tr>
<tr><td>00</td><td>Reference value</td><td>External selection lsb</td></tr>
<tr><td>01</td><td>Reference value</td><td>External selection msb</td></tr>
<tr><td>02</td><td>DC brake</td><td>Ramp</td></tr>
<tr><td>03</td><td>Coasting</td><td>No coasting</td></tr>
<tr><td>04</td><td>Quick stop</td><td>Ramp</td></tr>
<tr><td>05</td><td>Hold output frequency</td><td>Use ramp</td></tr>
<tr><td>06</td><td>Ramp stop</td><td>Start</td></tr>
<tr><td>07</td><td>No function</td><td>Reset</td></tr>
<tr><td>08</td><td>No function</td><td>Jog</td></tr>
<tr><td>09</td><td>Ramp 1</td><td>Ramp 2</td></tr>
<tr><td>10</td><td>Data invalid</td><td>Data valid</td></tr>
<tr><td>11</td><td>No function</td><td>Relay 01 active</td></tr>
<tr><td>12</td><td>No function</td><td>Relay 04 active</td></tr>
<tr><td>13</td><td>Parameter setup</td><td>Selection lsb</td></tr>
<tr><td>14</td><td>Parameter setup</td><td>Selection msb</td></tr>
<tr><td>15</td><td>No function</td><td>Reverse</td></tr>
</table>
</div>

### 4.4.2 Explanation of the Control Word Bits

### Bits 00/01, Reference Value

Bits 00 and 01 are used for selecting between the 4 reference values, which are pre-programmed in parameter 3-10 Preset Reference according to the following table.

**Table 17: Reference Values**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Programmed reference value</strong></th><th><strong>Parameter number</strong></th><th><strong>Bit 01</strong></th><th><strong>Bit 02</strong></th></tr>
<tr><td>1</td><td>3-10 [0]</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>3-10 [1]</td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>3-10 [2]</td><td>1</td><td>0</td></tr>
<tr><td>4</td><td>3-10 [3]</td><td>1</td><td>1</td></tr>
</table>
</div>

NOTE: In parameter 8-56 Preset Reference Select, select to define how bits 00/01 are linked with the corresponding function on the digital inputs.

Bit 02, DC Brake/Ramp

- Bit 02 = 0 leads to DC braking and stop. The braking current and duration are set in parameter 2-01 DC Brake Current and parameter 2-02 DC Braking Time.

- Bit 02 = 1 leads to ramping according to parameter 3-41 Ramp 1 Ramp Up Time.

<span id="page-30"></span>

### Bit 03, Coasting/No Coasting

- Bit 03 = 0 leads to a stop.

- Bit 03 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-50 Coasting Select determines how bit 03 is linked with the corresponding function of the digital inputs.

### Bit 04, Quick Stop/Ramp

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time.

- Bit 04 = 0 leads to a quick stop.

- Bit 04 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-51 Quick Stop Select determines how bit 04 is linked with the corresponding function of the digital inputs.

### Bit 05, Hold Output Frequency/Use Ramp

- Bit 05 = 0 causes the present output frequency (in Hz) to freeze. The frozen frequency can then be changed only with the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to [21] Speed up and [22] Speed down.

NOTE: If freeze output is active, the drive can only be stopped in the following ways:

- Bit 03 Coasting stop

- Bit 02 DC brake

- Digital input (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input) programmed to [5] DC brake inverse, [2] Coast inverse, or [3] Coast and reset inv.

### Bit 06, Ramp Stop/Start

Normal ramp stop using the ramp times of the actual ramp as selected. Additionally, activation of the output relay 1 and 4 if the output frequency is 50 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relays.

- Bit 06 = 0 leads to a stop in which the motor speed is ramped down to stop via the selected ramp-down parameter.

- Bit 06 = 1 means that the drive can start if the other start conditions are fulfilled.

   - NOTE: The selection in parameter 8-53 Start Select determines how bit 06 is linked with the corresponding functions of the digital inputs.

### Bit 07, No Function/Reset

- Bit 07 = 0 means that there is no reset.

- Bit 07 = 1 resets a trip. Reset is activated when the signal changes from logic 0 to logic 1.

### Bit 08, No Function/Jog

- Bit 08 = 1 means that the output frequency is as defined in parameter 3-19 Jog Speed [RPM].

<span id="page-31"></span>

### Bit 09, Ramp 1/Ramp 2

- Bit 09 = 0 means that ramp 1 is active (parameter 3-40 Ramp 1 Type to parameter 3-47 Ramp 1 S-ramp Ratio at Decel. Start).

- Bit 09 = 1 means that ramp 2 is active (parameter 3-50 Ramp 2 Type to parameter 3-57 Ramp 2 S-ramp Ratio at Decel. Start).

### Bit 10, Data Invalid/Valid

This bit tells the drive whether the control word should be used or ignored.

- Bit 10 = 0 ignores the control word giving the opportunity to turn off the control word when updating/reading parameters.

- Bit 10 = 1 uses the control word. This function is relevant because the control word is always contained in the telegram, regardless of the type of telegram.

### Bit 11, No Function/Relay 01 Active

- Bit 11 = 0 means that the relay is not activated.

- Bit 11 = 1 means that relay 01 is activated if [36] Control word bit 11 is selected in parameter 5-40 Function Relay.

### Bit 12, No Function/Relay 02

- Bit 12 = 0 means that the relay is not activated.

- Bit 12 = 1 means that relay 02 is activated if [37] Control Word Bit 12 is selected in parameter 5-40 Function Relay.

### Bits 13/14, Setup Selection

Bits 13 and 14 are used for selecting between the 4 parameter setups according to the table below. The function is only possible if [9] Multi set-up has been selected in parameter 0-10 Active Set-up. The selection in parameter 8-55 Set-up Select determines how bits 13 and 14 are linked with the corresponding function of the digital inputs. Changing the setup while the drive is running is only possible if the setups have been linked in parameter 0-12 This Set-up Linked to.

**Table 18: Parameter Setups**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Setup</strong></th><th><strong>Bit 13</strong></th><th><strong>Bit 13</strong></th></tr>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>1</td><td>0</td></tr>
<tr><td>3</td><td>0</td><td>1</td></tr>
<tr><td>4</td><td>1</td><td>1</td></tr>
</table>
</div>

### Bit 15, No Function/Reverse

- Bit 15 = 0 means no reversing.

- Bit 15 = 1 means reversing is active.

NOTE: In the factory setting, reversing is set to [0] Digital input in parameter 8-54 Reversing Select.

NOTE: Bit 15 only activates reversing when [1] Bus, [2] Logic AND, or [3] Logic OR is selected.

### 4.4.3 Status Word According to Danfoss FC Profile (STW)

The status word is used to notify a master, for example, a PC, about the status of the drive.

<span id="page-32"></span>

**Table 19: Status Word Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Bit=0</strong></th><th><strong>Bit=1</strong></th></tr>
<tr><td>00</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>01</td><td>Drive not ready</td><td>Drive ready</td></tr>
<tr><td>02</td><td>Coasting</td><td>Enable</td></tr>
<tr><td>03</td><td>No error</td><td>Trip</td></tr>
<tr><td>04</td><td>No error</td><td>Error (no trip)</td></tr>
<tr><td>05</td><td>Reserved</td><td>–</td></tr>
<tr><td>06</td><td>No error</td><td>Trip lock</td></tr>
<tr><td>07</td><td>No warning</td><td>Warning</td></tr>
<tr><td>08</td><td>Speed ≠ reference</td><td>Speed = reference</td></tr>
<tr><td>09</td><td>Local operation</td><td>Bus control</td></tr>
<tr><td>10</td><td>Out of frequency limit</td><td>Frequency limit OK</td></tr>
<tr><td>11</td><td>No operation</td><td>In operation</td></tr>
<tr><td>12</td><td>Drive OK</td><td>Stopped, autostart</td></tr>
<tr><td>13</td><td>Voltage OK</td><td>Voltage exceeded</td></tr>
<tr><td>14</td><td>Torque OK</td><td>Torque exceeded</td></tr>
<tr><td>15</td><td>Thermal OK</td><td>Timer exceeded</td></tr>
</table>
</div>

### 4.4.4 Explanation of the Status Word Bits

Bit 00, Control not Ready/Control Ready

- Bit 00 = 0 means that either bit 00, 01, or 02 of the control word is 0, or the drive is switched off (tripped).

- Bit 00 = 1 means that the drive control is ready, but there is not necessarily power supply to the unit present. For example, this situation could occur if 24 V external supply of the control system is used.

### Bit 01, Drive not Ready/Drive Ready

Same meaning as bit 00, however, there is a supply of the power unit. The drive is ready when it receives the necessary start signals.

### Bit 02, Coasting/Enable

- Bit 02 = 0 means that either bit 00, 01, or 02 of the control word is 0, or the drive is switched off (tripped).

- Bit 02 = 1 means that the drive can start the motor when a start command is given.

### Bit 03, No Error/Trip

- Bit 03 = 0 means that there are no error conditions in the drive.

- Bit 03 = 1 means that the drive has tripped and requires a reset signal before it can start.

### Bit 04, No Error/Error (no Trip)

- Bit 04 = 0 means that there is no fault in the drive.

- Bit 04 = 1 means that there is a fault in the drive, but it has not tripped.

### Bit 05, Reserved

- Bit 05 is not used in the status word.

<span id="page-33"></span>

### Bit 06, No Error/Trip Lock

- Bit 06 = 0 means that the drive is not in fault mode.

- Bit 06 = 1 means that the drive is tripped and locked.

### Bit 07, No Warning/Warning

- Bit 07 = 0 means that there are no warnings.

- Bit 07 = 1 means that a warning has occurred.

### Bit 08, Speed ≠ Reference/Speed = Reference

- Bit 08 = 0 means that the current motor speed deviates from the set speed reference value. This situation may occur, for example, when the speed is changed during start/stop through ramp up/ramp down.

- Bit 08 = 1 means that the current motor speed corresponds to the set speed reference value.

### Bit 09, Local Operation/Bus Control

- Bit 09 = 0 indicates that the drive has been stopped via the [ _Stop_ ] key on the LCP, or that [0] Linked to hand/auto or [2] Local has been selected in parameter 3-13 Reference Site.

- Bit 09 = 1 means that the drive can be controlled via fieldbus/serial communication.

### Bit 10, Out of Frequency Limit/Frequency Limit OK

- Bit 10 = 0 indicates that the output frequency is outside the limits set in parameter 4-52 Warning Speed Low and parameter 4-53 Warning Speed High.

- Bit 10 = 1 means that the output frequency is within the indicated limits.

### Bit 11, No Operation/In Operation

- Bit 11 = 0 means that the motor does not run.

- Bit 11 = 1 means that the drive has a start signal, or the output frequency is > 0 Hz.

### Bit 12, Drive OK/Stopped, Autostart

- Bit 12 = 0 means that there is no temporary overloading of the inverter.

- Bit 12 = 1 means that the inverter has stopped due to overloading. However, the drive has not switched off (trip) and will start again after the overloading has ended.

### Bit 13, Voltage OK/Voltage Exceeded

- Bit 13 = 0 means that the voltage limits of the drive are not exceeded.

- Bit 13 = 1 means that the direct voltage in the DC link of the drive is too low or too high.

### Bit 14, Torque OK/Torque Exceeded

- Bit 14 = 0 means that the motor torque is below the limits set in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode.

- Bit 14 = 1 means that the limit selected in parameter 4-16 Torque Limit Motor Mode or parameter 4-17 Torque Limit Generator Mode is exceeded. The nominal torque can be read in parameter 16-16 Torque [Nm].

### Bit 15, Thermal OK/Thermal Exceeded

- Bit 15 = 0 indicates that the timers for the motor thermal protection and thermal drive protection have not exceeded 100%.

- Bit 15 = 1 indicates that 1 of the timers has exceeded 100%.

<span id="page-34"></span>

## 4.5 Reference Handling

### 4.5.1 Bus Speed Reference Value

In FC profile (parameter 8-10 Control Word Profile = [0] FC profile), the reference is scaled as a normalized relative value in percent. The value is transmitted in hexadecimal:

- 0% = 0 hex

- 100% = 4000 hex

- -100% = C000 hex

Depending on the setting of parameter 3-00 Reference Range, the reference is scaled from -maximum to +maximum or from minimum to maximum.

![](_img/p0034-08.png){width=682px}

**Figure 9: Scaling of Reference Values**

The actual reference [Ref.%] in the drive depends on the settings in the following parameters:

- Parameter 1-23 Motor Frequency

- Parameter 1-25 Motor Nominal Speed

- Parameter 3-02 Minimum Reference

- Parameter 3-03 Maximum Reference

All reference provided to the drive are added to the total reference value. When the fieldbus controls a reference only, ensure that all other references in parameter 3-10 Preset Reference.

NOTE: If the bus speed reference is negative, and the control word contains a run reverse signal, the drive runs clockwise (- to - is +).

MAV is scaled in the same way as the reference.

<span id="page-35"></span>

## 4.6 Controlling the Drive via Modbus

Modbus enables drive control and speed control via the control word like start/stop and a bus reference, respectively.

Modbus enables control of the drive through the control word, such as start/stop, and speed adjustment via a bus reference. In the same way, Modbus also provides information of the drive status via the status word and the main actual value, that is, the actual running speed.

Use registers 2810–2873 and 2910–2973 to control the drive and ensure compatibility with all controllers.

## 4.7 Process Data Configuration Write/Read

The advantage of using the PCD write/read configuration is that the controller can write or read more data in 1 telegram. Up to 63 registers can be read or written to via the function code _Read holding register_ or _Write multiple registers_ in 1 telegram. The structure is also flexible so that only 2 registers can be written to, and 20 registers can be read from the controller. The PCD write list is data sent from the controller to the drive, such as control word, reference, and application-dependent data, for example, minimum reference and ramp times.

The PCD write list is set up in parameter 12-21 PCD Write Configuration.

NOTE: The control word and reference are always sent in the list from the controller to the drive.

The PCD read list is data sent from the drive to the controller, such as status word, main actual value, and application-dependent data, for example, running hours, motor current, and alarm word.

The PCD read list is set up in parameter 12-22 PCD Read Configuration.

NOTE: The status word and main actual value are always sent in the list from the drive to the controller.

## 4.8 Mapping Holding Registers to Drive Parameters

To make specific drive parameters accessible via standard holding registers, map the parameter number to parameter 12-21 PCD Write Configuration or parameter 12-22 PCD Read Configuration.

**Example:** The input and output data of the Modbus TCP has to be mapped to the drive parameter. Set up the following parameters in the drive.

![](_img/p0035-15.png){width=401px}

![](_img/p0035-17.png){width=399px}

**Figure 10: Parameters to be Set when Mapping**

<span id="page-36"></span>

## 4.9 Mapping Holding Registers to 32-bit Parameters

Map 32-bit parameters inside the 32-bit boundaries (PCD 2 and PCD 3 or PCD 4 and PCD 5, and so on) where the parameter number is mapped twice to either parameter 12-21 PCD Write Configuration or parameter 12-22 PCD Read Configuration.

**Example:** Set the following parameters in the drive.

![](_img/p0036-04.png){width=399px}

![](_img/p0036-06.png){width=396px}

**Figure 11: Parameters to Set when Mapping to 32-bit Parameters**

<span id="page-37"></span>
