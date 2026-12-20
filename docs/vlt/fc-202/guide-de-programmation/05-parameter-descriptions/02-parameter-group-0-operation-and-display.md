# 5.2 Parameter Group 0- Operation and Display

## 5.2.1 Introduction to Parameter Group 0- Operation and Display

Parameters related to the basic functions of the drive, function of the LCP keys, and configuration of the LCP display.

## 5.2.2 0-0* Basic Settings

#### 0-01 Language

|**Default value:**|[0] English|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Defines the language to be used in the display. The drive is delivered with 4 different language packages. English and German are included in all packages. English cannot be erased or manipulated.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|English|Part of language packages 1–4.|
|[1]|Deutsch|Part of language packages 1–4.|
|[2]|Français|Part of language package 1.|
|[3]|Dansk|Part of language package 1.|
|[4]|Español|Part of language package 1.|
|[5]|Italiano|Part of language package 1.|
|[6]|Svenska|Part of language package 1.|
|[7]|Nederlands|Part of language package 1.|
|[10]|Chinese|Part of language package 2.|
|[20]|Suomi|Part of language package 1.|
|[22]|English US|Part of language package 4.|
|[27]|Greek|Part of language package 4.|
|[28]|Bras. Port|Part of language package 4.|
|[36]|Slovenian|Part of language package 3.|
|[39]|Korean|Part of language package 2.|

<span id="page-49"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[40]|Japanese|Part of language package 2.|
|[41]|Turkish|Part of language package 4.|
|[42]|Trad.Chinese|Part of language package 2.|
|[43]|Bulgarian|Part of language package 3.|
|[44]|Srpski|Part of language package 3.|
|[45]|Romanian|Part of language package 3.|
|[46]|Magyar|Part of language package 3.|
|[47]|Czech|Part of language package 3.|
|[48]|Polski|Part of language package 4.|
|[49]|Russian|Part of language package 3.|
|[50]|Thai|Part of language package 2.|
|[51]|Bahasa Indonesia|Part of language package 2.|
|[52]|Hrvatski|Part of language package 2.|

#### 0-02 Motor Speed Unit

|**Default value:**|[0] RPM|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

**NOTE:** Changing the motor speed unit resets certain parameters to their initial value. Select the motor speed unit before modifying other parameters.

The information shown in the display depends on the settings in parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings. The default settings of parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings depend on the region to which the drive is supplied.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|RPM|Select to show motor speed variables and parameters using motor<br>speed (RPM).|
|[1]|Hz|Select to show motor speed variables and parameters using<br>output frequency (Hz).|

#### 0-03 Regional Setting

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

<span id="page-50"></span>

The display output depends on the settings in parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings. The default settings of parameter 0-02 Motor Speed Unit and parameter 0-03 Regional Settings depend on which region of the world the frequency converter is supplied to. Reprogram the settings as required. The settings not used are made invisible.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|International|Activate parameter1-20 Motor Power [kW]for setting the motor<br>power in kW and set the default value of parameter1-23 Motor<br>Frequencyto 50 Hz.|
|[1]|North America|Activate parameter1-21 Motor Power [HP]for setting the motor<br>power in hp and set the default value of parameter1-23 Motor<br>Frequencyto 60 Hz.|

#### 0-04 Operating State at Power-up (Hand)

|**Default value:**|[0] Resume|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the operating mode upon reconnection of the drive to mains voltage after power-down in hand-on mode.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Resume|Restart the drive, maintaining the start/stop settings (applied by<br>[_Hand On_]/[_Off_]) selected before the power-down of the drive.|
|[1]|Forced stop, ref=old|Restart the drive with a saved local reference after mains voltage<br>reappears and after pressing [_Hand On_].|

#### 0-05 Local Mode Unit

|**Default value:**|[0] As motor speed|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data Type:**|Uint8|**Change during operation:**|False|

This parameter defines if the local reference unit should be shown as the motor shaft speed (in RPM/Hz) or as percent.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|As motor speed unit||
|[1]|%||

## 5.2.3 0-1* Set-up Operations

Define and control the individual parameter setups. The drive has 4 parameter setups that can be programmed independently of each other. This makes the drive flexible in use and able to meet the requirements of many different water system control schemes, often saving the cost of external control equipment. For example, the setups can be used to program the drive to operate according to 1 control scheme in 1 setup and another control scheme in another setup. Alternatively, they can be used by an air handling unit or an OEM unit to identically program all their factory-fitted drives for different equipment models within a range to have the same parameters. During production/commissioning, select a specific setup depending on the drive model. Select the active setup (the setup in which the drive is operating) in parameter 0-10 Active Set-up. The LCP then shows the selected active setup. Using multi

<span id="page-51"></span>

setup, it is possible to switch between setups when the drive running or stopped, via digital input, or serial communication commands (for example, for night setback). If it is necessary to change setups while running, ensure that parameter 0-12 This Set-up Linked to is programmed as required. For most water/wastewater applications, it is not necessary to program parameter 0-12 This Set-up Linked to even if change of setup is required when running. However, for complex applications using the full flexibility of the multiple setups, it may be required. Using parameter 0-11 Programming Set-up, it is possible to edit parameters within any of the setups while continuing the drive operation in the active setup. The active setup can be a different setup to the one being edited. Using parameter 0-51 Set-up Copy, it is possible to copy parameter settings between the setups to enable quicker commissioning if similar parameter settings are required in different setups.

## 0-10 Active Set-up

|**Default value:**|[1] Set-up 1|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the setup to control the drive functions.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Factory setup|Cannot be changed. It contains the data set and can be used as a<br>data source when returning the other setups to a known state.|
|[1]*|Set-up 1|[1] Set-up 1to[4] Set-up 4are the 4 separate parameter setups<br>within which all parameters can be programmed.|
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||
|[9]|Multi Set-up|Remote setup selections using digital inputs and the serial<br>communication port. This setup used the settings from parameter<br>0-12 This Set-up Linked to. Stop the drive before making changes<br>to open-loop and closed-loop functions.|

