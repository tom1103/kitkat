# 5.16 Parameter Group 15- Drive Information

## 5.16.1 15-0* Operating Data

#### 15-00 Operating Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View for how many hours the drive has run. The value is saved when the drive is turned off.

#### 15-01 Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View how many hours the motor has run. Reset the counter in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.

#### 15-02 kWh Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kWh</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>75</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Register the power consumption of the motor as an average value over 1 hour. Reset the counter in parameter 15-06 Reset kWh Counter.

<span id="page-368"></span>

#### 15-03 Power Up's

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the number of times the drive has been powered up.

#### 15-04 Over Temp's

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the number of drive temperature faults.

#### 15-05 Over Volt's

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the number of drive overvoltage events.

#### 15-06 Reset kWh Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>No reset of the kWh counter is required.</td></tr>
<tr><td>[1]</td><td>Reset counter</td><td>Press [OK] to reset the kWh counter to 0 (see parameter 15-02 kWh Counter). The reset date is stored in parameter 15-28 kWh Counter Reset Time.</td></tr>
</table>
</div>

#### 15-07 Reset Running Hours Counter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Do not reset</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Do not reset</td><td>No reset of the running hours and the number of starts counter is required.</td></tr>
<tr><td>[1]</td><td>Reset counter</td><td>To reset the running hours and the number of starts counter to<br>0, select [1] Reset and press [OK] (see parameter 15-01 Running Hours and parameter 15-08 Number of starts). The reset date is stored in parameter 15-29 Running Hour Reset Time.</td></tr>
</table>
</div>

<span id="page-369"></span>

#### 15-08 Number of Starts

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the number of times the motor has been started. The counter can be reset in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.

## 5.16.2 15-1* Data Log Settings

The data log enables continuous logging of up to 4 data sources (parameter 15-10 Logging Source) at individual rates (parameter 15-11 Logging Interval). A trigger event (parameter 15-12 Trigger Event) and window (parameter 15-14 Samples Before Trigger) are used to start and stop the logging conditionally.

#### 15-10 Logging Source

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] None</td><td><strong>Parameter type:</strong></td><td>Option, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the variables to be logged.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>None</td><td></td></tr>
<tr><td>[15]</td><td>Readout: Actual setup</td><td></td></tr>
<tr><td>[17]</td><td>Active emergency mode setup</td><td></td></tr>
<tr><td>[1397]</td><td>Alert alarm word</td><td></td></tr>
<tr><td>[1398]</td><td>Alert warning word</td><td></td></tr>
<tr><td>[1399]</td><td>Alert status word</td><td></td></tr>
<tr><td>[1600]</td><td>Control word</td><td></td></tr>
<tr><td>[1601]</td><td>Reference [Unit]</td><td></td></tr>
<tr><td>[1602]</td><td>Reference [%]</td><td></td></tr>
<tr><td>[1603]</td><td>Status word</td><td></td></tr>
<tr><td>[1610]</td><td>Power [kW]</td><td></td></tr>
<tr><td>[1611]</td><td>Power [hp]</td><td></td></tr>
<tr><td>[1612]</td><td>Motor voltage</td><td></td></tr>
<tr><td>[1613]</td><td>Frequency</td><td></td></tr>
<tr><td>[1614]</td><td>Motor current</td><td></td></tr>
<tr><td>[1616]</td><td>Torque [Nm]</td><td></td></tr>
<tr><td>[1617]</td><td>Speed [RPM]</td><td></td></tr>
<tr><td>[1618]</td><td>Motor thermal</td><td></td></tr>
<tr><td>[1620]</td><td>Motor angle</td><td></td></tr>
<tr><td>[1622]</td><td>Torque [%]</td><td></td></tr>
<tr><td>[1624]</td><td>Calibrated Stator Resistance</td><td></td></tr>
</table>
</div>

![](../_img/p0369-10.png){width=702px}

