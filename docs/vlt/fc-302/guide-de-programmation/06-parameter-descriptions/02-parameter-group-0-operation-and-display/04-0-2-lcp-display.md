# 6.2.4 0-2* LCP Display

Define the variables shown in the LCP. For information on how to write display texts, refer to:

- Parameter 0-37 Display Text 1.

- Parameter 0-38 Display Text 2.

- Parameter 0-39 Display Text 3.

## 0-20 Display Line 1.1 Small

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1617] Speed RPM</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select a variable for display in line 1, left position.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>None</td><td>No display value selected.</td></tr>
<tr><td>[9]</td><td>Performance monitor</td><td></td></tr>
<tr><td>[15]</td><td>Readout: actual setup</td><td></td></tr>
<tr><td>[37]</td><td>Display text 1</td><td>Enables an individual text string to be written for showing in the LCP or to be read via serial communication.</td></tr>
<tr><td>[38]</td><td>Display text 2</td><td>Enables an individual text string to be written for showing in the LCP or to be read via serial communication.</td></tr>
<tr><td>[39]</td><td>Display text 3</td><td>Enables an individual text string to be written for showing in the LCP or to be read via serial communication.</td></tr>
<tr><td>[89]</td><td>Date and time readout</td><td>Shows the current date and time.</td></tr>
<tr><td>[748]</td><td>PCD feed forward</td><td></td></tr>
<tr><td>[953]</td><td>PROFIBUS warning word</td><td>Shows the PROFIBUS communication warnings.</td></tr>
</table>
</div>

<span id="page-52"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1005]</td><td>Readout transmit error counter</td><td>Shows the number of CAN control transmission errors since the last power-up.</td></tr>
<tr><td>[1006]</td><td>Readout receive error counter</td><td>Shows the number of CAN control receipt errors since the last power-up.</td></tr>
<tr><td>[1007]</td><td>Readout bus off counter</td><td>Shows the number of bus off-events since the last power-up.</td></tr>
<tr><td>[1013]</td><td>Warning parameter</td><td>Shows a DeviceNet-specific warning word. One separate bit is assigned to every warning.</td></tr>
<tr><td>[1230]</td><td>Warning parameter</td><td>Shows the EtherNet/IP-specific status word.</td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td>Shows the alert alarm word in hex code.</td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td>Shows the alert warning word in hex code.</td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td>Shows the alert status word in hex code.</td></tr>
<tr><td>[1472]</td><td>Legacy alarm word</td><td>Shows the compatibility alarm word as a hexadecimal value</td></tr>
<tr><td>[1473]</td><td>Legacy warning word</td><td>Shows the compatibility warning word as a hexidecimal value.</td></tr>
<tr><td>[1474]</td><td>Leg. ext. status word</td><td>Shows the compatibility extended status word as a hexidecimal value.</td></tr>
<tr><td>[1500]</td><td>Operating hours</td><td>Shows how many hours the drive has run. The value is saved when the drive is turned off.</td></tr>
<tr><td>[1501]</td><td>Running hours</td><td>Shows the number of running hours of the motor.</td></tr>
<tr><td>[1502]</td><td>kWh counter</td><td>Shows the mains power consumption in kWh.</td></tr>
<tr><td>[1580]</td><td>Fan running hours</td><td>Shows how many hours the external fan has run. The value is saved when the drive is turned off.</td></tr>
<tr><td>[1583]</td><td>Motor Ud</td><td></td></tr>
<tr><td>[1584]</td><td>Motor Uq</td><td></td></tr>
<tr><td>[1585]</td><td>Motor Id</td><td></td></tr>
<tr><td>[1586]</td><td>Motor Iq</td><td></td></tr>
<tr><td>[1587]</td><td>kWh counter hires</td><td>Shows the motor power consumption in kWh as a mean value over 1 hour. Reset the counter in parameter 15-06 Reset kWh Counter. Decimal places are reset at power-up.</td></tr>
<tr><td>[1600]</td><td>Control word</td><td>Shows the control word sent from the drive via the serial communication port in hex code.</td></tr>
<tr><td>[1601]</td><td>Reference [Unit]</td><td>Total reference (sum of digital/analog/preset/bus/freeze reference/catch up and slow down) in selected unit.</td></tr>
<tr><td>[1602]</td><td>Reference %</td><td>Total reference (sum of digital/analog/preset/bus/freeze reference/catch up and slow down) in percent.</td></tr>
<tr><td>[1603]</td><td>Status word</td><td>Present status word.</td></tr>
<tr><td>[1605]</td><td>Main actual value [%]</td><td>Shows the 2-byte word sent with the status word to the bus master reporting the main actual value in %.</td></tr>
<tr><td>[1606]</td><td>Actual position</td><td>Actual position in position units selected in parameter 17-70 Position Unit.</td></tr>
</table>
</div>

