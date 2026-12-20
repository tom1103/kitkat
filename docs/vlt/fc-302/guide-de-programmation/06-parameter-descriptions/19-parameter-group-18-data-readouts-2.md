# 6.19 Parameter Group 18- Data Readouts 2

## 6.19.1 18-0* Maintenance Log

NOTE:

The following parameters are only available in FC 302:

- Parameter 18-00 Maintenance Log: Item

- Parameter 18-01 Maintenance Log: Action

- Parameter 18-02 Maintenance Log: Time

- Parameter 18-03 Maintenance Log: Date and Time

This parameter group contains the last 10 preventive maintenance events. Maintenance log 0 is the latest and maintenance log 9 is the oldest. By selecting 1 of the logs and pressing [OK], the maintenance item, action, and time of the occurrence are shown in parameter 18-00 Maintenance Log: Item – parameter 18-03 Maintenance Log: Date and Time.

The alarm log key allows access to both alarm log and maintenance log.

<span id="page-585"></span>

### 18-00 Maintenance Log: Item

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Shows the fault code. See the different maintenance items in parameter 23-10 Maintenance Item.

### 18-01 Maintenance Log: Action

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|False|

Shows the fault code. See the different maintenance actions in parameter 23-11 Maintenance Action.

### 18-02 Maintenance Log: Time

|**Default value:**|0 s|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows when the logged event occurred. Time is measured in s since last power-up.

### 18-03 Maintenance Log: Date and Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

Shows when the logged event occurred.

NOTE: For this parameter to show the time of the logged event, date and time must be programmed in parameter 0-70 Date and Time.

Date format depends on the setting in parameter 0-71 Date Format, while the time format depends on the setting in parameter 0-72 Time Format.

NOTE: The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning in case the clock has not been set properly, for example after a power-down. Incorrect setting of the clock affects the time stamps for the maintenance events.

NOTE: When mounting a VLT® Analog I/O MCB 109 option card, a battery back-up of date and time is included.

### 18-04 Mech Brake Count

|**Default value:**<br>0|**Parameter type:**<br>Readout|
|---|---|

<span id="page-586"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint32|**Change during operation:**|False|

Number of times the mechanical brake has been engaged.

## 6.19.2 18-1* Emergency Mode Log

The emergency log covers operation of emergency mode with start and stop activities and if critical alarms are suppressed during emergency mode. The log contains the 10 latest activations of emergency mode or the alarm number of the critical alarm that was suppressed as this affects the warranty of the drive. Suppressed alarm numbers are stored and can only be reset by a Danfoss service inspection.

### 18-10 Emergency Mode Log: Event

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter contains an array with 10 elements. The number read represents a fault code, which corresponds to a specific alarm. Refer to _Alarm/Warning Code List_ in _chapter Troubleshooting_ .

### 18-11 Emergency Mode Log: Time

|**Default value:**|0 s|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

This parameter shows at which time the logged event occurred. Time is measured in seconds since the drive was started.

### 18-12 Emergency Mode Log: Date and Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

This parameter shows at which date and time the logged event occurred. The date and time rely on the internal clock in parameter group _0-7* Clock Settings_ .

## 6.19.3 18-1* Parameter Log

### 18-13 Parameter Number

|**Default value:**|0 N/A|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the parameter which is most recently changed. Index 0 shows the latest change in the parameter.

### 18-14 Parameter Index

|**Default value:**<br>0 N/A|**Parameter type:**<br>Readout, Array [10]|
|---|---|

<span id="page-587"></span>

|**Setup:**|All setups|**Conversion index:**|–|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|False|

This parameter shows the index of the parameter which was changed.

### 18-15 Change Time

|**Default value:**|Size related|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|TimeOfDay|**Change during operation:**|False|

Shows the date and time stamp when a parameter was most recently changed. It is recommended to set the time and date in the drive to ensure the right time is logged.

### 18-16 Operating Hours

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows operating hours of the drive at the instance when the parameter was changed.

### 18-17 Running Hours

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

Shows running hours of the motor when the parameter is changed.

### 18-18 Value Before Change as Integer

|**Default value:**|0|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|False|

