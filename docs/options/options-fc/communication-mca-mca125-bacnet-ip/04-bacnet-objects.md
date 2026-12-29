# 4 BACnet Objects

The following objects are supported by VLT® BACnet/IP MCA 125:

- Device

- Binary input

- Binary output

- Binary value

- Analog input

- Analog output

- Analog value

- Multistate value

- Loop

- Notification class

- Calendar

- Schedule

- Trend log

- Event enrollment

- CharacterString value

- Exception calendar

## 4.1 Object Specifications

### 4.1.1 BACnet AI Objects

**Table 6: AI Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Command-able</strong></th><th><strong>COV</strong></th><th><strong>Parameter</strong></th><th><strong>Unit</strong></th><th><strong>Unit change-able</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AI:0</td><td>Analog in-put 53</td><td>R</td><td>Yes</td><td>Yes</td><td>1662</td><td>%</td><td>No</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:1</td><td>Analog in-put 54</td><td>R</td><td>Yes</td><td>Yes</td><td>1664</td><td>%</td><td>No</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:2</td><td>Analog in X30/11</td><td>R</td><td>Yes</td><td>No</td><td>1675</td><td>%</td><td>No</td><td>MCB 101</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:3</td><td>Analog in X30/12</td><td>R</td><td>Yes</td><td>No</td><td>1676</td><td>%</td><td>No</td><td>MCB 101</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:4</td><td>Analog in X42/1</td><td>R</td><td>Yes</td><td>No</td><td>1830</td><td>V<sup>(1)(1)</sup></td><td>No</td><td>MCB 109</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:5</td><td>Analog in X42/3</td><td>R</td><td>Yes</td><td>No</td><td>1831</td><td>V<sup>(1)</sup></td><td>No</td><td>MCB 109</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:6</td><td>Analog in X42/5</td><td>R</td><td>Yes</td><td>No</td><td>1832</td><td>V<sup>(1)</sup></td><td>No</td><td>MCB 109</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:7</td><td>Analog in-put X48/2</td><td>R</td><td>Yes</td><td>No</td><td>1836</td><td>%</td><td>No</td><td>MCB 114</td><td>FC 102/FC 202</td></tr>
</table>
</div>

<span id="page-19"></span>

**Table 6: AI Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Command-able</strong></th><th><strong>COV</strong></th><th><strong>Parameter</strong></th><th><strong>Unit</strong></th><th><strong>Unit change-able</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AI:8</td><td>Analog in-put X48/4</td><td>R</td><td>Yes</td><td>No</td><td>1837</td><td>°C</td><td>Yes</td><td>MCB 114</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:9</td><td>Analog in-put X48/7</td><td>R</td><td>Yes</td><td>No</td><td>1838</td><td>°C</td><td>Yes</td><td>MCB 114</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:10</td><td>Analog in-put X48/10</td><td>R</td><td>Yes</td><td>No</td><td>1839</td><td>°C</td><td>Yes</td><td>MCB 114</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:11</td><td>Analog in-put X49/1</td><td>R</td><td>Yes</td><td>Yes</td><td>1840</td><td>V/A/T</td><td>Yes</td><td>MCB 115</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:12</td><td>Analog in-put X49/3</td><td>R</td><td>Yes</td><td>Yes</td><td>1841</td><td>V/A/T</td><td>Yes</td><td>MCB 115</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:13</td><td>Analog in-put X49/5</td><td>R</td><td>Yes</td><td>Yes</td><td>1842</td><td>V/A/T</td><td>Yes</td><td>MCB 115</td><td>FC 102/FC 202</td></tr>
<tr><td>AI:14</td><td>Pressure sensor 1</td><td>R</td><td>–</td><td>No</td><td>3126</td><td>Pascal</td><td>No</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AI:15</td><td>Pressure sensor 2</td><td>R</td><td>–</td><td>No</td><td>3127</td><td>Pascal</td><td>No</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AI:16</td><td>Pressure sensor 3</td><td>R</td><td>–</td><td>No</td><td>3128</td><td>Pascal</td><td>No</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AI:17</td><td>Pressure sensor 4</td><td>R</td><td>–</td><td>No</td><td>3129</td><td>Pascal</td><td>No</td><td>Control card</td><td>FC 102</td></tr>
</table>
</div>

