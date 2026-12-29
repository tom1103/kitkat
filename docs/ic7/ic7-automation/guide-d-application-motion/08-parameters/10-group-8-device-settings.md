# 8.10 Group 8 Device Settings

## 8.10.1 Device Settings Overview

This parameter group contains parameters for customizing and adapting the behavior of the drive and user interface design.

## 8.10.2 Group 8.1 Status

#### P 8.1.1 Date & Time

Shows the current system time and date.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2799</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DATE_AND_TIME</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.1.2 Active NTP Server

Shows the active network time protocol (NTP) server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6230</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

#### P 8.1.3 Last Time Received (NTP)

Shows the last time received from a network time protocol server.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6235</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DATE_AND_TIME</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

<span id="page-362"></span>

## 8.10.3 Group 8.2 Units

#### P 8.2.2 Unit Selection

Select the unit system used.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2801</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>SI (metric units)</td><td>International system of units.</td></tr>
<tr><td>1</td><td>USCS (United States customary units)</td><td>United States customary units.</td></tr>
</table>
</div>

#### P 8.2.3 Speed Unit

Select the speed unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (RPM)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2813</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Hz</td><td>Use Hz as speed unit.</td></tr>
<tr><td>1</td><td>RPM</td><td>Use RPM as speed unit.</td></tr>
</table>
</div>

## 8.10.4 Group 8.3 Control Panel

#### S 8.3.1.1 Language

#### S 8.3.1.2 Brightness & Contrast

#### S 8.3.1.3 Time & Date Settings

General control panel date and time settings.

Set the system time zone, and select the date and time format to be shown on the control panel.

### 8.10.4.1 Group 8.3.2 Status Line

#### P 8.3.2.1 Status Line Left

Select the parameter for the left field in the status line.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>65001 (Actual Output Value)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4332</td><td><strong>Unit:</strong></td><td>–</td></tr>
</table>
</div>

![](../_img/p0362-22.png){width=701px}

<span id="page-363"></span>

|**Data Type:**|UDINT|**Access Type:**<br>Read/Write|
|---|---|---|
|The following are the|selections for the parameter.||
|**Selection Number**|**Selection Name**|**Selection Description**|
|0|None|Nothing selected.|
|65001|Actual Output Value|Shows the actual output value depending on the operation mode.|
|65002|Actual Reference Value|Shows the actual setpoint value depending on the operation<br>mode.|
|9011|Motor Speed|Shows the actual motor speed.|
|9000|Motor Current|Shows the actual motor current.|
|9010|Motor Shaft Speed|Shows the shaft speed in RPM.|
|9009|Motor Torque|Shows the actual motor torque.|
|1708|Relative Motor Torque|Shows the motor torque in % of the nominal motor torque.|
|9005|Motor Voltage|Shows the actual motor voltage.|
|9008|Motor Shaft Power|Shows the actual power at the motor shaft.|
|674|Load Drooping Speed|Shows the load drooping speed.|
|1718|Speed Reference|Shows the speed reference.|
|6151|Final Speed Reference|Shows the value of the speed reference before feeding it to the<br>speed controller.|
|6153|Control Panel Speed Reference|Shows the value of the speed reference given from the control<br>panel.|
|6155|Local Torque Reference|Shows the local torque reference set in the control panel.|
|9007|Feedback Speed|Shows the feedback speed.|
|9044|DC-link Voltage|Shows the actual DC-link voltage.|
|9041|Grid Frequency|Shows the actual grid frequency.|
|9040|Line-To-Line Voltage (RMS)|Shows the average line-to-line voltage (RMS).|
|9048|L1-L2 Line Voltage (RMS)|Shows the L1-L2 line voltage (RMS).|
|9049|L2-L3 Line Voltage (RMS)|Shows the L2-L3 line voltage (RMS).|
|9050|L3-L1 Line Voltage (RMS)|Shows the L3-L1 line voltage (RMS).|
|9047|Grid Voltage Imbalance|Shows the grid voltage imbalance in %. A value greater than 3%<br>may indicate grid problems.|
|729|Actual Position|Shows the actual position in position units.|
|2950|Heat Sink Temperature|Shows the temperature of the power unit heat sink.|
|2952|Control Unit Temperature|Shows the temperature of the control unit.|
|737|Actual Position Error|Shows the position error (difference between actual position and<br>demanded position).|
|741|Position Demanded|Shows the demanded position (output of the profile generator).|
|736|Target Position|Shows the target position in position units.|
|350|Master Position|Shows the actual position of the master in position units.|

