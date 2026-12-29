# 10.8 Modbus RTU Message Framing Structure

## 10.8.1 Modbus RTU Message Byte Format

The controllers are set up to communicate on the Modbus network using RTU (remote terminal unit) mode, with each byte in a telegram containing 2 4-bit hexadecimal characters. The format for each byte is shown in the following table.

**Table 52: Format for Each Byte**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Start bit</strong></th><th colspan="8"><strong>Data byte</strong></th><th><strong>Stop/parity</strong></th><th><strong>Stop</strong></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Table 53: Byte Details**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>Coding system</td><td>8-bit binary, hexadecimal 0–9, A–F.<br>2 hexadecimal characters contained in each 8-bit field of the telegram.</td></tr>
<tr><td>Bits per byte</td><td>• 1 start bit.<br>• 8 data bits, least significant bit sent first.<br>• 1 bit for even/odd parity; no bit for no parity.<br>• 1 stop bit if parity is used; 2 bits if no parity.</td></tr>
<tr><td>Error check field</td><td>Cyclic redundancy check (CRC).</td></tr>
</table>
</div>

## 10.8.2 Modbus RTU Telegram Structure

The transmitting device places a Modbus RTU telegram into a frame with a known beginning and ending point. This allows receiving devices to begin at the start of the telegram, read the address portion, determine which device is addressed (or all devices, if the telegram is broadcast), and to recognize when the telegram is completed. Partial telegrams are detected and errors set as a result. Characters for transmission must be in hexadecimal 00–FF format in each field. The drive continuously monitors the network bus, also during silent intervals. When the 1st field (the address field) is received, each drive or device decodes it to determine which device is being addressed. Modbus RTU telegrams addressed to 0 are broadcast telegrams. No response is allowed for broadcast telegrams. A typical telegram frame is shown in the following table.

<span id="page-115"></span>

**Table 54: Typical Modbus RTU Telegram Structure**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Start</strong></th><th><strong>Address</strong></th><th><strong>Function</strong></th><th><strong>Data</strong></th><th><strong>CRC check</strong></th><th><strong>End</strong></th></tr>
<tr><td>T1-T2-T3-T4</td><td>8 bits</td><td>8 bits</td><td>N x 8 bits</td><td>16 bits</td><td>T1-T2-T3-T4</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coil number</strong></th><th><strong>Description</strong></th><th><strong>Signal direction</strong></th></tr>
<tr><td>1–16</td><td>Drive control word.</td><td>Master to follower</td></tr>
<tr><td>17–32</td><td>Drive speed or setpoint reference range 0x0– 0xFFFF (-200% ... ~200%).</td><td>Master to follower</td></tr>
<tr><td>33–48</td><td>Drive status word.</td><td>Follower to master</td></tr>
<tr><td>49–64</td><td>Open-loop mode: Drive output frequency.<br>Closed-loop mode: Drive feedback signal.</td><td>Follower to master</td></tr>
<tr><td rowspan="3">65</td><td>Parameter write control (master to follower).</td><td rowspan="3">Master to follower</td></tr>
<tr><td>0 = Parameter changes are written to the RAM of the drive.</td></tr>
<tr><td>1 = Parameter changes are written to the RAM and EEPROM of the drive.</td></tr>
<tr><td>66–65536</td><td>Reserved.</td><td>–</td></tr>
</table>
</div>

### 10.8.8.3 Drive Control Word (FC Profile)

**Table 56: Drive Control Word (FC Profile)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coil</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>01</td><td colspan="2">Preset reference lsb</td></tr>
<tr><td>02</td><td colspan="2">Preset reference msb</td></tr>
<tr><td>03</td><td>DC brake</td><td>No DC brake</td></tr>
<tr><td>04</td><td>Coast stop</td><td>No coast stop</td></tr>
<tr><td>05</td><td>Quick stop</td><td>No quick stop</td></tr>
<tr><td>06</td><td>Freeze frequency</td><td>No freeze frequency</td></tr>
<tr><td>07</td><td>Ramp stop</td><td>Start</td></tr>
<tr><td>08</td><td>No reset</td><td>Reset</td></tr>
<tr><td>09</td><td>No jog</td><td>Jog</td></tr>
<tr><td>10</td><td>Ramp 1</td><td>Ramp 2</td></tr>
<tr><td>11</td><td>Data not valid</td><td>Data valid</td></tr>
</table>
</div>