_1) This unit is defined in parameters_ 26-00 Terminal X42/1 Mode _,_ 26-01 Terminal X42/3 Mode _, and_ 26-02 Terminal X42/5 Mode _. The unit cannot be changed from the BACnet._

### 4.1.2 BACnet AO Objects

**Table 7: AO Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Changeable units</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>AO:0</td><td>Terminal 42 output bus control</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>Yes</td><td>653</td><td>Control card</td></tr>
<tr><td>AO:1</td><td>Pulse out #27 bus con-trol</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>Yes</td><td>593</td><td>Control card</td></tr>
<tr><td>AO:2</td><td>Pulse out #29 bus con-trol</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>Yes</td><td>595</td><td>Control card</td></tr>
<tr><td>AO:3</td><td>Terminal X30/8 out-put bus con-trol</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>Yes</td><td>663</td><td>MCB 101</td></tr>
<tr><td>AO:4</td><td>Analog out-put X42/7</td><td>V</td><td>Yes</td><td>R/W</td><td>No</td><td>Yes</td><td>2643</td><td>MCB 109</td></tr>
</table>
</div>

![](_img/p0019-07.png){width=720px}

<span id="page-20"></span>

**Table 7: AO Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Changeable units</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>AO:5</td><td>Analog out-put X42/9</td><td>V</td><td>Yes</td><td>R/W</td><td>No</td><td>Yes</td><td>2653</td><td>MCB 109</td></tr>
<tr><td>AO:6</td><td>Analog out-put X42/11</td><td>V</td><td>Yes</td><td>R/W</td><td>No</td><td>Yes</td><td>2663</td><td>MCB 109</td></tr>
<tr><td>AO:7</td><td>Analog out-put X49/7</td><td>V</td><td>Yes</td><td>R/W</td><td>No</td><td>Yes</td><td>3644</td><td>MCB 115</td></tr>
<tr><td>AO:8</td><td>Analog out-put X49/9</td><td>V</td><td>Yes</td><td>R/W</td><td>No</td><td>Yes</td><td>3654</td><td>MCB 115</td></tr>
<tr><td>AO:9</td><td>Analog out-put X49/11</td><td>V</td><td>Yes</td><td>R/W</td><td>No</td><td>Yes</td><td>3664</td><td>MCB 115</td></tr>
<tr><td>AO:10</td><td>Analog out-put X45/1</td><td>V</td><td>Yes</td><td>R</td><td>No</td><td>Yes</td><td>1678</td><td>MCB 113</td></tr>
<tr><td>AO:11</td><td>Analog out-put X45/3</td><td>V</td><td>Yes</td><td>R</td><td>No</td><td>Yes</td><td>1679</td><td>MCB 113</td></tr>
</table>
</div>

### 4.1.3 BACnet AV Objects

**Table 8: AV Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:0</td><td>Speed act value</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>1682</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:1</td><td>Input refer-ence 1</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>Yes</td><td>1682</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:2</td><td>Input refer-ence 2</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>Yes</td><td>1682</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:3</td><td>Output speed</td><td>%</td><td>Yes</td><td>R</td><td>No</td><td>No</td><td>–</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:4</td><td>PID feed-back</td><td>%</td><td>No</td><td>R</td><td>No</td><td>No</td><td>–</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:5</td><td>Motor cur-rent</td><td>Amps</td><td>Yes</td><td>R</td><td>Yes</td><td>No</td><td>1614</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:6</td><td>Power</td><td>KW</td><td>Yes</td><td>R</td><td>Yes</td><td>No</td><td>1610</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:15</td><td>Motor ther-mal</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>1618</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:21</td><td>Operating hours</td><td>Hours</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1500</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:22</td><td>Running hours</td><td>Hours</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1501</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:23</td><td>kWh counter</td><td>kWh</td><td>Yes</td><td>R</td><td>No</td><td>No</td><td>1502</td><td>Control card</td><td>FC 102/FC 202</td></tr>
</table>
</div>

