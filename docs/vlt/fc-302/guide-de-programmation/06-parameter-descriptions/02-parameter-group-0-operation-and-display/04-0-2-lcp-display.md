# 6.2.4 0-2* LCP Display

Define the variables shown in the LCP. For information on how to write display texts, refer to:

- Parameter 0-37 Display Text 1.

- Parameter 0-38 Display Text 2.

- Parameter 0-39 Display Text 3.

## 0-20 Display Line 1.1 Small

|**Default value:**|[1617] Speed RPM|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

Select a variable for display in line 1, left position.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None|No display value selected.|
|[9]|Performance monitor||
|[15]|Readout: actual setup||
|[37]|Display text 1|Enables an individual text string to be written for showing in the<br>LCP or to be read via serial communication.|
|[38]|Display text 2|Enables an individual text string to be written for showing in the<br>LCP or to be read via serial communication.|
|[39]|Display text 3|Enables an individual text string to be written for showing in the<br>LCP or to be read via serial communication.|
|[89]|Date and time readout|Shows the current date and time.|
|[748]|PCD feed forward||
|[953]|PROFIBUS warning word|Shows the PROFIBUS communication warnings.|

<span id="page-52"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1005]|Readout transmit error counter|Shows the number of CAN control transmission errors since the<br>last power-up.|
|[1006]|Readout receive error counter|Shows the number of CAN control receipt errors since the last<br>power-up.|
|[1007]|Readout bus off counter|Shows the number of bus off-events since the last power-up.|
|[1013]|Warning parameter|Shows a DeviceNet-specific warning word. One separate bit is<br>assigned to every warning.|
|[1230]|Warning parameter|Shows the EtherNet/IP-specific status word.|
|[1397]|Alert alarm word|Shows the alert alarm word in hex code.|
|[1398]|Alert warning word|Shows the alert warning word in hex code.|
|[1399]|Alert status word|Shows the alert status word in hex code.|
|[1472]|Legacy alarm word|Shows the compatibility alarm word as a hexadecimal value|
|[1473]|Legacy warning word|Shows the compatibility warning word as a hexidecimal value.|
|[1474]|Leg. ext. status word|Shows the compatibility extended status word as a hexidecimal<br>value.|
|[1500]|Operating hours|Shows how many hours the drive has run. The value is saved when<br>the drive is turned off.|
|[1501]|Running hours|Shows the number of running hours of the motor.|
|[1502]|kWh counter|Shows the mains power consumption in kWh.|
|[1580]|Fan running hours|Shows how many hours the external fan has run. The value is<br>saved when the drive is turned off.|
|[1583]|Motor Ud||
|[1584]|Motor Uq||
|[1585]|Motor Id||
|[1586]|Motor Iq||
|[1587]|kWh counter hires|Shows the motor power consumption in kWh as a mean value<br>over 1 hour. Reset the counter in parameter15-06 Reset kWh<br>Counter. Decimal places are reset at power-up.|
|[1600]|Control word|Shows the control word sent from the drive via the serial<br>communication port in hex code.|
|[1601]|Reference [Unit]|Total reference (sum of digital/analog/preset/bus/freeze<br>reference/catch up and slow down) in selected unit.|
|[1602]|Reference %|Total reference (sum of digital/analog/preset/bus/freeze<br>reference/catch up and slow down) in percent.|
|[1603]|Status word|Present status word.|
|[1605]|Main actual value [%]|Shows the 2-byte word sent with the status word to the bus<br>master reporting the main actual value in %.|
|[1606]|Actual position|Actual position in position units selected in parameter17-70<br>Position Unit.|