## 0-11 Edit Set-up

|**Default value:**|[9] Active set-up|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the setup to be edited (that is programmed) during operation, either the active setup or 1 of the inactive setups.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Factory setup|Cannot be edited, but it is useful as a data source to return the<br>other setups to a known state.|
|[1]|Set-up 1|[1] Set-up 1to[4] Set-up 4can be edited freely during operation,<br>independently of the active setup.|
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||
|[9]*|Active Set-up|Can also be edited during operation. Edit the selected setup from<br>a range of sources: LCP, FC RS-485, FC USB, or up to 5 fieldbus sites.|

<span id="page-52"></span>

## 0-12 This Set-up Linked to

|**Default value:**|[0] Not linked|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

To enable conflict-free changes from 1 setup to another during operation, link setups containing parameters which are not changeable during operation. The link ensures synchronizing of the not changeable during operation-parameter values when moving from 1 setup to another during operation. Not changeable during operation-parameters can be identified by the label FALSE in the _Change during operation_ field. Parameter 0-12 This Set-up Linked to is used by [9] Multi set-up in parameter 0-10 Active Set-up. Multi setup is used to move from 1 setup to another during operation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Not linked||
|[1]|Set-up 1||
|[2]|Set-up 2||
|[3]|Set-up 3||
|[4]|Set-up 4||

![](../_img/p0052-05.png){width=362px}

## 0-13 Readout: Linked Set-ups

|**Default value:**|0|**Parameter type:**|Readout, Array [5]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View a list of all the setups linked by parameter 0-12 This Set-up Linked to. The parameter has 1 index for each parameter setup. The value for each index shows which setups are linked to that parameter setup.

**Table 12: Setup Link Example**

|**Index**|**LCP value**|
|---|---|
|0|{0}|
|1|{1,2}|
|2|{1,2}|
|3|{3}|
|4|{4}|

## 0-14 Readout: Edit Set-ups/Channel

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

View the setting of parameter 0-11 Edit Set-up for each of the 4 different communication channels. When the number is shown as a hex number, as it is in the LCP, each number represents 1 channel. Numbers 1–4 represent a setup number; F means factory setting; and A means active setup. The channels are, from right to left: LCP, FC bus, USB, HPFB1-5.

<span id="page-53"></span>

## 0-15 Readout: Actual Setup

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Makes it possible to read out the active setup, also when [9] Multi Set-up is selected in parameter 0-10 Active Set-up.

## 0-17 Active Emergency Setup

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Read out the active emergency setup selected by either digital inputs or via fieldbus.

## 5.2.4 0-2* LCP Display

Define the variable shown in the LCP.

**NOTE:** For information on how to write display texts, refer to:

- Parameter 0-37 Display Text 1

- Parameter 0-38 Display Text 2

- Parameter 0-39 Display Text 3

## 0-20 Display Line 1.1 Small

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

Select a variable for display in line 1, left position.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|None|No display value selected.|
|[15]|Readout: actual setup||
|[17]|Active emergency setup||
|[37]|Display text 1|Enables an individual text string to be written for showing in the<br>LCP or to be read via serial communication.|
|[38]|Display text 2|Enables an individual text string to be written for showing in the<br>LCP or to be read via serial communication.|
|[39]|Display text 3|Enables an individual text string to be written for showing in the<br>LCP or to be read via serial communication.|
|[89]|Date and time readout|Shows the current date and time.|
|[592]|Application bus control||
|[953]|PROFIBUS Warning Word|Shows the PROFIBUS communication warnings.|

<span id="page-54"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1005]|Readout transmit error counter|Shows the number of CAN control transmission errors since the<br>last power-up.|
|[1006]|Readout receive error counter|Shows the number of CAN control receipt errors since the last<br>power-up.|
|[1007]|Readout bus off counter|Shows the number of bus off-events since the last power-up.|
|[1013]|Warning parameter|Shows a DeviceNet-specific warning word. One separate bit is<br>assigned to every warning.|
|[1230]|Warning parameter|Shows the EtherNet/IP-specific status word.|
|[1397]|Alert alarm word|Shows the alert alarm word in hex code.|
|[1398]|Alert warning word|Shows the alert warning word in hex code.|
|[1399]|Alert status word|Shows the alert status word in hex code.|
|[1500]|Operating hours|Shows how many hours the drive has run. The value is saved when<br>the drive is turned off.|
|[1501]|Running hours|Shows the number of running hours of the motor.|
|[1502]|kWh counter|Shows the mains power consumption in kWh.|
|[1580]|Fan running hours|Shows how many hours the external fan has run. The value is<br>saved when the drive is turned off.|
|[1587]|kWh counter hires|Shows the motor power consumption in kWh as a mean value<br>over 1 hour. Reset the counter in parameter15-06 Reset kWh<br>Counter. Decimal places are reset at power-up.|
|[1600]|Control word|Shows the control word sent from the drive via the serial<br>communication port in hex code.|
|[1601]|Reference [Unit]|Total reference (sum of digital/analog/preset/bus/freeze<br>reference/catch up and slow down) in selected unit.|
|[1602]|Reference %|Total reference (sum of digital/analog/preset/bus/freeze<br>reference/catch up and slow down) in percent.|
|[1603]|Status word|Present status word.|
|[1605]|Main actual value [%]|Shows the 2-byte word sent with the status word to the bus<br>master reporting the main actual value in %.|
|[1609]|Custom readout|Shows the user-defined readouts as defined in:<br>l<br>Parameter0-30 Custom Readout Unit<br>l<br>Parameter0-31 Custom Readout Min Value<br>l<br>Parameter0-32 Custom Readout Max Value|
|[1610]|Power [kW]|Actual power consumed by the motor in kW.|
|[1611]|Power [hp]|Actual power consumed by the motor in hp.|
|[1612]|Motor voltage|Voltage supplied to the motor.|
|[1613]|Frequency|Motor frequency, that is, the output frequency from the drive in<br>Hz.|
|[1614]|Motor current|Phase current of the motor measured as effective value.|
|[1615]|Frequency [%]|Motor frequency, that is, the output frequency from the drive in<br>percent.|

