# 6.16 Parameter Group 15- Drive Information

## 6.16.1 15-0* Operating Data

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

#### 15-03 Power Up's

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0520-22.png){width=701px}

<span id="page-521"></span>

|**Data type:**|Uint32|**Change during operation:**|False|
|---|---|---|---|
|iew the number of ti<br>5-04 Over Temp's<br>**Default value:**|mes the drive has been powered up.<br>0|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the number of times the drive has been powered up.

#### 15-04 Over Temp's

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
|[0]*|Do not reset||
|[1]|Reset counter|To reset the running hours counter to 0, select[1] Resetand press<br>[_OK_] (see parameter15-01 Running Hours). This parameter cannot<br>be selected via the serial port, RS-485. Select[0] Do not resetif no<br>reset of the running-hours counter is required.|

<span id="page-522"></span>

## 6.16.2 15-1* Data Log Settings

The data log enables continuous logging of up to 4 data sources (parameter 15-10 Logging Sources) at individual rates (parameter 15-11 Logging Interval). A trigger event (parameter 15-12 Trigger Event) and window (parameter 15-14 Samples Before Trigger) are used to start and stop the logging conditionally.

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
|[1397]|Alert alarm word||
|[1398]|Alert warning word||
|[1399]|Alert status word||
|[1472]|Legacy alarm word||
|[1473]|Legacy warning word||
|[1474]|Leg. ext. status word||
|[1583]|Motor Ud|View the motor voltage on the d-axis. The value is a calculated<br>value used for controlling the motor.|
|[1584]|Motor Uq|View the motor voltage on the q-axis. The value is a calculated<br>value used for controlling the motor.|
|[1585]|Motor Id|View the motor d-axis current measured as a mean value, IRMS.|
|[1586]|Motor Iq|View the motor q-axis current measured as a mean value, IRMS.|
|[1600]|Control word||
|[1601]|Reference [Unit]||
|[1602]|Reference %||
|[1603]|Status word||
|[1606]|Actual position||
|[1607]|Target position||
|||NOTE:This option is only available with software version 48.0X or<br>newer.|
|[1608]|Position error||
|||NOTE:This option is only available with software version 48.0X or<br>newer.|
|[1610]|Power [kW]||
|[1611]|Power [hp]||
|[1612]|Motor voltage||

![](../_img/p0522-07.png){width=701px}

<span id="page-523"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1613]|Frequency||
|[1614]|Motor current||
|[1616]|Torque [Nm]||
|[1617]|Speed [RPM]||
|[1618]|Motor thermal||
|[1620]|Motor angle||
|[1621]|Torque [%] high res.||
|[1622]|Torque [%]||
|[1624]|Calibrated stator resistance||
|[1625]|Torque [Nm] high||
|[1628]|Angle error||
|[1630]|DC link voltage||
|[1632]|Brake energy /s||
|[1633]|Brake energy average||
|[1634]|Heatsink temp.||
|[1635]|Inverter thermal||
|[1644]|Speed error [RPM]||
|[1645]|Motor phase U current||
|[1646]|Motor phase V current||
|[1647]|Motor phase W current||
|[1648]|Speed ref. after ramp [RPM]||
|[1650]|External reference||
|[1651]|Pulse reference||
|[1652]|Feedback[Unit]||
|[1657]|Feedback [RPM]||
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
|[1692]|Warning word||

<span id="page-524"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1694]|Ext. status word||
|[1695]|Ext. status word 2||
|[1697]|Alarm word 3||
|[1698]|Warning word 3||
|[1699]|Ext. status word 3||
|[1766]|SSI status||
|[1767]|Raw inc. quad counter||
|[1768]|Raw abs. pos. low||
|[1769]|Raw abs. pos. high||
|[1820]|Commanded position||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.4X or newer.|
|[1821]|Master position||
|||NOTE:This option is only available in FC 302 with IMC software|
|||version 48.4X or newer.|
|[1823]|Virtual master pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.4X or newer.|
|[1824]|Marker pos. offset||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1825]|Latched actual pos.||
|||NOTE:This option is only available in FC 302 with IMC software<br>version 48.5X or newer.|
|[1827]|Safe opt. est. speed||
|[1828]|Safe opt. meas. speed||
|[1829]|Safe opt. speed error||
|[1840]|Analog input X49/1||
|[1841]|Analog input X49/3||
|[1842]|Analog input X49/5||
|[1843]|Analog out X49/7||
|[1844]|Analog out X49/9||
|[1845]|Analog out X49/11||
|[1846]|X49 digital output [bin]||
|[1860]|Digital input 2||
|[1866]|Actual switching frequency||
|[1867]|Alarm word 4||
|[1868]|Warning word 4||

