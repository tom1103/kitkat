# 5 BACnet Product Features

## 5.1 Custom Objects

### 5.1.1 Introduction to Custom Objects

Custom objects are drive parameters that are made accessible via BACnet. The parameters are configured by assigning parameter numbers to array parameter 8-77 Custom Object List. This parameter is an array with 30 indices where each index represents a BACnet object. Custom objects support both standard drive parameters and user-defined parameters from parameter group 19-** Application Params.

Use the VLT® Programmable Controller MCB 301 to create user-defined parameters in parameter group 19-** Application Params. Use all available/supported fieldbus networks to make the user-defined parameters available to the upper-level systems, such as BMS.

### 5.1.2 Key Features

- Parameter presentation:

All values are presented to the BACnet interface as 32-bit signed integers (S32) and are defined as read/write (R/W) at the fieldbus level. If a parameter in parameter group 19-** Application Params is read-only, attempts to write to that parameter will be handled internally.

- Flexible mapping:

Custom object mapping is not limited to parameter group 19-** Application Params. It is possible to map any drive parameter by entering the parameter number and linking it to a specific AV instance, for example, 341 for parameter 3-41 Ramp 1 Ramp Up Time or 1905 for parameter User Parameter 19-05.

- Consistency across fieldbus type:

This mapping approach aligns with other fieldbus protocols like Modbus TCP. The approach has user-defined mappings for a Process Data Area. BACnet does not support continuous polling as this is a control system capability.

### 5.1.3 BACnet Custom Object Functionality

The BACnet Custom Object Function enables the configuration of dynamic parameters in parameter 8-77 Custom Object List, indices [0]–[29]. AV102–131 reflect the custom objects. For parameter group 19-** Application Params, use the custom objects as there are no dedicated BACnet objects.

**Table 21: Example of Mapping of Drive Parameter via BACnet/IP**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter group - MCT 10</strong></th><th><strong>BACnet object instance</strong></th><th><strong>Value (MCT 10 Setup 1)</strong></th></tr>
<tr><td>877.0</td><td>AV102</td><td>1900</td></tr>
<tr><td>877.1</td><td>AV103</td><td>1908</td></tr>
<tr><td>877.2</td><td>AV104</td><td>1945</td></tr>
<tr><td>877.3</td><td>AV105</td><td>1946</td></tr>
<tr><td>877.4</td><td>AV106</td><td>341</td></tr>
<tr><td>...</td><td>...</td><td>...</td></tr>
<tr><td>877.29</td><td>AV131</td><td>1634</td></tr>
</table>
</div>

### 5.1.4 Access from Other Fieldbus Networks

To ensure compatibility and flexibility when accessing individual parameters in parameter group 19-** Application Params across various protocols, access from other fieldbus networks remains unaffected.

<span id="page-36"></span>

Example with Modbus TCP:

- Parameter: 19-00

- Holding register address (base 0): Offset 19899

### 5.1.5 Configuration of Custom Object Mapping

- Navigate to parameter 8-77.[x] Custom Object List where x indicates the index number for mapping.

- Enter the parameter number to be mapped to a BACnet Analog Value (AV) instance from 102–131.

- Ensure that the parameter exists. If the drive parameter is available, parameter 8-77.[x] Custom Object List accepts the value.

Parameter 8-77.[x] Custom Object List supports 8 digits. The 4 leftmost digits are used for the parameter number, and the 4 rightmost digits for the array index.

Example:

- Parameter 877.0 Custom Object List has a value of 13100008 as shown in <u>Table 22.</u>

**Table 22: Configuring Array Type Parameter in Parameter 877.0 Custom Object List**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Array index</strong></th></tr>
<tr><td>1310</td><td>0008</td></tr>
</table>
</div>

If there is no need for specifying an array index, enter parameter numbers into the 4 rightmost digits as well. <u>Table 23 shows an example</u> where parameter 877.0 Custom Object List has a value of 1310 or 13100000.

**Table 23: Configuring Non-array Type Parameter in Parameter 877.0 Custom Object List**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter number</strong></th><th><strong>Array index</strong></th></tr>
<tr><td>1310</td><td>0000</td></tr>
<tr><td>1310</td><td>{Empty}</td></tr>
</table>
</div>

NOTE:

- The data type of parameters 8-77.[0] Custom Object List to 8-77.[29] Custom Object List is Unsigned 32.

- The data type of AV102 to AV131 is Signed 32.

- Parameters with complex data types, such as strings, dates, or other non-integer types, are not supported.

- The Change of Value functionality is not supported for the custom objects AV102 to AV131.

### 5.1.6 How to Read/Write Other Parameter Groups via BACnet/IP