<span id="page-55"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1616]|Torque [Nm]|Actual motor torque in Nm.|
|[1617]|Speed [RPM]|Speed in RPM (revolutions per minute), that is, the motor shaft<br>speed in closed loop.|
|[1618]|Motor thermal|Thermal load on the motor calculated by the ETR function.|
|[1619]|Thermistor sensor temperature|Returning the actual temperature on a KTY/Pt 1000 thermistor<br>sensor built in the motor.|
|[1620]|Motor angle|Shows the current encoder/resolver angle offset relative to the<br>index position. The value range of 0–65535 corresponds to 0–2 x<br>pi (radians).|
|[1622]|Torque [%]|Present motor load as a percentage of the rated motor torque.|
|[1623]|Motor shaft power [kW]|Shows the power applied to the motor shaft. This is an estimate<br>based on the motor shaft torque and motor speed. The motor<br>speed is estimated unless operating in a speed-closed-loop mode.|
|[1624]|Calibrated stator resistance|Shows the calibrated stator resistance.|
|[1626]|Power filtered [kW]||
|[1627]|Power filtered [hp]||
|[1630]|DC link voltage|DC-link voltage in the drive.|
|[1631]|System temp.|Shows the combined (highest) internal system temperature<br>measurement.|
|[1632]|Brake energy /s|Present brake power transferred to an external brake resistor.<br>Stated as an instant value.|
|[1633]|Brake energy average|Brake power transferred to an external brake resistor. The mean<br>power is calculated continuously for the most recent 120 s.|
|[1634]|Heatsink temp.|Present heat sink temperature of the drive. The cutout limit is 95<br>±5 °C (203 ±9 °F); cutting back in occurs at 70 ±5 °C (158 ±9 °F).|
|[1635]|Inverter thermal|Percentage load of the inverters.|
|[1636]|Inv. nom. current|Nominal current of the drive.|
|[1637]|Inv. max. current|Maximum current of the drive.|
|[1638]|SL controller state|State of the event executed by the control.|
|[1639]|Control card temp.|Temperature of the control card.|
|[1642]|Service log counter|Shows the number of logs stored in the Service Log file.|
|[1643]|Timed actions status|See parameter group23-0* Timed Actions.|
|[1644]|Speed error [RPM]|Shows the speed error in RPM.|
|[1645]|Motor phase U current|Shows the motor phase U current.|
|[1646]|Motor phase V current|Shows the motor phase V current.|
|[1647]|Motor phase W current|Shows the motor phase W current.|
|[1648]|Speed ref. after ramp [RPM]|Shows the reference given to the drive after the speed ramp in<br>RPM.|
|[1650]|External reference|Sum of the external reference as a percentage, that is, the sum of<br>analog/pulse/bus.|

<span id="page-56"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1652]|Feedback [Unit]|Reference value from programmed digital inputs.|
|[1653]|Digi pot reference|Shows the contribution of the digital potentiometer to the actual<br>reference feedback.|
|[1654]|Feedback 1 [Unit]||
|[1655]|Feedback 2 [Unit]||
|[1656]|Feedback 3 [Unit]||
|[1658]|PID output [%]||
|[1659]|Adjusted setpoint||
|[1660]|Digital input|Signal states from the 6 digital terminals (18, 19, 27, 29, 32, and<br>33). There are 16 bits in total, but only 6 of them are used. Input<br>18 corresponds to the far left of the used bits. Signal low=0; Signal<br>high=1.|
|[1661]|Terminal 53 switch setting|Setting of input terminal 54. Current=0; Voltage=1.|
|[1662]|Analog input 53|Actual value at input 53 either as a reference or protection value.|
|[1663]|Terminal 54 switch setting|Setting of input terminal 54. Current=0; Voltage=1.|
|[1664]|Analog input 54|Actual value at input 54 either as reference or protection value.|
|[1665]|Analog output 42 [mA]|Actual value at output 42 in mA. Use parameter_6-50 Terminal 42_<br>_Output_to select the value to be shown.|
|[1666]|Digital output [bin]|Binary value of all digital outputs.|
|[1667]|Pulse input #29 [Hz]|Actual value of the frequency applied at terminal 29 as an impulse<br>input.|
|[1668]|Pulse input #33 [Hz]|Actual value of the frequency applied at terminal 33 as an impulse<br>input.|
|[1669]|Pulse output #27 [Hz]|Actual value of impulses applied to terminal 27 in digital output<br>mode.|
|[1670]|Pulse output #29 [Hz]|Actual value of impulses applied to terminal 29 in digital output<br>mode.|
|[1671]|Relay output [bin]|Shows the settings of all relays.|
|[1672]|Counter A|Application-dependent (for example, SLC control).|
|[1673]|Counter B|Application-dependent( for example, SLC control).|
|[1675]|Analog in X30/11|Actual value at input X30/11 either as reference or protection<br>value.|
|[1676]|Analog in X30/12|Actual value at input X30/12 either as reference or protection<br>value.|
|[1677]|Analog out X30/8 [mA]|Actual value at output X30/8 in mA. Use parameter6-60 Terminal<br>X30/8 Outputto select the value to be shown.|
|[1678]|Analog out X45/1 [mA]|Returns the output value on terminal X45/1.|
|[1679]|Analog out X45/3 [mA]|Returns the output value on terminal X45/3.|
|[1680]|Fieldbus CTW 1|Control word (CTW) received from the bus master.|
|[1682]|Fieldbus REF 1|Mains reference value sent with control word from the bus master.|

![](../_img/p0056-02.png){width=701px}

