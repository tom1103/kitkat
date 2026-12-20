# 6 Parameters

## 6.1 8- PROFIBUS Parameters

This chapter describes the general parameters relating to PROFIBUS and the communication settings of the frequency converter.

Not all product series support all parameters, just as the parameter settings may vary between the product series. For details of the parameters in parameter groups 8-** Comm. and Options, 9-** PROFIBUS, and 16-** Data Readouts, refer to the programming guide of the specific product series.

![](_img/p0038-07.png){width=321px}

![](_img/p0038-08.png){width=321px}

<span id="page-39"></span>

![](_img/p0039-03.png){width=658px}

<span id="page-40"></span>

|**8-5**|**2  DC Bra**|**ke Select**|**8-55  Set-up S**|**elect**||
|---|---|---|---|---|---|
|**Op**|**tion:**|**Function:**|**Option:**|**Function**|**:**|
|||Select control of the DC brake via the terminals||Select con|trol of the frequency converter set-up|
|||(digital input) and/or via the fieldbus.<br>**NOTICE**||selection v<br>via the fiel|ia the terminals (digital input) and/or<br>idbus.|
|||**Whenparameter 1-10 Motor Construction is**<br>**set to[1] PM non-salient SPM, only selection**|[0]<br>Digital<br>input|Activates t|he set-up selection via a digital input.|
|||<br>**[0] Digital input is available.**|[1]<br>Bus|Activates t<br>communic   i|he set-up selection via the serial<br>ation port or fieldbus option.|
|[0]|Digital<br>input|Activates a start command via a digital input.|[2]<br>Logic<br>AND|Activates t     i<br>serial com|he set-up selection via the fieldbus/<br>munication port and via 1 of the|
|[1]|Bus|Activates a start command via the serial communi-||digital inp|uts.|
|||cation port or fieldbus option.|[3]* Logic OR|Activates t     i|he set-up selection via the fieldbus/|
|[2]|Logic|Activates a start command via the fieldbus/serial||serial com|munication port or via 1 of the digital|
||AND|communication port, and also via 1 of the digital||inputs.||
|||inputs.||||
|[3]|Logic OR|Activates a start command via the fieldbus/serial|**8-56  Preset R**|**eference S**|**elect**|
|||i<br>communication port, or via 1 of the digital inputs.|**Option:**|**Function**|**:**|
|||||Select con|trol of the preset reference selection|
|**8-5**|**3  Start S**|**elect**||via the ter|minals (digital input) and/or via the|
|**Op**|**tion:**|**Function:**||fieldbus.||
|||Select control of the frequency converter start<br>function via the terminals (digital input) and/or<br>i|[0]<br>Digital<br>input|Activates<br>input.|preset reference selection via a digital|
|||via the fieldbus.|[1]<br>Bus|Activates|preset reference selection via the|
|[0]|Digital|Activates a start command via a digital input.||serial com   i|munication port or fieldbus option.|
||input||[2]<br>Logic AND|Activates|preset reference selection via the|
|[1]|Bus|Activates a start command via the serial<br>communication port or fieldbus option.||fieldbus/s<br>the digital|ierial communication port and via 1 of<br>inputs.|
|[2]|Logic<br>AND|Activates a start command via the fieldbus/<br>serial communication port and also via 1 of the|[3]* Logic OR|Activates<br>fieldbus/s|the preset reference selection via the<br>ierial communication port or via 1 of|
|||digital inputs.||i<br>the digital|i<br>inputs.|
|[3]*|Logic OR|Activates a start command via the fieldbus/||||
|||i<br>serial communication port or via 1 of the digital|**8-90  Bus Jog**|**1 Speed**||
|||inputs.|**Range:**||**Function:**|
||||100 RPM*[ 0 -|par. 4-13|Enter the jog speed. Activate this|
|**8-5**|**4  Revers**|**ing Select**|<br>RPM]||<br>fixed jog speed via the serial port|
|**Op**|**tion:**|**Function:**|||or fieldbus option.|
|[0]|Digital|Select control of the frequency converter reverse||||
|||<br>|**8-91  Bus Jo**|**2 Seed**||
||input|function via the terminals (digital input) and/or|**g**|**p**||
|||via the fieldbus.|**Range:**||**Function:**|
|[1]|Bus|Activates the reverse command via the serial|200 RPM*[ 0 -|par. 4-13|Enter the jog speed. Activate this|
|||<br>communication port or fieldbus option.|RPM]||fixed jog speed via the serial port<br>i|
|[2]|Logic AND|Activates the reverse command via the fieldbus/|||or fieldbus option.|
|||serial communication port and also via 1 of the<br>digital inputs.||||
|[3]|Logic OR|Activates the reverse command via the fieldbus/<br>serial communication port or via 1 of the digital<br>inputs.||||

