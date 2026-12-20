# 7 Application Examples

## 7.1 Example: Process Data with Standard Telegram 1 and Universal Data Block 1

This example shows how to work with standard telegram 1 and universal data block 1, which consists of control word/status word and reference/main actual value. The universal data block 1 also has 2 other words, which can be programmed to monitor process signals, see <u>Table 36.</u>

**Table 36: Example: Process Data with Standard Telegram 1 and Universal Data Block 1**

||**0**||**1**||**2**||**3**||
|---|---|---|---|---|---|---|---|---|
||**CTW**||**MRV**||**PCD [2]**||**PCD [3]**||
|From con-|04|7C|20|00|00|00|00|00|
|troller|||||||||
||**STW**||**MAV**||**PCD [2]**||**PCD [3]**||
|From drive|0F|07|20|00|3F|A6|00|08|
|Byte #|1|2|3|4|5|6|7|8|

The application requires monitoring of the motor torque and digital input, so PCD 2 is set up to read the current motor torque. PCD 3 is set up to monitor the state of an external sensor via the process signal digital input. The sensor is connected to digital input 18.

An external device is also controlled via control word bit 11 and the built-in relay of the drive. Reversing is allowed only when the reversing bit 15 in the control word and digital input 19 are set to high.

For safety reasons, the drive stops the motor if the PROFINET cable is broken, the master has a system failure, or the PLC is in stop mode.

<span id="page-101"></span>

![](_img/p0101-01.png){width=682px}

**Figure 11: Wiring Diagram**

Program the drive as shown in <u>Table 37.</u>

**Table 37: Parameter Settings**

|**Parameter**|**Setting**|
|---|---|
|4-10 Motor Speed Direction|[2] Both directions|
|5-10 Terminal 18 Digital Input|[0] No operations|
|5-11 Terminal 19 Digital Input|[10] Reversing|
|5-40 Functional Relay|[36] Control word bit 11/[37] Control word bit 12|
|8-03 Control Word Timeout Time|1 s|
|8-04 Control Word Timeout Function|[2] Stop|
|8-10 Control Word Profile|[0] FC Profile|
|8-50 Coasting Select|[1] Bus|
|8-51 Quick Stop Select|[1] Bus|
|8-52 DC Brake Select|[1] Bus|
|8-53 Start Select|[1] Bus|
|8-54 Reversing Select|[1] Bus|

<span id="page-102"></span>

**Table 37: Parameter Settings -** (continued)

|**Parameter**|**Setting**|
|---|---|
|8-55 Set-up Select|[1] Bus|
|8-56 Preset Reference Select|[1] Bus|
|9-16 PCD Read Configuration|[2] Sub-index parameter 16-16 Torque [Nm]<br>[3] Subindex parameter 16-60 Digital Input|

## 7.2 Example: Control Word Telegram Using Standard Telegram 1

This example shows how the control word telegram relates to the controller and the drive using the FC control profile.

The control word telegram is sent from the PLC to the drive. Standard telegram 1 is used in the example to demonstrate the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

**Table 38: PCD, Bits 31–16 (MRV)**

||0||1||2||3||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||CTW||MRV||PCD||PCD||||||||||
||04|7C|20|00|||||||||||||
|PQW:|256||258||260||262||||||||||
||CTW||MRV||||||||||||||
|Bit|31|30|29|28|27|26|25|24|23|22|21|20|19|18|17|16|
|num-|||||||||||||||||
|ber:|||||||||||||||||
||0|0|0|0|0|1|0|0|0|1|1|1|1|1|0|0|
||2||||0||||0||||0||||

**Table 39: PCD, Bits 15–0 (CTW)**

||0||1||2||3||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||CTW||MRV||PCD||PCD||||||||||
||04|7C|20|00|||||||||||||
|PQW:|256||258||260||262||||||||||
||CTW||MRV||||||||||||||
|Bit|15|14|13|12|11|10|9|8|7|6|5|4|3|2|1|0|
|num-|||||||||||||||||
|ber:|||||||||||||||||
||0|0|1|0|0|0|0|0|0|0|0|1|0|0|0|0|
||0||||4||||7||||C||||

In this example, Table 38 and Table 39 show the bits contained in the control word, and how they are shown as process data in standard telegram 1, while Table 40 shows the active bit functions and their corresponding bit value.

<span id="page-103"></span>

**Table 40: Control Word Telegram Using Standard Telegram 1**

