# 5.12 Parameter Group 10- CAN Fieldbus

## 5.12.1 10-0* Common Settings

### 10-00 CAN Protocol

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] DeviceNet</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0252-11.png){width=362px}

View the active CAN protocol.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>DeviceNet</td><td></td></tr>
</table>
</div>

![](../_img/p0252-14.png){width=362px}

### 10-01 Baud Rate Select

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the fieldbus transmission speed. The selection must correspond to the transmission speed of the master and of the other fieldbus nodes.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[16]</td><td>10 Kbps</td><td></td></tr>
<tr><td>[17]</td><td>20 Kbps</td><td></td></tr>
<tr><td>[18]</td><td>50 Kbps</td><td></td></tr>
<tr><td>[19]</td><td>100 Kbps</td><td></td></tr>
<tr><td>[20]</td><td>125 Kbps</td><td></td></tr>
<tr><td>[21]</td><td>250 Kbps</td><td></td></tr>
<tr><td>[22]</td><td>500 Kbps</td><td></td></tr>
</table>
</div>

<span id="page-253"></span>

### 10-02 MAC ID

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 63</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the station address. Every station connected to the same network must have an unambiguous address.

### 10-05 Readout Transmit Error Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the number of CAN control transmission errors since the last power-up.

### 10-06 Readout Receive Error Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the number of CAN control receipt errors since the last power-up.

### 10-07 Readout Bus Off Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the number of fieldbus off events since the last power-up.

## 5.12.2 10-1* DeviceNet

### 10-10 Process Data Type Selection

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the instance (telegram) for data transmission. The instances available depend on the setting of parameter 8-10 Control Word Profile. When parameter 8-10 Control Word Profile is set to [0] FC Profile, options [0] INSTANCE 100/150 and [1] INSTANCE 101/151 in this parameter are available. When parameter 8-10 Control Word Profile is set to [5] ODVA, options [2] INSTANCE 20/70 and [3] INSTANCE 21/71 in this parameter are available. Instances 100/150 and 101/151 are specific. Instances 20/70 and 21/71 are ODVA-specific AC motor profiles. For guidelines in telegram selection, refer to the VLT® DeciveNet MCA 104 Installation Guide.

**NOTE:** A change to this parameter is executed immediately.

<span id="page-254"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Instance 100/150</td><td></td></tr>
<tr><td>[1]</td><td>Instance 101/151</td><td></td></tr>
<tr><td>[2]</td><td>Instance 20/70</td><td></td></tr>
<tr><td>[3]</td><td>Instance 21/71</td><td></td></tr>
<tr><td>[6]</td><td>Instance 102/152</td><td></td></tr>
</table>
</div>

### 10-11 Process Data Config Write

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the process write data for I/O Assembly Instances 101/151. Elements [2] and [3] of this array can be selected. Elements [0] and [1] of the array are fixed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[177]</td><td>Compressor start at max speed [RPM]</td><td></td></tr>
<tr><td>[178]</td><td>Compressor start at max speed [Hz]</td><td></td></tr>
<tr><td>[302]</td><td>Minimum reference</td><td></td></tr>
<tr><td>[303]</td><td>Maximum reference</td><td></td></tr>
<tr><td>[311]</td><td>Jog speed [Hz]</td><td></td></tr>
<tr><td>[319]</td><td>Jog speed [RPM]</td><td></td></tr>
<tr><td>[341]</td><td>Ramp 1 ramp up time</td><td></td></tr>
<tr><td>[342]</td><td>Ramp 1 ramp down time</td><td></td></tr>
<tr><td>[351]</td><td>Ramp 2 ramp up time</td><td></td></tr>
<tr><td>[352]</td><td>Ramp 2 ramp down time</td><td></td></tr>
<tr><td>[380]</td><td>Jog ramp time</td><td></td></tr>
<tr><td>[381]</td><td>Quick stop ramp time</td><td></td></tr>
<tr><td>[411]</td><td>Motor speed low limit [RPM]</td><td></td></tr>
<tr><td>[412]</td><td>Motor speed low limit [Hz]</td><td></td></tr>
<tr><td>[413]</td><td>Motor speed high limit [RPM]</td><td></td></tr>
<tr><td>[414]</td><td>Motor speed high limit [Hz]</td><td></td></tr>
<tr><td>[416]</td><td>Torque limit motor mode</td><td></td></tr>
<tr><td>[417]</td><td>Torque limit generator mode</td><td></td></tr>
<tr><td>[553]</td><td>Term. 29 high ref./feedb. value</td><td></td></tr>
<tr><td>[558]</td><td>Term. 33 high ref./feedb. value</td><td></td></tr>
<tr><td>[590]</td><td>Digital &amp; relay bus control</td><td></td></tr>
<tr><td>[593]</td><td>Pulse out #27 bus control</td><td></td></tr>
<tr><td>[595]</td><td>Pulse out #29 bus control</td><td></td></tr>
</table>
</div>

