# 7 Application Examples

## 7.1 Example 1: Process Data with PPO Type 6

This example shows how to work with PPO type 6, which consists of control word/status word and reference/main actual value. The PPO also has 2 extra words, which can be programmed to monitor process signals:

|||**PC**|**V**||||||**P**|**CD**|||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||**1**|**2**|**3**|**4**|**5**|**6**|**7**|**8**|**9**|**10**|
||**PCA**|**IND**|**PV**|**A**|**CTW**|**MRV**|**PCD**|**PCD**|**PCD**|**PCD**|**PCD**|**PCD**|**PCD**|**PCD**|
||||||**STW**|**MAV**|||||||||
|Bit|1<br>2|3<br>4|5<br>6|7<br>8|9<br>10|11<br>12|13<br>14|15<br>16|17<br>18|19<br>20|21<br>22|23<br>24|25<br>26|27<br>28|
|number|||||||||||||||
|Type 6|||||||||||||||

**Table 7.1 Example: Process Data with PPO Type 6**

The application requires monitoring of the motor torque and digital input, so PCD 3 is set up to read the current motor torque. PCD 4 is set up to monitor the state of an external sensor via the process signal digital input. The sensor is connected to digital input 18.

An external device is also controlled via control word bit 11 and the built-in relay of the frequency converter. Reversing is allowed only when the reversing bit 15 in the control word and the digital input 19 are set to high.

For safety reasons, the frequency converter stops the motor if:

- The PROFIBUS cable is broken.

- The master has a system failure.

- The PLC is in stop mode.

![](_img/p0050-14.png){width=307px}

![](_img/p0050-15.png){width=147px}

*Illustration 7.1 Wiring Diagram*

<span id="page-51"></span>

Program the frequency converter as in Table 7.2:

|**Parameter**|**Setting**|
|---|---|
|Parameter 4-10 Motor Speed Direction|[2] Both directions|
|Parameter 5-10 Terminal 18 Digital Input|[0] No operation|
|Parameter 5-11 Terminal 19 Digital Input|[10] Reversing|
|Parameter 5-40 Function Relay|[36/37] Control word bit 11/12|
|Parameter 8-03 Control Word Timeout Time|1 s|
|Parameter 8-04 Control Word Timeout Function|[2] Stop|
|Parameter 8-10 Control Word Profile|[0] FC Profile|
|Parameter 8-50 Coasting Select|[1] Bus|
|Parameter 8-51 Quick Stop Select|[1] Bus|
|Parameter 8-52 DC Brake Select|[1] Bus|
|Parameter 8-53 Start Select|[1] Bus|
|Parameter 8-54 Reversing Select|[2] Logic AND|
|Parameter 8-55 Set-up Select|[1] Bus|
|Parameter 8-56 Preset Reference Select|[1] Bus|
|Parameter 9-16 PCD Read Configuration|[2] Sub index parameter 16-16 Torque [Nm]<br>[3] Sub index parameter 16-60 Digital Input|
|Parameter 9-18 Node Address|Set the address|

**Table 7.2 Parameter Settings**

## 7.2 Example 2: Control Word Telegram using PPO Type

This example shows how the control word telegram relates to the PLC and the frequency converter, using FC control profile.

The PLC sends the control word telegram to the frequency converter. In the example, PPO Type 3 demonstrates the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

Table 7.3 indicates the bits contained within the control word, and how they are presented as process data in PPO type 3 for this example.

|||||**P**|**CV**|||||||||**PC**|**D**||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||**1**||**2**||**3**|**4**|**5**|**6**|
||**P**|**CA**||**IND**||**PV**|**A**|||**C**|**TW**|**M**|**RV**|**P**|**CD**|**PCD**|**PCD**|**PCD**|
|||||||||||04|7C|20|00||||||
|PQW|256||258||260||2|62||264||266||268||270|272|274|
|||||maste|r slave|||||CTW||MRV|||||||
|Bit|15|14|13|12|11|10|9||8|7|6|5|4|3|2|1<br>0|||
|number|||||||||||||||||||
||0|0|0|0|0|1|0||0|0|1|1|1|1|1|0<br>0|||
||||**0**|||**4**||||||**7**|||**C**||||

**Table 7.3 Example: Control Word Telegram using PPO Type**

<span id="page-52"></span>

Table 7.4 indicates the bit functions and corresponding bit values which are active for this example.