Shows the previous value of the parameter as integer, without scaling or unit conversion. The parameter only shows integer data.

### 18-19 Value Before Change

|**Default value:**|Size related|**Parameter type:**|Readout, Array [10]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|VisStr[30]|**Change during operation:**|False|

Shows the previous value of the parameter with units. Only applicable for integer values.

## 6.19.4 18-2* Motor Readouts

This parameter group contains more references and feedback readouts including Safe Option speeds.

<span id="page-588"></span>

### 18-20 Commanded Position

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X and newer.

Shows the position reference for the position PI controller which is calculated every millisecond by the profile generator. Commanded position in position units as defined in parameter group 17-0* Position Scaling.

### 18-21 Master Position

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X or newer.

Shows the actual master position based on the source selected in parameter 3-16 Reference Resource 2. Master position is converted to follower position units by the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator.

### 18-23 Virtual Master Pos.

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X or newer.

Shows the current virtual master position which is calculated by the virtual master profile generator. Virtual master position in position units as defined in parameter group 17-0* Position Scaling. Virtual master position is converted to follower position units by the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator.

### 18-24 Marker Pos. Offset

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Shows the position difference between master marker and follower marker in position units as defined in parameter group 17-0* Position Scaling. The value is calculated by: Marker Pos. Offset = Master marker position – Follower marker position.

<span id="page-589"></span>

### 18-25 Latched Actual Pos.

|**Default value:**|0 AbsolutePositionUnit|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.8X or newer.

Shows the actual position latched by the latest detected sensor, that is home sensor, touch sensor, or follower marker.

18-26 Actual Velocity [pu/s]

|**Default value:**|0 pu/s|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

NOTE: This parameter is only available in FC 302 with IMC software version 48.8X or newer.

Shows the actual speed in position units per second.

18-27 Safe Opt. Speed

|**Default value:**|0 RPM|**Parameter type:**|Range, -30000 - 30000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|True|

Shows the speed that the drive estimates and sends to the VLT® Safety Option MCB 15X.

Parameter 18-28 Safe Opt. Meas. Speed

|**Default value:**|0 RPM|**Parameter type:**|Range, -30000 - 30000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Int32|**Change during operation:**|True|

Shows the speed measured by the VLT® Safety Option MCB 15X.

18-29 Safe Opt. Speed Error

|**Default value:**|0 RPM|**Parameter type:**|Range, -30000 - 30000 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|In t32|**Change during operation:**|True|

Shows the difference between the speed measured by the VLT® Safety Option MCB 15X and the speed estimated by the drive.

## 6.19.5 18-3* Analog Readouts

Parameters in this group show data related to analog inputs.

<span id="page-590"></span>

18-36 Analog Input X48/2 [mA]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

View the actual current measured at input X48/2.

18-37 Temp. Input X48/4

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

View the actual temperature measured at input X48/4. The temperature unit is based on the selection in parameter 35-00 Term. X48/4 Temperature Unit.

18-38 Temp. Input X48/7

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

View the actual temperature measured at input X48/7. The temperature unit is based on the selection in parameter 35-02 Term. X48/7 Temperature Unit.

### 18-39 Temp. Input X48/10

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

View the actual temperature measured at input X48/10. The temperature unit is based on the selection in parameter 35-04 Term. X48/10 Temperature Unit.

## 6.19.6 18-4* PGIO Data Readouts

NOTE:

The following parameters are only available in FC 302:

- Parameter 18-40 Analog Input X49/1

- Parameter 18-41 Analog Input X49/3

- Parameter 18-42 Analog Input X49/5

- Parameter 18-46 X49 Digital Output [bin]

This parameter group contains parameters for configuring the readout of VLT® Programmable I/O MCB 115.

### 18-40 Analog Input X49/1

|**Default value:**<br>0|**Parameter type:**<br>Readout|
|---|---|

<span id="page-591"></span>

|**Setup:**|All setups|**Conversion index:**|-3|
|---|---|---|---|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value at input X49/1 either as a voltage, current or a temperature value.

### 18-41 Analog Input X49/3

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value at input X49/3 either as a voltage, current, or a temperature value.

### 18-42 Analog Input X49/5

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|False|

