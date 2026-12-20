# 5.16 Parameter Group 15- Drive Information

## 5.16.1 15-0* Operating Data

#### 15-00 Operating Hours

|**Default value:**|0 h|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|False|

View for how many hours the drive has run. The value is saved when the drive is turned off.

#### 15-01 Running Hours

|**Default value:**|0 h|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|False|

View how many hours the motor has run. Reset the counter in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.

#### 15-02 kWh Counter

|**Default value:**|0 kWh|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|75|
|**Data type:**|Uint32|**Change during operation:**|False|

Register the power consumption of the motor as an average value over 1 hour. Reset the counter in parameter 15-06 Reset kWh Counter.

<span id="page-368"></span>

#### 15-03 Power Up's

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the number of times the drive has been powered up.

#### 15-04 Over Temp's

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the number of drive temperature faults.

#### 15-05 Over Volt's

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the number of drive overvoltage events.

#### 15-06 Reset kWh Counter

|**Default value:**|[0] Do not reset|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>0|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Do not reset|No reset of the kWh counter is required.|
|[1]|Reset counter|Press [_OK_] to reset the kWh counter to 0 (see parameter15-02 kWh<br>Counter). The reset date is stored in parameter15-28 kWh Counter<br>Reset Time.|

#### 15-07 Reset Running Hours Counter

|**Default value:**|[0] Do not reset|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Do not reset|No reset of the running hours and the number of starts counter is<br>required.|
|[1]|Reset counter|To reset the running hours and the number of starts counter to<br>0, select[1] Resetand press [_OK_] (see parameter15-01 Running<br>Hoursand parameter15-08 Number of starts). The reset date is<br>stored in parameter15-29 Running Hour Reset Time.|

<span id="page-369"></span>

#### 15-08 Number of Starts

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the number of times the motor has been started. The counter can be reset in parameter 15-07 Reset Running Hours Counter. The value is saved when the drive is turned off.

## 5.16.2 15-1* Data Log Settings

The data log enables continuous logging of up to 4 data sources (parameter 15-10 Logging Source) at individual rates (parameter 15-11 Logging Interval). A trigger event (parameter 15-12 Trigger Event) and window (parameter 15-14 Samples Before Trigger) are used to start and stop the logging conditionally.

#### 15-10 Logging Source

|**Default value:**|[0] None|**Parameter type:**|Option, Array [4]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|–|
|**Data type:**|Uint16|**Change during operation:**|True|

Select the variables to be logged.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|None||
|[15]|Readout: Actual setup||
|[17]|Active emergency mode setup||
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1600]|Control word||
|[1601]|Reference [Unit]||
|[1602]|Reference [%]||
|[1603]|Status word||
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||
|[1613]|Frequency||
|[1614]|Motor current||
|[1616]|Torque [Nm]||
|[1617]|Speed [RPM]||
|[1618]|Motor thermal||
|[1620]|Motor angle||
|[1622]|Torque [%]||
|[1624]|Calibrated Stator Resistance||

![](../_img/p0369-10.png){width=702px}

<span id="page-370"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1626]|Power filtered [kW]||
|[1627]|Power filtered [hp]||
|[1630]|DC link voltage||
|[1632]|Brake energy /s||
|[1633]|Brake energy average||
|[1634]|Heatsink temp.||
|[1635]|Inverter thermal||
|[1644]|Speed Error [RPM]||
|[1645]|Motor phase U current||
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|External reference||
|[1652]|Feedback [Unit]||
|[1654]|Feedback 1 [Unit]||
|[1655]|Feedback 2 [Unit]||
|[1656]|Feedback 3 [Unit]||
|[1659]|Adjusted setpoint||
|[1660]|Digital input||
|[1662]|Analog input 53||
|[1664]|Analog input 54||
|[1665]|Analog output 42 [mA]||
|[1666]|Digital output [bin]||
|[1675]|Analog in X30/11||
|[1676]|Analog in X30/12||
|[1677]|Analog out X30/8 [mA]||
|[1687]|Bus readout alarm/warning||
|[1689]|Configurable alarm/warning word||
|[1690]|Alarm word||
|[1691]|Alarm word 2||
|[1692]|Warning word||
|[1693]|Warning word 2||
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Ext. status word 3||

![](../_img/p0370-02.png){width=702px}

