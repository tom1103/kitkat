# 6.11 Parameter Group 9- PROFIBUS

### 9-00 Setpoint

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter receives cyclic references from a master class 2. If the control priority is set to master class 2, the reference for the drive is taken from this parameter, whereas the cyclic reference is ignored.

### 9-07 Actual Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter delivers the MAV for a master class 2. The parameter is valid if the control priority is set to master class 2.

### 9-15 PCD Write Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the parameters to be assigned to PCD 3–10 of the telegrams. The number of available PCDs depends on the telegram type. Values in PCD 3–10 are written to the selected parameters as data. For standard PROFIBUS telegrams, see parameter 9-22 Telegram Selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[109]</td><td>Mode of operation</td><td></td></tr>
<tr><td>[302]</td><td>Minimum reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum reference</td><td></td></tr>
<tr><td>[311]</td><td>Jog speed [Hz]</td><td></td></tr>
<tr><td>[312]</td><td>Catch up/slow down value</td><td></td></tr>
<tr><td>[319]</td><td>Jog speed [RPM]</td><td></td></tr>
<tr><td>[321]</td><td>Touch target</td><td></td></tr>
</table>
</div>

![](../_img/p0347-16.png){width=720px}

<span id="page-348"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[322]</td><td>Master scale numerator</td><td></td></tr>
<tr><td>[323]</td><td>Master scale denominator</td><td></td></tr>
<tr><td>[326]</td><td>Master Offset</td><td></td></tr>
<tr><td>[328]</td><td>Master offset speed ref</td><td></td></tr>
<tr><td>[330]</td><td>Min. speed ramp time</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 ramp up time</td><td></td></tr>
<tr><td>[342]</td><td>Ramp 1 ramp down time</td><td></td></tr>
<tr><td>[351]</td><td>Ramp 2 ramp up time</td><td></td></tr>
<tr><td>[352]</td><td>Ramp 2 ramp down time</td><td></td></tr>
<tr><td>[361]</td><td>Ramp 3 ramp up time</td><td></td></tr>
<tr><td>[362]</td><td>Ramp 3 ramp down time</td><td></td></tr>
<tr><td>[380]</td><td>Jog/homing ramp time jog ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Quick stop ramp time</td><td></td></tr>
<tr><td>[411]</td><td>Motor speed low limit [RPM]</td><td></td></tr>
<tr><td>[412]</td><td>Motor speed low limit [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Motor speed high limit [RPM]</td><td></td></tr>
<tr><td>[414]</td><td>Motor speed high limit [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Torque limit motor mode</td><td></td></tr>
<tr><td>[417]</td><td>Torque limit generator mode</td><td></td></tr>
<tr><td>[482]</td><td>Power limit motor mode</td><td></td></tr>
<tr><td>[483]</td><td>Power limit generator mode</td><td></td></tr>
<tr><td>[491]</td><td>Positive speed limit [RPM]</td><td></td></tr>
<tr><td>[492]</td><td>Positive speed limit [Hz]</td><td></td></tr>
<tr><td>[493]</td><td>Negative speed limit [RPM]</td><td></td></tr>
<tr><td>[494]</td><td>Negative speed limit [Hz]</td><td></td></tr>
<tr><td>[495]</td><td>Positive torque limit</td><td></td></tr>
<tr><td>[496]</td><td>Negative torque limit</td><td></td></tr>
<tr><td>[553]</td><td>Term. 29 high ref./feedb. value</td><td></td></tr>
<tr><td>[558]</td><td>Term. 33 high ref./feedb. value</td><td></td></tr>
<tr><td>[590]</td><td>Digital &amp; relay bus control</td><td></td></tr>
<tr><td>[593]</td><td>Pulse out #27 bus control</td><td></td></tr>
<tr><td>[595]</td><td>Pulse out #29 bus control</td><td></td></tr>
<tr><td>[597]</td><td>Pulse out #30/6 bus control</td><td></td></tr>
<tr><td>[615]</td><td>Terminal 53 high ref./feedb. value</td><td></td></tr>
<tr><td>[625]</td><td>Terminal 54 high ref./feedb. value</td><td></td></tr>
<tr><td>[653]</td><td>Term 42 output bus ctrl</td><td></td></tr>
<tr><td>[663]</td><td>Terminal X30/8 bus control</td><td></td></tr>
</table>
</div>

<span id="page-349"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[673]</td><td>Terminal X45/1 bus control</td><td></td></tr>
<tr><td>[683]</td><td>Terminal X45/3 bus control</td><td></td></tr>
<tr><td>[702]</td><td>Speed PID proportional gain</td><td></td></tr>
<tr><td>[703]</td><td>Speed PID integral time</td><td></td></tr>
<tr><td>[708]</td><td>Speed PID feed forward factor</td><td></td></tr>
<tr><td>[748]</td><td>PCD feed forward</td><td></td></tr>
<tr><td>[890]</td><td>Bus jog 1 speed</td><td></td></tr>
<tr><td>[891]</td><td>Bus jog 2 speed</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td></td></tr>
<tr><td>[1681]</td><td>Fieldbus sync. REF</td><td></td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1683]</td><td>Fieldbus pos. REF</td><td></td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td></td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td></td></tr>
<tr><td>[1688]</td><td>Fieldbus torque FF.</td><td></td></tr>
<tr><td>[1728]</td><td>SSI status bits</td><td></td></tr>
<tr><td>[1740]</td><td>Fieldbus sync. delta</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X and newer.</td></tr>
<tr><td>[1741]</td><td>Fieldbus profile velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X and newer.</td></tr>
<tr><td>[1742]</td><td>Fieldbus velocity FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X and newer.</td></tr>
<tr><td>[1743]</td><td>Fieldbus acceleration FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X and newer.</td></tr>
<tr><td>[1744]</td><td>Fieldbus target velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X and newer.</td></tr>
<tr><td>[1782]</td><td>Home position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X and newer.</td></tr>
<tr><td>[1783]</td><td>Homing speed</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X and newer.</td></tr>
</table>
</div>

![](../_img/p0349-02.png){width=720px}

<span id="page-350"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1788]|Master home position|NOTE: <br>version 48.4|
|[1797]|Number of CAM cycles||

