# 5.32 Parameter Group 36-** Programmable I/O Option

|5.32**Param**|**eter Group 36-** Programmabl**|**e I/O Option**||

## 5.32.1 36-0* I/O Mode

## 36-00 Term. X49/1 Mode

|**Default value:**|[1] Voltage|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0604-05.png){width=362px}

Select the output mode of analog terminal X49/1.

**Option Name Description** [0] Current [1]* Voltage [2] PT1000 [°C] [3] PT1000 [°F] [4] Ni 1000 [°C] [5] Ni 1000 [°F]

![](../_img/p0604-08.png){width=362px}

## 36-01 Term. X49/3 Mode

|**Default value:**|[1] Voltage|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0604-11.png){width=362px}

Select the output mode of analog terminal X49/3.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Current||
|[1]*|Voltage||
|[2]|PT1000 [°C]||
|[3]|PT1000 [°F]||
|[4]|Ni 1000 [°C]||
|[5]|Ni 1000 [°F]||

<span id="page-605"></span>

## 36-02 Term. X49/5 Mode

|**Default value:**|[1] Voltage|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0605-03.png){width=362px}

Select the output mode of analog terminal X49/5.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Current||
|[1]*|Voltage||
|[2]|PT1000 [°C]||
|[3]|PT1000 [°F]||
|[4]|Ni 1000 [°C]||
|[5]|Ni 1000 [°F]||

![](../_img/p0605-06.png){width=362px}

## 36-03 Term. X49/7 Mode

|**Default value:**|[0] Voltage 0–10V|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0605-09.png){width=362px}

Select the output mode of analog terminal X49/7.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Voltage 0–10V||
|[1]|Voltage 2–10V||
|[2]|Current 0–20mA||
|[3]|Current 4–20mA||
|[4]|Digital||

![](../_img/p0605-12.png){width=362px}

## 36-04 Term. X49/9 Mode

|**Default value:**|[0] Voltage 0–10V|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0605-15.png){width=362px}

Select the output mode of analog terminal X49/9.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Voltage 0–10V||
|[1]|Voltage 2–10V||
|[2]|Current 0–20mA||
|[3]|Current 4–20mA||
|[4]|Digital||

![](../_img/p0605-18.png){width=701px}

<span id="page-606"></span>

## 36-05 Term. X49/11 Mode

|**Default value:**|[0] Voltage 0–10V|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0606-03.png){width=362px}

Select the output mode of analog terminal X49/11.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Voltage 0–10V||
|[1]|Voltage 2–10V||
|[2]|Current 0–20mA||
|[3]|Current 4–20mA||
|[4]|Digital||

## 5.32.2 36-1* Analog Input X49/1

## 36-10 Terminal X49/1 Low Voltage

|**Default value:**|0.07 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the voltage corresponding to the low reference value set in parameter 36-14 Term. X49/1 Low Ref./Feedb. Value.

## 36-11 Terminal X49/1 Low Current

|**Default value:**|4 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the low reference value set in parameter 36-14 Term. X49/1 Low Ref./Feedb. Value.

## 36-12 Terminal X49/1 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the high reference value set in parameter 36-15 Term. X49/1 High Ref./Feedb. Value.

## 36-13 Terminal X49/1 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the high reference value set in parameter 36-15 Term- X49/1 High Ref./Feedb. Value.

<span id="page-607"></span>

## 36-14 Terminal X49/1 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-10 Terminal X49/1 Low Voltage or parameter 36-11 Terminal X49/1 Low Current.

## 36-15 Terminal X49/1 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-12 Terminal X49/1 High Voltage or parameter X49/1 High Current.

## 36-16 Term. X49/1 Filter Time Constant

|**Default value:**|0.005 s|**Parameter type:**|Range, 0.005 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X49/1. A high time constant value improves dampening but also increases the time delay through the filter.

## 36-17 Term. X49/1 Live Zero

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter for either disabling or enabling the live zero monitoring function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

## 5.32.3 36-2* Analog Input X49/3

## 36-20 Terminal X49/3 Low Voltage

|**Default value:**|0.007 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

<span id="page-608"></span>

Enter the voltage corresponding to the low reference value set in parameter 36-24 Term. X49/3 Low Ref./Feedb. Value.

## 36-21 Terminal X49/3 Low Current

|**Default value:**|4 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the low reference value set in parameter 36-24 Term. X49/3 Low Ref./Feedb. Value.

## 36-22 Terminal X49/3 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the high reference value set in parameter 36-25 Term. X49/3 High Ref./Feedb. Value.

## 36-23 Terminal X49/3 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the high reference value set in parameter 36-25 Term. X49/3 High Ref./Feedb. Value.