<span id="page-21"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:24</td><td>Motor volt-age</td><td>V</td><td>Yes</td><td>R</td><td>No</td><td>No</td><td>1612</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:25</td><td>Frequency</td><td>Hz</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>1613</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:26</td><td>Torque</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>1622</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:27</td><td>DC link voltage</td><td>V</td><td>Yes</td><td>R</td><td>No</td><td>No</td><td>1630</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:28</td><td>Heatsink temp.</td><td>°Deg</td><td>Yes</td><td>R</td><td>No</td><td>No</td><td>1634</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:29</td><td>Inverter thermal</td><td>%</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1635</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:30</td><td>Setpoint 1</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>No</td><td>2021</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:31</td><td>Bus feed-back 1</td><td>%</td><td>No</td><td>R/W</td><td>No</td><td>No</td><td>894</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:58</td><td>Sensorless readout</td><td>None</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>1850</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:59</td><td>PID output</td><td>%</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1658</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:60</td><td>PID set-point</td><td>Same as feedback unit</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1659</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:61</td><td>Alarm word 1</td><td>None</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1690</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:62</td><td>Alarm word 2</td><td>None</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1691</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:63</td><td>Alarm word 3</td><td>None</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1697</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:65</td><td>External reference</td><td>None</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1650</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:66</td><td>Warning word 1</td><td>None</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1692</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:67</td><td>Warning word 2</td><td>None</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1693</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:68</td><td>Warning word 3</td><td>None</td><td>No</td><td>R</td><td>No</td><td>No</td><td>1698</td><td>Control card</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:70</td><td>Feedback [unit]</td><td>Same as feedback unit</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>1652</td><td>Control card</td><td>FC 102/FC 202</td></tr>
</table>
</div>

<span id="page-22"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:71</td><td>AirPressure To Air Flow 2</td><td>M<sup>2</sup>/H</td><td>–</td><td>–</td><td>–</td><td>–</td><td>1857</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:72</td><td>Flow</td><td>M<sup>2</sup>/H</td><td>–</td><td>–</td><td>–</td><td>–</td><td>2969</td><td>–</td><td>FC 202</td></tr>
<tr><td>AV:73</td><td>Cascade % of total ca-pacity</td><td>%</td><td>–</td><td>–</td><td>–</td><td>–</td><td>2792</td><td>MCO 102</td><td>FC 202</td></tr>
<tr><td>AV:74</td><td>Ext. status word</td><td>None</td><td>–</td><td>–</td><td>–</td><td>–</td><td>1694</td><td>–</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:75</td><td>Ext. status word 2</td><td>None</td><td>–</td><td>–</td><td>–</td><td>–</td><td>1695</td><td>–</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:80</td><td>Below level threshold [0]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3121[0]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:81</td><td>Below level threshold [1]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3121[1]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:82</td><td>Below level threshold [2]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3121[2]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:83</td><td>Below level threshold [3]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3121[3]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:84</td><td>Above level threshold [0]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3122[0]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:85</td><td>Above level threshold [1]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3122[1]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:86</td><td>Above level threshold [2]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3122[2]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:87</td><td>Above level threshold [3]</td><td>Pascal</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3122[3]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:88</td><td>On delay time [0]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3123[0]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:89</td><td>On delay time [1]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3123[1]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:90</td><td>On delay time [2]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3123[2]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:91</td><td>On delay time [3]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3123[3]</td><td>Control card</td><td>FC 102</td></tr>
</table>
</div>

<span id="page-23"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:92</td><td>Reset delay time [0]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3124[0]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:93</td><td>Reset delay time [1]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3124[1]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:94</td><td>Reset delay Time [2]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3124[2]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:95</td><td>Reset delay time [3]</td><td>Sec.</td><td>–</td><td>R/W</td><td>–</td><td>–</td><td>3124[3]</td><td>Control card</td><td>FC 102</td></tr>
<tr><td>AV:96</td><td>CBM Stator [%]</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>4590</td><td>CBM li-cense re-quired</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:97</td><td>CBM Load [%]</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>4591</td><td>CBM li-cense re-quired</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:98</td><td>CBM Sen-sor 1 [%]</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>4592</td><td>CBM li-cense re-quired</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:99</td><td>CBM Sen-sor 2 [%]</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>4594</td><td>CBM li-cense re-quired</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:100</td><td>CBM Sen-sor 3 [%]</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>4596</td><td>CBM li-cense re-quired</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:101</td><td>CBM Sen-sor 4 [%]</td><td>%</td><td>No</td><td>R</td><td>Yes</td><td>No</td><td>4598</td><td>CBM li-cense re-quired</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:102</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[0]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:103</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[1]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:104</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[2]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:105</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[3]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:106</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[4]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
</table>
</div>