<span id="page-53"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1607]</td><td>Target position</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.0X or newer.<br>Active target position in position units selected in parameter 17-70 Position Unit.</td></tr>
<tr><td>[1608]</td><td>Position error</td><td>Actual position PI error in position units selected in parameter 17-70 Position Unit.</td></tr>
<tr><td>[1609]</td><td>Custom readout</td><td>Shows the user-defined readouts as defined in:<br>• Parameter 0-30 Custom Readout Unit<br>• Parameter 0-31 Custom Readout Min Value<br>• Parameter 0-32 Custom Readout Max Value</td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td>Actual power consumed by the motor in kW.</td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td>Actual power consumed by the motor in hp.</td></tr>
<tr><td>[1612]</td><td>Motor voltage</td><td>Voltage supplied to the motor.</td></tr>
<tr><td>[1613]</td><td>Frequency</td><td>Motor frequency, that is, the output frequency from the drive in Hz.</td></tr>
<tr><td>[1614]</td><td>Motor current</td><td>Phase current of the motor measured as effective value.</td></tr>
<tr><td>[1615]</td><td>Frequency [%]</td><td>Motor frequency, that is, the output frequency from the drive in percent.</td></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td>Actual motor torque in Nm.</td></tr>
<tr><td>[1617]*</td><td>Speed [RPM]</td><td>Speed in RPM (revolutions per minute), that is, the motor shaft speed in closed loop.</td></tr>
<tr><td>[1618]</td><td>Motor thermal</td><td>Thermal load on the motor calculated by the ETR function.</td></tr>
<tr><td>[1619]</td><td>Thermistor sensor temperature</td><td>Returning the actual temperature on a KTY/Pt1000 thermistor sensor built in the motor.</td></tr>
<tr><td>[1620]</td><td>Motor angle</td><td>Shows the current encoder/resolver angle offset relative to the index position. The value range of 0–65535 corresponds to 0–2 x pi (radians).</td></tr>
<tr><td>[1621]</td><td>Torque [%] high res.</td><td>The value shown is the torque in percent of nominal torque with sign and 0.1% resolution applied to the motor shaft.</td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td>Present motor load as a percentage of the rated motor torque.</td></tr>
<tr><td>[1623]</td><td>Motor shaft power [kW]</td><td>Shows the power applied to the motor shaft. This is an estimate based on the motor shaft torque and motor speed. The motor speed is estimated unless operating in a speed-closed-loop mode.</td></tr>
<tr><td>[1624]</td><td>Calibrated stator resistance</td><td>Shows the calibrated stator resistance.</td></tr>
<tr><td>[1625]</td><td>Torque [Nm] high</td><td>Shows the torque value with sign applied to the motor shaft. Some motors supply more than 160% torque. Consequently,<br>the minimum value and the maximum value depend on the maximum motor current as well as the motor used. This specific readout has been adapted to the able to show higher values than the standard readout in parameter 16-16 Torque [Nm].</td></tr>
<tr><td>[1628]</td><td>Angle error</td><td>The angle error between the estimated angle and feedback angle.</td></tr>
</table>
</div>

![](../../_img/p0053-02.png){width=720px}