![](../_img/p0524-02.png){width=701px}

<span id="page-525"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[1889]|Mode of operation display||
|[1899]|Speed PID torque FF. [Nm]||
|[3110]|Bypass status word||
|[3466]|SPI error counter||
|[3470]|MCO alarm word 1||
|[3471]|MCO alarm word 2||
|[4280]|Safe option status||
|[4281]|Safe option status 2||

#### 15-11 Logging Interval

|**Default value:**|Size related|**Parameter type:**|Array [4]|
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

![](../_img/p0525-09.png){width=720px}

<span id="page-526"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|||NOTE:This option is only available in FC 302.|
|[37]|Digital input DI32||
|[38]|Digital input DI33||
|[50]|Comparator 4||
|[51]|Comparator 5||
|[60]|Logic rule 4||
|[61]|Logic rule 5||

### 15-13 Logging Mode

|**Default value:**|[0] Log always|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|2 setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Log always|Select[0] Log alwaysfor continuous logging.|
|[1]|Log once on trigger|Select[1] Log once on triggerto start and stop logging<br>conditionally using parameter15-12 Trigger Eventand parameter<br>15-14 Samples Before Trigger.|

<span id="page-527"></span>

### 15-14 Samples Before Trigger

|**Default value:**|50|**Parameter type:**|Range, 0 - 100|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Before a trigger event, enter the percentage of all samples which should be retained in the log. See also parameter 15-12 Trigger Event and parameter 15-13 Logging Mode.

15-15 Info Message: "Service Log Full"

|**Default value:**|[0] Disabled|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|1 setup|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

See Service log. By enabling this parameter, a text message is shown in the drive when the service log runs full: _Clear logs, Service log full: 28 [M26]_ . The message recommends to clear the log.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Disabled||
|[1]|Enabled|Enable message.|

### 15-17 Service Log Trigger Alarm

|**Default value:**|0|**Parameter type:**|Range, 0=Off - 9999|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter alarm number that triggers the Service Log write to flash. By default Service Log will log motor specific data during motor related alarms. Using Displayline parameters 0-20 Display Line 1.1 Small, 0-21 Display Line 1.2 Small, and 0-22 Display Line 1.3 small with current parameter, the Service Log can be configured for custom data logging events.

### 15-18 Service Log Trigger SLC

|**Default value:**|[0] False|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

The service log can be used for troubleshooting. The SLC operands trigger the service log when an event occurs. The maximum numbers of service logs is 24. To clear the service logs, use parameter 14-22 Operation Mode followed by a power cycle.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|False||
|[18]|Reversing||
|[19]|Warning||
|[22]|Comparator 0||
|[23]|Comparator 1||

![](../_img/p0527-15.png){width=720px}

<span id="page-528"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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
|||NOTE:This option is only available in FC 302.|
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
|[98]|RS flipflop 4||
|[99]|RS flipflop 5||
|[100]|RS flipflop 6||
|[101]|RS flipflop 7||
|[228]|Comparator 6||
|[229]|Comparator 7||

<span id="page-529"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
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

## 6.16.3 Service Log

The service log is a data logger extension (alarm data saved in drive memory and exportable to VLT® Motion Control Tool MCT 10). If certain alarms occur, the system saves a detailed log in 5 s increments.

Service technicians can analyze this information to troubleshoot and optimize the drive.

The drive saves up to 24 service log records in the flash memory. If the RTC (real-time clock) has been set in the drive, all errors and log files are date- and time-stamped.