<span id="page-24"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:107</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[5]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:108</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[6]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:109</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[7]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:110</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[8]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:111</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[9]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:112</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[10]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:113</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[11]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:114</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[12]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:115</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[13]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:116</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[14]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:117</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[15]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:118</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[16]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:119</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[17]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:120</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[18]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
</table>
</div>

<span id="page-25"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:121</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[19]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:122</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[20]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:123</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[21]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:124</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[22]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:125</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[23]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:126</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[24]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:127</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[25]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:128</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[26]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:129</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[27]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:130</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[28]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:131</td><td>Custom ob-ject</td><td>User de-fined</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>877[29]</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:132</td><td>Freeze fault log for download</td><td>–</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>–</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:133</td><td>Amount of faults</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>–</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:134</td><td>Fault index</td><td>–</td><td>Yes</td><td>R/W</td><td>No</td><td>No</td><td>–</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
</table>
</div>

<span id="page-26"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:135</td><td>Fault num-ber</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4330/1530</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:136</td><td>Fault sub-code</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4331/1531</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:137</td><td>Fault time</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4332/1532</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:138</td><td>Fault date</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4333/1533</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:139</td><td>Fault set-point</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4334/1534</td><td>Soft-<br>ware for MCA125</td><td>FC202</td></tr>
<tr><td>AV:140</td><td>Fault feed-back</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4335/1535</td><td>Soft-<br>ware for MCA125</td><td>FC202</td></tr>
<tr><td>AV:141</td><td>Fault de-mand</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4336/1536</td><td>Soft-<br>ware for MCA125</td><td>FC202</td></tr>
<tr><td>AV:142</td><td>Fault speed</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4338/1538</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:143</td><td>Fault dura-tion</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4339</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:144</td><td>Fault ext. ref</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4340/4040</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:145</td><td>Fault fre-quency</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4341/4041</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:146</td><td>Fault cur-rent</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4342/4042</td><td>Soft-<br>ware for MCA125</td><td>FC 102/ FC 202</td></tr>
<tr><td>AV:147</td><td>Fault volt-age</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4343/4043</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:148</td><td>Fault DC link voltage</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4344/4044</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
</table>
</div>

<span id="page-27"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>Change-able Unit</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>AV:149</td><td>Fault con-trol word</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4345/4045</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:150</td><td>Fault status word</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4346/4046</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:151</td><td>Fault torque</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4347/4047</td><td>Soft-<br>ware for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:152</td><td>Fault CBM value</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4348/4048</td><td>Software AND CBM license for MCA125</td><td>FC 102/FC 202</td></tr>
<tr><td>AV:153</td><td>Fault CBM threshold</td><td>–</td><td>No</td><td>R</td><td>No</td><td>No</td><td>4349/4049</td><td>Software AND CBM license for MCA125</td><td>FC 102/FC 202</td></tr>
</table>
</div>

### 4.1.4 BACnet BI Objects

**Table 9: BI Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>R/W</strong></th><th><strong>Commandable</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>BI:0</td><td>Digital input term 33</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 0</td><td>Control card</td></tr>
<tr><td>BI:1</td><td>Digital input term 32</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 1</td><td>Control card</td></tr>
<tr><td>BI:2</td><td>Digital input term 29</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 2</td><td>Control card</td></tr>
<tr><td>BI:3</td><td>Digital input term 27</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 3</td><td>Control card</td></tr>
<tr><td>BI:4</td><td>Digital input term 19</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 4</td><td>Control card</td></tr>
<tr><td>BI:5</td><td>Digital input term 18</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 5</td><td>Control card</td></tr>
<tr><td>BI:6</td><td>Digital input term 37</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 6</td><td>Control card</td></tr>
<tr><td>BI:7</td><td>Digital input GPIO term X30/4</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 7</td><td>MCB 101</td></tr>
<tr><td>BI:8</td><td>Digital input GPIO term X30/3</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 8</td><td>MCB 101</td></tr>
<tr><td>BI:9</td><td>Digital input GPIO term X30/2</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 9</td><td>MCB 101</td></tr>
</table>
</div>

<span id="page-28"></span>