## 36-24 Terminal X49/3 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-20 Terminal X49/1 Low Voltage or parameter 36-21 Terminal X49/1 Low Current.

## 36-25 Terminal X49/3 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-22 Terminal X49/3 High Voltage or parameter 36-23 Terminal X49/3 High Current.

## 36-26 Term. X49/3 Filter Time Constant

|**Default value:**|0.005 s|**Parameter type:**|Range, 0.005 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0608-19.png){width=701px}

<span id="page-609"></span>

|**Data type:**<br>Uint16|**Change during operation:**|True|
|---|---|---|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X49/3. A high time constant value improves dampening but also increases the time delay through the filter.

## 36-27 Term. X49/3 Live Zero

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter for either disabling or enabling the live zero monitoring function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

## 5.32.4 36-3* Analog Input X49/5

## 36-30 Terminal X49/5 Low Voltage

|**Default value:**|0.07 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the low reference value set in parameter 36-34 Term. X49/5 Low Ref./Feedb. Value.

## 36-31 Terminal X49/3 Low Current

|**Default value:**|4 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the low reference value set in parameter 36-34 Term. X49/5 Low Ref./Feedb. Value.

## 36-32 Terminal X49/5 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the high reference value set in parameter 36-35 Term. X49/5 High Ref./Feedb. Value.

## 36-33 Terminal X49/5 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the high reference value set in parameter 36-35 Term. X49/5 High Ref./Feedb. Value.

<span id="page-610"></span>

## 36-34 Terminal X49/5 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-30 Terminal X49/5 Low Voltage or parameter 36-31 Terminal X49/4 Low Current.

## 36-35 Terminal X49/5 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999 -|
|---|---|---|---|
||||999999.999|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-32 Terminal X49/5 High Voltage or parameter 36-33 Terminal X49/5 High Current.

## 36-36 Term. X49/5 Filter Time Constant

|**Default value:**|0.005 s|**Parameter type:**|Range, 0.005 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X49/3. A high time constant value improves dampening but also increases the time delay through the filter.

## 36-37 Term. X49/5 Live Zero

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Use this parameter for either disabling or enabling the live zero monitoring function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]*|Enabled||

## 5.32.5 36-4* Output X49/7

## 36-40 Terminal X49/7 Analogue Output

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the functionality of terminal X49/7.

<span id="page-611"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No description|Indicates no signal on the analog output.|
|[52]|MCO||
|[100]|Output freq. 0–100|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference Min–Max|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA<br>Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =<br>10 mA; +100% = 20 mA.|
|[102]|Feedback ±200%|-200% to +200% of parameter3-03 Maximum reference, (0–100 V)|
|[103]|Motor cur. 0–Imax|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160 %=38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scaleis:|
|[104]|Torque 0–Tlim|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque 0–Tnom|The torque is related to the motor torque setting.|
|[106]|Power 0–Pnom|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed 0–HighLim|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque ±160%|Torque reference related to 160% torque.|
|[109]|Out frq 0–Fmax|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|Ext. closed loop 1|0–100%, (0–10 V)|
|[114]|Ext. closed loop 2|0–100%, (0–10 V)|
|[115]|Ext. closed loop 3|0–100%, (0–10 V)|
|[139]|Bus ctrl|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val||
|[156]|Flow rate||
|[254]|DC link||
|**36-41 Terminal X**|**49/7 Digital Output**||
|**Default value:**|[0] No operation|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

<span id="page-612"></span>

