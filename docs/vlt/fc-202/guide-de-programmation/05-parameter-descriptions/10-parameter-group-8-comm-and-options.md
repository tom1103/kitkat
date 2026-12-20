# 5.10 Parameter Group 8- Comm. and Options

## 5.10.1 8-0* General Settings

### 8-01 Control Site

|**Default value:**|[0] Digital and ctrl. word|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The setting in this parameter overrides the settings in parameter 8-50 Coasting Select to parameter 8-56 Preset Reference Select.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Digital and ctrl.word|Use both digital input and control word.|
|[1]|Digital only|Use digital inputs only.|
|[2]|Controlword only|Use control word only.|

### 8-02 Control Word Source

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** This parameter cannot be adjusted while the motor is running.

Select the source of the control word: 1 of 2 serial interfaces or 4 installed options. During initial power-up, the drive automatically sets this parameter to [3] Option A if it detects a valid fieldbus option installed in slot A. When the option is removed, the drive detects a configuration change, sets parameter 8-02 Control Word Source to default setting [1] FC port, and trips. If an option is installed after initial power-up, the setting of parameter 8-02 Control Word Source does not change, but the drive trips and shows: _Alarm 67, Option Changed_ . When retrofitting a bus option into a drive that did not have a bus option installed earlier, change the control to bus-based. This change is required for safety reasons to avoid an unintended change.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None|Control via serial communication is disabled.|
|[1]|FC port||
|[2]|USB port|Control via USB on the control card.|
|[3]|Option A|Control via option A.|
|[4]|Option B|Control via option B.|
|[5]|Option C0|Control via option C.|
|[6]|Option C1|Control via option D.|
|[30]|External can|Internal|

![](../_img/p0212-12.png){width=362px}

### 8-03 Control Word Timeout Time

|**Default value:**|Size related|**Parameter type:**|Range,|1 - 18000 s|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-1||

![](../_img/p0212-15.png){width=701px}

<span id="page-213"></span>

#### Data type: Uint32 Change during operation: True

Enter the maximum time expected to pass between the reception of 2 consecutive telegrams. If this time is exceeded, it indicates that the serial communication has stopped. The function selected in parameter 8-04 Control Word Timeout Function is then carried out. A valid control word triggers the timeout counter.

### 8-04 Control Word Timeout Function

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the timeout function. The timeout function activates when the control word and reference fails to be updated within the time period specified in parameter 8-03 Control Word Timeout Time.

To change the setup after a timeout, configure as follows:

**1.** Set parameter 0-10 Active Set-up to [9] Multi setup.

**2.** Select the relevant link in parameter 0-12 This Set-up Linked to.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Resumes control via fieldbus (fieldbus or standard), using the<br>most recent control word.|
|[1]|Freeze output|Freezes output frequency until communication resumes.|
|[2]|Stop|Stops with auto restart when communication resumes.|
|[3]|Jogging|Runs the motor at jog frequency until communication resumes.|
|[4]|Max. speed|Runs the motor at maximum frequency until communication<br>resumes.|
|[5]|Stop and trip|Stops the motor, then resets the drive to restart:<br>l<br>Via the fieldbus.<br>l<br>Via [_Reset_].<br>l<br>Via a digital input.|
|[7]|Select setup 1|Changes the setup after a control word timeout. If communication<br>resumes after a timeout, parameter8-05 End-of-Timeout Function<br>either resumes the setup used before the timeout, or retains the<br>setup endorsed by the timeout function.|
|[8]|Select setup 2|See[7] Select set-up 1.|
|[9]|Select setup 3|See[7] Select set-up 1.|
|[10]|Select setup 4|See[7] Select set-up 1.|
|[20]|N2 Override release||
|[27]|Forced stop and trip||
|[30]|Warning only||
|**-05 End-of-Time**<br>**Default value:**|**out Function**<br>[1] Resume set-up|**Parameter type:**<br>Option|
|**Setup:**|1 setup|**Conversion index:**<br>–|

### 8-05 End-of-Timeout Function

<span id="page-214"></span>

Select the action after receiving a valid control word following a timeout. This parameter is active only when parameter 8-04 Control Word Timeout Function is set to:

- [7] Setup 1

- [8] Setup 2

- [9] Setup 3

