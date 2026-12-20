# 6.11 Parameter Group 9- PROFIBUS

### 9-00 Setpoint

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter receives cyclic references from a master class 2. If the control priority is set to master class 2, the reference for the drive is taken from this parameter, whereas the cyclic reference is ignored.

### 9-07 Actual Value

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter delivers the MAV for a master class 2. The parameter is valid if the control priority is set to master class 2.

### 9-15 PCD Write Configuration

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the parameters to be assigned to PCD 3–10 of the telegrams. The number of available PCDs depends on the telegram type. Values in PCD 3–10 are written to the selected parameters as data. For standard PROFIBUS telegrams, see parameter 9-22 Telegram Selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[109]|Mode of operation||
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[312]|Catch up/slow down value||
|[319]|Jog speed [RPM]||
|[321]|Touch target||

![](../_img/p0347-16.png){width=720px}

<span id="page-348"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[322]|Master scale numerator|
|[323]|Master scale denominator|
|[326]|Master Offset|
|[328]|Master offset speed ref|
|[330]|Min. speed ramp time|
|[341]|Ramp 1 ramp up time|
|[342]|Ramp 1 ramp down time|
|[351]|Ramp 2 ramp up time|
|[352]|Ramp 2 ramp down time|
|[361]|Ramp 3 ramp up time|
|[362]|Ramp 3 ramp down time|
|[380]|Jog/homing ramp time jog ramp time|
|[381]|Quick stop ramp time|
|[411]|Motor speed low limit [RPM]|
|[412]|Motor speed low limit [Hz]|
|[413]|Motor speed high limit [RPM]|
|[414]|Motor speed high limit [Hz]|
|[416]|Torque limit motor mode|
|[417]|Torque limit generator mode|
|[482]|Power limit motor mode|
|[483]|Power limit generator mode|
|[491]|Positive speed limit [RPM]|
|[492]|Positive speed limit [Hz]|
|[493]|Negative speed limit [RPM]|
|[494]|Negative speed limit [Hz]|
|[495]|Positive torque limit|
|[496]|Negative torque limit|
|[553]|Term. 29 high ref./feedb. value|
|[558]|Term. 33 high ref./feedb. value|
|[590]|Digital & relay bus control|
|[593]|Pulse out #27 bus control|
|[595]|Pulse out #29 bus control|
|[597]|Pulse out #30/6 bus control|
|[615]|Terminal 53 high ref./feedb. value|
|[625]|Terminal 54 high ref./feedb. value|
|[653]|Term 42 output bus ctrl|
|[663]|Terminal X30/8 bus control|

<span id="page-349"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[673]|Terminal X45/1 bus control||
|[683]|Terminal X45/3 bus control||
|[702]|Speed PID proportional gain||
|[703]|Speed PID integral time||
|[708]|Speed PID feed forward factor||
|[748]|PCD feed forward||
|[890]|Bus jog 1 speed||
|[891]|Bus jog 2 speed||
|[1444]|d-axis reference gain||
|[1680]|Fieldbus CTW 1||
|[1681]|Fieldbus sync. REF||
|[1682]|Fieldbus REF 1||
|[1683]|Fieldbus pos. REF||
|[1685]|FC port CTW 1||
|[1686]|FC port REF 1||
|[1688]|Fieldbus torque FF.||
|[1728]|SSI status bits||
|[1740]|Fieldbus sync. delta||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X and newer.|
|[1741]|Fieldbus profile velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X and newer.|
|[1742]|Fieldbus velocity FF.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X and newer.|
|[1743]|Fieldbus acceleration FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X and newer.|
|[1744]|Fieldbus target velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X and newer.|
|[1782]|Home position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X and newer.|
|[1783]|Homing speed||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X and newer.|

![](../_img/p0349-02.png){width=720px}

<span id="page-350"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1788]|Master home position|NOTE: <br>version 48.4|
|[1797]|Number of CAM cycles||