<span id="page-54"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1630]</td><td>DC link voltage</td><td>DC-link voltage in the drive.</td></tr>
<tr><td>[1631]</td><td>System temp.</td><td>Shows the combined (highest) internal system temperature measurement.</td></tr>
<tr><td>[1632]</td><td>Brake energy /s</td><td>Present brake power transferred to an external brake resistor. Stated as an instant value.</td></tr>
<tr><td>[1633]</td><td>Brake energy average</td><td>Brake power transferred to an external brake resistor. The mean power is calculated continuously for the most recent 120 s.</td></tr>
<tr><td>[1634]</td><td>Heatsink temp.</td><td>Present heat sink temperature of the drive. The cutout limit is<br>95 ±5 °C (203 ±9 °F); cutting back in occurs at 70 ±5 °C (158 ±9 °F).</td></tr>
<tr><td>[1635]</td><td>Inverter thermal</td><td>Percentage load of the inverters.</td></tr>
<tr><td>[1636]</td><td>Inv. nom. current</td><td>Nominal current of the inverter.</td></tr>
<tr><td>[1637]</td><td>Inv. max. current</td><td>Maximum current of the inverter.</td></tr>
<tr><td>[1638]</td><td>SL controller state</td><td>State of the event executed by the control.</td></tr>
<tr><td>[1639]</td><td>Control card temp.</td><td>Temperature of the control card.</td></tr>
<tr><td>[1642]</td><td>Service log counter</td><td>Shows the number of logs stored in the Service Log file.</td></tr>
<tr><td>[1643]</td><td>Timed actions status</td><td>See parameter group 23-0* Timed Actions.</td></tr>
<tr><td>[1644]</td><td>Speed error [RPM]</td><td>Shows the speed error RPM.</td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td>Shows the motor phase U current.</td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td>Shows the motor phase V current.</td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td>Shows the motor phase W current.</td></tr>
<tr><td>[1648]</td><td>Speed. ref. after ramp [RPM]</td><td>This parameter shows the reference given to the drive after the speed ramp in RPM.</td></tr>
<tr><td>[1650]</td><td>External reference</td><td>Sum of the external reference as a percentage, that is, the sum of analog/pulse/bus.</td></tr>
<tr><td>[1651]</td><td>Pulse reference</td><td>Frequency in Hz connected to the digital inputs (18, 19 or 32, 33).</td></tr>
<tr><td>[1652]</td><td>Feedback[Unit]</td><td>Reference value from programmed digital inputs.</td></tr>
<tr><td>[1653]</td><td>Digi pot reference</td><td>Shows the contribution of the digital potentiometer to the actual reference feedback.</td></tr>
<tr><td>[1657]</td><td>Feedback [RPM]</td><td>Read the actual motor RPM from the feedback source in both closed loop and open loop. Select the feedback source in parameter 7-00 Speed PID Feedback Source.</td></tr>
<tr><td>[1660]</td><td>Digital input</td><td>Signal states from the 6 digital terminals (18, 19, 27, 29, 32, and 33). There are 16 bits in total, but only 6 of them are used. Input 18 corresponds to the far left of the used bits. Signal log=0; Signal high=1.</td></tr>
<tr><td>[1661]</td><td>Terminal 53 switch setting</td><td>Setting of input terminal 53. Current=0; Voltage=1.</td></tr>
<tr><td>[1662]</td><td>Analog input 53</td><td>Actual value at input 53 either as a reference or protection value.</td></tr>
<tr><td>[1663]</td><td>Terminal 54 switch setting</td><td>Setting of input terminal 54. Current=0; Voltage=1.</td></tr>
<tr><td>[1664]</td><td>Analog input 54</td><td>Actual value at input 54 either as reference or protection value.</td></tr>
</table>
</div>