Select the function of terminal X49/7 as a digital output.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|All digital and relay outputs are by default set to No Operation.|
|[1]|Control ready|The control card is ready.|
|[2]|Drive ready|The drive is ready to operate. Mains and control supplies are OK.|
|[3]|Drive rdy/rem ctrl|The drive is ready for operation and is in auto-on mode.|
|[4]|Standby/no warning|The drive is ready for operation. No start or stop command is<br>given (start/disable). There are no warnings.|
|[5]|Running|The motor is running, and shaft torque is present.|
|[6]|Running/no warning|Output speed is higher than the speed set in parameter1-81 Min<br>Speed for Function at Stop [RPM]. The motor runs and there are<br>no warnings.|
|[8]|Run on ref/no warn|The motor runs at reference speed. No warnings.|
|[9]|Alarm|An alarm activates the output. No warnings.|
|[10]|Alarm or warning|An alarm or a warning activates the output.|
|[11]|At torque limit|The torque limit set in parameter4-16 Torque Limit Motor Modeor<br>parameter4-17 Torque Limit Generator Modehas been exceeded.|
|[12]|Out of current range|The motor current is outside the range set inparameter 4-18<br>Current Limit.|
|[13]|Below current, low|The motor current is lower than set in parameter4-50 Warning<br>Current Low.|
|[14]|Above current, high|The motor current is higher than set in parameter4-51 Warning<br>Current High.|
|[15]|Out of speed range|Output speed/frequency is outside the frequency range set in<br>parameter4-52 Warning Speed Lowand parameter4-53 Warning<br>Speed High.|
|[16]|Below speed, low|Output speed is lower than the setting in parameter4-52 Warning<br>Speed Low.|
|[17]|Above speed, high|Output speed is higher than the setting inparameter 4-53<br>Warning Speed High.|
|[18]|Out of feedb. range|Feedback is outside the range set in parameter4-56 Warning<br>Feedback Lowand parameter4-57 Warning Feedback High.|
|[19]|Below feedback, low|Feedback is below the limit set in parameter4-56 Warning<br>Feedback Low.|
|[20]|Above feedback, high|Feedback is above the limit set in parameter4-57 Warning<br>Feedback High.|
|[21]|Thermal warning|Thermal warning turns on when the temperature exceeds the<br>limit either in motor, drive, brake resistor, or connected thermistor.|
|[25]|Reverse|The motor runs (or is ready to run) clockwise when logic = 0 and<br>counterclockwise when logic = 1. The output changes as soon as<br>the reversing signal is applied.|
|[26]|Bus OK|Active communication (no timeout) via the serial communication<br>port.|

<span id="page-613"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[27]|Torque limit & stop|Use for performing a coasted stop in a torque limit condition.<br>If the drive has received a stop signal and is in torque limit, the<br>signal is logic 0.|
|[28]|Brake, no brake war|Brake is active and there are no warnings.|
|[29]|Brake ready, no fault|Brake is ready for operation and there are no faults.|
|[30]|Brake fault (IGBT)|Output is logic 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake<br>module. Use the digital output/relay to cut out the main voltage<br>from the drive.|
|[33]|Safe stop active|Indicates that the Safe Torque Off on terminal 37 has been<br>activated.|
|[35]|External interlock|The external interlock function has been activated via 1 of the<br>digital inputs.|
|[40]|Out of ref range|Active when the actual speed is outside the settings in parameter<br>4-52 Warning Speed Lowto parameter4-55 Warning Reference<br>High.|
|[41]|Below reference, low|Active when the actual speed is below speed reference setting.|
|[42]|Above ref, high|Active when actual speed is above speed reference setting.|
|[45]|Bus ctrl.|Controls digital output/relay via bus. The state of the output is set<br>in parameter5-90 Digital & Relay Bus Control. The output state is<br>retained in the event of a bus timeout.|
|[46]|Bus ctrl, 1 if timeout|Controls output via bus. The state of the output is set in parameter<br>5-90 Digital & Relay Bus Control. If a bus timeout occurs, the<br>output state is set high (on).|
|[47]|Bus ctrl, 0 if timeout|Controls output via bus. The state of the output is set in parameter<br>5-90 Digital & Relay Bus Control. If a bus timeout occurs, the<br>output state is set low (off).|
|[51]|MCO controlled||
|[59]|Remote, enable, no TW||
|[60]|Comparator 0|See parameter group13-1* Comparators. If comparator 0 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[61]|Comparator 1|See parameter group13-1* Comparators. If comparator 1 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[62]|Comparator 2|See parameter group13-1* Comparators. If comparator 2 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[63]|Comparator 3|See parameter group13-1* Comparators. If comparator 3 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[64]|Comparator 4|See parameter group13-1* Comparators. If comparator 4 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[65]|Comparator 5|See parameter group13-1* Comparators. If comparator 5 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[66]|Comparator 6|See parameter group13-1* Comparators. If comparator 6 in SLC is<br>true, the output goes high. Otherwise, it is low.|

