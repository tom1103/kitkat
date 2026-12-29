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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the fault code. See the different maintenance items in parameter 23-10 Maintenance Item.

### 18-01 Maintenance Log: Action

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the fault code. See the different maintenance actions in parameter 23-11 Maintenance Action.

### 18-02 Maintenance Log: Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows when the logged event occurred. Time is measured in s since last power-up.

### 18-03 Maintenance Log: Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows when the logged event occurred.

NOTE: For this parameter to show the time of the logged event, date and time must be programmed in parameter 0-70 Date and Time.

Date format depends on the setting in parameter 0-71 Date Format, while the time format depends on the setting in parameter 0-72 Time Format.

NOTE: The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning in case the clock has not been set properly, for example after a power-down. Incorrect setting of the clock affects the time stamps for the maintenance events.

NOTE: When mounting a VLT® Analog I/O MCB 109 option card, a battery back-up of date and time is included.

### 18-04 Mech Brake Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
</table>
</div>

<span id="page-586"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Number of times the mechanical brake has been engaged.

## 6.19.2 18-1* Emergency Mode Log

The emergency log covers operation of emergency mode with start and stop activities and if critical alarms are suppressed during emergency mode. The log contains the 10 latest activations of emergency mode or the alarm number of the critical alarm that was suppressed as this affects the warranty of the drive. Suppressed alarm numbers are stored and can only be reset by a Danfoss service inspection.

### 18-10 Emergency Mode Log: Event

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter contains an array with 10 elements. The number read represents a fault code, which corresponds to a specific alarm. Refer to _Alarm/Warning Code List_ in _chapter Troubleshooting_ .

### 18-11 Emergency Mode Log: Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows at which time the logged event occurred. Time is measured in seconds since the drive was started.

### 18-12 Emergency Mode Log: Date and Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows at which date and time the logged event occurred. The date and time rely on the internal clock in parameter group _0-7* Clock Settings_ .

## 6.19.3 18-1* Parameter Log

### 18-13 Parameter Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 N/A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the parameter which is most recently changed. Index 0 shows the latest change in the parameter.

### 18-14 Parameter Index

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 N/A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
</table>
</div>

<span id="page-587"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows the index of the parameter which was changed.

### 18-15 Change Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimeOfDay</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the date and time stamp when a parameter was most recently changed. It is recommended to set the time and date in the drive to ensure the right time is logged.

### 18-16 Operating Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows operating hours of the drive at the instance when the parameter was changed.

### 18-17 Running Hours

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows running hours of the motor when the parameter is changed.

### 18-18 Value Before Change as Integer

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the previous value of the parameter as integer, without scaling or unit conversion. The parameter only shows integer data.

### 18-19 Value Before Change

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>VisStr[30]</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the previous value of the parameter with units. Only applicable for integer values.

## 6.19.4 18-2* Motor Readouts

This parameter group contains more references and feedback readouts including Safe Option speeds.

<span id="page-588"></span>

### 18-20 Commanded Position

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X and newer.

Shows the position reference for the position PI controller which is calculated every millisecond by the profile generator. Commanded position in position units as defined in parameter group 17-0* Position Scaling.

### 18-21 Master Position

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X or newer.

Shows the actual master position based on the source selected in parameter 3-16 Reference Resource 2. Master position is converted to follower position units by the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator.

### 18-23 Virtual Master Pos.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.4X or newer.

Shows the current virtual master position which is calculated by the virtual master profile generator. Virtual master position in position units as defined in parameter group 17-0* Position Scaling. Virtual master position is converted to follower position units by the master scale set in parameter 3-22 Master Scale Numerator and parameter 3-23 Master Scale Denominator.

### 18-24 Marker Pos. Offset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the position difference between master marker and follower marker in position units as defined in parameter group 17-0* Position Scaling. The value is calculated by: Marker Pos. Offset = Master marker position – Follower marker position.

<span id="page-589"></span>

### 18-25 Latched Actual Pos.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 AbsolutePositionUnit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.8X or newer.

Shows the actual position latched by the latest detected sensor, that is home sensor, touch sensor, or follower marker.

18-26 Actual Velocity [pu/s]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 pu/s</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available in FC 302 with IMC software version 48.8X or newer.

Shows the actual speed in position units per second.

18-27 Safe Opt. Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Range, -30000 - 30000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed that the drive estimates and sends to the VLT® Safety Option MCB 15X.