<span id="page-370"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1626]</td><td>Power filtered [kW]</td><td></td></tr>
<tr><td>[1627]</td><td>Power filtered [hp]</td><td></td></tr>
<tr><td>[1630]</td><td>DC link voltage</td><td></td></tr>
<tr><td>[1632]</td><td>Brake energy /s</td><td></td></tr>
<tr><td>[1633]</td><td>Brake energy average</td><td></td></tr>
<tr><td>[1634]</td><td>Heatsink temp.</td><td></td></tr>
<tr><td>[1635]</td><td>Inverter thermal</td><td></td></tr>
<tr><td>[1644]</td><td>Speed Error [RPM]</td><td></td></tr>
<tr><td>[1645]</td><td>Motor phase U current</td><td></td></tr>
<tr><td>[1646]</td><td>Motor phase V current</td><td></td></tr>
<tr><td>[1647]</td><td>Motor phase W current</td><td></td></tr>
<tr><td>[1648]</td><td>Speed ref. after ramp [RPM]</td><td></td></tr>
<tr><td>[1650]</td><td>External reference</td><td></td></tr>
<tr><td>[1652]</td><td>Feedback [Unit]</td><td></td></tr>
<tr><td>[1654]</td><td>Feedback 1 [Unit]</td><td></td></tr>
<tr><td>[1655]</td><td>Feedback 2 [Unit]</td><td></td></tr>
<tr><td>[1656]</td><td>Feedback 3 [Unit]</td><td></td></tr>
<tr><td>[1659]</td><td>Adjusted setpoint</td><td></td></tr>
<tr><td>[1660]</td><td>Digital input</td><td></td></tr>
<tr><td>[1662]</td><td>Analog input 53</td><td></td></tr>
<tr><td>[1664]</td><td>Analog input 54</td><td></td></tr>
<tr><td>[1665]</td><td>Analog output 42 [mA]</td><td></td></tr>
<tr><td>[1666]</td><td>Digital output [bin]</td><td></td></tr>
<tr><td>[1675]</td><td>Analog in X30/11</td><td></td></tr>
<tr><td>[1676]</td><td>Analog in X30/12</td><td></td></tr>
<tr><td>[1677]</td><td>Analog out X30/8 [mA]</td><td></td></tr>
<tr><td>[1687]</td><td>Bus readout alarm/warning</td><td></td></tr>
<tr><td>[1689]</td><td>Configurable alarm/warning word</td><td></td></tr>
<tr><td>[1690]</td><td>Alarm word</td><td></td></tr>
<tr><td>[1691]</td><td>Alarm word 2</td><td></td></tr>
<tr><td>[1692]</td><td>Warning word</td><td></td></tr>
<tr><td>[1693]</td><td>Warning word 2</td><td></td></tr>
<tr><td>[1694]</td><td>Ext. status word</td><td></td></tr>
<tr><td>[1695]</td><td>Ext. status word 2</td><td></td></tr>
<tr><td>[1697]</td><td>Alarm word 3</td><td></td></tr>
<tr><td>[1698]</td><td>Warning word 3</td><td></td></tr>
<tr><td>[1699]</td><td>Ext. status word 3</td><td></td></tr>
</table>
</div>

![](../_img/p0370-02.png){width=702px}

<span id="page-371"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1830]</td><td>Analog input X42/1</td><td></td></tr>
<tr><td>[1831]</td><td>Analog input X42/3</td><td></td></tr>
<tr><td>[1832]</td><td>Analog input X42/5</td><td></td></tr>
<tr><td>[1833]</td><td>Analog out X42/7 [V]</td><td></td></tr>
<tr><td>[1834]</td><td>Analog out X42/9 [V]</td><td></td></tr>
<tr><td>[1835]</td><td>Analog out X42/11 [V]</td><td></td></tr>
<tr><td>[1840]</td><td>Analog input X49/1</td><td></td></tr>
<tr><td>[1841]</td><td>Analog input X49/3</td><td></td></tr>
<tr><td>[1842]</td><td>Analog input X49/5</td><td></td></tr>
<tr><td>[1843]</td><td>Analog out X49/7</td><td></td></tr>
<tr><td>[1844]</td><td>Analog out X49/9</td><td></td></tr>
<tr><td>[1845]</td><td>Analog out X49/11</td><td></td></tr>
<tr><td>[1846]</td><td>X49 digital output [bin]</td><td></td></tr>
<tr><td>[1850]</td><td>Sensorless readout [unit]</td><td></td></tr>
<tr><td>[1860]</td><td>Digital input 2</td><td></td></tr>
<tr><td>[1866]</td><td>Actual switching frequency</td><td></td></tr>
<tr><td>[1867]</td><td>Alarm word 4</td><td></td></tr>
<tr><td>[1868]</td><td>Warning word 4</td><td></td></tr>
<tr><td>[2791]</td><td>Cascade reference</td><td></td></tr>
<tr><td>[3110]</td><td>Bypass status word</td><td></td></tr>
</table>
</div>

![](../_img/p0371-02.png){width=362px}

#### 15-11 Logging Interval

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Time diff wo DateID[4]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the interval in ms between each sampling of the variables to be logged.

