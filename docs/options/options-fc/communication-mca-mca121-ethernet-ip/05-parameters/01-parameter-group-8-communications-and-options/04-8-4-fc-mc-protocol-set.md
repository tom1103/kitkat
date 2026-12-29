# 5.1.4 8-4* FC MC Protocol Set

## 8-40 Telegram Selection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Standard telegram 1</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enables use of freely configurable telegrams or standard telegrams for the FC port.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Standard telegram 1</td><td></td></tr>
<tr><td>[20]</td><td>Standard telegram 20</td><td>NOTE: This option is only available in VLT® AQUA Drive FC 202 and VLT® AutomationDrive FC 301/FC 302.</td></tr>
<tr><td>[100]</td><td>None</td><td></td></tr>
<tr><td>[101]</td><td>PPO 1</td><td></td></tr>
<tr><td>[102]</td><td>PPO 2</td><td></td></tr>
<tr><td>[103]</td><td>PPO 3</td><td></td></tr>
<tr><td>[104]</td><td>PPO 4</td><td></td></tr>
<tr><td>[105]</td><td>PPO 5</td><td></td></tr>
<tr><td>[106]</td><td>PPO 6</td><td></td></tr>
<tr><td>[107]</td><td>PPO 7</td><td></td></tr>
<tr><td>[108]</td><td>PPO 8</td><td></td></tr>
<tr><td>[109]</td><td>PPO 9</td><td></td></tr>
<tr><td>[200]</td><td>Custom telegram 1</td><td></td></tr>
<tr><td>[202]</td><td>Custom telegram 3</td><td>NOTE: This option is only available in VLT® AQUA Drive FC 202 and VLT® AutomationDrive FC 301/FC 302.</td></tr>
</table>
</div>

## 8-41 Parameters for Signals

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Readout, Array [1000]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter is only available in VLT® AutomationDrive FC 301/FC 302.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
</table>
</div>

<span id="page-65"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[109]</td><td>Mode of operation</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[302]</td><td>Minimum reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum reference</td><td></td></tr>
<tr><td>[311]</td><td>Jog speed [Hz]</td><td></td></tr>
<tr><td>[312]</td><td>Catch up/slow down value</td><td></td></tr>
<tr><td>[319]</td><td>Jog speed [RPM]</td><td></td></tr>
<tr><td>[321]</td><td>Touch target</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[322]</td><td>Master scale numerator</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[323]</td><td>Master scale denominator</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.1X or newer.</td></tr>
<tr><td>[326]</td><td>Master offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[328]</td><td>Master offset speed ref</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.2X or newer.</td></tr>
<tr><td>[330]</td><td>Min. speed ramp time</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 ramp up time</td><td></td></tr>
<tr><td>[342]</td><td>Ramp 1 ramp down time</td><td></td></tr>
<tr><td>[351]</td><td>Ramp 2 ramp up time</td><td></td></tr>
<tr><td>[352]</td><td>Ramp 2 ramp down time</td><td></td></tr>
<tr><td>[361]</td><td>Ramp 3 ramp up time</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[362]</td><td>Ramp 3 ramp down time</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.7X or newer.</td></tr>
<tr><td>[380]</td><td>Jog/homing ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Quick stop ramp time</td><td></td></tr>
<tr><td>[411]</td><td>Motor speed low limit [RPM]</td><td></td></tr>
<tr><td>[412]</td><td>Motor speed low limit [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Motor speed high limit [RPM]</td><td></td></tr>
<tr><td>[414]</td><td>Motor speed high limit [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Torque limit motor mode</td><td></td></tr>
</table>
</div>

![](../../_img/p0065-02.png){width=720px}

<span id="page-66"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[597]</td><td>Pulse out #X30/6 bus control</td><td></td></tr>
<tr><td>[615]</td><td>Terminal 53 high ref./feedb. value</td><td></td></tr>
<tr><td>[625]</td><td>Terminal 54 high ref./feedb. value</td><td></td></tr>
<tr><td>[653]</td><td>Term 42 output bus ctrl</td><td></td></tr>
<tr><td>[663]</td><td>Terminal X30/8 bus control</td><td></td></tr>
<tr><td>[673]</td><td>Terminal X54/1 bus control</td><td></td></tr>
<tr><td>[683]</td><td>Terminal X54/3 bus control</td><td></td></tr>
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
</table>
</div>

<span id="page-67"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[1624]</td><td>Calibrated</td><td></td></tr>
<tr><td>[1625]</td><td>Torque [Nm] high</td><td></td></tr>
<tr><td>[1628]</td><td>Angle error</td><td></td></tr>
<tr><td>[1630]</td><td>DC link voltage</td><td></td></tr>
<tr><td>[1632]</td><td>Brake energy /s</td><td></td></tr>
<tr><td>[1633]</td><td>Brake energy average</td><td></td></tr>
<tr><td>[1634]</td><td>Heatsink temp.</td><td></td></tr>
<tr><td>[1635]</td><td>Inverter thermal</td><td></td></tr>
</table>
</div>

![](../../_img/p0067-02.png){width=720px}

<span id="page-68"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[1652]</td><td>Feedback [Unit]</td><td></td></tr>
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
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td></td></tr>
<tr><td>[1681]</td><td>Fieldbus sync. REF</td><td></td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

<span id="page-69"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1683]</td><td>Fieldbus pos. REF</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.</td></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td></td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td></td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1688]</td><td>Fieldbus torque FF</td><td></td></tr>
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
<tr><td>[1728]</td><td>SSI status bits</td><td></td></tr>
<tr><td>[1740]</td><td>Fieldbus sync. delta</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1741]</td><td>Fieldbus profile velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1742]</td><td>Fieldbus velocity FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1743]</td><td>Fieldbus acceleration FF.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1744]</td><td>Fieldbus target velocity</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.8X or newer.</td></tr>
<tr><td>[1766]</td><td>SSI status</td><td></td></tr>
<tr><td>[1767]</td><td>Raw inc. quad counter</td><td></td></tr>
<tr><td>[1768]</td><td>Raw abs. pos. low</td><td></td></tr>
<tr><td>[1769]</td><td>Raw abs. pos. high</td><td></td></tr>
</table>
</div>