1. Configure the required parameters in parameter 8-77 Custom Object List.[0] to 8-77 Custom Object List.[29].

<span id="page-37"></span>

![](_img/p0037-01.png){width=638px}

**Figure 2: Sample Configuration of Custom Object Parameters**

2. Connect to the drive via a BACnet client tool such as YABE or VTS.

   - Scan a drive, for example, an FC 102, using the YABE tool and navigate to _Devices_ ⇒ _UDP:48080_ ⇒ _FC-102-10001 [10001]_ .

![](_img/p0037-05.png){width=638px}

**Figure 3: Device Scanned via YABE Tool**

-  Custom objects configured in parameter 8-77 Custom Object List.[0] to 8-77 Custom Object List.[29] are shown in AV102 to AV131.

<span id="page-38"></span>

![](_img/p0038-01.png){width=638px}

*Figure 4: Custom Objects Shown in AV102 to AV131*

3. To write to a given AV, select the AV and enter the wanted value in the _Present Value_ field.

**Figure 5: Writing to AV103**

The properties of AV102 to AV103 are updated based on the configured parameters. For example, if parameter 1-22 Motor Voltage is set to Volts, AV103 updates its unit accordingly. Similarly, all the custom object properties are updated based on their respective parameters.

![](_img/p0038-05.png){width=638px}

<span id="page-39"></span>

## 5.2 Filter Monitoring

### 5.2.1 Introduction to Filter Monitoring

##### Pressure sensor with PTU 025

The pressure sensor option consists of 4 individual pressure sensors, which must be read separately from parameter 31-35.[0] Pressure Source to 31-35.[3] Pressure Source. The measured pressure ranges are 500 Pa, 500 Pa, 1000 Pa, and 2500 Pa corresponding to the parameter 31-34.[0] Pressure Range to 31-34.[3] Pressure Range. The update rate must be at least once per second.

##### Pressure sensor without PTU 025

Parameters for PTU 025 are available without PTU 025 options as well. It is possible to use pressure readings from analog inputs and fieldbus masters.

**Table 24: Filter Monitoring Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>S. No</strong></th><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Parameter number</strong></th><th><strong>Unit</strong></th><th><strong>R/W</strong></th></tr>
<tr><td>1</td><td>AI:14</td><td>Pressure Sensor 1</td><td>3126</td><td>Pascal</td><td>R</td></tr>
<tr><td>2</td><td>AI:15</td><td>Pressure Sensor 2</td><td>3127</td><td>Pascal</td><td>R</td></tr>
<tr><td>3</td><td>AI:16</td><td>Pressure Sensor 3</td><td>3128</td><td>Pascal</td><td>R</td></tr>
<tr><td>4</td><td>AI:17</td><td>Pressure Sensor 4</td><td>3129</td><td>Pascal</td><td>R</td></tr>
<tr><td>5</td><td>AV:80</td><td>Below level thresh-old [0]</td><td>3121[0]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>6</td><td>AV:81</td><td>Below level thresh-old [1]</td><td>3121[1]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>7</td><td>AV:82</td><td>Below level thresh-old [2]</td><td>3121[2]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>8</td><td>AV:83</td><td>Below level thresh-old [3]</td><td>3121[3]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>9</td><td>AV:84</td><td>Above level thresh-old [0]</td><td>3122[0]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>10</td><td>AV:85</td><td>Above level thresh-old [1]</td><td>3122[1]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>11</td><td>AV:86</td><td>Above level thresh-old [2]</td><td>3122[2]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>12</td><td>AV:87</td><td>Above level thresh-old [3]</td><td>3122[3]</td><td>Pascal</td><td>R/W</td></tr>
<tr><td>13</td><td>AV:88</td><td>On Delay Time [0]</td><td>P3123[0]</td><td>S</td><td>R/W</td></tr>
<tr><td>14</td><td>AV:89</td><td>On Delay Time [1]</td><td>P3123[1]</td><td>S</td><td>R/W</td></tr>
<tr><td>15</td><td>AV:90</td><td>On Delay Time [2]</td><td>P3123[2]</td><td>S</td><td>R/W</td></tr>
<tr><td>16</td><td>AV:91</td><td>On Delay Time [3]</td><td>P3123[3]</td><td>S</td><td>R/W</td></tr>
<tr><td>17</td><td>AV:92</td><td>Reset Delay Time [0]</td><td>P3124[0]</td><td>S</td><td>R/W</td></tr>
<tr><td>18</td><td>AV:93</td><td>Reset Delay Time [1]</td><td>P3124[1]</td><td>S</td><td>R/W</td></tr>
<tr><td>19</td><td>AV:94</td><td>Reset Delay Time [2]</td><td>P3124[2]</td><td>S</td><td>R/W</td></tr>
<tr><td>20</td><td>AV:95</td><td>Reset Delay Time [3]</td><td>P3124[3]</td><td>S</td><td>R/W</td></tr>
</table>
</div>