#### 15-12 Trigger Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] False</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the trigger event. When the trigger event occurs, a window is applied to freeze the log. The log then retains a specified percentage of samples before the occurrence of the trigger event (parameter 15-14 Samples Before Trigger).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>False</td><td></td></tr>
<tr><td>[1]</td><td>True</td><td></td></tr>
<tr><td>[2]</td><td>Running</td><td></td></tr>
</table>
</div>

![](../_img/p0371-10.png){width=701px}

<span id="page-372"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[3]</td><td>In range</td><td></td></tr>
<tr><td>[4]</td><td>On reference</td><td></td></tr>
<tr><td>[5]</td><td>Torque limit</td><td></td></tr>
<tr><td>[6]</td><td>Current limit</td><td></td></tr>
<tr><td>[7]</td><td>Out of current range</td><td></td></tr>
<tr><td>[8]</td><td>Below I low</td><td></td></tr>
<tr><td>[9]</td><td>Above I high</td><td></td></tr>
<tr><td>[10]</td><td>Out of speed range</td><td></td></tr>
<tr><td>[11]</td><td>Below speed low</td><td></td></tr>
<tr><td>[12]</td><td>Above speed high</td><td></td></tr>
<tr><td>[13]</td><td>Out of feedb. range</td><td></td></tr>
<tr><td>[14]</td><td>Below feedb. low</td><td></td></tr>
<tr><td>[15]</td><td>Above feedb. high</td><td></td></tr>
<tr><td>[16]</td><td>Thermal warning</td><td></td></tr>
<tr><td>[17]</td><td>Mains out of range</td><td></td></tr>
<tr><td>[18]</td><td>Reversing</td><td></td></tr>
<tr><td>[19]</td><td>Warning</td><td></td></tr>
<tr><td>[20]</td><td>Alarm (trip)</td><td></td></tr>
<tr><td>[21]</td><td>Alarm (trip lock)</td><td></td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td></td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td></td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td></td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td></td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td></td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td></td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td></td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td></td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td></td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td></td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td></td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td></td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td></td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td></td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td></td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td></td></tr>
</table>
</div>

![](../_img/p0372-02.png){width=701px}

<span id="page-373"></span>

#### 15-13 Logging Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Log always</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Log always</td><td>Select [0] Log always for continuous logging.</td></tr>
<tr><td>[1]</td><td>Log once on trigger</td><td>Select [1] Log once on trigger to start and stop logging conditionally using parameter 15-12 Trigger Event and parameter 15-14 Samples Before Trigger.</td></tr>
</table>
</div>

#### 15-14 Samples Before Trigger

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>50</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Before a trigger event, enter the percentage of all samples which should be retained in the log. See also parameter 15-12 Trigger Event and parameter 15-13 Logging Mode.

#### 15-15 Info Message: "Service Log Full"

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Disabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

See Service log. By enabling this parameter, a text message is shown in the drive when the service log runs full: _Clear logs, Service log full: 28 [M26]_ . The message recommends to clear the log.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Disabled</td><td></td></tr>
<tr><td>[1]</td><td>Enabled</td><td>Enable message.</td></tr>
</table>
</div>

![](../_img/p0373-10.png){width=362px}

#### 15-17 Service Log Trigger Alarm

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0=Off - 9999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter alarm number that triggers the Service Log write to flash. By default Service Log will log motor specific data during motor related alarms. Using Displayline parameters 0-20 Display Line 1.1 Small, 0-21 Display Line 1.2 Small, and 0-22 Display Line 1.3 small with current parameter, the Service Log can be configured for custom data logging events.

#### 15-18 Service Log Trigger SLC

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] False</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0373-16.png){width=701px}

<span id="page-374"></span>

