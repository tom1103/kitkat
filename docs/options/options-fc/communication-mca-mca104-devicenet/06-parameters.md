# 6 Parameters

![](_img/p0030-04.png){width=658px}

<span id="page-31"></span>

![](_img/p0031-03.png){width=321px}

#### 8-08  Readout Filtering

![](_img/p0031-05.png){width=321px}

![](_img/p0031-06.png){width=321px}

#### 8-13  Configurable Status Word STW

![](_img/p0031-08.png){width=321px}

<span id="page-32"></span>

![](_img/p0032-03.png){width=658px}

<span id="page-33"></span>

#### Programming Guide

|**8-4**|**9  BTM Er**|**ror Log**|**8-53  Start S**|**elect**|
|---|---|---|---|---|
|**Ra**|**nge:**|**Function:**|**Option:**|**Function:**|
|0.25|5*[0.000|-<br>List of parameters that failed during||Select control of the frequency converter start|
||9999.25|5]<br>bulk transfer mode. The value after the<br>decimal break is the fault code (255<br>||function via the terminals (digital input) and/or<br>via the fieldbus.|
|||stands for no error).|[0]<br>Digital|Activates a start command via a digital input.|
|**8-5**|**0  Coastin**|**g Select**|input<br>[1]<br>Bus|Activates a start command via the serial|
|**Op**|**tion:**|**Function:**||communication port or fieldbus option.|
|||Select control of the coasting function via the<br>terminals (digital input) and/or via the bus.|[2]<br>Logic<br>AND|Activates a start command via the fieldbus/<br>serial communication port and also via 1 of the|
|[0]|Digital<br>it|Activates start command via a digital input.||digital inputs.|
|[1]|npu<br>B|Atit tt d i th il|[3]* Logic OR|Activates a start command via the fieldbus/|
||us|cvaes sar comman va e sera<br>communication port or fieldbus option.||serial communication port or via 1 of the digital<br>|
|||i||inputs.|
|[2]|Logic AN|D<br>Activates start command via the fieldbus/serial|||
|||communication port and 1 extra digital input.|**8-54  Reversi**|**ng Select**|
|[3]*|Logic OR|Activates start command via the fieldbus/serial|**Option:**|**Function:**|
|||communication port or via 1 of the digital|[0] Digital|Select control of the frequency converter reverse|
|||inputs.|input|function via the terminals (digital input) and/or|
|||||via the fieldbus.|
|**8-5**|**1  Quick**|**Stop Select**|||
||||[1] Bus|Activates the reverse command via the serial|
|Sele<br>|ct control<br>|of the quick stop function via the terminals (digital<br>||communication port or fieldbus option.|
|inp|ut) and/or v|ia the bus.|[2] Logic AND|Activates the reverse command via the fieldbus/|
|**Op**|**tion:**|**Function:**||i<br>serial communication port and also via 1 of the|
|[0]<br>||Digital input<br>||digital inputs.|
|[1]<br>||Bus<br>|[3] Logic OR|Activates the reverse command via the fieldbus/|
|[2]<br>||Logic AND<br>||serial communication port or via 1 of the digital|
|[3]*||Logic OR||inuts|
|**8-5**<br>|**2  DC Bra**<br>|**ke Select**<br>|**8-55  Set-up**|p.<br>**Select**|
|**Op**|**tion:**|**Function:**|||
|||Select control of the DC brake via the terminals|**Option:**|**Function:**|
||i<br>|(digital input) and/or via the fieldbus.<br>**NOTICE**||Select control of the frequency converter set-up<br>selection via the terminals (digital input) and/or<br>via the fieldbus.|
||<br> <br>|**Whenparameter 1-10 Motor Construction is**<br>**set to[1] PM non-salient SPM, only selection**<br>|[0]<br>Digital<br>input|Activates the set-up selection via a digital input.|
|||**[0] Digital input is available.**|[1]<br>Bus|Activates the set-up selection via the serial<br>i|
|||||communication port or fieldbus option.|
|[0]|Digital<br>input<br>|Activates a start command via a digital input.|[2]<br>Logic<br>|Activates the set-up selection via the fieldbus/<br>|
|[1]|Bus<br> <br>i|Activates a start command via the serial communi-<br>cation port or fieldbus option.|AND|serial communication port and via 1 of the<br>digital inputs.|
|[2]|Logic<br>i|Activates a start command via the fieldbus/serial|[3]* Logic OR|Activates the set-up selection via the fieldbus/<br>|
||AND<br>i<br>|i<br>communication port, and also via 1 of the digital||serial communication port or via 1 of the digital<br>|
|||it||inputs.|
|||npus.|||
|[3]|Logic OR<br>i<br>|Activates a start command via the fieldbus/serial<br>|**8-56  Preset**|**Reference Select**|
|||communication port, or via 1 of the digital inputs.|**Oti**|**Fti**|
||||**pon:**|**uncon:**|
|||||Select control of the preset reference selection<br>via the terminals (digital input) and/or via the<br>fieldbus.|

