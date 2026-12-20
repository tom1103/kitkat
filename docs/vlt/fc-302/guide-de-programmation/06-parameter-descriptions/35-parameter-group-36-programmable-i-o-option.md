# 6.35 Parameter Group 36- Programmable I/O Option

## 6.35.1 36-0* I/O Mode

NOTE: The following parameters are only available in FC 302:

- Parameter 36-00 Terminal X49/1 Mode

- Parameter 36-01 Terminal X49/3 Mode

- Parameter 36-02 Terminal X49/5 Mode

### 36-00 Term. X49/1 Mode

|**Default value:**|[1] Voltage|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the output mode of analog terminal X49/1.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Current||
|[1]*|Voltage||
|[2]|PT1000 [°C]||
|[3]|PT1000 [°F]||
|[4]|Ni 1000 [°C]||
|[5]|Ni 1000 [°F]||

### 36-01 Term. X49/3 Mode

|**Default value:**|[1] Voltage|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the output mode of analog terminal X49/3.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Current||
|[1]*|Voltage||
|[2]|PT1000 [°C]||
|[3]|PT1000 [°F]||
|[4]|Ni 1000 [°C]||
|[5]|Ni 1000 [°F]||

### 36-02 Term. X49/5 Mode

|**Default value:**<br>[1] Voltage|**Parameter type:**<br>Option|
|---|---|

<span id="page-684"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**<br>elect the output m|Uint8<br>ode of analog terminal X49/5.|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Current|||
|[1]*|Voltage|||
|[2]|PT1000 [°C]|||
|[3]|PT1000 [°F]|||
|[4]|Ni 1000 [°C]|||
|[5]<br>6-03 Term. X49/|Ni 1000 [°F]<br>7 Mode|||
|**Default value:**|[0] Voltage 0–10 V|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the output mode of analog terminal X49/5.

### 36-03 Term. X49/7 Mode

Select the output mode of analog terminal X49/7.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Voltage 0–10V||
|[1]|Voltage 2–10V||
|[2]|Current 0–20mA||
|[3]|Current 4–20mA||
|[4]|Digital||

|||NOTE:This option is only av|ailable in FC 302.|
|---|---|---|---|
|6-04 Term. X49/9<br>**Default value:**|Mode<br>[0] Voltage 0–10V|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 36-04 Term. X49/9 Mode

Select the output mode of analog terminal X49/9.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Voltage 0–10V||
|[1]|Voltage 2–10V||
|[2]|Current 0–20mA||
|[3]|Current 4–20mA||
|[4]|Digital|NOTE:This option is only available in FC 302.|

![](../_img/p0684-10.png){width=701px}

<span id="page-685"></span>

### 36-05 Term. X49/11 Mode

|**Default value:**|[0] Voltage 0–10V|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the output mode of analog terminal X49/11.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Voltage 0–10V||
|[1]|Voltage 2–10V||
|[2]|Current 0–20mA||
|[3]|Current 4–20mA||
|[4]|Digital||

NOTE: This option is only available in FC 302.

## 6.35.2 36-1* Analog Input X49/1

NOTE: This parameter group is only available in FC 302.

### 36-10 Terminal X49/1 Low Voltage

|**Default value:**|0.07 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the voltage corresponding to the low reference value set in parameter 36-14 Term. X49/1 Low Ref./Feedb. Value.

### 36-11 Terminal X49/1 Low Current

|**Default value:**|4 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the low reference value set in parameter 36-14 Term. X49/1 Low Ref./Feedb. Value.

### 36-12 Terminal X49/1 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the high reference value set in parameter 36-15 Term. X49/1 High Ref./Feedb. Value.

### 36-13 Terminal X49/1 High Current

|**Default value:**<br>20 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|

<span id="page-686"></span>

|**Setup:**|All setups|**Conversion index:**|-3|
|---|---|---|---|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the high reference value set in parameter 36-15 Term- X49/1 High Ref./Feedb. Value.

### 36-14 Terminal X49/1 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-10 Terminal X49/1 Low Voltage or parameter 36-11 Terminal X49/1 Low Current.