**Table 9: BI Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>R/W</strong></th><th><strong>Commandable</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>BI:10</td><td>Digital input ext. relay card X46/13</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 10</td><td>MCB 113</td></tr>
<tr><td>BI:11</td><td>Digital input ext. relay card X46/11</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 11</td><td>MCB 113</td></tr>
<tr><td>BI:12</td><td>Digital input ext. relay card X46/09</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 12</td><td>MCB 113</td></tr>
<tr><td>BI:13</td><td>Digital input ext. relay card X46/07</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 13</td><td>MCB 113</td></tr>
<tr><td>BI:14</td><td>Digital input ext. relay card X46/05</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 14</td><td>MCB 113</td></tr>
<tr><td>BI:15</td><td>Digital input ext. relay card X46/03</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 15</td><td>MCB 113</td></tr>
<tr><td>BI:16</td><td>Digital input ext. relay card X46/01</td><td>On/Off</td><td>R</td><td>Yes</td><td>1660, bit 16</td><td>MCB 113</td></tr>
</table>
</div>

### 4.1.5 BACnet BO Objects

**Table 10: BO Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>R/W</strong></th><th><strong>Commandable</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>BO:0</td><td>Digital output term 27</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 0</td><td>Control card</td></tr>
<tr><td>BO:1</td><td>Digital output term 29</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 1</td><td>Control card</td></tr>
<tr><td>BO:2</td><td>GPIO output term X30/6</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 2</td><td>MCB 101</td></tr>
<tr><td>BO:3</td><td>GPIO output term X30/7</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 3</td><td>MCB 101</td></tr>
<tr><td>BO:4</td><td>Relay 1</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 4</td><td>Control card</td></tr>
<tr><td>BO:5</td><td>Relay 2</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 5</td><td>Control card</td></tr>
<tr><td>BO:6</td><td>Option B relay 1 output</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 6</td><td>MCB 105</td></tr>
<tr><td>BO:7</td><td>Option B relay 2 output</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 7</td><td>MCB 105</td></tr>
<tr><td>BO:8</td><td>Option B relay 3 output</td><td>On/Off</td><td>R/W</td><td>Yes</td><td>5-90, bit 8</td><td>MCB 105</td></tr>
<tr><td>BO:9</td><td>Digital input pro-grammable op. term X49/7</td><td>On/Off</td><td>R/W<sup>(1)(1)</sup></td><td>Yes</td><td>5-90, bit 24</td><td>MCB 115</td></tr>
<tr><td>BO:10</td><td>Digital input pro-grammable op. term X49/9</td><td>On/Off</td><td>R/W<sup>(1)</sup></td><td>Yes</td><td>5-90, bit 25</td><td>MCB 115</td></tr>
</table>
</div>

<span id="page-29"></span>

**Table 10: BO Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Unit</strong></th><th><strong>R/W</strong></th><th><strong>Commandable</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>BO:11</td><td>Digital input pro-grammable op. term X49/11</td><td>On/Off</td><td>R/W<sup>(1)</sup></td><td>Yes</td><td>5-90, bit 26</td><td>MCB 115</td></tr>
<tr><td>BO:12</td><td>Extended relay card 1 output</td><td>On/Off</td><td>R/W<sup>(1)</sup></td><td>Yes</td><td>16-71, bit 4</td><td>MCB 113</td></tr>
<tr><td>BO:13</td><td>Extended relay card 2 output</td><td>On/Off</td><td>R/W<sup>(1)</sup></td><td>Yes</td><td>16-71, bit 3</td><td>MCB 113</td></tr>
<tr><td>BO:14</td><td>Extended relay card 3 output</td><td>On/Off</td><td>R/W<sup>(1)</sup></td><td>Yes</td><td>16-71, bit 2</td><td>MCB 113</td></tr>
<tr><td>BO:15</td><td>Extended relay card 4 output</td><td>On/Off</td><td>R/W<sup>(1)</sup></td><td>Yes</td><td>16-71, bit 7</td><td>MCB 113</td></tr>
</table>
</div>

_1) Write can only be done if parameters_ 36-41 Terminal X49/7 Digital Output _,_ 36-51 Terminal X49/9 Digital Output _,_ 36-61 Terminal X49/11 Digital Output _are set to_ [45] Bus ctrl _,_ [46] Bus ctrl, 1 if timeout _,_ [47] Bus ctrl, 0 if timeout _._

### 4.1.6 BACnet BV Objects