The relevant service log file can then be analyzed as a scope in MCT 10. Danfoss specifies the channels. All scope functions such as Autoscale and Diagnostics can be used. The HEX ad binary value can be shown, which also helps with the analysis.

**Table 51: Alarms Triggering a Service Log Record**

|**Alarm**|**Alarm log data**|**Parameter**|
|---|---|---|
|1|Time of trip (1 of the values):<br>l<br>Priority RTC (if available).<br>l<br>Priority operating time (if RTC is not<br>available).|0-89 Date and Time Readoutor parameter<br>15-32 Fault Log: Time|
|2|Alarm code|15-30 Fault Log: Error Code|
|3|Frequency|16-13 Frequency|
|4|Speed (RPM)|16-17 Speed [RPM]|
|5|Reference %|16-02 Reference %|
|7|DC-link voltage|16-30 DC Link Voltage|
|9|Motor phase U current|16-45 Motor Phase U Current|
|10|Motor phase V current|16-46 Motor Phase V Current|

<span id="page-530"></span>

**Table 51: Alarms Triggering a Service Log Record -** (continued)

|**Alarm**|**Alarm log data**|**Parameter**|
|---|---|---|
|11|Motor phase W current|16-47 Motor Phase W Current|
|12|Motor phase voltage|16-12 Motor Current|
|15|Control word|16-00 Control Word|
|16|Status word|16-03 Status Word|

Application-dependent trips/alarms such as Safe Torque Off (STO), do not trigger a service log record.

### Sampling rate

There are 2 periods with different sampling rates:

- Slow samples: 20 samples at a rate of 250 ms resulting in 5 s of history before the trip.

- Fast samples: 50 samples at a rate of 5 ms resulting in 250 ms of detailed history before the trip.

NOTE: To enable the real-time clock (RTC) stamp, use the real-time clock module. If real-time clock is not available, the operating time in parameter 15-32 Fault Log: Time is recorded.

**Table 52: Logged Channels**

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

Channels 1–8 are fixed channels with unfiltered signals and cannot be changed. Channels 9–11 are filtered and refer to parameter 0-20 to 0-22, which are reflected in the 3 upper lines in the LCP.

## 6.16.4 Clearing the Service Log

The flash memory stores up to 24 records. To save new logs, clear the service log memory.

Save the service log records using the VLT® Motion Control Tool MCT 10 before clearing the service log.

The service log is stored in EEPROM in the control card and will be erased by initialization, that is when changing the power card. Before changing the power card:

1. Click the Service Log icon to read the service log from the drive.

2. Copy parameters to a project in MCT 10.

<span id="page-531"></span>

3. Save the parameters including the service log in the project.

   - a. When loading the parameters back into the drive, the service log is not included.

4. Clear the service log after a commissioning to remove any alarms that occurred during testing.

#### Procedure

1. Select option [5] Clear Service Log in parameter 14-22 Operation Mode.

2. Power cycle the drive. Clearing the service log extends the power-up time by approximately 1 s.

## 6.16.5 Service Log Indication

Parameter 16-42 Service Log Counter shows the number of service logs stored in the memory.

The drive indicates a full service log memory in 1 of the following ways:

- The LCP shows the message: _Clear logs Service log full: 28 [M26]_ .

- Bit 25 is set high in parameter 16-96 Maintenance Word (0x2000000).

Performing the drive initialization does not clear the service log memory.

## 6.16.6 Alarms that Trigger a Service Log Record

**Table 53: Alarms Triggering a Service Log Record**

|**#**|**Alarm title**|
|---|---|
|4|Mains phase loss|
|5|DC voltage high|
|6|DC voltage low|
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

<span id="page-532"></span>

**Table 53: Alarms Triggering a Service Log Record -** (continued)

|**#**|**Alarm title**|
|---|---|
|45|Earth (ground) fault 2|
|59|Current|

NOTE: If an alarm has 2 states (warning/alarm), it only triggers a service log record when going into the alarm state.

## 6.16.7 15-2* Historic Log