NOTE: This option is only available in FC 302 with IMC software version 48.4X and newer.

NOTE: This option is only available in FC 302 with IMC software version 48.96 and newer.

### 9-16 PCD Read Configuration

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the parameters to be assigned to PCD 3–10 of the telegrams. The number of available PCDs depends on the telegram type. Values in PCD 3–10 are written to the selected parameters as data. For standard PROFIBUS telegrams, see parameter 9-22 Telegram Selection.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None||
|[15]|Readout: actual setup||
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1444]|d-axis reference gain||
|[1472]|Legacy alarm word||
|[1473]|Legacy warning word||
|[1474]|Leg. ext. status word||
|[1500]|Operating hours||
|[1501]|Running hours||
|[1502]|kWh counter||
|[1583]|Motor Ud|View the motor voltage on the d-axis. The value is a calculated<br>value used for controlling the motor.|
|[1584]|Motor Uq|View the motor voltage on the q-axis. The value is a calculated<br>value used for controlling the motor.|
|[1585]|Motor Id|View the motor d-axis current measured as a mean value, IRMS.|
|[1586]|Motor Iq|View the motor q-axis current measured as a mean value, IRMS.|
|[1600]|Control word||
|[1601]|Reference [unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1605]|Main actual value [%]||

![](../_img/p0350-08.png){width=701px}

<span id="page-351"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1606]|Actual position||
|[1607]|Target position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[1608]|Position error||
|[1609]|Custom readout||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||
|[1613]|Frequency||
|[1614]|Motor current||
|[1615]|Frequency [%]||
|[1616]|Torque [Nm]||
|[1617]|Speed [RPM]||
|[1618]|Motor thermal||
|[1619]|Thermistor sensor temperature||
|[1620]|Motor angle||
|[1621]|Torque [%] high res.||
|[1622]|Torque [%]||
|[1623]|Motor shaft power [kW]||
|[1624]|Calibrated stator resistance||
|[1625]|Torque [Nm] high||
|[1628]|Angle error||
|[1630]|DC link voltage||
|[1632]|Brake energy /s||
|[1633]|Brake energy average||
|[1634]|Heatsink temp.||
|[1635]|Inverter thermal||
|[1638]|SL controller state||
|[1639]|Control card temp.||
|[1642]|Service log counter||
|[1644]|Speed error [RPM]||
|[1645]|Motor phase U current||
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|External reference||

![](../_img/p0351-02.png){width=720px}

<span id="page-352"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[1651]|Pulse reference|
|[1652]|Feedback[Unit]|
|[1653]|Digi pot reference|
|[1657]|Feedback [RPM]|
|[1660]|Digital input|
|[1661]|Terminal 53 switch setting|
|[1662]|Analog input 53|
|[1663]|Terminal 54 switch setting|
|[1664]|Analog input 54|
|[1665]|Analog output 42 [mA]|
|[1666]|Digital output [bin]|
|[1667]|Freq. input #29 [Hz]|
|[1668]|Freq. input #33 [Hz]|
|[1669]|Pulse output #27 [Hz]|
|[1670]|Pulse output #29 [Hz]|
|[1671]|Relay output [bin]|
|[1672]|Counter A|
|[1673]|Counter B|
|[1674]|Prec. stop counter|
|[1675]|Analog in X30/11|
|[1676]|Analog in X30/12|
|[1677]|Analog out X30/8 [mA]|
|[1678]|Analog out X45/1 [mA]|
|[1679]|Analog out X45/3 [mA]|
|[1684]|Comm. option STW|
|[1687]|Bus readout alarm/warning|
|[1689]|Configurable alarm/warning word|
|[1690]|Alarm word|
|[1691]|Alarm word 2|
|[1692]|Warning word|
|[1693]|Warning word 2|
|[1694]|Ext. status word|
|[1695]|Ext. status word 2|
|[1696]|Maintenance word|
|[1697]|Alarm word 3|
|[1698]|Warning word 3|
|[1699]|Ext. status word 3|

