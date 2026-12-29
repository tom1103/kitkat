# Group 8 Device Settings

## Device Settings Overview

This parameter group contains parameters for customizing and adapting the behavior of the drive and user interface design.

## Group 8.1 Status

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

## Group 8.2 Units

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

![](../_img/p0300-21.png){width=701px}

<span id="page-301"></span>

#### P 8.2.3 Speed Unit

Select the speed unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0 (Hz)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>2813</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>USINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Hz</td><td>Use Hz as the speed unit.</td></tr>
<tr><td>1</td><td>RPM</td><td>Use RPM as the speed unit.</td></tr>
</table>
</div>

## Group 8.3 Control Panel

#### S 8.3.1.1 Language

![](../_img/p0301-08.png){width=682px}

**Figure 92: Language Menu**

#### S 8.3.1.2 Brightness & Contrast

![](../_img/p0301-11.png){width=682px}

**Figure 93: Brightness and Contrast Menu**

#### S 8.3.1.3 Time & Date Settings

General control panel date and time settings.

Set the system time zone, and select the date and time format to be shown on the control panel.

<span id="page-302"></span>

![](../_img/p0302-01.png){width=682px}

*Figure 94: Time and Date Menu*

Group 8.3.2 Status Line

#### P 8.3.2.1 Status Line Left

Select the parameter for the left field in the status line.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>65001 (Actual Output Value)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>4332</td><td><strong>Unit:</strong></td><td>–</td></tr>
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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
</table>
</div>

![](../_img/p0302-08.png){width=701px}

<span id="page-303"></span>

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
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
</table>
</div>

#### P 8.3.2.2 Status Line Right

Select the parameter for the right field in the status line.

<span id="page-304"></span>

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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
</table>
</div>

<span id="page-305"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
</table>
</div>

![](../_img/p0305-06.png){width=720px}

<span id="page-306"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
</table>
</div>

<span id="page-307"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
</table>
</div>

### Group 8.3.3 Status Screen 1

P 8.3.3.1 Status Value 1.1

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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
</table>
</div>

![](../_img/p0307-08.png){width=720px}

<span id="page-308"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
</table>
</div>

![](../_img/p0308-02.png){width=701px}

<span id="page-309"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
</table>
</div>

![](../_img/p0309-07.png){width=720px}

<span id="page-310"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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

<span id="page-311"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
</table>
</div>

![](../_img/p0311-02.png){width=720px}

<span id="page-312"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
</table>
</div>

<span id="page-313"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
</table>
</div>

![](../_img/p0313-02.png){width=720px}

<span id="page-314"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
</table>
</div>

<span id="page-315"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
</table>
</div>

### Group 8.3.4 Status Screen 2

#### P 8.3.4.1 Status Value 2.1

Select the parameter for status value 2.1.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>9015 (Output Frequency)</td><td><strong>Parameter Type:</strong></td><td>Selection</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>310</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UDINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
</table>
</div>

![](../_img/p0315-08.png){width=720px}

<span id="page-316"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
</table>
</div>

![](../_img/p0316-02.png){width=701px}

<span id="page-317"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
</table>
</div>

#### P 8.3.4.2 Status Value 2.2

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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
</table>
</div>

<span id="page-318"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
</table>
</div>

<span id="page-319"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
</table>
</div>

<span id="page-320"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
</table>
</div>

![](../_img/p0320-07.png){width=701px}

<span id="page-321"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
</table>
</div>

<span id="page-322"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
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

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>None</td><td>Nothing selected.</td></tr>
<tr><td>9011</td><td>Motor Electrical Speed</td><td>Shows the motor shaft speed in electrical domain.</td></tr>
<tr><td>9000</td><td>Motor Current</td><td>Shows the actual motor current.</td></tr>
<tr><td>9010</td><td>Motor Shaft Speed</td><td>Shows the shaft speed in RPM.</td></tr>
<tr><td>9009</td><td>Motor Torque</td><td>Shows the actual motor torque.</td></tr>
<tr><td>1708</td><td>Relative Motor Torque</td><td>Shows the motor torque in % of the nominal motor torque.</td></tr>
<tr><td>9005</td><td>Motor Voltage</td><td>Shows the actual motor voltage.</td></tr>
<tr><td>9008</td><td>Motor Shaft Power</td><td>Shows the actual power at the motor shaft.</td></tr>
<tr><td>9042</td><td>Motor Shaft Power Filtered</td><td>Shows the filtered power at the motor shaft with a filter time of 1 second.</td></tr>
<tr><td>6075</td><td>Process Controller Output</td><td>Shows the output speed of the process controller, used as the speed reference for the speed controller.</td></tr>
<tr><td>6090</td><td>Process Controller Feedback</td><td>Shows the process controller feedback.</td></tr>
<tr><td>1718</td><td>Speed Reference</td><td>Shows the speed reference.</td></tr>
<tr><td>6092</td><td>Process Controller Setpoint</td><td>Readout of the process controller setpoint.</td></tr>
</table>
</div>