<span id="page-117"></span>

**Table 56: Drive Control Word (FC Profile) - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coil</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>12</td><td>Relay 1 off</td><td>Relay 1 on</td></tr>
<tr><td>13</td><td>Relay 2 off</td><td>Relay 2 on</td></tr>
<tr><td>14</td><td colspan="2">Set up lsb</td></tr>
<tr><td>15</td><td colspan="2">–</td></tr>
<tr><td>16</td><td>No reversing</td><td>Reversing</td></tr>
</table>
</div>

### 10.8.8.4 Drive Status Word (FC Profile)

**Table 57: Drive Status Word (FC Profile)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Coil</strong></th><th><strong>0</strong></th><th><strong>1</strong></th></tr>
<tr><td>33</td><td>Control not ready</td><td>Control ready</td></tr>
<tr><td>34</td><td>Drive not ready</td><td>Drive ready</td></tr>
<tr><td>35</td><td>Coast stop</td><td>Safety closed</td></tr>
<tr><td>36</td><td>No alarm</td><td>Alarm</td></tr>
<tr><td>37</td><td>Not used</td><td>Not used</td></tr>
<tr><td>38</td><td>Not used</td><td>Not used</td></tr>
<tr><td>39</td><td>Not used</td><td>Not used</td></tr>
<tr><td>40</td><td>No warning</td><td>Warning</td></tr>
<tr><td>41</td><td>Not at reference</td><td>At reference</td></tr>
<tr><td>42</td><td>Hand-on mode</td><td>Auto mode</td></tr>
<tr><td>43</td><td>Out of frequency range</td><td>In frequency range</td></tr>
<tr><td>44</td><td>Stopped</td><td>Running</td></tr>
<tr><td>45</td><td>Not used</td><td>Not used</td></tr>
<tr><td>46</td><td>No voltage warning</td><td>Voltage warning</td></tr>
<tr><td>47</td><td>Not in current limit</td><td>Current limit</td></tr>
<tr><td>48</td><td>No thermal warning</td><td>Thermal warning</td></tr>
</table>
</div>

### 10.8.8.5 Address/Registers

**Table 58: Address/Registers**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bus address</strong></th><th><strong>Bus register</strong><sup>(1)</sup></th><th><strong>PLC register</strong></th><th><strong>Content</strong></th><th><strong>Access</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>1</td><td>40001</td><td>Reserved</td><td>–</td><td>Reserved for legacy frequency con-verters VLT® 5000 and VLT® 2800.</td></tr>
<tr><td>1</td><td>2</td><td>40002</td><td>Reserved</td><td>–</td><td>Reserved for legacy frequency con-verters VLT® 5000 and VLT® 2800.</td></tr>
<tr><td>2</td><td>3</td><td>40003</td><td>Reserved</td><td>–</td><td>Reserved for legacy frequency con-verters VLT® 5000 and VLT® 2800.</td></tr>
<tr><td>3</td><td>4</td><td>40004</td><td>Free</td><td>–</td><td>–</td></tr>
<tr><td>4</td><td>5</td><td>40005</td><td>Free</td><td>–</td><td>–</td></tr>
</table>
</div>

<span id="page-118"></span>