<span id="page-353"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1728]|SSI status bits||
|[1766]|SSI status||
|[1767]|Raw inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abs. pos. high||
|[1804]|Mech brake count||
|[1820]|Commanded position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1821]|Master position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1823]|Virtual master pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1824]|Marker pos. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1825]|Latched actual pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1826]|Actual velocity [pu/s]||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1827]|Safe opt. est. speed||
|[1828]|Safe opt. meas. speed||
|[1829]|Safe opt. speed error||
|[1836]|Analog input X48/2 [mA]||
|[1837]|Temp. input X48/4||
|[1838]|Temp. input X48/7||
|[1839]|Temp. input X48/10||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog input X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 digital output [bin]||

![](../_img/p0353-02.png){width=720px}

<span id="page-354"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1847]|Last warning||
|[1848]|Last warning count||
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|[1864]|Power based speed limit||
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1889]|Mode of operation display|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1898]|Expected time to ramp down|NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[1899]|Speed PID torque FF. [Nm]||

### 9-18 Node Address

|**Default value:**|126|**Parameter type:**|Range, 1 - 126|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the station address in this parameter or, alternatively, in the hardware switch. To adjust the station address in this parameter, set the hardware switch to 126 or 127 (that is all switches set to ON). Otherwise, this parameter shows the actual setting of the switch.

### 9-19 Drive Unit System Number

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

For PROFINET, select which profile to be used with standard telegrams and drive-specific telegrams.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]|PROFIDRIVE/FC telegrams||
|[2]|FCD302||
|[1034]|Danfoss FC series||
|[1035]|FCD302||
|[1687]|FID2000||
|[15008]|VIK-NAMUR||

<span id="page-355"></span>

### 9-22 Telegram Selection

|**Default value:**|[100] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select a standard PROFIBUS telegram configuration for the drive as an alternative to the freely configurable telegrams in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]|Standard telegram 1||
|[20]|Standard telegram 20||
|[100]*|None||
|[101]|PPO 1||
|[102]|PPO 2||
|[103]|PPO 3||
|[104]|PPO 4||
|[105]|PPO 5||
|[106]|PPO 6||
|[107]|PPO 7||
|[108]|PPO 8||
|[109]|PPO 9||

### 9-23 Parameters for Signals

