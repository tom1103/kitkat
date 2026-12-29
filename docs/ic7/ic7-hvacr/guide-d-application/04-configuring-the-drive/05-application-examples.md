# Application Examples

## Overview

This section describes the common connection diagrams and the required parameter settings for configuring the example applications. The required settings for the connected motors are not covered. To simplify any necessary adjustments, the parameter lists in the following chapters also contain many parameters whose settings do not have to be changed from their default values for the described application. The parameters whose settings differ from the default settings are bolded in the parameter tables. The examples are using the Advanced Control Place for configuring the sources for commands and the reference (see parameter 5.5.2.1 Control Place Selection and parameter group 5.5.6 Combined Control). This makes it easier to add alternative sources and combine them by applying logic.

iC7 has 2 different control board variants, with either a serial or Ethernet connection. The variants are shown in the following picture.

<span id="page-86"></span>

![](../_img/p0086-01.png){width=682px}

**Figure 69: Standard Control Board and Wiring**

<span id="page-87"></span>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list.

## Speed Control 1: Basic Speed Control with Analog Reference

Basic speed control with a digital input for the START/STOP signal, an analog reference signal (0–10 V, 15–50 Hz), and relays for the signals Drive Ready and Fault.

The parameters whose settings differ from the default settings are bolded in the parameter table.

![](../_img/p0087-05.png){width=682px}

**Figure 70: Wiring Diagram for Basic Speed Control with Analog Reference**

**Table 19: Settings for Basic Speed Control with Analog Reference**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Unit</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td colspan="5">Operation mode settings and digital inputs for commands</td></tr>
<tr><td>5.5.6.9</td><td>Combined Coast Inverse Input A</td><td><strong>Fieldbus coast</strong></td><td></td><td>4724</td></tr>
<tr><td>5.5.6.10</td><td>Combined Coast Inverse Input B</td><td><strong>Integrated I/O T18 Digital Input</strong></td><td></td><td>4744</td></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td>Speed control</td><td></td><td>2500</td></tr>
<tr><td>5.5.2.1</td><td>Control Place Selection</td><td>Combined control</td><td></td><td>114</td></tr>
<tr><td>5.5.6.1</td><td>Combined Start Input A</td><td>Fieldbus Start</td><td></td><td>4722</td></tr>
<tr><td>5.5.6.2</td><td>Combined Start Input B</td><td>Integrated I/O T13 Digital Input</td><td></td><td>4742</td></tr>
<tr><td>5.5.6.3</td><td>Combined Start Logic</td><td><strong>OR</strong></td><td></td><td>1933</td></tr>
<tr><td>8.2.3</td><td>Speed Unit</td><td>Hz</td><td></td><td>2813</td></tr>
<tr><td>5.8.3.1</td><td>Maximum Speed Limit</td><td>50</td><td>Hz</td><td>1729</td></tr>
<tr><td>5.8.3.3</td><td>Minimum Speed Limit</td><td><strong>15</strong></td><td>Hz</td><td>1722</td></tr>
<tr><td colspan="5">Source, range, and terminal settings for the reference signal</td></tr>
<tr><td>5.5.6.20</td><td>Cmb. Speed Reference Source</td><td>Fieldbus reference, Reference 1 input</td><td></td><td>1915</td></tr>
</table>
</div>

<span id="page-88"></span>

