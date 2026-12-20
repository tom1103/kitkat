# 6.6 9- PROFIdrive

## 9-15 PCD Write Configuration

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the parameters to be assigned to PCD 3–10 of the telegrams. The number of available PCDs depends on the telegram type. Values in PCD 3–10 are written to the selected parameters as data. For standard PROFIBUS telegrams, see parameter 9-22 Telegram Selection.

## 9-16 PCD Read Configuration

|**Default value:**|–|**Parameter type:**|Option, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-66"></span>

Select the parameters to be assigned to PCD 3–10 of the telegrams. The number of available PCDs depends on the telegram type. Values in PCD 3–10 are written to the selected parameters as data. For standard PROFIBUS telegrams, see parameter 9-22 Telegram Selection.

## 9-22 Telegram Selection

|**Default value:**|[100] None|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select a standard PROFIBUS telegram configuration for the drive as an alternative to the freely configurable telegrams in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration.

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[1]|Standard telegram 1|||
|[20]|Standard telegram 20 (VIK/NAMUR)|||
|[100]*|None|||
|[121]|FC telegram|||
|[122]|FC motion telegram|||
|[123]<br>-23 Parameters f|MCO telegram<br>or Signals|||
|**Default value:**|[0] None|**Parameter type:**|Readout, Array [1000]|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

## 9-23 Parameters for Signals

This parameter contains a list of signals available for selection in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[15]|Readout: actual setup||
|[109]|Mode of operation||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[177]|Compressor start max speed [RPM}||
|[178]|Compressor start max speed [Hz]||
|[302]|Minimum reference||
|[303]|Maximum reference||
|[311]|Jog speed [Hz]||
|[312]|Catch up/slow down value||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[319]|Jog speed [RPM]||

<span id="page-67"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[321]|Touch target||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.1X or newer.|
|[322]|Master scale numerator||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.1X or newer.|
|[323]|Master scale denominator||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.1X or newer.|
|[326]|Master Offset||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.0X or newer.|
|[328]|Master offset speed ref||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.2X or newer.|
|[330]|Mn. speed ramp time||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[341]|Ramp 1 ramp up time||
|[342]|Ramp 1 ramp down time||
|[351]|Ramp 2 ramp up time||
|[352]|Ramp 2 ramp down time||
|[361]|Ramp 3 ramp up time||
|[362]|Ramp 3 ramp down time||
|[380]|Jog/homing ramp time jog ramp time||
|[381]|Quick stop ramp time||
|[411]|Motor speed low limit [RPM]||
|[412]|Motor speed low limit [Hz]||
|[413]|Motor speed high limit [RPM]||
|[414]|Motor speed high limit [Hz]||
|[416]|Torque limit motor mode||
|[417]|Torque limit generator mode||
|[482]|Power limit motor mode||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[483]|Power limit generator mode||
|[491]|Positive speed limit [RPM]||
|[492]|Positive speed limit [Hz]||
|[493]|Negative speed limit [RPM]||
|[494]|Negative speed limit [Hz]||

![](../_img/p0067-02.png){width=720px}

<span id="page-68"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[495]|Positive torque limit||
|[496]|Negative torque limit||
|[553]|Term. 29 high ref./feedb. value||
|[558]|Term. 33 high ref./feedb. value||
|[590]|Digital & relay bus control||
|[593]|Pulse out #27 bus control||
|[595]|Pulse out #29 bus control||
|[597]|Pulse out #30/6 bus control||
|[615]|Terminal 53 high ref./feedb. value||
|[625]|Terminal 54 high ref./feedb. value||
|[653]|Term 42 output bus ctrl||
|[663]|Terminal X30/8 bus control||
|[673]|Terminal X45/1 bus control||
|[683]|Terminal X45/3 bus control||
|[702]|Speed PID proportional gain||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[703]|Speed PID integral time||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[708]|Speed PID feed forward factor||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[748]|PCD feed forward||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[890]|Bus jog 1 speed||
|[891]|Bus jog 2 speed||
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1444]|d-axis reference gain||
|[1472]|Legacy alarm word||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1473]|Legacy warning word||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|