![](../_img/p0363-02.png){width=720px}

<span id="page-364"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.2.2 Status Line Right

Select the parameter for the right field in the status line.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>65002 (Actual Reference Value)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4331</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>65001</td><td>Actual Output Value</td><td>Shows the actual output value depending on the operation mode.</td></tr>
<tr><td>65002</td><td>Actual Reference Value</td><td>Shows the actual setpoint value depending on the operation mode.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
</table>
</div>

![](../_img/p0364-07.png){width=701px}

<span id="page-365"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
</table>
</div>

<span id="page-366"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.2.3 Status Line Center

Select the parameter for the center field in the status line.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9008 (Motor Shaft Power)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4333</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>65001</td><td>Actual Output Value</td><td>Shows the actual output value depending on the operation mode.</td></tr>
<tr><td>65002</td><td>Actual Reference Value</td><td>Shows the actual setpoint value depending on the operation mode.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
</table>
</div>

![](../_img/p0366-07.png){width=701px}

<span id="page-367"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
</table>
</div>

<span id="page-368"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

### 8.10.4.2 Group 8.3.3 Status Screen 1

#### P 8.3.3.1 Status Value 1.1

Select the parameter for status value 1.1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>65001 (Actual Output Value)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>300</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>65001</td><td>Actual Output Value</td><td>Shows the actual output value depending on the operation mode.</td></tr>
<tr><td>65002</td><td>Actual Reference Value</td><td>Shows the actual setpoint value depending on the operation mode.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
</table>
</div>

<span id="page-369"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.3.2 Status Value 1.2

Select the parameter for status value 1.2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>301</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-370"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
</table>
</div>

<span id="page-371"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.3.3 Status Value 1.3

Select the parameter for status value 1.3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>302</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
</table>
</div>

![](../_img/p0371-07.png){width=720px}

<span id="page-372"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
</table>
</div>

<span id="page-373"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.3.4 Status Value 1.4

Select the parameter for status value 1.4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>303</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
</table>
</div>

![](../_img/p0373-07.png){width=720px}

<span id="page-374"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.3.5 Status Value 1.5

Select the parameter for status value 1.5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>304</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
</table>
</div>

![](../_img/p0374-07.png){width=701px}

<span id="page-375"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
</table>
</div>

![](../_img/p0375-02.png){width=720px}

<span id="page-376"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

### 8.10.4.3 Group 8.3.4 Status Screen 2

#### P 8.3.4.1 Status Value 2.1

Select the parameter for status value 2.1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9010 (Motor Shaft Speed)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>310</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
</table>
</div>

![](../_img/p0376-08.png){width=701px}

<span id="page-377"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

P 8.3.4.2 Status Value 2.2

<span id="page-378"></span>

Select the parameter for status value 2.2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9009 (Motor Torque)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>311</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
</table>
</div>

![](../_img/p0378-05.png){width=701px}

<span id="page-379"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.4.3 Status Value 2.3

Select the parameter for status value 2.3.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9008 (Motor Shaft Power)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>312</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
</table>
</div>

![](../_img/p0379-07.png){width=720px}

<span id="page-380"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
</table>
</div>

<span id="page-381"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.4.4 Status Value 2.4

Select the parameter for status value 2.4.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>313</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
</table>
</div>

<span id="page-382"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

#### P 8.3.4.5 Status Value 2.5

Select the parameter for status value 2.5.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (None)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>314</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

<span id="page-383"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Speed</td><td>Shows the actual motor speed.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>674</td><td>Load Drooping Speed</td><td>Shows the load drooping speed.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>6155</td><td>Local Torque Reference</td><td>Shows the local torque reference set in the control panel.</td></tr>
<tr><td>9007</td><td>Feedback Speed</td><td>Shows the feedback speed.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>729</td><td>Actual Position</td><td>Shows the actual position in position units.</td></tr>
<tr><td>2950</td><td>Heat Sink Temperature</td><td>Shows the temperature of the power unit heat sink.</td></tr>
<tr><td>2952</td><td>Control Unit Temperature</td><td>Shows the temperature of the control unit.</td></tr>
<tr><td>737</td><td>Actual Position Error</td><td>Shows the position error (difference between actual position and demanded position).</td></tr>
<tr><td>741</td><td>Position Demanded</td><td>Shows the demanded position (output of the profile generator).</td></tr>
<tr><td>736</td><td>Target Position</td><td>Shows the target position in position units.</td></tr>
<tr><td>350</td><td>Master Position</td><td>Shows the actual position of the master in position units.</td></tr>
<tr><td>881</td><td>Touch Probe 1 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 1 event.</td></tr>
<tr><td>882</td><td>Touch Probe 1 Counter</td><td>Shows the number of detected touch probe 1 events since the counter was reset.</td></tr>
<tr><td>894</td><td>Touch Probe 2 Recorded Position</td><td>Shows the recorded actual position at the latest touch probe 2 event.</td></tr>
</table>
</div>