<span id="page-55"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1665]</td><td>Analog output 42 [mA]</td><td>Actual value at output 42 in mA. Use parameter 6-50 Terminal 42 Output to select the value to be shown.</td></tr>
<tr><td>[1666]</td><td>Digital output [bin]</td><td>Binary value of all digital outputs.</td></tr>
<tr><td>[1667]</td><td>Freq. input #29 [Hz]</td><td>Actual value of the frequency applied at terminal 29 as an impulse input.</td></tr>
<tr><td>[1668]</td><td>Freq. input #33 [Hz]</td><td>Actual value of the frequency applied at terminal 33 as an impulse input.</td></tr>
<tr><td>[1669]</td><td>Pulse output #27 [Hz]</td><td>Actual value of impulses applied to terminal 27 in digital output mode.</td></tr>
<tr><td>[1670]</td><td>Pulse output #29 [Hz]</td><td>Actual value of impulses applied to terminal 29 in digital output mode.</td></tr>
<tr><td>[1671]</td><td>Relay output [bin]</td><td>Shows the settings of all relays.</td></tr>
<tr><td>[1672]</td><td>Counter A</td><td>Application-dependent (for example, SLC control).</td></tr>
<tr><td>[1673]</td><td>Counter B</td><td>Application-dependent( for example, SLC control).</td></tr>
<tr><td>[1674]</td><td>Prec. stop counter</td><td>Shows the actual value of the counter.</td></tr>
<tr><td>[1675]</td><td>Analog in X30/11</td><td>Actual value at input X30/11 either as reference or protection value.</td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td>Actual value at input X30/12 either as reference or protection value.</td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td>Actual value at output X30/8 in mA. Use parameter 6-60 Terminal X30/8 Output to select the value to be shown.</td></tr>
<tr><td>[1678]</td><td>Analog out X45/1 [mA]</td><td>Returns the output value on the terminal.</td></tr>
<tr><td>[1679]</td><td>Analog out X45/3 [mA]</td><td>Returns the output value on the terminal.</td></tr>
<tr><td>[1680]</td><td>Fieldbus CTW 1</td><td>Control word (CTW) received from the bus master.</td></tr>
<tr><td>[1681]</td><td>Fieldbus sync. REF</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.3X or newer.</td></tr>
<tr><td>[1682]</td><td>Fieldbus REF 1</td><td>Mains reference value sent with control word from the bus master.</td></tr>
<tr><td>[1683]</td><td>Fielbus pos. REF</td><td></td></tr>
<tr><td>[1684]</td><td>Comm. option STW</td><td>Extended fieldbus communication option status word.</td></tr>
<tr><td>[1685]</td><td>FC port CTW 1</td><td>Control word (CTW) received from the bus master.</td></tr>
<tr><td>[1686]</td><td>FC port REF 1</td><td>Status word (STW) sent to the bus master.</td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td>Shows the human-readable alarm and warning numbers in hex code as shown in the alarm log.</td></tr>
<tr><td>[1688]</td><td>Fieldbus torque FF</td><td>Shows the fieldbus torque feed forward.</td></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td>Shows the configurable alarm and warning word.</td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td>One or more alarms in a hex code.</td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td>One or more alarms in a hex code.</td></tr>
<tr><td>[1692]</td><td>Warning word</td><td>One or more warnings in a hex code.</td></tr>
</table>
</div>

![](../../_img/p0055-02.png){width=720px}

<span id="page-56"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1693]</td><td>Warning word 2</td><td>One or more warnings in a hex code.</td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td>One or more status conditions in a hex code.</td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td>One or more status conditions in a hex code.</td></tr>
<tr><td>[1696]</td><td>Maintenance word</td><td>The bits reflect the status for the programmed preventive maintenance events in parameter group 23-1* Maintenance.</td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td>Shows alarm word 3 as a hexadecimal value.</td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td>Shows warning word 3 as a hexadecimal value.</td></tr>
<tr><td>[1699]</td><td>Ext. status word</td><td></td></tr>
<tr><td>[1766]</td><td>SSI status</td><td></td></tr>
<tr><td>[1767]</td><td>Raw inc. quad counter</td><td></td></tr>
<tr><td>[1768]</td><td>Raw abs. pos. low</td><td></td></tr>
<tr><td>[1769]</td><td>Raw abs. pos. high</td><td></td></tr>
<tr><td>[1804]</td><td>Mech Brake Count</td><td>Shows the mechanical brake count as a decimal value.</td></tr>
<tr><td>[1820]</td><td>Commanded position</td><td></td></tr>
<tr><td>[1821]</td><td>Master position</td><td></td></tr>
<tr><td>[1823]</td><td>Virtual master pos.</td><td>NOTE: This option is only available in FC 302 with IMC software version 48.4X or newer.</td></tr>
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
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 digital output [bin]</td><td></td></tr>
<tr><td>[1847]</td><td>Last warning</td><td>Shows the last warning.</td></tr>
<tr><td>[1848]</td><td>Last warning count</td><td>Shows how many times the last warning has been active.</td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1861]</td><td>Temp. input X48 max</td><td></td></tr>
<tr><td>[1864]</td><td>Power based speed limit</td><td></td></tr>
</table>
</div>