<span id="page-41"></span>

![](_img/p0041-03.png){width=658px}

<span id="page-42"></span>

![](_img/p0042-03.png){width=658px}

<span id="page-43"></span>

|**9-23**<br>**Param**|**Parameters for Signals**<br>**eters**|**Programming Gu**|**9-23**<br>**ide**|**Parameters for Signals**||
|---|---|---|---|---|---|
|Array|[1000]||Array|[1000]||
|Read|only||Read|only||
|**Optio**|**n:**|**Function:**|**Optio**|**n:**|**Function:**|
|||parameter 9-16 PCD|[1613]|Frequency||
|||Read Configuration.|[1614]|Motor current||
|[0]*|None||[1615]|Frequency [%]||
|[15]|Readout: actual setup||[1616] <br>|Torque [Nm]<br>||
|[302]|Minimum Reference||[1617]|Speed [RPM]||
|[303]|Maximum Reference||[1618]|Motor Thermal||
|[312]|Catch up/slow Down Value||[1619] <br>|KTY sensor temperature<br>||
|[341]|Ramp 1 Ramp Up Time||[1620]|Motor Angle||
|[342]|Ramp 1 Ramp Down Time||[1621]|Torque [%] High Res.||
|[351]|Ramp 2 Ramp Up Time||[1622]|Torque [%]||
|[352]|Ramp 2 Ramp Down Time||[1623]|Motor Shaft Power [kW]||
|[380]|Jog Ramp Time||[1624]|Calibrated Stator Resistance||
|[381]|Quick Stop Ramp Time||[1625]|Torque [Nm] High||
|[411]|Motor Speed Low Limit [RPM]||[1630] <br>|DC Link Voltage<br>||
|[412]|Motor Speed Low Limit [Hz]||[1632]|Brake Energy /s||
|[413]|Motor Speed High Limit [RPM]||[1633]|Brake Energy Average||
|[414]|Motor Speed High Limit [Hz]||[1634]|Heatsink Temp.||
|[416]|Torque Limit Motor Mode||[1635] <br>|Inverter Thermal<br>||
|[417]|Torque Limit Generator Mode||[1638]|SL Controller State||
|[553]|Term. 29 High Ref./Feedb. Value||[1639]|Control Card Temp.||
|[558]|Term. 33 High Ref./Feedb. Value||[1645]|Motor Phase U Current||
|[590]|Digital & Relay Bus Control||[1646]|Motor Phase V Current||
|[593]|Pulse Out #27 Bus Control||[1647]|Motor Phase W Current||
|[595]|Pulse Out #29 Bus Control||[1648]|Speed Ref. After Ramp [RPM]||
|[597]|Pulse Out #X30/6 Bus Control||[1650]|External Reference||
|[615]|Terminal 53 High Ref./Feedb. Value||[1651]|Pulse Reference||
|[625]|Terminal 54 High Ref./Feedb. Value||[1652]|Feedback[Unit]||
|[653]|Term 42 Output Bus Ctrl||[1653]|Digi Pot Reference||
|[663]|Terminal X30/8 Bus Control||[1657]|Feedback [RPM]||
|[673]|Terminal X45/1 Bus Control||[1660]|Digital Input||
|[683]|Terminal X45/3 Bus Control||[1661]|Terminal 53 Switch Setting||
|[748]|PCD Feed Forward||[1662]|Analog Input 53||
|[890]|Bus Jog 1 Speed||[1663]|Terminal 54 Switch Setting||
|[891]|Bus Jog 2 Speed||[1664]|Analog Input 54||
|[1472]|Legacy Alarm Word||[1665]|Analog Output 42 [mA]||
|[1473]|Legacy Warning Word||[1666]|Digital Output [bin]||
|[1474]|Leg. Ext. Status Word||[1667]|Freq. Input #29 [Hz]||
|[1500]|Operating hours||[1668]|Freq. Input #33 [Hz]||
|[1501]|Running Hours||[1669]|Pulse Output #27 [Hz]||
|[1502]|kWh Counter||[1670]|Pulse Output #29 [Hz]||
|[1600]|Control Word||[1671]|Relay Output [bin]||
|[1601]|Reference [Unit]||[1672]|Counter A||
|[1602]|Reference %||[1673]|Counter B||
|[1603]|Status Word||[1674]|Prec. Stop Counter||
|[1605]|Main Actual Value [%]||[1675]|Analog In X30/11||
|[1606]|Absolute Position||[1676]|Analog In X30/12||
|[1609]|Custom Readout||[1677]|Analog Out X30/8 [mA]||
|[1610]|Power [kW]||[1678]|Analog Out X45/1 [mA]||
|[1611]|Power [hp]||[1679]|Analog Out X45/3 [mA]||
|[1612]|<br> Motor Voltage||[1680]|Fieldbus CTW 1||