36-15 Terminal X49/1 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-12 Terminal X49/1 High Voltage or parameter X49/1 High Current.

36-16 Term. X49/1 Filter Time Constant

|**Default value:**|0.001 s|**Parameter type:**|Range, 0.001 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X49/1. A high time constant value improves dampening but it also increases the time delay through the filter.

## 6.35.3 36-2* Analog Input X49/3

NOTE: This parameter group is only available in FC 302.

36-20 Terminal X49/3 Low Voltage

|**Default value:**|0.007 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the low reference value set in parameter 36-24 Term. X49/3 Low Ref./Feedb. Value.

<span id="page-687"></span>

### 36-21 Terminal X49/3 Low Current

|**Default value:**|4 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the low reference value set in parameter 36-24 Term. X49/3 Low Ref./Feedb. Value.

### 36-22 Terminal X49/3 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the high reference value set in parameter 36-25 Term. X49/3 High Ref./Feedb. Value.

### 36-23 Terminal X49/3 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the high reference value set in parameter 36-25 Term. X49/3 High Ref./Feedb. Value.

### 36-24 Terminal X49/3 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-20 Terminal X49/1 Low Voltage or parameter 36-21 Terminal X49/1 Low Current.

36-25 Terminal X49/3 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-22 Terminal X49/3 High Voltage or parameter 36-23 Terminal X49/3 High Current.

### 36-26 Term. X49/3 Filter Time Constant

|**Default value:**|0.001 s|**Parameter type:**|Range, 0.001 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0687-18.png){width=720px}

<span id="page-688"></span>

**Data type:** Uint16 **Change during operation:** True

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X49/3. A high time constant value improves dampening but also increases the time delay through the filter.

## 6.35.4 36-3* Analog Input X49/5

NOTE: This parameter group is only available in FC 302.

### 36-30 Terminal X49/5 Low Voltage

|**Default value:**|0.07 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the low reference value set in parameter 36-34 Term. X49/5 Low Ref./Feedb. Value.

### 36-31 Terminal X49/3 Low Current

|**Default value:**|4 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the low reference value set in parameter 36-34 Term. X49/5 Low Ref./Feedb. Value.

### 36-32 Terminal X49/5 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, 0 - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the voltage corresponding to the high reference value set in parameter 36-35 Term. X49/5 High Ref./Feedb. Value.

### 36-33 Terminal X49/5 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, 0 - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the current (mA) corresponding to the high reference value set in parameter 36-35 Term. X49/5 High Ref./Feedb. Value.

### 36-34 Terminal X49/5 Low Ref./Feedb. Value

|**Default value:**|0 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

![](../_img/p0688-19.png){width=701px}

<span id="page-689"></span>

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-30 Terminal X49/5 Low Voltage or parameter 36-31 Terminal X49/4 Low Current.

### 36-35 Terminal X49/5 High Ref./Feedb. Value

|**Default value:**|100 ReferenceFeedbackUnit|**Parameter type:**|Range, -999999.999 -|
|---|---|---|---|
||||999999.999|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the reference or feedback value (in RPM, Hz, bar, and so on) corresponding to the voltage or current set in parameter 36-32 Terminal X49/5 High Voltage or parameter 36-33 Terminal X49/5 High Current.

### 36-36 Term. X49/5 Filter Time Constant

|**Default value:**|0.001 s|**Parameter type:**|Range, 0.001 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X49/5. A high time constant value improves dampening but also increases the time delay through the filter.

## 6.35.5 36-4* Output X49/7

NOTE: The following parameter is only available in FC 302: l Parameter 36-41 Terminal X49/7 Digital Output

Use the parameters in this group to configure the mode of inputs and outputs of VLT® Programmable I/O MCB 115.

### 36-40 Terminal X49/7 Analogue Output

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the functionality of terminal X49/7.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|Indicates no signal on the analog output.|
|[52]|MCO||
|[100]|Output frequency|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =|
|||10 mA; +100% = 20 mA.|
|[102]|Feedback||