- [10] Setup 4

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Hold set-up|Retains the setup selected in parameter8-04 Control Word<br>Timeout Functionand shows a warning until parameter8-06 Reset<br>Control Word Timeouttoggles. Then the drive resumes its original<br>setup.|
|[1]*<br>**-06 Reset Contr**|Resume setup<br>**ol Word Timeout**|Resumes the setup that was active before the timeout.|
|**Default value:**|[0] Do not reset|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

### 8-06 Reset Control Word Timeout

This parameter is active only when [0] Hold set-up has been selected in parameter 8-05 End-of-Timeout Function.

**Option Name Description** [0]* Do not reset Retains the setup specified in parameter 8-04 Control Word Timeout Function, following a control word timeout. [1] Do reset Restores the drive to the original setup following a control word timeout. The drive resets and then immediately reverts to the [0] Do not reset setting.

### 8-07 Diagnosis Trigger

|**Default value:**|[0] Disable|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0214-13.png){width=362px}

This parameter has no function for DeviceNet.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disable||
|[1]|Trigger on alarms||
|[2]|Trigger alarm/warn.||

![](../_img/p0214-16.png){width=362px}

### 8-08 Readout Filtering

|**Default value:**<br>–|**Parameter type:**|Option, Array [1]|
|---|---|---|
|**Setup:**<br>All setups|**Conversion index:**|–|

![](../_img/p0214-19.png){width=701px}

<span id="page-215"></span>

|**Data type:**<br>se this function i<br>power cycle is re|Uint8<br>f the speed feedback value readouts on th<br>quired for changes to take effect.|**Change during operation:**<br>True<br>e fieldbus fluctuate. Select[1] Motor Data LP-Filterif the functio|
|---|---|---|
|**Option**|**Name**|**Description**|
|[0]|Motor data Std-Filt.|Normal fieldbus readouts.|
|[1]|Motor data LP-Filter|Filtered fieldbus readouts of the following parameters:<br>l<br>Parameter16-10 Power [kW]<br>l<br>Parameter16-11 Power [hp]<br>l<br>Parameter16-12 Motor Voltage|
|||l<br>Parameter16-14 Motor current|
|||l<br>Parameter16-16 Torque [Nm]<br>l<br>Parameter16-17 Speed [RPM]<br>l<br>Parameter16-22 Torque [%]|
|||l<br>Parameter16-25 Torque [Nm] High|

Use this function if the speed feedback value readouts on the fieldbus fluctuate. Select [1] Motor Data LP-Filter if the function is required. A power cycle is required for changes to take effect.

### 8-09 Communication Charset

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0215-05.png){width=362px}

Select the communication character set to be supported.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|ISO 8859-1||
|[1]|ANSI X3.4||
|[2]|UTF-8||

## 5.10.2 8-1* Ctrl. Word Settings

### 8-10 Control Word Profile

|**Default value:**|[0] FC profile|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For guidelines in selection of [0] FC profile and [1] PROFIdrive profile, refer to the productspecific design guide. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|FC profile||
|[1]|PROFIdrive profile||
|[5]|ODVA|Available only with VLT® DeviceNet MCA 104 and VLT® EtherNet/IP|
|||MCA 121.|

![](../_img/p0215-13.png){width=702px}

<span id="page-216"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[7]|CANopen DSP 402||
|[22]|PROFIdrive v4_2 profile||
|[24]|VIK-NAMUR||

![](../_img/p0216-02.png){width=362px}

### 8–13 Configurable Status Word STW