<span id="page-614"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[67]|Comparator 7|See parameter group13-1* Comparators. If comparator 7 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[68]|Comparator 8|See parameter group13-1* Comparators. If comparator 8 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[69]|Comparator 9|See parameter group13-1* Comparators. If comparator 9 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[70]|Logic rule 0|See parameter group13-1* Comparators. If logic rule 0 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[71]|Logic rule 1|See parameter group13-4* Logic Rules. If logic rule 1 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[72]|Logic rule 2|See parameter group13-4* Logic Rules. If logic rule 2 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[73]|Logic rule 3|See parameter group13-4* Logic Rules. If logic rule 3 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[74]|Logic rule 4|See parameter group13-4* Logic Rules. If logic rule 4 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[75]|Logic rule 5|See parameter group13-4* Logic Rules. If logic rule 5 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[76]|Logic rule 6|See parameter group13-4* Logic Rules. If logic rule 6 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[77]|Logic rule 7|See parameter group13-4* Logic Rules. If logic rule 7 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[78]|Logic rule 8|See parameter group13-4* Logic Rules. If logic rule 8 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[79]|Logic rule 9|See parameter group13-4* Logic Rules. If logic rule 9 in SLC is<br>true, the output goes high. Otherwise, it is low.|
|[80]|SL digital output A|See parameter13-52 SL Controller Action. Output A is low on<br>smart logic action[32] Set digital out A low. Output A is high on<br>smart logic action[38].|
|[81]|SL digital output B|See parameter13-52 SL Controller Action. Output B is low on<br>smart logic action[33] Set digital out B low. Output B is high on<br>smart logic action[39].|
|[82]|SL digital output C|See parameter13-52 SL Controller Action. Output C is low on<br>smart logic action[34] Set digital out C low. Output C is high on<br>smart logic action[40].|
|[83]|SL digital output D|See parameter13-52 SL Controller 1 Action. Output D is low on<br>smart logic action[35] Set digital out D low. Output D is high on<br>smart logic action[41].|
|[84]|SL digital output E|See parameter13-52 SL Controller Action. Output E is low on<br>smart logic action[36] Set digital out E low. Output E is high on<br>smart logic action[42].|
|[85]|SL digital output F|See parameter13-52 SL Controller Action. Output F is low on<br>smart logic action[37] Set digital out F low. Output F is high on<br>smart logic action[43].|

<span id="page-615"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[90]|kWh counter pulse||
|[120]|System on ref||
|[150]|CBM warning||
|[151]|ATEX ETR cur. alarm|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 164, ATEX ETR_<br>_cur.lim.alarm_is active, the output is 1.|
|[152]|ATEX ETR freq. alarm|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 166, ATEX ETR_<br>_freq.lim.alarm_is active, the output is 1.|
|[153]|ATEX ETR cur. warning|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_alarm 163, ATEX ETR_<br>_cur.lim.warning_is active, the output is 1.|
|[154]|ATEX ETR freq. warning|Selectable if parameter1-90 Motor Thermal Protectionis set<br>to[20] ATEX ETRor[21] Advanced ETR. If_warning 165, ATEX ETR_<br>_freq.lim.warning_is active, the output is 1.|
|[155]|Verifying flow||
|[160]|No alarm|The output is high when no alarm is present.|
|[161]|Running reverse|The output is high when the drive is running counterclockwise<br>(the logical product of the status bits running AND reverse).|
|[164]|Local ref active, not OFF||
|[165]|Local ref active|The output is high when parameter3-13 Reference Siteis set to[2]<br>Localor when parameter3-13 Reference Siteis set to[0] Linked to<br>hand/autoat the same time as the LCP is in hand-on mode.|
|[166]|Remote ref active|The output is high when parameter3-13 Reference Siteis set to<br>[1] Remoteor[0] Linked to hand/autowhile the LCP is in auto-on<br>mode.|
|[167]|Start command activ|The output is high when there is an active start command (via<br>digital input, bus connection, [_Hand On_], or [_Auto On_]), and no stop<br>command is active.|
|[168]|Hand/Off|The output is high when the drive is in hand-on mode (as<br>indicated by the LED light above [_Hand On_]).|
|[169]|Auto mode|The output is high when the drive is in auto-on mode (as indicated<br>by the LED light above [_Auto On_]).|
|[173]|10Wh counter pulse||
|[180]|Clock fault|The clock function has been reset to default (2000-01-01) because<br>of a power failure.|
|[181]|Prev. maintenance|One or more of the preventive maintenance events programmed<br>in parameter23-10 Maintenance Itemhas passed the time for the<br>specified action in parameter23-22 Maintenance Action.|
|[182]|Deragging||
|[183]|Pre/post lube||
|[188]|AHF capacitor connect||