The service log can be used for troubleshooting. The SLC operands trigger the service log when an event occurs. The maximum numbers of service logs is 24. To clear the service logs, use parameter 14-22 Operation Mode followed by a power cycle.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>False</td><td></td></tr>
<tr><td>[18]</td><td>Reversing</td><td></td></tr>
<tr><td>[19]</td><td>Warning</td><td></td></tr>
<tr><td>[22]</td><td>Comparator 0</td><td></td></tr>
<tr><td>[23]</td><td>Comparator 1</td><td></td></tr>
<tr><td>[24]</td><td>Comparator 2</td><td></td></tr>
<tr><td>[25]</td><td>Comparator 3</td><td></td></tr>
<tr><td>[26]</td><td>Logic rule 0</td><td></td></tr>
<tr><td>[27]</td><td>Logic rule 1</td><td></td></tr>
<tr><td>[28]</td><td>Logic rule 2</td><td></td></tr>
<tr><td>[29]</td><td>Logic rule 3</td><td></td></tr>
<tr><td>[30]</td><td>SL time-out 0</td><td></td></tr>
<tr><td>[31]</td><td>SL time-out 1</td><td></td></tr>
<tr><td>[32]</td><td>SL time-out 2</td><td></td></tr>
<tr><td>[33]</td><td>Digital input DI18</td><td></td></tr>
<tr><td>[34]</td><td>Digital input DI19</td><td></td></tr>
<tr><td>[35]</td><td>Digital input DI27</td><td></td></tr>
<tr><td>[36]</td><td>Digital input DI29</td><td></td></tr>
<tr><td>[37]</td><td>Digital input DI32</td><td></td></tr>
<tr><td>[38]</td><td>Digital input DI33</td><td></td></tr>
<tr><td>[50]</td><td>Comparator 4</td><td></td></tr>
<tr><td>[51]</td><td>Comparator 5</td><td></td></tr>
<tr><td>[60]</td><td>Logic rule 4</td><td></td></tr>
<tr><td>[61]</td><td>Logic rule 5</td><td></td></tr>
<tr><td>[70]</td><td>SL time-out 3</td><td></td></tr>
<tr><td>[71]</td><td>SL time-out 4</td><td></td></tr>
<tr><td>[72]</td><td>SL time-out 5</td><td></td></tr>
<tr><td>[73]</td><td>SL time-out 6</td><td></td></tr>
<tr><td>[74]</td><td>SL time-out 7</td><td></td></tr>
<tr><td>[90]</td><td>ECB drive mode</td><td></td></tr>
<tr><td>[91]</td><td>ECB bypass mode</td><td></td></tr>
<tr><td>[94]</td><td>RS flipflop 0</td><td></td></tr>
<tr><td>[95]</td><td>RS flipflop 1</td><td></td></tr>
<tr><td>[96]</td><td>RS flipflop 2</td><td></td></tr>
<tr><td>[97]</td><td>RS flipflop 3</td><td></td></tr>
</table>
</div>

![](../_img/p0374-03.png){width=701px}

<span id="page-375"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[98]</td><td>RS flipflop 4</td><td></td></tr>
<tr><td>[99]</td><td>RS flipflop 5</td><td></td></tr>
<tr><td>[100]</td><td>RS flipflop 6</td><td></td></tr>
<tr><td>[101]</td><td>RS flipflop 7</td><td></td></tr>
<tr><td>[228]</td><td>Comparator 6</td><td></td></tr>
<tr><td>[229]</td><td>Comparator 7</td><td></td></tr>
<tr><td>[230]</td><td>Comparator 8</td><td></td></tr>
<tr><td>[231]</td><td>Comparator 9</td><td></td></tr>
<tr><td>[232]</td><td>Logic rule 6</td><td></td></tr>
<tr><td>[233]</td><td>Logic rule 7</td><td></td></tr>
<tr><td>[234]</td><td>Logic rule 8</td><td></td></tr>
<tr><td>[235]</td><td>Logic rule 9</td><td></td></tr>
<tr><td>[236]</td><td>SL time-out 8</td><td></td></tr>
<tr><td>[237]</td><td>SL time-out 9</td><td></td></tr>
<tr><td>[238]</td><td>RS flipflop 8</td><td></td></tr>
<tr><td>[239]</td><td>RS flipflop 9</td><td></td></tr>
<tr><td>[240]</td><td>SL digital output A</td><td></td></tr>
<tr><td>[241]</td><td>SL digital output B</td><td></td></tr>
<tr><td>[242]</td><td>SL digital output C</td><td></td></tr>
<tr><td>[243]</td><td>SL digital output D</td><td></td></tr>
<tr><td>[244]</td><td>SL digital output E</td><td></td></tr>
<tr><td>[245]</td><td>SL digital output F</td><td></td></tr>
</table>
</div>

## 5.16.3 Service Log

The service log function saves detailed log information of a 5-second interval when alarms occur. Service technicians can analyze this information to troubleshoot and optimize the drive.

The drive can save up to 24 service log records in the flash memory. To receive a warning when the service log is full, set parameter 15-15 Info Message: "Service Log Full" to [1] Enable. To read the current number of records in the memory, check parameter 16-42 Service Log Counter.

#### Sampling rate

There are 2 periods with different sampling rates:

- Slow samples: 20 samples at a rate of 250 ms resulting in 5 s of history before the trip.

- Fast samples: 50 samples at a rate of 5 ms resulting in 250 ms of detailed history before the trip.

**NOTE:** To enable the real-time clock (RTC) stamp, use the real-time clock module. If real-time clock is not available, the operating time in parameter 15-32 Fault Log: Time is recorded.