**Table 11: BV Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter + Bit #</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>BV:1</td><td>RUN/STOP command</td><td>R/W</td><td>No</td><td>Yes</td><td>CTW=047c + bit 15</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:2</td><td>REF 1/REF 2 se-lect</td><td>R/W</td><td>No</td><td>Yes</td><td>Note 1</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:3</td><td>Fault reset command</td><td>R/W</td><td>No</td><td>No</td><td>CTW bit 7</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:4</td><td>RUN/STOP monitor</td><td>R</td><td>No</td><td>No</td><td>STW bit 1</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:5</td><td>OK/FAULT monitor</td><td>R</td><td>No</td><td>No</td><td>STW bits 3, 6, and 7</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:6</td><td>HAND/AUTO reference</td><td>R</td><td>No</td><td>No</td><td>16-95 bit 1</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:21</td><td>Warning</td><td>R</td><td>No</td><td>No</td><td>STW bit 7</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:22</td><td>Trip</td><td>R</td><td>No</td><td>No</td><td>STW bit 3</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:23</td><td>Triplock</td><td>R</td><td>No</td><td>No</td><td>STW bit 6</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:24</td><td>Coasting</td><td>R/W</td><td>No</td><td>Yes</td><td>CTW bit 3</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:25</td><td>CW/CCW</td><td>R/W</td><td>No</td><td>Yes</td><td>CTW bit 15</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:26</td><td>Jog</td><td>R/W</td><td>No</td><td>Yes</td><td>CTW bit 8</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:27</td><td>Reset</td><td>R/W</td><td>No</td><td>Yes</td><td>CTW bit 7</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:28</td><td>Reset KWh counter</td><td>R/W</td><td>No</td><td>Yes</td><td>1506</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:29</td><td>Reset running hours counter</td><td>R/W</td><td>No</td><td>No</td><td>1507</td><td>Control card</td><td>–</td></tr>
</table>
</div>

<span id="page-30"></span>

**Table 11: BV Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter + Bit #</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>BV:30</td><td>Reverse</td><td>R/W</td><td>No</td><td>No</td><td>CTW bit 15</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:31</td><td>Speed = refer-ence</td><td>R</td><td>No</td><td>No</td><td>STW bit 8</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:32</td><td>Bus control</td><td>R</td><td>No</td><td>No</td><td>STW bit 9</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:33</td><td>Running</td><td>R</td><td>No</td><td>No</td><td>STW bit 11</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:34</td><td>Ramp 1/Ramp 2</td><td>R/W</td><td>No</td><td>Yes</td><td>CTW bit 9</td><td>Control card</td><td>–</td></tr>
<tr><td>BV:35</td><td>ECB test mode</td><td>R</td><td>No</td><td>No</td><td>3110 bit 0</td><td>MCO 104</td><td>–</td></tr>
<tr><td>BV:36</td><td>ECB drive mode</td><td>R</td><td>No</td><td>No</td><td>3110 bit 1</td><td>MCO 104</td><td>–</td></tr>
<tr><td>BV:37</td><td>ECB auto. by-pass enable</td><td>R</td><td>No</td><td>No</td><td>3110 bit 2</td><td>MCO 104</td><td>–</td></tr>
<tr><td>BV:38</td><td>ECB bypass mode</td><td>R</td><td>No</td><td>No</td><td>3110 bit 3</td><td>MCO 104</td><td>–</td></tr>
<tr><td>BV:39</td><td>Deragging sta-tus</td><td>–</td><td>No</td><td>–</td><td>1694 bit 23</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:40</td><td>Pre/post lube</td><td>–</td><td>No</td><td>–</td><td>1699 bit 3</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:41</td><td>Sleep mode status</td><td>–</td><td>No</td><td>–</td><td>1695 bit 21</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:42</td><td>Sleep mode command</td><td>R/W</td><td>No</td><td>–</td><td>592 bit 0</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:43</td><td>Pipe filling</td><td>–</td><td>No</td><td>–</td><td>1695 bit 23</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:44</td><td>External inter-lock</td><td>–</td><td>No</td><td>–</td><td>0592 bit 1</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:45</td><td>Latched pump derag</td><td>–</td><td>No</td><td>–</td><td>0592 bit 2</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:46</td><td>Flow confirma-tion</td><td>–</td><td>No</td><td>–</td><td>0592 bit 3</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:47</td><td>End of curve</td><td>–</td><td>No</td><td>–</td><td>1691 bit7 || 1693 bit 7</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:48</td><td>Broken belt</td><td>–</td><td>No</td><td>–</td><td>1691 bit 8 || 1693 bit 8</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:49</td><td>No flow</td><td>–</td><td>No</td><td>–</td><td>1691 bit 5 || 1693 bit 5</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:50</td><td>Dry pump</td><td>–</td><td>No</td><td>–</td><td>1691 bit 6 || 1693 bit 6</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:51</td><td>User defined alerts</td><td>–</td><td>No</td><td>–</td><td>1699 bit 4</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:52</td><td>Emergency mode (fire mode) active</td><td>–</td><td>No</td><td>–</td><td>1695 bit 25</td><td>–</td><td>FC 202</td></tr>
</table>
</div>

