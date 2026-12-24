# 10.4 FC Protocol Message Framing Structure

## 10.4.1 Content of a Character (byte)

Each character transferred begins with a start bit. Then 8 data bits are transferred, corresponding to a byte. Each character is secured via a parity bit. This bit is set at 1 when it reaches parity. Parity is when there is an equal number of 1s in the 8 data bits and the parity bit in total. A stop bit completes a character, consisting of 11 bits in all.

![](../_img/p0106-16.png){width=684px}

**Figure 104: Content of a Character**

## 10.4.2 Telegram Structure

Each telegram has the following structure:

- Start character (STX) = 02 hex.

- A byte denoting the telegram length (LGE).

- A byte denoting the drive address (ADR).

Several data bytes (variable, depending on the type of telegram) follow.

A data control byte (BCC) completes the telegram.

<span id="page-107"></span>

![](../_img/p0107-01.png){width=684px}

**Figure 105: Telegram Structure**

## 10.4.3 Telegram Length (LGE)

The telegram length is the number of data bytes plus the address byte ADR and the data control byte BCC.

**Table 44: Length of Telegrams**

|4 data bytes|LGE=4+1+1=6 bytes|
|---|---|
|12 data bytes|LGE=12+1+1=14 bytes|
|Telegrams containing texts|10<sup>(1)</sup>+n bytes|

_1) 10 represents the fixed characters, while n is variable (depending on the length of the text)._

## 10.4.4 Drive Address (ADR)

Address format 1–126

- Bit 7 = 1 (address format 1–126 active).

- Bit 0–6 = drive address 1–126.

- Bit 0–6 = 0 broadcast.

The follower returns the address byte unchanged to the master in the response telegram.

## 10.4.5 Data Control Byte (BCC)

The checksum is calculated as an XOR-function. Before the 1st byte in the telegram is received, the calculated checksum is 0.

## 10.4.6 The Data Field

The structure of data blocks depends on the type of telegram. There are 3 telegram types, and the type applies to both control telegrams (master=>follower) and response telegrams (follower=>master).

The 3 types of telegram are:

- Process block (PCD)

- Parameter block

- Text block

#### Process block (PCD)

The PCD is made up of a data block of 4 bytes (2 words) and contains:

- Control word and reference value (from master to follower).

- Status word and present output frequency (from follower to master).

|STX|LGE<br>ADR|PCD1|PCD2|BCC<br>e30ba269.10|
|---|---|---|---|---|

**Figure 106: Process Block**

<span id="page-108"></span>

#### Parameter block

The parameter block is used to transfer parameters between master and follower. The data block is made up of 12 bytes (6 words) and also contains the process block.

![](../_img/p0108-03.png){width=684px}

*Figure 107: Parameter Block*

**Figure 108: Text Block**

## 10.4.7 The PKE Field

The PKE field contains 2 subfields:

- Parameter command and response (AK).

![](../_img/p0108-08.png){width=684px}

**Figure 109: PKE Field**

Bits 12–15 transfer parameter commands from master to follower and return processed follower responses to the master.

**Table 45: Parameter Commands**

|**Parameter commands master⇒follower**|||||
|---|---|---|---|---|
|**Bit number**||||**Parameter command**|
|15|14|13|12||
|0|0|0|0|No command.|
|0|0|0|1|Read parameter value.|
|0|0|1|0|Write parameter value in RAM (word).|
|0|0|1|1|Write parameter value in RAM (double word).|
|1|1|0|1|Write parameter value in RAM and EEPROM (double word).|

<span id="page-109"></span>

**Table 45: Parameter Commands - (continued)**

|**Parameter commands master⇒follower**||||
|---|---|---|---|
|**Bit number**|||**Parameter command**|
|1|1<br>1|0|Write parameter value in RAM and EEPROM (word).|
|1|1<br>1|1|Read text.|

**Table 46: Response**

|**Response follower⇒master**|||||
|---|---|---|---|---|
|**Bit number**||||**Response**|
|15|14|13|12||
|0|0|0|0|No response.|
|0|0|0|1|Parameter value transferred (word).|
|0|0|1|0|Parameter value transferred (double word).|
|0|1|1|1|Command cannot be performed.|
|1|1|1|1|Text transferred.|