![](_img/p0039-09.png){width=720px}

<span id="page-40"></span>

**Table 24: Filter Monitoring Objects -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>S. No</strong></th><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Parameter number</strong></th><th><strong>Unit</strong></th><th><strong>R/W</strong></th></tr>
<tr><td>21</td><td>MSV:4</td><td>Pressure Sensor 1 Cmp States</td><td>3130</td><td>No Unit</td><td>R</td></tr>
<tr><td>22</td><td>MSV:5</td><td>Pressure Sensor 2 Cmp States</td><td>3130</td><td>No Unit</td><td>R</td></tr>
<tr><td>23</td><td>MSV:6</td><td>Pressure Sensor 3 Cmp States</td><td>3130</td><td>No Unit</td><td>R</td></tr>
<tr><td>24</td><td>MSV:7</td><td>Pressure Sensor 4 Cmp States</td><td>3130</td><td>No Unit</td><td>R</td></tr>
</table>
</div>

### 5.2.2 Overview of Filter Monitoring

#### 5.2.2.1 Purpose of Pressure Sensors

The pressure sensor PTU 025 option is intended for use in air-handling unit (AHU) applications where the sensors monitor pressure drops across inlet and outlet filters. This monitoring helps minimize energy loss by detecting dirty or defective filters. Also, some of the sensors will be used to monitor and control the AHU.

The drive detects if a pressure sensor option is connected.

Pressure monitoring is also possible without a PTU 025 option. The usage of pressure signals in digital outputs, analog outputs, SLC, and feedback handling is the same whether or not a PTU 025 option is mounted.

NOTE: The pressure signals _Pressure 1_ and _Pressure 2_ cannot be used as feedback source if a PTU 025 is mounted as these signals have a special functionality in the PTU 025.

If a PTU 025 option is not mounted, the pressure is taken from the source specified in parameter 31-35 Pressure Source. If the source is an analog input, the pressure is taken from that analog input by using the corresponding scaling for the analog input in question. If the selected pressure source is [24] Bus Fdb. Pres. [3136] to [27] Bus Fdb. Pres. [3139], the fieldbus master writes the pressure to the corresponding parameter, and the drive uses these pressures as a source for its calculations.

Input pressure is scaled according to the values in parameter 31-34 Pressure Range, which specifies the maximum pressure for the pressure sensor.

- NOTE: Input pressure scaling is used for analog outputs only. The maximum pressure corresponds to 100% of the analog output.

#### 5.2.2.2 Pressure Threshold

The measured pressure triggers a user-defined alarm if the pressure exceeds the defined thresholds. Each sensor has 2 triggers, 1 triggering if the level is above the threshold, and 1 triggering if the level is below. If the pressures are outside of the given threshold for 0–60 minutes, the alarm is triggered. If the pressure is within the valid range for a specified time, the alarm can be reset automatically or manually.

Parameter group 31-** Pressure Sensor Option contains 5 parameters for each pressure type:

- Pressure/speed curve (None, linear, square root, square)

- Below threshold (-8000...8000 Pa. Default is -8000 Pa (disabled))

- Above threshold (-8000...8000 Pa. Default is 8000 Pa (disabled))

- On delay time (0–3600 s (9999 s = disabled))

<span id="page-41"></span>

- Reset delay time (0–9999 s (9999 s = disabled))

The pressure thresholds are only compared while running, and the delay times are the same for above and below level, respectively.

If a status bit is triggered, it remains triggered until it is reset in 1 of the following ways:

- At the next power cycle.

- Actively reset by a command while the pressure is valid, or if it is valid within the limits for the reset delay time.

The state of each of the level thresholds can be selected in the user-defined alarms or in the SLC.

For digital output and relay, there is a common selection indicating if 1 or more thresholds have been activated.

The below-level threshold is used on a system where vacuum is measured in the manifold for controlling the system and indicates a decrease in the flow in the entire system.

The above-level threshold is used to indicate that a dirty/blocked filter must be cleaned or replaced.

#### 5.2.2.3 Pressure Readouts

The following pressure readouts are available:

- 1 readout per sensor - 4 in total.

- 1 readout of the pressure level threshold state indicating which level threshold that has been triggered.

- 1 common pressure readout that toggles through the analog value of the 4 pressure sensors.

The readouts are available in parameter group XX-XX Data Readout and can be read in the LCP or via fieldbus.

#### 5.2.2.4 Multistate Value

The PTU 025 option has 4 pressure sensors numbered from 1–4. Each sensor has 2 bits assigned for indicating High and Low of the defined pressure.

