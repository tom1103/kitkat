# 6.8 Parameter Group 6- Analog In/Out

## 6.8.1 6-0* Analog I/O Mode

The analog inputs can be allocated to be either voltage (FC 301: 0–10 V, FC 302: 0 to ±10 V) or current input (0/4–20 mA).

NOTE: Thermistors may be connected to either an analog or a digital input.

### 6-00 Live Zero Timeout Time

|**Default value:**|10 s|**Parameter type:**|Range, 0 - 99 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the live zero timeout in s. Live zero timeout time is active for analog inputs, that is terminal 53 or terminal 54, used as reference or feedback sources. If the reference signal value associated with the selected current input drops below 50% of the value set in:

- Parameter 6-10 Terminal 53 Low Voltage

- Parameter 6-12 Terminal 53 Low Current

- Parameter 6-20 Terminal 54 Low Voltage

- Parameter 6-22 Terminal 54 Low Current

for a time period longer than the time set in parameter 6-00 Live Zero Timeout Time, the function selected in parameter 6-01 Live Zero Timeout Function is activated.

### 6-01 Live Zero Timeout Function

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the timeout function. If the input signal on terminal 53 or 54 is below 50% of the value in

- Parameter 6-10 Terminal 53 Low Voltage

- Parameter 6-12 Terminal 53 Low Current

- Parameter 6-20 Terminal 54 Low Voltage

- Parameter 6-22 Terminal 54 Low Current

<span id="page-272"></span>

for a time period defined in parameter 6-00 Live Zero Timeout Time, then the function set in parameter 6-01 Live Zero Timeout Function is activated. If several timeouts occur simultaneously, the drive prioritizes the timeout functions as follows:

- Parameter 6-01 Live Zero Timeout Function

#### Parameter 8-04 Control Word Timeout Function

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Freeze output|Frozen at the present value.|
|[2]|Stop|Overruled to stop.|
|[3]|Jogging|Overruled to jog speed.|
|[4]|Max. speed|Overruled to maximum speed.|
|[5]|Stop and trip|Overruled to stop with subsequent trip.|
|[20]|Coast||
|[21]|Coast and trip||
|[30]|Warning only||

### 6-02 Emergency Mode Live Zero Timeout Function

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the timeout function when emergency mode is active. The function set in this parameter is activated if the input signal on analog inputs is below 50% of the low value for a period defined in parameter 6-00 Live Zero Timeout Time.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Freeze output|Frozen at the present value.|
|[2]|Stop|Overruled to stop.|
|[3]|Jogging|Overruled to jog speed.|
|[4]|Max. speed|Overruled to maximum speed.|

## 6.8.2 6-1* Analog Input 1

Parameters for configuring the scaling and limits for analog input 1 (terminal 53).

<span id="page-273"></span>

![](../_img/p0273-01.png){width=682px}

**Figure 73: Analog Input 1**

### 6-10 Terminal 53 Low Voltage

|**Default value:**|Size related|**Parameter type:**|Range, -10.00 - par. 6-11 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the low voltage value. This analog input scaling value should correspond to the minimum reference value set in parameter 6-14 Terminal 53 Low Ref./Feedb. Value.

### 6-11 Terminal 53 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, par. 6-10 V - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the high voltage value. This analog input scaling value should correspond to the high reference feedback value set in parameter 6-15 Terminal 53 High Ref./Feedb. Value.

### 6-12 Terminal 53 Low Current

|**Default value:**|0.14 mA|**Parameter type:**|Range, 0 - par. 6-13 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-5|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the low current value. This reference signal should correspond to the minimum reference value, set in parameter 3-02 Minimum Reference. Set the value to exceed 2 mA to activate the live zero timeout function in parameter 6-01 Live Zero Timeout Function.

### 6-13 Terminal 53 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, par. 6-12 mA - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-5|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the high current value corresponding to the high reference/feedback set in parameter 6-15 Terminal 53 High Ref./Feedb. Value.

<span id="page-274"></span>

### 6-14 Terminal 53 Low Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the analog input scaling value that corresponds to the low voltage/low current set in parameter 6-10 Terminal 53 Low Voltage and parameter 6-12 Terminal 53 Low Current.

### 6-15 Terminal 53 High Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the analog input scaling value that corresponds to the maximum reference feedback value set in parameter 6-11 Terminal 53 High Voltage and parameter 6-13 Terminal 53 High Current.