|**Default value:**|[1] Profile default|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the interpretation of the control and status words corresponding to the installed fieldbus. Only the selections valid for the fieldbus installed in slot A are visible in the LCP display. For more guidelines in the selection of [1] PROFIdrive profile, refer to the installation guide for the installed fieldbus.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function|The input is always low.|
|[1]*|Profile default|Dependent on the profile set in parameter8–10 Control Profile.|
|[2]|Alarm 68 Only|The input goes high whenever_Alarm 68 Safe Stop Activated_is<br>active and goes low whenever_Alarm 68 Safe Stop Activated_is not<br>activated.|
|[3]|Trip excl Alarm 68|Set if a trip occurs, unless alarm 68, Safe Torque Off is set to<br>execute the trip.|
|[9]|Vir. master on ref.||
|[10]|T18DI status|The bit indicates the status of terminal 18. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[11]|T19DI status|The bit indicates the status of terminal 19. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[12]|T27DI status|The bit indicates the status of terminal 27. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[13]|T29DI status|The bit indicates the status of terminal 29. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[14]|T32DI status|The bit indicates the status of terminal 32. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[15]|T33DI status|The bit indicates the status of terminal 33. 0 indicates that the<br>terminal is low. 1 indicates that the terminal is high.|
|[16]|T37DI status|The input goes high whenever T37 has 0 V and goes low<br>whenever T37 has 24 V.|
|[17]|X30/2 DI status||
|[18]|X30/3 DI status||
|[19]|X30/4 DI status||
|[20]|CTW timeout toggle inverse||
|[21]|Thermal warning|The thermal warning turns on when the temperature exceeds the|
|||limit in the motor, drive, brake resistor, or thermistor.|

<span id="page-217"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[30]|Brake fault (IGBT)|Output is logic 1 when the brake IGBT is short-circuited. Use<br>this function to protect the drive if there is a fault on the brake<br>modules. Use the output/ relay to cut out the main voltage from<br>the drive.|
|[40]|Out of ref range||
|[54]|Running||
|[59]|On reference||
|[60]|Comparator 0|See parameter group13-1* Comparators. If comparator 0 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[61]|Comparator 1|See parameter group13-1* Comparators. If comparator 1 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[62]|Comparator 2|See parameter group13-1* Comparators. If comparator 2 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[63]|Comparator 3|See parameter group13-1* Comparators. If comparator 3 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[64]|Comparator 4|See parameter group13-1* Comparators. If comparator 4 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[65]|Comparator 5|See parameter group13-1* Comparators. If comparator 5 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[66]|Comparator 6|See parameter group13-1* Comparators. If comparator 6 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[67]|Comparator 7|See parameter group13-1* Comparators. If comparator 7 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[68]|Comparator 8|See parameter group13-1* Comparators. If comparator 8 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[69]|Comparator 9|See parameter group13-1* Comparators. If comparator 9 is<br>evaluated as true, the output goes high. Otherwise, it is low.|
|[70]|Logic rule 0|See parameter group13-4* Logic Rules. If logic rule 0 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[71]|Logic rule 1|See parameter group13-4* Logic Rules. If logic rule 1 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[72]|Logic rule 2|See parameter group13-4* Logic Rules. If logic rule 2 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[73]|Logic rule 3|See parameter group13-4* Logic Rules. If logic rule 3 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[74]|Logic rule 4|See parameter group13-4* Logic Rules. If logic rule 4 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[75]|Logic rule 5|See parameter group13-4* Logic Rules. If logic rule 5 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[76]|Logic rule 6|See parameter group13-4* Logic Rules. If logic rule 6 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[77]|Logic rule 7|See parameter group13-4* Logic Rules. If logic rule 7 is evaluated<br>as true, the output goes high. Otherwise, it is low.|

<span id="page-218"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[78]|Logic rule 8|See parameter group13-4* Logic Rules. If logic rule 8 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[79]|Logic rule 9|See parameter group13-4* Logic Rules. If logic rule 8 is evaluated<br>as true, the output goes high. Otherwise, it is low.|
|[80]|SL digital out A|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[38] Set digital out A highis<br>executed. The output goes low whenever the smart logic action<br>[32] Set digital out A lowis executed.|
|[81]|SL digital out B|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[39] Set digital out B highis<br>executed. The output goes low whenever the smart logic action<br>[33] Set digital out B lowis executed.|
|[82]|SL digital out C|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[40] Set digital out C highis<br>executed. The output goes low whenever the smart logic action<br>[34] Set digital out C lowis executed.|
|[83]|SL digital out D|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[41] Set digital out D highis<br>executed. The output goes low whenever the smart logic action<br>[35] Set digital out Dlow is executed.|
|[84]|SL digital out E|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[42] Set digital out E highis<br>executed. The output goes low whenever the smart logic action<br>[36] Set digital out E lowis executed.|
|[85]|SL digital out F|See parameter13-52 SL Controller Action. The output goes high<br>whenever the smart logic action[43] Set digital out F highis<br>executed. The output goes low whenever the smart logic action|
|||[37] Set digital out Flow is executed.|
|[86]|ATEX ETR cur. alarm||
|[87]|ATEX ETR freq. alarm||
|[88]|ATEX ETR cur. warning||
|[89]|ATEX ETR freq. warning||
|[121]|Cavitation||
|[122]|Cavitation S2||
|[123]|Cavitation thld at min/max||
|[181]|Prev. maintenance||
|[182]|Deragging||
|[183]|Port/pre lube||
|[190]|No-flow||
|[191]|Dry pump||
|[192]|End of curve||
|[193]|Sleep mode||