<span id="page-384"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>895</td><td>Touch Probe 2 Counter</td><td>Shows the number of detected touch probe 2 events since the counter was reset.</td></tr>
<tr><td>896</td><td>Touch Probe Distance</td><td>Shows the distance between the events at source B and source A. The value is updated at the event of source B.</td></tr>
<tr><td>897</td><td>Distance Measurement Counter</td><td>Shows a continuous counter which is incremented with each event of a distance calculation. The counter starts from 0 and wraps around when exceeding 65535. The counter is reset to 0 when a source selection is set to Disabled.</td></tr>
<tr><td>9013</td><td>Superimposed Actual Distance</td><td>Shows the actual covered distance of an active superimposed movement. The value is reset a every start of a superimposed movement.</td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

## 8.10.5 Group 8.4 Date & Time

#### P 8.4.1 Time Mode

Select the time mode. Auto enables NTP.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>1 (Auto (NTP))</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6232</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Manual</td><td>Disables NTP.</td></tr>
<tr><td>1</td><td>Auto (NTP)</td><td></td></tr>
</table>
</div>

#### P 8.4.2 Date and Time

Set the actual time and date. The format is YYYY-MM-DD and HH:MM:SS.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2800</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DATE_AND_TIME</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.4.3 NTP Server 1

Set the IPv4 address of the requested NTP server 1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
</table>
</div>

<span id="page-385"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Parameter Number:</strong></td><td>6233</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.4.4 NTP Server 2

Set the IPv4 address of the requested NTP server 2.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>6234</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.4.5 RTC Battery Monitor

Disable the battery flat/low warning when the battery is not present. This monitor is automatically enabled when a battery is mounted. To apply the modified setting, power cycle the drive.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>False</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2812</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td>Disables the function.</td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

## 8.10.6 Logic (Menu Index 8.5)

For more information on the MyDrive Insight Logic feature, see <u>[MyDrive Insight Logic Feature Application Guide.](https://assets.danfoss.com/documents/latest/516135/AB488939801871en-000301.pdf)</u>

### 8.10.6.1 Status (Menu Index 8.5.1)

#### P 8.5.1.1 Logic Speed Reference

Shows Logic speed reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21110</td><td><strong>Unit:</strong></td><td>Hz</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.5.1.2 Logic Torque Reference

Shows Logic torque reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21111</td><td><strong>Unit:</strong></td><td>%</td></tr>
<tr><td><strong>Data Type:</strong></td><td>REAL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.5.1.4 Logic Position Reference

Shows Logic position reference.

<span id="page-386"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (-2147483648 — 2147483647)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>21113</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>DINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.10.7 Group 8.6 Preconfigured Parameter Sets

With the preconfigured parameter sets function, a whole set of parameters can be set at once. The function makes it possible, for example, to set all relevant parameters for a motor to the motor manufacturer's specification for best performance. The parameters are set automatically when the relevant selection is selected for the preconfiguration parameter, in parameter group 8.6 Preconfigured Parameter Sets.

If the parameters were set unintentionally, or the settings must be reverted, they can be reset to the factory defaults.

#### P 8.6.1 OGD Selection

Selects a predefined parameter set for the different One Gear Drive motors. The drive is set up according to the specifications of the motor manufacturer to get the best performance.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>404</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Conditional Write</td></tr>
</table>
</div>

## 8.10.8 Group 8.7 Asset Management

#### P 8.7.1 Asset Name

Define a name for this specific asset. If this is empty, the application name is used.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5892</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.7.2 Asset Location

Specify the location of the drive to help identify it.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5889</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.7.3 Asset ID

Assign a unique ID to the drive to help identify it in a larger network.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>\*</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5891</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

#### P 8.7.4 Contact

Specify the contacts for this asset. Can be a name together with information on how to contact this person.

<span id="page-387"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5890</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
