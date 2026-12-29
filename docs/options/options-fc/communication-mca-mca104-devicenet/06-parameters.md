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

|**8-4**|**9  BTM Error Log**||**8-53  Start Select**||
|---|---|---|---|---|
|**Range:**||**Function:**|**Option:**|**Function:**|
|0.25|5*[0.000|-<br>List of parameters that failed during||Select control of the frequency converter start|
||9999.25|5]<br>bulk transfer mode. The value after the<br>decimal break is the fault code (255<br>||function via the terminals (digital input) and/or<br>via the fieldbus.|
|||stands for no error).|[0]<br>Digital|Activates a start command via a digital input.|
|**8-5**|**0  Coasting Select**||input<br>[1]<br>Bus|Activates a start command via the serial|
|**Option:**||**Function:**||communication port or fieldbus option.|
|||Select control of the coasting function via the<br>terminals (digital input) and/or via the bus.|[2]<br>Logic<br>AND|Activates a start command via the fieldbus/<br>serial communication port and also via 1 of the|
|[0]|Digital<br>it|Activates start command via a digital input.||digital inputs.|
|[1]|npu<br>B|Atit tt d i th il|[3]* Logic OR|Activates a start command via the fieldbus/|
||us|cvaes sar comman va e sera<br>communication port or fieldbus option.||serial communication port or via 1 of the digital<br>|
|||i||inputs.|
|[2]|Logic AND<br>Activates start command via the fieldbus/serial||||
|||communication port and 1 extra digital input.|**8-54  Reversing Select**||
|[3]*|Logic OR|Activates start command via the fieldbus/serial|**Option:**|**Function:**|
|||communication port or via 1 of the digital|[0] Digital|Select control of the frequency converter reverse|
|||inputs.|input|function via the terminals (digital input) and/or|
|||||via the fieldbus.|
|**8-5**|**1  Quick**|**Stop Select**|||
||||[1] Bus|Activates the reverse command via the serial|
|Sele<br>|ct control<br>|of the quick stop function via the terminals (digital<br>||communication port or fieldbus option.|
|input) and/or via the bus.|||[2] Logic AND|Activates the reverse command via the fieldbus/|
|**Option:**||**Function:**||i<br>serial communication port and also via 1 of the|
|[0]<br>||Digital input<br>||digital inputs.|
|[1]<br>||Bus<br>|[3] Logic OR|Activates the reverse command via the fieldbus/|
|[2]<br>||Logic AND<br>||serial communication port or via 1 of the digital|
|[3]*||Logic OR||inuts|
|**8-5**<br>|**2  DC Bra**<br>|**ke Select**<br>|**8-55  Set-up**|p.<br>**Select**|
|**Option:**||**Function:**|||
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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>10-12 Process Data Conﬁg Read</strong></th></tr>
<tr><td colspan="3">Select the process read data for I/O assembly instances 101/151. Elements [2] and [3] of this array can be selected. Elements [0] and [1] of the array are ﬁxed.<br><strong>Option: Function:</strong></td></tr>
<tr><td>[1600]</td><td>Control Word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [Unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference %</td><td></td></tr>
<tr><td>[1603]</td><td>Status Word</td><td></td></tr>
<tr><td>[1605]</td><td>Main Actual Value [%]</td><td></td></tr>
<tr><td>[1606]</td><td>Absolute Position</td><td></td></tr>
<tr><td>[1609]</td><td>Custom Readout</td><td></td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td></td></tr>
<tr><td>[1612]</td><td>Motor Voltage</td><td></td></tr>
<tr><td>[1613]</td><td>Frequency</td><td></td></tr>
<tr><td>[1614]</td><td>Motor current</td><td></td></tr>
<tr><td>[1615]</td><td>Frequency [%]</td><td></td></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Speed [RPM]</td><td></td></tr>
<tr><td>[1618]</td><td>Motor Thermal</td><td></td></tr>
<tr><td>[1619]</td><td>KTY sensor temperature</td><td></td></tr>
<tr><td>[1620]</td><td>Motor Angle</td><td></td></tr>
<tr><td>[1621]</td><td>Torque [%] High Res.</td><td></td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td></td></tr>
<tr><td>[1623]</td><td>Motor Shaft Power [kW]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated Stator Resistance</td><td></td></tr>
<tr><td>[1625]</td><td>Torque [Nm] High</td><td></td></tr>
<tr><td>[1630]</td><td>DC Link Voltage</td><td></td></tr>
<tr><td>[1632]</td><td>Brake Energy /s</td><td></td></tr>
<tr><td>[1633]</td><td>Brake Energy Average</td><td></td></tr>
<tr><td>[1634]</td><td>Heatsink Temp.</td><td></td></tr>
<tr><td>[1635]</td><td>Inverter Thermal</td><td></td></tr>
<tr><td>[1638]</td><td>SL Controller State</td><td></td></tr>
<tr><td>[1639]</td><td>Control Card Temp.</td><td></td></tr>
<tr><td>[1645]</td><td>Motor Phase U Current</td><td></td></tr>
<tr><td>[1646]</td><td>Motor Phase V Current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor Phase W Current</td><td></td></tr>
<tr><td>[1648]</td><td>Speed Ref. After Ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>External Reference</td><td></td></tr>
<tr><td>[1651]</td><td>Pulse Reference</td><td></td></tr>
<tr><td>[1652]</td><td>Feedback[Unit]</td><td></td></tr>
<tr><td>[1653]</td><td>Digi Pot Reference</td><td></td></tr>
<tr><td>[1657]</td><td>Feedback [RPM]</td><td></td></tr>
<tr><td>[1660]</td><td>Digital Input</td><td></td></tr>
<tr><td>[1661]</td><td>Terminal 53 Switch Setting</td><td></td></tr>
<tr><td>[1662]</td><td>Analog Input 53</td><td></td></tr>
<tr><td>[1663]</td><td>Terminal 54 Switch Setting</td><td></td></tr>
<tr><td>[1664]</td><td>Analog Input 54</td><td></td></tr>
<tr><td>[1665]</td><td>Analog Output 42 [mA]</td><td></td></tr>
<tr><td>[1666]</td><td>Digital Output [bin]</td><td></td></tr>
<tr><td>[1667]</td><td>Freq. Input #29 [Hz]</td><td></td></tr>
<tr><td>[1668]</td><td>Freq. Input #33 [Hz]</td><td></td></tr>
<tr><td>[1669]</td><td>Pulse Output #27 [Hz]</td><td></td></tr>
</table>
</div>

<span id="page-36"></span>

|**10-12  Pr  i**|**ocess Data Config Read**||**10-12  P  i**|**rocess Data Config Read**|
|---|---|---|---|---|
|Select the|process read data for I/O assembly instances 101/151.||Select the|process read data for I/O assembly instances 101/151.|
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
|[3450]|Actual Position||**10-14  Net Reference**||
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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Default value</strong></th><th><strong>Range</strong></th><th><strong>Conversion</strong><br><strong>index</strong></th><th><strong>Data type</strong></th></tr>
<tr><td>Parameter 8-01 Control Site</td><td>[0] Dig. &amp; ctrl. word</td><td>[0–2]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-02 Control Word Source</td><td>[0] FC RS485</td><td>[0–4]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-03 Control Word Timeout Time</td><td>1 s</td><td>0.1–18000</td><td>-1</td><td>7</td></tr>
<tr><td>Parameter 8-04 Control Word Timeout Function</td><td>[0] Oﬀ</td><td>[0–10]</td><td>-1</td><td>5</td></tr>
<tr><td>Parameter 8-05 End-of-Timeout Function</td><td>[0] Hold set-up</td><td>[0–1]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-06 Reset Control Word Timeout</td><td>[0] Do not reset</td><td>[0–1]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-07 Diagnosis Trigger</td><td>[0] Disable</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-10 Control Word Proﬁle</td><td>[0] FC proﬁle</td><td>[0–x]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-50 Coasting Select</td><td>[3] Logic OR</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-51 Quick Stop Select</td><td>[3] Logic OR</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-52 DC Brake Select</td><td>[3] Logic OR</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-53 Start Select</td><td>[3] Logic OR</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-54 Reversing Select</td><td>[3] Logic OR</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-55 Set-up Select</td><td>[3] Logic OR</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-56 Preset Reference Select</td><td>[3] Logic OR</td><td>[0–3]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 8-90 Bus Jog 1 Speed</td><td>100 RPM</td><td>0–parameter 4-13 Motor Speed High Limit [RPM]</td><td>67</td><td>6</td></tr>
<tr><td>Parameter 8-91 Bus Jog 2 Speed</td><td>200 RPM</td><td>0–parameter 4-13 Motor Speed High Limit [RPM]</td><td>67</td><td>6</td></tr>
<tr><td>Parameter 10-00 CAN Protocol</td><td>[1] DeviceNet</td><td>[0–1]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 10-01 Baud Rate Select</td><td>[20] 125 Kbps</td><td>[20–22]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 10-02 MAC ID</td><td>63</td><td>0–63</td><td>0</td><td>5</td></tr>
<tr><td>Parameter 10-05 Readout Transmit Error Counter</td><td>0</td><td>0–255</td><td>0</td><td>5</td></tr>
<tr><td>Parameter 10-06 Readout Receive Error Counter</td><td>0</td><td>0–255</td><td>0</td><td>6</td></tr>
<tr><td>Parameter 10-07 Readout Bus Oﬀ Counter</td><td>0</td><td>0–1000</td><td>0</td><td></td></tr>
<tr><td>Parameter 10-10 Process Data Type Selection</td><td>[0]/[2]</td><td>[0–3]</td><td>0</td><td>5</td></tr>
<tr><td>Parameter 10-11 Process Data Conﬁg Write</td><td>0</td><td>list</td><td>0</td><td>5</td></tr>
<tr><td>Parameter 10-12 Process Data Conﬁg Read</td><td>0</td><td>list</td><td>0</td><td>5</td></tr>
<tr><td>Parameter 10-13 Warning Parameter</td><td>0</td><td>0–FFFF</td><td>0</td><td>5</td></tr>
<tr><td>Parameter 10-14 Net Reference</td><td>[0] Oﬀ</td><td>[0–1]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 10-15 Net Control</td><td>[0] Oﬀ</td><td>[0–1]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 10-20 COS Filter 1</td><td>0</td><td>0–FFFF</td><td>0</td><td>6</td></tr>
<tr><td>Parameter 10-21 COS Filter 2</td><td>0</td><td>0–FFFF</td><td>0</td><td>6</td></tr>
<tr><td>Parameter 10-22 COS Filter 3</td><td>0</td><td>0–FFFF</td><td>0</td><td>6</td></tr>
<tr><td>Parameter 10-23 COS Filter 4</td><td>0</td><td>0–FFFF</td><td>0</td><td>6</td></tr>
<tr><td>Parameter 10-31 Store Data Values</td><td>[0] Oﬀ</td><td>[0–2]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 10-32 Devicenet Revision</td><td>–</td><td>–</td><td>–</td><td>6</td></tr>
<tr><td>Parameter 10-33 Store Always</td><td>[0] Oﬀ</td><td>[0–1]</td><td>–</td><td>5</td></tr>
<tr><td>Parameter 16-90 Alarm Word</td><td>0</td><td>0–FFFF</td><td>0</td><td>7</td></tr>
<tr><td>Parameter 16-92 Warning Word</td><td>0</td><td>0–FFFF</td><td>0</td><td>7</td></tr>
</table>
</div>

**Table 6.2 Parameter List**

<span id="page-39"></span>

## 6.3 Data Types Supported

### 6.3.1 Object and Data Types Supported

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Data type</strong></th><th><strong>Description</strong></th></tr>
<tr><td>3</td><td>Integer 16</td></tr>
<tr><td>4</td><td>Integer 32</td></tr>
<tr><td>5</td><td>Unsigned 8</td></tr>
<tr><td>6</td><td>Unsigned 16</td></tr>
<tr><td>7</td><td>Unsigned 32</td></tr>
<tr><td>9</td><td>Visible string</td></tr>
<tr><td>10</td><td>Byte string</td></tr>
<tr><td>33</td><td>Standardized value (16 bit)</td></tr>
<tr><td>35</td><td>Bit sequence</td></tr>
<tr><td>41</td><td>Byte</td></tr>
<tr><td>42</td><td>Word</td></tr>
</table>
</div>

**Table 6.3 Data Types Supported**

### 6.3.2 Conversion Index

Conversion index refers to a conversion figure used when writing or reading to parameters.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Conversion</strong><br><strong>index</strong></th><th><strong>Conversion</strong><br><strong>factor</strong></th></tr>
<tr><td>100</td><td>1</td></tr>
<tr><td>67</td><td>1/60</td></tr>
<tr><td>6</td><td>1000000</td></tr>
<tr><td>5</td><td>100000</td></tr>
<tr><td>4</td><td>10000</td></tr>
<tr><td>3</td><td>1000</td></tr>
<tr><td>2</td><td>100</td></tr>
<tr><td>1</td><td>10</td></tr>
<tr><td>0</td><td>1</td></tr>
<tr><td>-1</td><td>0.1</td></tr>
<tr><td>-2</td><td>0.01</td></tr>
<tr><td>-3</td><td>0.001</td></tr>
<tr><td>-4</td><td>0.0001</td></tr>
<tr><td>-5</td><td>0.00001</td></tr>
<tr><td>-6</td><td>0.000001</td></tr>
</table>
</div>

**Table 6.4 Conversion Index**

<span id="page-40"></span>
