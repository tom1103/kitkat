# 4 Control

## 4.1 Telegram Types

The PROFIBUS profile for drives specifies several communication objects (PPOs). The PROFIBUS profile for drives is suitable for data exchange between a process controller, for example, a PLC, and a drive. All telegrams are defined for cyclic data transfer, DP-V0, so that process data (PCD) and parameters (PCA) can be transferred from the master to the follower and conversely.

##### Multi-telegram functionality

NOTE: The multi-telegram functionality supports software version 7.20 and newer.

Previously, the selection in the GSD file was limited to PPO type and PROFIsafe, which were modules.

The latest GSD file contains submodules holding:

- PCV channel in subslot 2

- Control word profiles in subslot 3

- Use-defined PCD (universal data blocks) in subslots 4 and 5

- PROFIsafe in subslot 6

The user-defined PCD submodules can be mixed depending on the requirements from 2/2 words to 20/20 words as shown in <u>Figure 1.</u>

![](_img/p0018-13.png){width=613px}

**Figure 1: User-defined Submodules**

This function allows setting the control word profile (parameter 8-10 Control Profile) from the PLC configuration.

For example, if FC telegram is selected in subslot 3, the PLC sets [0] FC profile in parameter 8-10 Control Profile. FC Motion telegrams and standard telegrams behave in a similar way. However, the standard telegram supports PROFIdrive and PROFIdrive v.4.2 based on the selection shown in <u>Figure 2.</u>

<span id="page-19"></span>

![](_img/p0019-01.jpg){width=596px}

**Figure 2: User Selection of Standard Telegram Support**

##### Pure process data objects

The telegram configuration is fully customizable, and a PCV can be selected for any telegram. The PLC sends out process control data, and the drive responds with the same length, containing the process status data.

Available telegram types:

- PCD 1: The 1st 2 bytes of the process data area (PCD 1) comprise a fixed part present in all telegram types.

- PCD 2: The next 2 bytes (PCD 2) are fixed for PCD write entries (see parameter 9-15 PCD Write Configuration, index [1]), but configurable for PCD read entries (see parameter 9-16 PCD Read Configuration, index [1]).

- PCD 3–20: In the remaining bytes from PCD 3 and onward, the process data can be parameterized with process signals, see parameter 9-23 Parameters for Signals.

The signals for transmission from the master to the drive (response from the drive to the master) are determined by the setting in parameter 9-16 PCD Read Configuration.

##### Parameter channel

Parameter channel and process data can be added together. Use the parameter channel for reading and/or updating of parameters (successively). Alternatively, for better utilization of I/O, and thus PLC capacity, access parameters via DP-V1 by selecting a pure process data object without a PCV channel.

Select the telegram type in the master configuration. The selection is automatically recorded in the drive. No manual setting of telegram types in the drive is required. Read the current primary telegram type in parameter 9-22 Telegram Selection and the user-defined telegrams in parameter 12-49 Ethernet Extended Status, indices [13] and [14].

<span id="page-20"></span>

The submodule ident numbers shown as part of telegram readouts for the telegram types are as follows:

- Standard telegram - 1

- FC telegram - 121

- FC Motion telegram - 122

- MCO telegram - 123

- Universal data block 1 - 201

- Universal data block 2 - 202

- Universal data block 3 - 203

- Universal data block 4 - 204

- Universal data block 5 - 205

- PROFIsafe 30

- PCV

The ident numbers are shown in hex format, the length of each telegram readout data being 1 byte.

##### Example

The below GSDML configuration has telegram readout parameters as 12-49[13] - 0xCB79 and 12-49 [14] - 0xCC1E.

![](_img/p0020-16.png){width=603px}

**Figure 3: Example of GSDML Configuration**

The process data area and parameter channel are module consistent. Module-consistent data is sent as sets of interrelated words transferred simultaneously between the PLC and the drive.

<span id="page-21"></span>

![](_img/p0021-01.png){width=682px}

**Figure 4: Available Telegram Types**

## 4.2 PCV Parameter Access

The PROFINET cyclic data exchange accesses parameters via the PCV channel. The PCV channel is part of any telegram which is described in 4.1 <u>Telegram Types.</u>

Use the PCV channel to read and write parameter values, and read the status for descriptive attributes of each parameter.

