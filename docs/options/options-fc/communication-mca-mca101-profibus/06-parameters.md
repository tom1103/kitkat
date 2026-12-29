# 6 Parameters

## 6.1 8- PROFIBUS Parameters

This chapter describes the general parameters relating to PROFIBUS and the communication settings of the frequency converter.

Not all product series support all parameters, just as the parameter settings may vary between the product series. For details of the parameters in parameter groups 8-** Comm. and Options, 9-** PROFIBUS, and 16-** Data Readouts, refer to the programming guide of the specific product series.

![](_img/p0038-07.png){width=321px}

![](_img/p0038-08.png){width=321px}

<span id="page-39"></span>

![](_img/p0039-03.png){width=658px}

<span id="page-40"></span>

|**8-5**|**2  DC Brake Select**||**8-55  Set-up Select**|||
|---|---|---|---|---|---|
|**Option:**||**Function:**|**Option:**|**Function**|**:**|
|||Select control of the DC brake via the terminals||Select control of the frequency converter set-up||
|||(digital input) and/or via the fieldbus.<br>**NOTICE**||selection v<br>via the fiel|ia the terminals (digital input) and/or<br>idbus.|
|||**Whenparameter 1-10 Motor Construction is**<br>**set to[1] PM non-salient SPM, only selection**|[0]<br>Digital<br>input|Activates the set-up selection via a digital input.||
|||<br>**[0] Digital input is available.**|[1]<br>Bus|Activates t<br>communic   i|he set-up selection via the serial<br>ation port or fieldbus option.|
|[0]|Digital<br>input|Activates a start command via a digital input.|[2]<br>Logic<br>AND|Activates t     i<br>serial com|he set-up selection via the fieldbus/<br>munication port and via 1 of the|
|[1]|Bus|Activates a start command via the serial communi-||digital inputs.||
|||cation port or fieldbus option.|[3]* Logic OR|Activates t     i|he set-up selection via the fieldbus/|
|[2]|Logic|Activates a start command via the fieldbus/serial||serial communication port or via 1 of the digital||
||AND|communication port, and also via 1 of the digital||inputs.||
|||inputs.||||
|[3]|Logic OR|Activates a start command via the fieldbus/serial|**8-56  Preset Reference Select**|||
|||i<br>communication port, or via 1 of the digital inputs.|**Option:**|**Function**|**:**|
|||||Select control of the preset reference selection||
|**8-5**|**3  Start Select**|||via the terminals (digital input) and/or via the||
|**Option:**||**Function:**||fieldbus.||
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
|**8-5**|**4  Reversing Select**||<br>RPM]||<br>fixed jog speed via the serial port|
|**Option:**||**Function:**|||or fieldbus option.|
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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>9-23 Parameters for Signals</strong><br>Array [1000]<br>Read only<br><strong>Option:</strong></th><th><strong>Function:</strong></th></tr>
<tr><td></td><td></td><td>parameter 9-16 PCD Read Conﬁguration.</td></tr>
<tr><td>[0] *</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[302]</td><td>Minimum Reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum Reference</td><td></td></tr>
<tr><td>[312]</td><td>Catch up/slow Down Value</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 Ramp Up Time</td><td></td></tr>
<tr><td>[342]</td><td>Ramp 1 Ramp Down Time</td><td></td></tr>
<tr><td>[351]</td><td>Ramp 2 Ramp Up Time</td><td></td></tr>
<tr><td>[352]</td><td>Ramp 2 Ramp Down Time</td><td></td></tr>
<tr><td>[380]</td><td>Jog Ramp Time</td><td></td></tr>
<tr><td>[381]</td><td>Quick Stop Ramp Time</td><td></td></tr>
<tr><td>[411]</td><td>Motor Speed Low Limit [RPM]</td><td></td></tr>
<tr><td>[412]</td><td>Motor Speed Low Limit [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Motor Speed High Limit [RPM]</td><td></td></tr>
<tr><td>[414]</td><td>Motor Speed High Limit [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Torque Limit Motor Mode</td><td></td></tr>
<tr><td>[417]</td><td>Torque Limit Generator Mode</td><td></td></tr>
<tr><td>[553]</td><td>Term. 29 High Ref./Feedb. Value</td><td></td></tr>
<tr><td>[558]</td><td>Term. 33 High Ref./Feedb. Value</td><td></td></tr>
<tr><td>[590]</td><td>Digital &amp; Relay Bus Control</td><td></td></tr>
<tr><td>[593]</td><td>Pulse Out #27 Bus Control</td><td></td></tr>
<tr><td>[595]</td><td>Pulse Out #29 Bus Control</td><td></td></tr>
<tr><td>[597]</td><td>Pulse Out #X30/6 Bus Control</td><td></td></tr>
<tr><td>[615]</td><td>Terminal 53 High Ref./Feedb. Value</td><td></td></tr>
<tr><td>[625]</td><td>Terminal 54 High Ref./Feedb. Value</td><td></td></tr>
<tr><td>[653]</td><td>Term 42 Output Bus Ctrl</td><td></td></tr>
<tr><td>[663]</td><td>Terminal X30/8 Bus Control</td><td></td></tr>
<tr><td>[673]</td><td>Terminal X45/1 Bus Control</td><td></td></tr>
<tr><td>[683]</td><td>Terminal X45/3 Bus Control</td><td></td></tr>
<tr><td>[748]</td><td>PCD Feed Forward</td><td></td></tr>
<tr><td>[890]</td><td>Bus Jog 1 Speed</td><td></td></tr>
<tr><td>[891]</td><td>Bus Jog 2 Speed</td><td></td></tr>
<tr><td>[1472]</td><td>Legacy Alarm Word</td><td></td></tr>
<tr><td>[1473]</td><td>Legacy Warning Word</td><td></td></tr>
<tr><td>[1474]</td><td>Leg. Ext. Status Word</td><td></td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td></td></tr>
<tr><td>[1501]</td><td>Running Hours</td><td></td></tr>
<tr><td>[1502]</td><td>kWh Counter</td><td></td></tr>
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
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>9-23 Parameters for Signals</strong></th></tr>
<tr><td colspan="2">Array [1000]<br>Read only<br><strong>Option:</strong></td><td><strong>Function:</strong></td></tr>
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
<tr><td>[1670]</td><td>Pulse Output #29 [Hz]</td><td></td></tr>
<tr><td>[1671]</td><td>Relay Output [bin]</td><td></td></tr>
<tr><td>[1672]</td><td>Counter A</td><td></td></tr>
<tr><td>[1673]</td><td>Counter B</td><td></td></tr>
<tr><td>[1674]</td><td>Prec. Stop Counter</td><td></td></tr>
<tr><td>[1675]</td><td>Analog In X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Analog In X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Analog Out X30/8 [mA]</td><td></td></tr>
<tr><td>[1678]</td><td>Analog Out X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Analog Out X45/3 [mA]</td><td></td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td></td></tr>
</table>
</div>

<span id="page-44"></span>

#### VLT<sup>®</sup> PROFIBUS DP MCA 101

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="2"><strong>9-23 Parameters for Signals</strong><br>Array [1000]<br>Read only<br><strong>Option:</strong></th><th><strong>Function:</strong></th></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1684]</td><td>Comm. Option STW</td><td></td></tr>
<tr><td>[1685]</td><td>FC Port CTW 1</td><td></td></tr>
<tr><td>[1686]</td><td>FC Port REF 1</td><td></td></tr>
<tr><td>[1687]</td><td>Bus Readout Alarm/Warning</td><td></td></tr>
<tr><td>[1689]</td><td>Conﬁgurable Alarm/Warning Word</td><td></td></tr>
<tr><td>[1690]</td><td>Alarm Word</td><td></td></tr>
<tr><td>[1691]</td><td>Alarm Word 2</td><td></td></tr>
<tr><td>[1692]</td><td>Warning Word</td><td></td></tr>
<tr><td>[1693]</td><td>Warning Word 2</td><td></td></tr>
<tr><td>[1694]</td><td>Ext. Status Word</td><td></td></tr>
<tr><td>[1836]</td><td>Analog Input X48/2 [mA]</td><td></td></tr>
<tr><td>[1837]</td><td>Temp. Input X48/4</td><td></td></tr>
<tr><td>[1838]</td><td>Temp. Input X48/7</td><td></td></tr>
<tr><td>[1839]</td><td>Temp. Input X48/10</td><td></td></tr>
<tr><td>[1843]</td><td>Analog Out X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Analog Out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog Out X49/11</td><td></td></tr>
<tr><td>[1860]</td><td>Digital Input 2</td><td></td></tr>
<tr><td>[3310]</td><td>Sync Factor Master</td><td></td></tr>
<tr><td>[3311]</td><td>Sync Factor Slave</td><td></td></tr>
<tr><td>[3401]</td><td>PCD 1 Write to MCO</td><td></td></tr>
<tr><td>[3402]</td><td>PCD 2 Write to MCO</td><td></td></tr>
<tr><td>[3403]</td><td>PCD 3 Write to MCO</td><td></td></tr>
<tr><td>[3404]</td><td>PCD 4 Write to MCO</td><td></td></tr>
<tr><td>[3405]</td><td>PCD 5 Write to MCO</td><td></td></tr>
<tr><td>[3406]</td><td>PCD 6 Write to MCO</td><td></td></tr>
<tr><td>[3407]</td><td>PCD 7 Write to MCO</td><td></td></tr>
<tr><td>[3408]</td><td>PCD 8 Write to MCO</td><td></td></tr>
<tr><td>[3409]</td><td>PCD 9 Write to MCO</td><td></td></tr>
<tr><td>[3410]</td><td>PCD 10 Write to MCO</td><td></td></tr>
<tr><td>[3421]</td><td>PCD 1 Read from MCO</td><td></td></tr>
<tr><td>[3422]</td><td>PCD 2 Read from MCO</td><td></td></tr>
<tr><td>[3423]</td><td>PCD 3 Read from MCO</td><td></td></tr>
<tr><td>[3424]</td><td>PCD 4 Read from MCO</td><td></td></tr>
<tr><td>[3425]</td><td>PCD 5 Read from MCO</td><td></td></tr>
<tr><td>[3426]</td><td>PCD 6 Read from MCO</td><td></td></tr>
<tr><td>[3427]</td><td>PCD 7 Read from MCO</td><td></td></tr>
<tr><td>[3428]</td><td>PCD 8 Read from MCO</td><td></td></tr>
<tr><td>[3429]</td><td>PCD 9 Read from MCO</td><td></td></tr>
<tr><td>[3430]</td><td>PCD 10 Read from MCO</td><td></td></tr>
<tr><td>[3440]</td><td>Digital Inputs</td><td></td></tr>
<tr><td>[3441]</td><td>Digital Outputs</td><td></td></tr>
<tr><td>[3450]</td><td>Actual Position</td><td></td></tr>
<tr><td>[3451]</td><td>Commanded Position</td><td></td></tr>
<tr><td>[3452]</td><td>Actual Master Position</td><td></td></tr>
<tr><td>[3453]</td><td>Slave Index Position</td><td></td></tr>
<tr><td>[3454]</td><td>Master Index Position</td><td></td></tr>
<tr><td>[3455]</td><td>Curve Position</td><td></td></tr>
<tr><td>[3456]</td><td>Track Error</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>9-23 Parameters for Signals</strong></th></tr>
<tr><td colspan="2">Array [1000]<br>Read only<br><strong>Option:</strong></td><td><strong>Function:</strong></td></tr>
<tr><td>[3457]</td><td>Synchronizing Error</td><td></td></tr>
<tr><td>[3458]</td><td>Actual Velocity</td><td></td></tr>
<tr><td>[3459]</td><td>Actual Master Velocity</td><td></td></tr>
<tr><td>[3460]</td><td>Synchronizing Status</td><td></td></tr>
<tr><td>[3461]</td><td>Axis Status</td><td></td></tr>
<tr><td>[3462]</td><td>Program Status</td><td></td></tr>
<tr><td>[3464]</td><td>MCO 302 Status</td><td></td></tr>
<tr><td>[3465]</td><td>MCO 302 Control</td><td></td></tr>
<tr><td>[3470]</td><td>MCO Alarm Word 1</td><td></td></tr>
<tr><td>[3471]</td><td>MCO Alarm Word 2</td><td></td></tr>
<tr><td>[3644]</td><td>Terminal X49/7 Bus Control</td><td></td></tr>
<tr><td>[3654]</td><td>Terminal X49/9 Bus Control</td><td></td></tr>
<tr><td>[3664]</td><td>Terminal X49/11 Bus Control</td><td></td></tr>
<tr><td>[4280]</td><td>Safe Option Status</td><td></td></tr>
<tr><td>[4282]</td><td>Safe Control Word</td><td></td></tr>
<tr><td>[4283]</td><td>Safe Status Word</td><td></td></tr>
<tr><td>[4285]</td><td>Active Safe Func.</td><td></td></tr>
<tr><td>[4287]</td><td>Time Until Manual Test</td><td></td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>9-27 Parameter Edit</strong></th></tr>
<tr><td colspan="2"><strong>Option:</strong></td><td><strong>Function:</strong></td></tr>
<tr><td></td><td></td><td>Edit parameters via:<br><strong>•</strong> PROFIBUS.<br><strong>•</strong> The standard RS485 interface.<br><strong>•</strong> The LCP.</td></tr>
<tr><td>[0]</td><td>Disabled</td><td>Disables editing via PROFIBUS.</td></tr>
<tr><td>[1] *</td><td>Enabled</td><td>Enables editing via PROFIBUS.</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th colspan="3"><strong>9-28 Process Control</strong></th></tr>
<tr><td colspan="2"><strong>Option:</strong></td><td><strong>Function:</strong></td></tr>
<tr><td></td><td></td><td>Process control (setting of control word, speed reference, and process data) is possible via either PROFIBUS or standard ﬁeldbus, but not both simultaneously. Local control is always possible via the LCP. Control via process control is possible via either terminals or ﬁeldbus depending on the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.</td></tr>
<tr><td>[0]</td><td>Disable</td><td>Disables process control via PROFIBUS master class 1 and enables process control via standard ﬁeldbus or PROFIBUS master class 2.</td></tr>
<tr><td>[1] *</td><td>Enable cyclic master</td><td>Enables process control via PROFIBUS master class 1 and disables process control via standard ﬁeldbus or PROFIBUS master class 2.</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter</strong></th><th><strong>Default value</strong></th><th><strong>Range</strong></th><th><strong>Conversion index</strong></th><th><strong>Data type</strong></th></tr>
<tr><td>Parameter 16-90 Alarm Word</td><td>0</td><td>0–FFFF</td><td>0</td><td>Uint32</td></tr>
<tr><td>Parameter 16-92 Warning Word</td><td>0</td><td>0–FFFF</td><td>0</td><td>Uint32</td></tr>
</table>
</div>

**Table 6.2 PROFIBUS-specific Parameter List**

* Indicates a default setting.

Refer to the relevant operating instructions for a comprehensive parameter list.

<span id="page-50"></span>