<span id="page-376"></span>

**Table 43: Logged Channels**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Polling</strong></th><th><strong>Color</strong></th><th><strong>Name</strong></th></tr>
<tr><td>CH 1</td><td>Light gray</td><td>Frequency</td></tr>
<tr><td>CH 2</td><td>Dark gray</td><td>Speed [RPM]</td></tr>
<tr><td>CH 3</td><td>Red</td><td>Reference [%]</td></tr>
<tr><td>CH 4</td><td>Orange</td><td>DC-link voltage</td></tr>
<tr><td>CH 5</td><td>Yellow</td><td>Motor current</td></tr>
<tr><td>CH 6</td><td>Khaki</td><td>Motor voltage</td></tr>
<tr><td>CH 7</td><td>Light green</td><td>Control word</td></tr>
<tr><td>CH 8</td><td>Light blue</td><td>Status word</td></tr>
<tr><td>CH 9</td><td>Dark blue</td><td>[20] Operating hours</td></tr>
<tr><td>CH 10</td><td>Purple</td><td>[21] Running hours</td></tr>
<tr><td>CH 11</td><td>Magenta</td><td>[22] kWh counter</td></tr>
</table>
</div>

Channels 1–8 are fixed channels with unfiltered signals and cannot be changed. Channels 9–11 are filtered and refer to parameters 0–20 to 0–22, which are reflected in the 3 upper lines in the LCP.

## 5.16.4 Clearing the Service Log

The flash memory stores up to 24 records. To save new logs, clear the service log memory.

Save the service log records using the VLT® Motion Control Tool MCT 10 before clearing the service log.

The service log is stored in EEPROM in the control card and will be erased by initialization, that is when changing the power card. Before changing the power card:

**1.** Click the Service Log icon to read the service log from the drive.

**2.** Copy parameters to a project in MCT 10.

**3.** Save the parameters including the service log in the project.

   - **a.** When loading the parameters back into the drive, the service log is not included.

**4.** Clear the service log after a commissioning to remove any alarms that occurred during testing.

#### Procedure

**1.** Select option [5] Clear Service Log in parameter 14-22 Operation Mode.

**2.** Power cycle the drive. Clearing the service log extends the power-up time by approximately 1 s.

## 5.16.5 Service Log Indication

Parameter 16-42 Service Log Counter shows the number of service logs stored in the memory.

The drive indicates a full service log memory in 1 of the following ways:

- The LCP shows the message: _Clear logs Service log full: 28 [M26]_ .

- Bit 25 is set high in parameter 16-96 Maintenance Word (0x2000000).

Performing the drive initialization does not clear the service log memory.

## 5.16.6 Reading the Service Log Information

See the VLT® Motion Control Tool MCT 10 to read the service log information.

<span id="page-377"></span>

#### Procedure

**1.** Open the MCT 10 software.

**2.** Select a drive.

**3.** Select the Service Log plug-in.

**4.** Click _Read from drive_ .

![](../_img/p0377-06.png){width=638px}

*Figure 90: MCT 10, Read From Drive*

The service log view in MCT 10 looks as shown in <u>Figure 91. Use the cursor to view the detailed readings at a specific time.</u>

![](../_img/p0377-08.png){width=638px}

*Figure 91: Service Log View, 5 s*

Use the zoom function to focus on the last 250 ms before the fault.

## 5.16.7 Alarms that Trigger a Service Log Record

**Table 44: Alarms Triggering a Service Log Record**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Alarm title</strong></th></tr>
<tr><td>4</td><td>Mains phase loss</td></tr>
<tr><td>5</td><td>DC voltage high</td></tr>
<tr><td>6</td><td>DC voltage low</td></tr>
</table>
</div>

<span id="page-378"></span>

**Table 44: Alarms Triggering a Service Log Record - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>#</strong></th><th><strong>Alarm title</strong></th></tr>
<tr><td>7</td><td>DC overvolt</td></tr>
<tr><td>8</td><td>DC undervolt</td></tr>
<tr><td>9</td><td>Inverter overld.</td></tr>
<tr><td>10</td><td>Motor ETR over</td></tr>
<tr><td>12</td><td>Torque limit</td></tr>
<tr><td>13</td><td>Over current</td></tr>
<tr><td>14</td><td>Earth (ground) fault</td></tr>
<tr><td>16</td><td>Short circuit</td></tr>
<tr><td>18</td><td>Start failed</td></tr>
<tr><td>25</td><td>Brake resistor</td></tr>
<tr><td>26</td><td>Brake overload</td></tr>
<tr><td>27</td><td>Brake IGBT</td></tr>
<tr><td>28</td><td>Brake check</td></tr>
<tr><td>30</td><td>U phase loss</td></tr>
<tr><td>31</td><td>V phase loss</td></tr>
<tr><td>32</td><td>W phase loss</td></tr>
<tr><td>36</td><td>Mains failure</td></tr>
<tr><td>37</td><td>Phase imbalance</td></tr>
<tr><td>44</td><td>Earth (ground) fault AL44</td></tr>
<tr><td>45</td><td>Earth (ground) fault 2</td></tr>
<tr><td>59</td><td>Current</td></tr>
</table>
</div>