**Table 58: Address/Registers - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bus address</strong></th><th><strong>Bus register</strong><sup>(1)</sup></th><th><strong>PLC register</strong></th><th><strong>Content</strong></th><th><strong>Access</strong></th><th><strong>Description</strong></th></tr>
<tr><td>5</td><td>6</td><td>40006</td><td>Modbus configu-ration</td><td>Read/Write</td><td>TCP only. Reserved for Modbus TCP (parameter 12-28 Store Data Values and parameter 12-29 Store Always -stored in, for example, EEPROM).</td></tr>
<tr><td>6</td><td>7</td><td>40007</td><td>Last fault code</td><td>Read only</td><td>Fault code received from parameter database, refer to WHAT 38295 for details.</td></tr>
<tr><td>7</td><td>8</td><td>40008</td><td>Last error register</td><td>Read only</td><td>Address of register with which last error occurred, refer to WHAT 38296 for details.</td></tr>
<tr><td>8</td><td>9</td><td>40009</td><td>Index pointer</td><td>Read/Write</td><td>Sub-index of parameter to be ac-cessed. Refer to WHAT 38297 for de-tails.</td></tr>
<tr><td>9</td><td>10</td><td>40010</td><td>Parameter 0-01 Language</td><td>Dependent on parameter access</td><td>Parameter 0-01 Language (Modbus register = 10 parameter number) 20 bytes space reserved for parameter in Modbus map.</td></tr>
<tr><td>19</td><td>20</td><td>40020</td><td>Free</td><td>–</td><td>–</td></tr>
<tr><td>29</td><td>30</td><td>40030</td><td>Parameter 0-03 Regional Settings</td><td>Dependent on parameter access</td><td>Parameter 0-03 Regional Settings20 bytes space reserved for parameter in Modbus map.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Function code (hex)</strong></th></tr>
<tr><td>Read coils</td><td>1</td></tr>
<tr><td>Read holding registers</td><td>3</td></tr>
<tr><td>Write single coil</td><td>5</td></tr>
<tr><td>Write single register</td><td>6</td></tr>
<tr><td>Diagnostics</td><td>8</td></tr>
<tr><td>Get comm. event counter</td><td>B</td></tr>
<tr><td>Write multiple coils</td><td>F</td></tr>
<tr><td>Write multiple registers</td><td>10</td></tr>
<tr><td>Report follower ID</td><td>11</td></tr>
</table>
</div>

<span id="page-120"></span>

**Table 59: Function Codes - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Function code (hex)</strong></th></tr>
<tr><td>Read/write multiple registers</td><td>17</td></tr>
<tr><td>Encapsulated Interface Transport</td><td>2b</td></tr>
</table>
</div>

**Table 60: Subfunction Code of Function Code 8**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Function</strong></th><th><strong>Function code</strong></th><th><strong>Subfunction code</strong></th><th><strong>Subfunction</strong></th></tr>
<tr><td rowspan="7">Diagnostics</td><td rowspan="7">8</td><td>1</td><td>Restart communication.</td></tr>
<tr><td>2</td><td>Return diagnostic register.</td></tr>
<tr><td>10</td><td>Clear counters and diagnostic register.</td></tr>
<tr><td>11</td><td>Return bus message count.</td></tr>
<tr><td>12</td><td>Return bus communication error count.</td></tr>
<tr><td>13</td><td>Return follower error count.</td></tr>
<tr><td>14</td><td>Return follower message count.</td></tr>
</table>
</div>

### 10.8.10.3 Modbus Exception Codes

For a full explanation of the structure of an exception code response, refer to <u>10.8.5 Function Field.</u>

**Table 61: Modbus Exception Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Code</strong></th><th><strong>Name</strong></th><th><strong>Meaning</strong></th></tr>
<tr><td>1</td><td>Illegal function</td><td>The function code received in the query is not an allowable action for the server (or follower). This may be because the function code is only applicable to newer devices and was not implemented in the unit selected. It could also indicate that the server (or follower) is in the wrong state to process<br>a request of this type, for example, because it is not configured and is being asked to return register values.</td></tr>
<tr><td>2</td><td>Illegal data ad-dress</td><td>The data address received in the query is not an allowable address for the server (or follower). More specifically, the combination of reference number and transfer length is invalid. For a controller with 100 registers, a request with offset 96 and length 4 succeeds, while a request with offset 96 and length 5 generates exception 02.</td></tr>
<tr><td>3</td><td>Illegal data value</td><td>A value contained in the query data field is not an allowable value for server (or follower). This indi-cates a fault in the structure of the remainder of a complex request, such as that the implied length is incorrect. It does NOT mean that a data item submitted for storage in a register has a value out-side the expectation of the application program, since the Modbus protocol is unaware of the signifi-cance of any value of any register.</td></tr>
<tr><td>4</td><td>Follower de-vice failure</td><td>An unrecoverable error occurred while the server (or follower) was attempting to perform the re-quested action.</td></tr>
</table>
</div>