<span id="page-219"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[194]|Broken belt|||
|[196]|Emcy mode is active|||
|[197]|Emcy mode was active|||
|[198]|Emcy mode limits|||
|[199]|Pipe filling|||
|[200]|User defined alerts|||
|[234]|Emcy M. OPR unexpected|||
|[254]|Testing emcy mode|||
|**-14 Configurabl**<br>**Default value:**|**e Control Word CTW**<br>[1] Profile default|**Parameter type:**|Option, Array [16]|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 8-14 Configurable Control Word CTW

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None|The drive ignores the information in this bit.|
|[1]*|Profile default|Dependent on the profile set in parameter8–10 Control Profile.|
|[2]|CTW valid, active low|If set to 1, the drive ignores the remaining bits of the control word.|
|[7]|External interlock||
|[10]|Bit 10=0 >CTW timeout||
|[15]|Relay 1||
|[16]|Relay 2||
|[20]|Control word toggle command|Changes the sign of the set target position. For example, if the set<br>target is to 1000, the activation of this option changes the value to<br>-1000.|
|[22]|Digital out 27||
|[23]|Digital out 29||
|[24]|Digital out X30/6||
|[25]|Digital out X39/7||
|[33]|Bit 10=0 >CTW TO always||
|[66]|Sleep mode||
|[78]|Reset preventive maintenance word||
|[85]|Latched pump derag||
|[86]|Flow confirmation||
|[189]|Emergency mode||
|[190]|Emcy mode ref bit 0|Enables a choice between 1 of the 8 preset references.|

<span id="page-220"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[191]|Emcy mode ref bit 1|Enables a choice between 1 of the 8 preset references.|
|[192]|Emcy mode ref bit 2|Enables a choice between 1 of the 8 preset references.|
|[193]|Emergency setup bit 0||
|[194]|Emergency setup bit 1||
|[195]|Test emcy mode|Emergency mode is activated in a special test mode where the<br>drive stops on all alarms.|
|[235]|Setup bit 0||
|[236]<br>**-17 Configurabl**|Setup bit 1<br>**e Alarm and Warning Word**||
|**Default value:**|–|**Parameter type:**<br>Option, Array [16]|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint16|**Change during operation:**<br>True|

### 8-17 Configurable Alarm and Warning Word

This is an array parameter with 16 elements, 1 element for each bit in range 0–15. Each of the bits can be configured to any of the following options.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Off||
|[1]|10 Volts low warning||
|[2]|Live zero warning||
|[3]|No motor warning||
|[4]|Mains phase loss warning||
|[5]|DC link voltage high warning||
|[6]|DC link voltage low warning||
|[7]|DC overvoltage warning||
|[8]|DC undervoltage warning||
|[9]|Inverter overloaded warning||
|[10]|Motor ETR overtemp warning||
|[11]|Motor thermistor overtemp warning||
|[12]|Torque limit warning||
|[13]|Over current warning||
|[14]|Earth fault warning||
|[17]|Controlword timeout warning||
|[19]|Discharge temp high warning||
|[23]|Internal fans warning||
|[24]|External fans warning||
|[25]|Brake resistor short circuit warning||
|[26]|Brake powerlimit warning||

![](../_img/p0220-05.png){width=701px}