If the command cannot be performed, the follower sends _0111 Command cannot be performed_ response and issues the following fault reports in Table 47.

**Table 47: Follower Report**

|**Fault code**|**FC specification**|
|---|---|
|0|Illegal parameter number.|
|1|Parameter cannot be changed.|
|2|Upper or lower limit is exceeded.|
|3|Sub-index is corrupted.|
|4|No array.|
|5|Wrong data type.|
|6|Not used.|
|7|Not used.|
|9|Description element is not available.|
|11|No parameter write access.|
|15|No text available.|
|17|Not applicable while running.|
|18|Other errors.|
|100|–|
|>100|–|
|130|No bus access for this parameter.|
|131|Write to factory setup is not possible.|
|132|No LCP access.|
|252|Unknown viewer.|

<span id="page-110"></span>

**Table 47: Follower Report - (continued)**

|**Fault code**|**FC specification**|
|---|---|
|253|Request is not supported.|
|254|Unknown attribute.|
|255|No error.|

## 10.4.8 Parameter Number (PNU)

Bits 0–11 transfer parameter numbers. The function of the relevant parameter is defined in the parameter description in the programming guide of the drive.

## 10.4.9 Index (IND)

The index is used with the parameter number to read/write access parameters with an index, for example, parameter 15-30 Alarm Log: Error Code. The index consists of 2 bytes: a low byte and a high byte.

Only the low byte is used as an index.

## 10.4.10 Parameter Value (PWE)

The parameter value block consists of 2 words (4 bytes), and the value depends on the defined command (AK). The master prompts for a parameter value when the PWE block contains no value. To change a parameter value (write), write the new value in the PWE block and send from the master to the follower.

When a follower responds to a parameter request (read command), the present parameter value in the PWE block is transferred and returned to the master. If a parameter contains several data options, for example, parameter 0-01 Language, select the data value by entering the value in the PWE block. Serial communication is only capable of reading parameters containing data type 9 (text string).

Parameter 15-40 FC Type to parameter 15-53 Power Card Serial Number contain data type 9. For example, read the unit size and mains voltage range in parameter 15-40 FC Type. When a text string is transferred (read), the length of the telegram is variable, and the texts are of different lengths. The telegram length is defined in the 2nd byte of the telegram (LGE). When using text transfer, the index character indicates whether it is a read, or a write command.

To read a text via the PWE block, set the parameter command (AK) to F hex. The index character high-byte must be 4.

## 10.4.11 Data Types Supported by the Drive

**Table 48: Data Types**

|**Data types**|**Description**|
|---|---|
|3|Integer 16|
|4|Integer 32|
|5|Unsigned 8<sup>(1)</sup>|
|6|Unsigned 16<sup>(1)</sup>|
|7|Unsigned 32<sup>(1)</sup>|
|9|Text string|
|10|Byte string|
|13|Time difference|
|33|Reserved|
|35|Bit sequence|

_1) Unsigned means that there is no operational sign in the telegram._

<span id="page-111"></span>

## 10.4.12 Conversion

The programming guide contains the descriptions of attributes of each parameter. Parameter values are transferred as whole numbers only. Conversion factors are used to transfer decimals.

Parameter 4-12 Motor Speed Low Limit [Hz] has a conversion factor of 0.1. To preset the minimum frequency to 10 Hz, transfer the value 100. A conversion factor of 0.1 means that the value transferred is multiplied by 0.1. The value 100 is thus perceived as 10.0.

**Table 49: Conversion**

|**Conversion index**|**Conversion factor**|
|---|---|
|74|3600|
|2|100|
|1|10|
|0|1|
|-1|0.1|
|-2|0.01|
|-3|0.001|
|-4|0.0001|
|-5|0.00001|

## 10.4.13 Process Words (PCD)

The block of process words is divided into 2 blocks of 16 bits, which always occur in the defined sequence.

**Table 50: Process Words (PCD)**

|**PCD 1**|**PCD 2**|
|---|---|
|Control telegram (master to follower control word)|Reference value|
|Control telegram (follower to master) status word|Present output frequency|