<span id="page-57"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1684]|Comm. option STW|Extended fieldbus communication option status word.|
|[1685]|FC port CTW 1|Control word (CTW) received from the bus master.|
|[1686]|FC port REF 1|Status word (STW) sent to the bus master.|
|[1687]|Bus readout alarm/warning|Shows the human-readable alarm and warning numbers in hex<br>code as shown in the alarm log.|
|[1689]|Configurable alarm/warning word|Shows the configurable alarm and warning word.|
|[1690]|Alarm word|One or more alarms in a hex code.|
|[1691]|Alarm word 2|One or more alarms in a hex code.|
|[1692]|Warning word|One or more warnings in s hex code.|
|[1693]|Warning word 2|One or more warnings in a hex code.|
|[1694]|Ext. status word|One or more status conditions in a hex code.|
|[1695]|Ext. status word 2|One or more status conditions in a hex code.|
|[1696]|Maintenance word|The bits reflect the status for the programmed preventive<br>maintenance events in parameter group23-1* Maintenance.|
|[1697]|Alarm word 3|Shows alarm word 3 as a hexadecimal value.|
|[1698]|Warning word 3|Shows warning word 3 as a hexadecimal value.|
|[1699]|Ext. status word 3|Shows extended status word 3 as a hexadecimal value.|
|[1830]|Analog input X42/1||
|[1831]|Analog input X42/3||
|[1832]|Analog input X42/5||
|[1833]|Analog input X42/7 [V]||
|[1834]|Analog input X42/9 [V]||
|[1835]|Analog input X42/11||
|[1836]|Analog input X48/2 [mA]||
|[1837]|Temp. input X48/4||
|[1838]|Temp. input X48/7||
|[1839]|Temp. input X48/10||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog out X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 Digital output [bin]||
|[1847]|Last warning|Shows the last warning.|
|[1848]|Last warning count|Shows how many times the last warning has been active.|
|[1850]|Sensorless readout [Unit]||

![](../_img/p0057-02.png){width=702px}

<span id="page-58"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1860]|Digital input 2||
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[1870]|Mains voltage|Shows the mains voltage measurement.|
|[1871]|Mains frequency|Shows the mains frequency measurement.|
|[1872]|Mains imbalance|Shows the maximum measured imbalance for the 3 mains line-to-<br>line measurements.|
|[1873]|Worst inrush|Identifies which active inrush is producing the data shown in<br>parameters18-70 Mains Voltage,18-71 Mains Frequency,18-72<br>Mains Imbalance, and18-75 Rectifier DC Volt. 1 = inrush 1, 2 =<br>inrush 2, and so on.|
|[1874]|Inrush mode|The reported mode of each inrush board.<br>Values: 0 = unknown, 1 = inrush, 2 = running.<br>Indexes: 0 = inrush 1, 1 = inrush 2, and so on.|
|[1875]|Rectifier DC volt.|Shows the DC voltage measurement from the rectifier module.|
|[1876]|Mains voltage2|Shows the mains voltage measurement.|
|||Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[1877]|Mains frequency2|Shows the mains frequency measurement.|
|||Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[1878]|Mains imbalance2|Shows the maximum measured imbalance for the 3 mains line-to-<br>line measurements.|
|||Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[1879]|Rectifier DC volt.2|Shows the DC voltage measurement from the rectifier module.<br>Indexes: 0 = inrush1 average, 1 = inrush2 average, 4 = inrush1 L1,<br>5 = inrush2 L1, 8 = inrush1 L2, and so on.|
|[2117]|Ext. 1 reference [Unit]||
|[2118]|Ext. 1 feedback [Unit]||
|[2119]|Ext. 1 output [%]||
|[2137]|Ext. 2 reference [Unit]||
|[2138]|Ext. 2 feedback [Unit]||
|[2139]|Ext. 2 output [%]||
|[2157]|Ext. 3 reference [Unit]||
|[2158]|Ext. 3 feedback [Unit]||
|[2159]|Ext. 3 output [%]||
|[2230]|No-flow power||
|[2316]|Maintenance text|Shows customized messages for maintenance item and action.|

<span id="page-59"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[2580]|Cascade status||
|[2581]|Pump status||
|[2587]|Inverse interlock||
|[2791]|Cascade reference||
|[2792]|% of total capacity||
|[2793]|Cascade option status||
|[2794]|Cascade system status||
|[2795]|Advanced cascade relay output [bin]||
|[2796]|Extended cascade relay output [bin]||
|[2920]|Derag power [kW]||
|[2921]|Derag power [HP]||
|[2965]|Totalized volume||
|[2966]|Actual volume||
|[2969]|Flow||
|[3110]|Bypass status word|Shows the status of the bypass as a hexadecimal value.|
|[3111]|Bypass running hours|Shows the number of hours in which the motor has run in bypass<br>mode. Reset the counter in parameter15-07 Reset Running Hours<br>Counter. The value is saved when the drive is turned off.|
|[3401]|PCD 1 write to MCO||
|[3402]|PCD 2 write to MCO||
|[3403]|PCD 3 write to MCO||
|[3404]|PCD 4 write to MCO||
|[3405]|PCD 5 write to MCO||
|[3406]|PCD 6 write to MCO||
|[3407]|PCD 7 write to MCO||
|[3408]|PCD 8 write to MCO||
|[3409]|PCD 9 write to MCO||
|[3410]|PCD 10 write to MCO||
|[3421]|PCD 1 read from MCO||
|[3422]|PCD 2 read from MCO||
|[3423]|PCD 3 read from MCO||
|[3424]|PCD 4 read from MCO||
|[3425]|PCD 5 read from MCO||
|[3426]|PCD 6 read from MCO||
|[3427]|PCD 7 read from MCO||
|[3428]|PCD 8 read from MCO||
|[3429]|PCD 9 read from MCO||

![](../_img/p0059-02.png){width=702px}