<span id="page-221"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[27]|Brake chopper short circuit warning||
|[28]|Brake check warning||
|[29]|Heatsink temperature warning||
|[30]|Motor phase U warning||
|[31]|Motor phase V warning||
|[32]|Motor phase W warning||
|[34]|Fieldbus communication warning||
|[36]|Mains failure warning||
|[40]|T27 overload warning||
|[41]|T29 overload warning||
|[45]|Earth fault 2 warning||
|[47]|24V supply low warning||
|[58]|AMA internal fault warning||
|[59]|Current limit warning||
|[60]|External interlock warning||
|[61]|Feedback error warning||
|[62]|Frequency max warning||
|[64]|Voltage limit warning||
|[65]|Controlboard overtemp warning||
|[66]|Heatsink temp low warning||
|[68]|Safe stop warning||
|[73]|Safe stop autorestart warning||
|[76]|Power unit setup warning||
|[77]|Reduced powermode warning||
|[163]|ATEX ETR cur limit warning||
|[165]|ATEX ETR freq limit warning||
|[10002]|Live zero error alarm||
|[10003]|No motor alarm||
|[10004]|Mains phase loss alarm||
|[10007]|DC overvoltage alarm||
|[10008]|DC undervoltage alarm||
|[10009]|Inverter overload alarm||
|[10010]|ETR overtemperature alarm||
|[10011]|Thermistor overtemp alarm||
|[10012]|Torque limit alarm||
|[10013]|Overcurrent alarm||
|[10014]|Earth fault alarm||

![](../_img/p0221-02.png){width=702px}

<span id="page-222"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[10016]|Short circuit alarm||
|[10017]|CTW timeout alarm||
|[10026]|Brake powerlimit alarm||
|[10027]|Brakechopper shortcircuit alarm||
|[10028]|Brake check alarm||
|[10029]|Heatsink temp alarm||
|[10030]|Phase U missing alarm||
|[10031]|Phase V missing alarm||
|[10032]|Phase W missing alarm||
|[10033]|Inrush fault alarm||
|[10034]|Fieldbus com faul alarm||
|[10036]|Mains failure alarm||
|[10037]|Phase imbalance alarm||
|[10038]|Internal fault||
|[10039]|Heatsink sensor alarm||
|[10045]|Earth fault 2 alarm||
|[10046]|Powercard supply alarm||
|[10047]|24V supply low alarm||
|[10048]|1.8V supply low alarm||
|[10049]|Speed limit alarm||
|[10060]|Ext interlock alarm||
|[10061]|Feedback error alarm||
|[10063]|Mech brake low alarm||
|[10065]|Controlboard overtemp alarm||
|[10067]|Option config changed alarm||
|[10068]|Safe stop alarm||
|[10069]|Power card temp alarm||
|[10073]|Safestop auto restart alarm||
|[10074]|PTC thermistor alarm||
|[10079]|Illegal PS config alarm||
|[10081]|CSIV corrupt alarm||
|[10082]|CSIV param error alarm||
|[10090]|Feedback monitor alarm||
|[10091]|AI54 settings alarm||
|[10164]|ATEX ETR current lim alarm||
|[10166]|ATEX ETR freq limit alarm||

![](../_img/p0222-02.png){width=701px}

<span id="page-223"></span>

### 8-18 Add Fieldbus ref. to Reference

|Default value:|[1] Yes|Parameter<br>type:|Option|
|---|---|---|---|
|Setup:|All setups|Conversion<br>index:|–|
|Data type:|Uint8|Change<br>during op-<br>eration:|Yes|

This parameter specifies whether to use the fieldbus reference in reference calculations.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No|The fieldbus reference is ignored, and only the fieldbus control|
|||word is used for reference calculations.|
|[1]*|Yes|The fieldbus reference is used for reference calculations.|

### 8-19 Product Code

|**Default value:**|Size related|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Select 0 to read out the actual fieldbus product code according to the mounted fieldbus option. Select 1 to read out the actual vendor ID.

## 5.10.3 8-2* Counters

### 8-20 Invalid Memory Write Counter

|**Default value:**|0 N/A|**Parameter type:**|Range, 0 - 65535|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

The error counter is incremented each time the Ethernet-based fieldbus options writes to an invalid memory.

## 5.10.4 8-3* FC Port Settings

### 8-30 Protocol

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the protocol to be used. Changing protocol is not effective until after powering off the drive.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|FC|Communication according to the FC Protocol as described in the<br>product-specific design guide.|
|[1]|FC MC|Same as [0] FC but to be used when downloading SW to the<br>drive or uploading a DLL file (covering information regarding<br>parameters available in the drive and their inter-dependencies) to<br>MCT 10 Setup software.|