<span id="page-31"></span>

**Table 11: BV Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Command-able</strong></th><th><strong>Parameter + Bit #</strong></th><th><strong>Available from</strong></th><th><strong>Drive series</strong></th></tr>
<tr><td>BV:53</td><td>Emergency mode (fire mode) was ac-tive</td><td>–</td><td>No</td><td>–</td><td>1693 bit 3</td><td>–</td><td>FC 202</td></tr>
<tr><td>BV:54</td><td>CBM motor overload warn-ing</td><td>–</td><td>No</td><td>–</td><td>1698 bits 18, 19, 28, 29, 30, or 31</td><td>CBM license required</td><td>FC 102/FC 202</td></tr>
<tr><td>BV:55</td><td>CBM motor overload alarm</td><td>–</td><td>No</td><td>–</td><td>1697 bits 25, 30, or 31</td><td>CBM license required</td><td>FC 102/FC 202</td></tr>
<tr><td>BV:56</td><td>CBM sensor warning</td><td>–</td><td>No</td><td>–</td><td>1698 bits 20 to 27</td><td>CBM license required</td><td>FC 102/FC 202</td></tr>
<tr><td>BV:57</td><td>CBM sensor alarm</td><td>–</td><td>No</td><td>–</td><td>1697 bits 26 to 29</td><td>CBM license required</td><td>FC 102/FC 202</td></tr>
</table>
</div>

### 4.1.7 BACnet Multistate

**Table 12: Multistate**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Commandable</strong></th><th><strong>Parameter + Bit #</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>MSV:0</td><td>Smart logic con-troller state</td><td>R</td><td>No</td><td>No</td><td>1638</td><td>Control card</td></tr>
<tr><td>MSV:1</td><td>Active setup</td><td>R/W</td><td>No</td><td>Yes</td><td>CTW bit 13 and 14</td><td>Control card</td></tr>
<tr><td>MSV:3</td><td>Configuration mode</td><td>R/W</td><td>No</td><td>No</td><td>100</td><td>Control card</td></tr>
<tr><td>MSV:4</td><td>Pressure sensor 1 cmp states</td><td>R</td><td>Yes</td><td>–</td><td>3130</td><td>Control card</td></tr>
<tr><td>MSV:5</td><td>Pressure sensor 2 cmp states</td><td>R</td><td>Yes</td><td>–</td><td>3130</td><td>Control card</td></tr>
<tr><td>MSV:6</td><td>Pressure sensor 3 cmp states</td><td>R</td><td>Yes</td><td>–</td><td>3130</td><td>Control card</td></tr>
<tr><td>MSV:7</td><td>Pressure sensor 4 cmp states</td><td>R</td><td>Yes</td><td>–</td><td>3130</td><td>Control card</td></tr>
<tr><td>MSV:8</td><td>CBM stator wind-ing</td><td>R</td><td>Yes</td><td>–</td><td>45-01 [0]</td><td>CBM license re-quired</td></tr>
<tr><td>MSV:9</td><td>CBM load enve-lope</td><td>R</td><td>Yes</td><td>–</td><td>45-01 [1]</td><td>CBM license re-quired</td></tr>
<tr><td>MSV:10</td><td>CBM sensor 1</td><td>R</td><td>Yes</td><td>–</td><td>45-01 [2]</td><td>CBM license re-quired</td></tr>
<tr><td>MSV:11</td><td>CBM sensor 2</td><td>R</td><td>Yes</td><td>–</td><td>45-01 [3]</td><td>CBM license re-quired</td></tr>
</table>
</div>

<span id="page-32"></span>