## 4.3 PCA Handling

The PCA can be part of any telegram type which performs several tasks. Using PCA, the master controls and supervises parameters and requests a response from the follower. The follower responds to a request from the master. _Requests-and-responses_ is a handshake procedure and cannot be batched. Therefore, when the master sends out a read/write request, it must wait for the response before it sends a new request. The request or response data value is limited to maximum 4 bytes (see the RC characteristics in Table 5), which implies that the text strings are not transferable.

## 4.4 PCA - Parameter Characteristics

**Table 5: PCA - Parameter Characteristics**

![](_img/p0021-10.png){width=698px}

- RC: Request/response characteristics (range 0–15).

- SMP: Spontaneous message (not supported).

- PNU: Parameter number (range 1–1999).

<span id="page-22"></span>

## 4.5 Request/Response Handling

The RC portion of the PCA word defines:

- The requests issued from the master to the follower.

- Other portions of the PCV involved:

   - ¢ PVA: The PVA portion sends word-size parameter value in bytes 7 and 8, while long word-size values require bytes 5–8 (32 bits).

   - ¢ IND: When the response/request contains array elements, the IND carries the array sub-index. When parameter descriptions are involved, the IND holds the record sub-index of the parameter description.

## 4.6 RC Content

When the follower rejects a request from the master, the RC word in the PPO read indicates the rejection by assuming the value 7. Bytes 7 and 8 in the PVA element carry the fault number.

**Table 6: RC Content of a Request**

|**Request**|**Function**|
|---|---|
|0|No request.|
|1|Request parameter value.|
|2|Change parameter value (word).|
|3|Change parameter value (long word).|
|4|Request description element.|
|5|Change description element.|
|6|Request parameter value (array).|
|7|Change parameter value (array word).|
|8|Change parameter value (array long word).|
|9|Request number of array elements.|
|10–15|Not used.|

**Table 7: RC Content of a Response**

|**Response**|**Function**|
|---|---|
|0|No response.|
|1|Transfer parameter value (word).|
|2|Transfer parameter value (long word).|
|3|Transfer description element.|
|4|Transfer parameter value (array word).|
|5|Transfer parameter value (long array word).|
|6|Transfer number of array elements.|
|7|Request rejected (including fault number, see Table<br>8<br>).|
|8|Not serviceable by PCV interface.|
|9|Not used.|
|10|Not used.|
|11|Not used.|

<span id="page-23"></span>

**Table 7: RC Content of a Response -** (continued)

|**Response**|**Function**|
|---|---|
|12|Not used.|
|13–15|Not used.|

**Table 8: Fault Numbers**

|**Fault number**|**Description**|
|---|---|
|0|Illegal PNU.|
|1|Parameter value cannot be changed.|
|2|Upper or lower limit exceeded.|
|3|Sub-index corrupted.|
|4|No array.|
|5|Data type false.|
|6|Cannot be set by user (reset only).|
|7|Description element cannot be changed.|
|8|IR required PPO write not available.|
|9|Description data not available.|
|10|Access group.|
|11|No parameter write access.|
|12|Key word is missing.|
|13|Text in cyclic transmission not readable.|
|14|Name in cyclic transmission not readable.|
|15|Text array not available.|
|16|PPO write missing.|
|17|Request temporarily rejected.|
|18|Other fault.|
|19|Data in cyclic transmission not readable.|
|130|There is no bus access to the parameter called.|
|131|Data change is not possible because the factory setup is selected.|

## 4.7 Example

### 4.7.1 Example of Using PCV

This example shows:

- How to use PCV to change the ramp-up time to 10 s in parameter 3-41 Ramp 1 Ramp Up Time.

- How to command a start and speed reference of 50%.

Drive parameter settings:

- Parameter 8-50 Coasting Select set to [1] Bus.

- Parameter 8-10 Control Word Profile set to [1] PROFIdrive profile.

<span id="page-24"></span>

Refer to 4.7.2 <u>PCV, 4.7.3 PCD, and 4.7.4 MRV for more details.</u>

### 4.7.2 PCV

##### PCA parameter characteristics

PCA part (byte 1–2).

The RC part tells what the PCV part must be used for. The functions available are listed in 4.6 <u>RC Content.</u>