<span id="page-60"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3430]|PCD 10 read from MCO||
|[4521]|Status||
|[4522]|Progress||
|[4523]|Baseline result info||
|[4589]|Cavitation [%]||
|[4590]|Stator [%]||
|[4591]|Load [%]||
|[4592]|Sensor 1 [%]||
|[4593]|Sensor 1 [unit]||
|[4594]|Sensor 2 [%]||
|[4595]|Sensor 2 [unit]||
|[4596]|Sensor 3 [%]||
|[4597]|Sensor 3 [unit]||
|[4598]|Sensor 4 [%]||
|[4599]|Sensor 4 [unit]||
|[4901]|Autonomous status||
|[4902]|Autonomous capacitance value||
|[4911]|Baseline status||
|[4916]|Baseline progress||

## 0-21 Display Line 1.2 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, center position.

## 0-22 Display Line 1.3 Small

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 1, right position.

## 0-23 Display Line 2 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 2.

## 0-24 Display Line 3 Large

The options are the same as those listed for parameter 0-20 Display Line 1.1 Small. Select a variable to show in line 3.

## 0-25 My Personal Menu

|**Default value:**|Size related|**Parameter type:**|Array [50]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Define up to 50 parameters to appear in the _Q1 Personal Menu_ , accessible via the [ _Quick Menu_ ] key on the LCP. The parameters are shown in the _Q1 Personal Menu_ in the order they are programmed into this array parameter. Delete parameters by setting the value to 0000. For example, this can be used to provide quick, simple access to just 1 or up to 50 parameters, which require changing on a regular basis (for example, for plant maintenance reasons) or by an OEM to enable simple commissioning of their equipment.

<span id="page-61"></span>

## 5.2.5 0-3* LCP Custom Readout

It is possible to customize the display elements for various purposes:

- Custom readout. Value proportional to speed (linear, squared, or cubed depending on the unit selected in parameter 0-30 Custom Readout Unit.

- Display text. Text string stored in a parameter.

## Custom readout

The calculated value to be shown is based on the settings in:

- Parameter 0-30 Custom Readout Unit.

- Parameter 0-31 Custom Readout Min Value (linear only).

- Parameter 0-32 Custom Readout Max Value.

- Parameter 4-13 Motor Speed High Limit [RPM].

- Parameter 4-14 Motor Speed High Limit [Hz].

- Actual speed.

![](../_img/p0061-13.png){width=682px}

**Figure 28: Custom Readout**

The relation depends on the type of unit selected in parameter 0-30 Custom Readout Unit.

**Table 13: Speed Relations for Different Unit Types**

|**Unit type**|**Speed relation**|
|---|---|
|Dimensionless||
|Speed||
|Flow, volume||
|Flow, mass|Linear|
|Velocity||
|Length||
|Temperature||
|Pressure|Quadratic|
|Power|Cubic|

<span id="page-62"></span>

## 0-30 Custom Readout Unit

|**Default value:**|[1] %|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

It is possible to program a value to be shown in the display of the LCP. The value has a linear, squared, or cubed relation to speed. This relation depends on the unit selected (see _table Speed Relations for Different Unit Types_ ). The actual calculated value can be read in parameter 16-09 Custom Readout, and/or shown in the display by selecting [16-09] Custom Readout in parameter 0-20 Display Line 1.1 Small to parameter 0-24 Display Line 3 Large.

- **Option Name Description** [0] None [1]* % [5] PPM [10] 1/min [11] RPM [12] Pulse/s [20] l/s [21] l/min [22] l/h [23] m<sup>3</sup> /s [24] m<sup>3</sup> /min [25] m<sup>3</sup> /h [30] kg/s [31] kg/min [32] kg/h [33] t/min [34] t/h [40] m/s [41] m/min [45] m [60] °C [70] mbar [71] bar [72] Pa [73] kPa [74] m WG [75] mm Hg [80] kW

![](../_img/p0062-05.png){width=702px}

<span id="page-63"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[120]|GPM||
|[121]|gal/s||
|[122]|gal/min||
|[123]|gal/h||
|[124]|CFM||
|[125]|ft<sup>3</sup>/s||
|[126]|ft<sup>3</sup>/min||
|[127]|ft<sup>3</sup>/h||
|[130]|lb/s||
|[131]|lb/min||
|[132]|lb/h||
|[140]|ft/s||
|[141]|ft/min||
|[145]|ft||
|[160]|°F||
|[170]|psi||
|[171]|lb/in<sup>2</sup>||
|[172]|in WG||
|[173]|ft WG||
|[174]|in Hg||
|[180]|hp||

## 0-31 Min Value of User-defined Readout

|**Default value:**|Size related|**Parameter type:**|Range, -999999.99|
|---|---|---|---|
||||CustomReadoutUnit - 100.00|
||||CustomReadoutUnit|
|**Setup:**|All setup|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter sets the minimum value of the custom-defined readout (occurs at 0 speed). It is only possible to set different from 0 when selecting a linear unit in parameter 0-30 Unit for User-defined Readout. For quadratic and cubic units, the minimum value is 0.

## 0-32 Custom Readout Max Value

|**Default value:**|100 CustomReadoutUnit|**Parameter type:**|Range, par. 0-31 -999999.99|
|---|---|---|---|
||||CustomReadoutUnit|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

This parameter sets the maximum value to be shown when the speed of the motor has reached the set value for parameter 4-13 Motor Speed High Limit [RPM] or parameter 4-14 Motor Speed High Limit [Hz] (depends on setting in parameter 0-02 Motor Speed Unit).

<span id="page-64"></span>

## 0-34 System Use Notification Text

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 250|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[240]|**Change during operation:**|True|

Enter a text notifying users about the need for authorization to operate the device and informing about the liability of actions taken.

## Parameter 0-37 Display Text 1

|**Default value:**|0|**Parameter type:**|Range, 0 - 25|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Enter a text which can be viewed in the graphical display by selecting [37] Display Text 1 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-38 Display Text 2

|**Default value:**|0|**Parameter type:**|Range, 0–25|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Enter a text which can be viewed in the graphical display by selecting [38] Display Text 2 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

## 0-39 Display Text 3

|**Default value:**|0|**Parameter type:**|Range, 0–25|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Enter a text which can be viewed in the graphical display by selecting [39] Display Text 3 in

- Parameter 0-20 Display Line 1 Small

- Parameter 0-21 Display Line 1.2 Small

- Parameter 0-22 Display Line 1.3 Small

- Parameter 0-23 Display Line 2 Large

- Parameter 0-24 Display Line 3 Large

<span id="page-65"></span>

## 5.2.6 0-4* LCP Keypad

Enable, disable, and password protect individual keys on the LCP.

## 0-40 [Hand On] Key on LCP

|**Default value:**|[1] Enabled|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled|No effect when [_Hand On_] is pressed. Select[0] Disabledto avoid<br>accidental start of the drive in hand-on mode.|
|[1]*|Enabled|The LCP switches to hand-on mode directly when [Hand On] is<br>pressed.|
|[2]|Password|After pressing [_Hand On_], a password is required. If parameter0-40<br>[Hand on] Key on LCPis included in_My Personal Menu_, define the<br>password in parameter0-65 Personal Menu Password. Otherwise<br>define the password in parameter0-60 Main Menu Password.|
|[3]|Enabled without OFF||
|[4]|Password without OFF||
|[5]|Enabled with OFF||
|[6]|Password with OFF||
|[9]|Enabled, ref=0|When switching to [_Hand On_], the reference is set to 0.|
|**-41 [Off] Key on**<br>**Default value:**|**LCP**<br>[1] Enabled|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled|Avoids accidental stop of the drive.|
|[1]*|Enabled||
|[2]|Password|Avoids unauthorized stop. If parameter0-41 [Off] Key on LCPis<br>included in the Quick Menu, define the password in parameter<br>0-65 Personal Menu Password.|
|**-42 [Auto On] K**<br>**Default value:**|**ey on LCP**<br>[1] Enabled|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

## 0-41 [Off] Key on LCP

## 0-42 [Auto On] Key on LCP

<span id="page-66"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|Avoids accidental stop of the drive in auto-on mode.|
|[1]*|Enabled||
|[2]|Password|Avoids unauthorized start in auto-on mode. If parameter0-42<br>[Auto on] Key on LCPis included in the Quick Menu, define the<br>password in0-65 Personal Menu Password.|
|**0-43 [Reset] Key**|**on LCP**||
|**Default value:**|[1] Enabled|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]|Disabled|No effect when [_Reset_] is pressed. Avoids accidental alarm reset.|
|[1]*|Enabled||
|[2]|Password|Avoids unauthorized start in auto-on mode. If parameter0-43<br>[Reset] Key on LCPis included in the Quick Menu, define the<br>password in parameter0-65 Personal Menu Password.|
|[3]|Enabled without OFF|Resets the drive without setting it in Off mode.|
|[4]|Password without OFF|Resets the drive without setting it in Off mode. A password is<br>required when pressing [_Reset_] (see option[2] Password).|
|[5]|Enable with OFF||
|[6]|Password with OFF||