<span id="page-616"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[189]|External fan control|The internal logics for internal fan control is transferred to this<br>output to make it possible to control an external fan (relevant for|
|||hp duct cooling).|
|[190]|No-flow||
|[191]|Dry pump||
|[192]|End of curve||
|[193]|Sleep mode|The drive/system has entered sleep mode. See parameter group<br>22-4* Sleep Mode.|
|[194]|Broken belt|A broken-belt condition has been detected. Enable this function in<br>parameter22-60 Broken Belt Function.|
|[195]|Bypass valve control||
|[196]|Emergency mode|The drive operates in emergency mode. See parameter group<br>24-0* Emergency Mode.|
|[197]|Emcy mode was act.|The drive has been operating in emergency mode. In software<br>version 5.4X, this output is only active 1 minute after emergency<br>mode is stopped. See parameter group24-0* Emergency Mode.|
|[198]|Drive bypass|To be used as signal for activating an external electro-mechanical<br>bypass, switching the motor direct on line. See parameter group<br>24-1* Drive Bypass.|
|||**NOTICE**|
|||**LOSS OF CERTIFICATION**|
|||If enabling the drive bypass function, the drive is no longer<br>certified for using the Safe Torque Off in versions where<br>included.|
|[199]|Pipe filling||
|[200]|Full capacity||
|[201]|Pump 1 running||
|[202]|Pump 2 running||
|[203]|Pump 3 running||
|[204]|Pump 4 running||
|[205]|Pump 5 running||
|[206]|Pump 6 running||
|[207]|Pump 7 running||
|[208]|Pump 8 running||
|[209]|Pump 9 running||
|[236]|Ext. CL 1 on ref||
|[237]|Ext. CL 2 on ref||
|[238]|Ext. CL 3 on ref||
|[240]|RS flipflop 0|See parameter group13-1* Comparators.|

<span id="page-617"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[241]|RS flipflop 1|See parameter group13-1* Comparators.|
|[242]|RS flipflop 2|See parameter group13-1* Comparators.|
|[243]|RS flipflop 3|See parameter group13-1* Comparators.|
|[244]|RS flipflop 4|See parameter group13-1* Comparators.|
|[245]|RS flipflop 5|See parameter group13-1* Comparators.|
|[246]|RS flipflop 6|See parameter group13-1* Comparators.|
|[247]|RS flipflop 7|See parameter group13-1* Comparators.|
|[249]|Emcy m OPR unexpected|Emergency mode input or safe stop is not operating as expected,<br>for example, live zero monitoring on an analog input is activated.|
|[250]|Emcy mode limits|During emergency mode operation, 1 of the critical alarms has<br>been activated and suppressed by emergency mode. This may<br>lead to reduced drive performance and expected operation<br>lifetime before service is required.|
|[254]|Testing emcy mode|Emergency mode is activated in a special test mode where the<br>drive stops on all alarms.|

## 36-42 Terminal X49/7 Min Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Match the minimum output of terminal X49/7 with a required value. The required value is defined as a percentage of the value selected in parameter 36-40 Terminal X49/7 Analogue Output. To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale. The following example describes how the drive uses this parameter.

### Example:

- Parameter 36-03 Terminal X49/7 Mode = [0] Voltage 0–10 V.

- Parameter 36-40 Terminal X49/7 Analogue Output = [100] Output frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

Application requirement: If the output frequency is lower than 20 Hz, the output of terminal X49/7 should be 0 V. To fulfil the example requirement, enter 10% in parameter 36-42 Terminal X49/7 Min. Scale.

## 36-43 Terminal X49/7 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of terminal X49/7. For example, the scaling is done for the following reasons:

- To provide an output value lower than the maximum possible value.

- To provide the full signal range using output values lower than a certain limit.

To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale.

<span id="page-618"></span>

### Example:

- Parameter 36-03 Terminal X49/7 Mode = [0] Voltage 0–10 V

- Parameter 36-40 Terminal X49/7 Analogue Output = [100] Output Frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

**Example case 1:** 5 V maximum output is required when the output frequency is 200 Hz. Parameter 36-43 Terminal X49/7 Max. Scale x 100% = 200%.

**Example case 2:** 10 V maximum output is required when the output frequency is 150 Hz (75% of the maximum output frequency). Parameter 36-43 Terminal X49/7 Max. Scale = 75%.

## 36-44 Terminal X49/7 Bus Ctrl

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter contains the output level of terminal X49/7 if the terminal is controlled by bus.

## 36-45 Terminal X49/7 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

The drive sends the value of this parameter to the output terminal when the terminal is controlled by a fieldbus and a timeout is detected.

## 5.32.6 36-5* Output X49/9

## 36-50 Terminal X49/9 Analogue Output

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the functionality of terminal X49/9.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|Indicates no signal on the analog output.|
|[52]|MCO||
|[100]|Output frequency|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =|
|||10 mA; +100% = 20 mA.|
|[102]|Feedback||

<span id="page-619"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[103]|Motor current|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160 %=38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scaleis:|
|[104]|Torque rel to limit|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque relate to rated|The torque is related to the motor torque setting.|
|[106]|Power|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque|Torque reference related to 160% torque.|
|[109]|Out frq 0-Fmax|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|Ext. closed loop 1||
|[114]|Ext. closed loop 2||
|[115]|Ext. closed loop 3||
|[117]|Shaft power||
|[139]|Bus ctrl|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val||
|[156]|Flow rate||
|[254]|DC link||
|**36-51 Terminal X**|**49/9 Digital Output**||
|**Default value:**|[0] No operation|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|No operation||
|[1]|Control ready||
|[2]|Drive ready||
|[3]|Drive rdy/rem ctrl||
|[4]|Stand-by/no warning||
|[5]|Running||