<span id="page-70"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1782]</td><td>Home position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
<tr><td>[1783]</td><td>Homing speed</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1788]</td><td>Master home position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1797]</td><td>Number of CAM cycles</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.96 or newer.</td></tr>
<tr><td>[1804]</td><td>Mech brake count</td><td></td></tr>
<tr><td>[1820]</td><td>Commanded position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1821]</td><td>Master position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1823]</td><td>Virtual master pos.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
<tr><td>[1824]</td><td>Marker pos. offset</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[1825]</td><td>Latched actual pos</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
<tr><td>[1826]</td><td>Fieldbus sync. delta REF</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.5X or newer.</td></tr>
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
<tr><td>[1843]</td><td>Analog out X49/7</td><td></td></tr>
</table>
</div>

![](../../_img/p0070-02.png){width=701px}

<span id="page-71"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 digital output [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>X9 digital output [bin]</td><td></td></tr>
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
</table>
</div>

![](../../_img/p0071-02.png){width=720px}

<span id="page-72"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[3465]</td><td>MCO 302 control</td><td></td></tr>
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
</table>
</div>

<span id="page-73"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[4523]</td><td>Baseline result info</td><td></td></tr>
<tr><td>[4589]</td><td>Cavitation [%]</td><td></td></tr>
<tr><td>[4590]</td><td>Stator [%]</td><td></td></tr>
<tr><td>[4591]</td><td>Load [%]</td><td></td></tr>
<tr><td>[4592]</td><td>Sensor 1 [%]</td><td></td></tr>
<tr><td>[4593]</td><td>Sensor 1 [unit]</td><td></td></tr>
<tr><td>[4594]</td><td>Sensor 2 [%]</td><td></td></tr>
<tr><td>[4595]</td><td>Sensor 2 [unit]</td><td></td></tr>
<tr><td>[4596]</td><td>Sensor 3 [%]</td><td></td></tr>
<tr><td>[4597]</td><td>Sensor 3 [unit]</td><td></td></tr>
<tr><td>[4598]</td><td>Sensor 4 [%]</td><td></td></tr>
<tr><td>[4599]</td><td>Sensor 4 [unit]</td><td></td></tr>
<tr><td>[4901]</td><td>Autonomous status</td><td></td></tr>
<tr><td>[4902]</td><td>Autonomous capacitance value</td><td></td></tr>
<tr><td>[4911]</td><td>Baseline status</td><td></td></tr>
</table>
</div>

## 8-42 PCD Write Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [64]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the parameters to be assigned to the telegrams of the PCD. The number of available PCDs depends on the telegram type. The values in the PCDs are then written to the selected parameters as data values.

<span id="page-74"></span>

## 8-43 PCD Read Configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [64]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the parameters to be assigned to the PCDs of the telegrams. The number of available PCDs depends on the telegram type. PCDs contain the actual data values of the selected parameters.

## 8-45 BTM Transaction Command

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value.</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Write to active setup</td><td></td></tr>
<tr><td>[2]</td><td>Commit transaction</td><td>Commit all parameters that have been sent during BTM mode.</td></tr>
<tr><td>[3]</td><td>Clear error</td><td>When parameter 8-46 BTM Transaction Status shows an error (3– 8), the parameter must be cleared by setting this value.</td></tr>
<tr><td>[4]</td><td>Write to setup 1</td><td></td></tr>
<tr><td>[5]</td><td>Write to setup 2</td><td></td></tr>
<tr><td>[6]</td><td>Write to setup 3</td><td></td></tr>
<tr><td>[7]</td><td>Write to setup 4</td><td></td></tr>
<tr><td>[8]</td><td>Cancel BTM transaction</td><td>Abort any BTM activity. Parameters are not committed.</td></tr>
</table>
</div>

## 8-46 BTM Transaction Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Transaction started</td><td></td></tr>
<tr><td>[2]</td><td>Commit transaction</td><td></td></tr>
<tr><td>[3]</td><td>Transaction timeout</td><td></td></tr>
<tr><td>[4]</td><td>Err. non-existing par.</td><td></td></tr>
<tr><td>[5]</td><td>Err. par. out of range</td><td></td></tr>
</table>
</div>

![](../../_img/p0074-10.png){width=701px}

<span id="page-75"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[6]</td><td>Transaction failed</td><td></td></tr>
<tr><td>[7]</td><td>SO config check</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 302.</td></tr>
<tr><td>[8]</td><td>SO config check done</td><td>NOTE: This option is only available in VLT® AutomationDrive FC 302.</td></tr>
</table>
</div>

## 8-47 BTM Timeout

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>60 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 360 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Select the BTM timeout after a BTM transaction has been started. Timeout is between each acyclic write of parameters.

## 8-48 BTM Maximum Errors

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>21</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 21</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the maximum allowed number of bulk transfer mode errors before aborting. If it is set to maximum, there is no abort.

## 8-49 BTM Error Log

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Defaul value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [22]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

List of parameters that failed during bulk transfer mode. The value after the decimal break is the fault code (255 stands for no error).
