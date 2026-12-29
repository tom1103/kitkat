# 5.18 Parameter Group 18- Data Readouts 2

## 5.18.1 18-0* Maintenance Log

This group contains the last 10 preventive maintenance events. Maintenance log 0 is the latest and maintenance log 9 is the oldest.

By selecting 1 of the logs and pressing [ _OK_ ], the maintenance item, action, and time of the occurrence are shown in parameter 18-0 Maintenance Log: Item  to parameter 18-03 Maintenance Log: Date and Time.

The alarm log key allows access to both alarm log and maintenance log.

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

**NOTE:** For this parameter to show the time of the logged event, date and time must be programmed in parameter 0-70 Date and Time.

<span id="page-408"></span>

Date format depends on the setting in parameter 0-71 Date Format, while the time format depends on the setting in parameter 0-72 Time Format.

**NOTE:** The drive has no back-up of the clock function. The set date/time resets to default (2000-01-01 00:00) after a power-down unless a real-time clock module with back-up is installed. In parameter 0-79 Clock Fault, it is possible to program a warning in case the clock has not been set properly, for example after a power-down. Incorrect setting of the clock affects the time stamps for the maintenance events.

**NOTE:** When mounting a VLT® Analog I/O MCB 109 option card, a battery back-up of date and time is included.

## 5.18.2 18-1* Emergency Mode Log

The log covers the latest 10 faults which have been suppressed by the emergency mode function. See parameter group 24-0* Emergency Mode. The log can be viewed either via the following parameters or by pressing [Alarm Log] on the LCP and selecting _Emergency mode log_ . It is not possible to reset the emergency mode log.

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

## 5.18.3 18-1* Parameter Log

### 18-13 Parameter Number

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 N/A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

<span id="page-409"></span>

Shows the parameter which is most recently changed. Index 0 shows the latest change in the parameter.

### 18-14 Parameter Index

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 N/A</td><td><strong>Parameter type:</strong></td><td>Readout, Array [10]</td></tr>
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

<span id="page-410"></span>

## 5.18.4 18-3* Analog Readouts

### 18-30 Analog Input X42/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the value of the signal applied to terminal X42/1 on the analog I/O card. The units of the value shown in the LCP correspond to the mode selected in parameter 26-00 Terminal X42/1 Mode.

### 18-31 Analog Input X42/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the value of the signal applied to terminal X42/3 on the analog I/O card. The units of the value shown in the LCP correspond to the mode selected in parameter 26-01 Terminal X42/3 Mode.

### 18-32 Analog Input X42/5

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the value of the signal applied to terminal X42/5 on the analog I/O card. The units of the value shown in the LCP correspond to the mode selected in parameter 26-02 Terminal X42/5 Mode.

### 18-33 Analog Input X42/7 [V]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the value of the signal applied to terminal X42/7 on the analog I/O card. The value shown reflects the selection in parameter 26-40 Terminal X42/7 Output.

### 18-34 Analog Input X42/9 [V]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Readout of the value of the signal applied to terminal X42/9 on the analog I/O card. The value reflects the selection in parameter 26-50 Terminal X42/9 Output.

### 18-35 Analog Input X42/11 [V]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

![](../_img/p0410-19.png){width=701px}

<span id="page-411"></span>

Readout of the value of the signal applied to terminal X42/11 on the analog I/O card. The value shown reflects the selection in parameter 26-60 Terminal X42/11 Output.

### 18-36 Analog Input X48/2 [mA]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual current measured at input X48/2.

### 18-37 Temp. Input X48/4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the actual temperature measured at input X48/4. The temperature unit is based on the selection in parameter 35-00 Term. X48/4 Temperature Unit.

### 18-38 Temp. Input X48/7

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

## 5.18.5 18-4* PGIO Data Readouts

Parameters for configuring the readout of VLT® Programmable I/O MCB 115.

### 18-40 Analog Input X49/1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

View the actual value at input X49/1 either as a voltage, current or a temperature value.

### 18-41 Analog Input X49/3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
</table>
</div>

<span id="page-412"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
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

### 18-46 X49 Digital Output [bin]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

Shows the binary value of all programmable I/O digital outputs.

<span id="page-413"></span>

## 5.18.6 18-4* Last Warning

### 18-47 Last Warning

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows the last warning.

### 18-48 Last Warning Count

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter shows how many times the last warning has been active.

## 5.18.7 18-5* Ref. & Feedb.

Parameters in this group report the reference and feedback inputs.

### 18-50 Sensorless Readout [Unit]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 SensorlessUnit</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>False</td></tr>
</table>
</div>

This parameter shows a readout of the pressure or flow based on the sensorless calculations. This value is not used for control and will only be updated if sensorless data supports both flow and pressure.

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

## 5.18.8 18-6* Inputs & Outputs 2

### 18-60 Digital Input 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
</table>
</div>

![](../_img/p0413-22.png){width=701px}

<span id="page-414"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Shows the signal states from the active digital inputs.

- 0 = No signal

- 1 = Connected signal

## 5.18.9 18-6* Motor Status 2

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

## 5.18.10 18-6* Diagnosis Readout 2

### 18-67 Alarm Word 4

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Readout</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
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

<span id="page-415"></span>

## 5.18.11 18-7* Rectifier Status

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

![](../_img/p0415-06.png){width=532px}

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

<span id="page-416"></span>

l 2 = running

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Inrush1</td></tr>
<tr><td>[1]</td><td>Inrush2</td></tr>
<tr><td>[2]</td><td>Inrush3</td></tr>
<tr><td>[3]</td><td>Inrush4</td></tr>
</table>
</div>

![](../_img/p0416-03.png){width=532px}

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

- **Index Name** [0] Inrush1 average [1] Inrush2 average [4] Inrush1 L1 [5] Inrush2 L1 [8] Inrush1 L2 [9] Inrush2 L2 [12?] Inrush1 L3 [13?] Inrush2 L3

![](../_img/p0416-11.png){width=362px}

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
</table>
</div>

<span id="page-417"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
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

![](../_img/p0417-04.png){width=532px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Inrush1</td></tr>
<tr><td>[1]</td><td>Inrush2</td></tr>
<tr><td>[2]</td><td>Inrush3</td></tr>
<tr><td>[3]</td><td>Inrush4</td></tr>
</table>
</div>

![](../_img/p0417-06.png){width=532px}

### 18-79 Rectifier DC Volt. 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 V</td><td><strong>Parameter type:</strong></td><td>Readout, Array [4]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

View the DC voltage measurement from the rectifier module.

![](../_img/p0417-10.png){width=532px}

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Index</strong></th><th><strong>Name</strong></th></tr>
<tr><td>[0]</td><td>Inrush1</td></tr>
<tr><td>[1]</td><td>Inrush2</td></tr>
<tr><td>[2]</td><td>Inrush3</td></tr>
<tr><td>[3]</td><td>Inrush4</td></tr>
</table>
</div>