**Table 19: Settings for Basic Speed Control with Analog Reference -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Unit</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>5.8.4.1</td><td>Speed Reference 1 Input</td><td>Integrated I/O T33 Analog Input</td><td></td><td>501</td></tr>
<tr><td>5.8.4.3</td><td>Speed Reference 1 Max.</td><td>50</td><td>Hz</td><td>1724</td></tr>
<tr><td>5.8.4.4</td><td>Speed Reference 1 Min.</td><td><strong>15</strong></td><td>Hz</td><td>1725</td></tr>
<tr><td>9.5.2.1</td><td>T33 Terminal Mode</td><td>Analog Input</td><td></td><td>2020</td></tr>
<tr><td>9.5.2.2</td><td>T33 Terminal Type</td><td>Voltage</td><td></td><td>2273</td></tr>
<tr><td>9.5.2.3</td><td>T33 Minimum Value</td><td>0</td><td></td><td>2272</td></tr>
<tr><td>9.5.2.4</td><td>T33 Maximum Value</td><td>10</td><td></td><td>2271</td></tr>
<tr><td colspan="5">Outputs for status signals</td></tr>
<tr><td>5.26.1.1</td><td>Ready Output</td><td><strong>Integrated I/O Relay T2</strong></td><td></td><td>205</td></tr>
<tr><td>5.26.1.2</td><td>Run Output</td><td>None</td><td></td><td>206</td></tr>
<tr><td>5.26.1.3</td><td>On Reference Output</td><td>None</td><td></td><td>207</td></tr>
<tr><td>5.26.1.4</td><td>Fault Event Output</td><td><strong>Integrated I/O Relay T5</strong></td><td></td><td>208</td></tr>
<tr><td>5.26.1.5</td><td>Warning Event Output</td><td>None</td><td></td><td>209</td></tr>
<tr><td>5.26.1.26</td><td>Motor Disconnected Output</td><td>None</td><td></td><td>216</td></tr>
<tr><td colspan="5">Operation with the control panel (local mode settings)</td></tr>
<tr><td>5.5.3.1.1</td><td>Allow Local Control Force Stop</td><td>Enabled</td><td></td><td>106</td></tr>
<tr><td>5.5.3.1.2</td><td>Local Control Mode</td><td>Allow Local Control</td><td></td><td>107</td></tr>
<tr><td>5.5.3.1.3</td><td>Continue Operation in Local Control</td><td>Enabled</td><td></td><td>108</td></tr>
<tr><td>5.5.3.1.4</td><td>Local Control Stop Button Action</td><td>Stop, Hold to Coast</td><td></td><td>110</td></tr>
<tr><td>5.5.3.1.5</td><td>Operation Mode in Local Control</td><td>Switch to Speed Control</td><td></td><td>5422</td></tr>
<tr><td>5.5.3.2.1</td><td>Local Speed Reference Source</td><td>Local reference</td><td></td><td>1912</td></tr>
<tr><td colspan="5">Shown status values</td></tr>
<tr><td>8.3.2.1</td><td>Status Line Left</td><td>Actual Output Value</td><td></td><td>4332</td></tr>
<tr><td>8.3.2.2</td><td>Status Line Right</td><td>Actual Reference Value</td><td></td><td>4331</td></tr>
<tr><td>8.3.2.3</td><td>Status Line Center</td><td>Motor Shaft Power</td><td></td><td>4333</td></tr>
<tr><td>8.3.3.1</td><td>Status Value 1.1</td><td>Actual Output Value</td><td></td><td>300</td></tr>
<tr><td>8.3.3.2</td><td>Status Value 1.2</td><td>None</td><td></td><td>301</td></tr>
<tr><td>8.3.3.3</td><td>Status Value 1.3</td><td>None</td><td></td><td>302</td></tr>
<tr><td>8.3.3.4</td><td>Status Value 1.4</td><td>None</td><td></td><td>303</td></tr>
<tr><td>8.3.3.5</td><td>Status Value 1.5</td><td>None</td><td></td><td>304</td></tr>
<tr><td>8.3.4.1</td><td>Status Value 2.1</td><td>Motor Shaft Speed</td><td></td><td>310</td></tr>
<tr><td>8.3.4.2</td><td>Status Value 2.2</td><td>Motor Torque</td><td></td><td>311</td></tr>
<tr><td>8.3.4.3</td><td>Status Value 2.3</td><td>Motor Shaft Power</td><td></td><td>312</td></tr>
<tr><td>8.3.4.4</td><td>Status Value 2.4</td><td>None</td><td></td><td>313</td></tr>
<tr><td>8.3.4.5</td><td>Status Value 2.5</td><td>None</td><td></td><td>314</td></tr>
</table>
</div>

![](../_img/p0088-03.png){width=701px}

<span id="page-89"></span>

## Speed Control 2: Basic Speed Control with 4 Preset References