Digital readouts of the bits are available in parameter 31-30 Press Sense Cmp. State.

**Table 25: Overview of Bits Assigned to the Pressure Sensors**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>7</strong></th><th><strong>6</strong></th><th><strong>5</strong></th><th><strong>4</strong></th><th><strong>3</strong></th><th><strong>2</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Pressure sen-sor number</td><td>4</td><td>3</td><td>2</td><td>1</td><td>4</td><td>3</td><td>2</td><td>1</td></tr>
<tr><td>Pressure (high/low)</td><td>H</td><td>H</td><td>H</td><td>H</td><td>L</td><td>L</td><td>L</td><td>L</td></tr>
</table>
</div>

#### 5.2.2.5 How to Read/Write Filter Monitoring via BACnet/IP

1. Use a BACnet client tool such as YABE or VTS to connect to the drive.

   - Scan a drive, for example, an FC 102, using the YABE tool and navigate to _Devices_ ⇒ _UDP:48080_ ⇒ _FC-102-10001 [10001]_ .

![](_img/p0041-24.png){width=355px}

<span id="page-42"></span>

**Figure 6: Device Scanned via YABE Tool**

2. Read/write to AV80–AV95 which are objects assigned to filter monitoring.

![](_img/p0042-03.png){width=638px}

**Figure 7: Read/Write to AV80–AV95**

3. Read the statuses of the pressure sensors in MSV4–MSV7, which are the multi-state value objects containing the status information.

## 5.3 Alarm and Warning Logs

### 5.3.1 Alarm Logs

The drive maintains a log of the 10 latest faults. 0 is the most recently logged data, and 9 is the oldest. Fault codes, values, and time stamps can be viewed for all logged data.

All alarm data is stored in the EEPROM of the drive, and is retained after restart to avoid loss of historical fault/alarm information.

The following list shows the parameters which contain alarm data that is available via VLT® BACnet/IP MCA 125:

- Parameter 15-30 Alarm Log: Code

- Parameter 15-31 Alarm Log: Value

- Parameter 15-32 Alarm Log: Time

- Parameter 15-33 Alarm Log: Speed

- Parameter 40-40 Alarm Log: External Reference

- Parameter 40-41 Alarm Log: Frequency

- Parameter 40-42 Alarm Log: Current

- Parameter 40-43 Alarm Log: Voltage

- Parameter 40-44 Alarm Log: DC-link Voltage

- Parameter 40-45 Alarm Log: Control Word

- Parameter 40-46 Alarm Log: Status Word

<span id="page-43"></span>

- Parameter 40-47 Alarm Log: Torque

- Parameter 40-48 Alarm Log: CBM Value(this parameter is only available if CBM is enabled in the drive).

- Parameter 40-49 Alarm Log: CBM Threshold (this parameter is only available if CBM is enabled in the drive).

### 5.3.2 Warning Logs

Warnings are logged in a similar way to alarms and give an overview of the CBM behavior.

Warning log behavior:

- The warning log stores the 30 latest warnings.

- The log contains the dame information as the alarm log, but with the addition of the warning duration.

- When a warning is activated, the data from the drive and the motor at the start moment is saved to the log. Even if the warning stays active for a long time, data is only captured at the start.

- The warning log is stored in the control card EEPROM memory.

- The warning log is cleared either by service reset or 3-finger initialization.

The data in the warning log is available in parameter group 43-3* Warning Log and can be accessed via:

- LCP

- VLT® Motion Control Tool MCT 10

- Fieldbus

The following list shows the parameters which contain warning log data:

- Parameter 43-30 Warning Log: Number

- Parameter 43-31 Warning Log: Value

- Parameter 43-32 Warning Log: Time

- Parameter 43-33 Warning Log: Date and Time (only if supported by the alarm log)

- Parameter 43-34 Warning Log: Setpoint (FC 202 only)

- Parameter 43-35 Warning Log: Feedback (FC 202 only)

- Parameter 43-36 Warning Log: Current Demand (FC 202 only)

- Parameter 43-37 Warning Log: Process Control Unit (FC 202 only)

- Parameter 43-38 Warning Log: Speed

- Parameter 43-39 Warning Log: Duration

- Parameter 43-40 Warning Log: External Reference

- Parameter 43-41 Warning Log: Frequency

- Parameter 43-42 Warning Log: Current

- Parameter 43-43 Warning Log: Voltage

- Parameter 43-44 Warning Log: DC-link Voltage

- Parameter 43-45 Warning Log: Control Word

- Parameter 43-46 Warning Log: Status Word

- Parameter 43-47 Warning Log: Torque

- Parameter 43-48 Warning Log: CBM Value (if CBM is enabled in the drive).