### 6-16 Terminal 53 Filter Time Constant

|**Default value:**|0.001 s|**Parameter type:**|Range, 0.001 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This constant is a first-order digital low-pass filter time for suppressing electrical noise in terminal 53. A high value improves dampening but also increases the delay through the filter.

## 6.8.3 6-2* Analog Input 2

This parameter group contains parameters for configuring the scaling and limits for analog input 2 (terminal 54).

### 6-20 Terminal 54 Low Voltage

|**Default value:**|Size related|**Parameter type:**|Range, -10 - par. 6-21 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the low voltage value. This analog input scaling value should correspond to the minimum reference value set in parameter 3-02 Minimum Reference.

### 6-21 Terminal 54 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, par. 6-20 V - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|

<span id="page-275"></span>

|**Data type:**<br>Int16|**Change during operation:**<br>True|
|---|---|

Enter the high voltage value. This analog input scaling value should correspond to the high reference feedback value set in parameter 6-25 Terminal 54 High Ref./Feedb. Value.

### 6-22 Terminal 54 Low Current

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 6-23 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-5|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the low current value. This reference signal should correspond to the minimum reference value, set in parameter 3-02 Minimum Reference. Enter the value that exceeds 2 mA to activate the live zero timeout function in parameter 6-01 Live Zero Timeout Function.

### 6-23 Terminal 54 High Current

|**Default value:**|20 mA|**Parameter type:**|Range, par. 6-22 mA - 20 mA|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-5|
|**Data type:**|Int16|**Change during operation:**|True|

Enter the high current value corresponding to the high reference feedback value set in parameter 6-25 Terminal 54 High Ref./Feedb. Value.

6-24 Terminal 54 Low Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the analog input scaling value that corresponds to the minimum reference feedback value set in parameter 3-02 Minimum Reference.

### 6-25 Terminal 54 High Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the analog input scaling value that corresponds to the maximum reference feedback value set in parameter 3-03 Maximum Reference.

### 6-26 Terminal 54 Filter Time Constant

|**Default value:**|0.001 s|**Parameter type:**|Range, 0.001 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

<span id="page-276"></span>

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal 54. Increasing the value improves dampening but also increases the time delay through the filter.

## 6.8.4 6-3* Analog Input 3 General Purpose I/O MCB 101

This parameter group contains parameters for configuring the scale and limits for analog input 3 (X30/11) in VLT® General Purpose I/O MCB 101.

### 6-30 Terminal X30/11 Low Voltage

|**Default value:**|0.07 V|**Parameter type:**|Range, 0 - setting in par. 6-31 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Sets the analog input scaling value to correspond to the low reference feedback value (set in parameter 6-34 Term. X30/11 Low Ref./ Feedb. Value).

### 6-31 Terminal X30/11 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, par. 6-30 V - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Sets the analog input scaling value to correspond to the high reference feedback value (set in parameter  6-35 Term. X30/11 High Ref./ Feedb. Value).

### 6-34 Term. X30/11 Low Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Sets the analog input scaling value to correspond to the low voltage value (set in parameter 6-30 Terminal X30/11 Low Voltage).

### 6-35 Term. X30/11 High Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Sets the analog input scaling value to correspond to the high-voltage value (set in parameter 6-31 Terminal X30/11 High Voltage).

<span id="page-277"></span>

### 6-36 Term. X30/11 Filter Time Constant

|**Default value:**|0.001 s|**Parameter type:**|Range, 0.001 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X30/11. Increasing the value improves dampening but also increases the time delay through the filter.

## 6.8.5 6-4* Analog Input X30/12

This parameter group contains parameters for configuring the scale and limits for analog input 4 (X30/12) in VLT® General Purpose I/O MCB 101.

### 6-40 Terminal X30/12 Low Voltage

|**Default value:**|0.07 V|**Parameter type:**|Range, 0 - setting in par. 6-41 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Sets the analog input scaling value to correspond to the low reference feedback value set in parameter 6-44 Term. X30/12 Low Ref./ Feedb. Value.

### 6-41 Terminal X30/12 High Voltage

|**Default value:**|10 V|**Parameter type:**|Range, par. 6-40 V - 10 V|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Sets the analog input scaling value to correspond to the high reference feedback value set in parameter 6-45 Term. X30/12 High Ref./ Feedb. Value.

