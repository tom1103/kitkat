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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>4 data bytes</td><td>LGE=4+1+1=6 bytes</td></tr>
<tr><td>12 data bytes</td><td>LGE=12+1+1=14 bytes</td></tr>
<tr><td>Telegrams containing texts</td><td>10<sup>(1)</sup>+n bytes</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Parameter commands master</strong>⇒<strong>follower</strong></th></tr>
<tr><td colspan="4"><strong>Bit number</strong></td><td><strong>Parameter command</strong></td></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>No command.</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Read parameter value.</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Write parameter value in RAM (word).</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>1</td><td>Write parameter value in RAM (double word).</td></tr>
<tr><td>1</td><td>1</td><td>0</td><td>1</td><td>Write parameter value in RAM and EEPROM (double word).</td></tr>
</table>
</div>

<span id="page-109"></span>

**Table 45: Parameter Commands - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Parameter commands master</strong>⇒<strong>follower</strong></th></tr>
<tr><td colspan="4"><strong>Bit number</strong></td><td><strong>Parameter command</strong></td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>0</td><td>Write parameter value in RAM and EEPROM (word).</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Read text.</td></tr>
</table>
</div>

**Table 46: Response**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="5"><strong>Response follower</strong>⇒<strong>master</strong></th></tr>
<tr><td colspan="4"><strong>Bit number</strong></td><td><strong>Response</strong></td></tr>
<tr><td>15</td><td>14</td><td>13</td><td>12</td><td></td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>No response.</td></tr>
<tr><td>0</td><td>0</td><td>0</td><td>1</td><td>Parameter value transferred (word).</td></tr>
<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>Parameter value transferred (double word).</td></tr>
<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>Command cannot be performed.</td></tr>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>Text transferred.</td></tr>
</table>
</div>

If the command cannot be performed, the follower sends _0111 Command cannot be performed_ response and issues the following fault reports in Table 47.

**Table 47: Follower Report**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fault code</strong></th><th><strong>FC specification</strong></th></tr>
<tr><td>0</td><td>Illegal parameter number.</td></tr>
<tr><td>1</td><td>Parameter cannot be changed.</td></tr>
<tr><td>2</td><td>Upper or lower limit is exceeded.</td></tr>
<tr><td>3</td><td>Sub-index is corrupted.</td></tr>
<tr><td>4</td><td>No array.</td></tr>
<tr><td>5</td><td>Wrong data type.</td></tr>
<tr><td>6</td><td>Not used.</td></tr>
<tr><td>7</td><td>Not used.</td></tr>
<tr><td>9</td><td>Description element is not available.</td></tr>
<tr><td>11</td><td>No parameter write access.</td></tr>
<tr><td>15</td><td>No text available.</td></tr>
<tr><td>17</td><td>Not applicable while running.</td></tr>
<tr><td>18</td><td>Other errors.</td></tr>
<tr><td>100</td><td>–</td></tr>
<tr><td>&gt;100</td><td>–</td></tr>
<tr><td>130</td><td>No bus access for this parameter.</td></tr>
<tr><td>131</td><td>Write to factory setup is not possible.</td></tr>
<tr><td>132</td><td>No LCP access.</td></tr>
<tr><td>252</td><td>Unknown viewer.</td></tr>
</table>
</div>

<span id="page-110"></span>

**Table 47: Follower Report - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Fault code</strong></th><th><strong>FC specification</strong></th></tr>
<tr><td>253</td><td>Request is not supported.</td></tr>
<tr><td>254</td><td>Unknown attribute.</td></tr>
<tr><td>255</td><td>No error.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data types</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Integer 16</td></tr>
<tr><td>4</td><td>Integer 32</td></tr>
<tr><td>5</td><td>Unsigned 8<sup>(1)</sup></td></tr>
<tr><td>6</td><td>Unsigned 16<sup>(1)</sup></td></tr>
<tr><td>7</td><td>Unsigned 32<sup>(1)</sup></td></tr>
<tr><td>9</td><td>Text string</td></tr>
<tr><td>10</td><td>Byte string</td></tr>
<tr><td>13</td><td>Time difference</td></tr>
<tr><td>33</td><td>Reserved</td></tr>
<tr><td>35</td><td>Bit sequence</td></tr>
</table>
</div>

_1) Unsigned means that there is no operational sign in the telegram._

<span id="page-111"></span>

## 10.4.12 Conversion

The programming guide contains the descriptions of attributes of each parameter. Parameter values are transferred as whole numbers only. Conversion factors are used to transfer decimals.

Parameter 4-12 Motor Speed Low Limit [Hz] has a conversion factor of 0.1. To preset the minimum frequency to 10 Hz, transfer the value 100. A conversion factor of 0.1 means that the value transferred is multiplied by 0.1. The value 100 is thus perceived as 10.0.

**Table 49: Conversion**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Conversion index</strong></th><th><strong>Conversion factor</strong></th></tr>
<tr><td>74</td><td>3600</td></tr>
<tr><td>2</td><td>100</td></tr>
<tr><td>1</td><td>10</td></tr>
<tr><td>0</td><td>1</td></tr>
<tr><td>-1</td><td>0.1</td></tr>
<tr><td>-2</td><td>0.01</td></tr>
<tr><td>-3</td><td>0.001</td></tr>
<tr><td>-4</td><td>0.0001</td></tr>
<tr><td>-5</td><td>0.00001</td></tr>
</table>
</div>

## 10.4.13 Process Words (PCD)

The block of process words is divided into 2 blocks of 16 bits, which always occur in the defined sequence.

**Table 50: Process Words (PCD)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>PCD 1</strong></th><th><strong>PCD 2</strong></th></tr>
<tr><td>Control telegram (master to follower control word)</td><td>Reference value</td></tr>
<tr><td>Control telegram (follower to master) status word</td><td>Present output frequency</td></tr>
</table>
</div>