<span id="page-44"></span>

#### VLT<sup>®</sup> PROFIBUS DP MCA 101

|**9-23**|**Parameters for Signals**||**9-23**|**Parame**|**ters for Signals**||
|---|---|---|---|---|---|---|
|Array<br>Read|[1000]<br>only||Array<br>Read|[1000]<br>only|||
|**Optio**|**n:**|**Function:**|**Opti**|**on:**||**Function:**|
|[1682]|Fieldbus REF 1||[3457]|Synchro|nizing Error||
|[1684]|Comm. Option STW||[3458]|Actual|Velocity||
|[1685]|FC Port CTW 1||[3459]|Actual|Master Velocity||
|[1686]|FC Port REF 1||[3460]|Synchro|nizing Status||
|[1687]|Bus Readout Alarm/Warning||[3461]|Axis Sta|tus||
|[1689]|Configurable Alarm/Warning Wor|i  d|[3462]|Program|Status||
|[1690]|Alarm Word||[3464]|MCO 30|2 Status||
|[1691]|Alarm Word 2||[3465]|MCO 30|2 Control||
|[1692]|Warning Word||[3470]|MCO Al|arm Word 1||
|[1693]|Warning Word 2||[3471]|MCO Al|arm Word 2||
|[1694]|Ext. Status Word||[3644]|Termina|l X49/7 Bus Control||
|[1836]|Analog Input X48/2 [mA]||[3654]|Termina|l X49/9 Bus Control||
|[1837]|Temp. Input X48/4||[3664]|Termina|l X49/11 Bus Control||
|[1838]|Temp. Input X48/7||[4280]|Safe Op|tion Status||
|[1839]|Temp. Input X48/10||[4282]|Safe Co|ntrol Word||
|[1843]|Analog Out X49/7||[4283]|Safe Sta|tus Word||
|[1844]|Analog Out X49/9||[4285]|Active|Safe Func.||
|[1845]|Analog Out X49/11||[4287]|Time U|ntil Manual Test||
|[1860]|Digital Input 2||||||
|[3310]|Sync Factor Master||**9-27**<br>|**Param**<br>|**ter Edit**<br>||
|[3311]|Sync Factor Slave||**Opti**|**on:**|**Function:**||
|[3401]|PCD 1 Write to MCO||||Edit parameters via:||
|[3402]|PCD 2 Write to MCO||||**•**<br>PROFIBUS.||
|[3403]|PCD 3 Write to MCO||||**•**<br>The standard RS4|85 interface.|
|[3404] <br>|PCD 4 Write to MCO<br>||||**•**<br>The LCP.||
|[3405] <br>[3406]|PCD 5 Write to MCO<br> PCD 6 Write to MCO||[0]|Disabled|Disables editing via PROFI|BUS.|
|[3407]|PCD 7 Write to MCO||[1]*|Enabled|Enables editing via PROFIB|US.|
|[3408]|PCD 8 Write to MCO||||||
|[3409]|PCD 9 Write to MCO||**9-28**|**Proces**|**s Control**||
|[3410]|PCD 10 Write to MCO||**Opti**|**on:**|**Function:**||
|[3421]|PCD 1 Read from MCO||||Process control (setting of|control word, speed|
|[3422]|PCD 2 Read from MCO||||reference, and process dat|a) is possible via either|
|[3423]|PCD 3 Read from MCO||||PROFIBUS or standard field|ibus, but not both|
|[3424]|PCD 4 Read from MCO||||simultaneously. Local cont|rol is always possible via|
|[3425]|PCD 5 Read from MCO||||the LCP. Control via proces|s control is possible via|
|[3426]|PCD 6 Read from MCO||||either terminals or fieldbu|is depending on the|
|[3427]|PCD 7 Read from MCO||||settings inparameter 8-50|Coasting Selectto|
|[3428]|PCD 8 Read from MCO||||parameter 8-56 Preset Refer|ence Select.|
|[3429]|PCD 9 Read from MCO||[0]<br>|Disable|Disables process control vi|a PROFIBUS master|
|[3430]|PCD 10 Read from MCO||||class 1 and enables proces|s control via standard|
|<br>[3440]|<br> Digital Inputs||||<br>fieldbus or PROFIBUS mast|<br>i   er class 2.|
|[3441]|Digital Outputs||[1]<br>|Enable|Enables process control via|PROFIBUS master class|
|[3450]|Actual Position||*<br>|cyclic|<br>1 and disables process con|<br>trol via standard|
|[3451]|Commanded Position|||master|fieldbus or PROFIBUS mast|i   er class 2.|
|[3452]|Actual Master Position||||||
|[3453]|Slave Index Position||||||
|[3454]|Master Index Position||||||
|[3455]|Curve Position||||||
|[3456]|Track Error||||||