|**Bit**||**Bit value=0**|**Bit value=1**|**Bit value**|
|---|---|---|---|---|
|00||Reference value|External selection lsb|0|
|01||Reference value|External selection msb|**C**<br>0|
|02||DC brake|Ramp|1|
|03||Coasting|Enable|1|
|04||Quick stop|Ramp|1|
|05||Freeze output|Ramp enable|**7**<br>1|
|06||Ramp stop|Start|1|
|07||No function|Reset|0|
|08||No function|Jog|0|
|09||Ramp 1|Ramp 2|0|
|10||Data not valid|Valid|**4**<br>1|
|11||No function|Relay 01 active|0|
|12||No function|Relay 02 active|0|
|13||Parameter set-up|Selection lsb|0|
|14||Parameter set-up|Selection msb|**0**<br>0|
|15||No function|Reversing|0|
|Function acti|ve||||
|Function inac|tiv|e|||

**Table 7.4 Active Bit Functions for Control Word Telegram using PPO Type**

## 7.3 Example 3: Status Word Telegram using PPO Type

This example shows how the control word telegram relates to the PLC and the frequency converter, using FC control profile.

The PLC sends the control word telegram to the frequency converter. In the example, PPO type 3 demonstrates the full range of modules. All the values shown are arbitrary and are provided for demonstration purposes only.

Table 7.5 indicates the bits contained within the status word, and how they are presented as process data in PPO type 3 for this example.

|||||**P**|**CV**||||||||**PC**|**D**||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||**1**||**2**||**3**|**4**|**5**|**6**|
||**P**|**CA**||**IND**||**PV**|**A**||**C**|**TW**|**M**|**RV**|**P**|**CD**|**PCD**|**PCD**|**PCD**|
||||||||||0F|07|20|00||||||
|PIW|256||258||260||262||264||266||268||270|272|274|
|||||maste|r slave||||STW||MAV|||||||
|Bit|15|14|13|12|11|10|9|8|7|6|5|4|3|2|1<br>0|||
|number||||||||||||||||||
||0|0|0|0|0|1|0|0|0|1|1|1|1|1|0<br>0|||
||||**0**|||**4**|||||**7**|||**C**||||

**Table 7.5 Example: Status Word Telegram using PPO Type**

<span id="page-53"></span>

Table 7.6 indicates the bit functions and the corresponding bit values which are active for this example.

|**Bit**|**Bit value=0**|**Bit value=1**|**Bit value**|
|---|---|---|---|
|00|Control not ready|Control ready|1|
|01|Drive not ready|Drive ready|1|
|02|Coasting|Enable|**7**<br>1|
|03|No error|Trip|0|
|04|No error|Error (no trip)|0|
|05|Reserved|–|**0**<br>0|
|06|No error|Trip lock|0|
|07|No warning|Warning|0|
|08|Speed reference|Speed = reference|1|
|09|Local operation|Bus control|1|
|10|Outside frequency range|Within frequency range|**F**<br>1|
|11|No operation|In operation|1|
|12|Drive OK|Stopped, auto start|0|
|13|Voltage OK|Voltage exceeded|0|
|14|Torque OK|Torque exceeded|**0**<br>0|
|15|Timers OK|Timers exceeded|0|
|Function ac|tive|||
|Function in|active|||

**Table 7.6 Active Bit Functions for Status Word Telegram using PPO Type**

## 7.4 Example 4: PLC Programming

In this example, PPO type 6 is placed in the input/output address, see Illustration 7.2 and Table 7.7.

![](_img/p0053-08.png){width=632px}

**Illustration 7.2 FC 302 and PPO Type 6 PCD**

|**Input**|**256–257**|**258–259**|**260–261**|**262–263**|**Output**|**256–257**|**258–259**|**260–261**|**262–263**|
|---|---|---|---|---|---|---|---|---|---|
|**address**|||||**address**|||||
|Set-up|Status word|MAV|Motor|Digital|Set-up|Control|Reference|Not used|Not used|
||||torque|input||word||||

**Table 7.7 Input/Output Address Set-up**

<span id="page-54"></span>

This network sends a start command (047C hex) and a reference (2000 hex) of 50% to the frequency converter.

![](_img/p0054-04.png){width=307px}

This network activates relay 02.

130BA110.10 **Illustration 7.7 Network Activates Relay 02**

**Illustration 7.3 Network Sends a Start Command and a Reference of 50% to the Frequency Converter.**

This network reads the motor torque from the frequency converter. A new reference is sent to the frequency converter because the motor torque (86.0%) is higher than the compared value.

![](_img/p0054-09.png){width=307px}

**Illustration 7.4 Network Reads the Motor Torque from the Frequency Converter**

This network reads the status on the digital inputs from the frequency converter. If digital input 18 is On, it stops the frequency converter.

![](_img/p0054-12.png){width=307px}

**Illustration 7.5 Network Reads the Status on the Digital Inputs from the Frequency Converter**

This network reverses the motor when digital input 19 is ON, because parameter 8-54 Reversing Select is programmed to Logic AND.

![](_img/p0054-15.png){width=307px}

**Illustration 7.6 Network Reverses the Motor When Digital Input 19 is ON**

<span id="page-55"></span>