<span id="page-34"></span>

![](_img/p0034-03.png){width=658px}

<span id="page-35"></span>

|**10-11  Proce  i**|**ss Data Config Write**||
|---|---|---|
|Select the pro<br>Elements [2] a<br>and [1] of the   i<br>**Option:**|cess write data for I/O assembly inst<br>nd [3] of this array can be selected.<br>array are fixed.|ances 101/151.<br>Elements [0]<br>**Function:**|
|[303]|Maximum Reference||
|[312]<br>|Catch up/slow Down Value<br>||
|[341]|Ramp 1 Ramp Up Time||
|[342]|Ramp 1 Ramp Down Time||
|[351]|Ramp 2 Ramp Up Time||
|[352]|Ramp 2 Ramp Down Time||
|[380]|Jog Ramp Time||
|[381]|Quick Stop Ramp Time||
|[411]|Motor Speed Low Limit [RPM]||
|[412]|Motor Speed Low Limit [Hz]||
|[413]|Motor Speed High Limit [RPM]||
|[414]|Motor Speed High Limit [Hz]||
|[416]|Torque Limit Motor Mode||
|[417]|Torque Limit Generator Mode||
|[553]|Term. 29 High Ref./Feedb. Value||
|[558]|Term. 33 High Ref./Feedb. Value||
|[590]|Digital & Relay Bus Control||
|[593]|Pulse Out #27 Bus Control||
|[595]|Pulse Out #29 Bus Control||
|[597]|Pulse Out #X30/6 Bus Control||
|[615]|Terminal 53 High Ref./Feedb.<br>Value||
|[625]|Terminal 54 High Ref./Feedb.<br>Value||
|[653]|Term 42 Output Bus Ctrl||
|[663]|Terminal X30/8 Bus Control||
|[673]|Terminal X45/1 Bus Control||
|[683]|Terminal X45/3 Bus Control||
|[748]|PCD Feed Forward||
|[890]|Bus Jog 1 Speed||
|[891]|Bus Jog 2 Speed||
|[1680]|Fieldbus CTW 1||
|[1682]|Fieldbus REF 1||
|[1685]|FC Port CTW 1||
|[1686]|FC Port REF 1||
|**10-12  Proce  i**|**ss Data Config Read**||
|Select the pro<br>Elements [2] a<br>and [1] of the   i|cess read data for I/O assembly inst<br>nd [3] of this array can be selected.<br>array are fixed.|ances 101/151.<br>Elements [0]|
|**Option:**||**Function:**|
|[0]<br>|None||
|[15]<br>|Readout: actual setup||
|[1472]<br>|Legacy Alarm Word||
|[1473]<br>|Legacy Warning Word||
|[1474]<br>|Leg. Ext. Status Word||
|[1500]<br>|Operating hours||
|[1501]<br> <br>[1502]<br>|Running Hours<br>kWh Counter||