NOTE: This option is only available in FC 302 with IMC software version 48.4X and newer.

NOTE: This option is only available in FC 302 with IMC software version 48.96 and newer.

### 9-16 PCD Read Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the parameters to be assigned to PCD 3–10 of the telegrams. The number of available PCDs depends on the telegram type. Values in PCD 3–10 are written to the selected parameters as data. For standard PROFIBUS telegrams, see parameter 9-22 Telegram Selection.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1472]</td><td>Legacy alarm word</td><td></td></tr>
<tr><td>[1473]</td><td>Legacy warning word</td><td></td></tr>
<tr><td>[1474]</td><td>Leg. ext. status word</td><td></td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td></td></tr>
<tr><td>[1501]</td><td>Running hours</td><td></td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td></td></tr>
<tr><td>[1583]</td><td>Motor Ud</td><td>View the motor voltage on the d-axis. The value is a calculated value used for controlling the motor.</td></tr>
<tr><td>[1584]</td><td>Motor Uq</td><td>View the motor voltage on the q-axis. The value is a calculated value used for controlling the motor.</td></tr>
<tr><td>[1585]</td><td>Motor Id</td><td>View the motor d-axis current measured as a mean value, IRMS.</td></tr>
<tr><td>[1586]</td><td>Motor Iq</td><td>View the motor q-axis current measured as a mean value, IRMS.</td></tr>
<tr><td>[1600]</td><td>Control word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference %</td><td></td></tr>
<tr><td>[1603]</td><td>Status word</td><td></td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td></td></tr>
</table>
</div>

![](../_img/p0350-08.png){width=701px}

<span id="page-351"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1606]</td><td>Actual position</td><td></td></tr>
<tr><td>[1607]</td><td>Target position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[1608]</td><td>Position error</td><td></td></tr>
<tr><td>[1609]</td><td>Custom readout</td><td></td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td></td></tr>
<tr><td>[1612]</td><td>Motor voltage</td><td></td></tr>
<tr><td>[1613]</td><td>Frequency</td><td></td></tr>
<tr><td>[1614]</td><td>Motor current</td><td></td></tr>
<tr><td>[1615]</td><td>Frequency [%]</td><td></td></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Speed [RPM]</td><td></td></tr>
<tr><td>[1618]</td><td>Motor thermal</td><td></td></tr>
<tr><td>[1619]</td><td>Thermistor sensor temperature</td><td></td></tr>
<tr><td>[1620]</td><td>Motor angle</td><td></td></tr>
<tr><td>[1621]</td><td>Torque [%] high res.</td><td></td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td></td></tr>
<tr><td>[1623]</td><td>Motor shaft power [kW]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td></td></tr>
<tr><td>[1625]</td><td>Torque [Nm] high</td><td></td></tr>
<tr><td>[1628]</td><td>Angle error</td><td></td></tr>
<tr><td>[1630]</td><td>DC link voltage</td><td></td></tr>
<tr><td>[1632]</td><td>Brake energy /s</td><td></td></tr>
<tr><td>[1633]</td><td>Brake energy average</td><td></td></tr>
<tr><td>[1634]</td><td>Heatsink temp.</td><td></td></tr>
<tr><td>[1635]</td><td>Inverter thermal</td><td></td></tr>
<tr><td>[1638]</td><td>SL controller state</td><td></td></tr>
<tr><td>[1639]</td><td>Control card temp.</td><td></td></tr>
<tr><td>[1642]</td><td>Service log counter</td><td></td></tr>
<tr><td>[1644]</td><td>Speed error [RPM]</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td></td></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>External reference</td><td></td></tr>
</table>
</div>

![](../_img/p0351-02.png){width=720px}