![](../../_img/p0056-02.png){width=701px}

<span id="page-57"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[1870]</td><td>Mains voltage</td><td>Shows the mains voltage measurement.</td></tr>
<tr><td>[1871]</td><td>Mains frequency</td><td>Shows the mains frequency measurement.</td></tr>
<tr><td>[1872]</td><td>Mains imbalance</td><td>Shows the maximum measured imbalance for the 3 mains line-to-line measurements.</td></tr>
<tr><td>[1873]</td><td>Worst inrush</td><td>Identifies which active inrush is producing the data shown<br>in parameter 18-70 Mains Voltage, parameter 18-71 Mains Frequency, parameter 18-72 Mains Imbalance, and parameter 18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, and so on.</td></tr>
<tr><td>[1874]</td><td>Inrush mode</td><td>The reported mode of each inrush board.<br>Values: 0 = unknown, 1 = inrush, 2 = running.<br>Indexes: 0 = inrush 1, 1 = inrush 2, and so on.</td></tr>
<tr><td>[1875]</td><td>Rectifier DC volt.</td><td>Shows the DC voltage measurement from the rectifier module.</td></tr>
<tr><td>[1876]</td><td>Mains voltage2</td><td>Shows the mains voltage measurement.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[1877]</td><td>Mains frequency2</td><td>Shows the mains frequency measurement.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[1878]</td><td>Mains imbalance2</td><td>Shows the maximum measured imbalance for the 3 mains line-to-line measurements.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[1879]</td><td>Rectifier DC volt.2</td><td>Shows the DC voltage measurement from the rectifier module. Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1, 5 = inrush2 L1, 8 = inrush1 L2, and so on.</td></tr>
<tr><td>[1890]</td><td>Process PID error</td><td>Shows the error value in the process PID controller.</td></tr>
<tr><td>[1891]</td><td>Process PID output</td><td>Shows the raw output value from the process PID controller.</td></tr>
<tr><td>[1892]</td><td>Process PID clamped output</td><td>Shows the output value from the process PID controller after reaching a clamp limit.</td></tr>
<tr><td>[1893]</td><td>Process PID gain scaled output</td><td>Shows the output value from the process PID controller after reaching a clamp limit and scaling the resulting value with considerations to the gain.</td></tr>
<tr><td>[1899]</td><td>Speed PID torque FF. [Nm]</td><td>Readout of the total commanded torque feed forward.</td></tr>
<tr><td>[2316]</td><td>Maintenance text</td><td>Showing customized messages for maintenance item and action.</td></tr>
<tr><td>[3019]</td><td>Wobble delta freq. scaled</td><td></td></tr>
<tr><td>[3110]</td><td>Bypass status word</td><td>Shows the status of the bypass as a hexadecimal value.</td></tr>
<tr><td>[3111]</td><td>Bypass running hours</td><td>Shows the number of hours in which the motor has run in bypass mode. The counter can be reset in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.</td></tr>
</table>
</div>

![](../../_img/p0057-02.png){width=720px}

<span id="page-58"></span>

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
<tr><td>[3440]</td><td>Digital inputs</td><td>Read out the status of the digital inputs.</td></tr>
<tr><td>[3441]</td><td>Digital outputs</td><td>Read out the status of the digital outputs.</td></tr>
<tr><td>[3450]</td><td>Actual position</td><td>Shows the actual position.</td></tr>
<tr><td>[3451]</td><td>Commanded position</td><td>Set the follower position in UU. Corresponds to the CPOS command.</td></tr>
<tr><td>[3452]</td><td>Actual master position</td><td>Current master position in qc. Corresponds to MAPOS command.</td></tr>
<tr><td>[3453]</td><td>Slave index position</td><td>Last slave index position in UU. Corresponds to IPOS command.</td></tr>
<tr><td>[3454]</td><td>Master index position</td><td>Last master index position in qc. Corresponds to MIPOS command.</td></tr>
<tr><td>[3455]</td><td>Curve position</td><td>Retrieve the follower position that corresponds to the current master position of the curve. Corresponds to CURVEPOS command.</td></tr>
<tr><td>[3456]</td><td>Track error</td><td>Queries the actual position error of the axis in UU (in consideration of the signs). Corresponds to TRACKER command.</td></tr>
<tr><td>[3457]</td><td>Synchronizing error</td><td>Queries the actual synchronization error of the follower. This is the distance between the actual master position (converted with drive factor and offset) and the actual position of the follower. The result is shown in UU.</td></tr>
<tr><td>[3458]</td><td>Actual velocity</td><td>The actual velocity in UU/s. Corresponds to AVEL command.</td></tr>
</table>
</div>