|**10-12  Pr  i**|**ocess Data Config Read**||
|---|---|---|
|Select the<br>Elements [2<br>and [1] of t   i|process read data for I/O assembly insta<br>] and [3] of this array can be selected.<br>he array are fixed.|nces 101/151.<br>Elements [0]|
|**Option:**||**Function:**|
|[1600]|Control Word||
|[1601]<br>|Reference [Unit]<br>||
|[1602]|Reference %||
|[1603]|Status Word||
|[1605]|Main Actual Value [%]||
|[1606]|Absolute Position||
|[1609]|Custom Readout||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor Voltage||
|[1613]|Frequency||
|[1614]|Motor current||
|[1615]|Frequency [%]||
|[1616]|Torque [Nm]||
|[1617]|Speed [RPM]||
|[1618]|Motor Thermal||
|[1619]|KTY sensor temperature||
|[1620]|Motor Angle||
|[1621]|Torque [%] High Res.||
|[1622]|Torque [%]||
|[1623]|Motor Shaft Power [kW]||
|[1624]|Calibrated Stator Resistance||
|[1625]|Torque [Nm] High||
|[1630]|DC Link Voltage||
|[1632]|Brake Energy /s||
|[1633]|Brake Energy Average||
|[1634]|Heatsink Temp.||
|[1635]|Inverter Thermal||
|[1638]|SL Controller State||
|[1639]|Control Card Temp.||
|[1645]|Motor Phase U Current||
|[1646]|Motor Phase V Current||
|[1647]|Motor Phase W Current||
|[1648]|Speed Ref. After Ramp [RPM]||
|[1650]|External Reference||
|[1651]|Pulse Reference||
|[1652]|Feedback[Unit]||
|[1653]|Digi Pot Reference||
|[1657]|Feedback [RPM]||
|[1660]|Digital Input||
|[1661]|<br>Terminal 53 Switch Setting||
|[1662]|Analog Input 53||
|[1663]|Terminal 54 Switch Setting||
|[1664]|Analog Input 54||
|[1665]|Analog Output 42 [mA]||
|[1666]|Digital Output [bin]||
|[1667]|Freq. Input #29 [Hz]||
|[1668]|Freq. Input #33 [Hz]||
|[1669]|<br>Pulse Output #27 [Hz]||

<span id="page-36"></span>