Basic speed control with a digital input for the START/STOP signal, 4 preset references (25%, 12.5 Hz / 50%, 25 Hz / 75%, 37.5 Hz / 100%, 50 Hz), and relays for the signals Drive Ready and Fault.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>iC7</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>+24 V<br>+24 V</td><td>11<br>12</td><td>Start/Stop</td><td>e30bm597.11</td><td></td><td><strong>T14 (Ref-erence bit 0)</strong></td><td><strong>T15 (Ref-erence bit 1)</strong></td><td><strong>Resulting reference</strong></td></tr>
<tr><td>Digital I/O (X11) DDDDD II III//123DD OO12<br>D I4<br>GND<br>GND</td><td>13<br>14<br>15<br>16<br>17<br>18<br>19<br>20</td><td>Reference bit 0 Reference bit 1 Coast Inverse</td><td></td><td>Preset Speed 1 Preset Speed 2</td><td>0<br>0</td><td>0<br>1</td><td>12.5 Hz<br>25 Hz</td></tr>
<tr><td>AO1 Analog I/O (X12)+10 V AI 1 AI 2 GND Relay 1(X102)</td><td>31<br>32<br>33<br>34<br>35<br>01<br>02<br>03</td><td>Drive ready</td><td></td><td>Preset Speed 3 Preset Speed 4</td><td>1<br>1</td><td>0<br>1</td><td>37.5 Hz<br>50 Hz</td></tr>
<tr><td>Relay 2(X102)</td><td>04<br>05<br>06</td><td>Fault</td><td></td><td></td><td></td><td></td><td></td></tr>
</table>
</div>

**Figure 71: Wiring Diagram for Basic Speed Control with 4 Preset References**

The parameters whose settings differ from the default settings are bolded in the following table.

**Table 20: Settings for Basic Speed Control with 4 Preset References**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Unit</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td colspan="5">Operation mode settings and digital inputs for commands</td></tr>
<tr><td>5.5.6.9</td><td>Combined Coast Inverse Input A</td><td><strong>Fieldus coast</strong></td><td></td><td>4724</td></tr>
<tr><td>5.5.6.10</td><td>Combined Coast Inverse Input B</td><td><strong>Integrated I/O T18 Digital Input</strong></td><td></td><td>4744</td></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td>Speed control</td><td></td><td>2500</td></tr>
<tr><td>5.5.2.1</td><td>Control Place Selection</td><td>Combined control</td><td></td><td>114</td></tr>
<tr><td>5.5.6.1</td><td>Combined Start Input A</td><td>Fieldbus Start</td><td></td><td>4722</td></tr>
<tr><td>5.5.6.2</td><td>Combined Start Input B</td><td>Integrated I/O T13 Digital Input</td><td></td><td>4742</td></tr>
<tr><td>5.5.6.3</td><td>Combined Start Logic</td><td><strong>OR</strong></td><td></td><td>1933</td></tr>
<tr><td>8.2.3</td><td>Speed Unit</td><td>Hz</td><td></td><td>2813</td></tr>
<tr><td>5.8.3.1</td><td>Maximum Speed Limit</td><td>50</td><td>Hz</td><td>1729</td></tr>
<tr><td>5.8.3.3</td><td>Minimum Speed Limit</td><td>0</td><td>Hz</td><td>1722</td></tr>
<tr><td colspan="5">Source, range, and terminal settings for the reference signal</td></tr>
<tr><td>5.5.6.20</td><td>Cmb. Speed Reference Source</td><td><strong>Fieldbus reference, Preset reference</strong></td><td></td><td>1915</td></tr>
<tr><td>5.8.4.7</td><td>Preset Speed Reference Selector</td><td><strong>Bit Selection</strong></td><td></td><td>702</td></tr>
<tr><td>5.8.4.8</td><td>Preset Speed 1</td><td><strong>12.5</strong></td><td>Hz</td><td>703</td></tr>
<tr><td>5.8.4.9</td><td>Preset Speed 2</td><td><strong>25</strong></td><td>Hz</td><td>704</td></tr>
</table>
</div>

<span id="page-90"></span>