<span id="page-69"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1474]|Leg. ext. status word||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1500]|Operating hours||
|[1501]|Running hours||
|[1502]|kWh counter||
|[1583]|Motor Ud||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|||View the motor voltage on the d-axis. The value is a calculated<br>value used for controlling the motor.|
|[1584]|Motor Uq||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|||View the motor voltage on the q-axis. The value is a calculated|
|||value used for controlling the motor.|
|[1585]|Motor Id||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|||View the motor d-axis current measured as a mean value, IRMS.|
|[1586]|Motor Iq||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|||View the motor q-axis current measured as a mean value, IRMS.|
|[1600]|Control word||
|[1601]|Reference [unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1605]|Main actual value [%]||
|[1606]|Actual position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1607]|Target position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[1608]|Position error||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/|
|||FC 302.|
|[1609]|Custom readout||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||

![](../_img/p0069-02.png){width=720px}

<span id="page-70"></span>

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
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1626]|Power filtered [kW]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1627]|Power filtered [hp]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1628]|Angle error||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.3X or newer.|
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

![](../_img/p0070-02.png){width=701px}

<span id="page-71"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1651]|Pulse reference||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1652]|Feedback[unit]||
|[1653]|Digi pot reference||
|[1654]|Feedback 1 [Unit]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1655]|Feedback 2 [Unit]|NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1656]|Feedback 3 [Unit]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1657]|Feedback [RPM]||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1660]|Digital input||
|[1661]|Terminal 53 switch setting||
|[1662]|Analog input 53||
|[1663]|Terminal 54 switch setting||
|[1664]|Analog input 54||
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
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.3X or newer.|
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1678]|Analog out X45/1 [mA]||
|[1679]|Analog out X45/3 [mA]||

![](../_img/p0071-02.png){width=720px}

<span id="page-72"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1680]|Fieldbus CTW 1||
|[1681]|Fieldbus sync. REF||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.3X or newer.|
|[1682]|Fieldbus REF 1||
|[1683]|Fieldbus pos. REF||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302<br>with IMC software version 48.0X or newer.|
|[1684]|Comm. option STW||
|[1685]|FC port CTW 1||
|[1686]|FC port REF 1||
|[1687]|Bus readout alarm/warning||
|[1688]|Fieldbus torque FF.||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1689]|Configurable alarm/warning word||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202 and<br>VLT® AutomationDrive FC 301/FC 302.|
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
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1740]|Fieldbus sync. delta||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[1741]|Fieldbus profile velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1742]|Fieldbus velocity FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|

<span id="page-73"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1743]|Fieldbus acceleration FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1744]|Fieldbus target velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1766]|SSI status|NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[1767]|Raw. inc. quad counter|NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[1768]|Raw abs. pos. low|NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[1769]|Raw abl. pos. high|NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[1782]|Home position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1783]|Homing speed|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1788]|Master home position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1797]|Number of CAM cycles|NOTE:This option is only available in FC 302 with IMC software<br>version 48.6X or newer.|
|[1804]|Mech brake count|NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[1820]|Commanded position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1821]|Master position|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1823]|Virtual master pos.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|

<span id="page-74"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1824]|Master pos. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1825]|Latched actual pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1826]|Actual velocity [pu/s]||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1827]|Safe opt. est. speed||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1828]|Safe opt. meas. speed||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1829]|Safe opt. speed error||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1830]|Analog input X42/1||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1831]|Analog input X42/3||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1832]|Analog input X42/5||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1833]|Analog out X42/7 [V]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1834]|Analog out X42/9 [V]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1835]|Analog out X42/11 [V]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1836]|Analog input X48/2[mA]||
|[1837]|Temp. input X48/4||
|[1838]|Temp. input X48/7||
|[1839]|Temp. input X48/10||
|[1840]|Analog input X49/1||

![](../_img/p0074-02.png){width=701px}

<span id="page-75"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog out X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 Digital output [bin]||
|[1847]|Last warning||
|[1848]|Last warning count||
|[1850]|Sensorless readout [unit]||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[1864]|Power based speed limit||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1889]|Mode of operation display||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1898]|Expected time to ramp down||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[1899]|Speed PID torque FF. [Nm]||
|[2013]|Minimum reference/feedb.||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[2014]|Maximum reference/feedb.||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[2021]|Setpoint 1||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202.|
|[2022]|Setpoint 2||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202.|
|[2023]|Setpoint 3||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202.|