![](../_img/p0254-05.png){width=702px}

<span id="page-255"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[597]</td><td>Pulse out #30/6 bus control</td><td></td></tr>
<tr><td>[615]</td><td>Terminal 53 high ref./feedb. value</td><td></td></tr>
<tr><td>[625]</td><td>Terminal 54 high ref./feedb. value</td><td></td></tr>
<tr><td>[653]</td><td>Terminal 42 output bus control</td><td></td></tr>
<tr><td>[663]</td><td>Terminal X30/8 output bus control</td><td></td></tr>
<tr><td>[673]</td><td>Terminal X45/1 bus control</td><td></td></tr>
<tr><td>[683]</td><td>Terminal X45/3 bus control</td><td></td></tr>
<tr><td>[890]</td><td>Bus jog 1 speed</td><td></td></tr>
<tr><td>[891]</td><td>Bus jog 2 speed</td><td></td></tr>
<tr><td>[894]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[895]</td><td>Bus feedback 2</td><td></td></tr>
<tr><td>[896]</td><td>Bus feedback 3</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td></td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td></td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td></td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td></td></tr>
</table>
</div>

### 10-12 Process Data Config Read

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the process read data for I/O Assembly Instances 101/151. Elements [2] and [3] of this array can be selected. Elements [0] and [1] of the array are fixed.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[177]</td><td>Compressor start max speed [RPM]</td><td></td></tr>
<tr><td>[178]</td><td>Compressor start max speed [Hz]</td><td></td></tr>
<tr><td>[894]</td><td>Bus feedback 1</td><td></td></tr>
<tr><td>[895]</td><td>Bus feedback 2</td><td></td></tr>
<tr><td>[896]</td><td>Bus feedback 3</td><td></td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1444]</td><td>d-axis reference gain</td><td></td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td></td></tr>
</table>
</div>

![](../_img/p0255-05.png){width=701px}

<span id="page-256"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1501]</td><td>Running hours</td><td></td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td></td></tr>
<tr><td>[1600]</td><td>Control word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference %</td><td></td></tr>
<tr><td>[1603]</td><td>Status word</td><td></td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td></td></tr>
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
<tr><td>[1622]</td><td>Torque [%]</td><td></td></tr>
<tr><td>[1623]</td><td>Motor shaft power [kW]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td></td></tr>
<tr><td>[1626]</td><td>Power filtered [kW]</td><td></td></tr>
<tr><td>[1627]</td><td>Power filtered [hp]</td><td></td></tr>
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
</table>
</div>

![](../_img/p0256-02.png){width=701px}