<span id="page-371"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1830]|Analog input X42/1||
|[1831]|Analog input X42/3||
|[1832]|Analog input X42/5||
|[1833]|Analog out X42/7 [V]||
|[1834]|Analog out X42/9 [V]||
|[1835]|Analog out X42/11 [V]||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog out X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 digital output [bin]||
|[1850]|Sensorless readout [unit]||
|[1860]|Digital input 2||
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||
|[2791]|Cascade reference||
|[3110]|Bypass status word||

![](../_img/p0371-02.png){width=362px}

#### 15-11 Logging Interval

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0, Array [4]|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-3|
|**Data type:**|Time diff wo DateID[4]|**Change during operation:**|True|

Enter the interval in ms between each sampling of the variables to be logged.

#### 15-12 Trigger Event

|**Default value:**|[0] False|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the trigger event. When the trigger event occurs, a window is applied to freeze the log. The log then retains a specified percentage of samples before the occurrence of the trigger event (parameter 15-14 Samples Before Trigger).

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|False||
|[1]|True||
|[2]|Running||

![](../_img/p0371-10.png){width=701px}

<span id="page-372"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[3]|In range||
|[4]|On reference||
|[5]|Torque limit||
|[6]|Current limit||
|[7]|Out of current range||
|[8]|Below I low||
|[9]|Above I high||
|[10]|Out of speed range||
|[11]|Below speed low||
|[12]|Above speed high||
|[13]|Out of feedb. range||
|[14]|Below feedb. low||
|[15]|Above feedb. high||
|[16]|Thermal warning||
|[17]|Mains out of range||
|[18]|Reversing||
|[19]|Warning||
|[20]|Alarm (trip)||
|[21]|Alarm (trip lock)||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[50]|Comparator 4||
|[51]|Comparator 5||
|[60]|Logic rule 4||
|[61]|Logic rule 5||

![](../_img/p0372-02.png){width=701px}

<span id="page-373"></span>

#### 15-13 Logging Mode

|**Default value:**|[0] Log always|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Log always|Select[0] Log alwaysfor continuous logging.|
|[1]|Log once on trigger|Select[1] Log once on triggerto start and stop logging<br>conditionally using parameter15-12 Trigger Eventand parameter<br>15-14 Samples Before Trigger.|

#### 15-14 Samples Before Trigger

|**Default value:**|50|**Parameter type:**|Range, 0 - 100|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Before a trigger event, enter the percentage of all samples which should be retained in the log. See also parameter 15-12 Trigger Event and parameter 15-13 Logging Mode.

#### 15-15 Info Message: "Service Log Full"

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

See Service log. By enabling this parameter, a text message is shown in the drive when the service log runs full: _Clear logs, Service log full: 28 [M26]_ . The message recommends to clear the log.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled|Enable message.|

![](../_img/p0373-10.png){width=362px}

#### 15-17 Service Log Trigger Alarm

|**Default value:**|0|**Parameter type:**|Range, 0=Off - 9999|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter alarm number that triggers the Service Log write to flash. By default Service Log will log motor specific data during motor related alarms. Using Displayline parameters 0-20 Display Line 1.1 Small, 0-21 Display Line 1.2 Small, and 0-22 Display Line 1.3 small with current parameter, the Service Log can be configured for custom data logging events.

#### 15-18 Service Log Trigger SLC

|**Default value:**|[0] False|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../_img/p0373-16.png){width=701px}

<span id="page-374"></span>

The service log can be used for troubleshooting. The SLC operands trigger the service log when an event occurs. The maximum numbers of service logs is 24. To clear the service logs, use parameter 14-22 Operation Mode followed by a power cycle.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|False||
|[18]|Reversing||
|[19]|Warning||
|[22]|Comparator 0||
|[23]|Comparator 1||
|[24]|Comparator 2||
|[25]|Comparator 3||
|[26]|Logic rule 0||
|[27]|Logic rule 1||
|[28]|Logic rule 2||
|[29]|Logic rule 3||
|[30]|SL time-out 0||
|[31]|SL time-out 1||
|[32]|SL time-out 2||
|[33]|Digital input DI18||
|[34]|Digital input DI19||
|[35]|Digital input DI27||
|[36]|Digital input DI29||
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[50]|Comparator 4||
|[51]|Comparator 5||
|[60]|Logic rule 4||
|[61]|Logic rule 5||
|[70]|SL time-out 3||
|[71]|SL time-out 4||
|[72]|SL time-out 5||
|[73]|SL time-out 6||
|[74]|SL time-out 7||
|[90]|ECB drive mode||
|[91]|ECB bypass mode||
|[94]|RS flipflop 0||
|[95]|RS flipflop 1||
|[96]|RS flipflop 2||
|[97]|RS flipflop 3||