|**Default value:**|[0] None|**Parameter type:**|Readout, Array [1000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter contains a list of signals available for selection in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[15]|Readout: actual setup||
|[109]|Mode of operation|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[312]|Catch up/slow down value||
|[319]|Jog speed [RPM]||

![](../_img/p0355-09.png){width=720px}

<span id="page-356"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[321]|Touch target|
|[322]|Master scale numerator|
|[323]|Master scale denominator|
|[326]|Master Offset|
|[328]|Master offset speed ref|
|[330]|Mn. speed ramp time|
|[341]|Ramp 1 ramp up time|
|[342]|Ramp 1 ramp down time|
|[351]|Ramp 2 ramp up time|
|[352]|Ramp 2 ramp down time|
|[361]|Ramp 3 ramp up time|
|[362]|Ramp 3 ramp down time|
|[380]|Jog/homing ramp time jog ramp time|
|[381]|Quick stop ramp time|
|[411]|Motor speed low limit [RPM]|
|[412]|Motor speed low limit [Hz]|
|[413]|Motor speed high limit [RPM]|
|[414]|Motor speed high limit [Hz]|
|[416]|Torque limit motor mode|
|[417]|Torque limit generator mode|
|[482]|Power limit motor mode|
|[483]|Power limit generator mode|
|[491]|Positive speed limit [RPM]|
|[492]|Positive speed limit [Hz]|
|[493]|Negative speed limit [RPM]|
|[494]|Negative speed limit [Hz]|
|[495]|Positive torque limit|
|[496]|Negative torque limit|
|[553]|Term. 29 high ref./feedb. value|
|[558]|Term. 33 high ref./feedb. value|
|[590]|Digital & relay bus control|
|[593]|Pulse out #27 bus control|
|[595]|Pulse out #29 bus control|
|[597]|Pulse out #30/6 bus control|
|[615]|Terminal 53 high ref./feedb. value|
|[625]|Terminal 54 high ref./feedb. value|
|[653]|Term 42 output bus ctrl|

<span id="page-357"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[663]|Terminal X30/8 bus control||
|[673]|Terminal X45/1 bus control||
|[683]|Terminal X45/3 bus control||
|[702]|Speed PID proportional gain||
|[703]|Speed PID integral time||
|[708]|Speed PID feed forward factor||
|[748]|PCD feed forward||
|[890]|Bus jog 1 speed||
|[891]|Bus jog 2 speed||
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1444]|d-axis reference gain||
|[1472]|Legacy alarm word||
|[1473]|Legacy warning word||
|[1474]|Leg. ext. status word||
|[1500]|Operating hours||
|[1501]|Running hours||
|[1502]|kWh counter||
|[1583]|Motor Ud|View the motor voltage on the d-axis. The value is a calculated<br>value used for controlling the motor.|
|[1584]|Motor Uq|View the motor voltage on the q-axis. The value is a calculated<br>value used for controlling the motor.|
|[1585]|Motor Id|View the motor d-axis current measured as a mean value, IRMS.|
|[1586]|Motor Iq|View the motor q-axis current measured as a mean value, IRMS.|
|[1600]|Control word||
|[1601]|Reference [unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1605]|Main actual value [%]||
|[1606]|Actual position||
|[1607]|Target position||
|[1608]|Position error||
|[1609]|Custom readout||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||

![](../_img/p0357-02.png){width=720px}

<span id="page-358"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1613]|Frequency||
|[1614]|Motor current||
|[1615]|Frequency [%]||
|[1616]|Torque [Nm]||
|[1617]|Speed [RPM]||
|[1618]|Motor thermal||
|[1619]|Thermistor sensor temperature||
|[1620]|Motor angle||
|[1621]|Torque [%] high res.||
|[1622]|Torque [%]||
|[1623]|Motor shaft power [kW]||
|[1624]|Calibrated stator resistance||
|[1625]|Torque [Nm] high||
|[1628]|Angle error||
|[1630]|DC link voltage||
|[1632]|Brake energy /s||
|[1633]|Brake energy average||
|[1634]|Heatsink temp.||
|[1635]|Inverter thermal||
|[1638]|SL controller state||
|[1639]|Control card temp.||
|[1642]|Service log counter||
|[1644]|Speed error [RPM]||
|[1645]|Motor phase U current||
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|External reference||
|[1651]|Pulse reference||
|[1652]|Feedback[unit]||
|[1653]|Digi pot reference||
|[1657]|Feedback [RPM]||
|[1660]|Digital input||
|[1661]|Terminal 53 switch setting||
|[1662]|Analog input 53||
|[1663]|Terminal 54 switch setting||
|[1664]|Analog input 54||

<span id="page-359"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1665]|Analog output 42 [mA]||
|[1666]|Digital output [bin]||
|[1667]|Freq. input #29 [Hz]||
|[1668]|Freq. input #33 [Hz]||
|[1669]|Pulse output #27 [Hz]||
|[1670]|Pulse output #29 [Hz]||
|[1671]|Relay output [bin]||
|[1672]|Counter A||
|[1673]|Counter B||
|[1674]|Prec. stop counter||
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1678]|Analog out X45/1 [mA]||
|[1679]|Analog out X45/3 [mA]||
|[1680]|Fieldbus CTW 1||
|[1681]|Fieldbus sync. REF||
|[1682]|Fieldbus REF 1||
|[1683]|Fieldbus pos. REF||
|[1684]|Comm. option STW||
|[1685]|FC port CTW 1||
|[1686]|FC port REF 1||
|[1687]|Bus readout alarm/warning||
|[1688]|Fieldbus torque FF.||
|[1689]|Configurable alarm/warning word||
|[1690]|Alarm word||
|[1691]|Alarm word 2||
|[1692]|Alarm word||
|[1693]|Alarm word 2||
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1696]|Maintenance word||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Ext. status word 3||
|[1728]|SSI status bits||