|**10-12  Pr  i**|**ocess Data Config Read**||**10-12  P  i**|**rocess Data Config Read**|
|---|---|---|---|---|
|Select the|process read data for I/O assembly insta|nces 101/151.|Select the|process read data for I/O assembly instances 101/151.|
|<br>Elements [<br>and [1] of    i|<br>2] and [3] of this array can be selected.<br>the array are fixed.|<br>Elements [0]|<br>Elements<br>and [1] of    i|<br>[2] and [3] of this array can be selected. Elements [0]<br>the array are fixed.|
|**Option:**||**Function:**|**Option:**|**Function:**|
|[1670]|Pulse Output #29 [Hz]||[3461]|Axis Status|
|[1671]|Relay Output [bin]||[3462]|Program Status|
|[1672]|Counter A||[3464]|MCO 302 Status|
|[1673]|Counter B||[3465]|MCO 302 Control|
|[1674]|Prec. Stop Counter||[3470]|MCO Alarm Word 1|
|[1675]|Analog In X30/11||[3471]|MCO Alarm Word 2|
|[1676]|Analog In X30/12||[4280]|Safe Option Status|
|[1677]|Analog Out X30/8 [mA]||[4282]|Safe Control Word|
|[1678]|Analog Out X45/1 [mA]||[4283]|Safe Status Word|
|[1679]|Analog Out X45/3 [mA]||[4285]|Active Safe Func.|
|[1684]|Comm. Option STW||[4287]|Time Until Manual Test|
|[1687]|Bus Readout Alarm/Warning||||
|[1689]|Configurable Alarm/Warning Word||**10-13  W**<br>|**arning Parameter**<br>|
|[1690]|Alarm Word||**Range:**|**Function:**|
|[1691]|Alarm Word 2||0*[0 - 6|5535 ] View a DeviceNet-specific warning word. One|
|[1692]|Warning Word|||bit is assigned to every warning. Refer to the|
|[1693]|Warning Word 2|||VLT<sup>®</sup>MCA 104 DeviceNet Installation Guidefor|
|[1694]|Ext. Status Word|||further information.|
|[1836]|Analog Input X48/2 [mA]||||
|[1837]|Temp. Input X48/4||**Bit**<br>|**Description**<br>|
|[1838]|Temp. Input X48/7||0|Bus not active.<br>|
|[1839]|Temp. Input X48/10||1<br>|Explicit connection timeout.<br>|
|[1843]|Analog Out X49/7||2|I/O connection.<br>|
|[1844]|Analog Out X49/9||3<br>|Retry limit reached.<br>|
|[1845]|Analog Out X49/11||4|Actual is not updated.<br>f|
|[1860]|Digital Input 2||5|CAN bus off.<br>|
|[3421]|PCD 1 Read from MCO||6|I/O send error.<br>|
|[3422]|PCD 2 Read from MCO||7|Initialization error.|
|[3423]|PCD 3 Read from MCO||8|No bus supply.|
|[3424]|PCD 4 Read from MCO||9<br>|Bus off.<br>|
|[3425]|PCD 5 Read from MCO||10|Error passive.|
|[3426]|PCD 6 Read from MCO||11|Error warning.|
|[3427]|PCD 7 Read from MCO||12|Duplicate MAC ID error.|
|[3428]|PCD 8 Read from MCO||13|RX queue overrun.|
|[3429]|PCD 9 Read from MCO||14|TX queue overrun.|
|[3430]|PCD 10 Read from MCO||15|CAN overrun.|
|[3440]|Digital Inputs||**Table 61**|**Warning Bits**|
|[3441]|Digital Outputs||**.**||
|[3450]|Actual Position||**10-14  N**|**et Reference**|
|[3451]|Commanded Position||<br>Read onl|<br>from LCP|
|[3452]|Actual Master Position||y|.|
|[3453]|Slave Index Position||**Option:**|**Function:**|
|[3454]|Master Index Position|||Select the reference source in instances 21/71 and|
|[3455]|Curve Position|||20/70.|
|[3456]|Track Error||[0]* Off|Enables reference via analog/digital inputs.|
|[3457]|Synchronizing Error||[1]<br>On|Enables reference via the fieldbus.|
|[3458]|Actual Velocity|||i|
|[3459]|Actual Master Velocity||||
|[3460]|<br>Synchronizing Status||||

<span id="page-37"></span>

![](_img/p0037-02.png){width=658px}

<span id="page-38"></span>

## 6.2 Parameter List