### 6-44 Term. X30/12 Low Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Sets the analog output scaling value to correspond to the low voltage value set in parameter 6-40 Terminal X30/12 Low Voltage.

### 6-45 Term. X30/12 High Ref./Feedb. Value

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||- 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|

<span id="page-278"></span>

|**Data type:**<br>Int32|**Change during operation:**<br>True|
|---|---|

Sets the analog input scaling value to correspond to the high voltage value set in parameter 6-41 Terminal X30/12 High Voltage.

### 6-46 Term. X30/12 Filter Time Constant

|**Default value:**|0.001 s|**Parameter type:**|Range, 0.001 - 10 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X30/12. Increasing the value improves dampening but also increases the time delay through the filter.

## 6.8.6 6-5* Analog Output 1

This parameter group contains parameters for configuring the scaling and limits for analog output 1, that is terminal 42. Analog outputs are current outputs of 0/4–20 mA. Common terminal (terminal 39) is the same terminal and has the same electrical potential for analog common and digital common connection. The resolution on analog output is 12 bit.

### 6-50 Terminal 42 Output

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function of terminal 42 as an analog current output. Depending on the selection, the output is either a 0–20 mA or 4–20 mA output. The current value can be read out in the LCP in parameter 16-65 Analog Output 42 [mA].

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation|Indicates no signal on the analog output.|
|[52]|MCO|The analog value is set by the MCO 305 application program using<br>the command OUTDA.|
|[53]|MCO 4–20mA|The analog value is set by the MCO 305 application program using<br>the command OUTDA.|
|[58]|Actual position|NOTE:This option is available only with software version 48.0X or<br>newer.|
|||The actual position. 0–20 mA corresponds to parameter3-06<br>Minimum Positionto parameter3-07 Maximum Position.|
|[59]|Actual position 4–20 mA|NOTE:This option is available only with software version 48.0X.|
|||The actual position. 4–20 mA corresponds to parameter3-06<br>Minimum Positionto parameter3-07 Maximum Position.|
|[100]|Output frequency|0 Hz = 0 mA; 100 Hz = 20 mA.|

<span id="page-279"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[101]|Reference|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA<br>Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =<br>10 mA; +100% = 20 mA.|
|[102]|Feedback||
|[103]|Motor current|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160 %=38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scaleis:|
|[104]|Torque rel to limit|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque relate to rated|The torque is related to the motor torque setting.|
|[106]|Power|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque|Torque reference related to 160% torque.|
|[109]|Max out freq|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|PID clamped output||
|[117]|Shaft power||
|[118]|Shaft power 4–20mS||
|[119]|Torque % lim||
|[123]|Speed both dir||
|[124]|Speed both dir 4–20 mA||
|[130]|Output freq. 4–20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|
|[131]|Reference 4–20mA|Parameter3-00 Reference Range [Min-Max]0% = 4 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max-Max]-100% = 4 mA; 0% =<br>12 mA; +100% = 20 mA.|
|[132]|Feedback 4–20mA||
|[133]|Motor cur. 4–20mA|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 16 mA.<br>Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A.<br>Motor normal current is 22 A, the readout is 13.17 mA.|
|||If the normal motor current is equal to 20 mA, the output setting<br>of parameter6-52 Terminal 42 Output Max Scaleis:|

![](../_img/p0279-02.png){width=720px}