View up to 50 logged data items via the array parameters in this parameter group. Data is logged every time an event occurs (not to be confused with SLC events). Events in this context are defined as a change in 1 of the following areas:

- Digital inputs

- Digital outputs

- Warning word

- Alarm word

- Status word

- Control word

- Extended status word

Events are logged with value and time stamps in ms. The time interval between 2 events depends on how often events occur (maximum once every scan time). Data logging is continuous, but if an alarm occurs, the log is saved and the values can be viewed on the display. This feature is useful, for example, when carrying out a service following a trip. View the historic log contained in this parameter via the serial communication port or via the display.

### 15-20 Historic Log: Event

|**Default value:**|[0] No event|**Parameter type:**|Readout, Array [50]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

View the event type of the logged events.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No event||
|[1]|Digital input||
|[2]|Digital output||
|[3]|Warning word||
|[4]|Alarm word||
|[5]|Status word||
|[6]|Control word||
|[7]|Extended status word||
|[8]|Warning word 2||
|[9]|Alarm word 2||

![](../_img/p0532-18.png){width=701px}

<span id="page-533"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[10]|Extended status word 2||
|[11]|Warning word 3||
|[12]|Alarm word 3||
|[14]|Alarm word 4||
|[15]|Warning word 4||
|[17]|Safe option status||
|[18]|Safe option status 2||

### 15-21 Historic Log: Value

|**Default value:**|0|**Parameter type:**|Readout, Array [50]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the value of the logged event. Interpret the event values as below:

Digital input Decimal value. See parameter 16-60 Digital Input for a description after converting to binary value. Digital output (not monitored in this SW release) Decimal value. See parameter 16-66 Digital Output [bin] for a description after converting to binary value. Warning word Decimal value. See parameter 16-92 Warning Word for a description. Alarm word Decimal value. See parameter 16-90 Alarm Word for a description. Status word Decimal value. See parameter 16-03 Status Word for a description after converting to binary value. Control word Decimal value. See parameter 16-00 Control Word for a description. Extended status word Decimal value. See parameter 16-94 Ext. Status Word for a description.

### 15-22 Historic log: Time

|**Default value:**|0 ms|**Parameter type:**|Readout, Array [50]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Uint32|**Change during operation:**|False|

View the time at which the logged event occurred. Time is measured in ms since drive start. This is an array parameter containing event times 0-49.

### 15-28 kWh Counter Reset Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

![](../_img/p0533-11.png){width=720px}

<span id="page-534"></span>

View the date and time for the last kWh counter reset.

### 15-29 Running Hour Reset Time

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|True|

View the date and time for the last running hour counter reset.

## 6.16.8 15-3* Alarm Log

Parameters in this group are array parameters where up to 10 fault logs can be viewed. 0 is the most recent logged data and 9 is the oldest. Fault codes, values, and time stamps can be viewed for all logged data.

### 15-30 Fault Log: Error Code

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View the fault code and look up its meaning in _chapter Troubleshooting_ .

### 15-31 Fault Log: Value

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View an extra description of the error. This parameter is mostly used with _alarm 38, internal fault_ .

### 15-32 Fault Log: Time

|**Default value:**|0 s|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View the time when the logged event occurred. Time is measured in s from start-up of the drive.

### 15-33 Fault Log: Date and Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

Array parameter; Date & Time 0–9: This parameter shows when the logged event occurred.

### 15-38 Alarm Log: Speed

|**Default value:**|0 RPM|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|

![](../_img/p0534-21.png){width=701px}

<span id="page-535"></span>

|**Data type:**<br>Int32|**Change during operation:**|False|
|---|---|---|

View the actual motor speed value when the logged event occurred.

## 6.16.9 15-4* Drive Identification

NOTE:

The following parameter is only available in FC 302:

l Parameter 15-58 Smart Setup Filename

This parameter group contains parameters with read-only information about the hardware and software configuration of the drive.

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
|**Data type:**|VisStr[20]|**Change during operation:**|False|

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

![](../_img/p0535-22.png){width=720px}

<span id="page-536"></span>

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

### 15-48 LCP ID No

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the LCP ID number.