When a parameter is changed, select request number 2 or 3. This example uses request number 3 as parameter 3-41 Ramp 1 Ramp Up Time covers a long word (32 bits).

Parameter 3-41 Ramp 1 Ramp Up Time = 155 hex: in this example, bytes 1 and 2 are set to 3155.

##### IND (bytes 3–4)

Used when reading/changing parameters with sub-index, for example, parameter 9-15 PCD Write Configuration. In the example, bytes 3 and 4 are set to 00 hex.

##### PVA (bytes 5–8)

Change the data value of parameter 3-41 Ramp 1 Ramp Up Time to 10.00 s. The value sent must be 1000, because the conversion index for parameter 3-41 Ramp 1 Ramp Up Time is 2. Therefore, the value received by the drive is divided by 100, such that the drive perceives 1000 as 10.00. By 5–8 = 1000 = 03E8 hex.

### 4.7.3 PCD

Control word (CTW) according to PROFIdrive profile: Control words consist of 16 bits. The meaning of each bit is explained in <u>4.10.1 Control Word According to PROFIdrive Profile (CTW)</u> and <u>4.10.3 Status Word According to PROFIdrive Profile (STW). The following bit</u> pattern sets all necessary start commands:

- 0000 0100 0111 1111 = 047F hex<sup>(1)(1)</sup>

- 0000 0100 0111 1110 = 047E hex<sup>(1)</sup>

- 0000 0100 0111 1111 = 047F hex

Quick stop: 0000 0100 0110 1111 = 046F hex

Stop: 0000 0100 0011 1111 = 043F hex

### 4.7.4 MRV

MRV is the speed reference with data format _standardized value_ . 0 hex = 0% and 4000 hex = 100%. In the example, 2000 hex is used, corresponding to 50% of the maximum frequency in parameter 3-03 Maximum Reference. See the values for bytes 11 and 12 in Table 9. The whole PPO therefore has the following values in hex:

> _1) For restart after power-up:_

- ¢ Set bits 1 and 2 of the CTW to 1.

- ¢ Toggle bit 0 0–1.

<span id="page-25"></span>

**Table 9: Request Example: PCV and PCD Values in Hex**

|||**Byte**|**Value**|
|---|---|---|---|
|PCV|PCA|1|31|
||PCA|2|55|
||IND|3|00|
||IND|4|00|
||PVA|5|00|
||PVA|6|00|
||PVA|7|03|
||PVA|8|E8|
|PCD|CTW|9|04|
||CTW|10|7F|
||STW|11|20|
||STW|12|00|

The process data within the PCD part acts immediately on the drive and can be updated from the master as quickly as possible. The PCV part is a handshake procedure, which means that the drive has to acknowledge the command before a new command can be written.

In <u>Table 10, see a positive response to the request example from Table 9.</u>

**Table 10: Response Example: Positive Response**

|||**Byte**|**Value**|
|---|---|---|---|
|PCV|PCA|1|21|
||PCA|2|55|
||IND|3|00|
||IND|4|00|
||PVA|5|00|
||PVA|6|00|
||PVA|7|03|
||PVA|8|E8|
|PCD|STW|9|0F|
||STW|10|07|
||MAV|11|20|
||MAR|12|00|

The PCD part responds according to the state and parameterization of the drive.

PCV part response:

- PCA: As the request telegram, but here the RC part is taken from <u>Table 7. In this example, RC is 2 hex, which is a confirmation that a</u> parameter value of the type long word (32 bits) has been transferred. IND is not used in this example.

- PVA: 03E8 hex in the PVA part tells that the value of parameter 3-41 Ramp 1 Ramp Up Time is 1000, which corresponds to 10.00.

- STW: 0F07 hex means that the motor is running and there are no warnings or faults.

- MAV: 2000 hex indicates that the output frequency is 50% of the maximum reference.

<span id="page-26"></span>

In <u>Table 11, see a negative response to the request example from Table 9.</u>

**Table 11: Responses Example: Negative Response**

|||**Byte**|**Value**|
|---|---|---|---|
||PCA|1|70|
||PCA|2|00|
||IND|3|00|
||IND|4|00|
||PVA|5|00|
||PVA|6|00|
||PVA|7|00|
||PVA|8|02|
|PCD|STW|9|0F|
||STW|10|07|
||MAV|11|20|
||MAR|12|00|