<span id="page-224"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Modbus RTU|Communication according to the Modbus RTU protocol as<br>described in the product-specific design guide.|
|[3]|Metasys N2|Communication protocol. The N2 software protocol is general in<br>nature to accommodate the unique properties each device may<br>have.|
|[9]|FC option|To be used when a gateway is connected to the integrated RS-485<br>port.|
|[23]|Modbus multi master||
|**8-31 Address**|||
|**Default value:**|Size related|**Parameter type:**<br>Range, 1 - 255|
|**Setup:**|1 setup|**Conversion index:**<br>0|
|**Data type:**|Uint8|**Change during operation:**<br>True|

Enter the address for the drive (standard) port. Valid range: Depends on the selected protocol.

### 8-32 FC Port Baud Rate

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|2400 Baud|Baud rate selection for the FC (|standard) port.|
|[1]|4800 Baud|||
|[2]|9600 Baud|||
|[3]|19200 Baud|||
|[4]|38400 Baud|||
|[5]|57600 Baud|||
|[6]|76800 Baud|||
|[7]|115200 Baud|||

![](../_img/p0224-05.png){width=362px}

### 8-33 Parity/Stop Bits

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|Even parity, 1 stop bit|||
|[1]|Odd parity, 1 stop bit|||
|[2]|No parity, 1 stop bit|||
|[3]|No parity, 2 stop bits|||

<span id="page-225"></span>

### 8-34 Estimated Cycle Time

|**Default value:**|0 ms|**Parameter type:**|Range, 0 - 1000000 ms|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

In noisy environments, the interface may be blocked due to overload or bad frames. This parameter specifies the time between 2 consecutive frames on the network. If the interface does not detect valid frames in that time, it flushes the receive buffer.

### 8-35 Minimum Response Delay

|**Default value:**|10 ms|**Parameter type:**|Range, 5 - 10000 ms|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

Specify the minimum delay time between receiving a request and transmitting a response. This is used for overcoming modem turnaround delays.

### 8-36 Max Response Delay

|**Default value:**|Size related|**Parameter type:**|Range, 1|1 - 10001 ms|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3||
|**Data type:**|Uint16|**Change during operation:**|True||

Specify the maximum allowed delay time between transmitting a request and receiving a response. If a response from the drive exceeds the time setting, it is discarded.

### 8-37 Max Inter-Char Delay

|**Default value:**|Size related|**Parameter type:**|Range, 0.00 - 35.00 ms|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-5|
|**Data type:**|Uint16|**Change during operation:**|True|

Specify the maximum allowed time interval between receipt of 2 bytes. This parameter activates timeout if transmission is interrupted. This parameter is active only when parameter 8-30 Protocol is set to [1] FC MC protocol.

### 8-39 Protocol/Profile Firmware Version

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr [10]|**Change during operation:**|False|

This parameter shows the firmware revision as follows:

|**Index**|**Name**|
|---|---|
|[0]|FC|
|[1]|Modbus|
|[2]|Metasys N2|
|[3]|FLN|
|[4]|BACnet|

![](../_img/p0225-17.png){width=702px}

<span id="page-226"></span>

|**Index**|**Name**|
|---|---|
|[5]|Future native protocol|
|[6]|PROFIdrive profile|
|[7]|DS402 profile|

## 5.10.5 8-4* Telegram Selection

### 8-40 Telegram Selection

|**Default value:**|[1] Standard telegram 1|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Enables use of freely configurable telegrams or standard telegrams for the FC port.

|**Option**|**Name**|**Description**|
|---|---|---|
|[1]*|Standard telegram 1||
|[20]|Standard telegram 20||
|[100]|None||
|[101]|PPO 1||
|[102]|PPO 2||
|[103]|PPO 3||
|[104]|PPO 4||
|[105]|PPO 5||
|[106]|PPO 6||
|[107]|PPO 7||
|[108]|PPO 8||
|[109]|PPO 9||
|[200]|Custom telegram 1||
|[202]|Custom telegram 3||

![](../_img/p0226-07.png){width=362px}

### 8-42 PCD Write Configuration

|**Default value:**|Size related|**Parameter type:**|Array [64]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the parameters to be assigned to the telegrams of the PCD. The number of available PCDs depends on the telegram type. The values in the PCDs are then written to the selected parameters as data values.