View the actual value at input X49/5 either as a voltage, current, or a temperature value.

### 18-43 Analog Input X49/7

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|False|

Shows the actual value at output of terminal X49/7 in V or mA. The value reflects the selection in parameter 36-40 Terminal X49/7 Analog Output.

### 18-44 Analog Input X49/9

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|False|

Shows the actual value at output of terminal X49/9 in V or mA. The value reflects the selection in parameter 36-50 Terminal X49/9 Analog Output.

### 18-45 Analog Input X49/11

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int16|**Change during operation:**|False|

Shows the actual value at output of terminal X49/11 in V or mA. The value reflects the selection in parameter 36-60 Terminal X49/11 Analog Output.

<span id="page-592"></span>

### 18-46 X49 Digital Output [bin]

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|False|

Shows the binary value of all programmable I/O digital outputs.

## 6.19.7 18-4* Last Warning

### 18-47 Last Warning

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows which was the latest warning.

### 18-48 Last Warning Count

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows how many times the last warning has been active.

## 6.19.8 18-5* Active Alarms/Warnings

The parameters in this group show the number of currently active alarms or warnings.

### 18-55 Active Alarm Numbers

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter contains an array of up to 20 alarms that are currently active. The value 0 means no alarm.

### 18-56 Active Warning Numbers

|**Default value:**|0|**Parameter type:**|Readout, Array [20]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter contains an array of up to 20 warnings that are currently active. The value 0 means no warning.

## 6.19.9 18-6* Inputs & Outputs 2

### 18-60 Digital Input 2

|**Default value:**<br>0|**Parameter type:**<br>Readout|
|---|---|

<span id="page-593"></span>

|**Setup:**|All setups|**Conversion index:**|0|
|---|---|---|---|
|**Data type:**|Uint16|**Change during operation:**|False|

Shows the signal states from the active digital inputs.

- 0 = No signal

- 1 = Connected signal

## 6.19.10 18-6* Motor Status 2

### 18-64 Power Based Speed Limit

|**Default value:**|0 RPM|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

When [3] Calculate speed limit is selected as power limit function in parameter 4-80 Power Limit Func. Motor Mode or parameter 4-81 Power Limit Func. Generator Mode, the speed limit is calculated during ramp up based on power limit value and actual torque. This readout shows which speed can be reached with the actual load.

### 18-65 AMA Status

|**Default value:**|[0] AMA not performed|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

This parameter shows the latest AMA execution status.

|**Index**|**Name**|
|---|---|
|[0]*|AMA not performed|
|[1]|AMA running|
|[2]|AMA interrupted|
|[3]|AMA complete|

### 18-66 Actual Switching Frequency

|**Default value:**|0 kHz|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the actual switching frequency value. The value may differ from the value set in parameter 14-01 Switching Frequency due to internal derating.

## 6.19.11 18-6* Diagnosis Readout 2

### 18-67 Alarm Word 4

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|

![](../_img/p0593-19.png){width=720px}

<span id="page-594"></span>

|**Data type:**<br>iew alarm word 4 a<br>8-68 Warning W|Uint32<br>s a hexadecimal value.<br>ord 4|**Change during operation:**|False|
|---|---|---|---|
|**Default value:**|0|**Parameter type:**|Readout|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|False|

View alarm word 4 as a hexadecimal value.

### 18-68 Warning Word 4

View warning word 4 as a hexadecimal value.

## 6.19.12 18-7* Rectifier Status

NOTE: This parameter group is only available in FC 302.

### 18-70 Mains Voltage

|**Default value:**|0 V|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the mains line-to-line voltage.

|**Index**|**Name**|
|---|---|
|[0]|Average|
|[1]|Phase R to S|
|[2]|Phase S to T|
|[3]|Phase T ro R|

### 18-71 Mains Frequency

|**Default value:**|0 Hz|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|True|

Shows the mains frequency.

### 18-72 Mains Imbalance

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the maximum imbalance for the 3 mains line-to-line measurements.

<span id="page-595"></span>

### 18-73 Worst Inrush

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter identifies which active inrush produces the data shown in parameter 18-70 Mains Voltage, parameter 18-71 Mains Frequency, parameter 18-72 Mains Imbalance, and parameter 18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, and so on.