<span id="page-280"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[134]|Torq.% lim 4–20mA|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[135]|Torq.% nom 4–20mA|The torque setting is related to the motor torque setting.|
|[136]|Power 4–20mA|Taken from parameter1-20 Motor Power [kW].|
|[137]|Speed 4–20mA|Taken from parameter3-03 Maximum Reference. 20 mA = value in<br>parameter3-03 Maximum Reference.|
|[138]|Torque 4–20mA|Torque reference related to 160% torque.|
|[139]|Bus ctrl.|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[140]|Bus ctrl. 4-20mA|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[142]|Bus ctrl 4-20mA t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val|An output value based on main actual value from serial<br>communication.|
|[148]|Main act val 4-20mA|An output value based on main actual value from serial<br>communication.|
|[149]|Torque % lim 4-20mA|Analog output at 0 torque is 12 mA. Motoring torque increases the<br>output current to maximum torque limit 20 mA (set in parameter<br>4-16 Torque Limit Motor Mode). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter<br>4-17 Torque Limit Generator Mode) Example: Parameter4-16<br>Torque Limit Motor Mode= 200% and parameter4-17 Torque<br>Limit Generator Mode= 200%. 20 mA = 200% motoring and 4 mA<br>= 200% generating.|
|[150]|Max Out Fr 4-20mA|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[158]|Motor Volt.|An output value based on actual motor voltage.|
|[159]|Motor Volt. 4-20mA|An output value based on actual motor voltage.|
|[184]|Mirror AI53 mA||
|[185]|Mirror AI54 mA||
|[254]|DC link|With this parameter selected, the terminal output shows the<br>scaled DC-link voltage. See also the next 2 tables and the<br>following drawing.|
|[255]|DC link 4-20mA|The function is the same as[254] DC Link 0–20 mA.|

### 6-51 Terminal 42 Output Min Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

<span id="page-281"></span>

Scale for the minimum output (0 mA or 4 mA) of the analog signal at terminal 42. Set the value to be the percentage of the full range of the variable selected in parameter 6-50 Terminal 42 Output.

### 6-52 Terminal 42 Output Max Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of the selected analog signal at terminal 42. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale; or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value 0–100% of the full-scale output, program the percentage value in the parameter, that is 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows: 20 mA/desired maximum current x 100%

![](../_img/p0281-05.png){width=682px}

**Figure 74: Output Maximum Scale**

### 6-53 Term 42 Output Bus Ctrl

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

Holds the level of output 42 if controlled by bus.

### 6-54 Term 42 Output Timeout Preset

![](../_img/p0281-11.png){width=696px}

Holds the preset level of output 42. If a timeout function is selected in parameter 6-50 Terminal 42 Output, the output is preset to this level if a fieldbus timeout occurs.

<span id="page-282"></span>

### 6-55 Analog Output Filter

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The following readout parameters from selection in parameter 6-50 Terminal 42 Output have a filter selected when parameter 6-55 Analog Output Filter is on.

**Table 39: Readout Parameters**

|**Selection**|**0–20 mA**||**4–20 mA**|
|---|---|---|---|
|Motor current (Imax)|[103]||[133]|
|Torque limit (0–Tlim)|[104]||[134]|
|Rated torque (0–Tnom)|[105]||[135]|
|Power (0–Pnom)|[106]||[136]|
|Speed (0–Speedmax)|[107]||[137]|
|**Option**<br>**Name**||**Description**||
|[0]*<br>Off||Filter off.||
|[1]<br>On||Filter on.||

## 6.8.7 6-6* Analog Output 2 MCB 101

Analog outputs are current outputs: 0/4–20 mA. Common terminal (terminal X30/8) is the same terminal and electrical potential for analog common communication. The resolution on analog output is 12 bit.

### 6-60 Terminal X30/8 Output

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the function of terminal X30/8 as an analog current output. Depending on the selection, the output is either a 0–20 mA or 4– 20 mA output. The current value can be read out in the LCP in parameter 16-65 Analog Output 42 [mA].

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation|Indicates no signal on the analog output.|
|[52]|MCO|The analog value is set by the MCO 305 application program using<br>the command OUTDA.|
|[100]|Output frequency|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference|Parameter3-00 Reference Range [Min - Max]0% = 0 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =<br>10 mA; +100% = 20 mA.|
|[102]|Feedback||

<span id="page-283"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[103]|Motor current|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160 %=38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scaleis:|
|[104]|Torque rel to limit|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque relate to rated|The torque is related to the motor torque setting.|
|[106]|Power|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque|Torque reference related to 160% torque.|
|[109]|Max out freq|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|PID clamped output||
|[117]|Shaft power||
|[118]|Shaft power 4–20mS||
|[119]|Torque % lim||
|[123]|Speed both dir||
|[124]|Speed both dir 4–20 mA||
|[130]|Output freq. 4–20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|
|[131]|Reference 4–20mA|Parameter3-00 Reference Range [Min-Max]0% = 4 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max-Max]-100% = 4 mA; 0% =<br>12 mA; +100% = 20 mA.|
|[132]|Feedback 4–20mA||
|[133]|Motor cur. 4–20mA|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 16 mA.<br>Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A.<br>Motor normal current is 22 A, the readout is 13.17 mA.|
|||If the normal motor current is equal to 20 mA, the output setting<br>of parameter6-52 Terminal 42 Output Max Scaleis:|
|[134]|Torq.% lim 4–20mA|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[135]|Torq.% nom 4–20mA|The torque setting is related to the motor torque setting.|
|[136]|Power 4–20mA|Taken from parameter1-20 Motor Power [kW].|