<span id="page-352"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1651]</td><td>Pulse reference</td><td></td></tr>
<tr><td>[1652]</td><td>Feedback[Unit]</td><td></td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td></td></tr>
<tr><td>[1657]</td><td>Feedback [RPM]</td><td></td></tr>
<tr><td>[1660]</td><td>Digital input</td><td></td></tr>
<tr><td>[1661]</td><td>Terminal 53 switch setting</td><td></td></tr>
<tr><td>[1662]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[1663]</td><td>Terminal 54 switch setting</td><td></td></tr>
<tr><td>[1664]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[1665]</td><td>Analog output 42 [mA]</td><td></td></tr>
<tr><td>[1666]</td><td>Digital output [bin]</td><td></td></tr>
<tr><td>[1667]</td><td>Freq. input #29 [Hz]</td><td></td></tr>
<tr><td>[1668]</td><td>Freq. input #33 [Hz]</td><td></td></tr>
<tr><td>[1669]</td><td>Pulse output #27 [Hz]</td><td></td></tr>
<tr><td>[1670]</td><td>Pulse output #29 [Hz]</td><td></td></tr>
<tr><td>[1671]</td><td>Relay output [bin]</td><td></td></tr>
<tr><td>[1672]</td><td>Counter A</td><td></td></tr>
<tr><td>[1673]</td><td>Counter B</td><td></td></tr>
<tr><td>[1674]</td><td>Prec. stop counter</td><td></td></tr>
<tr><td>[1675]</td><td>Analog in X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td></td></tr>
<tr><td>[1678]</td><td>Analog out X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Analog out X45/3 [mA]</td><td></td></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td></td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1692]</td><td>Warning word</td><td></td></tr>
<tr><td>[1693]</td><td>Warning word 2</td><td></td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td></td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td></td></tr>
<tr><td>[1696]</td><td>Maintenance word</td><td></td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td></td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1699]</td><td>Ext. status word 3</td><td></td></tr>
</table>
</div>

<span id="page-353"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1728]</td><td>SSI status bits</td><td></td></tr>
<tr><td>[1766]</td><td>SSI status</td><td></td></tr>
<tr><td>[1767]</td><td>Raw inc. quad counter</td><td></td></tr>
<tr><td>[1768]</td><td>Raw abs. pos. low</td><td></td></tr>
<tr><td>[1769]</td><td>Raw abs. pos. high</td><td></td></tr>
<tr><td>[1804]</td><td>Mech brake count</td><td></td></tr>
<tr><td>[1820]</td><td>Commanded position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1821]</td><td>Master position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1823]</td><td>Virtual master pos.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1824]</td><td>Marker pos. offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[1825]</td><td>Latched actual pos.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[1826]</td><td>Actual velocity [pu/s]</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[1827]</td><td>Safe opt. est. speed</td><td></td></tr>
<tr><td>[1828]</td><td>Safe opt. meas. speed</td><td></td></tr>
<tr><td>[1829]</td><td>Safe opt. speed error</td><td></td></tr>
<tr><td>[1836]</td><td>Analog input X48/2 [mA]</td><td></td></tr>
<tr><td>[1837]</td><td>Temp. input X48/4</td><td></td></tr>
<tr><td>[1838]</td><td>Temp. input X48/7</td><td></td></tr>
<tr><td>[1839]</td><td>Temp. input X48/10</td><td></td></tr>
<tr><td>[1840]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Analog input X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 digital output [bin]</td><td></td></tr>
</table>
</div>

![](../_img/p0353-02.png){width=720px}

<span id="page-354"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1847]</td><td>Last warning</td><td></td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1861]</td><td>Temp. input X48 max</td><td></td></tr>
<tr><td>[1864]</td><td>Power based speed limit</td><td></td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[1889]</td><td>Mode of operation display</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1898]</td><td>Expected time to ramp down</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[1899]</td><td>Speed PID torque FF. [Nm]</td><td></td></tr>
</table>
</div>

### 9-18 Node Address

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>126</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 126</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the station address in this parameter or, alternatively, in the hardware switch. To adjust the station address in this parameter, set the hardware switch to 126 or 127 (that is all switches set to ON). Otherwise, this parameter shows the actual setting of the switch.

### 9-19 Drive Unit System Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

For PROFINET, select which profile to be used with standard telegrams and drive-specific telegrams.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>PROFIDRIVE/FC telegrams</td><td></td></tr>
<tr><td>[2]</td><td>FCD302</td><td></td></tr>
<tr><td>[1034]</td><td>Danfoss FC series</td><td></td></tr>
<tr><td>[1035]</td><td>FCD302</td><td></td></tr>
<tr><td>[1687]</td><td>FID2000</td><td></td></tr>
<tr><td>[15008]</td><td>VIK-NAMUR</td><td></td></tr>
</table>
</div>

<span id="page-355"></span>

### 9-22 Telegram Selection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[100] None</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select a standard PROFIBUS telegram configuration for the drive as an alternative to the freely configurable telegrams in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]</td><td>Standard telegram 1</td><td></td></tr>
<tr><td>[20]</td><td>Standard telegram 20</td><td></td></tr>
<tr><td>[100]*</td><td>None</td><td></td></tr>
<tr><td>[101]</td><td>PPO 1</td><td></td></tr>
<tr><td>[102]</td><td>PPO 2</td><td></td></tr>
<tr><td>[103]</td><td>PPO 3</td><td></td></tr>
<tr><td>[104]</td><td>PPO 4</td><td></td></tr>
<tr><td>[105]</td><td>PPO 5</td><td></td></tr>
<tr><td>[106]</td><td>PPO 6</td><td></td></tr>
<tr><td>[107]</td><td>PPO 7</td><td></td></tr>
<tr><td>[108]</td><td>PPO 8</td><td></td></tr>
<tr><td>[109]</td><td>PPO 9</td><td></td></tr>
</table>
</div>

### 9-23 Parameters for Signals

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Readout, Array [1000]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter contains a list of signals available for selection in parameter 9-15 PCD Write Configuration and parameter 9-16 PCD Read Configuration.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[109]</td><td>Mode of operation</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[302]</td><td>Minimum reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum reference</td><td></td></tr>
<tr><td>[311]</td><td>Jog speed [Hz]</td><td></td></tr>
<tr><td>[312]</td><td>Catch up/slow down value</td><td></td></tr>
<tr><td>[319]</td><td>Jog speed [RPM]</td><td></td></tr>
</table>
</div>