RC is 7 hex, which means that the request has been rejected, and the fault number can be found in the PVA part. In this case, the fault number is 2, which means that the upper or lower limit of the parameter is exceeded.

## 4.8 Process Data

### 4.8.1 Process Control Data

Process control data (PCD) is the process data sent from the PLC to the drive.

**Table 12: Process Control Data**

|**Master/follower**|||||
|---|---|---|---|---|
|1|2|3|…...|10|
|CTW|MRV|PCD|…...|PCD|
|||PCD write|||

PCD 1 contains a 16-bit control word, and each bit controls a specific function of the drive. See 4.9 <u>Control Profile.</u>

PCD 2 contains a 16-bit speed setpoint in percentage format. See 4.8.3 <u>Reference Handling.</u>

The settings in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration define the content fo PCD 3–PCD 10.

### 4.8.2 Process Status Data

Process status data is the process data sent from the drive and contains information about the current state.

**Table 13: Process Status Data**

|**Follower/master**|||||
|---|---|---|---|---|
|1|2|3|…...|10|
|STW|MAV|PCD|…...|PCD|
|||PCD read|||

<span id="page-27"></span>

PCD 1 contains a 16-bit status word, and each bit contains information regarding a possible state of the drive.

PCD 2 contains each default value of the drive's current speed in percentage format, see 4.8.3 <u>Reference Handling. PCD 2 can be</u> configured to contain other process signals.

The setting in parameter 9-16 PCD Read Configuration defines the content of PCD 3–PCD 10.

### 4.8.3 Reference Handling

The reference handling is an advanced mechanism that sums up references from different sources as shown in Figure 5.

For more information on reference handling, refer to the drive-specific design guide.

![](_img/p0027-07.png){width=682px}

**Figure 5: Reference**

The reference speed or speed setpoint is sent via PROFIBUS and is always sent to the drive in percentage format as integers shown in hexadecimal (0–4000 hex).

The reference (MRV) and feedback (MAV) are always scaled equally. The setting of parameter 3-00 Reference Range determines the scaling of the reference and feedback (MAV), see Figure 6

![](_img/p0027-11.png){width=682px}

**Figure 6: Reference (MRV) and Feedback (MAV), Scaled**

NOTE: When parameter 3-00 Reference Range is set to [0] Min - Max, a negative reference is handled as 0%.

The actual output of the drive is limited by the speed limit parameters, parameter 4-11 Motor Speed Low Limit [RPM] to parameter 4-14 Motor Speed High Limit [Hz]. The final speed limit is set in parameter 4-19 Max Output Frequency.

The reference (MRV) and the feedback (MAV) formats are listed in Table 14.

**Table 14: Reference/Feedback Format**

|**MRV/MAV**|**Integer in hex**|**Integer in decimal**|
|---|---|---|
|100%|4000|16384|
|75%|3000|12288|
|50%|2000|8192|
|25%|1000|4096|

<span id="page-28"></span>

**Table 14: Reference/Feedback Format -** (continued)

|**MRV/MAV**|**Integer in hex**|**Integer in decimal**|
|---|---|---|
|0%|0|0|
|-25%|F000|-4096|
|-50%|E000|-8192|
|-75%|D000|-12288|
|-100%|C000|-16384|

NOTE: Negative numbers are formed as a complement of 2.

NOTE: The data type for MRV and MAV is an N2 16-bit standardized value, expressing a range from -200%...+200% (8001...7FFF),

### Example

The following settings determine the speed as shown in <u>Table 15:</u>

- Parameter 1-00 Configuration Mode set to [0] Speed open loop.

- Parameter 3-00 Reference Range set to [0] Min-Max.

- Parameter 3-02 Minimum Reference set to 0 Hz.

- Parameter 3-03 Maximum Reference set to 50 Hz.

**Table 15: Actual Speed for MRV/MAV**

|**MRV/MAV**||**Actual speed [Hz]**|
|---|---|---|
|0%|0 hex|0|
|25%|1000 hex|12.5|
|50%|2000 hex|25|
|75%|3000 hex|37.5|
|100%|4000 hex|50|

### 4.8.4 Process Control Operation