|**Bit**|**Bit value = 0**|**Bit value = 1**|**Bit value**||
|---|---|---|---|---|
|00|Reference value|External selection lsb|0|C|
|01|Reference value|External selection msb|0||
|02|DC brake|Ramp|1||
|03|Coasting|Enable|1||
|04|Quick stop|Ramp|1|7|
|05|Freeze output|Ramp enable|1||
|06|Ramp stop|Start|1||
|07|No function|Reset|0||
|08|No function|Jog|0|4|
|09|Ramp 1|Ramp 2|0||
|10|Data not valid|Valid|1||
|11|No function|Relay 01 active|0||
|12|No function|Relay 02 active|0|0|
|13|Parameter setup|Selection lsb|0||
|14|Parameter setup|Selection msb|0||
|15|No function|Reversing|0||
|Function active||–|–|–|
|Function inactive||–|–|–|

## 7.3 Example: Status Word Telegram Using Standard Telegram 1

The status word telegram is sent from the drive to the controller. Standard telegram 1 is used in the example to demonstrate the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

**Table 41: PCD, Bits 31–16 (MAV)**

||0||1||2||3||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||STW||MAV||PCD||PCD||||||||||
||0F|07|20|00|||||||||||||
|PIW:|256||258||260||262||||||||||
||STW||MAV||||||||||||||
|Bit|31|30|29|28|27|26|25|24|23|22|21|20|19|18|17|16|
|num-|||||||||||||||||
|ber:|||||||||||||||||
||0|0|0|0|0|1|0|0|0|1|1|1|1|1|0|0|
||2||||0||||0||||0||||

<span id="page-104"></span>

**Table 42: PCD, Bits 15–0 (STW)**

||0||1||2||3||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||STW||MAV||PCD||PCD||||||||||
||0F|07|20|00|||||||||||||
|PIW:|256||258||260||262||||||||||
||STW||MAV||||||||||||||
|Bit|15|14|13|12|11|10|9|8|7|6|5|4|3|2|1|0|
|num-|||||||||||||||||
|ber:|||||||||||||||||
||0|0|1|0|0|0|0|0|0|0|0|0|0|0|0|0|
||0||||F||||0||||7||||

In this example, Table 41 and Table 42 show the bits contained in the status word and how they are shown as process data in the standard telegram, while <u>Table 43 shows the active bit functions and their corresponding bit values.</u>

**Table 43: Status Word Telegram Using Standard Telegram 1**

|**Bit**|**Bit value = 0**|**Bit value = 1**|**Bit value**|
|---|---|---|---|
|00|Control not ready|Control ready|1<br>7|
|01|Drive not ready|Drive ready|1|
|02|Coasting|Enable|1|
|03|No error|Trip|0|
|04|No error|Error (no trip)|0<br>0|
|05|Reserved|–|0|
|06|No error|Trip lock|0|
|07|No warning|Warning|0|
|08|Speed reference|Speed≠reference|1<br>F|
|09|Local operation|Bus control|1|
|10|Outside frequency range|Within frequency range|1|
|11|No operation|In operation|1|
|12|Drive OK|Stopped, auto start|0<br>0|
|13|Voltage OK|Voltage exceeded|0|
|14|Torque OK|Torque exceeded|0|
|15|Timers OK|Timers exceeded|0|
|Function active||–|–<br>–|
|Function inactive||–|–<br>–|

## 7.4 Example: PLC Programming

In this example, standard telegram 1 and universal data block 1 are placed in the following input/output address:

<span id="page-105"></span>

VLT® PROFINET MCA 120 > Programming Guide > Application Examples

![](_img/p0105-01.png){width=682px}

**Figure 12: Standard Telegram 1 and Universal Data Block 1 Placed in the Input/Output Address**

**Table 44: Standard Telegram and Universal Data Block 1 in Input/Output Address**

|**Input**|**256–257**|**258–259**|**260–261**|**262–263**|**Output**|**256–257**|**258–259**|**260–261**|**262–263**|
|---|---|---|---|---|---|---|---|---|---|
|**address**|||||**address**|||||
|Setup|Status|MAV|Motor|Digital in-|Setup|Control|Reference|Not used|Not used|
||word||torque|put||word||||

The network sends a start command (047C hex) and a reference (2000 hex) of 50% to the drive.

![](_img/p0105-06.png){width=682px}

*Figure 13: Network Sends Start Command and Reference*

**Figure 14: Network Reads the Motor Torque**

<span id="page-106"></span>

This network reads the status on the digital inputs from the drive. If digital input 18 is ON, it stops the drive.

![](_img/p0106-02.png){width=682px}

**Figure 15: Network Reads the Status on the Digital Inputs**

This network reverses the motor when digital input 19 is ON, because parameter 8-54 Reversing Select is programmed to Logic AND.

![](_img/p0106-05.png){width=682px}

*Figure 16: Network Reverses the Motor*

**Figure 17: Network Activates Relay 02**

<span id="page-107"></span>
