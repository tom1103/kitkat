# 6.10.5 8-4* FC MC Protocol Select

## 8-40 Telegram Selection

|**Default value:**|[1] Standard telegram 1|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-331"></span>

Enables use of freely configurable telegrams or standard telegrams for the FC port.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|Standard telegram 1||
|[20]|Standard telegram 20||
|[100]|None||
|[101]|PPO 1||
|[102]|PPO 2||
|[103]|PPO 3||
|[104]|PPO 4||
|[105]|PPO 5||
|[106]|PPO 6||
|[107]|PPO 7||
|[108]|PPO 8||
|[109]|PPO 9||
|[200]|Custom telegram 1||
|[202]|Custom telegram 3||

## 8-41 Parameters for Signals

|**Default value:**|[0] None|**Parameter type:**|Readout, Array [1000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*|None|||
|[15]|Readout: actual setup|||
|[109]|Mode of operation|NOTE:This option is only av<br>version 48.8X or newer.|ailable in FC 302 with IMC software|
|[302]|Minimum reference|||
|[303]|Maximum reference|||
|[311]|Jog speed [Hz]|||
|[312]|Catch up/slow down value|||
|[319]|Jog speed [RPM]|||
|[321]|Touch target|NOTE:This option is only av<br>version 48.0X or newer.|ailable in FC 302 with IMC software|
|[322]|Master scale numerator|NOTE:This option is only av<br>version 48.1X or newer.|ailable in FC 302 with IMC software|

![](../../_img/p0331-05.png){width=720px}

<span id="page-332"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[323]|Master scale denominator||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.1X or newer.|
|[326]|Master offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[328]|Master offset speed ref||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.2X or newer.|
|[330]|Min. speed ramp time||
|[341]|Ramp 1 ramp up time||
|[342]|Ramp 1 ramp down time||
|[351]|Ramp 2 ramp up time||
|[352]|Ramp 2 ramp down time||
|[361]|Ramp 3 ramp up time||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[362]|Ramp 3 ramp down time|NOTE:This option is only available in FC 302 with IMC software<br>version 48.7X or newer.|
|[380]|Jog/homing ramp time||
|[381]|Quick stop ramp time||
|[411]|Motor speed low limit [RPM]||
|[412]|Motor speed low limit [Hz]||
|[413]|Motor speed high limit [RPM]||
|[414]|Motor speed high limit [Hz]||
|[416]|Torque limit motor mode||
|[417]|Torque limit generator mode||
|[482]|Power limit motor mode||
|[483]|Power limit generator mode||
|[491]|Positive speed limit [RPM]||
|[492]|Positive speed limit [Hz]||
|[493]|Negative speed limit [RPM]||
|[494]|Negative speed limit [Hz]||
|[495]|Positive torque limit||
|[496]|Negative torque limit||
|[553]|Term. 29 high ref./feedb. value||
|[558]|Term. 33 high ref./feedb. value||

![](../../_img/p0332-02.png){width=701px}

<span id="page-333"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[590]|Digital & relay bus control||
|[593]|Pulse out #27 bus control||
|[595]|Pulse out #29 bus control||
|[597]|Pulse out #X30/6 bus control||
|[615]|Terminal 53 high ref./feedb. value||
|[625]|Terminal 54 high ref./feedb. value||
|[653]|Term 42 output bus ctrl||
|[663]|Terminal X30/8 bus control||
|[673]|Terminal X54/1 bus control||
|[683]|Terminal X54/3 bus control||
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

![](../../_img/p0333-02.png){width=720px}

<span id="page-334"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1606]|Actual position||
|[1607]|Target position||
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
|[1624]|Calibrated||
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
|[1652]|Feedback [Unit]||

<span id="page-335"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1653]|Digi pot reference||
|[1657]|Feedback [RPM]||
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
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1678]|Analog out X45/1 [mA]||
|[1679]|Analog out X45/3 [mA]||
|[1680]|Fieldbus CTW 1||
|[1681]|Fieldbus sync. REF||
|[1682]|Fieldbus REF 1||
|[1683]|Fieldbus pos. REF||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|[1684]|Comm. option STW||
|[1685]|FC port CTW 1||
|[1686]|FC port REF 1||
|[1687]|Bus readout alarm/warning||
|[1688]|Fieldbus torque FF||
|[1689]|Configurable alarm/warning word||
|[1690]|Alarm word||
|[1691]|Alarm word 2||
|[1692]|Warning word||

![](../../_img/p0335-02.png){width=720px}

<span id="page-336"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1693]|Warning word 2||
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1696]|Maintenance word||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Ext. status word 3||
|[1728]|SSI status bits||
|[1740]|Fieldbus sync. delta||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1741]|Fieldbus profile velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1742]|Fieldbus velocity FF.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1743]|Fieldbus acceleration FF.|NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1744]|Fieldbus target velocity||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.8X or newer.|
|[1766]|SSI status||
|[1767]|Raw inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abs. pos. high||
|[1782]|Home position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1783]|Homing speed||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1788]|Master home position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1797]|Number of CAM cycles||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|

![](../../_img/p0336-02.png){width=701px}