**Table 12: Multistate -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>COV</strong></th><th><strong>Commandable</strong></th><th><strong>Parameter + Bit #</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>MSV:12</td><td>CBM sensor 3</td><td>R</td><td>Yes</td><td>–</td><td>45-01 [4]</td><td>CBM license re-quired</td></tr>
<tr><td>MSV:13</td><td>CBM sensor 4</td><td>R</td><td>Yes</td><td>–</td><td>45-01 [5]</td><td>CBM license re-quired</td></tr>
</table>
</div>

### 4.1.8 BACnet Notification Class

**Table 13: Notification Class**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>NC:0</td><td>Warning notifier</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>NC:1</td><td>Trip notifier</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>NC:3</td><td>Triplock notifier</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>NC:100</td><td>NC 100</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>NC:200</td><td>NC 200</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>NC:300</td><td>NC 300</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>NC:400</td><td>NC 400</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
</table>
</div>

### 4.1.9 BACnet Trend Log

**Table 14: Trend Log**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>TL:0</td><td>Trend log 0</td><td>R/W</td><td>–</td><td>MCA 125</td></tr>
<tr><td>TL:1</td><td>Trend log 1</td><td>R/W</td><td>–</td><td>MCA 125</td></tr>
<tr><td>TL:2</td><td>Trend log 2</td><td>R/W</td><td>–</td><td>MCA 125</td></tr>
<tr><td>TL:3</td><td>Trend log 3</td><td>R/W</td><td>–</td><td>MCA 125</td></tr>
<tr><td>TL:4</td><td>Trend log 4</td><td>R/W</td><td>–</td><td>MCA 125</td></tr>
<tr><td>TL:5</td><td>Trend log 5</td><td>R/W</td><td>–</td><td>MCA 125</td></tr>
<tr><td>TL:6</td><td>Trend log 6</td><td>R/W</td><td>–</td><td>MCA 125</td></tr>
</table>
</div>

### 4.1.10 BACnet Loop Object

**Table 15: Loop Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>Loop:0</td><td>Drive close loop</td><td>R/W</td><td>2093, 2094, 2095</td><td>MCA 125</td></tr>
</table>
</div>

### 4.1.11 BACnet Event Enrollment

**Table 16: Event Enrollment**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>EE:0</td><td>Event enrollment 0</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:1</td><td>Event enrollment 1</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
</table>
</div>

<span id="page-33"></span>

**Table 16: Event Enrollment -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>EE:2</td><td>Event enrollment 2</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:3</td><td>Event enrollment 3</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:4</td><td>Event enrollment 4</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:5</td><td>Event enrollment 5</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:6</td><td>Event enrollment 6</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:7</td><td>Event enrollment 7</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:8</td><td>Event enrollment 8</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:9</td><td>Event enrollment 9</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:10</td><td>Event enrollment 10</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:11</td><td>Event enrollment 11</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:12</td><td>Event enrollment 12</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>EE:13</td><td>Event enrollment 13</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
</table>
</div>

### 4.1.12 BACnet CharacterString Value

**Table 17: CharacterString Value**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th><th><strong>Drive</strong></th></tr>
<tr><td>CSV:1</td><td>Pump status</td><td>R</td><td>None, MCA 125</td><td>MCA 125</td><td>FC 202</td></tr>
</table>
</div>

### 4.1.13 BACnet Schedule Object

**Table 18: Schedule Object**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>SO:0</td><td>Drive schedule 0</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>SO:1</td><td>Drive schedule 1</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>SO:2</td><td>Drive schedule 2</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>SO:3</td><td>Drive schedule 3</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>SO:4</td><td>Drive schedule 4</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>SO:5</td><td>Drive schedule 5</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
</table>
</div>

### 4.1.14 BACnet Exception Calendar

**Table 19: Exception Calendar**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>CO:0</td><td>Exception calendar</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>CO:1</td><td>Exception calendar</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>CO:2</td><td>Exception calendar</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>CO:3</td><td>Exception calendar</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>CO:4</td><td>Exception calendar</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
<tr><td>CO:5</td><td>Exception calendar</td><td>R/W</td><td>None, MCA 125</td><td>MCA 125</td></tr>
</table>
</div>

<span id="page-34"></span>

### 4.1.15 BACnet Event Log

**Table 20: Event Log**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>R/W</strong></th><th><strong>Parameter</strong></th><th><strong>Available from</strong></th></tr>
<tr><td>EO:0</td><td>Event log</td><td>R</td><td>None, MCA125</td><td>MCA125</td></tr>
</table>
</div>

<span id="page-35"></span>