- Parameter 43-49 Warning Log: CBM Treshold (if CBM is enabled in the drive).

<span id="page-44"></span>

### 5.3.3 Alarm and Warning BACnet Objects

**Table 26: BACnet Objects that are Mapped with the Alarm and Warning Logs**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>AV object number</strong></th><th rowspan="2"><strong>Register name</strong></th><th colspan="2"><strong>Comments</strong></th></tr>
<tr><td><strong>Alarm log</strong></td><td><strong>Warning log</strong></td></tr>
<tr><td>AV132</td><td>Freeze fault log for download</td><td colspan="2">Changing the object will start or stop log download.</td></tr>
<tr><td>AV133</td><td>Amount of faults</td><td colspan="2">The object shows the number of warnings/alarms in log.</td></tr>
<tr><td>AV133</td><td>Amount of faults</td><td>Number of alarms in the log.</td><td>Number of warnings in the log.</td></tr>
<tr><td>AV134</td><td>Fault index pointer</td><td>Indices 100-109 select alarm log entries.<br>Corresponding parameter 15-30 Alarm Log: Error Code, [0]–[9].</td><td>Indices 0-29 select warning log entries.<br>Corresponding parameter 43-30 Warning Log: Warning Number, [0]–[29]</td></tr>
<tr><td>AV135</td><td>Fault number</td><td>Alarm code<br>Corresponds to parameter 15-30 Alarm Log: Error Code, [0]–[9].</td><td>Warning code<br>Corresponds to parameter 43-30 Warning Log: Warning Number, [0]–[29].</td></tr>
<tr><td>AV136</td><td>Fault subcode</td><td>Alarm subcode<br>Corresponds to parameter 15-31 Alarm Log: Value, [0]–[9]</td><td>Warning subcode<br>Corresponds to parameter 43-31 Warning Log: Value, [0]– [29].</td></tr>
<tr><td>AV137</td><td>Fault time</td><td>Alarm duration<br>Corresponds to parameter 15-32 Alarrm Log: Time, [0]–[9].</td><td>Warning duration<br>Corresponds to parameter 43-32 Warning Log: Time, [0]– [29].</td></tr>
<tr><td>AV138</td><td>Fault date</td><td>Alarm days<br>Corresponds to parameter 15-33 Alarm Log: Date and Time, [0]–[9]</td><td>Warning days<br>Corresponds to parameter 43-33 Warning Log: Date and Time, [0]–[29].</td></tr>
<tr><td>AV139</td><td>Fault setpoint (Only FC 202)</td><td>Setpoint if an alarm occurs. Corresponds to parameter 15-34 Alarm Log: Setpoint, [0]– [9].</td><td>Setpoint if a warning occurs. Corresponds to parameter 43-34 Warning Log: Setpoint, [0]–[29].</td></tr>
<tr><td>AV140</td><td>Fault feedback (Only FC 202)</td><td>Feedback if an alarm occurs. Corresponds to parameter 15-35 Alarm Log: Feedback, [0]– [9].</td><td>Feedback if a warning occurs. Corresponds to parameter 43-35 Warning Log: Feedback, [0]–[29].</td></tr>
<tr><td>AV141</td><td>Fault current demand (Only FC 202)</td><td>Current demand if an alarm oc-curs.<br>Corresponds to parameter 15-36 Alarm Log: Current Demand, [0]–[9].</td><td>Current demand if a warning occurs.<br>Corresponds to parameter 43-36 Warning Log: Current Demand, [0]–[29].</td></tr>
<tr><td>AV142</td><td>Fault speed</td><td>Speed if an alarm occurs. Corresponds to parameter 15-38 Alarm Log: Speed, [0]–[9].</td><td>Speed if a warning occurs. Corresponds to parameter 43-38 Warning Log: Speed, [0]– [29].</td></tr>
</table>
</div>

![](_img/p0044-04.png){width=701px}

<span id="page-45"></span>