<span id="page-59"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3459]</td><td>Actual master velocity</td><td>The actual velocity master in qc/s. Corresponds to MAVEL command.</td></tr>
<tr><td>[3460]</td><td>Synchronizing status</td><td>Flag to query synchronization status. Corresponds to SYNCSTAT command.</td></tr>
<tr><td>[3461]</td><td>Axis status</td><td></td></tr>
<tr><td>[3462]</td><td>Program status</td><td></td></tr>
<tr><td>[3464]</td><td>MCO 302 status</td><td></td></tr>
<tr><td>[3465]</td><td>MCO 302 control</td><td></td></tr>
<tr><td>[3466]</td><td>SPI error counter</td><td></td></tr>
<tr><td>[3470]</td><td>MCO alarm word 1</td><td></td></tr>
<tr><td>[3471]</td><td>MCO alarm word 2</td><td></td></tr>
<tr><td>[4027]</td><td>Back EMF voltage</td><td></td></tr>
<tr><td>[4029]</td><td>B-EMF protection log readout</td><td>To log events when B-EMF protection is disabled. This is a readout parameter to retrieve the data at a later point.</td></tr>
<tr><td>[4235]</td><td>S-CRC value</td><td>NOTE: This option is only available in FC 302 with IMC software version 49.1X or newer.</td></tr>
<tr><td>[4280]</td><td>Safe option status</td><td></td></tr>
<tr><td>[4281]</td><td>Safe option status 2</td><td></td></tr>
<tr><td>[4282]</td><td>Safe control word</td><td>NOTE: This option is only available in FC 302 with IMC software version 49.1X or newer.</td></tr>
<tr><td>[4283]</td><td>Safe status word</td><td>NOTE: This option is only available in FC 302 with IMC software version 49.1X or newer.</td></tr>
<tr><td>[4285]</td><td>Active safe func.</td><td></td></tr>
<tr><td>[4286]</td><td>Safe option info</td><td></td></tr>
<tr><td>[4427]</td><td>Estimated D-axis inductance (Ld)</td><td>When [5] 1st start check motor or [6] Every st. check motor is selected in parameter 1-47 Torque Calibration, the last estimated Ld is shown.</td></tr>
<tr><td>[4429]</td><td>Estimated back EMF at 1000 RPM</td><td>When [5] 1st start check motor or [6] Every st. check motor is selected in parameter 1-47 Torque Calibration, the last estimated Back EMF at 1000 RPM is shown.</td></tr>
<tr><td>[4521]</td><td>Status</td><td></td></tr>
<tr><td>[4522]</td><td>Progress</td><td></td></tr>
<tr><td>[4523]</td><td>Baseline failure</td><td></td></tr>
<tr><td>[4589]</td><td>Cavitation [%]</td><td></td></tr>
<tr><td>[4590]</td><td>Stator [%]</td><td></td></tr>
<tr><td>[4591]</td><td>Load [%]</td><td></td></tr>
</table>
</div>

![](../../_img/p0059-02.png){width=720px}

<span id="page-60"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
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
<tr><td>[4916]</td><td>Baseline progress</td><td></td></tr>
</table>
</div>

## 0-21 Display Line 1.2 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, center position.

## 0-22 Display Line 1.3 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, right position.

## 0-23 Display Line 2 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 2.

## 0-24 Display Line 3 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 3.

## 0-25 My Personal Menu

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Array [50]</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Define up to 50 parameters to appear in the _Q1 Personal Menu_ , accessible via the [ _Quick Menu_ ] key on the LCP. The parameters are shown in the _Q1 Personal Menu_ in the order they are programmed into this array parameter. Delete parameters by setting the value to 0000. For example, this can be used to provide quick, simple access to just 1 or up to 50 parameters, which require changing on a regular basis (for example, for plant maintenance reasons) or by an OEM to enable simple commissioning of their equipment.