<span id="page-620"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[6]|Running/no warning||
|[8]|Run on ref/no warn||
|[9]|Alarm||
|[10]|Alarm or warning||
|[11]|At torque limit||
|[12]|Out of current range||
|[13]|Below current, low||
|[14]|Above current, high||
|[15]|Out of speed range||
|[16]|Below speed, low||
|[17]|Above speed, high||
|[18]|Out of feedb. range||
|[19]|Below feedback, low||
|[20]|Above feedback, high||
|[21]|Thermal warning||
|[25]|Reverse||
|[26]|Bus OK||
|[27]|Torque limit & stop||
|[28]|Brake, no brake war||
|[29]|Brake ready, no fault||
|[30]|Brake fault (IGBT)||
|[33]|Safe stop active||
|[35]|External interlock||
|[40]|Out of ref range||
|[41]|Below reference, low||
|[42]|Above ref, high||
|[45]|Bus ctrl.||
|[46]|Bus ctrl, 1 if timeout||
|[47]|Bus ctrl, 0 if timeout||
|[51]|MCO controlled||
|[59]|Remote, enable, no TW||
|[60]|Comparator 0||
|[61]|Comparator 1||
|[62]|Comparator 2||
|[63]|Comparator 3||
|[64]|Comparator 4||
|[65]|Comparator 5||

![](../_img/p0620-02.png){width=701px}

<span id="page-621"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[66]|Comparator 6||
|[67]|Comparator 7||
|[68]|Comparator 8||
|[69]|Comparator 9||
|[70]|Logic rule 0||
|[71]|Logic rule 1||
|[72]|Logic rule 2||
|[73]|Logic rule 3||
|[74]|Logic rule 4||
|[75]|Logic rule 5||
|[76]|Logic rule 6||
|[77]|Logic rule 7||
|[78]|Logic rule 8||
|[79]|Logic rule 9||
|[80]|SL digital output A||
|[81]|SL digital output B||
|[82]|SL digital output C||
|[83]|SL digital output D||
|[84]|SL digital output E||
|[85]|SL digital output F||
|[90]|kWh counter pulse||
|[120]|Local ref active||
|[150]|CBM warning||
|[151]|ATEX ETR cur. alarm||
|[152]|ATEX ETR freq. alarm||
|[153]|ATEX ETR cur. warning||
|[154]|ATEX ETR freq. warning||
|[155]|Verifying flow||
|[160]|No alarm||
|[161]|Running reverse||
|[164]|Local ref active, not OFF||
|[165]|Local ref active||
|[166]|Remote ref active||
|[167]|Start command activ||
|[168]|Hand mode||
|[169]|Auto mode||
|[173]|10Wh counter pulse||

![](../_img/p0621-02.png){width=701px}

<span id="page-622"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[180]|Clock fault||
|[181]|Prev. Maintenance||
|[182]|Deragging||
|[183]|Pre/post lube||
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control||
|[190]|No-flow||
|[191]|Dry pump||
|[192]|End of curve||
|[193]|Sleep mode||
|[194]|Broken belt||
|[195]|Bypass valve control||
|[196]|Emergency mode||
|[197]|Emcy mode was act.||
|[198]|Drive bypass||
|[199]|Pipe filling||
|[200]|Full capacity||
|[201]|Pump 1 running||
|[202]|Pump 2 running||
|[203]|Pump 3 running||
|[204]|Pump 4 running||
|[205]|Pump 5 running||
|[206]|Pump 6 running||
|[207]|Pump 7 running||
|[208]|Pump 8 running||
|[209]|Pump 9 running||
|[236]|Ext. CL 1 on ref||
|[237]|Ext. CL 2 on ref||
|[238]|Ext. CL 3 on ref||
|[240]|RS flipflop 0||
|[241]|RS flipflop 1||
|[242]|RS flipflop 2||
|[243]|RS flipflop 3||
|[244]|RS flipflop 4||
|[245]|RS flipflop 5||
|[246]|RS flipflop 6||
|[247]|RS flipflop 7||

![](../_img/p0622-02.png){width=701px}

<span id="page-623"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[249]|Emcy m OPR unexpected||
|[250]|Emcy mode limits||
|[254]|Testing emcy mode||

![](../_img/p0623-02.png){width=362px}