<span id="page-76"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2470]|Min. ref. change||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2471]|Rope length||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2472]|Period of swing||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2473]|Max speed change per swing||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2623]|Terminal X42/7 Bus control||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[2653]|Terminal X42/9 Bus control||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[2663]|Terminal X42/11 Bus control||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102 and<br>VLT® AQUA Drive FC 202.|
|[2792]|% of total capacity||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202.|
|[2795]|Advanced cascade relay output [bin]|NOTE:This option is only available in VLT® AQUA Drive FC 202.|
|[2796]|Extended cascade relay output [bin]|NOTE:This option is only available in VLT® AQUA Drive FC 202.|
|[2969]|Flow||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202.|
|[3126]|Pressure sensor 1|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3127]|Pressure sensor 2|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3128]|Pressure sensor 3||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3129]|Pressure sensor 4|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3130]|Pressure warning W1||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|

<span id="page-77"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3136]|Bus feedback pressure 1||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3137]|Bus feedback pressure 2|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3138]|Bus feedback pressure 3|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3139]|Bus feedback pressure 4|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3151]|Pressure warning W2|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3159]|Current specific fan power|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3163]|Nominal pressure sensor 1|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3164]|Nominal pressure sensor 2|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3165]|Nominal pressure sensor 3|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3166]|Nominal pressure sensor 4|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3172]|Differential energy cost|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3173]|Differential kWh counter|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3175]|Differential energy cost per day|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3178]|Energy running hours|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3180]|Filter running hours|NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[3310]|Sync factor master|NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3311]|Sync factor slave|NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|

![](../_img/p0077-02.png){width=720px}

<span id="page-78"></span>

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
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3441]|Digital outputs||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3450]|Actual position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3451]|Commanded position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3452]|Actual master position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3453]|Slave index position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|

<span id="page-79"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3454]|Master index position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3455]|Curve position||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3456]|Track error||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3457]|Synchronizing error||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3458]|Actual velocity||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3459]|Actual master velocity||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3460]|Synchronizing status||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[3461]|Axis status||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3462]|Program status||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3464]|MCO 302 status||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[3465]|MCO 303 control||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[3466]|SPI error counter||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[3470]|MCO alarm word 1||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3471]|MCO alarm word 2||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[3644]|Terminal X49/7 bus control||
|[3654]|Terminal X49/9 bus control||

![](../_img/p0079-02.png){width=720px}

<span id="page-80"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3664]|Terminal X49/11 bus control||
|[4027]|Back EMF voltage||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4029]|B-EMF protection log readout||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4030]|Acc. delta speed|NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[4031]|Acc. delta time||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[4032]|Dec. delta speed||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[4033]|Dec. delta time||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[4034]|Error code|NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[4035]|DS402 Qstop||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[4036]|DS402 current actual||
|||NOTE:This option is only available in VLT® AutomationDrive FC 301/<br>FC 302.|
|[4037]|Motor current||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202 and<br>VLT® AutomationDrive FC 302.|
|[4038]|Motor power|NOTE:This option is only available in VLT® AQUA Drive FC 202 and<br>VLT® AutomationDrive FC 302.|
|[4039]|Motor torque||
|||NOTE:This option is only available in VLT® AQUA Drive FC 202 and<br>VLT® AutomationDrive FC 302.|
|[4150]|Modbus data 0||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[4151]|Modbus data 1||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|

<span id="page-81"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4152]|Modbus data 2||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[4153]|Modbus data 3||
|||NOTE:This option is only available in VLT® HVAC Drive FC 102.|
|[4280]|Safe option status||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4281]|Safe option status 2||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4282]|Safe control word||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4283]|Safe status word||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4285]|Active safe func.||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4287]|Time until manual test||
|||NOTE:This option is only available in VLT® AutomationDrive FC 302.|
|[4520]|Type||
|[4521]|Status||
|[4523]|Baseline failure||
|[4589]|Cavitation [%]||
|[4590]|Stator [%]||
|[4591]|Load [%]||
|[4592]|Sensor 1 [%]||
|[4593]|Sensor 1 [unit]||
|[4594]|Sensor 2 [%]||
|[4595]|Sensor 3 [unit]||
|[4596]|Sensor 3 [%]||
|[4597]|Sensor 3 [unit]||
|[4598]|Sensor 4 [%]||
|[4599]|Sensor 4 [unit]||
|[4901]|Autonomous status||
|[4902]|Autonomous capacitance value||
|[4911]|Baseline status||

<span id="page-82"></span>

#### 9-27 Parameter Edit

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|False|

Parameters can be edited via:

- PROFIBUS

l The standard RS-485 interface

l The LCP

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

#### 9-28 Process Control

