# Configuration Examples

## Overview

This section describes the common connection diagrams and the required parameter settings for configuring the example applications. The required settings for the connected motors are not covered. To simplify any necessary adjustments, the parameter lists in the following chapters also contain many parameters whose settings do not have to be changed from their default values for the described application. The parameters whose settings differ from the default settings are bolded in the parameter tables. The examples are using the Advanced Control Place for configuring the sources for commands and the reference (see parameter 5.5.2.1 Control Place Selection and parameter group 5.5.6 Combined Control). This makes it easier to add alternative sources and combine them by applying logic.

iC7 has 2 different control board variants, with either a serial or Ethernet connection. The variants are shown in the following picture.

<span id="page-82"></span>

![](../_img/p0082-01.png){width=682px}

**Figure 69: Standard Control Board and Wiring**

<span id="page-83"></span>

NOTE: Selection lists with inputs and/or outputs consist of the name of the hardware option and the numbers of the terminals. For example, terminal number 13 of the Integrated I/O is called Integrated I/O T13 in the selection list.

## Speed Control 1: Basic Speed Control with Analog Reference

Basic speed control with a digital input for the START/STOP signal, an analog reference signal (0–10 V, 15–50 Hz), and relays for the signals Drive Ready and Fault.

The parameters whose settings differ from the default settings are bolded in the parameter table.

![](../_img/p0083-05.png){width=682px}

**Figure 70: Wiring Diagram for Basic Speed Control with Analog Reference**

**Table 18: Settings for Basic Speed Control with Analog Reference**

|**Index**|**Parameter**|**Setting**|**Unit**|**Parameter**<br>**number**|
|---|---|---|---|---|
|_Operation m_|_ode settings and digital inputs for commands_||||
|5.5.6.9|Combined Coast Inverse Input A|**Fieldbus coast**||4724|
|5.5.6.10|Combined Coast Inverse Input B|**Integrated I/O T18 Digital Input**||4744|
|5.4.2.16|Operation Mode|Speed control||2500|
|5.5.2.1|Control Place Selection|Combined control||114|
|5.5.6.1|Combined Start Input A|Fieldbus Start||4722|
|5.5.6.2|Combined Start Input B|Integrated I/O T13 Digital Input||4742|
|5.5.6.3|Combined Start Logic|**OR**||1933|
|8.2.3|Speed Unit|Hz||2813|
|5.8.3.1|Maximum Speed Limit|50|Hz|1729|
|5.8.3.3|Minimum Speed Limit|**15**|Hz|1722|
|_Source, ran_|_ge, and terminal settings for the reference signal_||||
|5.5.6.20|Cmb. Speed Reference Source|Fieldbus reference, Reference 1 input||1915|

<span id="page-84"></span>

**Table 18: Settings for Basic Speed Control with Analog Reference -** (continued)

|**Index**|**Parameter**|**Setting**|**Unit**|**Parameter**<br>**number**|
|---|---|---|---|---|
|5.8.4.1|Speed Reference 1 Input|Integrated I/O T33 Analog Input||501|
|5.8.4.3|Speed Reference 1 Max.|50|Hz|1724|
|5.8.4.4|Speed Reference 1 Min.|**15**|Hz|1725|
|9.5.2.1|T33 Terminal Mode|Analog Input||2020|
|9.5.2.2|T33 Terminal Type|Voltage||2273|
|9.5.2.3|T33 Minimum Value|0||2272|
|9.5.2.4|T33 Maximum Value|10||2271|
|_Outputs for s_|_tatus signals_||||
|5.26.1.1|Ready Output|**Integrated I/O Relay T2**||205|
|5.26.1.2|Run Output|None||206|
|5.26.1.3|On Reference Output|None||207|
|5.26.1.4|Fault Event Output|**Integrated I/O Relay T5**||208|
|5.26.1.5|Warning Event Output|None||209|
|5.26.1.26|Motor Disconnected Output|None||216|
|_Operation w_|_ith the control panel (local mode settings)_||||
|5.5.3.1.1|Allow Local Control Force Stop|Enabled||106|
|5.5.3.1.2|Local Control Mode|Allow Local Control||107|
|5.5.3.1.3|Continue Operation in Local Control|Enabled||108|
|5.5.3.1.4|Local Control Stop Button Action|Stop, Hold to Coast||110|
|5.5.3.1.5|Operation Mode in Local Control|Switch to Speed Control||5422|
|5.5.3.2.1|Local Speed Reference Source|Local reference||1912|
|_Shown statu_|_s values_||||
|8.3.2.1|Status Line Left|Actual Output Value||4332|
|8.3.2.2|Status Line Right|Actual Reference Value||4331|
|8.3.2.3|Status Line Center|Motor Shaft Power||4333|
|8.3.3.1|Status Value 1.1|Actual Output Value||300|
|8.3.3.2|Status Value 1.2|None||301|
|8.3.3.3|Status Value 1.3|None||302|
|8.3.3.4|Status Value 1.4|None||303|
|8.3.3.5|Status Value 1.5|None||304|
|8.3.4.1|Status Value 2.1|Motor Shaft Speed||310|
|8.3.4.2|Status Value 2.2|Motor Torque||311|
|8.3.4.3|Status Value 2.3|Motor Shaft Power||312|
|8.3.4.4|Status Value 2.4|None||313|
|8.3.4.5|Status Value 2.5|None||314|