### 18-74 Inrush Mode

|**Default value:**|0|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

This parameter shows the reported mode of each inrush board. The values are:

- 0 = unknown

- 1 = inrush

- 2 = running

|**Index**|**Name**|
|---|---|
|[0]|Inrush1|
|[1]|Inrush2|
|[2]|Inrush3|
|[3]|Inrush4|

### 18-75 Rectifier DC Volt

|**Default value:**|0 V|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

Shows the DC voltage measured on the rectifier module.

### 18-76 Mains Voltage 2

|**Default value:**|0 V|**Parameter type:**|Readout, Array [16]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the mains line-to-line measurements. The values are RMS.

**Index Name** [0] Inrush1 average [1] Inrush2 average [4] Inrush1 L1 [5] Inrush2 L1

<span id="page-596"></span>

|**Index**|**Name**|
|---|---|
|[8]|Inrush1 L2|
|[9]|Inrush2 L2|
|[12?]|Inrush1 L3|
|[13?]|Inrush2 L3|

### 18-77 Mains Frequency 2

|**Default value:**|0 Hz|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

View the mains frequency measurement.

|**Index**|**Name**|
|---|---|
|[0]|Inrush1|
|[1]|Inrush2|
|[2]|Inrush3|
|[3]|Inrush4|

### 18-78 Mains Imbalance 2

|**Default value:**|0%|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the maximum measured imbalance for the 3 mains line-to-line measurements.

|**Index**|**Name**|
|---|---|
|[0]|Inrush1|
|[1]|Inrush2|
|[2]|Inrush3|
|[3]|Inrush4|

### 18-79 Rectifier DC Volt. 2

|**Default value:**|0 V|**Parameter type:**|Readout, Array [4]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint16|**Change during operation:**|True|

View the DC voltage measurement from the rectifier module.

|**Index**|**Name**|
|---|---|
|[0]|Inrush1|
|[1]|Inrush2|

![](../_img/p0596-14.png){width=701px}

<span id="page-597"></span>

|**Index**|**Name**|
|---|---|
|[2]|Inrush3|
|[3]|Inrush4|

## 6.19.13 18-8* General Status

### 18-86 Service Word

|**Default value:**|0|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint32|**Change during operation:**|True|

View the service word configuration from the drive in hex code.

### 18-89 Mode of Operation Display

|**Default value:**|[0] No mode change|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index_**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

NOTE: This parameter is only available with software version 48.8X.

Shows the active mode of operation which is selected in parameter 1-09 Mode of Operation.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No mode change||
|[1]|Profile position mode||
|[2]|Velocity mode (vl)||
|[6]|Homing mode||
|[8]|Cyclic sync position mode||
|[9]|Cyclic sync velocity mode||
|[249]|Gear mode||
|[250]|Cam mode||

## 6.19.14 18-9* PID Readouts

### 18-90 Process PID Error

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

Gives the present error value used by the process PID controller.

<span id="page-598"></span>

### 18-91 Process PID Output

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

Gives the present raw output value from the process PID controller.

### 18-92 Process PID Clamped Output

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

Gives the present output value from the process PID controller after the clamp limits have been observed.

### 18-93 Process PID Gain Scaled Output

|**Default value:**|0%|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Int16|**Change during operation:**|False|

Gives the present output value from the process PID controller after the clamp limits have been observed, and the resulting value has been gain scaled.

18-98 Expected Time to Ramp Down

|**Default value:**|0.00 s|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

View the time it takes to ramp down to zero speed based on the ramp settings.

### 18-99 Speed Torque FF. [Nm]

|**Default value:**|0 Nm|**Parameter type:**|Readout|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int32|**Change during operation:**|True|

Readout of the total command torque feed forward [Nm]. The parameter shows the sum of parameter 16-88 Fieldbus Torque FF and parameter 1-69 Maximum Inertia x parameter 7-08 Speed PID Feed Forward Factor.

<span id="page-599"></span>

![](../_img/p0599-01.png){width=682px}

**Figure 96: Torque Feed Forward Diagram**