In process control operation, parameter 1-00 Configuration Mode is set to [3] Process.

The reference range in parameter 3-00 Reference Range is always [0] Min-Max.

- MRV is the process setpoint.

- MAV expresses the actual process feedback (range ±200%).

### 4.8.5 Influence of the Digital Input Terminals on FC Control Mode

In parameter 8-50 Coasting Select to parameter 8-58 PROFIdrive OFF3 Select, set the influence of the digital input terminals on the control of the drive.

NOTE: The setting of parameter 8-01 Control Site overrides the settings in parameter 8-50 Coasting Select to parameter 8-58 PROFIdrive OFF3 Select. The setting of terminal 37 coast stop (safe) overrules any other parameter.

<span id="page-29"></span>

Program each of the digital input signals to logic AND, logic OR, or to have no relation to the corresponding bit in the control word. In this way, the following signal sources initiate a specific control command, for example, stop/coast.

- Fieldbus only

- Fieldbus AND digital input

- Either fieldbus OR digital input.

NOTE: To control the drive via PROFIBUS, set parameter 8-50 Coasting Select to either [1] Bus or [2] Logic AND. Then set parameter 8-01 Control Site to [0] Digital and ctrl. word or [2] Controlword only.

For more detailed information and examples of logical relationship options, see chapter _Troubleshooting_ .

### 4.8.6 Auto Configuration Functionality

It is possible to configure all 20 read and write PCDs from the TIA Portal using the drive configuration.

NOTE: If auto configuration is disabled in the drive configuration from TIA Portal, the PCD mapping can be done via VLT® Motion Control Tool MCT 10 or via the LCP.

1. Click the standard telegram and open _Module parameters_ from the _Properties_ tab.

![](_img/p0029-12.png){width=592px}

2. Select _Enable Auto Config_ from the _Auto configuration_ settings.

The read and write PCDs for the primary telegrams (FC telegram, Standard telegram, and FC Motion telegram) are available by default.

3. Enable auto configuration for the secondary telegram, such as universal data blocks 1–5.

4. Map the PCDs.

<span id="page-30"></span>

![](_img/p0030-02.png){width=566px}

Once the PLC program is downloaded, the selected read and write PCDs are sent from the PLC to the drive.

## 4.9 Control Profile

Control the drive according to:

- The PROFIdrive profile, or

- The Danfoss FC control profile.

Select the control profile in parameter 8-10 Control Word Profile. The choice of profile affects the control word and the status word only.

The sections _PROFIdrive Control Profile_ and _Danfoss FC Profile_ provide a detailed description of control and status data.

## 4.10 PROFIdrive Control Profile

### 4.10.1 Control Word According to PROFIdrive Profile (CTW)

The control word is used to send commands from a master, for example, a PC, to a follower.

**Table 16: Control Word Bits**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|00|OFF 1|ON 1|
|01|OFF 2|ON 2|
|02|OFF 3|ON 3|
|03|Coasting|No coasting|
|04|Quick stop|Ramp|
|05|Hold frequency output|Use ramp|
|06|Ramp stop|Start|
|07|No function|Reset|
|08|Jog 1 OFF|Jog 1 ON|

<span id="page-31"></span>

**Table 16: Control Word Bits -** (continued)

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|09|Jog 2 OFF|Jog 2 ON|
|10|Data invalid|Data valid|
|11|No function|Slow down|
|12|No function|Catch up|
|13|Parameter setup|Selection lsb|
|14|Parameter setup|Selection msb|
|15|No function|Reverse|

### 4.10.2 Explanation of the Control Word Bits

### Bit 00, OFF 1/ON 1

Normal ramp stops using the ramp times of the actual selected ramp.

- Bit 00 = 0 leads to stop and activation of the output relay 1 or 2 if the output frequency is 0 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relay.

- Bit 00 = 1 means that the drive is in State 1 _Switching on inhibited_ .

### Bit 01, OFF 2/ON 2

Coasting stop.

- Bit 01= 0 leads to a coasting stop and activation of the output relay 1 or 2 if the output frequency is 0 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relay.

- Bit 01 = 1 means that the drive is in State 1, _Switching on inhibited_ .

### Bit 02, OFF 3/ON 3

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time.