<span id="page-360"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1740]|Fieldbus sync. delta||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[1741]|Fieldbus profile velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1742]|Fieldbus velocity FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1743]|Fieldbus acceleration FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1744]|Fieldbus target velocity|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1766]|SSI status||
|[1767]|Raw. inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abl. pos. high||
|[1782]|Home position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1783]|Homing speed||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1788]|Master home position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1797]|Number of CAM cycles||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.6X or newer.|
|[1804]|Mech brake count||
|[1820]|Commanded position||
|[1821]|Master position||
|[1823]|Virtual master pos.||
|[1824]|Master pos. offset||
|[1825]|Latched actual pos.||
|[1826]|Actual velocity [pu/s]||
|[1827]|Safe opt. est. speed||

![](../_img/p0360-02.png){width=701px}

<span id="page-361"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1828]|Safe opt. meas. speed||
|[1829]|Safe opt. speed error||
|[1836]|Analog input X48/2[mA]||
|[1837]|Temp. input X48/4||
|[1838]|Temp. input X48/7||
|[1839]|Temp. input X48/10||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog out X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 Digital output [bin]||
|[1847]|Last warning||
|[1848]|Last warning count||
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|[1864]|Power based speed limit||
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1889]|Mode of operation display||
|[1898]|Expected time to ramp down||
|[1899]|Speed PID torque FF. [Nm]||
|[2470]|Min. ref. change||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.96 or newer.|
|[2471]|Rope length||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.96 or newer.|
|[2472]|Period of swing||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2473]|Max speed change per swing||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[3310]|Sync factor master||
|[3311]|Sync factor slave||

![](../_img/p0361-02.png){width=720px}

<span id="page-362"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3401]|PCD 1 write to MCO||
|[3402]|PCD 2 write to MCO||
|[3403]|PCD 3 write to MCO||
|[3404]|PCD 4 write to MCO||
|[3405]|PCD 5 write to MCO||
|[3406]|PCD 6 write to MCO||
|[3407]|PCD 7 write to MCO||
|[3408]|PCD 8 write to MCO||
|[3409]|PCD 9 write to MCO||
|[3410]|PCD 10 write to MCO||
|[3421]|PCD 1 read from MCO||
|[3422]|PCD 2 read from MCO||
|[3423]|PCD 3 read from MCO||
|[3424]|PCD 4 read from MCO||
|[3425]|PCD 5 read from MCO||
|[3426]|PCD 6 read from MCO||
|[3427]|PCD 7 read from MCO||
|[3428]|PCD 8 read from MCO||
|[3429]|PCD 9 read from MCO||
|[3430]|PCD 10 read from MCO||
|[3440]|Digital inputs||
|[3441]|Digital outputs||
|[3450]|Actual position||
|[3451]|Commanded position||
|[3452]|Actual master position||
|[3453]|Slave index position||
|[3454]|Master index position||
|[3455]|Curve position||
|[3456]|Track error||
|[3457]|Synchronizing error||
|[3458]|Actual velocity||
|[3459]|Actual master velocity||
|[3460]|Synchronizing status||
|[3461]|Axis status||
|[3462]|Program status||
|[3464]|MCO 302 status||
|[3465]|MCO 303 control||