## 0-44 [Off/Reset] Key on LCP

|**Default value:**|[1] Enabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** This parameter is only available when a VLT® Bypass Option MCB 104 is installed in the drive.

Enable or disable the [ _Off/Reset_ ] key.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|No effect when [_Reset_] is pressed. Avoids accidental alarm reset.|
|[1]*|Enabled||
|[2]|Password|Avoids unauthorized start in auto-on mode. If parameter0-43<br>[Reset] Key on LCPis included in the Quick Menu, define the<br>password in parameter0-65 Personal Menu Password.|
|**-45 [Drive Bypa**<br>**Default value:**|**ss] Key on LCP**<br>[1] Enabled|**Parameter type:**<br>Option|

## 0-45 [Drive Bypass] Key on LCP

<span id="page-67"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint8|**Change during operation:**|True|

**NOTE:** This parameter is only available when a VLT® Bypass Option MCB 114 is installed in the drive.

Press [ _Off_ ] and select [0] Disabled to avoid unintended stop of the drive. Press [ _Off_ ] and select [2] Password to avoid unauthorized bypass of the drive. If parameter 0-45 [Drive Bypass] Key on LCP is included in the Quick Menu, define the password in parameter 0-65 Personal Menu Password.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled|Disables the key.|
|[1]*|Enabled||
|[2]|Password||

## 5.2.7 0-5* Copy/Save

Copy parameters from and to the LCP. Use these parameters for saving and copying setups from 1 drive to another.

## 0-50 LCP Copy

|**Default value:**|[0] No copy|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|

**NOTE:** This parameter cannot be adjusted while the motor is running.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No copy||
|[1]|All to LCP|Copies all parameters in all setups from the drive memory to the<br>LCP memory.|
|[2]|All from LCP|Copies all parameters in all setups from the LCP memory to the<br>drive memory.|
|[3]|Size indep. from LCP|Copy only the parameters that are independent of the motor size.<br>This selection can be used to program several drives with the<br>same function without disturbing motor data.|
|[10]|Delete LCP copy data|Use to delete the copy after the transfer is complete.|
|[11]|Security to LCP|Copy only the_Security Configuration File_to the LCP.|
|[12]|Security from LCP|**NOTE:**This option requires an authorized account with<br>permission to update.|
|||Update the_Security Configuration File_from the LCP.|
|[13]|Security&Params to LCP|Create a backup of the_Security Configuration File_and all<br>application parameters to the LCP.|
|[14]|Security&Params from LCP|Copy the_Security Configuration File_and all application parameters<br>from the LCP.|

![](../_img/p0067-11.png){width=702px}

<span id="page-68"></span>

## 0-51 Set-up Copy