![](../_img/p0084-03.png){width=701px}

<span id="page-85"></span>

## Speed Control 2: Basic Speed Control with 4 Preset References

Basic speed control with a digital input for the START/STOP signal, 4 preset references (25%, 12.5 Hz / 50%, 25 Hz / 75%, 37.5 Hz / 100%, 50 Hz), and relays for the signals Drive Ready and Fault.

|+24 V<br>+24 V<br>D I1<br>D I2<br>O (X11)|11<br>12<br>13<br>14<br>iC7|Start/Stop<br>Reference bit 0|e30bm597.11||**T14 (Ref-**<br>**erence bit**<br>**0)**|**T15 (Ref-**<br>**erence bit**<br>**1)**|**Resulting**<br>**reference**|
|---|---|---|---|---|---|---|---|
|DI/DO<br>DI/DO<br>D I3<br>D I4<br>Digital I/|1<br>15<br>2<br>16<br>17<br>18|Coast Inverse<br>Reference bit 1||Preset<br>Speed 1|0|0|12.5 Hz|
|GND<br>GND|19<br>20|||Preset|0|1|25 Hz|
|AO1<br>12)|31|||Speed 2||||
|+10 V<br>AI 1<br>I/O (X|32<br>33|||Preset|1|0|37.5 Hz|
|<br>AI 2<br> <br>alog|34<br>|||Speed 3||||
|GND<br>An|35|||Preset|1|1|50 Hz|
|Relay 1<br>(X102)|01<br>02<br>03|Drive ready||Speed 4||||
|Relay 2<br>(X102)|04<br>05<br>06|Fault||||||

**Figure 71: Wiring Diagram for Basic Speed Control with 4 Preset References**

The parameters whose settings differ from the default settings are bolded in the following table.

**Table 19: Settings for Basic Speed Control with 4 Preset References**

|**Index**|**Parameter**|**Setting**|**Unit**|**Parameter**<br>**number**|
|---|---|---|---|---|
|_Operation m_|_ode settings and digital inputs for commands_||||
|5.5.6.9|Combined Coast Inverse Input A|**Fieldus coast**||4724|
|5.5.6.10|Combined Coast Inverse Input B|**Integrated I/O T18 Digital Input**||4744|
|5.4.2.16|Operation Mode|Speed control||2500|
|5.5.2.1|Control Place Selection|Combined control||114|
|5.5.6.1|Combined Start Input A|Fieldbus Start||4722|
|5.5.6.2|Combined Start Input B|Integrated I/O T13 Digital Input||4742|
|5.5.6.3|Combined Start Logic|**OR**||1933|
|8.2.3|Speed Unit|Hz||2813|
|5.8.3.1|Maximum Speed Limit|50|Hz|1729|
|5.8.3.3|Minimum Speed Limit|0|Hz|1722|
|_Source, ran_|_ge, and terminal settings for the reference signal_||||
|5.5.6.20|Cmb. Speed Reference Source|**Fieldbus reference, Preset reference**||1915|
|5.8.4.7|Preset Speed Reference Selector|**Bit Selection**||702|
|5.8.4.8|Preset Speed 1|**12.5**|Hz|703|
|5.8.4.9|Preset Speed 2|**25**|Hz|704|

<span id="page-86"></span>

**Table 19: Settings for Basic Speed Control with 4 Preset References -** (continued)

|**Index**|**Parameter**|**Setting**|**Unit**|**Parameter**|
|---|---|---|---|---|
|||||**number**|
|5.8.4.10|Preset Speed 3|**37.5**|Hz|705|
|5.8.4.11|Preset Speed 4|**50**|Hz|706|
|5.8.4.16|Preset Speed Reference Bit 0 Input|**Integrated I/O T14 Digital Input**||711|
|5.8.4.17|Preset Speed Reference Bit 1 Input|**Integrated I/O T17 Digital Input**||712|
|_Outputs for s_|_tatus signals_||||
|5.26.1.1|Ready Output|**Integrated I/O Relay T2**||205|
|5.26.1.2|Run Output|None||206|
|5.26.1.3|On Reference Output|None||207|
|5.26.1.4|Fault Event Output|**Integrated I/O Relay T5**||208|
|5.26.1.5|Warning Event Output|None||209|
|5.26.1.26|Motor Disconnected Output|None||216|
|_Operation w_|_ith the control panel (local mode settings)_||||
|5.5.3.1|Allow Control Panel Force Stop|Enabled||106|
|5.5.3.2|Control Panel Mode|Allow Control Panel||107|
|5.5.3.3|Continue Operation in Control Panel|Enabled||108|
|5.5.3.4|Control Panel Stop Button Action|Stop, Hold to Coast||110|
|5.5.3.5|Operation Mode in Local Control|Switch to Speed Control||5422|
|5.5.3.10|Control Panel Speed Reference Source|Control Panel Reference||1912|
|_Shown statu_|_s values_||||
|8.3.2.1|Status Line Left|Actual Output Value||4332|
|8.3.2.2|Status Line Right|Actual Reference Value||4331|
|8.3.2.3|Status Line Center|Motor Shaft Power||4333|
|8.3.3.1|Status Value 1.1|Actual Output Value||300|
|8.3.3.2|Status Value 1.2|None||301|
|8.3.3.3|Status Value 1.3|None||302|
|8.3.3.4|Status Value 1.4|None||303|
|8.3.3.5|Status Value 1.5|None||304|
|8.3.4.1|Status Value 2.1|Motor Shaft Speed||310|
|8.3.4.2|Status Value 2.2|Motor Torque||311|
|8.3.4.3|Status Value 2.3|Motor Shaft Power||312|
|8.3.4.4|Status Value 2.4|None||313|
|8.3.4.5|Status Value 2.5|None||314|

## Pressure Control (PID)

Pressure control with a digital input for the START/STOP signal, a fixed setpoint, a pressure sensor (0–5 bar / 0–10 V), and relays for the signals Drive Ready and Fault.

<span id="page-87"></span>

The parameters whose settings differ from the default settings are bolded in the parameter table.

|iC7|99.11||||
|---|---|---|---|---|
|+24 V<br>+24 V<br>|11<br>12<br>m5||||
|<br>D I1<br>D I2<br>DI/DO1<br>DI/DO2<br>D I3<br>D I4<br>GND<br>GND<br>Digital I/O (X11)|13<br>14<br>15<br>16<br>17<br>18<br>19<br>20<br>Start/Stop<br>e30b<br>Coast Inverse||||
|AO1<br>+10 V<br>AI 1<br>AI 2<br>GND<br>Analog I/O (X12)|31<br>32<br>33<br>34<br>35<br>4 - 20 mA<br>Feedback Signal||||
|Relay 1<br>(X102)|Drive ready<br>01<br>02<br>03||||
|elay 2<br>X102)|04<br>05<br><br>Fault||||
|R<br>(<br>**Figure 72: Wi**<br>**Table 20: Sett**|06<br>**ring Diagram for Pressure Control**<br>**ings for Pressure Control**||||
|**Index**|**Parameter**|**Setting**|**Unit**|**Parameter**|
|_Operation m_|_ode settings and digital inputs for commands_|||**number**|
|5.5.6.9|Combined Coast Inverse Input A|**Fieldbus coast**||4724|
|5.5.6.10|Combined Coast Inverse Input B|**Integrated I/O T18 Digital Input**||4744|
|5.4.2.16|Operation Mode|**Process control**||2500|
|5.5.2.1|Control Place Selection|Combined Control||114|
|5.5.6.1|Combined Start Input A|Fieldbus Start||4722|
|5.5.6.2|Combined Start Input B|Integrated I/O T13 Digital Input||4742|
|5.5.6.3|Advanced Start Logic|**OR**||1933|
|8.2.3|Speed Unit|Hz||2813|
|5.8.3.1|Maximum Speed Limit|50|Hz|1729|
|5.8.3.3|Minimum Speed Limit|0|Hz|1722|
|**5.10.2.3**|**Process Unit**|**bar**||**6628**|
|_Source, rang_|_e, and terminal settings for the reference signal_||||
|5.5.6.20|Cmb. Process Reference Source|**Fieldbus reference, Preset reference**||6054|
|5.10.2.4|Process Input Max. Limit|**5**|bar|6013|
|5.10.2.5|Process Input Min. Limit|0|bar|6014|
|5.10.3.9|Preset Process Reference Selector|Preset 1||6032|
|**5.10.3.13**|**Preset Process Ref. 1**|**Entered value**|**bar**|**6037**|
|_Range and t_|_erminal settings for the feedback signal_||||
|5.10.4.1|Feedback Mode|Feedback 1||6106|

**Figure 72: Wiring Diagram for Pressure Control**

**Table 20: Settings for Pressure Control**

<span id="page-88"></span>

**Table 20: Settings for Pressure Control  -** (continued)

|**Index**|**Parameter**|**Setting**|**Unit**|**Parameter**<br>|
|---|---|---|---|---|
|||||**number**|
|5.10.4.2|Feedback 1 Type|Analog Feedback Terminal||6021|
|**5.10.4.3**|**Feedback 1 Maximum Scaling**|**5**|**bar**|**6015**|
|5.10.4.4|Feedback 1 Minimum Scaling|0|bar|6016|
|5.10.4.5|Analog Input Feedback 1|Integrated I/O T34 Analog Input||6027|
|9.5.3.1|T34 Terminal Mode|Analog Input||2021|
|9.5.3.2|T34 Terminal Type|Voltage||2279|
|9.5.3.3|T34 Minimum Value|0||2278|
|9.5.3.4|T34 Maximum Value|10||2277|
|_Outputs for s_|_tatus signals_||||
|**5.26.1.1**|**Ready Output**|**Integrated I/O Relay T2**||**205**|
|5.26.1.2|Run Output|None||206|
|5.26.1.3|On Reference Output|None||207|
|**5.26.1.4**|**Fault Event Output**|**Integrated I/O Relay T5**||**208**|
|5.26.1.5|Warning Event Output|None||209|
|5.26.1.26|Motor Disconnected Output|None||216|
|_Operation w_|_ith the control panel (local mode settings)_||||
|5.5.3.1|Allow Control Panel Force Stop|Enabled||106|
|5.5.3.2|Control Panel Mode|Allow Local Control||107|
|5.5.3.3|Continue Operation in Control Panel|Enabled||108|
|5.5.3.4|Control Panel Stop Button Action|Stop, Hold to Coast||110|
|**5.5.3.5**|**Operation Mode in Local Control**|**Keep Operation Mode**||**5422**|
|5.5.3.10|Control Panel Speed Reference Source|Control Panel Reference||1912|
|_Shown statu_|_s values_||||
|8.3.2.1|Status Line Left|Actual Output Value||4332|
|8.3.2.2|Status Line Right|Actual Reference Value||4331|
|8.3.2.3|Status Line Center|Motor Shaft Power||4333|
|8.3.3.1|Status Value 1.1|Actual Output Value||300|
|8.3.3.2|Status Value 1.2|None||301|
|8.3.3.3|Status Value 1.3|None||302|
|8.3.3.4|Status Value 1.4|None||303|
|8.3.3.5|Status Value 1.5|None||304|
|8.3.4.1|Status Value 2.1|Motor Shaft Speed||310|
|8.3.4.2|Status Value 2.2|Motor Torque||311|
|8.3.4.3|Status Value 2.3|Motor Shaft Power||312|
|8.3.4.4|Status Value 2.4|None||313|
|8.3.4.5|Status Value 2.5|None||314|

<span id="page-89"></span>