|**Default value:**|[1] Enable cyclic master|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Process control (setting of control word, speed reference, and process data) is possible via either PROFIBUS or standard fieldbus, but not both simultaneously. Local control is always possible via the LCP. Control via process control is possible via either terminals or fieldbus depending on the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disable||
|[1]*|Enable cyclic master||

#### 9-53 PROFIBUS Warning Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|V2|**Change during operation:**|True|

This parameter shows PROFIBUS communication warnings.

**Table 26: PROFIBUS Warning Word**

|**Bit**|**Description**|
|---|---|
|0|Connection with DP-master is not OK.|
|1|Not used.|
|2|FDL (fieldbus data link layer) is not OK.|
|3|Clear data command received.|
|4|Actual value is not updated.|
|5|Baud rate search.|
|6|PROFIBUS ASIC is not transmitting.|

<span id="page-83"></span>

**Table 26: PROFIBUS Warning Word -** (continued)

|**Bit**|**Description**|
|---|---|
|7|Initializing of PROFIBUS is not OK.|
|8|Drive is tripped.|
|9|Internal CAN error.|
|10|Wrong configuration data from PLC.|
|11|Wrong ID sent by PLC.|
|12|Internal fault occurred.|
|13|Not configured.|
|14|Timeout active.|
|15|Warning 34, Fieldbus Fault is active.|

#### 9-65 Profile Number

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|OctStr[2]|**Change during operation:**|True|

NOTE: This parameter is not visible via LCP.

This parameter contains the profile identification. Byte 1 contains the profile number. Byte 2 contains the number of the profile.

#### 9-70 Programming Set-up

|**Default value:**|[9] Active set-up 1<sup>(1)(1)</sup>|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

_1) In VLT® AutomationDrive FC 301/FC 302, the default value is [1] Set-up 1._

Select the setup to be programmed during operation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Factory setup||
|[1]|Set-up 1||
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||
|[9]*|Active set-up||

#### 9-71 PROFIBUS Save Data Value

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0083-14.png){width=720px}

<span id="page-84"></span>

|**Data type:**<br>arameter values ch<br>hat stores paramet|Uint8<br>anged via RS-485 are not automatica<br>er values in the EEPROM non-volatile|**Change during operation:**<br>lly stored in a non-volatile memory. Use thi<br>memory, so changed parameter values are|True<br>s paramete<br>retained at|
|---|---|---|---|
|**Option**|**Name**|**Description**||
|[0]*|Off|||
|[1]|Store all setups<sup>(1)(1)</sup>|||
|[2]<br>_) In VLT® AQUA Drive FC 2_<br>-72 PROFIBUSDr|Store all setups<br>_02, this is called Store edit setup._<br>iveReset|||
|**Default value:**|[0] No action|**Parameter type:**|Option|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

Parameter values changed via RS-485 are not automatically stored in a non-volatile memory. Use this parameter to activate a function that stores parameter values in the EEPROM non-volatile memory, so changed parameter values are retained at power-down.

_1) In VLT® AQUA Drive FC 202, this is called Store edit setup._

#### 9-72 PROFIBUSDriveReset

NOTE: Resets the VLT® PROFIBUS DP-V1 MCA 101 option only.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No action||
|[1]|Power-on reset||
|[2]|Power-on reset prep|NOTE:This option is only available in VLT® AQUA Drive FC 202 and|
|||VLT® AutomationDrive FC 301/FC 302.|
|[3]|Comm option reset||

#### 9-80 Defined Parameters (1)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

#### 9-81 Defined Parameters (2)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

#### 9-82 Defined Parameters (3)

|**Default value:**<br>0|**Parameter type:**<br>Readout, Array [116]|
|---|---|

<span id="page-85"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

#### 9-83 Defined Parameters (4)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

#### 9-84 Defined Parameters (5)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

#### 9-90 Changed Parameters (1)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from the default setting.

#### 9-91 Changed Parameters (2)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from default setting.

#### 9-92 Changed Parameters (3)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Change during**|False|||
|**operation:**||||

This parameters shows a list of all the drive parameters deviating from default setting.

#### 9-93 Changed Parameters (4)

|**Default value:**<br>0|**Parameter type:**<br>Readout, Array [116]|
|---|---|

<span id="page-86"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from default setting.

#### 9-94 Changed Parameters (5)

|**Default value:**|0|**Parameter type:**|Readout, Array [116]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameters shows a list of all the drive parameters deviating from default setting.