<span id="page-257"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1650]</td><td>External reference</td><td></td></tr>
<tr><td>[1652]</td><td>Feedback[unit]</td><td></td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td></td></tr>
<tr><td>[1654]</td><td>Feedback 1 [unit]</td><td></td></tr>
<tr><td>[1655]</td><td>Feedback 2 [unit]</td><td></td></tr>
<tr><td>[1656]</td><td>Feedback 3 [unit]</td><td></td></tr>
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
<tr><td>[1675]</td><td>Analog in X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td></td></tr>
<tr><td>[1678]</td><td>Analog out X45/1 [mA]</td><td></td></tr>
<tr><td>[1679]</td><td>Analog out X45/3 [mA]</td><td></td></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td></td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td></td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1692]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1693]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td></td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td></td></tr>
<tr><td>[1696]</td><td>Maintenance word</td><td></td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td></td></tr>
</table>
</div>

![](../_img/p0257-02.png){width=702px}

<span id="page-258"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1699]</td><td>Ext. status word 3</td><td></td></tr>
<tr><td>[1830]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[1831]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[1832]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[1833]</td><td>Analog out X42/7 [V]</td><td></td></tr>
<tr><td>[1834]</td><td>Analog out X42/9 [V]</td><td></td></tr>
<tr><td>[1835]</td><td>Analog out X42/11 [V]</td><td></td></tr>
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
<tr><td>[1850]</td><td>Sensorless readout [unit]</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[2792]</td><td>% of total capacity</td><td></td></tr>
<tr><td>[2795]</td><td>Advanced cascade relay output [bin]</td><td></td></tr>
<tr><td>[2796]</td><td>Extended cascade relay output [bin]</td><td></td></tr>
<tr><td>[2969]</td><td>Flow</td><td></td></tr>
<tr><td>[3421]</td><td>PCD 1 read from MCO</td><td></td></tr>
<tr><td>[3422]</td><td>PCD 2 read from MCO</td><td></td></tr>
<tr><td>[3423]</td><td>PCD 3 read from MCO</td><td></td></tr>
<tr><td>[3424]</td><td>PCD 4 read from MCO</td><td></td></tr>
<tr><td>[3425]</td><td>PCD 5 read from MCO</td><td></td></tr>
<tr><td>[3426]</td><td>PCD 6 read from MCO</td><td></td></tr>
<tr><td>[3427]</td><td>PCD 7 read from MCO</td><td></td></tr>
</table>
</div>

![](../_img/p0258-02.png){width=702px}

<span id="page-259"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3428]</td><td>PCD 8 read from MCO</td><td></td></tr>
<tr><td>[3429]</td><td>PCD 9 read from MCO</td><td></td></tr>
<tr><td>[3430]</td><td>PCD 10 read from MCO</td><td></td></tr>
<tr><td>[4037]</td><td>Motor current</td><td></td></tr>
<tr><td>[4038]</td><td>Motor power</td><td></td></tr>
<tr><td>[4039]</td><td>Motor torque</td><td></td></tr>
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
<tr><td>[4599]</td><td>Sensor 4 [unit]</td><td></td></tr>
<tr><td>[4901]</td><td>Autonomous status</td><td></td></tr>
<tr><td>[4902]</td><td>Autonomous capacitance status</td><td></td></tr>
<tr><td>[4911]</td><td>Baseline status</td><td></td></tr>
</table>
</div>

![](../_img/p0259-03.png){width=362px}

### 10-13 Warning Parameter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View a DeviceNet-specific warning word. One bit is assigned to every warning. Refer to the _VLT® DeviceNet MCA 104 Installation Guide_ for further information.

**Table 37: Warning Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Bus not active</td></tr>
<tr><td>1</td><td>Explicit connection timeout</td></tr>
<tr><td>2</td><td>I/O connection</td></tr>
<tr><td>3</td><td>Retry limit reached</td></tr>
<tr><td>4</td><td>Actual is not updated</td></tr>
<tr><td>5</td><td>CAN bus off</td></tr>
</table>
</div>

<span id="page-260"></span>