- Bit 02 = 0 leads to a quick stop and activation of the output relay 1 or 2 if the output frequency is 0 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relay.

- Bit 02 = 1 means that the drive is in State 1, _Switching on inhibited_ .

### Bit 03, Coasting/No Coasting

- Bit 03 = 0 leads to a stop.

- Bit 03 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-50 Coasting Select determines how bit 03 is linked with the corresponding function of the digital inputs.

### Bit 04, Quick Stop/Ramp

Quick stop using the ramp time of parameter 3-81 Quick Stop Ramp Time.

- Bit 04 = 0 leads to a quick stop.

- Bit 04 = 1 means that the drive can start if the other start conditions are fulfilled.

<span id="page-32"></span>

NOTE: The selection in parameter 8-51 Quick Stop Select determines how bit 04 is linked with the corresponding function of the digital inputs.

### Bit 05, Hold Frequency Output/Use Ramp

- Bit 05 = 0 maintains the current output frequency even if the reference value is modified.

- Bit 05 = 1 means that the drive can perform its regulating function again. Operation occurs according to the respective reference values.

### Bit 06, Ramp Stop/Start

Normal ramp stop using the ramp times of the actual ramp as selected. Additionally, activation of the output relay 1 and 4 if the output frequency is 50 Hz and if [Relay 123] has been selected in parameter 5-40 Function Relays.

- Bit 06 = 0 leads to a stop in which the motor speed is ramped down to stop via the selected ramp-down parameter.

- Bit 06 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-53 Start Select determines how bit 06 is linked with the corresponding functions of the digital inputs.

### Bit 07, No Function/Reset

Reset after switching off. Acknowledges event in fault buffer.

- Bit 01 = 0 means that no reset occurs.

- Bit 07 = 1 means that a reset occurs after switching off.

### Bit 08, Jog 1 OFF/ON

Activation of the preprogrammed speed in parameter 8-90 Bus Jog 1 Speed. Jog 1 is only possible if bit 04=0 and bits 00–03 are set to 1.

### Bit 09, Jog 2 OFF/ON

Activation of the preprogrammed speed in parameter 8-91 Bus Jog 2 Speed. Jog 2 is only possible if bit 04=0 and bits 00–03 are set to 1.

### Bit 10, Data Invalid/Valid

This bit tells the drive whether the control word should be used or ignored.

- Bit 10 = 0 ignores the control word giving the opportunity to turn off the control word when updating/reading parameters.

- Bit 10 = 1 uses the control word. This function is relevant because the control word is always contained in the telegram, regardless of the type of telegram.

### Bit 11, No Function/Slow Down

This bit is used to reduce the speed reference value by the amount given in parameter 3-12 Catch Up/Slow Down Value.

- Bit 11 = 0 means that no modification of the reference value occurs.

- Bit 11 = 1 means that the reference value is reduced.

### Bit 12, No Function/Catch Up

This bit is used to increase the speed reference value by the amount given in parameter 3-12 Catch Up/Slow Down Value.

- Bit 12 = 0 meas that no modification of the reference value occurs.

- Bit 12 = 1 means that the reference value is increased.

<span id="page-33"></span>

If both slowing down and accelerating are activated (bits 11 and 12 are set to 1), slowing down has priority, meaning that the speed reference value is reduced.

### Bits 13/14, Setup Selection

Bits 13 and 14 are used for selecting between the 4 parameter setups according to the table below. The function is only possible if [9] Multi set-up has been selected in parameter 0-10 Active Set-up. The selection in parameter 8-55 Set-up Select determines how bits 13 and 14 are linked with the corresponding function of the digital inputs. Changing the setup while the drive is running is only possible if the setups have been linked in parameter 0-12 This Set-up Linked to.

**Table 17: Parameter Setups**

|**Setup**|**Bit 13**|**Bit 13**|
|---|---|---|
|1|0|0|
|2|1|0|
|3|0|1|
|4|1|1|

Bit 15, No Function/Reverse

- Bit 15 = 0 means no reversing.

- Bit 15 = 1 means reversing is active.

NOTE: In the factory setting, reversing is set to [0] Digital input in parameter 8-54 Reversing Select.

NOTE: Bit 15 only activates reversing when [1] Bus, [2] Logic AND, or [3] Logic OR is selected.