### 8-43 PCD Read Configuration

|**Default value:**|Size related|**Parameter type:**|Array [64]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

![](../_img/p0226-13.png){width=701px}

<span id="page-227"></span>

Select the parameters to be assigned to the PCDs of the telegrams. The number of available PCDs depends on the telegram type. PCDs contain the actual data values of the selected parameters.

### 8-45 BTM Transaction Command

|**Default value.**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[1]|Write to active setup||
|[2]|Commit transaction|Commit all parameters that have been sent during BTM mode.|
|[3]|Clear error|When parameter8-46 BTM Transaction Statusshows an error (3–<br>8), the parameter must be cleared by setting this value.|
|[4]|Write to setup 1||
|[5]|Write to setup 2||
|[6]|Write to setup 3||
|[7]|Write to setup 4||
|[8]|Cancel BTM transaction|Abort any BTM activity. Parameters are not committed.|
|**-46 BTM Transa**<br>**Default value:**|**ction Status**<br>[0] Off|**Parameter type:**<br>Readout|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Off||
|[1]|Transaction started||
|[2]|Transaction committing||
|[3]|Transaction timeout||
|[4]|Err. non-existing par.||
|[5]|Err. par. out of range||
|[6]|Transaction failed||

### 8-46 BTM Transaction Status

### 8-47 BTM Timeout

|**Default value:**|60 s|**Parameter type:**|Range, 1 - 360 s|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

![](../_img/p0227-09.png){width=701px}

<span id="page-228"></span>

Select the BTM timeout after a BTM transaction has been started. Timeout is between each acyclic write of parameters.

### 8-48 BTM Maximum Errors

|**Default value:**|21|**Parameter type:**|Range, 0 - 21|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the maximum allowed number of bulk transfer mode errors before aborting. If it is set to maximum, there is no abort.

### 8-49 BTM Error Log

|**Defaul value:**|Size related|**Parameter type:**|Array [22]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|True|

List of parameters that failed during bulk transfer mode. The value after the decimal break is the fault code (255 stands for no error).

## 5.10.6 8-5* Digital/Bus

Parameters for configuring the control word merging.

**NOTE:** These parameters are only active when parameter 8-01 Control Site is set to [0] Digital and control word.

### 8-50 Coasting Select

|**Default value:**|[3] Logic OR|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the coasting function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the coasting function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the coasting<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the coasting function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the coasting function.|

### 8-51 Quick Stop Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the control of the quick stop function via the terminals and/or via the bus.

<span id="page-229"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[0]|Digital input|||
|[1]|Bus|||
|[2]|Logic AND|||
|[3]|Logic OR|||
|[4]<br>**-52 DC Brake Se**|Disabled<br>**lect**|The quick stop function is disa|bled.|
|**Default value:**|–|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 8-52 DC Brake Select

Select control of the DC brake via the terminals (digital input) and/or via the fieldbus.

**NOTE:** When parameter 1-10 Motor Construction is set to [1] PM non-salient SPM, only selection [0] Digital input is available.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|Activate a start command via a digital input.|
|[1]|Bus|Activate a start command via a serial communication port or<br>fieldbus option.|
|[2]|Logic AND|Activate a start command via the fieldbus/serial communication<br>port and also via 1 of the digital inputs.|
|[3]|Logic OR|Activate a start command via the fieldbus/serial communication<br>port or via 1 of the digital inputs.|
|**8-53 Start Select**|||
|**Default value:**|[3] Logic OR|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

Select the trigger for the start function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the start function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the start<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the start function.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the start function.|

<span id="page-230"></span>

### 8-54 Reversing Select

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger for the reversing function.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Digital input|A digital input triggers the reversing function.|
|[1]|Bus|A serial communication port or the fieldbus triggers the reversing<br>function.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the reversing function.|
|[3]|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the reversing function.|
|**-55 Set-up Selec**<br>**Default value:**|**t**<br>[3] Logic OR|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|elect the trigger fo<br>**Option**|r the setup selection.<br>**Name**|**Description**|
|[0]|Digital input|A digital input triggers the setup selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the setup<br>selection.|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the setup selection.|
|[3]*|Logic OR|The fieldbus/serial communication port or a digital input triggers<br>the setup selection.|
|**-56 Preset Refer**<br>**Default value:**|**ence Select**<br>[3] Logic OR|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|elect the trigger fo<br>**Option**|r the preset reference selection.<br>**Name**|**Description**|
|[0]|Digital input|A digital input triggers the preset reference selection.|
|[1]|Bus|A serial communication port or the fieldbus triggers the preset<br>reference selection.|