<span id="page-363"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[3466]|SPI error counter|
|[3470]|MCO alarm word 1|
|[3471]|MCO alarm word 2|
|[3644]|Terminal X49/7 bus control|
|[3654]|Terminal X49/9 bus control|
|[3664]|Terminal X49/11 bus control|
|[4027]|Back EMF voltage|
|[4029]|B-EMF protection log readout|
|[4030]|Acc. delta speed|
|[4031]|Acc. delta time|
|[4032]|Dec. delta speed|
|[4033]|Dec. delta time|
|[4034]|Error code|
|[4035]|DS402 Qstop|
|[4036]|DS402 current actual|
|[4037]|Motor current|
|[4038]|Motor power|
|[4039]|Motor torque|
|[4280]|Safe option status|
|[4281]|Safe option status 2|
|[4282]|Safe control word|
|[4283]|Safe status word|
|[4285]|Active safe func.|
|[4287]|Time until manual test|
|[4520]|Type|
|[4521]|Status|
|[4523]|Baseline failure|
|[4589]|Cavitation [%]|
|[4590]|Stator [%]|
|[4591]|Load [%]|
|[4592]|Sensor 1 [%]|
|[4593]|Sensor 1 [unit]|
|[4594]|Sensor 2 [%]|
|[4595]|Sensor 3 [unit]|
|[4596]|Sensor 3 [%]|
|[4597]|Sensor 3 [unit]|
|[4598]|Sensor 4 [%]|

<span id="page-364"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4599]|Sensor 4 [unit]||
|[4901]|Autonomous status||
|[4902]|Autonomous capacitance value||
|[4911]|Baseline status||

### 9-27 Parameter Edit

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|False|

Parameters can be edited via:

- PROFIBUS

- The standard RS-485 interface

- The LCP

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

### 9-28 Process Control

|**Default value:**|[1] Enable cyclic master|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Process control (setting of control word, speed reference, and process data) is possible via either PROFIBUS or standard fieldbus, but not both simultaneously. Local control is always possible via the LCP. Control via process control is possible via either terminals or fieldbus depending on the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disable||
|[1]*|Enable cyclic master||

### 9-44 Fault Message Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Indicates the number of fault events presently stored in parameter 9-45 Fault Code. The buffer capacity is maximum 8 error events. The buffer and counter are set to 0 by reset or power-up.

<span id="page-365"></span>

### 9-45 Fault Code

|**Default value:**|0|**Parameter type:**|Readout, Array [64]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This buffer contains the alarm word for all alarms and warnings that have occurred since the last reset or power-up. The buffer capacity is maximum 8 error events.

### 9-47 Fault Number

|**Default value:**|0|**Parameter type:**|Readout, Array [64]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This buffer contains the alarm word for all alarms and warnings that have occurred since the last reset or power-up. The buffer capacity is maximum 8 error events.

### 9-52 Fault Situation Counter

|**Default value:**|0|**Parameter type:**|Range, 0 - 1000|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Indicates the number of fault events that have occurred since the last reset or power-up.

### 9-53 PROFIBUS Warning Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|True|

This parameter shows PROFIBUS communication warnings.

**Table 41: PROFIBUS Warning Word**

|**Bit**|**Description**|
|---|---|
|0|Connection with DP-master is not OK.|
|1|Not used.|
|2|FDL (fieldbus data link layer) is not OK.|
|3|Clear data command received.|
|4|Actual value is not updated.|
|5|Baud rate search.|
|6|PROFIBUS ASIC is not transmitting.|
|7|Initializing of PROFIBUS is not OK.|
|8|Drive is tripped.|
|9|Internal CAN error.|

<span id="page-366"></span>

**Table 41: PROFIBUS Warning Word -** (continued)

|**Bit**|**Description**|
|---|---|
|10|Wrong configuration data from PLC.|
|11|Wrong ID sent by PLC.|
|12|Internal fault occurred.|
|13|Not configured.|
|14|Timeout active.|
|15|Warning 34, Fieldbus Fault is active.|