### 4.10.3 Status Word According to PROFIdrive Profile (STW)

The status word is used to notify a master, for example, a PC, about the status of a follower.

**Table 18: Status Word Bits**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|00|Control not ready|Control ready|
|01|Drive not ready|Drive ready|
|02|Coasting|Enable|
|03|No error|Trip|
|04|OFF 2|ON 2|
|05|OFF 3|ON 3|
|06|Start possible|Start not possible|
|07|No warning|Warning|
|08|Speed ≠ reference|Speed = reference|
|09|Local operation|Bus control|
|10|Out of frequency limit|Frequency limit OK|
|11|No operation|In operation|
|12|Drive OK|Stopped, autostart|

<span id="page-34"></span>

**Table 18: Status Word Bits -** (continued)

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|13|Voltage OK|Voltage exceeded|
|14|Torque OK|Torque exceeded|
|15|Timer OK|Timer exceeded|

### 4.10.4 Explanation of the Status Word Bits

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

<span id="page-35"></span>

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

### Bit 15, Timer OK/Timer Exceeded

- Bit 15 = 0 indicates that the timers for the motor thermal protection and thermal drive protection have not exceeded 100%.

- Bit 15 = 1 indicates that 1 of the timers has exceeded 100%.

### 4.10.5 PROFIdrive State/Transition Diagram

In the PROFIdrive control profile, the control bits 0–3 perform the basic start-up/power-down functions, whereas the control bits 4–15 perform application-oriented control.

Refer to Figure 7 to see the basic state/transition diagram where control bits 0–3 control the transitions and the corresponding status bit indicates the actual state. The black bullets indicate the priority of the control signals, where fewer bullets indicate lower priority, and more bullets indicate highter priority.

<span id="page-36"></span>

![](_img/p0036-01.png){width=682px}

**Figure 7: PROFIdrive State/Transition Diagram**

## 4.11 Danfoss FC Control Profile

### 4.11.1 Control Word According to Danfoss FC Control Profile

![](_img/p0036-05.png){width=682px}

**Figure 8: Parameter 8-10 Control Word Profile set to [1] FC Profile**

**Table 19: Control Word Bits**

|**Bit**|**Bit value=0**|**Bit value=1**|
|---|---|---|
|00|Reference value|External selection lsb|
|01|Reference value|External selection msb|
|02|DC brake|Ramp|
|03|Coasting|No coasting|
|04|Quick stop|Ramp|
|05|Hold output frequency|Use ramp|

<span id="page-37"></span>

**Table 19: Control Word Bits -** (continued)

|**Bit**|**Bit value=0**|**Bit value=1**|
|---|---|---|
|06|Ramp stop|Start|
|07|No function|Reset|
|08|No function|Jog|
|09|Ramp 1|Ramp 2|
|10|Data invalid|Data valid|
|11|No function|Relay 01 active|
|12|No function|Relay 04 active|
|13|Parameter setup|Selection lsb|
|14|Parameter setup|Selection msb|
|15|No function|Reverse|

### 4.11.2 Explanation of the Control Word Bits

### Bits 00/01, Reference Value

Bits 00 and 01 are used for selecting between the 4 reference values, which are pre-programmed in parameter 3-10 Preset Reference according to the following table.

**Table 20: Reference Values**

|**Programmed reference value**|**Parameter number**|**Bit 01**|**Bit 02**|
|---|---|---|---|
|1|3-10 [0]|0|0|
|2|3-10 [1]|0|1|
|3|3-10 [2]|1|0|
|4|3-10 [3]|1|1|

NOTE: In parameter 8-56 Preset Reference Select, select to define how bits 00/01 are linked with the corresponding function on the digital inputs.

### Bit 02, DC Brake/Ramp

- Bit 02 = 0 leads to DC braking and stop. The braking current and duration are set in parameter 2-01 DC Brake Current and parameter 2-02 DC Braking Time.

- Bit 02 = 1 leads to ramping according to parameter 3-41 Ramp 1 Ramp Up Time.

### Bit 03, Coasting/No Coasting

- Bit 03 = 0 leads to a stop.

- Bit 03 = 1 means that the drive can start if the other start conditions are fulfilled.