![](../_img/p0355-09.png){width=720px}

<span id="page-356"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[321]</td><td>Touch target</td><td></td></tr>
<tr><td>[322]</td><td>Master scale numerator</td><td></td></tr>
<tr><td>[323]</td><td>Master scale denominator</td><td></td></tr>
<tr><td>[326]</td><td>Master Offset</td><td></td></tr>
<tr><td>[328]</td><td>Master offset speed ref</td><td></td></tr>
<tr><td>[330]</td><td>Mn. speed ramp time</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 ramp up time</td><td></td></tr>
<tr><td>[342]</td><td>Ramp 1 ramp down time</td><td></td></tr>
<tr><td>[351]</td><td>Ramp 2 ramp up time</td><td></td></tr>
<tr><td>[352]</td><td>Ramp 2 ramp down time</td><td></td></tr>
<tr><td>[361]</td><td>Ramp 3 ramp up time</td><td></td></tr>
<tr><td>[362]</td><td>Ramp 3 ramp down time</td><td></td></tr>
<tr><td>[380]</td><td>Jog/homing ramp time jog ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Quick stop ramp time</td><td></td></tr>
<tr><td>[411]</td><td>Motor speed low limit [RPM]</td><td></td></tr>
<tr><td>[412]</td><td>Motor speed low limit [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Motor speed high limit [RPM]</td><td></td></tr>
<tr><td>[414]</td><td>Motor speed high limit [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Torque limit motor mode</td><td></td></tr>
<tr><td>[417]</td><td>Torque limit generator mode</td><td></td></tr>
<tr><td>[482]</td><td>Power limit motor mode</td><td></td></tr>
<tr><td>[483]</td><td>Power limit generator mode</td><td></td></tr>
<tr><td>[491]</td><td>Positive speed limit [RPM]</td><td></td></tr>
<tr><td>[492]</td><td>Positive speed limit [Hz]</td><td></td></tr>
<tr><td>[493]</td><td>Negative speed limit [RPM]</td><td></td></tr>
<tr><td>[494]</td><td>Negative speed limit [Hz]</td><td></td></tr>
<tr><td>[495]</td><td>Positive torque limit</td><td></td></tr>
<tr><td>[496]</td><td>Negative torque limit</td><td></td></tr>
<tr><td>[553]</td><td>Term. 29 high ref./feedb. value</td><td></td></tr>
<tr><td>[558]</td><td>Term. 33 high ref./feedb. value</td><td></td></tr>
<tr><td>[590]</td><td>Digital &amp; relay bus control</td><td></td></tr>
<tr><td>[593]</td><td>Pulse out #27 bus control</td><td></td></tr>
<tr><td>[595]</td><td>Pulse out #29 bus control</td><td></td></tr>
<tr><td>[597]</td><td>Pulse out #30/6 bus control</td><td></td></tr>
<tr><td>[615]</td><td>Terminal 53 high ref./feedb. value</td><td></td></tr>
<tr><td>[625]</td><td>Terminal 54 high ref./feedb. value</td><td></td></tr>
<tr><td>[653]</td><td>Term 42 output bus ctrl</td><td></td></tr>
</table>
</div>

<span id="page-357"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[663]</td><td>Terminal X30/8 bus control</td><td></td></tr>
<tr><td>[673]</td><td>Terminal X45/1 bus control</td><td></td></tr>
<tr><td>[683]</td><td>Terminal X45/3 bus control</td><td></td></tr>
<tr><td>[702]</td><td>Speed PID proportional gain</td><td></td></tr>
<tr><td>[703]</td><td>Speed PID integral time</td><td></td></tr>
<tr><td>[708]</td><td>Speed PID feed forward factor</td><td></td></tr>
<tr><td>[748]</td><td>PCD feed forward</td><td></td></tr>
<tr><td>[890]</td><td>Bus jog 1 speed</td><td></td></tr>
<tr><td>[891]</td><td>Bus jog 2 speed</td><td></td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1472]</td><td>Legacy alarm word</td><td></td></tr>
<tr><td>[1473]</td><td>Legacy warning word</td><td></td></tr>
<tr><td>[1474]</td><td>Leg. ext. status word</td><td></td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td></td></tr>
<tr><td>[1501]</td><td>Running hours</td><td></td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td></td></tr>
<tr><td>[1583]</td><td>Motor Ud</td><td>View the motor voltage on the d-axis. The value is a calculated value used for controlling the motor.</td></tr>
<tr><td>[1584]</td><td>Motor Uq</td><td>View the motor voltage on the q-axis. The value is a calculated value used for controlling the motor.</td></tr>
<tr><td>[1585]</td><td>Motor Id</td><td>View the motor d-axis current measured as a mean value, IRMS.</td></tr>
<tr><td>[1586]</td><td>Motor Iq</td><td>View the motor q-axis current measured as a mean value, IRMS.</td></tr>
<tr><td>[1600]</td><td>Control word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference %</td><td></td></tr>
<tr><td>[1603]</td><td>Status word</td><td></td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td></td></tr>
<tr><td>[1606]</td><td>Actual position</td><td></td></tr>
<tr><td>[1607]</td><td>Target position</td><td></td></tr>
<tr><td>[1608]</td><td>Position error</td><td></td></tr>
<tr><td>[1609]</td><td>Custom readout</td><td></td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td></td></tr>
<tr><td>[1612]</td><td>Motor voltage</td><td></td></tr>
</table>
</div>

![](../_img/p0357-02.png){width=720px}

<span id="page-358"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1613]</td><td>Frequency</td><td></td></tr>
<tr><td>[1614]</td><td>Motor current</td><td></td></tr>
<tr><td>[1615]</td><td>Frequency [%]</td><td></td></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Speed [RPM]</td><td></td></tr>
<tr><td>[1618]</td><td>Motor thermal</td><td></td></tr>
<tr><td>[1619]</td><td>Thermistor sensor temperature</td><td></td></tr>
<tr><td>[1620]</td><td>Motor angle</td><td></td></tr>
<tr><td>[1621]</td><td>Torque [%] high res.</td><td></td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td></td></tr>
<tr><td>[1623]</td><td>Motor shaft power [kW]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td></td></tr>
<tr><td>[1625]</td><td>Torque [Nm] high</td><td></td></tr>
<tr><td>[1628]</td><td>Angle error</td><td></td></tr>
<tr><td>[1630]</td><td>DC link voltage</td><td></td></tr>
<tr><td>[1632]</td><td>Brake energy /s</td><td></td></tr>
<tr><td>[1633]</td><td>Brake energy average</td><td></td></tr>
<tr><td>[1634]</td><td>Heatsink temp.</td><td></td></tr>
<tr><td>[1635]</td><td>Inverter thermal</td><td></td></tr>
<tr><td>[1638]</td><td>SL controller state</td><td></td></tr>
<tr><td>[1639]</td><td>Control card temp.</td><td></td></tr>
<tr><td>[1642]</td><td>Service log counter</td><td></td></tr>
<tr><td>[1644]</td><td>Speed error [RPM]</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td></td></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>External reference</td><td></td></tr>
<tr><td>[1651]</td><td>Pulse reference</td><td></td></tr>
<tr><td>[1652]</td><td>Feedback[unit]</td><td></td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td></td></tr>
<tr><td>[1657]</td><td>Feedback [RPM]</td><td></td></tr>
<tr><td>[1660]</td><td>Digital input</td><td></td></tr>
<tr><td>[1661]</td><td>Terminal 53 switch setting</td><td></td></tr>
<tr><td>[1662]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[1663]</td><td>Terminal 54 switch setting</td><td></td></tr>
<tr><td>[1664]</td><td>Analog input 54</td><td></td></tr>
</table>
</div>