**NOTE:** If an alarm has 2 states (warning/alarm), it only triggers a service log record when going into the alarm state.

## 5.16.8 15-2* Historic Log

View up to 50 logged data items via the array parameters in this parameter group. Data is logged every time an event occurs (not to be confused with SLC events). Events in this context are defined as a change in 1 of the following areas:

- Digital inputs

- Digital outputs

- Warning word

- Alarm word

- Status word

- Control word

- Extended status word

<span id="page-379"></span>

Events are logged with value and time stamp in ms. The time interval between 2 events depends on how often events occur (maximum once every scan time). Data logging is continuous, but if an alarm occurs, the log is saved and the values can be viewed on the display. This feature is useful, for example when carrying out service following a trip. View the historic log contained in this parameter via the serial communication port or via the display.

### 15-20 Historic Log: Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [50]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the event type of the logged events.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No event</td></tr>
<tr><td>[1]</td><td>Digital input</td></tr>
<tr><td>[2]</td><td>Digital output</td></tr>
<tr><td>[3]</td><td>Warning word</td></tr>
<tr><td>[4]</td><td>Alarm word</td></tr>
<tr><td>[5]</td><td>Status word</td></tr>
<tr><td>[6]</td><td>Control word</td></tr>
<tr><td>[7]</td><td>Extended status word</td></tr>
<tr><td>[8]</td><td>Warning word 2</td></tr>
<tr><td>[9]</td><td>Alarm word 2</td></tr>
<tr><td>[10]</td><td>Extended status word 2</td></tr>
<tr><td>[11]</td><td>Warning word 3</td></tr>
<tr><td>[12]</td><td>Alarm word 3</td></tr>
<tr><td>[13]</td><td>Extended status word 3</td></tr>
<tr><td>[14]</td><td>Alarm word 4</td></tr>
<tr><td>[15]</td><td>Warning word 4</td></tr>
</table>
</div>

![](../_img/p0379-06.png){width=532px}

### 15-21 Historic Log: Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [50]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the value of the logged event. Interpret the event values as below:

Digital input Decimal value. See parameter 16-60 Digital Input for a description after converting to binary value.

Digital output (not monitored in this SW release) Decimal value. See parameter 16-66 Digital Output [bin] for a description after converting to binary value.

Warning word Decimal value. See parameter 16-92 Warning Word for a description.

<span id="page-380"></span>

Alarm word Status word

Control word

Decimal value. See parameter 16-90 Alarm Word for a description. Decimal value. See parameter 16-03 Status Word for a description after converting to binary value. Decimal value. See parameter 16-00 Control Word for a description.

Extended status word Decimal value. See parameter 16-94 Ext. Status Word for a description.

### 15-22 Historic log: Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ms</td><td><strong>Parameter type:</strong></td><td>Readout, Array [50]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the time at which the logged event occurred. Time is measured in ms since drive start. This is an array parameter containing event times 0-49.

### 15-23 Historic Log: Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [50]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Array parameter; Date & Time 0 – 49. This parameter shows which time the logged event occurred.

## 5.16.9 15-2* Operating Data Log

### 15-28 kWh Counter Reset Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the date and time for the last kWh counter reset.

### 15-29 Running Hour Reset Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the date and time for the last running hour counter reset.

## 5.16.10 15-3* Alarm Log

Parameters in this group are array parameters where up to 10 fault logs can be viewed. 0 is the most recently logged data and 9 is the oldest. Fault codes, values, and time stamps can be viewed for all logged data.

### 15-30 Alarm Log: Error Code

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0380-22.png){width=701px}

<span id="page-381"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the error code and look up its meaning in 6.1.2 <u>Alarm/Warning Code List in the chapter</u> _Troubleshooting_ .

### 15-31 Alarm Log: Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View an extra description of the error. This parameter is mostly used with _alarm 38, internal fault_ .

### 15-32 Alarm Log: Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the time when the logged event occurred. Time is measured in seconds from the start-up of the drive.