![](../_img/p0374-03.png){width=701px}

<span id="page-375"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[98]|RS flipflop 4||
|[99]|RS flipflop 5||
|[100]|RS flipflop 6||
|[101]|RS flipflop 7||
|[228]|Comparator 6||
|[229]|Comparator 7||
|[230]|Comparator 8||
|[231]|Comparator 9||
|[232]|Logic rule 6||
|[233]|Logic rule 7||
|[234]|Logic rule 8||
|[235]|Logic rule 9||
|[236]|SL time-out 8||
|[237]|SL time-out 9||
|[238]|RS flipflop 8||
|[239]|RS flipflop 9||
|[240]|SL digital output A||
|[241]|SL digital output B||
|[242]|SL digital output C||
|[243]|SL digital output D||
|[244]|SL digital output E||
|[245]|SL digital output F||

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

|**Polling**|**Color**|**Name**|
|---|---|---|
|CH 1|Light gray|Frequency|
|CH 2|Dark gray|Speed [RPM]|
|CH 3|Red|Reference [%]|
|CH 4|Orange|DC-link voltage|
|CH 5|Yellow|Motor current|
|CH 6|Khaki|Motor voltage|
|CH 7|Light green|Control word|
|CH 8|Light blue|Status word|
|CH 9|Dark blue|[20] Operating hours|
|CH 10|Purple|[21] Running hours|
|CH 11|Magenta|[22] kWh counter|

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

|**#**|**Alarm title**|
|---|---|
|4|Mains phase loss|
|5|DC voltage high|
|6|DC voltage low|

<span id="page-378"></span>

**Table 44: Alarms Triggering a Service Log Record - (continued)**

|**#**|**Alarm title**|
|---|---|
|7|DC overvolt|
|8|DC undervolt|
|9|Inverter overld.|
|10|Motor ETR over|
|12|Torque limit|
|13|Over current|
|14|Earth (ground) fault|
|16|Short circuit|
|18|Start failed|
|25|Brake resistor|
|26|Brake overload|
|27|Brake IGBT|
|28|Brake check|
|30|U phase loss|
|31|V phase loss|
|32|W phase loss|
|36|Mains failure|
|37|Phase imbalance|
|44|Earth (ground) fault AL44|
|45|Earth (ground) fault 2|
|59|Current|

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

|**Default value:**|0|**Parameter type:**|Readout, Array [50]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

View the event type of the logged events.

|**Index**|**Description**|
|---|---|
|[0]*|No event|
|[1]|Digital input|
|[2]|Digital output|
|[3]|Warning word|
|[4]|Alarm word|
|[5]|Status word|
|[6]|Control word|
|[7]|Extended status word|
|[8]|Warning word 2|
|[9]|Alarm word 2|
|[10]|Extended status word 2|
|[11]|Warning word 3|
|[12]|Alarm word 3|
|[13]|Extended status word 3|
|[14]|Alarm word 4|
|[15]|Warning word 4|

![](../_img/p0379-06.png){width=532px}

### 15-21 Historic Log: Value

|**Default value:**|0|**Parameter type:**|Readout, Array [50]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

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

|**Default value:**|0 ms|**Parameter type:**|Readout, Array [50]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|False|

View the time at which the logged event occurred. Time is measured in ms since drive start. This is an array parameter containing event times 0-49.

### 15-23 Historic Log: Date and Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [50]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

Array parameter; Date & Time 0 – 49. This parameter shows which time the logged event occurred.

## 5.16.9 15-2* Operating Data Log

### 15-28 kWh Counter Reset Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

View the date and time for the last kWh counter reset.

### 15-29 Running Hour Reset Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

View the date and time for the last running hour counter reset.

## 5.16.10 15-3* Alarm Log

Parameters in this group are array parameters where up to 10 fault logs can be viewed. 0 is the most recently logged data and 9 is the oldest. Fault codes, values, and time stamps can be viewed for all logged data.

### 15-30 Alarm Log: Error Code

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0380-22.png){width=701px}

<span id="page-381"></span>

|**Data type:**<br>iew the error code<br>**5-31 Alarm Log:**|Uint16<br>and look up its meaning in6.1.2<br>**Value**|**Change during operation:**<br><br>Alarm/Warning Code List<br>in the chapter_Trouble_|False<br>_shooting_.|
|---|---|---|---|
|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|False|