<span id="page-359"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1665]</td><td>Analog output 42 [mA]</td><td></td></tr>
<tr><td>[1666]</td><td>Digital output [bin]</td><td></td></tr>
<tr><td>[1667]</td><td>Freq. input #29 [Hz]</td><td></td></tr>
<tr><td>[1668]</td><td>Freq. input #33 [Hz]</td><td></td></tr>
<tr><td>[1669]</td><td>Pulse output #27 [Hz]</td><td></td></tr>
<tr><td>[1670]</td><td>Pulse output #29 [Hz]</td><td></td></tr>
<tr><td>[1671]</td><td>Relay output [bin]</td><td></td></tr>
<tr><td>[1672]</td><td>Counter A</td><td></td></tr>
<tr><td>[1673]</td><td>Counter B</td><td></td></tr>
<tr><td>[1674]</td><td>Prec. stop counter</td><td></td></tr>
<tr><td>[1675]</td><td>Analog in X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td></td></tr>
<tr><td>[1678]</td><td>Analog out X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Analog out X45/3 [mA]</td><td></td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td></td></tr>
<tr><td>[1681]</td><td>Fieldbus sync. REF</td><td></td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1683]</td><td>Fieldbus pos. REF</td><td></td></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td></td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td></td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1688]</td><td>Fieldbus torque FF.</td><td></td></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td></td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1692]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1693]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td></td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td></td></tr>
<tr><td>[1696]</td><td>Maintenance word</td><td></td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td></td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1699]</td><td>Ext. status word 3</td><td></td></tr>
<tr><td>[1728]</td><td>SSI status bits</td><td></td></tr>
</table>
</div>

<span id="page-360"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1740]</td><td>Fieldbus sync. delta</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[1741]</td><td>Fieldbus profile velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1742]</td><td>Fieldbus velocity FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1743]</td><td>Fieldbus acceleration FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1744]</td><td>Fieldbus target velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1766]</td><td>SSI status</td><td></td></tr>
<tr><td>[1767]</td><td>Raw. inc. quad counter</td><td></td></tr>
<tr><td>[1768]</td><td>Raw abs. pos. low</td><td></td></tr>
<tr><td>[1769]</td><td>Raw abl. pos. high</td><td></td></tr>
<tr><td>[1782]</td><td>Home position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
<tr><td>[1783]</td><td>Homing speed</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1788]</td><td>Master home position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1797]</td><td>Number of CAM cycles</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.6X or newer.</td></tr>
<tr><td>[1804]</td><td>Mech brake count</td><td></td></tr>
<tr><td>[1820]</td><td>Commanded position</td><td></td></tr>
<tr><td>[1821]</td><td>Master position</td><td></td></tr>
<tr><td>[1823]</td><td>Virtual master pos.</td><td></td></tr>
<tr><td>[1824]</td><td>Master pos. offset</td><td></td></tr>
<tr><td>[1825]</td><td>Latched actual pos.</td><td></td></tr>
<tr><td>[1826]</td><td>Actual velocity [pu/s]</td><td></td></tr>
<tr><td>[1827]</td><td>Safe opt. est. speed</td><td></td></tr>
</table>
</div>