Parameter 18-28 Safe Opt. Meas. Speed

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Range, -30000 - 30000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the speed measured by the VLT® Safety Option MCB 15X.

18-29 Safe Opt. Speed Error

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Range, -30000 - 30000 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the difference between the speed measured by the VLT® Safety Option MCB 15X and the speed estimated by the drive.

## 6.19.5 18-3* Analog Readouts

Parameters in this group show data related to analog inputs.

<span id="page-590"></span>

18-36 Analog Input X48/2 [mA]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual current measured at input X48/2.

18-37 Temp. Input X48/4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual temperature measured at input X48/4. The temperature unit is based on the selection in parameter 35-00 Term. X48/4 Temperature Unit.

18-38 Temp. Input X48/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual temperature measured at input X48/7. The temperature unit is based on the selection in parameter 35-02 Term. X48/7 Temperature Unit.

### 18-39 Temp. Input X48/10

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
</table>
</div>

<span id="page-591"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual value at input X49/1 either as a voltage, current or a temperature value.

### 18-41 Analog Input X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual value at input X49/3 either as a voltage, current, or a temperature value.

### 18-42 Analog Input X49/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual value at input X49/5 either as a voltage, current, or a temperature value.

### 18-43 Analog Input X49/7

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the actual value at output of terminal X49/7 in V or mA. The value reflects the selection in parameter 36-40 Terminal X49/7 Analog Output.

### 18-44 Analog Input X49/9

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the actual value at output of terminal X49/9 in V or mA. The value reflects the selection in parameter 36-50 Terminal X49/9 Analog Output.

### 18-45 Analog Input X49/11

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the actual value at output of terminal X49/11 in V or mA. The value reflects the selection in parameter 36-60 Terminal X49/11 Analog Output.

<span id="page-592"></span>

### 18-46 X49 Digital Output [bin]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the binary value of all programmable I/O digital outputs.

## 6.19.7 18-4* Last Warning

### 18-47 Last Warning

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows which was the latest warning.

### 18-48 Last Warning Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows how many times the last warning has been active.

## 6.19.8 18-5* Active Alarms/Warnings

The parameters in this group show the number of currently active alarms or warnings.

### 18-55 Active Alarm Numbers

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter contains an array of up to 20 alarms that are currently active. The value 0 means no alarm.

### 18-56 Active Warning Numbers

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [20]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter contains an array of up to 20 warnings that are currently active. The value 0 means no warning.

## 6.19.9 18-6* Inputs & Outputs 2

### 18-60 Digital Input 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
</table>
</div>

<span id="page-593"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the signal states from the active digital inputs.

- 0 = No signal

- 1 = Connected signal

## 6.19.10 18-6* Motor Status 2

### 18-64 Power Based Speed Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 RPM</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

When [3] Calculate speed limit is selected as power limit function in parameter 4-80 Power Limit Func. Motor Mode or parameter 4-81 Power Limit Func. Generator Mode, the speed limit is calculated during ramp up based on power limit value and actual torque. This readout shows which speed can be reached with the actual load.

### 18-65 AMA Status

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] AMA not performed</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the latest AMA execution status.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]*</td><td>AMA not performed</td></tr>
<tr><td>[1]</td><td>AMA running</td></tr>
<tr><td>[2]</td><td>AMA interrupted</td></tr>
<tr><td>[3]</td><td>AMA complete</td></tr>
</table>
</div>

### 18-66 Actual Switching Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 kHz</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual switching frequency value. The value may differ from the value set in parameter 14-01 Switching Frequency due to internal derating.

## 6.19.11 18-6* Diagnosis Readout 2

### 18-67 Alarm Word 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0593-19.png){width=720px}

<span id="page-594"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View alarm word 4 as a hexadecimal value.

### 18-68 Warning Word 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View warning word 4 as a hexadecimal value.

## 6.19.12 18-7* Rectifier Status

NOTE: This parameter group is only available in FC 302.

### 18-70 Mains Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the mains line-to-line voltage.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Average</td></tr>
<tr><td>[1]</td><td>Phase R to S</td></tr>
<tr><td>[2]</td><td>Phase S to T</td></tr>
<tr><td>[3]</td><td>Phase T ro R</td></tr>
</table>
</div>

### 18-71 Mains Frequency

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the mains frequency.

### 18-72 Mains Imbalance

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the maximum imbalance for the 3 mains line-to-line measurements.