**Table 20: Settings for Basic Speed Control with 4 Preset References -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Unit</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>5.8.4.10</td><td>Preset Speed 3</td><td><strong>37.5</strong></td><td>Hz</td><td>705</td></tr>
<tr><td>5.8.4.11</td><td>Preset Speed 4</td><td><strong>50</strong></td><td>Hz</td><td>706</td></tr>
<tr><td>5.8.4.16</td><td>Preset Speed Reference Bit 0 Input</td><td><strong>Integrated I/O T14 Digital Input</strong></td><td></td><td>711</td></tr>
<tr><td>5.8.4.17</td><td>Preset Speed Reference Bit 1 Input</td><td><strong>Integrated I/O T17 Digital Input</strong></td><td></td><td>712</td></tr>
<tr><td colspan="5">Outputs for status signals</td></tr>
<tr><td>5.26.1.1</td><td>Ready Output</td><td><strong>Integrated I/O Relay T2</strong></td><td></td><td>205</td></tr>
<tr><td>5.26.1.2</td><td>Run Output</td><td>None</td><td></td><td>206</td></tr>
<tr><td>5.26.1.3</td><td>On Reference Output</td><td>None</td><td></td><td>207</td></tr>
<tr><td>5.26.1.4</td><td>Fault Event Output</td><td><strong>Integrated I/O Relay T5</strong></td><td></td><td>208</td></tr>
<tr><td>5.26.1.5</td><td>Warning Event Output</td><td>None</td><td></td><td>209</td></tr>
<tr><td>5.26.1.26</td><td>Motor Disconnected Output</td><td>None</td><td></td><td>216</td></tr>
<tr><td colspan="5">Operation with the control panel (local mode settings)</td></tr>
<tr><td>5.5.3.1</td><td>Allow Control Panel Force Stop</td><td>Enabled</td><td></td><td>106</td></tr>
<tr><td>5.5.3.2</td><td>Control Panel Mode</td><td>Allow Control Panel</td><td></td><td>107</td></tr>
<tr><td>5.5.3.3</td><td>Continue Operation in Control Panel</td><td>Enabled</td><td></td><td>108</td></tr>
<tr><td>5.5.3.4</td><td>Control Panel Stop Button Action</td><td>Stop, Hold to Coast</td><td></td><td>110</td></tr>
<tr><td>5.5.3.5</td><td>Operation Mode in Local Control</td><td>Switch to Speed Control</td><td></td><td>5422</td></tr>
<tr><td>5.5.3.10</td><td>Control Panel Speed Reference Source</td><td>Control Panel Reference</td><td></td><td>1912</td></tr>
<tr><td colspan="5">Shown status values</td></tr>
<tr><td>8.3.2.1</td><td>Status Line Left</td><td>Actual Output Value</td><td></td><td>4332</td></tr>
<tr><td>8.3.2.2</td><td>Status Line Right</td><td>Actual Reference Value</td><td></td><td>4331</td></tr>
<tr><td>8.3.2.3</td><td>Status Line Center</td><td>Motor Shaft Power</td><td></td><td>4333</td></tr>
<tr><td>8.3.3.1</td><td>Status Value 1.1</td><td>Actual Output Value</td><td></td><td>300</td></tr>
<tr><td>8.3.3.2</td><td>Status Value 1.2</td><td>None</td><td></td><td>301</td></tr>
<tr><td>8.3.3.3</td><td>Status Value 1.3</td><td>None</td><td></td><td>302</td></tr>
<tr><td>8.3.3.4</td><td>Status Value 1.4</td><td>None</td><td></td><td>303</td></tr>
<tr><td>8.3.3.5</td><td>Status Value 1.5</td><td>None</td><td></td><td>304</td></tr>
<tr><td>8.3.4.1</td><td>Status Value 2.1</td><td>Motor Shaft Speed</td><td></td><td>310</td></tr>
<tr><td>8.3.4.2</td><td>Status Value 2.2</td><td>Motor Torque</td><td></td><td>311</td></tr>
<tr><td>8.3.4.3</td><td>Status Value 2.3</td><td>Motor Shaft Power</td><td></td><td>312</td></tr>
<tr><td>8.3.4.4</td><td>Status Value 2.4</td><td>None</td><td></td><td>313</td></tr>
<tr><td>8.3.4.5</td><td>Status Value 2.5</td><td>None</td><td></td><td>314</td></tr>
</table>
</div>

## Pressure Control (PID)

Pressure control with a digital input for the START/STOP signal, a fixed setpoint, a pressure sensor (0–5000 Pa / 0–10 V), and relays for the signals Drive Ready and Fault.

<span id="page-91"></span>

The parameters whose settings differ from the default settings are bolded in the parameter table.