<span id="page-45"></span>

![](_img/p0045-03.png){width=658px}

**Table 6.1 PROFIBUS Warning Word**

<span id="page-46"></span>

![](_img/p0046-03.png){width=658px}

<span id="page-47"></span>

![](_img/p0047-02.png){width=321px}

![](_img/p0047-03.png){width=58px}

<span id="page-48"></span>

## 6.3 PROFIBUS-specific Parameter List

|**Parameter**|**Default value**|**Range**|**Conversion index**|**Data type**|
|---|---|---|---|---|
|Parameter 8-01 Control Site|[0] Dig. & ctrl. word|[0–2]|–|Uint8|
|Parameter 8-02 Control Word Source|[0] FC RS485|[0–4]|–|Uint8|
|Parameter 8-03 Control Word Timeout Time|1|0.1–18000|-1|Uint32|
|Parameter 8-04 Control Word Timeout Function|[0] Off|[0–10]|–|Uint8|
|Parameter 8-05 End-of-Timeout Function|[0] Hold set-up|[0–1]|–|Uint8|
|Parameter 8-06 Reset Control Word Timeout|[0] Do not reset|[0–1]|–|Uint8|
|Parameter 8-07 Diagnosis Trigger|[0] Disable|[0–3]|–|Uint8|
|Parameter 8-10 Control Word Profile|[0] FC profile|[0–x]|–|Uint8|
|Parameter 8-50 Coasting Select|*[3] Logic OR|[0–3]|–|Uint8|
|Parameter 8-51 Quick Stop Select|*[3] Logic OR|[0–3]|–|Uint8|
|Parameter 8-52 DC Brake Select|*[3] Logic OR|[0–3]|–|Uint8|
|Parameter 8-53 Start Select|*[3] Logic OR|[0–3]|–|Uint8|
|Parameter 8-54 Reversing Select|*[3] Logic OR|[0–3]|–|Uint8|
|Parameter 8-55 Set-up Select|*[3] Logic OR|[0–3]|–|Uint8|
|Parameter 8-56 Preset Reference Select|*[3] Logic OR|[0–3]<br>|–|Uint8|
|||0–<br>parameter 4-13<br>Motor Speed|||
|Parameter 8-90 Bus Jog 1 Speed|100 RPM|High Limit [RPM]|67|Uint16|
|||0–<br>parameter 4-13<br>Motor Speed|||
|Parameter 8-91 Bus Jog 2 Speed|200 RPM|High Limit [RPM]|67|Uint16|
|Parameter 9-15 PCD Write Configuration|–|–|–|Uint16|
|Parameter 9-16 PCD Read Configuration|–|–|–|Uint16|
|Parameter 9-18 Node Address|126|1–126|0|Uint8|
|Parameter 9-22 Telegram Selection|–|[0–108]|–|Uint8|
|Parameter 9-23 Parameters for Signals|–|0–573|–|Uint16|
|Parameter 9-27 Parameter Edit|[1] Enabled|[0–1]|–|Uint16|
|Parameter 9-28 Process Control|[1] Enable cyclic master|[0–1]|–|Uint16|
|Parameter 9-44 Fault Message Counter|0|[0–8]|0|Uint16|
|Parameter 9-45 Fault Code|0|–|–|Uint16|
|Parameter 9-47 Fault Number|0|–|–|Uint16|
|Parameter 9-52 Fault Situation Counter|0|0–1000|0|Uint16|
|Parameter 9-53 Profibus Warning Word|0|16 bits|0|V2|
|Parameter 9-63 Actual Baud Rate|[255] No baud rate found|9.6–12000 kbits|0|Uint8|
|Parameter 9-64 Device Identification|0|[0–10]|0|Uint16|
|Parameter 9-65 Profile Number|0|8 bits|0|Uint8|
|Parameter 9-70 Edit Set-up|[9] Active set-up|[0–9]|–|Uint8|
|Parameter 9-71 Profibus Save Data Values|[0] Off|[0–2]|–|Uint8|
|Parameter 9-72 ProfibusDriveReset|[0] No action|[0-2]|–|Uint8|
|Parameter 9-80 Defined Parameters (1)|–|0–115|0|Uint16|
|Parameter 9-81 Defined Parameters (2)|–|0–115|0|Uint16|
|i<br>Parameter 9-82 Defined Parameters (3)|–|0–115|0|Uint16|
|i<br>Parameter 9-83 Defined Parameters (4)|–|0–115|0|Uint16|
|i<br>Parameter 9-90 Changed Parameters (1)|–|0–115|0|Uint16|
|Parameter 9-91 Changed Parameters (2)|–|0–115|0|Uint16|
|Parameter 9-92 Changed Parameters (3)|–|0–115|0|Uint16|
|Parameter 9-93 Changed Parameters (4)|–|0–115|0|Uint16|
|Parameter 9-94 Changed Parameters (5)|–|0–115|0|Uint16|
|Parameter 16-84 Comm. Option STW|0|0–FFFF|0|V2|

<span id="page-49"></span>

|**Parameter**|**Default value**|**Range**|**Conversion index**|**Data type**|
|---|---|---|---|---|
|Parameter 16-90 Alarm Word|0|0–FFFF|0|Uint32|
|Parameter 16-92 Warning Word|0|0–FFFF|0|Uint32|

**Table 6.2 PROFIBUS-specific Parameter List**

* Indicates a default setting.

Refer to the relevant operating instructions for a comprehensive parameter list.

<span id="page-50"></span>