### 9-63 Actual Baud Rate

|**Default value:**|[255] No baud rate found|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows the actual PROFIBUS baud rate. The PROFIBUS master automatically sets the baud rate.

|**Index**|**Name**|
|---|---|
|[0]|9,6 kbit/s|
|[1]|19,2 kbit/s|
|[2]|93,75 kbit/s|
|[3]|187,5 kbit/s|
|[4]|500 kbit/s|
|[6]|1500 kbit/s|
|[7]|3000 kbit/s|
|[8]|6000 kbit/s|
|[9]|12000 kbit/s|
|[10]|31,25 kbit/s|
|[11]|45,45 kbit/s|
|[255]*|No baud rate found|

### 9-64 Device Identification

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter is not visible via LCP.

The device identification parameter. The data type is array [n] of unsigned16. The assignment of the 1st subindexes is defined and shown in the following table.

<span id="page-367"></span>

|**Index**|**Content**|**Value**|
|---|---|---|
|[0]|Manufacturer|128 (for Danfoss)|
|[1]|Device type|1|
|[2]|Version|xxyy|
|[3]|Firmware date year|yyyy|
|[4]|Firmware date month|ddmm|
|[5]|No. of axes|Variable|
|[6]|Vendor specific: PB version|xxyy|
|[7]|Vendor specific: Database version|xxyy|
|[8]|Vendor specific: AOC version|xxyy|
|[9]|Vendor specific: MOC version|xxyy|

### 9-65 Profile Number

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|OctStr[2]|**Change during operation:**|True|

NOTE: This parameter is not visible via LCP.

This parameter contains the profile identification. Byte 1 contains the profile number. Byte 2 contains the number of the profile.

### 9-67 Control Word 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|False|

This parameter accepts the control word from a master class 2 in the same format as PCD 1.

### 9-68 Status Word 1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|True|

This parameter delivers the status word for a master class 2 in the same format as PCD 2.

### 9-70 Edit Set-up

|**Default value:**|[1] Set-up 1|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-368"></span>

Select the setup in which programming (change of data) is performed during operation. It is possible to program the 2 setups independently of the setup selected as the active setup. Parameter access from each master is directed to the setup selected by the individual master (cyclic, acyclic MCL1, 1st acyclic MCL2, 2nd acyclic MCL2, 3rd acyclic MCL2).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Factory setup||
|[1]*|Set-up 1||
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||
|[9]|Active set-up||

### 9-71 PROFIBUS Save Data Value

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Parameter values changed via RS-485 are not automatically stored in a non-volatile memory. Use this parameter to activate a function that stores parameter values in the EEPROM non-volatile memory, so changed parameter values are retained at power-down.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Store all setups||
|[2]|Store all setups||

### 9-72 PROFIBUSDriveReset

|**Default value:**|[0] No action|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: Resets the VLT® PROFIBUS DP-V1 MCA 101 option only.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No action||
|[1]|Power-on reset||
|[2]|Power-on reset prep||
|[3]|Comm option reset||

### 9-75 DO Identification

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0368-13.png){width=701px}

<span id="page-369"></span>

|**Data type:**<br>Uint16|**Change during operation:**<br>True|
|---|---|

Provides information about the DO (direct object). This parameter is for PROFINET only.

### 9-80 Defined Parameters (1)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-81 Defined Parameters (2)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-82 Defined Parameters (3)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-83 Defined Parameters (4)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-84 Defined Parameters (5)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-85 Defined Parameters (6)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

![](../_img/p0369-20.png){width=720px}

<span id="page-370"></span>

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-90 Changed Parameters (1)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from the default setting.

### 9-91 Changed Parameters (2)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-92 Changed Parameters (3)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Change during**|False|||
|**operation:**||||

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-93 Changed Parameters (4)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-94 Changed Parameters (5)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-99 PROFIBUS Revision Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Readout of revision count.

<span id="page-371"></span>