<span id="page-284"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[137]|Speed 4–20mA|Taken from parameter3-03 Maximum Reference. 20 mA = value in<br>parameter3-03 Maximum Reference.|
|[138]|Torque 4–20mA|Torque reference related to 160% torque.|
|[139]|Bus ctrl.|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[140]|Bus ctrl. 4-20mA|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[142]|Bus ctrl 4-20mA t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val|An output value based on main actual value from serial<br>communication.|
|[148]|Main act val 4-20mA|An output value based on main actual value from serial<br>communication.|
|[149]|Torque % lim 4-20mA|Analog output at 0 torque is 12 mA. Motoring torque increases the<br>output current to maximum torque limit 20 mA (set in Parameter<br>4-16 Torque Limit Motor Mode). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter<br>4-17 Torque Limit Generator Mode) Example: Parameter4-16<br>Torque Limit Motor Mode= 200% and parameter4-17 Torque<br>Limit Generator Mode= 200%. 20 mA = 200% motoring and 4 mA<br>= 200% generating.|
|[150]|Max Out Fr 4-20mA|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[158]|Motor Volt.|An output value based on actual motor voltage.|
|[159]|Motor Volt. 4-20mA|An output value based on actual motor voltage.|
|[254]|DC link||
|[255]|DC link 4–20mA||

### 6-61 Terminal X30/8 Min. Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Scales the minimum output of the selected analog signal on terminal X30/8. Scale the minimum value as a percentage of the maximum signal value. For example, enter the value 25% if the output should be 0 mA at 25% of the maximum output value. The value cannot exceed the corresponding setting in parameter 6-62 Terminal X30/8 Max. Scale if the value is below 100%. This parameter is active when VLT® General Purpose I/O MCB 101 is mounted in the drive.

### 6-62 Terminal X30/8 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|

![](../_img/p0284-07.png){width=701px}

<span id="page-285"></span>

|**Data type:**<br>Int16|**Change during operation:**<br>True|
|---|---|

Scales the maximum output of the selected analog signal on terminal X30/8. Scale the value to the required maximum value of the current signal output. Scale the output to give a lower current than 20 mA at full scale or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the fullscale output, program the percentage value in the parameter, that is 50%=20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows: 20 mA/desired maximum current x 100%.

### 6-63 Terminal X30/8 Bus Control

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

Holds the level of output X30/8 if controlled by bus.

### 6-64 Terminal X30/8 Output Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Holds the preset level of output X30/8. If a timeout function is selected in parameter 6-60 Terminal X30/8 Output, the output is preset to this level if a fieldbus timeout occurs.

## 6.8.8 6-7* Analog Output 3 MCB 113

This parameter group contains parameters for configuring the scaling and limits for analog output 3, terminals X45/1 and X45/2. Analog outputs are current outputs: 0/4–20 mA. The resolution of analog output is 12 bit.

### 6-70 Terminal X45/1 Output

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|||

Select the function of terminal X45/1 as an analog current output.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No operation|Indicates no signal on the analog output.|
|[52]|MCO|The analog value is set by the MCO 305 application program using<br>the command OUTDA.|
|[100]|Output frequency|0 Hz = 0 mA; 100 Hz = 20 mA.|
|[101]|Reference|Parameter3-00 Reference Range [-Max - Max]0% = 0 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max - Max]-100% = 0 mA; 0% =<br>10 mA; +100% = 20 mA.|
|[102]|Feedback||