<span id="page-53"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1607]|Target position||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.0X or newer.|
|||Active target position in position units selected in parameter<br>17-70 Position Unit.|
|[1608]|Position error|Actual position PI error in position units selected in parameter<br>17-70 Position Unit.|
|[1609]|Custom readout|Shows the user-defined readouts as defined in:<br>l<br>Parameter0-30 Custom Readout Unit|
|||l<br>Parameter0-31 Custom Readout Min Value<br>l<br>Parameter0-32 Custom Readout Max Value|
|[1610]|Power [kW]|Actual power consumed by the motor in kW.|
|[1611]|Power [hp]|Actual power consumed by the motor in hp.|
|[1612]|Motor voltage|Voltage supplied to the motor.|
|[1613]|Frequency|Motor frequency, that is, the output frequency from the drive in<br>Hz.|
|[1614]|Motor current|Phase current of the motor measured as effective value.|
|[1615]|Frequency [%]|Motor frequency, that is, the output frequency from the drive in<br>percent.|
|[1616]|Torque [Nm]|Actual motor torque in Nm.|
|[1617]*|Speed [RPM]|Speed in RPM (revolutions per minute), that is, the motor shaft<br>speed in closed loop.|
|[1618]|Motor thermal|Thermal load on the motor calculated by the ETR function.|
|[1619]|Thermistor sensor temperature|Returning the actual temperature on a KTY/Pt1000 thermistor<br>sensor built in the motor.|
|[1620]|Motor angle|Shows the current encoder/resolver angle offset relative to the<br>index position. The value range of 0–65535 corresponds to 0–2 x<br>pi (radians).|
|[1621]|Torque [%] high res.|The value shown is the torque in percent of nominal torque with<br>sign and 0.1% resolution applied to the motor shaft.|
|[1622]|Torque [%]|Present motor load as a percentage of the rated motor torque.|
|[1623]|Motor shaft power [kW]|Shows the power applied to the motor shaft. This is an estimate<br>based on the motor shaft torque and motor speed. The motor<br>speed is estimated unless operating in a speed-closed-loop mode.|
|[1624]|Calibrated stator resistance|Shows the calibrated stator resistance.|
|[1625]|Torque [Nm] high|Shows the torque value with sign applied to the motor shaft.<br>Some motors supply more than 160% torque. Consequently,<br>the minimum value and the maximum value depend on the<br>maximum motor current as well as the motor used. This specific<br>readout has been adapted to the able to show higher values than|
|||the standard readout in parameter16-16 Torque [Nm].|
|[1628]|Angle error|The angle error between the estimated angle and feedback angle.|

![](../../_img/p0053-02.png){width=720px}

<span id="page-54"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1630]|DC link voltage|DC-link voltage in the drive.|
|[1631]|System temp.|Shows the combined (highest) internal system temperature<br>measurement.|
|[1632]|Brake energy /s|Present brake power transferred to an external brake resistor.<br>Stated as an instant value.|
|[1633]|Brake energy average|Brake power transferred to an external brake resistor. The mean<br>power is calculated continuously for the most recent 120 s.|
|[1634]|Heatsink temp.|Present heat sink temperature of the drive. The cutout limit is<br>95 ±5 °C (203 ±9 °F); cutting back in occurs at 70 ±5 °C (158 ±9 °F).|
|[1635]|Inverter thermal|Percentage load of the inverters.|
|[1636]|Inv. nom. current|Nominal current of the inverter.|
|[1637]|Inv. max. current|Maximum current of the inverter.|
|[1638]|SL controller state|State of the event executed by the control.|
|[1639]|Control card temp.|Temperature of the control card.|
|[1642]|Service log counter|Shows the number of logs stored in the Service Log file.|
|[1643]|Timed actions status|See parameter group23-0* Timed Actions.|
|[1644]|Speed error [RPM]|Shows the speed error RPM.|
|[1645]|Motor phase U current|Shows the motor phase U current.|
|[1646]|Motor phase V current|Shows the motor phase V current.|
|[1647]|Motor phase W current|Shows the motor phase W current.|
|[1648]|Speed. ref. after ramp [RPM]|This parameter shows the reference given to the drive after the<br>speed ramp in RPM.|
|[1650]|External reference|Sum of the external reference as a percentage, that is, the sum of<br>analog/pulse/bus.|
|[1651]|Pulse reference|Frequency in Hz connected to the digital inputs (18, 19 or 32, 33).|
|[1652]|Feedback[Unit]|Reference value from programmed digital inputs.|
|[1653]|Digi pot reference|Shows the contribution of the digital potentiometer to the actual<br>reference feedback.|
|[1657]|Feedback [RPM]|Read the actual motor RPM from the feedback source in both<br>closed loop and open loop. Select the feedback source in<br>parameter7-00 Speed PID Feedback Source.|
|[1660]|Digital input|Signal states from the 6 digital terminals (18, 19, 27, 29, 32, and<br>33). There are 16 bits in total, but only 6 of them are used. Input<br>18 corresponds to the far left of the used bits. Signal log=0; Signal<br>high=1.|
|[1661]|Terminal 53 switch setting|Setting of input terminal 53. Current=0; Voltage=1.|
|[1662]|Analog input 53|Actual value at input 53 either as a reference or protection value.|
|[1663]|Terminal 54 switch setting|Setting of input terminal 54. Current=0; Voltage=1.|
|[1664]|Analog input 54|Actual value at input 54 either as reference or protection value.|