<span id="page-323"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6151</td><td>Final Speed Reference</td><td>Shows the value of the speed reference before feeding it to the speed controller.</td></tr>
<tr><td>6153</td><td>Control Panel Speed Reference</td><td>Shows the value of the speed reference given from the control panel.</td></tr>
<tr><td>9044</td><td>DC-link Voltage</td><td>Shows the actual DC-link voltage.</td></tr>
<tr><td>9041</td><td>Grid Frequency</td><td>Shows the actual grid frequency.</td></tr>
<tr><td>9040</td><td>Line-To-Line Voltage (RMS)</td><td>Shows the average line-to-line voltage (RMS).</td></tr>
<tr><td>9048</td><td>L1-L2 Line Voltage (RMS)</td><td>Shows the L1-L2 line voltage (RMS).</td></tr>
<tr><td>9049</td><td>L2-L3 Line Voltage (RMS)</td><td>Shows the L2-L3 line voltage (RMS).</td></tr>
<tr><td>9050</td><td>L3-L1 Line Voltage (RMS)</td><td>Shows the L3-L1 line voltage (RMS).</td></tr>
<tr><td>9047</td><td>Grid Voltage Imbalance</td><td>Shows the grid voltage imbalance in %. A value greater than 3% may indicate grid problems.</td></tr>
<tr><td>6179</td><td>Auxiliary PID Feedback</td><td>Shows the auxiliary PID feedback.</td></tr>
<tr><td>6180</td><td>Auxiliary PID Reference</td><td>Shows the auxiliary PID reference.</td></tr>
<tr><td>6700</td><td>Signal Converter 1</td><td></td></tr>
<tr><td>6701</td><td>Signal Converter 2</td><td></td></tr>
<tr><td>6702</td><td>Signal Converter 3</td><td></td></tr>
<tr><td>21091</td><td>Logic Running Mode</td><td>Select the running mode for Logic.</td></tr>
<tr><td>21094</td><td>Logic State</td><td>Shows the current active state in Logic.</td></tr>
<tr><td>21095</td><td>Logic Time In Current State</td><td>Shows the time that the current state in Logic has been active.</td></tr>
<tr><td>9015</td><td>Output Frequency</td><td>Shows the output frequency.</td></tr>
<tr><td>2009</td><td>Active Running Hours</td><td>Shows the total number of active running hours of the motor.</td></tr>
<tr><td>2002</td><td>Energy Consumption</td><td>Shows the energy consumed.</td></tr>
<tr><td>6547</td><td>Drive Thermal Load</td><td>Shows the estimated thermal load of the inverter.</td></tr>
<tr><td>5889</td><td>Asset Location</td><td>Specify the location of the drive to help identify it.</td></tr>
<tr><td>5890</td><td>Contact</td><td>Specify the contacts for this asset. Can be a name together with information on how to contact this person.</td></tr>
<tr><td>5891</td><td>Asset ID</td><td>Assign a unique ID to the drive to help identify it in a larger network.</td></tr>
<tr><td>5892</td><td>Asset Name</td><td>Define a name for this specific asset. If this is empty, the application name is used.</td></tr>
<tr><td>5362</td><td>MPC Status</td><td>Shows the status of the Multi Pump Controller.</td></tr>
<tr><td>5331</td><td>Number of Fixed-Speed Pumps Running</td><td>Shows the number of fixed-speed pumps that are running.</td></tr>
<tr><td>6427</td><td>Wet Bulb Temperature</td><td>Shows the calculated Wet Bulb Temperature.</td></tr>
<tr><td>6431</td><td>Dew Point</td><td>Dew Point calculated from temperature and humidity.</td></tr>
<tr><td>6267</td><td>Auxiliary PID 2 Feedback</td><td>Shows the auxiliary PID 2 feedback.</td></tr>
<tr><td>6268</td><td>Auxiliary PID 2 Reference</td><td>Shows the auxiliary PID 2 reference.</td></tr>
</table>
</div>

<span id="page-324"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>6297</td><td>Auxiliary PID 3 Feedback</td><td>Shows the auxiliary PID 3 feedback.</td></tr>
<tr><td>6298</td><td>Auxiliary PID 3 Reference</td><td>Shows the auxiliary PID 3 reference.</td></tr>
</table>
</div>

## Group 8.4 Date & Time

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
</table>
</div>

![](../_img/p0324-20.png){width=701px}

<span id="page-325"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data Type:</strong></td><td>BOOL</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

The following are the selections for the parameter.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection Number</strong></th><th><strong>Selection Name</strong></th><th><strong>Selection Description</strong></th></tr>
<tr><td>0</td><td>Disabled</td><td></td></tr>
<tr><td>1</td><td>Enabled</td><td>Enables the function.</td></tr>
</table>
</div>

## Group 8.7 Asset Management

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>–</td><td><strong>Parameter Type:</strong></td><td>Range (\* — \*)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>5890</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>STRING</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>