![](../_img/p0360-02.png){width=701px}

<span id="page-361"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1828]</td><td>Safe opt. meas. speed</td><td></td></tr>
<tr><td>[1829]</td><td>Safe opt. speed error</td><td></td></tr>
<tr><td>[1836]</td><td>Analog input X48/2[mA]</td><td></td></tr>
<tr><td>[1837]</td><td>Temp. input X48/4</td><td></td></tr>
<tr><td>[1838]</td><td>Temp. input X48/7</td><td></td></tr>
<tr><td>[1839]</td><td>Temp. input X48/10</td><td></td></tr>
<tr><td>[1840]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Analog out X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 Digital output [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>Last warning</td><td></td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1861]</td><td>Temp. input X48 max</td><td></td></tr>
<tr><td>[1864]</td><td>Power based speed limit</td><td></td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[1889]</td><td>Mode of operation display</td><td></td></tr>
<tr><td>[1898]</td><td>Expected time to ramp down</td><td></td></tr>
<tr><td>[1899]</td><td>Speed PID torque FF. [Nm]</td><td></td></tr>
<tr><td>[2470]</td><td>Min. ref. change</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[2471]</td><td>Rope length</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[2472]</td><td>Period of swing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[2473]</td><td>Max speed change per swing</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[3310]</td><td>Sync factor master</td><td></td></tr>
<tr><td>[3311]</td><td>Sync factor slave</td><td></td></tr>
</table>
</div>

![](../_img/p0361-02.png){width=720px}

<span id="page-362"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3401]</td><td>PCD 1 write to MCO</td><td></td></tr>
<tr><td>[3402]</td><td>PCD 2 write to MCO</td><td></td></tr>
<tr><td>[3403]</td><td>PCD 3 write to MCO</td><td></td></tr>
<tr><td>[3404]</td><td>PCD 4 write to MCO</td><td></td></tr>
<tr><td>[3405]</td><td>PCD 5 write to MCO</td><td></td></tr>
<tr><td>[3406]</td><td>PCD 6 write to MCO</td><td></td></tr>
<tr><td>[3407]</td><td>PCD 7 write to MCO</td><td></td></tr>
<tr><td>[3408]</td><td>PCD 8 write to MCO</td><td></td></tr>
<tr><td>[3409]</td><td>PCD 9 write to MCO</td><td></td></tr>
<tr><td>[3410]</td><td>PCD 10 write to MCO</td><td></td></tr>
<tr><td>[3421]</td><td>PCD 1 read from MCO</td><td></td></tr>
<tr><td>[3422]</td><td>PCD 2 read from MCO</td><td></td></tr>
<tr><td>[3423]</td><td>PCD 3 read from MCO</td><td></td></tr>
<tr><td>[3424]</td><td>PCD 4 read from MCO</td><td></td></tr>
<tr><td>[3425]</td><td>PCD 5 read from MCO</td><td></td></tr>
<tr><td>[3426]</td><td>PCD 6 read from MCO</td><td></td></tr>
<tr><td>[3427]</td><td>PCD 7 read from MCO</td><td></td></tr>
<tr><td>[3428]</td><td>PCD 8 read from MCO</td><td></td></tr>
<tr><td>[3429]</td><td>PCD 9 read from MCO</td><td></td></tr>
<tr><td>[3430]</td><td>PCD 10 read from MCO</td><td></td></tr>
<tr><td>[3440]</td><td>Digital inputs</td><td></td></tr>
<tr><td>[3441]</td><td>Digital outputs</td><td></td></tr>
<tr><td>[3450]</td><td>Actual position</td><td></td></tr>
<tr><td>[3451]</td><td>Commanded position</td><td></td></tr>
<tr><td>[3452]</td><td>Actual master position</td><td></td></tr>
<tr><td>[3453]</td><td>Slave index position</td><td></td></tr>
<tr><td>[3454]</td><td>Master index position</td><td></td></tr>
<tr><td>[3455]</td><td>Curve position</td><td></td></tr>
<tr><td>[3456]</td><td>Track error</td><td></td></tr>
<tr><td>[3457]</td><td>Synchronizing error</td><td></td></tr>
<tr><td>[3458]</td><td>Actual velocity</td><td></td></tr>
<tr><td>[3459]</td><td>Actual master velocity</td><td></td></tr>
<tr><td>[3460]</td><td>Synchronizing status</td><td></td></tr>
<tr><td>[3461]</td><td>Axis status</td><td></td></tr>
<tr><td>[3462]</td><td>Program status</td><td></td></tr>
<tr><td>[3464]</td><td>MCO 302 status</td><td></td></tr>
<tr><td>[3465]</td><td>MCO 303 control</td><td></td></tr>
</table>
</div>