<span id="page-55"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1665]|Analog output 42 [mA]|Actual value at output 42 in mA. Use parameter6-50 Terminal 42<br>Outputto select the value to be shown.|
|[1666]|Digital output [bin]|Binary value of all digital outputs.|
|[1667]|Freq. input #29 [Hz]|Actual value of the frequency applied at terminal 29 as an impulse<br>input.|
|[1668]|Freq. input #33 [Hz]|Actual value of the frequency applied at terminal 33 as an impulse<br>input.|
|[1669]|Pulse output #27 [Hz]|Actual value of impulses applied to terminal 27 in digital output<br>mode.|
|[1670]|Pulse output #29 [Hz]|Actual value of impulses applied to terminal 29 in digital output<br>mode.|
|[1671]|Relay output [bin]|Shows the settings of all relays.|
|[1672]|Counter A|Application-dependent (for example, SLC control).|
|[1673]|Counter B|Application-dependent( for example, SLC control).|
|[1674]|Prec. stop counter|Shows the actual value of the counter.|
|[1675]|Analog in X30/11|Actual value at input X30/11 either as reference or protection<br>value.|
|[1676]|Analog in X30/12|Actual value at input X30/12 either as reference or protection<br>value.|
|[1677]|Analog out X30/8 [mA]|Actual value at output X30/8 in mA. Use parameter6-60 Terminal<br>X30/8 Outputto select the value to be shown.|
|[1678]|Analog out X45/1 [mA]|Returns the output value on the terminal.|
|[1679]|Analog out X45/3 [mA]|Returns the output value on the terminal.|
|[1680]|Fieldbus CTW 1|Control word (CTW) received from the bus master.|
|[1681]|Fieldbus sync. REF||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.3X or newer.|
|[1682]|Fieldbus REF 1|Mains reference value sent with control word from the bus master.|
|[1683]|Fielbus pos. REF||
|[1684]|Comm. option STW|Extended fieldbus communication option status word.|
|[1685]|FC port CTW 1|Control word (CTW) received from the bus master.|
|[1686]|FC port REF 1|Status word (STW) sent to the bus master.|
|[1687]|Bus readout alarm/warning|Shows the human-readable alarm and warning numbers in hex<br>code as shown in the alarm log.|
|[1688]|Fieldbus torque FF|Shows the fieldbus torque feed forward.|
|[1689]|Configurable alarm/warning word|Shows the configurable alarm and warning word.|
|[1690]|Alarm word|One or more alarms in a hex code.|
|[1691]|Alarm word 2|One or more alarms in a hex code.|
|[1692]|Warning word|One or more warnings in a hex code.|

![](../../_img/p0055-02.png){width=720px}

<span id="page-56"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1693]|Warning word 2|One or more warnings in a hex code.|
|[1694]|Ext. status word|One or more status conditions in a hex code.|
|[1695]|Ext. status word 2|One or more status conditions in a hex code.|
|[1696]|Maintenance word|The bits reflect the status for the programmed preventive<br>maintenance events in parameter group23-1* Maintenance.|
|[1697]|Alarm word 3|Shows alarm word 3 as a hexadecimal value.|
|[1698]|Warning word 3|Shows warning word 3 as a hexadecimal value.|
|[1699]|Ext. status word||
|[1766]|SSI status||
|[1767]|Raw inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abs. pos. high||
|[1804]|Mech Brake Count|Shows the mechanical brake count as a decimal value.|
|[1820]|Commanded position||
|[1821]|Master position||
|[1823]|Virtual master pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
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
|[1847]|Last warning|Shows the last warning.|
|[1848]|Last warning count|Shows how many times the last warning has been active.|
|[1860]|Digital input 2||
|[1861]|Temp. input X48 max||
|[1864]|Power based speed limit||

![](../../_img/p0056-02.png){width=701px}

<span id="page-57"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1870]|Mains voltage|Shows the mains voltage measurement.|
|[1871]|Mains frequency|Shows the mains frequency measurement.|
|[1872]|Mains imbalance|Shows the maximum measured imbalance for the 3 mains line-to-<br>line measurements.|
|[1873]|Worst inrush|Identifies which active inrush is producing the data shown<br>in parameter18-70 Mains Voltage, parameter18-71 Mains<br>Frequency, parameter18-72 Mains Imbalance, and parameter<br>18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, and so on.|
|[1874]|Inrush mode|The reported mode of each inrush board.<br>Values: 0 = unknown, 1 = inrush, 2 = running.<br>Indexes: 0 = inrush 1, 1 = inrush 2, and so on.|
|[1875]|Rectifier DC volt.|Shows the DC voltage measurement from the rectifier module.|
|[1876]|Mains voltage2|Shows the mains voltage measurement.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[1877]|Mains frequency2|Shows the mains frequency measurement.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[1878]|Mains imbalance2|Shows the maximum measured imbalance for the 3 mains line-to-<br>line measurements.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[1879]|Rectifier DC volt.2|Shows the DC voltage measurement from the rectifier module.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[1890]|Process PID error|Shows the error value in the process PID controller.|
|[1891]|Process PID output|Shows the raw output value from the process PID controller.|
|[1892]|Process PID clamped output|Shows the output value from the process PID controller after<br>reaching a clamp limit.|
|[1893]|Process PID gain scaled output|Shows the output value from the process PID controller after<br>reaching a clamp limit and scaling the resulting value with<br>considerations to the gain.|
|[1899]|Speed PID torque FF. [Nm]|Readout of the total commanded torque feed forward.|
|[2316]|Maintenance text|Showing customized messages for maintenance item and action.|
|[3019]|Wobble delta freq. scaled||
|[3110]|Bypass status word|Shows the status of the bypass as a hexadecimal value.|
|[3111]|Bypass running hours|Shows the number of hours in which the motor has run in bypass<br>mode. The counter can be reset in parameter15-07 Reset Running<br>Hours Counter. The value is saved when the drive is turned off.|