### 15-49 SW ID Control Card

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the control card software version number.

### 15-50 SW ID Power Card

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[20]|**Change during operation:**|False|

View the power card software version number.

<span id="page-537"></span>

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
|**Data type:**|VisStr[16]|**Change during operation:**|True|

Shows the Smart Setup file name.

### 15-59 Filename

|**Default value:**|Size related|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[16]|**Change during operation:**|False|

Shows the currently used customer-specific initial values (CSIV) file name.

## 6.16.10 15-6* Option Ident.

This read-only parameter group contains information about the hardware and software configuration of the options installed in slots A, B, C0, and C1.

### 15-60 Option Mounted

|**Default value:**|0|**Parameter type:**|Readout, Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

![](../_img/p0537-20.png){width=720px}

<span id="page-538"></span>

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

### 15-70 Option in Slot A

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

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

<span id="page-539"></span>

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

## 6.16.11 15-8* Operating Data II

### 15-80 Fan Running Hours

|**Default value:**<br>0 h<br>**Parameter type:**<br>Readout|
|---|

<span id="page-540"></span>

|**Setup:**|All setups|**Conversion index:**|74|
|---|---|---|---|
|**Data type:**|Uint32|**Change during operation:**|True|

View for how many hours the heat sink fan has run (increments for every hour). The value is saved when the drive is turned off.

### 15-81 Preset Fan Running Hours

|**Default value:**|0 h|**Parameter type:**|Range, 0 - 99999 h|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|74|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the preset fan running hours counter, see parameter 15-80 Fan Running Hours. This parameter cannot be selected via the serial port RS-485.

### 15-83 Motor Ud

|**Default value:**|0.0 V|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the motor voltage on the d-axis. The value is a calculated value used for controlling the motor.

### 15-84 Motor Uq

|**Default value:**|0.0 V|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the motor voltage on the q-axis. The value is a calculated value used for controlling the motor.

### 15-85 Motor Id

|**Default value:**|0.0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the motor d-axis current measured as a mean value, IRMS.

### 15-86 Motor Iq

|**Default value:**|0.0 A|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

View the motor q-axis current measured as a mean value, IRMS.

### 15-87 kWh Counter Hires

|**Default value:**<br>0 kWh|**Parameter type:**<br>Readout|
|---|---|

<span id="page-541"></span>

|**Setup:**|All setups|**Conversion index:**|75|
|---|---|---|---|
|**Data type:**|Uint32|**Change during operation:**|False|

Register the power consumption of the motor as an average value over 1 hour. Reset the counter in parameter 15-06 Reset kWh Counter. The decimal places are reset at power-up.

### 15-89 Configuration Change Counter

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

NOTE: This parameter cannot be adjusted while the motor is running.

## 6.16.12 15-9* Parameter Info

### 15-92 Defined Parameters

|**Default value:**|0|**Parameter typa:**|Readout, Array [2000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View a list of all defined parameters in the drive. The list ends with 0.

### 15-93 Modified Parameters

|**Default value:**|0|**Parameter type:**|Readout, Array [1000]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

View a list of the parameters that have been changed from their default setting. The list ends with 0. Changes may not be visible until up to 30 s after implementation.

### 15-94 Extended Version

|**Default value:**|Size related||**Parameter type:**|Readout, Array [10]|
|---|---|---|---|---|
|**Setup:**|All setups||**Conversion index:**|0|
|**Data type:**|VisStr[65]||**Change during operation:**|True|
|**ID**||**Description**|||
|[0]||Product name|||
|[1]||Application SW|||
|[2]||Motor control SW|||
|[3]||Bootloader|||
|[4]||Testmonitor|||

![](../_img/p0541-15.png){width=720px}

<span id="page-542"></span>

### 15-98 Drive Identification

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[40]|**Change during operation:**|False|

This parameter contains data used by the VLT® Motion Control Tool MCT 10.

### 15-99 Parameter Metadata

|**Default value:**|0|**Parameter type:**|Readout, Array [35]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter contains data used by the VLT® Motion Control Tool MCT 10.