## 36-52 Terminal X49/9 Min. Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Match the minimum output of terminal X49/9 with a required value. The required value is defined as a percentage of the value selected in parameter 36-50 Terminal X49/9 Analogue Output. To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale. The following example describes how the drive uses this parameter.

### Example:

- Parameter 36-04 Terminal X49/9 Mode = [0] Voltage 0–10 V.

- Parameter 36-50 Terminal X49/9 Analogue Output = [100] Output frequency.

- Parameter 4-19 Max Output Frequency= 200 Hz.

Application requirement: If the output frequency is lower than 20 Hz, the output of terminal X49/9 should be 0 V. To fulfill the example requirement, enter 10% in parameter 36-52 Terminal X49/9 Min. Scale.

## 36-53 Terminal X49/9 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of terminal X49/9. For example, the scaling is done for the following reasons:

- To provide an output value lower than the maximum possible value.

- To provide the full signal range using output values lower than a certain limit.

To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale.

### Example:

- Parameter 36-04 Terminal X49/9 Mode = [0] Voltage 0–10 V

- Parameter 36-50 Terminal X49/9 Analogue Output = [100] Output Frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

**Example case 1:** 5 V maximum output is required when the output frequency is 200 Hz. Parameter 36-53 Terminal X49/9 Max. Scale x 100% = 200%.

**Example case 2:** 10 V maximum output is required when the output frequency is 150 Hz (75% of the maximum output frequency). Parameter 36-53 Terminal X49/9 Max. Scale = 75%.

## 36-54 Terminal X49/9 Bus Ctrl

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0623-25.png){width=701px}

<span id="page-624"></span>

### Data type: N2 Change during operation: True

This parameter contains the output level of terminal X49/9 if the terminal is controlled by bus.

## 36-55 Terminal X49/9 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

The drive sends the value of this parameter to the output terminal when the terminal is controlled by a fieldbus and a timeout is detected.

## 5.32.7 36-6* Output X49/11

## 36-60 Terminal X49/11 Analogue Output

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the functionality of terminal X49/11.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|Indicates no signal on the analog output.|
|[52]|MCO||
|[100]|Output freq. 0–100|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =<br>10 mA; +100% = 20 mA.|
|[102]|Feedback ±200%||
|[103]|Motor cur. 0–Imax|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160<br>%=38.4 A. Motor normal current is 22 A, the readout is<br>11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scale<br>is:|
|[104]|Torque 0–Tlim|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque 0–Tnom|The torque is related to the motor torque setting.|
|[106]|Power 0–Pnom|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed 0–HighLim|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque ±160%|Torque reference related to 160% torque.|

<span id="page-625"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[109]|Out frq 0–Fmax|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|Ext. closed lopp 1||
|[114]|Ext. closed loop 2||
|[115]|Ext. closed loop 3||
|[117]|Shaft power||
|[139]|Bus ctrl|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val||
|[156]|Flow rate||
|[254]|DC link||
|**6-61 Terminal X**<br>**Default value:**|**49/11 Digital Output**<br>[0] No operation|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|No operation||
|[1]|Control ready||
|[2]|Drive ready||
|[3]|Drive rdy/rem ctrl||
|[4]|Stand-by/no warning||
|[5]|Running||
|[6]|Running/no warning||
|[8]|Run on ref/no warn||
|[9]|Alarm||
|[10]|Alarm or warning||
|[11]|At torque limit||
|[12]|Out of current range||
|[13]|Below current, low||
|[14]|Above current, high||
|[15]|Out of speed range||
|[16]|Below speed, low||
|[17]|Above speed, high||
|[18]|Out of feedb. range||
|[19]|Below feedback, low||

## 36-61 Terminal X49/11 Digital Output

<span id="page-626"></span>

|**Option**|**Name**<br>**Description**|
|---|---|
|[20]|Above feedback, high|
|[21]|Thermal warning|
|[25]|Reverse|
|[26]|Bus OK|
|[27]|Torque limit & stop|
|[28]|Brake, no brake war|
|[29]|Brake ready, no fault|
|[30]|Brake fault (IGBT)|
|[33]|Safe stop active|
|[35]|External interlock|
|[40]|Out of ref range|
|[41]|Below reference, low|
|[42]|Above ref, high|
|[45]|Bus ctrl.|
|[46]|Bus ctrl, 1 if timeout|
|[47]|Bus ctrl, 0 if timeout|
|[51]|MCO controlled|
|[59]|Remote, enable, no TW|
|[60]|Comparator 0|
|[61]|Comparator 1|
|[62]|Comparator 2|
|[63]|Comparator 3|
|[64]|Comparator 4|
|[65]|Comparator 5|
|[66]|Comparator 6|
|[67]|Comparator 7|
|[68]|Comparator 8|
|[69]|Comparator 9|
|[70]|Logic rule 0|
|[71]|Logic rule 1|
|[72]|Logic rule 2|
|[73]|Logic rule 3|
|[74]|Logic rule 4|
|[75]|Logic rule 5|
|[76]|Logic rule 6|
|[77]|Logic rule 7|
|[78]|Logic rule 8|