View the error code and look up its meaning in 6.1.2 <u>Alarm/Warning Code List in the chapter</u> _Troubleshooting_ .

### 15-31 Alarm Log: Value

View an extra description of the error. This parameter is mostly used with _alarm 38, internal fault_ .

### 15-32 Alarm Log: Time

|**Default value:**|0 s|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the time when the logged event occurred. Time is measured in seconds from the start-up of the drive.

### 15-33 Alarm Log: Date and Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

Array parameter; Date & Time [0]–[9]: This parameter shows when the logged event occurred.

### 15-34 Alarm Log: Setpoint

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

This parameter shows the status of the alarm:

l 0 = Alarm inactive

l 1 = Alarm active

### 15-35 Alarm Log: Feedback

|**Default value:**|0 ProcessCtrlUnit|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

This parameter shows at which time the logged event occurred. Time is measured in seconds from the start-up of the drive.

### 15-36 Alarm Log: Current Demand

|**Default value:**|0%|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

<span id="page-382"></span>

View an extra description of an error. This parameter is mostly used in combination with _alarm 38, Internal Fault_ .

### 15-37 Alarm Log: Current Demand

|**Default value:**|[0]|**Parameter type:**|Option, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|False|
|**Option**|**Name**|**Description**||
|[0]*||||
|[1]|%|||
|[5]|PPM|||
|[10]|l/min|||
|[11]|RPM|||
|[12]|Pulse/s|||
|[20]|l/s|||
|[21]|l/min|||
|[22]|l/h|||
|[23]|m<sup>3</sup>/s|||
|[24]|m<sup>3</sup>/min|||
|[25]|m<sup>3</sup>/h|||
|[30]|kg/s|||
|[31]|kg/min|||
|[32]|kg/h|||
|[33]|t/min|||
|[34]|t/h|||
|[40]|m/s|||
|[41]|m/min|||
|[45]|m|||
|[60]|°C|||
|[70]|mbar|||
|[71]|bar|||
|[72]|Pa|||
|[73]|kPa|||
|[74]|m WG|||
|[75]|mm HG|||
|[80]|kW|||
|[120]|GPM|||
|[121]|gal/s|||
|[122]|gal/min|||

<span id="page-383"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|[174]|in HG||
|[180]|HP||

![](../_img/p0383-02.png){width=362px}

### 15-38 Alarm Log: Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual motor speed value when the logged event occurred.

## 5.16.11 15-4* Drive Identification

Parameters containing read-only information about the hardware and software configuration in the drive.

### 15-40 FC Type

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[6]|**Change during operation:**|False|

View the drive type. The readout is identical to the drive power field of the type code definition, characters 1–6.

### 15-41 Power Section

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0383-13.png){width=701px}

<span id="page-384"></span>

|**Data type:**<br>VisStr[20]|**Change during operation:**|False|
|---|---|---|

View the power section. The readout is identical to the drive power field of the type code definition, characters 7–10.

### 15-42 Voltage

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the voltage. The readout is identical to the drive power field of the type code definition, characters 11-12.

### 15-43 Software Version

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[5]|**Change during operation:**|False|

View the combined SW version (or package version) consisting of power SW and control SW.

### 15-44 Ordered Typecode String

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[40]|**Change during operation:**|False|

View the type code string used for reordering the drive in its original configuration.

### 15-45 Actual Typecode String

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[40]|**Change during operation:**|False|

View the actual type code string.

### 15-46 Frequency Converter Ordering No

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[8]|**Change during operation:**|False|

View the 8-digit code number used for reordering the drive in its original configuration. To restore the order number after the power card exchange, see parameter 14-29 Service Code.

### 15-47 Power Card Ordering No

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[8]|**Change during operation:**|False|

View the power card code number.

<span id="page-385"></span>

### 15-48 LCP ID No

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|
|iew the LCP ID nu<br>**5-49 SW ID Cont**<br>**Default value:**|mber.<br>**rol Card**<br>0|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the LCP ID number.

### 15-49 SW ID Control Card

View the control card software version number.

### 15-50 SW ID Power Card

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the power card software version number.

### 15-51 Frequency Converter Serial Number

|**Default value:**|0|**Parameter type:**|Range, 0 - 10|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[10]|**Change during operation:**|False|

View the drive serial number.