**Table 37: Warning Bits - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th><th></th></tr>
<tr><td>6</td><td>I/O send error</td><td></td></tr>
<tr><td>7</td><td>Initialization error</td><td></td></tr>
<tr><td>8</td><td>No bus supply</td><td></td></tr>
<tr><td>9</td><td>Bus off</td><td></td></tr>
<tr><td>10</td><td>Error passive</td><td></td></tr>
<tr><td>11</td><td>Error warning</td><td></td></tr>
<tr><td>12</td><td>Duplicate MAC ID error</td><td></td></tr>
<tr><td>13</td><td>RX queue overrun</td><td></td></tr>
<tr><td>14</td><td>TX queue overrun</td><td></td></tr>
<tr><td>15</td><td>CAN overrun</td><td></td></tr>
<tr><td><strong>10-14 Net Reference</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>Select the reference source in instances 21/71 and 20/70.</td><td></td><td></td></tr>
<tr><td><strong>Option Name</strong></td><td><strong>Description</strong></td><td></td></tr>
<tr><td>[0]* Off</td><td></td><td></td></tr>
<tr><td>[1] On</td><td></td><td></td></tr>
<tr><td><strong>10-15 Net Control</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> [0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong> 2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong> Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
<tr><td>Select the control source in instances 21/71 and 20/70.</td><td></td><td></td></tr>
<tr><td><strong>Option Name</strong></td><td><strong>Description</strong></td><td></td></tr>
<tr><td>[0]* Off</td><td></td><td></td></tr>
<tr><td>[1] On</td><td></td><td></td></tr>
<tr><td>5.12.3 <strong>10-2* COS Filters</strong></td><td></td><td></td></tr>
<tr><td><strong>10-20 COS Filter 1</strong></td><td></td><td></td></tr>
<tr><td><strong>Default value:</strong> 0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong> All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong> Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-261"></span>

Sets up the filter mask for the status word. When operating in COS (change-of-state), it is possible to filter out bits in the status word that should not be sent if they change.

### 10-21 COS Filter 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Sets up the filter mask for the main actual value. When operating in COS (change-of-state), it is possible to filter out bits in the main actual value that should not be sent if they change.

### 10-22 COS Filter 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Sets up the filter mask for PCD 3. When operating in COS (change-of-state), it is possible to filter out bits in PCD 3 that should not be sent if they change.

### 10-23 COS Filter 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Sets up the filter mask for PCD 4. When operating in COS (change-of-state), it is possible to filter out bits in PCD 4 that should not be sent if they change.

## 5.12.4 10-3* Parameter Access

This parameter group provides access to indexed parameters and defines programming setup.

### 10-30 Array Index

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 255</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View array parameters. This parameter is only valid when a VLT® DeviceNet MCA 104 is installed.

### 10-31 Store Data Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is used to activate a function that stores all parameter values in the non-volatile memory. The changed parameter values are retained at power-down.

<span id="page-262"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Deactivates the non-volatile storage function.</td></tr>
<tr><td>[1]</td><td>Store edit setup</td><td>Stores all parameter values from the active setups in the non-volatile memory. The selection returns to [0] Off when all values have been stored.</td></tr>
<tr><td>[2]</td><td>Store all setups</td><td>Stores all parameter values for all setups in the non-volatile memory. The selection returns to [0] Off when all parameter values have been stored.</td></tr>
</table>
</div>

### 10-32 Devicenet Revision

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [2]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The DeviceNet revision number. This parameter is used for EDS file creation.

### 10-33 Store Always

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data value:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter is used to select whether parameter data received via the DeviceNet option should always be stored in non-volatile memory.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Deactivates non-volatile storage of data.</td></tr>
<tr><td>[1]</td><td>On</td><td>Stores parameter data received via VLT® DeviceNet MCA 104 in EEPROM non-volatile memory as default.</td></tr>
</table>
</div>

### 10-34 DeviceNet Product Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 65535</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter for reading out the actual DeviceNet product code.

### 10-39 Devicenet F Parameters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [1000]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Use this parameter to configure the drive via DeviceNet and build the EDS file.

<span id="page-263"></span>