<span id="page-690"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[103]|Motor current|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160<br>%=38.4 A. Motor normal current is 22 A, the readout is<br>11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scale<br>is:|
|[104]|Torque rel to limit|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque relate to rated|The torque is related to the motor torque setting.|
|[106]|Power|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque|Torque reference related to 160% torque.|
|[109]|Max out freq|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|PID clamped output||
|[117]|Shaft power||
|[119]|Torque % lim||
|[123]|Speed both dir||
|[139]|Bus ctrl|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val||
|[158]|Motor Volt.||
|[254]|DC link||
|6-41 Terminal X4<br>**Default value:**|9/7 Digital Output<br>[0] No operation|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|No operation||
|[1]|Control ready||
|[2]|Drive ready||
|[3]|Drive rdy/rem ctrl||
|[4]|Enable/no warning||
|[5]|Running||

36-41 Terminal X49/7 Digital Output

<span id="page-691"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[6]|Running/no warning||
|[7]|Run in range/no warn||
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
|[22]|Ready,no thermal W||
|[23]|Remote,ready, no TW||
|[24]|Ready, Voltage OK||
|[25]|Reverse||
|[26]|Bus OK||
|[27]|Torque limit & stop||
|[28]|Brake, no brake war||
|[29]|Brake ready, no fault||
|[30]|Brake fault (IGBT)||
|[31]|Relay 123||
|[32]|Mech brake ctrl||
|[33]|Safe stop active||
|[35]|External interlock||
|[38]|Motor feedback error||
|[39]|Tracking error||
|[40]|Out of ref range||
|[41]|Below reference, low||
|[42]|Above ref, high||
|[43]|Extended PID Limit||
|[45]|Bus ctrl.||
|[46]|Bus ctrl, 1 if timeout||

<span id="page-692"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[47]|Bus ctrl, 0 if timeout||
|[50]|On reference||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[51]|MCO controlled||
|[59]|Remote, enable, no TW||
|[60]|Comparator 0||
|[61]|Comparator 1||
|[62]|Comparator 2||
|[63]|Comparator 3||
|[64]|Comparator 4||
|[65]|Comparator 5||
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
|[96]|Reverse after ramp||

<span id="page-693"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[98]|Virtual master dir||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[120]|Local ref active||
|[121]|Remote ref active||
|[122]|No alarm||
|[123]|Start command activ||
|[124]|Running reverse||
|[125]|Drive in hand mode||
|[126]|Drive in auto mode||
|[150]|CBM warning||
|||NOTE:This option is only available in FC 302.|
|[151]|ATEX ETR cur. alarm||
|[152]|ATEX ETR freq. alarm||
|[153]|ATEX ETR cur. warning||
|[154]|ATEX ETR freq. warning||
|[173]|10Wh counter pulse||
|[180]|Clock fault||
|[181]|Prev. Maintenance||
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control||
|[190]|Safe Function active||
|[191]|Safe Opt. Reset req.||
|[192]|RS Flipflop 0||
|[193]|RS Flipflop 1||
|[194]|RS Flipflop 2||
|[195]|RS Flipflop 3||
|[196]|RS Flipflop 4||
|[197]|RS Flipflop 5||
|[198]|RS Flipflop 6||
|[199]|RS Flipflop 7||
|[221]|IGBT-cooling||
|[222]|Homing OK||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|

<span id="page-694"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[223]|On target||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|
|[224]|Position limit||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|
|[225]|Position error|NOTE:This option is only available with software version 48.4X or<br>newer.|
|[226]|Touch on target|NOTE:This option is only available with software version 48.4X or<br>newer.|
|[227]|Touch activated|NOTE:This option is only available with software version 48.4X or<br>newer.|
|[231]|In power lim. mot.||
|[232]|In power lim. gen.||
|[233]|In power limit||
|[234]|PE power off||
|[246]|Emergency mode was act.||
|[247]|Emergency mode||
|[249]|Emcy m. OPR unexpected||
|[250]|Emcy mode limits||
|[254]|Testing emcy mode||

### 36-42 Terminal X49/7 Min Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Match the minimum output of terminal X49/7 with a required value. The required value is defined as a percentage of the value selected in parameter 36-40 Terminal X49/7 Analogue Output. To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale. The following example describes how the drive uses this parameter.

#### Example:

- Parameter 36-03 Terminal X49/7 Mode = [0] Voltage 0–10 V.

- Parameter 36-40 Terminal X49/7 Analogue Output = [100] Output frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

Application requirement: If the output frequency is lower than 20 Hz, the output of terminal X49/7 should be 0 V. To fulfil the example requirement, enter 10% in parameter 36-42 Terminal X49/7 Min. Scale.

<span id="page-695"></span>

### 36-43 Terminal X49/7 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of terminal X49/7. For example, the scaling is done for the following reasons:

- To provide an output value lower than the maximum possible value.

- To provide the full signal range using output values lower than a certain limit.

To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale.

#### Example:

- Parameter 36-03 Terminal X49/7 Mode = [0] Voltage 0–10 V

- Parameter 36-40 Terminal X49/7 Analogue Output = [100] Output Frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

**Example case 1:** 5 V maximum output is required when the output frequency is 200 Hz. Parameter 36-43 Terminal X49/7 Max. Scale x 100% = 200%.

**Example case 2:** 10 V maximum output is required when the output frequency is 150 Hz (75% of the maximum output frequency). Parameter 36-43 Terminal X49/7 Max. Scale = 75%.

### 36-44 Terminal X49/7 Bus Ctrl

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter contains the output level of terminal X49/7 if the terminal is controlled by bus.

### 36-45 Terminal X49/7 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

The drive sends the value of this parameter to the output terminal when the terminal is controlled by a fieldbus and a timeout is detected.

## 6.35.6 36-5* Output X49/9

Use the parameters in this group to configure the mode of inputs and outputs of VLT® Programmable I/O MCB 115.

NOTE: The following parameter is only available in FC 302:

- Parameter 36-51 Terminal X49/9 Digital Output

### 36-50 Terminal X49/9 Analogue Output

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|

![](../_img/p0695-25.png){width=720px}

<span id="page-696"></span>

|**Data type:**|Uint8|**Change during operation:**<br>True|
|---|---|---|
|Select the functio<br>|nality of terminal X49/9.<br>||
|**Option**|**Name**|**Description**|
|[0]*|No operation|Indicates no signal on the analog output.|
|[52]|MCO||
|[100]|Output frequency|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA<br>Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =<br>10 mA; +100% = 20 mA.|
|[102]|Feedback||
|[103]|Motor current|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160 %=38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.|
|||When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scaleis:|
|[104]|Torque rel to limit|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque relate to rated|The torque is related to the motor torque setting.|
|[106]|Power|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque|Torque reference related to 160% torque.|
|[109]|Max out freq|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|PID clamped output||
|[117]|Shaft power||
|[119]|Torque % lim||
|[123]|Speed both dir||
|[139]|Bus ctrl|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val||
|[158]|Motor Volt.||
|[254]|DC link||

<span id="page-697"></span>

### 36-51 Terminal X49/9 Digital Output

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No operation|||
|[1]|Control ready|||
|[2]|Drive ready|||
|[3]|Drive rdy/rem ctrl|||
|[4]|Enable/no warning|||
|[5]|Running|||
|[6]|Running/no warning|||
|[7]|Run in range/no warn|||
|[8]|Run on ref/no warn|||
|[9]|Alarm|||
|[10]|Alarm or warning|||
|[11]|At torque limit|||
|[12]|Out of current range|||
|[13]|Below current, low|||
|[14]|Above current, high|||
|[15]|Out of speed range|||
|[16]|Below speed, low|||
|[17]|Above speed, high|||
|[18]|Out of feedb. range|||
|[19]|Below feedback, low|||
|[20]|Above feedback, high|||
|[21]|Thermal warning|||
|[22]|Ready,no thermal W|||
|[23]|Remote,ready, no TW|||
|[24]|Ready, Voltage OK|||
|[25]|Reverse|||
|[26]|Bus OK|||
|[27]|Torque limit & stop|||
|[28]|Brake, no brake war|||
|[29]|Brake ready, no fault|||
|[30]|Brake fault (IGBT)|||
|[31]|Relay 123|||

![](../_img/p0697-03.png){width=720px}