|Digital I/O (X11)<br>+24 V<br>+24 V<br>D I1<br>D I2<br>DI/DO1<br>DI/DO2<br>D I3<br>D I4|iC7|11<br>12<br>13<br>14<br>17<br>18<br>15<br>16|Start/Stop<br>Coast Inverse||e30bm599.11|
|---|---|---|---|---|---|
|GND||19||||
|GND||20||||
|Analog I/O (X12)<br>AO1<br>+10 V<br>AI 1<br>AI 2<br>GND||32<br>31<br>33<br>34<br>35|4 - 20 mA|Feedback Signal||
|(X102)<br>Relay 1||01<br>02<br>03|Drive ready|||
|(X102)<br>Relay 2||04<br>05<br>06|Fault|||

**Figure 72: Wiring Diagram for Pressure Control**

**Table 21: Settings for Pressure Control**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Unit</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td colspan="5">Operation mode settings and digital inputs for commands</td></tr>
<tr><td>5.5.6.9</td><td>Combined Coast Inverse Input A</td><td><strong>Fieldbus coast</strong></td><td></td><td>4724</td></tr>
<tr><td>5.5.6.10</td><td>Combined Coast Inverse Input B</td><td><strong>Integrated I/O T18 Digital Input</strong></td><td></td><td>4744</td></tr>
<tr><td>5.4.2.16</td><td>Operation Mode</td><td><strong>Process control</strong></td><td></td><td>2500</td></tr>
<tr><td>5.5.2.1</td><td>Control Place Selection</td><td>Combined Control</td><td></td><td>114</td></tr>
<tr><td>5.5.6.1</td><td>Combined Start Input A</td><td>Fieldbus Start</td><td></td><td>4722</td></tr>
<tr><td>5.5.6.2</td><td>Combined Start Input B</td><td>Integrated I/O T13 Digital Input</td><td></td><td>4742</td></tr>
<tr><td>5.5.6.3</td><td>Advanced Start Logic</td><td><strong>OR</strong></td><td></td><td>1933</td></tr>
<tr><td>8.2.3</td><td>Speed Unit</td><td>Hz</td><td></td><td>2813</td></tr>
<tr><td>5.8.3.1</td><td>Maximum Speed Limit</td><td>50</td><td>Hz</td><td>1729</td></tr>
<tr><td>5.8.3.3</td><td>Minimum Speed Limit</td><td>0</td><td>Hz</td><td>1722</td></tr>
<tr><td><strong>5.10.2.3</strong></td><td><strong>Process Unit</strong></td><td><strong>Pa</strong></td><td></td><td><strong>6628</strong></td></tr>
<tr><td colspan="5">Source, range, and terminal settings for the reference signal</td></tr>
<tr><td>5.5.6.20</td><td>Cmb. Process Reference Source</td><td><strong>Fieldbus reference, Preset reference</strong></td><td></td><td>6054</td></tr>
<tr><td>5.10.2.4</td><td>Process Input Max. Limit</td><td><strong>5000</strong></td><td>Pa</td><td>6013</td></tr>
<tr><td>5.10.2.5</td><td>Process Input Min. Limit</td><td>0</td><td>Pa</td><td>6014</td></tr>
<tr><td>5.10.3.9</td><td>Preset Process Reference Selector</td><td>Preset 1</td><td></td><td>6032</td></tr>
<tr><td><strong>5.10.3.13</strong></td><td><strong>Preset Process Ref. 1</strong></td><td><strong>Entered value</strong></td><td><strong>Pa</strong></td><td><strong>6037</strong></td></tr>
<tr><td colspan="5">Range and terminal settings for the feedback signal</td></tr>
<tr><td>5.10.4.1</td><td>Feedback Mode</td><td>Feedback 1</td><td></td><td>6106</td></tr>
</table>
</div>

<span id="page-92"></span>