<span id="page-337"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1804]|Mech brake count||
|[1820]|Commanded position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1821]|Master position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1823]|Virtual master pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1824]|Marker pos. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1825]|Latched actual pos||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1826]|Fieldbus sync. delta REF||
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
|[1843]|Analog out X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 digital output [bin]||
|[1847]|X9 digital output [bin]||
|[1848]|Last warning count||
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|[1864]|Power based speed limit||

![](../../_img/p0337-02.png){width=720px}

<span id="page-338"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1889]|Mode of operation display||
|[1898]|Expected time to ramp down||
|[1899]|Speed PID torque FF. [Nm]||
|[2470]|Min. ref. change||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2471]|Rope length||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2472]|Period of swing||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.96 or newer.|
|[2473]|Max speed change per swing||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.96 or newer.|
|[3310]|Sync factor master||
|[3311]|Sync factor slave||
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

![](../../_img/p0338-02.png){width=701px}

<span id="page-339"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[3429]|PCD 9 read from MCO|
|[3430]|PCD 10 read from MCO|
|[3440]|Digital inputs|
|[3441]|Digital outputs|
|[3450]|Actual position|
|[3451]|Commanded position|
|[3452]|Actual master position|
|[3453]|Slave index position|
|[3454]|Master index position|
|[3455]|Curve position|
|[3456]|Track error|
|[3457]|Synchronizing error|
|[3458]|Actual velocity|
|[3459]|Actual master velocity|
|[3460]|Synchronizing status|
|[3461]|Axis status|
|[3462]|Program status|
|[3464]|MCO 302 status|
|[3465]|MCO 302 control|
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

<span id="page-340"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4280]|Safe option status||
|[4281]|Safe option status 2||
|[4282]|Safe control word||
|[4283]|Safe status word||
|[4285]|Active safe func.||
|[4287]|Time until manual test||
|[4520]|Type||
|[4521]|Status||
|[4523]|Baseline result info||
|[4589]|Cavitation [%]||
|[4590]|Stator [%]||
|[4591]|Load [%]||
|[4592]|Sensor 1 [%]||
|[4593]|Sensor 1 [unit]||
|[4594]|Sensor 2 [%]||
|[4595]|Sensor 2 [unit]||
|[4596]|Sensor 3 [%]||
|[4597]|Sensor 3 [unit]||
|[4598]|Sensor 4 [%]||
|[4599]|Sensor 4 [unit]||
|[4901]|Autonomous status||
|[4902]|Autonomous capacitance value||
|[4911]|Baseline status||

## 8-42 PCD Write Configuration

|**Default value:**|Size related|**Parameter type:**|Array [64]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the parameters to be assigned to the telegrams of the PCD. The number of available PCDs depends on the telegram type. The values in the PCDs are then written to the selected parameters as data values.

## 8-43 PCD Read Configuration

|**Default value:**|Size related|**Parameter type:**|Array [64]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the parameters to be assigned to the PCDs of the telegrams. The number of available PCDs depends on the telegram type. PCDs contain the actual data values of the selected parameters.

<span id="page-341"></span>

## 8-45 BTM Transaction Command

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Write to active setup||
|[2]|Commit transaction|Commit all parameters that have been sent during BTM mode.|
|[3]|Clear error|When parameter8-46 BTM Transaction Statusshows an error (3–<br>8), the parameter must be cleared by setting this value.|
|[4]|Write to setup 1|NOTE:This option is only available with software version 9.XX and<br>newer.|
|[5]|Write to setup 2|NOTE:This option is only available with software version 9.XX and<br>newer.|
|[6]|Write to setup 3|NOTE:This option is only available with software version 9.XX and<br>newer.|
|[7]|Write to setup 4|NOTE:This option is only available with software version 9.XX and<br>newer.|
|[8]|Cancel BTM transaction|NOTE:This option is only available with software version 9.XX and<br>newer.|
|||Abort any BTM activity. Parameters are not committed.|
|8-46 BTM Transac|tion Status||
|**Default value:**|[0] Off|**Parameter type:**<br>Readout|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Off||
|[1]|Transaction started||
|[2]|Commit transaction||
|[3]|Transaction timeout||

![](../../_img/p0341-05.png){width=720px}

<span id="page-342"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[4]|Err. non-existing par.|||
|[5]|Err. par. out of range|||
|[6]|Transaction failed|||
|[7]|SO config check|||
|[8]<br>-47 BTM Timeout|SO config check done|||
|**Default value:**|60 s|**Parameter type:**|Range, 1 - 360 s|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

## 8-47 BTM Timeout

Select the BTM timeout after a BTM transaction has been started. Timeout is between each acyclic write of parameters.

## 8-48 BTM Maximum Errors

|**Default value:**|21|**Parameter type:**|Range, 0 - 21|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the maximum allowed number of bulk transfer mode errors before aborting. If it is set to maximum, there is no abort.

## 8-49 BTM Error Log

|**Defaul value:**|Size related|**Parameter type:**|Array [22]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

List of parameters that failed during bulk transfer mode. The value after the decimal break is the fault code (255 stands for no error).