|**Parameter**|**Default value**|**Range**|**Conversion**|**Data type**|
|---|---|---|---|---|
||||**index**||
|Parameter 8-01 Control Site|[0] Dig. & ctrl. word|[0–2]|–|5|
|Parameter 8-02 Control Word Source|[0] FC RS485|[0–4]|–|5|
|Parameter 8-03 Control Word Timeout Time|1 s|0.1–18000|-1|7|
|Parameter 8-04 Control Word Timeout Function|[0] Off|[0–10]|-1|5|
|Parameter 8-05 End-of-Timeout Function|[0] Hold set-up|[0–1]|–|5|
|Parameter 8-06 Reset Control Word Timeout|[0] Do not reset|[0–1]|–|5|
|Parameter 8-07 Diagnosis Trigger|[0] Disable|[0–3]|–|5|
|Parameter 8-10 Control Word Profile|[0] FC profile|[0–x]|–|5|
|Parameter 8-50 Coasting Select|[3] Logic OR|[0–3]|–|5|
|Parameter 8-51 Quick Stop Select|[3] Logic OR|[0–3]|–|5|
|Parameter 8-52 DC Brake Select|[3] Logic OR|[0–3]|–|5|
|Parameter 8-53 Start Select|[3] Logic OR|[0–3]|–|5|
|Parameter 8-54 Reversing Select|[3] Logic OR|[0–3]|–|5|
|Parameter 8-55 Set-up Select|[3] Logic OR|[0–3]|–|5|
|Parameter 8-56 Preset Reference Select|[3] Logic OR|[0–3]|–|5|
|Parameter 8-90 Bus Jog 1 Speed|100 RPM|0–parameter 4-13 Motor<br>Speed High Limit [RPM]|67|6|
|Parameter 8-91 Bus Jog 2 Speed|200 RPM|0–parameter 4-13 Motor<br>Speed High Limit [RPM]|67|6|
|Parameter 10-00 CAN Protocol|[1] DeviceNet|[0–1]|–|5|
|Parameter 10-01 Baud Rate Select|[20] 125 Kbps|[20–22]|–|5|
|Parameter 10-02 MAC ID|63|0–63|0|5|
|Parameter 10-05 Readout Transmit Error<br>Counter|0|0–255|0|5|
|Parameter 10-06 Readout Receive Error Counter|0|0–255|0|6|
|Parameter 10-07 Readout Bus Off Counter|0|0–1000|0||
|Parameter 10-10 Process Data Type Selection|[0]/[2]|[0–3]|0|5|
|Parameter 10-11 Process Data Config Write|0|list|0|5|
|Parameter 10-12 Process Data Config Read|0|list|0|5|
|Parameter 10-13 Warning Parameter|0|0–FFFF|0|5|
|Parameter 10-14 Net Reference|[0] Off|[0–1]|–|5|
|Parameter 10-15 Net Control|[0] Off|[0–1]|–|5|
|Parameter 10-20 COS Filter 1|0|0–FFFF|0|6|
|Parameter 10-21 COS Filter 2|0|0–FFFF|0|6|
|Parameter 10-22 COS Filter 3|0|0–FFFF|0|6|
|Parameter 10-23 COS Filter 4|0|0–FFFF|0|6|
|Parameter 10-31 Store Data Values|[0] Off|[0–2]|–|5|
|Parameter 10-32 Devicenet Revision|–|–|–|6|
|Parameter 10-33 Store Always|[0] Off|[0–1]|–|5|
|Parameter 16-90 Alarm Word|0|0–FFFF|0|7|
|Parameter 16-92 Warning Word|0|0–FFFF|0|7|

**Table 6.2 Parameter List**

<span id="page-39"></span>

## 6.3 Data Types Supported

### 6.3.1 Object and Data Types Supported

|**Data type**|**Description**|
|---|---|
|3|Integer 16|
|4|Integer 32|
|5|Unsigned 8|
|6|Unsigned 16|
|7|Unsigned 32|
|9|Visible string|
|10|Byte string|
|33|Standardized value (16 bit)|
|35|Bit sequence|
|41|Byte|
|42|Word|

**Table 6.3 Data Types Supported**

### 6.3.2 Conversion Index

Conversion index refers to a conversion figure used when writing or reading to parameters.

|**Conversion**|**Conversion**|
|---|---|
|**index**|**factor**|
|100|1|
|67|1/60|
|6|1000000|
|5|100000|
|4|10000|
|3|1000|
|2|100|
|1|10|
|0|1|
|-1|0.1|
|-2|0.01|
|-3|0.001|
|-4|0.0001|
|-5|0.00001|
|-6|0.000001|

**Table 6.4 Conversion Index**

<span id="page-40"></span>