### 8-55 Set-up Select

Select the trigger for the setup selection.

### 8-56 Preset Reference Select

Select the trigger for the preset reference selection.

<span id="page-231"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2]|Logic AND|The fieldbus/serial communication port and a digital input trigger<br>the preset reference selection.|
|[3]*<br>.10.7**8-7* BA**<br>**-70 BACnet Dev**|Logic OR<br>**Cnet**<br>**ice Instance**|The fieldbus/serial communication port or a digital input triggers<br>the preset reference selection.|
|**Default value:**|1|**Parameter type:**<br>Range, 0 - 4194302|
|**Setup:**|1 setup|**Conversion index:**<br>0|
|**Data type:**|Uint32|**Change during operation:**<br>True|

## 5.10.7 8-7* BACnet

### 8-70 BACnet Device Instance

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter a unique ID number for the BACnet device.

### 8-72 MS/TP Max Masters

|**Default value:**|127|**Parameter type:**|Range, 1 - 127|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define the address of the master which holds the highest address in this network. Decreasing this value optimizes polling for the token.

### 8-73 MS/TP Max Info Frames

|**Default value:**|1|**Parameter type:**|Range, 1|- 65534|
|---|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0||
|**Data type:**|Uint16|**Change during operation:**|True||

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Define how many info/data frames the device is allowed to send while holding the token.

### 8-74 I-AM Service

|**Default value:**|[0] Send at power-up|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

<span id="page-232"></span>

Choose whether the device should send the "I-Am" service message only at power-up or continuously with an interval of approximately 1 minute.

|**Option**|**Name**|**Description**|
|---|---|---|
|*[0]|Send at power-up||
|[1]|Continuously||

![](../_img/p0232-03.png){width=362px}

### 8-75 Initialization Password

|**Default value:**|Size related|**Parameter type:**|Range, 1 - 20|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr [20]|**Change during operation:**|True|

**NOTE:** This parameter is active only when parameter 8-30 Protocol is set to [5] BACnet or [9] FC Option.

Enter the password needed for execution of Drive Re-initialization from BACnet.

## 5.10.8 8-8* FC Port Diagnostics

These parameters are used for monitoring the bus communication via the FC port.

### 8-80 Bus Message Count

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the number of valid telegrams detected on the bus.

### 8-81 Bus Error Count

|**Default value:**|0|**Parameter type:**|Readout, Array [6]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the number of telegrams with faults (for example, CRC fault) detected on the bus.

### Parameter 8-82 Slave Messages Rcvd

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

This parameter shows the number of valid telegrams addressed to the follower sent by the drive.

### 8-83 Slave Error Count

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

![](../_img/p0232-21.png){width=701px}

<span id="page-233"></span>

This parameter shows the number of error telegrams which are not executed by the drive.

## 5.10.9 8-9* Bus Jog

### 8-90 Bus Jog 1 Speed

|**Default value:**|100 RPM|**Parameter type:**|Range, 0 - Par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the jog speed. This is a fixed jog speed activated via the serial port or fieldbus option.

### 8-91 Bus Jog 2 Speed

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the jog speed. Activate this fixed jog speed via the serial port or fieldbus option.

### 8-94 Bus Feedback 1

|**Default value:**|0|**Parameter type:**|Range, -200 - 200|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

### 8-95 Bus Feedback 2

|**Default value:**|0|**Parameter type:**|Range, -200 - 200|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

### 8-96 Bus Feedback 3

|**Default value:**|0|**Parameter type:**|Range, -200 - 200|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|N2|**Change during operation:**|True|

This parameter allows setting of a bus feedback value via the serial communication port or options. The feedback value forms part of the feedback handling. Bus feedback may be selected as feedback source.

### 8-97 Response Error Codes

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

<span id="page-234"></span>

This parameter is a 40-bytes buffer that contains the error words.