<span id="page-363"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3466]</td><td>SPI error counter</td><td></td></tr>
<tr><td>[3470]</td><td>MCO alarm word 1</td><td></td></tr>
<tr><td>[3471]</td><td>MCO alarm word 2</td><td></td></tr>
<tr><td>[3644]</td><td>Terminal X49/7 bus control</td><td></td></tr>
<tr><td>[3654]</td><td>Terminal X49/9 bus control</td><td></td></tr>
<tr><td>[3664]</td><td>Terminal X49/11 bus control</td><td></td></tr>
<tr><td>[4027]</td><td>Back EMF voltage</td><td></td></tr>
<tr><td>[4029]</td><td>B-EMF protection log readout</td><td></td></tr>
<tr><td>[4030]</td><td>Acc. delta speed</td><td></td></tr>
<tr><td>[4031]</td><td>Acc. delta time</td><td></td></tr>
<tr><td>[4032]</td><td>Dec. delta speed</td><td></td></tr>
<tr><td>[4033]</td><td>Dec. delta time</td><td></td></tr>
<tr><td>[4034]</td><td>Error code</td><td></td></tr>
<tr><td>[4035]</td><td>DS402 Qstop</td><td></td></tr>
<tr><td>[4036]</td><td>DS402 current actual</td><td></td></tr>
<tr><td>[4037]</td><td>Motor current</td><td></td></tr>
<tr><td>[4038]</td><td>Motor power</td><td></td></tr>
<tr><td>[4039]</td><td>Motor torque</td><td></td></tr>
<tr><td>[4280]</td><td>Safe option status</td><td></td></tr>
<tr><td>[4281]</td><td>Safe option status 2</td><td></td></tr>
<tr><td>[4282]</td><td>Safe control word</td><td></td></tr>
<tr><td>[4283]</td><td>Safe status word</td><td></td></tr>
<tr><td>[4285]</td><td>Active safe func.</td><td></td></tr>
<tr><td>[4287]</td><td>Time until manual test</td><td></td></tr>
<tr><td>[4520]</td><td>Type</td><td></td></tr>
<tr><td>[4521]</td><td>Status</td><td></td></tr>
<tr><td>[4523]</td><td>Baseline failure</td><td></td></tr>
<tr><td>[4589]</td><td>Cavitation [%]</td><td></td></tr>
<tr><td>[4590]</td><td>Stator [%]</td><td></td></tr>
<tr><td>[4591]</td><td>Load [%]</td><td></td></tr>
<tr><td>[4592]</td><td>Sensor 1 [%]</td><td></td></tr>
<tr><td>[4593]</td><td>Sensor 1 [unit]</td><td></td></tr>
<tr><td>[4594]</td><td>Sensor 2 [%]</td><td></td></tr>
<tr><td>[4595]</td><td>Sensor 3 [unit]</td><td></td></tr>
<tr><td>[4596]</td><td>Sensor 3 [%]</td><td></td></tr>
<tr><td>[4597]</td><td>Sensor 3 [unit]</td><td></td></tr>
<tr><td>[4598]</td><td>Sensor 4 [%]</td><td></td></tr>
</table>
</div>

<span id="page-364"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4599]</td><td>Sensor 4 [unit]</td><td></td></tr>
<tr><td>[4901]</td><td>Autonomous status</td><td></td></tr>
<tr><td>[4902]</td><td>Autonomous capacitance value</td><td></td></tr>
<tr><td>[4911]</td><td>Baseline status</td><td></td></tr>
</table>
</div>

### 9-27 Parameter Edit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Parameters can be edited via:

- PROFIBUS

- The standard RS-485 interface

- The LCP

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

### 9-28 Process Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enable cyclic master</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Process control (setting of control word, speed reference, and process data) is possible via either PROFIBUS or standard fieldbus, but not both simultaneously. Local control is always possible via the LCP. Control via process control is possible via either terminals or fieldbus depending on the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disable</td><td></td></tr>
<tr><td>[1]*</td><td>Enable cyclic master</td><td></td></tr>
</table>
</div>

### 9-44 Fault Message Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Indicates the number of fault events presently stored in parameter 9-45 Fault Code. The buffer capacity is maximum 8 error events. The buffer and counter are set to 0 by reset or power-up.

<span id="page-365"></span>

### 9-45 Fault Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [64]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This buffer contains the alarm word for all alarms and warnings that have occurred since the last reset or power-up. The buffer capacity is maximum 8 error events.

### 9-47 Fault Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [64]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This buffer contains the alarm word for all alarms and warnings that have occurred since the last reset or power-up. The buffer capacity is maximum 8 error events.

### 9-52 Fault Situation Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 1000</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Indicates the number of fault events that have occurred since the last reset or power-up.

### 9-53 PROFIBUS Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows PROFIBUS communication warnings.

**Table 41: PROFIBUS Warning Word**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Connection with DP-master is not OK.</td></tr>
<tr><td>1</td><td>Not used.</td></tr>
<tr><td>2</td><td>FDL (fieldbus data link layer) is not OK.</td></tr>
<tr><td>3</td><td>Clear data command received.</td></tr>
<tr><td>4</td><td>Actual value is not updated.</td></tr>
<tr><td>5</td><td>Baud rate search.</td></tr>
<tr><td>6</td><td>PROFIBUS ASIC is not transmitting.</td></tr>
<tr><td>7</td><td>Initializing of PROFIBUS is not OK.</td></tr>
<tr><td>8</td><td>Drive is tripped.</td></tr>
<tr><td>9</td><td>Internal CAN error.</td></tr>
</table>
</div>

<span id="page-366"></span>

**Table 41: PROFIBUS Warning Word -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>10</td><td>Wrong configuration data from PLC.</td></tr>
<tr><td>11</td><td>Wrong ID sent by PLC.</td></tr>
<tr><td>12</td><td>Internal fault occurred.</td></tr>
<tr><td>13</td><td>Not configured.</td></tr>
<tr><td>14</td><td>Timeout active.</td></tr>
<tr><td>15</td><td>Warning 34, Fieldbus Fault is active.</td></tr>
</table>
</div>