<span id="page-698"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[32]|Mech brake ctrl||
|[33]|Safe stop active||
|[35]|External interlock||
|[38]|Motor feedback error||
|[39]|Tracking error||
|[40]|Out of ref range||
|[41]|Below reference, low||
|[42]|Above ref, high||
|[43]|Extended PID Limit||
|[45]|Bus ctrl.||
|[46]|Bus ctrl, 1 if timeout||
|[47]|Bus ctrl, 0 if timeout||
|[50]|On reference||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.4X or newer.|
|[51]|MCO controlled||
|[59]|Remote, enable, no TW||
|[60]|Comparator 0||
|[61]|Comparator 1||
|[62]|Comparator 2||
|[63]|Comparator 3||
|[64]|Comparator 4||
|[65]|Comparator 5||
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

![](../_img/p0698-02.png){width=701px}

<span id="page-699"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[80]|SL digital output A||
|[81]|SL digital output B||
|[82]|SL digital output C||
|[83]|SL digital output D||
|[84]|SL digital output E||
|[85]|SL digital output F||
|[90]|kWh counter pulse||
|[96]|Reverse after ramp||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[98]|Virtual master dir||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.4X or newer.|
|[120]|Local ref active||
|[121]|Remote ref active||
|[122]|No alarm||
|[123]|Start command activ||
|[124]|Running reverse||
|[125]|Drive in hand mode||
|[126]|Drive in auto mode||
|[150]|CBM warning||
|||NOTE:This option is only available in FC 302.|
|[151]|ATEX ETR cur. alarm||
|[152]|ATEX ETR freq. alarm||
|[153]|ATEX ETR cur. warning||
|[154]|ATEX ETR freq. warning||
|[173]|10Wh counter pulse||
|[180]|Clock fault||
|[181]|Prev. Maintenance||
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control||
|[190]|Safe Function active||
|[191]|Safe Opt. Reset req.||
|[192]|RS Flipflop 0||
|[193]|RS Flipflop 1||
|[194]|RS Flipflop 2||
|[195]|RS Flipflop 3||

![](../_img/p0699-02.png){width=720px}

<span id="page-700"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[196]|RS Flipflop 4||
|[197]|RS Flipflop 5||
|[198]|RS Flipflop 6||
|[199]|RS Flipflop 7||
|[221]|IGBT-cooling||
|[222]|Homing OK||
|||NOTE:Only available with software version 48.4X or newer.|
|[223]|On target||
|||NOTE:Only available with software version 48.4X or newer.|
|[224]|Position limit||
|||NOTE:Only available with software version 48.4X or newer.|
|[225]|Position error|NOTE:Only available with software version 48.4X or newer.|
|[226]|Touch on target|NOTE:Only available with software version 48.4X or newer.|
|[227]|Touch activated||
|||NOTE:Only available with software version 48.4X or newer.|
|[231]|In power lim. mot.||
|[232]|In power lim. gen.||
|[233]|In power limit||
|[234]|PE power off||
|[246]|Emcy mode was act.||
|[247]|Emergency mode||
|[249]|Emcy m OPR unexpected||
|[250]|Emcy mode limits||
|[254]|Testing emcy mode||

### 36-52 Terminal X49/9 Min. Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Match the minimum output of terminal X49/9 with a required value. The required value is defined as a percentage of the value selected in parameter 36-50 Terminal X49/9 Analogue Output. To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale. The following example describes how the drive uses this parameter.

#### Example:

- Parameter 36-04 Terminal X49/9 Mode = [0] Voltage 0–10 V.

- Parameter 36-50 Terminal X49/9 Analogue Output = [100] Output frequency.

<span id="page-701"></span>

- Parameter 4-19 Max Output Frequency= 200 Hz.

Application requirement: If the output frequency is lower than 20 Hz, the output of terminal X49/9 should be 0 V. To fulfill the example requirement, enter 10% in parameter 36-52 Terminal X49/9 Min. Scale.

#### 36-53 Terminal X49/9 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of terminal X49/9. For example, the scaling is done for the following reasons:

- To provide an output value lower than the maximum possible value.

- To provide the full signal range using output values lower than a certain limit.

To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale.

##### Example:

- Parameter 36-04 Terminal X49/9 Mode = [0] Voltage 0–10 V

- Parameter 36-50 Terminal X49/9 Analogue Output = [100] Output Frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

**Example case 1:** 5 V maximum output is required when the output frequency is 200 Hz. Parameter 36-53 Terminal X49/9 Max. Scale x 100% = 200%.

**Example case 2:** 10 V maximum output is required when the output frequency is 150 Hz (75% of the maximum output frequency). Parameter 36-53 Terminal X49/9 Max. Scale = 75%.

#### 36-54 Terminal X49/9 Bus Ctrl

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter contains the output level of terminal X49/9 if the terminal is controlled by bus.

#### 36-55 Terminal X49/9 Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

The drive sends the value of this parameter to the output terminal when the terminal is controlled by a fieldbus and a timeout is detected.

## 6.35.7 36-6* Output X49/11

Use the parameters in this group to configure the mode of inputs and outputs of VLT® Programmable I/O MCB 115.

NOTE: The following parameter is only available in FC 302:

l Parameter 36-61 Terminal X49/11 Digital Output

<span id="page-702"></span>

#### 36-60 Terminal X49/11 Analogue Output

|**Default value:**|[0] No operation|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the functionality of terminal X49/11.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|Indicates no signal on the analog output.|
|[52]|MCO||
|[100]|Output frequency|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA<br>Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =<br>10 mA; +100% = 20 mA.|
|[102]|Feedback||
|[103]|Motor current|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160<br>%=38.4 A. Motor normal current is 22 A, the readout is<br>11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scale<br>is:|
|[104]|Torque rel to limit|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque relate to rated|The torque is related to the motor torque setting.|
|[106]|Power|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque|Torque reference related to 160% torque.|
|[109]|Max out freq|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|PID clamped output||
|[117]|Shaft power||
|[119]|Torque % lim||
|[123]|Speed both dir||
|[139]|Bus ctrl|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val||

<span id="page-703"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[158]|Motor volt.|||
|[254]|DC link|||
|36-61 Terminal X<br>|49/11 Digital Output<br>|||
|**Default value:**|[0] No operation|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|No operation|||
|[1]|Control ready|||
|[2]|Drive ready|||
|[3]|Drive rdy/rem ctrl|||
|[4]|Enable/no warning|||
|[5]|Running|||
|[6]|Running/no warning|||
|[7]|Run in range/no warn|||
|[8]|Run on ref/no warn|||
|[9]|Alarm|||
|[10]|Alarm or warning|||
|[11]|At torque limit|||
|[12]|Out of current range|||
|[13]|Below current, low|||
|[14]|Above current, high|||
|[15]|Out of speed range|||
|[16]|Below speed, low|||
|[17]|Above speed, high|||
|[18]|Out of feedb. range|||
|[19]|Below feedback, low|||
|[20]|Above feedback, high|||
|[21]|Thermal warning|||
|[22]|Ready,no thermal W|||
|[23]|Remote,ready, no TW|||
|[24]|Ready, Voltage OK|||
|[25]|Reverse|||
|[26]|Bus OK|||
|[27]|Torque limit & stop|||

![](../_img/p0703-02.png){width=720px}

<span id="page-704"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[28]|Brake, no brake war||
|[29]|Brake ready, no fault||
|[30]|Brake fault (IGBT)||
|[31]|Relay 123||
|[32]|Mech brake ctrl||
|[33]|Safe stop active||
|[35]|External interlock||
|[38]|Motor feedback error||
|[39]|Tracking error||
|[40]|Out of ref range||
|[41]|Below reference, low||
|[42]|Above ref, high||
|[43]|Extended PID Limit||
|[45]|Bus ctrl.||
|[46]|Bus ctrl, 1 if timeout||
|[47]|Bus ctrl, 0 if timeout||
|[50]|On reference||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[51]|MCO controlled||
|[59]|Remote, enable, no TW||
|[60]|Comparator 0||
|[61]|Comparator 1||
|[62]|Comparator 2||
|[63]|Comparator 3||
|[64]|Comparator 4||
|[65]|Comparator 5||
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