**Table 26: BACnet Objects that are Mapped with the Alarm and Warning Logs -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>AV object number</strong></th><th rowspan="2"><strong>Register name</strong></th><th colspan="2"><strong>Comments</strong></th></tr>
<tr><td><strong>Alarm log</strong></td><td><strong>Warning log</strong></td></tr>
<tr><td>AV143</td><td>Fault duration</td><td colspan="2">Corresponds to parameter 43-32 Warning Log: Time.<br>NOTE: This is not used in the alarm log.</td></tr>
<tr><td>AV144</td><td>Fault ext. ref</td><td>EXT. reference if an alarm oc-curs.<br>Corresponds to parameter 40-40 Alarm Log: Ext. Reference, [0]–[9].</td><td>EXT. reference if a warning oc-curs.<br>Corresponds to parame-<br>ter 43-40 Warning Log: Ext. Reference, [0]–[29].</td></tr>
<tr><td>AV145</td><td>Fault frequency</td><td>Frequency if an alarm occurs. Corresponds to parameter 40-41 Alarm Log: Frequency, [0]–[9].</td><td>Frequency if a warning occurs. Corresponds to parameter 43-41 Warning Log: Frequency, [0]–[29].</td></tr>
<tr><td>AV146</td><td>Fault current</td><td>Current if an alarm occurs. Corresponds to parameter 40-42: Alarm Log: Current, [0]– [9].</td><td>Current if a warning occurs. Corresponds to parameter 43-42 Warning Log: Current, [0]–[29].</td></tr>
<tr><td>AV147</td><td>Fault voltage</td><td>Motor voltage if an alarm oc-curs.<br>Corresponds to parameter 40-43 Alarm Log: Voltage, [0]– [9].</td><td>Motor voltage if a warning oc-curs.<br>Corresponds to parameter 43-43 Warning Log: Voltage, [0]–[29].</td></tr>
<tr><td>AV148</td><td>Fault DC-link voltage</td><td>DC-link voltage if an alarm oc-curs.<br>Corresponds to parameter 40-44 Alarm Log: DC Link Voltage, [0]–[9].</td><td>DC-link voltage if a warning oc-curs.<br>Corresponds to parameter 43-44 Warning Log: DC Link Voltage, [0]–[29].</td></tr>
<tr><td>AV149</td><td>Fault control word</td><td>Control word if an alarm occurs. Corresponds to parameter 40-45 Alarm Log: Control Word, [0]–[9].</td><td>Control word if a warning oc-curs.<br>Corresponds to parameter 43-45 Warning Log: Control Word, [0]–[29].</td></tr>
<tr><td>AV150</td><td>Fault status word</td><td>Status word if an alarm occurs. Corresponds to parameter 40-46 Alarm Log: Status Word, [0]–[9].</td><td>Status word if a warning occurs. Corresponds to parameter 43-46 Warning Log: Status Word, [0]–[29].</td></tr>
<tr><td>AV151</td><td>Fault torque</td><td>Torque if an alarm occurs. Corresponds to parameter 40-47 Torque, [0]–[9].</td><td>Torque if a warning occurs. Corresponds to parameter 43-47 Warning Log: Torque, [0]– [29].</td></tr>
</table>
</div>

<span id="page-46"></span>

**Table 26: BACnet Objects that are Mapped with the Alarm and Warning Logs -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th rowspan="2"><strong>AV object number</strong></th><th rowspan="2"><strong>Register name</strong></th><th colspan="2"><strong>Comments</strong></th></tr>
<tr><td><strong>Alarm log</strong></td><td><strong>Warning log</strong></td></tr>
<tr><td>AV152</td><td>Fault CBM value</td><td>CBM actual value if an alarm oc-curs.<br>Corresponds to parameter 40-48 Alarm Log: CBM Value, [0]–[9].</td><td>CBM actual value if a warning occurs.<br>Corresponds to parameter 43-48: Warning Log: CBM Value, [0]–[29].</td></tr>
<tr><td>AV153</td><td>Fault CBM threshold</td><td>CBM threshold if an alarm oc-curs.<br>Corresponds to parame-<br>ter 40-49 Alarm Log: CBM Threshold.</td><td>CBM Threshold if a warning oc-curs.<br>Corresponds to parameter 43-49 Warning Log: CBM Threshold, [0–29].</td></tr>
</table>
</div>

### 5.3.4 How to Read/Write Alarm/Warning Log via BACnet

1. Use a BACnet client tool such as YABE or VTS to connect to the drive.

   - Scan a drive, for example, an FC 102, using the YABE tool and navigate to _Devices_ ⇒ _UDP:48080_ ⇒ _FC-102-10001 [10001]_ .

![](_img/p0046-06.png){width=638px}

**Figure 8: Scanned Device**

2. Freeze or unfreeze the log updates in AV132.

   - Write _1_ to AV132 to freeze the alarm/warning log updates.

   - Write _0_ to AV132 to unfreeze the alarm/warning log updates.

If reading any AV object from AV133 to AV153, AV132 is automatically set to _High_ (1), which triggers a temporary freeze of the log updates. The freeze clears automatically after 3 minutes.

3. View the number of logs stored in AV133.

4. Select which log to read in AV134.

   - Use indices 100–109 to read alarms.

   - Use indices 0–29 to read warnings.

5. Read the selected log entry in AV135–AV153

   - Reading the 1st alarm log:

   - a. Write _100_ to AV134.

   - b. Read AV135–AV153 to see all details related to this alarm.

<span id="page-47"></span>