<span id="page-286"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[103]|Motor current|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>**Example:**Inverter normal current (11 kW) is 24 A. 160 %=38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output<br>setting of parameter6-52 Terminal 42 Output Max Scaleis:|
|[104]|Torque rel to limit|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[105]|Torque relate to rated|The torque is related to the motor torque setting.|
|[106]|Power|Taken from parameter1-20 Motor Power [kW].|
|[107]|Speed|Taken from parameter3-03 Maximum Reference. 20 mA equals<br>the value in parameter3-03 Maximum Reference.|
|[108]|Torque|Torque reference related to 160% torque.|
|[109]|Max out freq|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[113]|PID clamped output||
|[117]|Shaft power||
|[118]|Shaft power 4–20mA||
|[119]|Torque % lim||
|[123]|Speed both dir||
|[124]|Speed both dir 4–20mA||
|[130]|Output freq. 4–20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|
|[131]|Reference 4–20mA|Parameter3-00 Reference Range [Min-Max]0% = 4 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max-Max]-100% = 4 mA; 0% =<br>12 mA; +100% = 20 mA.|
|[132]|Feedback 4–20mA||
|[133]|Motor cur. 4–20mA|The value is taken from parameter16-37 Inv. Max. Current. The<br>inverter maximum current (160% current) is equal to 20 mA.<br>Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.|
|||If the normal motor current is equal to 20 mA, the output setting<br>of parameter6-52 Terminal 42 Output Max Scaleis:|
|[134]|Torq.% lim 4–20mA|The torque setting is related to the setting in parameter4-16<br>Torque Limit Motor Mode.|
|[135]|Torq.% nom 4–20mA|The torque setting is related to the motor torque setting.|
|[136]|Power 4–20mA|Taken from_parameter_1-20 Motor Power [kW].|

<span id="page-287"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[137]|Speed 4–20mA|Taken from parameter3-03 Maximum Reference. 20 mA = value in<br>parameter3-03 Maximum Reference.|
|[138]|Torque 4–20mA|Torque reference related to 160% torque.|
|[139]|Bus ctrl.|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[140]|Bus ctrl. 4–20mA|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.|
|[141]|Bus ctrl t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[142]|Bus ctrl 4-20mA t.o.|Parameter4-54 Warning Reference Lowdefines the behavior of<br>the analog output in case of fieldbus timeout.|
|[147]|Main act val||
|[148]|Main act val 4-20mA||
|[149]|Torque % lim 4-20mA|Analog output at 0 torque is 12 mA. Motoring torque increases the<br>output current to maximum torque limit 20 mA (set in parameter<br>4-16 Torque Limit Motor Mode). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter<br>4-17 Torque Limit Generator Mode) Example: Parameter4-16<br>Torque Limit Motor Mode= 200% and parameter4-17 Torque<br>Limit Generator Mode= 200%. 20 mA = 200% motoring and 4 mA<br>= 200% generating.|
|[150]|Max Out Fr 4-20mA|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[158]|Motor Volt.||
|[159]|Motor Volt. 4-20mA||
|[254]|DC link||
|[255]|DC link 4–20mA||

### 6-71 Terminal X45/1 Min. Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the minimum output of the selected analog signal at terminal X45/1 as a percentage of the maximum signal value. For example, if 0 mA (or 0 Hz) is required at 25% of the maximum output value, then program 25%. Scaling values up to 100% cannot exceed the corresponding setting in parameter 6-72 Terminal X45/1 Max. Scale.

### 6-72 Terminal X45/1 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

<span id="page-288"></span>

Scale the maximum output of the selected analog signal at terminal X45/1. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale, or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, for example 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows (example where required maximum output is 10 mA):

![](../_img/p0288-02.png){width=690px}

**Figure 75: Output Maximum Scale**

### 6-73 Terminal X45/1 Bus Control

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

Holds the level of analog output 3 (terminal X45/1) if controlled by bus.

### 6-74 Terminal X45/1 Output Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Holds the preset level of analog output 3 (terminal X45/1). If there is a fieldbus timeout and a timeout function is selected in parameter 6-70 Terminal X45/1 Output, the output is preset to this level.

## 6.8.9 6-8* Analog Output 4 MCB 113

This parameter group contains parameters for configuring the scaling and limits for analog output 4, terminals X45/3 and X45/4. Analog outputs are current outputs: 0/4–20 mA. The resolution on analog output is 11 bit.

### 6-80 Terminal X45/3 Output

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:Uint8**|Uint8|**Change during operation:**|True|

![](../_img/p0288-14.png){width=701px}

<span id="page-289"></span>