**Table 21: Settings for Pressure Control  -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Parameter</strong></th><th><strong>Setting</strong></th><th><strong>Unit</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>5.10.4.2</td><td>Feedback 1 Type</td><td>Analog Feedback Terminal</td><td></td><td>6021</td></tr>
<tr><td><strong>5.10.4.3</strong></td><td><strong>Feedback 1 Maximum Scaling</strong></td><td><strong>5000</strong></td><td><strong>Pa</strong></td><td><strong>6015</strong></td></tr>
<tr><td>5.10.4.4</td><td>Feedback 1 Minimum Scaling</td><td>0</td><td>Pa</td><td>6016</td></tr>
<tr><td>5.10.4.5</td><td>Analog Input Feedback 1</td><td>Integrated I/O T34 Analog Input</td><td></td><td>6027</td></tr>
<tr><td>9.5.3.1</td><td>T34 Terminal Mode</td><td>Analog Input</td><td></td><td>2021</td></tr>
<tr><td>9.5.3.2</td><td>T34 Terminal Type</td><td>Voltage</td><td></td><td>2279</td></tr>
<tr><td>9.5.3.3</td><td>T34 Minimum Value</td><td>0</td><td></td><td>2278</td></tr>
<tr><td>9.5.3.4</td><td>T34 Maximum Value</td><td>10</td><td></td><td>2277</td></tr>
<tr><td colspan="5">Outputs for status signals</td></tr>
<tr><td><strong>5.26.1.1</strong></td><td><strong>Ready Output</strong></td><td><strong>Integrated I/O Relay T2</strong></td><td></td><td><strong>205</strong></td></tr>
<tr><td>5.26.1.2</td><td>Run Output</td><td>None</td><td></td><td>206</td></tr>
<tr><td>5.26.1.3</td><td>On Reference Output</td><td>None</td><td></td><td>207</td></tr>
<tr><td><strong>5.26.1.4</strong></td><td><strong>Fault Event Output</strong></td><td><strong>Integrated I/O Relay T5</strong></td><td></td><td><strong>208</strong></td></tr>
<tr><td>5.26.1.5</td><td>Warning Event Output</td><td>None</td><td></td><td>209</td></tr>
<tr><td>5.26.1.26</td><td>Motor Disconnected Output</td><td>None</td><td></td><td>216</td></tr>
<tr><td colspan="5">Operation with the control panel (local mode settings)</td></tr>
<tr><td>5.5.3.1</td><td>Allow Control Panel Force Stop</td><td>Enabled</td><td></td><td>106</td></tr>
<tr><td>5.5.3.2</td><td>Control Panel Mode</td><td>Allow Local Control</td><td></td><td>107</td></tr>
<tr><td>5.5.3.3</td><td>Continue Operation in Control Panel</td><td>Enabled</td><td></td><td>108</td></tr>
<tr><td>5.5.3.4</td><td>Control Panel Stop Button Action</td><td>Stop, Hold to Coast</td><td></td><td>110</td></tr>
<tr><td><strong>5.5.3.5</strong></td><td><strong>Operation Mode in Local Control</strong></td><td><strong>Keep Operation Mode</strong></td><td></td><td><strong>5422</strong></td></tr>
<tr><td>5.5.3.10</td><td>Control Panel Speed Reference Source</td><td>Control Panel Reference</td><td></td><td>1912</td></tr>
<tr><td colspan="5">Shown status values</td></tr>
<tr><td>8.3.2.1</td><td>Status Line Left</td><td>Actual Output Value</td><td></td><td>4332</td></tr>
<tr><td>8.3.2.2</td><td>Status Line Right</td><td>Actual Reference Value</td><td></td><td>4331</td></tr>
<tr><td>8.3.2.3</td><td>Status Line Center</td><td>Motor Shaft Power</td><td></td><td>4333</td></tr>
<tr><td>8.3.3.1</td><td>Status Value 1.1</td><td>Actual Output Value</td><td></td><td>300</td></tr>
<tr><td>8.3.3.2</td><td>Status Value 1.2</td><td>None</td><td></td><td>301</td></tr>
<tr><td>8.3.3.3</td><td>Status Value 1.3</td><td>None</td><td></td><td>302</td></tr>
<tr><td>8.3.3.4</td><td>Status Value 1.4</td><td>None</td><td></td><td>303</td></tr>
<tr><td>8.3.3.5</td><td>Status Value 1.5</td><td>None</td><td></td><td>304</td></tr>
<tr><td>8.3.4.1</td><td>Status Value 2.1</td><td>Motor Shaft Speed</td><td></td><td>310</td></tr>
<tr><td>8.3.4.2</td><td>Status Value 2.2</td><td>Motor Torque</td><td></td><td>311</td></tr>
<tr><td>8.3.4.3</td><td>Status Value 2.3</td><td>Motor Shaft Power</td><td></td><td>312</td></tr>
<tr><td>8.3.4.4</td><td>Status Value 2.4</td><td>None</td><td></td><td>313</td></tr>
<tr><td>8.3.4.5</td><td>Status Value 2.5</td><td>None</td><td></td><td>314</td></tr>
</table>
</div>

<span id="page-93"></span>