Reading the 1st warning log:

- a. Write _0_ to AV134.

- b. Read AV135–AV153 to see all details related to this warning.

NOTE: AV139–AV141 are only applicable for FC 202.

## 5.4 Condition-based Monitoring (CBM)

### 5.4.1 Overview and Benefits of Condition-based Monitoring

Corrective and preventive maintenance are fault (event) or time-based. Therefore, maintenance is performed if faults occur (corrective) or after pre-established operation hours (preventive). These types of maintenance do not use any feedback from the actual application.

Condition-based and predictive maintenance use actual sensor data to determine the condition of the equipment in service (conditionbased maintenance) or to predict future failures (predictive maintenance).

Condition-based maintenance is the easiest and most intuitive maintenance technique based on data from the actual application. The acquired data is used to monitor the health of the equipment in service. For this purpose, key parameters are selected as indicators to identify developing faults. As equipment degrades over time, there is a risk of functional failure, where the equipment fails to perform the intended function. Condition-based maintenance detects such potential failures before actual failures occur.

Planning maintenance actions has several benefits, such as:

- Downtime reduction

- Elimination of unexpected production stops

- Maintenance optimization

- Reduction in spare part stock inventory

### 5.4.2 CBM in 3 Steps

#### 5.4.2.1 Condition Monitoring Functions for AC Drives

A part of condition-based maintenance involves monitoring of the condition of the equipment. In variable-speed applications, the condition of the application often depends on speed. For example, vibration levels tend to increase at higher speeds, although this relationship is not linear. Sometimes, resonances occur at certain speeds and then disappear when the speed is increased.

Using an independent system to monitor the condition of a variable-speed application is complicated by the need for knowing the speed and the related monitored value with speed. Using drives for condition monitoring is an advantage as the drive contains information about application speed. Furthermore, the drive also contains information about the load/motor torque and acceleration.

There are 3 steps in condition monitoring:

1. Establish a baseline.

2. Define thresholds.

3. Perform monitoring:

#### 5.4.2.2 Establish a Baseline

To ensure an efficient condition monitoring system, first determine and define the normal operating conditions by establishing baselines. There are 3 different types of baseline:

- Manual baseline:

<span id="page-48"></span>

When the baseline values are defined by using previous experience, the known values are programmed into the drive.

- Baseline run:

The baseline is determined during commissioning. When this method is used, a speed sweep is performed through the relevant speed range determining the condition in each speed point. However, in certain commissioning scenarios, it is possible that the application does not run at full capacity or a wear-in period is required. In such situations, perform the baseline run after the wear-in period to capture an operating state which is as close to normal operation as possible.

- Online baseline:

This is an advanced method which captures baseline data during normal operation. This method is useful in situations when a baseline run cannot be performed because the application does not allow analyzing the entire speed range.

#### 5.4.2.3 Define Thresholds for Warnings and Alarms

After establishing the baseline, generate thresholds for warnings and alarms. The thresholds indicate the condition of the application. The condition is indicated based on the "traffic-light status" where 4 colors signify the following:

- Green:

Green indicates that the equipment is in good condition and performs efficiently.

- Yellow:

Yellow indicates a Warning 1 stage and signifies that the 1st threshold is exceeded. The maintenance personnel should plan for a maintenance action.

- Orange:

Orange indicates a Warning 2 stage or critical stage and signifies that the 2nd threshold level is exceeded. The maintenance personnel must carry out an immediate maintenance action.

- Red:

Red indicates an alarm and signifies that the machine will stop and corrective maintenance is required.

There are 3 different ways of defining threshold values:

- Absolute:

This is the common method when the equipment values are already known. The threshold has a fixed value with no regards to the measured baseline value. For example, when the operator knows the absolute limit for the equipment, an absolute value is set for the alarm threshold. For vibration monitoring, the limit values described in, for example, ISO 10816/20816 can be entered as an absolute value for the alarm threshold.

- Offset:

This method of setting threshold values requires understanding of the application and baseline values. The threshold depends on the baseline value to which a user-defined offset is selected. The risk in this case is setting a very low or high value, which can lead to false positives. False settings can cause irresponsive monitoring, even if faults occur.

- Factor:

This method is easier to use than the offset because it requires less application understanding. The threshold depends on the baseline value which is multiplied by a factor. For example, the threshold value may be 150% of the baseline. The risk in this case is setting a too high threshold.

Actual monitored values can be read from the drive via the LCP, fieldbus, or IoT communication. Moreover, digital outputs can be configured to react to specific warnings and alarms. Some drives have a built-in web server, which can also be used for reading the condition status.

<span id="page-49"></span>

#### 5.4.2.4 Perform Monitoring