Select the function of terminal X45/3 as an analog current output.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No operation|Indicates no signal on the analog output.|
|[52]|MCO|The analog value is set by the MCO 305 application program using<br>the command OUTDA.|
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
|[118]|Shaft power 4–20mA||
|[119]|Torque % lim||
|[123]|Speed both dir||
|[124]|Speed both dir 4–20mA||
|[130]|Output freq. 4–20mA|0 Hz = 4 mA, 100 Hz = 20 mA.|
|[131]|Reference 4–20mA|Parameter3-00 Reference Range [Min-Max]0% = 4 mA; 100% =<br>20 mA|
|||Parameter3-00 Reference Range [-Max-Max]-100% = 4 mA; 0% =<br>12 mA; +100% = 20 mA.|
|[132]|Feedback 4–20mA||

<span id="page-290"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[133]|Motor cur. 4–20mA|The value is taken from parameter 16-37 Inv. Max. Current . The<br>inverter maximum current (160% current) is equal to 20 mA.<br>Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A.<br>Motor normal current is 22 A, the readout is 11.46 mA.<br>If the normal motor current is equal to 20 mA, the output setting<br>of parameter 6-52 Terminal 42 Output Max Scale is:||
|[134]|Torq.% lim 4–20mA|The torque setting is related to the setting in parameter 4-16<br>Torque Limit Motor Mode .||
|[135]|Torq.% nom 4–20mA|The torque setting is related to the motor torque setting.||
|[136]|Power 4–20mA|Taken from parameter 1-20 Motor Power [kW] .||
|[137]|Speed 4–20mA|Taken from parameter 3-03 Maximum Reference . 20 mA = value in<br>parameter 3-03 Maximum Reference .||
|[138]|Torque 4–20mA|Torque reference related to 160% torque.||
|[139]|Bus ctrl.|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.||
|[140]|Bus ctrl. 4–20mA|An output value set from fieldbus process data. The output works<br>independently of internal functions in the drive.||
|[141]|Bus ctrl t.o.|Parameter 4-54 Warning Reference Low defines the behavior of<br>the analog output in case of fieldbus timeout.||
|[142]|Bus ctrl 4-20mA t.o.|Parameter 4-54 Warning Reference Low defines the behavior of<br>the analog output in case of fieldbus timeout.||
|[147]|Main act val|||
|[148]|Main act val 4-20mA|||
|[149]|Torque % lim 4-20mA|Analog output at 0 torque is 12 mA. Motoring torque increases the<br>output current to maximum torque limit 20 mA (set in parameter<br>4-16 Torque Limit Motor Mode ). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter<br>4-17 Torque Limit Generator Mode ) Example: Parameter 4-16<br>Torque Limit Motor Mode = 200% and parameter 4-17 Torque<br>Limit Generator Mode = 200%. 20 mA = 200% motoring and 4 mA<br>= 200% generating.||
|[150]|Max Out Fr 4-20mA|0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.||
|[158]|Motor Volt.|||
|[159]|Motor Volt. 4-20mA|||
|[254]|DC link|||
|[255]|DC link 4–20mA|||

6-81 Terminal X45/3 Min. Scale

|**Default value:**|0%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|

![](../_img/p0290-03.png){width=701px}

<span id="page-291"></span>

|**Data type:**<br>Int16|**Change during operation:**<br>True|
|---|---|

Scales the minimum output of the selected analog signal on terminal X45/3. Scale the minimum value as a percentage of the maximum signal value, for example, 0 mA (or 0 Hz) is required at 25% of the maximum output value and 25% is programmed. The value cannot exceed the corresponding setting in parameter 6-82 Terminal X45/3 Max. Scale if the value is below 100%. This parameter is active when VLT® Extended Relay Card MCB 113 is mounted in the drive.

### 6-82 Terminal X45/3 Max. Scale

|**Default value:**|100%|**Parameter type:**|Range, 0 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Scale the maximum output of the selected analog signal at terminal X45/3. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale, or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, for example 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows (example where required maximum output is 10 mA):
=

### 6-83 Terminal X45/3 Bus Control

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|N2|**Change during operation:**|True|

Holds the level of analog output 4 (terminal X45/3) if controlled by bus.

### 6-84 Terminal X45/3 Output Timeout Preset

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Holds the preset level of output 4 (X45/3). If there is a fieldbus timeout and a timeout function is selected in parameter 6-80 Terminal X45/3 Output, the output is preset to this level.