|**Default value:**|[0] No copy|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>False|
|**Option**|**Name**|**Description**|
|[0]*|No copy|No function.|
|[1]|Copy to set-up 1|Copies all parameters in the present programming setup (defined<br>in parameter0-11 Edit Set-up) to set-up 1.|
|[2]|Copy to set-up 2|Copies all parameters in the present programming setup (defined<br>in parameter0-11 Edit Set-up) to set-up 2.|
|[3]|Copy to set-up 3|Copies all parameters in the present programming setup (defined<br>in parameter0-11 Edit Set-up) to set-up 3.|
|[4]|Copy to set-up 4|Copies all parameters in the present programming setup (defined<br>in parameter0-11 Edit Set-up) to set-up 4.|
|[9]|Copy to all|Copies the parameters in the present setup to each of the setups 1<br>to 4.|

## 5.2.8 0-6* Password

## 0-60 Main Menu Password

|**Default value:**|100|**Parameter type:**|Range, -9999 - 9999|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation**|True|

Define the password for access to the Main Menu via the [ _Main Menu_ ] key. If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored.

## 0-61 Access to Main Menu w/o Password

|**Default value:**|[0] Full access|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|1 setup|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Full access|Disables password defined in parameter0-60 Main Menu<br>Password.|
|[1]|LCP: Read only|Prevent unauthorized editing of Main Menu parameters.|
|[2]|LCP: No access|Prevent unauthorized viewing and editing of Main Menu<br>parameters.|
|[3]|Bus: Read only|Read-only functions for parameters on fieldbus and/or FC<br>standard bus.|
|[4]|Bus: No access|No access to parameters is allowed via fieldbus and/or FC<br>standard bus.|

<span id="page-69"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[5]|All: Read only|Read-only function for parameters on LCP, fieldbus, or FC standard<br>bus.|
|[6]|All: No access|No access from LCP, fieldbus, or FC standard bus is allowed.|
|**-65 Personal Me**<br>**Default value:**|**nu Password**<br>200|**Parameter type:**<br>Range, -9999 - 9999|
|**Setup:**|1 setup|**Conversion index:**<br>0|
|**Data type:**|Int16|**Change during operation:**<br>True|

## 0-65 Personal Menu Password

Define the password for access to the Quick Menu via the [ _Quick Menu_ ] key. If parameter 0-66 Access to Personal Menu w/o Password is set to [0] Full access, this parameter is ignored.

## 0-66 Access to Personal Menu w/o Password

|**Default value:**|[0] Full access|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

If parameter 0-61 Access to Main Menu w/o Password is set to [0] Full access, this parameter is ignored.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Full access|Disables password defined in parameter0-65 Personal Menu<br>Password.|
|[1]|LCP: Read only|Prevent unauthorized editing of Quick Menu parameters.|
|[3]|Bus: Read only|Read-only functions for Quick Menu parameters on fieldbus and/<br>or FC standard bus.|
|[5]|All: Read only|Read-only function for Quick Menu parameters on LCP, fieldbus, or<br>FC standard bus.|

## 0-67 Bus Password Access

|**Default value:**|0|**Parameter type:**|Range, 0 - 9999|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Use this parameter to unlock the drive via fieldbus or VLT® Motion Control Tool MCT 10.

When a valid password is entered, the drives is unlocked for 30 minutes.

## 5.2.9 0-7* Clock Settings

Set the time and date of the internal clock. The internal clock can be used for functions such as:

- Timed actions

- Energy log

- Trend analysis

- Date/time stamps on alarms

- Logged data

<span id="page-70"></span>

### l Preventive maintenance

It is possible to program the clock for daylight saving time/summertime, weekly working days/non-working days including 20 exceptions, for example, holidays. Although the clock settings can be set via the LCP, they can also be set along with timed actions and preventive maintenance functions using the VLT Motion Control Tool MCT 10.

**NOTE:** The drive has no back-up of the clock function and the set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. If no module with back-up is installed, only use the clock function if the drive is integrated into the BMS using serial communications, with the BMS maintaining synchronization of control equipment clock times. In parameter 0-79 Clock Fault, it is possible to program the occurrence of a warning if the clock has not been set properly, for example, after a power-down.

**NOTE:** If mounting VLT® Analog I/O Option MCB 109, a battery backup of the date and time is included.

## 0-70 Date and Time

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Sets the date and time of the internal clock. The format to be used is set in parameter 0-71 Date Format and parameter 0-72 Time Format. When using the VLT® Real-time Clock MCB 117 option, the time is synchronized at 15:00 every day.

## 0-71 Date Format

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0070-10.png){width=362px}

Select the date format to be used in the LCP.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|YYYY-MM-DD||
|[1]|DD-MM-YYYY||
|[2]|MM/DD/YYYY||

![](../_img/p0070-13.png){width=362px}

## 0-72 Time Format

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]|24 h|||
|[1]|12 h|||

<span id="page-71"></span>

## 0-73 Time Zone Offset

|**Default value:**|0 min|**Parameter type:**|Range, -780...780 min|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|70|
|**Data type:**|Int16|**Change during operation:**|False|

Enter the time zone offset relative to UTC. This parameter is required for the automatic daylight saving time adjustment.

## 0-74 DST/Summertime

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select how to handle daylight saving time/summer time. For manual setting of DST/summer time, enter the start date and end date in parameter 0-76 DST/Summertime Start and parameter 0-77 DST/Summertime End.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off||
|[2]|Manual||

![](../_img/p0071-08.png){width=362px}

## 0-75 Last Power Off Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [5]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

This parameter stores the last 5 drive power-off timestamps. Index [0] is the latest power-off time, and index [4] is the oldest.

## 0-76 DST/Summertime Start

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Sets the date and time when DST/summer time starts. The date is programmed in the format selected in parameter 0-71 Date Format.

## 0-77 DST/Summertime End

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|1 setup|**Data type:**|TimeOfDay|
|**Change during**<br>**operation:**|True|||

Sets the date and time when DST/summer time ends. The date is programmed in the format selected in parameter 0-71 Date Format.

## 0-79 Clock Fault

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0071-20.png){width=701px}

<span id="page-72"></span>

Enables or disables the clock warning when the clock has not been set, or has been reset due to a power-down and no backup is installed.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Disabled||
|[1]|Enabled||