Monitoring is performed with continuous comparison to the thresholds. During normal operation, the actual values are compared with the threshold value. When the monitored parameters exceed a threshold for a predefined time, a warning or alarm is activated. The timer is configured to act as a filter so that short transients do not trigger warnings and alarms.

**Table 27: CBM Objects**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>S. No</strong></th><th><strong>ID</strong></th><th><strong>Object name</strong></th><th><strong>Parameter number</strong></th><th><strong>Unit</strong></th><th><strong>R/W</strong></th></tr>
<tr><td>1</td><td>AV:96</td><td>CBM Stator [%]</td><td>4590</td><td>%</td><td>R</td></tr>
<tr><td>2</td><td>AV:97</td><td>CBM Load [%]</td><td>4591</td><td>%</td><td>R</td></tr>
<tr><td>3</td><td>AV:98</td><td>CBM Sensor 1 [%]</td><td>4592</td><td>%</td><td>R</td></tr>
<tr><td>4</td><td>AV:99</td><td>CBM Sensor 2 [%]</td><td>4594</td><td>%</td><td>R</td></tr>
<tr><td>5</td><td>AV:100</td><td>CBM Sensor 3 [%]</td><td>4596</td><td>%</td><td>R</td></tr>
<tr><td>6</td><td>AV:101</td><td>CBM Sensor 4 [%]</td><td>4598</td><td>%</td><td>R</td></tr>
<tr><td>7</td><td>MSV:8</td><td>CBM Stator winding</td><td>45-01 [0]</td><td>NA</td><td>R</td></tr>
<tr><td>8</td><td>MSV:9</td><td>CBM Load envelope</td><td>45-01 [1]</td><td>NA</td><td>R</td></tr>
<tr><td>9</td><td>MSV:10</td><td>CBM Sensor 1</td><td>45-01 [2]</td><td>NA</td><td>R</td></tr>
<tr><td>10</td><td>MSV:11</td><td>CBM Sensor 2</td><td>45-01 [3]</td><td>NA</td><td>R</td></tr>
<tr><td>11</td><td>MSV:12</td><td>CBM Sensor 3</td><td>45-01 [4]</td><td>NA</td><td>R</td></tr>
<tr><td>12</td><td>MSV:13</td><td>CBM Sensor 4</td><td>45-01 [5]</td><td>NA</td><td>R</td></tr>
</table>
</div>

### 5.4.3 How to Read CBM Objects via BACnet

1. Use a BACnet client tool such as YABE or VTS to connect to the drive.

   - Scan a drive, for example, an FC 102, using the YABE tool and navigate to _Devices_ ⇒ _UDP:48080_ ⇒ _FC-102-10001 [10001]_ .

![](_img/p0049-08.png){width=355px}

**Figure 9: Scanned Device**

2. Select which CBM information to read:

   - Select analog values AV96–AV101 to read the CBM measurement data, such as vibration, temperature, current.

   - Select multi-state values MSV10–MSV13 to read CBM status information, such as condition severity level, operational modes, or fault categories.

## 5.5 Foreign Device

The VLT® BACnet/IP MCA 125 uses services such as _Who Is_ and _I-Am_ which both are based on broadcasts. These services are required to find devices within a network.

<span id="page-50"></span>

When more then 1 IP network is used, routers are installed to join the networks. The routers do not forward broadcasts from 1 network to another. The BACnet handles this by providing a technology called BBMD - BACnet broadcast management device. The BBMD is easily made by adding 1 BBMD device in each network. The BBMDs are configured so that the broadcasts they receive on their local networks are packed in an IP frame and sent to the other BBMD. The 2nd BBMD now transmits the broadcast to its local network. This solution requires an extra device in each network, which increases the cost.

In installations where only a few devices are on the remote side, a foreign device registration (FD) is sometimes more efficient. The remote network does not require a BMD to be installed locally. Instead, each BACnet device with the foreign device feature establishes a direct connection to the BBMD in the remote network.

The FD holds at least 3 parameters for configuration:

- Parameter 12-75 BBMD IP Address which holds the IP address of the BBMD.

- Parameter 12-76 BBMD Port defines which port the BBMD uses.

- Parameter 12-77 BBMD Reg. Interval defines the interval of how often the FD sends information to the BBMD.

<u>Figure 10 shows an example of a setup consisting of 2 networks:</u>

- Network 1:

This is where the remote drive is located. This network has no controller, and the drive uses the BBMD in the BMS controller in network 2.

- Network 2:

This is where the BMS controller is connected. The IP address of the BMS controller is 192.168.1.10, and the BMS controller also has the BBMD feature. The BBMD uses port number 47808.

![](_img/p0050-12.png){width=682px}

**Figure 10: Example with 2 Networks**

<span id="page-51"></span>