### 9-63 Actual Baud Rate

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[255] No baud rate found</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the actual PROFIBUS baud rate. The PROFIBUS master automatically sets the baud rate.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>9,6 kbit/s</td></tr>
<tr><td>[1]</td><td>19,2 kbit/s</td></tr>
<tr><td>[2]</td><td>93,75 kbit/s</td></tr>
<tr><td>[3]</td><td>187,5 kbit/s</td></tr>
<tr><td>[4]</td><td>500 kbit/s</td></tr>
<tr><td>[6]</td><td>1500 kbit/s</td></tr>
<tr><td>[7]</td><td>3000 kbit/s</td></tr>
<tr><td>[8]</td><td>6000 kbit/s</td></tr>
<tr><td>[9]</td><td>12000 kbit/s</td></tr>
<tr><td>[10]</td><td>31,25 kbit/s</td></tr>
<tr><td>[11]</td><td>45,45 kbit/s</td></tr>
<tr><td>[255]*</td><td>No baud rate found</td></tr>
</table>
</div>

### 9-64 Device Identification

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is not visible via LCP.

The device identification parameter. The data type is array [n] of unsigned16. The assignment of the 1st subindexes is defined and shown in the following table.

<span id="page-367"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Content</strong></th><th><strong>Value</strong></th></tr>
<tr><td>[0]</td><td>Manufacturer</td><td>128 (for Danfoss)</td></tr>
<tr><td>[1]</td><td>Device type</td><td>1</td></tr>
<tr><td>[2]</td><td>Version</td><td>xxyy</td></tr>
<tr><td>[3]</td><td>Firmware date year</td><td>yyyy</td></tr>
<tr><td>[4]</td><td>Firmware date month</td><td>ddmm</td></tr>
<tr><td>[5]</td><td>No. of axes</td><td>Variable</td></tr>
<tr><td>[6]</td><td>Vendor specific: PB version</td><td>xxyy</td></tr>
<tr><td>[7]</td><td>Vendor specific: Database version</td><td>xxyy</td></tr>
<tr><td>[8]</td><td>Vendor specific: AOC version</td><td>xxyy</td></tr>
<tr><td>[9]</td><td>Vendor specific: MOC version</td><td>xxyy</td></tr>
</table>
</div>

### 9-65 Profile Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>OctStr[2]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is not visible via LCP.

This parameter contains the profile identification. Byte 1 contains the profile number. Byte 2 contains the number of the profile.

### 9-67 Control Word 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter accepts the control word from a master class 2 in the same format as PCD 1.

### 9-68 Status Word 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>V2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter delivers the status word for a master class 2 in the same format as PCD 2.

### 9-70 Edit Set-up

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Set-up 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-368"></span>

Select the setup in which programming (change of data) is performed during operation. It is possible to program the 2 setups independently of the setup selected as the active setup. Parameter access from each master is directed to the setup selected by the individual master (cyclic, acyclic MCL1, 1st acyclic MCL2, 2nd acyclic MCL2, 3rd acyclic MCL2).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Factory setup</td><td></td></tr>
<tr><td>[1]*</td><td>Set-up 1</td><td></td></tr>
<tr><td>[2]</td><td>Set-up 2</td><td></td></tr>
<tr><td>[3]</td><td>Set-up 3</td><td></td></tr>
<tr><td>[4]</td><td>Set-up 4</td><td></td></tr>
<tr><td>[9]</td><td>Active set-up</td><td></td></tr>
</table>
</div>

### 9-71 PROFIBUS Save Data Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Parameter values changed via RS-485 are not automatically stored in a non-volatile memory. Use this parameter to activate a function that stores parameter values in the EEPROM non-volatile memory, so changed parameter values are retained at power-down.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Store all setups</td><td></td></tr>
<tr><td>[2]</td><td>Store all setups</td><td></td></tr>
</table>
</div>

### 9-72 PROFIBUSDriveReset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No action</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: Resets the VLT® PROFIBUS DP-V1 MCA 101 option only.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No action</td><td></td></tr>
<tr><td>[1]</td><td>Power-on reset</td><td></td></tr>
<tr><td>[2]</td><td>Power-on reset prep</td><td></td></tr>
<tr><td>[3]</td><td>Comm option reset</td><td></td></tr>
</table>
</div>

### 9-75 DO Identification

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0368-13.png){width=701px}

<span id="page-369"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Provides information about the DO (direct object). This parameter is for PROFINET only.

### 9-80 Defined Parameters (1)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-81 Defined Parameters (2)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-82 Defined Parameters (3)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-83 Defined Parameters (4)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-84 Defined Parameters (5)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-85 Defined Parameters (6)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0369-20.png){width=720px}

<span id="page-370"></span>

This parameter shows a list of all the defined drive parameters available for PROFIBUS.

### 9-90 Changed Parameters (1)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameters shows a list of all the drive parameters deviating from the default setting.

### 9-91 Changed Parameters (2)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-92 Changed Parameters (3)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Change during operation:</strong></td><td>False</td><td></td><td></td></tr>
</table>
</div>

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-93 Changed Parameters (4)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-94 Changed Parameters (5)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [116]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameters shows a list of all the drive parameters deviating from default setting.

### 9-99 PROFIBUS Revision Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of revision count.

<span id="page-371"></span>