### 15-53 Power Card Serial Number

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[19]|**Change during operation:**|False|

View the power card serial number.

### 15-54 Config File Name

|**Default value:**|Size related|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[16]|**Change during operation:**|False|

Shows the special configuration file names.

### 15-58 Smart Setup Filename

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0385-20.png){width=701px}

<span id="page-386"></span>

|**Data type:**<br>hows the Smart Set<br>**5-59 Filename**|VisStr[16]<br>up file name.|**Change during operation:**|True|
|---|---|---|---|
|**Default:**|Size related|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[16]|**Change during operation:**|False|

Shows the Smart Setup file name.

### 15-59 Filename

Shows the currently used customer-specific initial values (CSIV) file name.

## 5.16.12 15-6* Option Ident.

This read-only parameter group contains information about the hardware and software configuration of the options installed in slots A, B, C0, and C1.

### 15-60 Option Mounted

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

View the type of installed option.

### 15-61 Option SW Version

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the installed option software version.

### 15-62 Option Ordering No

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[8]|**Change during operation:**|False|

View the code number for the installed options.

### 15-63 Option Serial No

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[18]|**Change during operation:**|False|

View the installed option serial number.

### 15-64 Application Version

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0386-21.png){width=701px}

<span id="page-387"></span>

|**Data type:**<br>iew application ve<br>**5-70 Option in S**|VisStr[30]<br>rsion that is running in options i<br>**lot A**|**Change during operation:**<br>nstalled in slots A, B, C0, and C1.|False|
|---|---|---|---|
|**Default value:**|0|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

View application version that is running in options installed in slots A, B, C0, and C1.

### 15-70 Option in Slot A

View the type code string for the option installed in slot A and a translation of the type code string. For example, for type code string _AX_ , the translation is _No option_ .

### 15-71 Slot A Option SW Version

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the software version for the option installed in slot A.

### 15-72 Option in Slot B

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

View the type code string for the option installed in slot B and a translation of the type code string. For example, for type code string _BX_ , the translation is _No option_ .

### 15-73 Slot B SW Version

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the software version for the option installed in slot B.

### 15-74 Option in Slot C0/E0

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

View the type code string for the option installed in slot C and a translation of the type code string. For example, for type code string _CXXXX_ , the translation is _No option_ .

### 15-75 Slot C0/E0 Option SW Version

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

![](../_img/p0387-19.png){width=701px}

<span id="page-388"></span>

View the software version for the option installed in slot C.

### 15-76 Option in Slot C1/E1

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

View the type code string for the option installed in slot C1 and a translation of the type code string. For example, for type code string CXXXX, the translation is _No option_ .

### 15-77 Slot C1/E1 Option SW Version

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the software version for the installed option in option slot C.

### 15-80 Fan Running Hours

|**Default value:**|0 h|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|True|

View for how many hours the heat sink fan has run (increments for every hour). The value is saved when the drive is turned off.

### 15-81 Preset Fan Running Hours

|**Default value:**|0 h|**Parameter type:**|Range, 0 - 99999 h|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the preset fan running hours counter, see parameter 15-80 Fan Running Hours. This parameter cannot be selected via the serial port RS-485.

### 15-87 kWh Counter Hires

|**Default value:**|0 kWh|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|75|
|**Data type:**|Uint32|**Change during operation:**|False|

Register the power consumption of the motor as an average value over 1 hour. Reset the counter in parameter 15-06 Reset kWh Counter. The decimal places are reset at power-up.

## 5.16.13 15-9* Parameter Info

### 15-92 Defined Parameters

|**Default value:**|0|**Parameter typa:**|Readout, Array [2000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

<span id="page-389"></span>

View a list of all defined parameters in the drive. The list ends with 0.

### 15-93 Modified Parameters

|**Default value:**|0|**Parameter type:**|Readout, Array [1000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View a list of the parameters that have been changed from their default setting. The list ends with 0. Changes may not be visible until up to 30 s after implementation.

### 15-94 Extended Version

|**Default value:**|Size related|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[65]|**Change during operation:**|True|

View a list of SW build IDs in the drive. In a service case, Hotline can ask for SW build IDs.

### 15-98 Drive Identification

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[53]|**Change during operation:**|False|

This parameter contains data used by the VLT® Motion Control Tool MCT 10.

### 15-99 Parameter Metadata

|**Default value:**|0|**Parameter type:**|Readout, Array [30]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter contains data used by the VLT® Motion Control Tool MCT 10.