![](../../_img/p0057-02.png){width=720px}

<span id="page-58"></span>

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
|[3440]|Digital inputs|Read out the status of the digital inputs.|
|[3441]|Digital outputs|Read out the status of the digital outputs.|
|[3450]|Actual position|Shows the actual position.|
|[3451]|Commanded position|Set the follower position in UU. Corresponds to the CPOS<br>command.|
|[3452]|Actual master position|Current master position in qc. Corresponds to MAPOS command.|
|[3453]|Slave index position|Last slave index position in UU. Corresponds to IPOS command.|
|[3454]|Master index position|Last master index position in qc. Corresponds to MIPOS command.|
|[3455]|Curve position|Retrieve the follower position that corresponds to the current<br>master position of the curve. Corresponds to CURVEPOS<br>command.|
|[3456]|Track error|Queries the actual position error of the axis in UU (in consideration<br>of the signs). Corresponds to TRACKER command.|
|[3457]|Synchronizing error|Queries the actual synchronization error of the follower. This is the<br>distance between the actual master position (converted with drive<br>factor and offset) and the actual position of the follower. The result|
|||is shown in UU.|
|[3458]|Actual velocity|The actual velocity in UU/s. Corresponds to AVEL command.|

<span id="page-59"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3459]|Actual master velocity|The actual velocity master in qc/s. Corresponds to MAVEL<br>command.|
|[3460]|Synchronizing status|Flag to query synchronization status. Corresponds to SYNCSTAT<br>command.|
|[3461]|Axis status||
|[3462]|Program status||
|[3464]|MCO 302 status||
|[3465]|MCO 302 control||
|[3466]|SPI error counter||
|[3470]|MCO alarm word 1||
|[3471]|MCO alarm word 2||
|[4027]|Back EMF voltage||
|[4029]|B-EMF protection log readout|To log events when B-EMF protection is disabled. This is a readout<br>parameter to retrieve the data at a later point.|
|[4235]|S-CRC value||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 49.1X or newer.|
|[4280]|Safe option status||
|[4281]|Safe option status 2||
|[4282]|Safe control word||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 49.1X or newer.|
|[4283]|Safe status word||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 49.1X or newer.|
|[4285]|Active safe func.||
|[4286]|Safe option info||
|[4427]|Estimated D-axis inductance (Ld)|When[5] 1st start check motoror[6] Every st. check motoris<br>selected in parameter1-47 Torque Calibration, the last estimated<br>Ld is shown.|
|[4429]|Estimated back EMF at 1000 RPM|When[5] 1st start check motoror[6] Every st. check motoris<br>selected in parameter1-47 Torque Calibration, the last estimated<br>Back EMF at 1000 RPM is shown.|
|[4521]|Status||
|[4522]|Progress||
|[4523]|Baseline failure||
|[4589]|Cavitation [%]||
|[4590]|Stator [%]||
|[4591]|Load [%]||

![](../../_img/p0059-02.png){width=720px}

<span id="page-60"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[4916]|Baseline progress||

## 0-21 Display Line 1.2 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, center position.

## 0-22 Display Line 1.3 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, right position.

## 0-23 Display Line 2 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 2.

## 0-24 Display Line 3 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 3.

## 0-25 My Personal Menu

|**Default value:**|Size related|**Parameter type:**|Array [50]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Define up to 50 parameters to appear in the _Q1 Personal Menu_ , accessible via the [ _Quick Menu_ ] key on the LCP. The parameters are shown in the _Q1 Personal Menu_ in the order they are programmed into this array parameter. Delete parameters by setting the value to 0000. For example, this can be used to provide quick, simple access to just 1 or up to 50 parameters, which require changing on a regular basis (for example, for plant maintenance reasons) or by an OEM to enable simple commissioning of their equipment.