### 15-33 Alarm Log: Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Array parameter; Date & Time [0]–[9]: This parameter shows when the logged event occurred.

### 15-34 Alarm Log: Setpoint

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ProcessCtrlUnit</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the status of the alarm:

l 0 = Alarm inactive

l 1 = Alarm active

### 15-35 Alarm Log: Feedback

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ProcessCtrlUnit</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows at which time the logged event occurred. Time is measured in seconds from the start-up of the drive.

### 15-36 Alarm Log: Current Demand

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-382"></span>

View an extra description of an error. This parameter is mostly used in combination with _alarm 38, Internal Fault_ .

### 15-37 Alarm Log: Current Demand

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0]</td><td><strong>Parameter type:</strong></td><td>Option, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td></td><td></td></tr>
<tr><td>[1]</td><td>%</td><td></td></tr>
<tr><td>[5]</td><td>PPM</td><td></td></tr>
<tr><td>[10]</td><td>l/min</td><td></td></tr>
<tr><td>[11]</td><td>RPM</td><td></td></tr>
<tr><td>[12]</td><td>Pulse/s</td><td></td></tr>
<tr><td>[20]</td><td>l/s</td><td></td></tr>
<tr><td>[21]</td><td>l/min</td><td></td></tr>
<tr><td>[22]</td><td>l/h</td><td></td></tr>
<tr><td>[23]</td><td>m<sup>3</sup>/s</td><td></td></tr>
<tr><td>[24]</td><td>m<sup>3</sup>/min</td><td></td></tr>
<tr><td>[25]</td><td>m<sup>3</sup>/h</td><td></td></tr>
<tr><td>[30]</td><td>kg/s</td><td></td></tr>
<tr><td>[31]</td><td>kg/min</td><td></td></tr>
<tr><td>[32]</td><td>kg/h</td><td></td></tr>
<tr><td>[33]</td><td>t/min</td><td></td></tr>
<tr><td>[34]</td><td>t/h</td><td></td></tr>
<tr><td>[40]</td><td>m/s</td><td></td></tr>
<tr><td>[41]</td><td>m/min</td><td></td></tr>
<tr><td>[45]</td><td>m</td><td></td></tr>
<tr><td>[60]</td><td>°C</td><td></td></tr>
<tr><td>[70]</td><td>mbar</td><td></td></tr>
<tr><td>[71]</td><td>bar</td><td></td></tr>
<tr><td>[72]</td><td>Pa</td><td></td></tr>
<tr><td>[73]</td><td>kPa</td><td></td></tr>
<tr><td>[74]</td><td>m WG</td><td></td></tr>
<tr><td>[75]</td><td>mm HG</td><td></td></tr>
<tr><td>[80]</td><td>kW</td><td></td></tr>
<tr><td>[120]</td><td>GPM</td><td></td></tr>
<tr><td>[121]</td><td>gal/s</td><td></td></tr>
<tr><td>[122]</td><td>gal/min</td><td></td></tr>
</table>
</div>

<span id="page-383"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[123]</td><td>gal/h</td><td></td></tr>
<tr><td>[124]</td><td>CFM</td><td></td></tr>
<tr><td>[125]</td><td>ft<sup>3</sup>/s</td><td></td></tr>
<tr><td>[126]</td><td>ft<sup>3</sup>/min</td><td></td></tr>
<tr><td>[127]</td><td>ft<sup>3</sup>/h</td><td></td></tr>
<tr><td>[130]</td><td>lb/s</td><td></td></tr>
<tr><td>[131]</td><td>lb/min</td><td></td></tr>
<tr><td>[132]</td><td>lb/h</td><td></td></tr>
<tr><td>[140]</td><td>ft/s</td><td></td></tr>
<tr><td>[141]</td><td>ft/min</td><td></td></tr>
<tr><td>[145]</td><td>ft</td><td></td></tr>
<tr><td>[160]</td><td>°F</td><td></td></tr>
<tr><td>[170]</td><td>psi</td><td></td></tr>
<tr><td>[171]</td><td>lb/in<sup>2</sup></td><td></td></tr>
<tr><td>[172]</td><td>in WG</td><td></td></tr>
<tr><td>[173]</td><td>ft WG</td><td></td></tr>
<tr><td>[174]</td><td>in HG</td><td></td></tr>
<tr><td>[180]</td><td>HP</td><td></td></tr>
</table>
</div>

![](../_img/p0383-02.png){width=362px}

### 15-38 Alarm Log: Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual motor speed value when the logged event occurred.

## 5.16.11 15-4* Drive Identification