NOTE: The selection in parameter 8-50 Coasting Select determines how bit 03 is linked with the corresponding function of the digital inputs.

<span id="page-38"></span>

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

NOTE: The selection in parameter 8-53 Start Select determines how bit 06 is linked with the corresponding functions of the digital inputs.

### Bit 07, No Function/Reset

- Bit 07 = 0 means that there is no reset.

- Bit 07 = 1 resets a trip. Reset is activated when the signal changes from logic 0 to logic 1.

### Bit 08, No Function/Jog

- Bit 08 = 1 means that the output frequency is as defined in parameter 3-19 Jog Speed [RPM].

### Bit 09, Ramp 1/Ramp 2

- Bit 09 = 0 means that ramp 1 is active (parameter 3-40 Ramp 1 Type to parameter 3-47 Ramp 1 S-ramp Ratio at Decel. Start).

- Bit 09 = 1 means that ramp 2 is active (parameter 3-50 Ramp 2 Type to parameter 3-57 Ramp 2 S-ramp Ratio at Decel. Start).

### Bit 10, Data Invalid/Valid

This bit tells the drive whether the control word should be used or ignored.

- Bit 10 = 0 ignores the control word giving the opportunity to turn off the control word when updating/reading parameters.

<span id="page-39"></span>

- Bit 10 = 1 uses the control word. This function is relevant because the control word is always contained in the telegram, regardless of the type of telegram.

Bit 11, No Function/Relay 01 Active

- Bit 11 = 0 means that the relay is not activated.

- Bit 11 = 1 means that relay 01 is activated if [36] Control word bit 11 is selected in parameter 5-40 Function Relay.

### Bit 12, No Function/Relay 02

- Bit 12 = 0 means that the relay is not activated.

- Bit 12 = 1 means that relay 02 is activated if [37] Control Word Bit 12 is selected in parameter 5-40 Function Relay.

### Bits 13/14, Setup Selection

Bits 13 and 14 are used for selecting between the 4 parameter setups according to the table below. The function is only possible if [9] Multi set-up has been selected in parameter 0-10 Active Set-up. The selection in parameter 8-55 Set-up Select determines how bits 13 and 14 are linked with the corresponding function of the digital inputs. Changing the setup while the drive is running is only possible if the setups have been linked in parameter 0-12 This Set-up Linked to.

**Table 21: Parameter Setups**

|**Setup**|**Bit 13**|**Bit 13**|
|---|---|---|
|1|0|0|
|2|1|0|
|3|0|1|
|4|1|1|

Bit 15, No Function/Reverse

- Bit 15 = 0 means no reversing.

- Bit 15 = 1 means reversing is active.

NOTE: In the factory setting, reversing is set to [0] Digital input in parameter 8-54 Reversing Select.

NOTE: Bit 15 only activates reversing when [1] Bus, [2] Logic AND, or [3] Logic OR is selected.

### 4.11.3 Status Word According to Danfoss FC Profile (STW)

The status word is used to notify a master, for example, a PC, about the status of the drive.

**Table 22: Status Word Bits**

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|00|Control not ready|Control ready|
|01|Drive not ready|Drive ready|
|02|Coasting|Enable|
|03|No error|Trip|
|04|No error|Error (no trip)|
|05|Reserved|–|
|06|No error|Trip lock|

<span id="page-40"></span>

**Table 22: Status Word Bits -** (continued)

|**Bit**|**Bit=0**|**Bit=1**|
|---|---|---|
|07|No warning|Warning|
|08|Speed ≠ reference|Speed = reference|
|09|Local operation|Bus control|
|10|Out of frequency limit|Frequency limit OK|
|11|No operation|In operation|
|12|Drive OK|Stopped, autostart|
|13|Voltage OK|Voltage exceeded|
|14|Torque OK|Torque exceeded|
|15|Thermal OK|Timer exceeded|

### 4.11.4 Explanation of the Status Word Bits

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

### Bit 06, No Error/Trip Lock

- Bit 06 = 0 means that the drive is not in fault mode.

- Bit 06 = 1 means that the drive is tripped and locked.

### Bit 07, No Warning/Warning

- Bit 07 = 0 means that there are no warnings.

- Bit 07 = 1 means that a warning has occurred.

<span id="page-41"></span>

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

<span id="page-42"></span>