![](../_img/p0072-03.png){width=362px}

## 0-81 Working Days

|**Default value:**|–|**Parameter type:**|Option, Array [7]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Array with 7 elements [0]–[6] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Set for each weekday if it is a working day or a non-working day. The first element of the array is Monday. The working days are used for timed actions.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No||
|[1]|Yes||

![](../_img/p0072-08.png){width=362px}

## 0-82 Additional Working Days

|**Default value:**|Size related|**Parameter type:**|Array [5]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Array with 5 elements [0]–[4] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Defines dates for additional working days that would normally be non-working days according to parameter 0-81 Working Days.

## 0-83 Additional Non-working Days

|**Default value:**|Size related|**Parameter type:**|Array [15]|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

Array with 15 elements [0]–[14] shown below the parameter number in the display. Press [ _OK_ ] and step between elements with [▲] and [▼]. Defines dates for additional working days that would normally be non-working days according to parameter 0-81 Working Days.

## 0-84 Time for Fieldbus

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Shows the time for fieldbus.

## 0-85 Summer Time Start for Fieldbus

|**Default value:**|0|**Parameter type:**|Array [2]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0072-20.png){width=701px}

<span id="page-73"></span>

|**Parameter type:**<br>hows the summer t<br>**-86 Summer Tim**|Uint32<br>ime start for fieldbus.<br>**e End for Fieldbus**|**Change during operation:**|True|
|---|---|---|---|
|**Default value:**|0|**Parameter type:**|Array [2]|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|
|hows the summer t<br>**-88 Clock Restor**<br>**Default value:**|ime end for fieldbus.<br>**e at Powerup**<br>[0] Disabled|**Parameter type:**|Option|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Disabled|Restoring the time at power-up|is disabled.|
|[1]|Enabled|Restoring the time at power-up<br>be stored at power down. Whe<br>previous time is used. As the pr<br>_98, Clock Fault_is issued and sta<br>again.|is enabled. Date and time will<br>n the drive is powered up, the<br>evious time is incorrect,_warning_<br>ys active until date and time are set|

Shows the summer time start for fieldbus.

## 0-86 Summer Time End for Fieldbus

Shows the summer time end for fieldbus.

## 0-88 Clock Restore at Powerup

## 0-89 Date and Time Readout

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[25]|**Change during operation:**|True|

Shows the current date and time. The date and time is updated continuously. The clock does not begin counting until a setting different from default has been made in parameter 0-70 Date and Time.

## 5.2.10 0-9* Varia

## 0-91 Integrity Check at Power-up

|**Default value:**|[0] No check|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter controls the behavior of the boot time integrity check of installed software. The boot loader checks the integrity of the application firmware before loading and executing, both AOC and DTM. If the integrity check fails for AOC, the boot process is stopped. On the next power-up, the drive will try to execute Testmonitor instead. Testmonitor mode can be used to flash another software. However, if the integrity check also fails for Testmonitor, the control card cannot be recovered on the field and must be replaced.

The integrity of the _Security Configuration File_ (SCF) is always checked on every power-up and on every update of the file. If this parameter is set to [2] Always, the integrity of the SCF is checked before being loaded.

<span id="page-74"></span>

**NOTE:** Make sure that this parameter is set to [0] No check before flashing an older frozen software version that does not support cybersecurity.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No check|There is no boot time integrity check of the firmware. However, a<br>check of the SCF takes place.|
|[1]|After firmware update|The integrity of the firmware is only checked once on the next<br>power-up after a software update.|
|[2]|Always|The integrity of software and the SCF is checked at every power-<br>up. Depending on the size of the software and SCF, the integrity<br>check may delay the start-up time by 2–3 s.|

## 0-92 Checksum (SHA256)

|**Default value:**|0|**Parameter type:**|Readout, Array [5]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[64]|**Change during operation:**|False|

This is a readout parameter for integrity hash values (256-bit value produced by SHA-2 algorithm represented as 64 hexadecimal symbols). Each index shows a calculated hash of an installed application firmware or stored file that is a fundamental corner stone maintaining the integrity and security of the device.

Index values correspond to the following:

- [0] Checksum of the installed Application Oriented Controller (AOC) software.

- [1] Checksum of the _Security Configuration File_ , 0 if the security file is not uploaded to the drive, or it is not in use/invalid.

- [2] 0, reserved.

- [3] Checksum of the installed Testmonitor software.

- [4] Always 0, reserved.

## 0-93 Session Timeout (in Seconds)

|**Default value:**|300 s|**Parameter type:**|Range, 30 - 3000000|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

Set for how many seconds a session of a logged-in user is kept active after a period of inactivity. Inactivity is measured differently for different access ports. For the LCP, a user is defined as inactive if no keys are pressed. Serial or network communication is inactive if no requests are sent to the drive.

## 0-94 Max Login Attempts

|**Default value:**|5|**Parameter type:**|Range, 1 - 255|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-75"></span>

Set the number of failed login attempts that are allowed on a given interface before a rate-limited cool-down is activated on that interface. When an interface is in cool-down for the 1st time, no user sessions can be started on that access port for 30 s. Following authentication failures on the channel will increase the cool-down time geometrically until reaching a sealing limit of approximately 8 minutes. During the cool-down time, all user log-on actions will fail. This is a measure to protect the drive from brute force attacks using the hardware of the unit. To avoid a denial of service attack, a cool-down can be ended prematurely on a given interface if an authorized person logs in on another channel and changes the value of this parameter.

Changing the value of this parameter resets all the cool-down timers for all the interfaces.

The factory setting is 5 failed attempts before cool-down is activated. If the cool-down behavior is not acceptable, set the parameter to a maximum value of 255.

## 0-95 Warning LED Blinking

|**Default value:**|[0] Constant on|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|
|**Option**|**Name**|**Description**||
|[0]*|Constant on|||
|[1]|Blinking|Use[1] Blinkingto identify a dr<br>together.|ive when many drives are mounted|