Parameters containing read-only information about the hardware and software configuration in the drive.

### 15-40 FC Type

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[6]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the drive type. The readout is identical to the drive power field of the type code definition, characters 1–6.

### 15-41 Power Section

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0383-13.png){width=701px}

<span id="page-384"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the power section. The readout is identical to the drive power field of the type code definition, characters 7–10.

### 15-42 Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the voltage. The readout is identical to the drive power field of the type code definition, characters 11-12.

### 15-43 Software Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[5]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the combined SW version (or package version) consisting of power SW and control SW.

### 15-44 Ordered Typecode String

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[40]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the type code string used for reordering the drive in its original configuration.

### 15-45 Actual Typecode String

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[40]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual type code string.

### 15-46 Frequency Converter Ordering No

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[8]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the 8-digit code number used for reordering the drive in its original configuration. To restore the order number after the power card exchange, see parameter 14-29 Service Code.

### 15-47 Power Card Ordering No

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[8]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the power card code number.

<span id="page-385"></span>

### 15-48 LCP ID No

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the LCP ID number.

### 15-49 SW ID Control Card

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the control card software version number.

### 15-50 SW ID Power Card

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the power card software version number.

### 15-51 Frequency Converter Serial Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 10</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[10]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the drive serial number.

### 15-53 Power Card Serial Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[19]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the power card serial number.

### 15-54 Config File Name

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[16]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the special configuration file names.

### 15-58 Smart Setup Filename

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0385-20.png){width=701px}

<span id="page-386"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>VisStr[16]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the Smart Setup file name.

### 15-59 Filename

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[16]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the currently used customer-specific initial values (CSIV) file name.

## 5.16.12 15-6* Option Ident.

This read-only parameter group contains information about the hardware and software configuration of the options installed in slots A, B, C0, and C1.

### 15-60 Option Mounted

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[30]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the type of installed option.

### 15-61 Option SW Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the installed option software version.

### 15-62 Option Ordering No

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[8]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the code number for the installed options.

### 15-63 Option Serial No

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[18]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the installed option serial number.

### 15-64 Application Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0386-21.png){width=701px}

<span id="page-387"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>VisStr[30]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View application version that is running in options installed in slots A, B, C0, and C1.

### 15-70 Option in Slot A

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[30]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the type code string for the option installed in slot A and a translation of the type code string. For example, for type code string _AX_ , the translation is _No option_ .

### 15-71 Slot A Option SW Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the software version for the option installed in slot A.

### 15-72 Option in Slot B

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[30]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the type code string for the option installed in slot B and a translation of the type code string. For example, for type code string _BX_ , the translation is _No option_ .

### 15-73 Slot B SW Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the software version for the option installed in slot B.

### 15-74 Option in Slot C0/E0

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[30]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the type code string for the option installed in slot C and a translation of the type code string. For example, for type code string _CXXXX_ , the translation is _No option_ .

### 15-75 Slot C0/E0 Option SW Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0387-19.png){width=701px}

<span id="page-388"></span>

View the software version for the option installed in slot C.

### 15-76 Option in Slot C1/E1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[30]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the type code string for the option installed in slot C1 and a translation of the type code string. For example, for type code string CXXXX, the translation is _No option_ .

### 15-77 Slot C1/E1 Option SW Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[20]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the software version for the installed option in option slot C.

### 15-80 Fan Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View for how many hours the heat sink fan has run (increments for every hour). The value is saved when the drive is turned off.

### 15-81 Preset Fan Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 h</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 99999 h</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>74</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the preset fan running hours counter, see parameter 15-80 Fan Running Hours. This parameter cannot be selected via the serial port RS-485.

### 15-87 kWh Counter Hires

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kWh</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>75</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Register the power consumption of the motor as an average value over 1 hour. Reset the counter in parameter 15-06 Reset kWh Counter. The decimal places are reset at power-up.

## 5.16.13 15-9* Parameter Info

### 15-92 Defined Parameters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter typa:</strong></td><td>Readout, Array [2000]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-389"></span>

View a list of all defined parameters in the drive. The list ends with 0.

### 15-93 Modified Parameters

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [1000]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View a list of the parameters that have been changed from their default setting. The list ends with 0. Changes may not be visible until up to 30 s after implementation.

### 15-94 Extended Version

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[65]</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View a list of SW build IDs in the drive. In a service case, Hotline can ask for SW build IDs.

### 15-98 Drive Identification

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[53]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter contains data used by the VLT® Motion Control Tool MCT 10.

### 15-99 Parameter Metadata

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [30]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter contains data used by the VLT® Motion Control Tool MCT 10.