<span id="page-595"></span>

### 18-73 Worst Inrush

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter identifies which active inrush produces the data shown in parameter 18-70 Mains Voltage, parameter 18-71 Mains Frequency, parameter 18-72 Mains Imbalance, and parameter 18-75 Rectifier DC Volt. 1 = inrush 1, 2 = inrush 2, and so on.

### 18-74 Inrush Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the reported mode of each inrush board. The values are:

- 0 = unknown

- 1 = inrush

- 2 = running

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Inrush1</td></tr>
<tr><td>[1]</td><td>Inrush2</td></tr>
<tr><td>[2]</td><td>Inrush3</td></tr>
<tr><td>[3]</td><td>Inrush4</td></tr>
</table>
</div>

### 18-75 Rectifier DC Volt

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the DC voltage measured on the rectifier module.

### 18-76 Mains Voltage 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [16]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the mains line-to-line measurements. The values are RMS.

**Index Name** [0] Inrush1 average [1] Inrush2 average [4] Inrush1 L1 [5] Inrush2 L1

<span id="page-596"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[8]</td><td>Inrush1 L2</td></tr>
<tr><td>[9]</td><td>Inrush2 L2</td></tr>
<tr><td>[12?]</td><td>Inrush1 L3</td></tr>
<tr><td>[13?]</td><td>Inrush2 L3</td></tr>
</table>
</div>

### 18-77 Mains Frequency 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Hz</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the mains frequency measurement.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Inrush1</td></tr>
<tr><td>[1]</td><td>Inrush2</td></tr>
<tr><td>[2]</td><td>Inrush3</td></tr>
<tr><td>[3]</td><td>Inrush4</td></tr>
</table>
</div>

### 18-78 Mains Imbalance 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the maximum measured imbalance for the 3 mains line-to-line measurements.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Inrush1</td></tr>
<tr><td>[1]</td><td>Inrush2</td></tr>
<tr><td>[2]</td><td>Inrush3</td></tr>
<tr><td>[3]</td><td>Inrush4</td></tr>
</table>
</div>

### 18-79 Rectifier DC Volt. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the DC voltage measurement from the rectifier module.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Inrush1</td></tr>
<tr><td>[1]</td><td>Inrush2</td></tr>
</table>
</div>

![](../_img/p0596-14.png){width=701px}

<span id="page-597"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[2]</td><td>Inrush3</td></tr>
<tr><td>[3]</td><td>Inrush4</td></tr>
</table>
</div>

## 6.19.13 18-8* General Status

### 18-86 Service Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the service word configuration from the drive in hex code.

### 18-89 Mode of Operation Display

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No mode change</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index_</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter is only available with software version 48.8X.

Shows the active mode of operation which is selected in parameter 1-09 Mode of Operation.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No mode change</td><td></td></tr>
<tr><td>[1]</td><td>Profile position mode</td><td></td></tr>
<tr><td>[2]</td><td>Velocity mode (vl)</td><td></td></tr>
<tr><td>[6]</td><td>Homing mode</td><td></td></tr>
<tr><td>[8]</td><td>Cyclic sync position mode</td><td></td></tr>
<tr><td>[9]</td><td>Cyclic sync velocity mode</td><td></td></tr>
<tr><td>[249]</td><td>Gear mode</td><td></td></tr>
<tr><td>[250]</td><td>Cam mode</td><td></td></tr>
</table>
</div>

## 6.19.14 18-9* PID Readouts

### 18-90 Process PID Error

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Gives the present error value used by the process PID controller.

<span id="page-598"></span>

### 18-91 Process PID Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Gives the present raw output value from the process PID controller.

### 18-92 Process PID Clamped Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Gives the present output value from the process PID controller after the clamp limits have been observed.

### 18-93 Process PID Gain Scaled Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Gives the present output value from the process PID controller after the clamp limits have been observed, and the resulting value has been gain scaled.

18-98 Expected Time to Ramp Down

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.00 s</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the time it takes to ramp down to zero speed based on the ramp settings.

### 18-99 Speed Torque FF. [Nm]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 Nm</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Readout of the total command torque feed forward [Nm]. The parameter shows the sum of parameter 16-88 Fieldbus Torque FF and parameter 1-69 Maximum Inertia x parameter 7-08 Speed PID Feed Forward Factor.

<span id="page-599"></span>

![](../_img/p0599-01.png){width=682px}

**Figure 96: Torque Feed Forward Diagram**