![](../_img/p0626-02.png){width=701px}

<span id="page-627"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[79]|Logic rule 9||
|[80]|SL digital output A||
|[81]|SL digital output B||
|[82]|SL digital output C||
|[83]|SL digital output D||
|[84]|SL digital output E||
|[85]|SL digital output F||
|[90]|kWh counter pulse||
|[120]|Local ref active||
|[150]|CBM warning||
|[151]|ATEX ETR cur. alarm||
|[152]|ATEX ETR freq. alarm||
|[153]|ATEX ETR cur. warning||
|[154]|ATEX ETR freq. warning||
|[155]|Verifying flow||
|[160]|No alarm||
|[161]|Running reverse||
|[164]|Local ref active, not OFF||
|[165]|Local ref active||
|[166]|Remote ref active||
|[167]|Start command activ||
|[168]|Hand mode||
|[169]|Auto mode||
|[173]|10Wh counter pulse||
|[180]|Clock fault||
|[181]|Prev. Maintenance||
|[182]|Deragging||
|[183]|Pre/post lube||
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control||
|[190]|No-flow||
|[191]|Dry pump||
|[192]|End of curve||
|[193]|Sleep mode||
|[194]|Broken belt||
|[195]|Bypass valve control||
|[196]|Emergency mode||

![](../_img/p0627-02.png){width=701px}

<span id="page-628"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[197]|Emcy mode was act.||
|[198]|Drive bypass||
|[199]|Pipe filling||
|[200]|Full capacity||
|[201]|Pump 1 running||
|[202]|Pump 2 running||
|[203]|Pump 3 running||
|[204]|Pump 4 running||
|[205]|Pump 5 running||
|[206]|Pump 6 running||
|[207]|Pump 7 running||
|[208]|Pump 8 running||
|[209]|Pump 9 running||
|[236]|Ext. CL 1 on ref||
|[237]|Ext. CL 2 on ref||
|[238]|Ext. CL 3 on ref||
|[240]|RS flipflop 0||
|[241]|RS flipflop 1||
|[242]|RS flipflop 2||
|[243]|RS flipflop 3||
|[244]|RS flipflop 4||
|[245]|RS flipflop 5||
|[246]|RS flipflop 6||
|[247]|RS flipflop 7||
|[249]|Emcy m OPR unexpected||
|[250]|Emcy mode limits||
|[254]|Testing emcy mode||

![](../_img/p0628-02.png){width=362px}

### 36-62 Terminal X49/11 Min. Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Match the minimum output of terminal X49/11 with a required value. The required value is defined as a percentage of the value selected in parameter 36-60 Terminal X49/11 Analogue Output. To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale. The following example describes how the drive uses this parameter.

#### Example:

l Parameter 36-05 Terminal X49/16 Mode = [0] Voltage 0–10 V.

<span id="page-629"></span>

- Parameter 36-50 Terminal X49/11 Analogue Output = [100] Output frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

Application requirement: If the output frequency is lower than 20 Hz, the output of terminal X49/9 should be 0 V. To fulfil the example requirement, enter 10% in parameter 36-62 Terminal X49/11 Min. Scale.

### 36-63 Terminal X49/11 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of terminal X49/11. For example, the scaling is done for the following reasons:

- To provide an output value lower than the maximum possible value.

- To provide the full signal range using output values lower than a certain limit.

To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale.

#### Example:

- Parameter 36-05 Terminal X49/11 Mode = [0] Voltage 0–10 V

- Parameter 36-60 Terminal X49/11 Analogue Output = [100] Output Frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

**Example case 1:** 5 V maximum output is required when the output frequency is 200 Hz. Parameter 36-63 Terminal X49/11 Max. Scale x 100% = 200%.

**Example case 2:** 10 V maximum output is required when the output frequency is 150 Hz (75% of the maximum output frequency). Parameter 36-63 Terminal X49/11 Max. Scale = 75%.

### 36-64 Terminal X49/11 Bus Ctrl

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter contains the output level of terminal X49/11 if the terminal is controlled by bus.

### 36-65 Terminal X49/11 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

The drive sends the value of this parameter to the output terminal when the terminal is controlled by a fieldbus and a timeout is detected.