![](../_img/p0704-02.png){width=701px}

<span id="page-705"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[96]|Reverse after ramp|NOTE:This option is only available in FC 302 with IMC software|
|||version 48.4X or newer.|
|[98]|Virtual master dir||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[120]|Local ref active||
|[121]|Remote ref active||
|[122]|No alarm||
|[123]|Start command activ||
|[124]|Running reverse||
|[125]|Drive in hand mode||
|[126]|Drive in auto mode||
|[150]|CBM warning||
|||NOTE:This option is only available in FC 302.|
|[151]|ATEX ETR cur. alarm||
|[152]|ATEX ETR freq. alarm||
|[153]|ATEX ETR cur. warning||
|[154]|ATEX ETR freq. warning||
|[173]|10Wh counter pulse||
|[180]|Clock fault||
|[181]|Prev. Maintenance||
|[188]|AHF Capacitor Connect||
|[189]|External Fan Control||
|[190]|Safe Function active||
|[191]|Safe Opt. Reset req.||

![](../_img/p0705-02.png){width=720px}

<span id="page-706"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[192]|RS Flipflop 0||
|[193]|RS Flipflop 1||
|[194]|RS Flipflop 2||
|[195]|RS Flipflop 3||
|[196]|RS Flipflop 4||
|[197]|RS Flipflop 5||
|[198]|RS Flipflop 6||
|[199]|RS Flipflop 7||
|[221]|IGBT-cooling||
|[222]|Homing OK||
|||NOTE:This option is only available with software version 48.4X or|
|||newer.|
|[223]|On target||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|
|[224]|Position limit||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|
|[225]|Position error||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|
|[226]|Touch on target||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|
|[227]|Touch activated||
|||NOTE:This option is only available with software version 48.4X or<br>newer.|
|[231]|In power lim. mot.||
|[232]|In power lim. gen.||
|[233]|In power limit||
|[234]|PE power off||
|[246]|Emcy mode was act.||
|[247]|Emergency mode||
|[249]|Emcy m. OPR unexpected||
|[250]|Emcy mode limits||
|[254]|Testing emcy mode||

<span id="page-707"></span>

#### 36-62 Terminal X49/11 Min. Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Match the minimum output of terminal X49/11 with a required value. The required value is defined as a percentage of the value selected in parameter 36-60 Terminal X49/11 Analogue Output. To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale. The following example describes how the drive uses this parameter.

##### Example:

- Parameter 36-05 Terminal X49/16 Mode = [0] Voltage 0–10 V.

- Parameter 36-50 Terminal X49/11 Analogue Output = [100] Output frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

Application requirement: If the output frequency is lower than 20 Hz, the output of terminal X49/9 should be 0 V. To fulfil the example requirement, enter 10% in parameter 36-62 Terminal X49/11 Min. Scale.

#### 36-63 Terminal X49/11 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of terminal X49/11. For example, the scaling is done for the following reasons:

- To provide an output value lower than the maximum possible value.

- To provide the full signal range using output values lower than a certain limit.

To know more about how this parameter works, see parameter 6-52 Terminal 42 Output Max Scale.

##### Example:

- Parameter 36-05 Terminal X49/11 Mode = [0] Voltage 0–10 V

- Parameter 36-60 Terminal X49/11 Analogue Output = [100] Output Frequency.

- Parameter 4-19 Max Output Frequency = 200 Hz.

**Example case 1:** 5 V maximum output is required when the output frequency is 200 Hz. Parameter 36-63 Terminal X49/11 Max. Scale x 100% = 200%.

**Example case 2:** 10 V maximum output is required when the output frequency is 150 Hz (75% of the maximum output frequency). Parameter 36-63 Terminal X49/11 Max. Scale = 75%.

#### 36-64 Terminal X49/11 Bus Ctrl

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter contains the output level of terminal X49/11 if the terminal is controlled by bus.

#### 36-65 Terminal X49/11 Timeout Preset

|**Default value:**<br>0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|

<span id="page-708"></span>

|**Setup:**|1 setup|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|True|

The drive sends the value of this parameter to the output terminal when the terminal is controlled by a fieldbus and a timeout is detected.
