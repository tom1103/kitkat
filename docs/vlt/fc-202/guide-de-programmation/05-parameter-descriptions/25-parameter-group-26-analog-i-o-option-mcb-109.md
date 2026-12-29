# 5.25 Parameter Group 26- Analog I/O Option MCB 109

## 5.25.1 Introduction to Parameters Related to the VLT® Analog I/O Option MCB 109

VLT® Analog I/O Option MCB 109 extends the functionality of VLT® drives by adding some more, programmable analog inputs and outputs. This could be especially useful in building management system installations where the drive may be used as decentral I/O, obviating the need for an outstation and thus reducing cost.

**NOTE:** The maximum current for the analog outputs 0–10 V is 1 mA.

**NOTE:** Where live zero monitoring is used, it is important that any analog inputs not being used for the drive, that is, being used as part of the building management system decentral I/O, have their live zero-function disabled.

**Table 52: Relevant Parameters for Analog Inputs, Outputs, and Relays**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Parameters</strong></th></tr>
<tr><td colspan="2">Analog inputs</td></tr>
<tr><td>X42/1</td><td>Parameter 26-00 terminal X42/1 Mode, parameter 26-10 Terminal X42/1 Low Voltage.</td></tr>
<tr><td>X42/3</td><td>Parameter 26-01 terminal X42/3 Mode, parameter 26-20 Terminal X42/3 Low Voltage.</td></tr>
<tr><td>X42/5</td><td>Parameter 26-02 terminal X42/5 Mode, parameter 26-30 Terminal X42/5 Low Voltage.</td></tr>
<tr><td colspan="2">Analog outputs</td></tr>
<tr><td>X42/7</td><td>Parameter 26-40 Terminal X42/7 Output.</td></tr>
<tr><td>X42/9</td><td>Parameter 26-50 Terminal X42/9 Output.</td></tr>
<tr><td>X42/11</td><td>Parameter 26-60 Terminal X42/11 Output.</td></tr>
<tr><td colspan="2">Analog inputs</td></tr>
<tr><td>53</td><td>Parameter group 6-1* Analog Input 1.</td></tr>
<tr><td>54</td><td>Parameter group 6-2* Analog Input 2.</td></tr>
</table>
</div>

<span id="page-537"></span>

**Table 52: Relevant Parameters for Analog Inputs, Outputs, and Relays - (continued)**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Parameters</strong></th></tr>
<tr><td colspan="2">Analog outputs</td></tr>
<tr><td>42</td><td>Parameter group 6-5* Analog Output 1.</td></tr>
<tr><td colspan="2">Relays</td></tr>
<tr><td>Relay 1, terminals 1, 2, 3</td><td>Parameter group 5-4* Relays.</td></tr>
<tr><td>Relay 2, terminals 4, 5, 6</td><td>Parameter group 5-4* Relays.</td></tr>
</table>
</div>

It is also possible to read the analog inputs, write to the analog outputs, and control the relays, using communication via the fieldbus. See the relevant parameters in Table 53.

**NOTE:** Enable the relay outputs via control word bit 11 (relay 1) and bit 12 (relay 2).

**Table 53: Relevant Parameters for Analog Inputs, Outputs, and Relays When Using Fieldbus**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Terminal</strong></th><th><strong>Parameters</strong></th></tr>
<tr><td colspan="2">Analog inputs (read)</td></tr>
<tr><td>X42/1</td><td>Parameter 18-30 Analog Input X42/1.</td></tr>
<tr><td>X42/3</td><td>Parameter 18-31 Analog Input X42/3.</td></tr>
<tr><td>X42/5</td><td>Parameter 18-32 Analog Input X42/5.</td></tr>
<tr><td colspan="2">Analog outputs (write)</td></tr>
<tr><td>X42/7</td><td>Parameter 18-33 Analog Out X42/7 [V].</td></tr>
<tr><td>X42/9</td><td>Parameter 18-34 Analog Out X42/9 [V].</td></tr>
<tr><td>X42/99</td><td>Parameter 18-35 analog Out X42/11 [V].</td></tr>
<tr><td colspan="2">Analog inputs (read)</td></tr>
<tr><td>53</td><td>Parameter 16-62 Analog Input 53.</td></tr>
<tr><td>54</td><td>Parameter 16-64 Analog Input 54</td></tr>
<tr><td colspan="2">Analog output</td></tr>
<tr><td>42</td><td>Parameter 6-63 Terminal X30/8 Output Bus Control.</td></tr>
<tr><td colspan="2">Relays</td></tr>
<tr><td>Relay 1, terminals 1, 2, 3</td><td>Parameter 16-71 Relay Output [bin].</td></tr>
<tr><td>Relay 2, terminals 4, 5, 6</td><td>Parameter 16-71 Relay Output [bin].</td></tr>
</table>
</div>

### Setting of on-board real-time clock

The analog I/O option incorporates a real-time clock with battery backup. This can be used as backup of the clock function included in the drive as standard. See parameter group 0-7* Clock Settings.

The analog I/O option can be used for the control of devices such as actuators or valves, using the extended closed-loop facility, thus removing control from the building management system. See parameter group 21-** Extended Closed Loop. There are 3 independent closed-loop PID controllers.

<span id="page-538"></span>

## 5.25.2 26-0* Analog I/O Mode

Parameter group for setting up the analog I/O configuration. The option is equipped with 3 analog inputs. These analog inputs can be freely allocated to either voltage (0–10 V), pt 1000, or Ni 1000 temperature sensor input.

### 26-00 Terminal X42/1 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Voltage</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Terminal X42/1 can be programmed as an analog input accepting a voltage or input from either Pt 1000 (1000 Ω at 0 °C (32 °F)) or Ni 1000 (1000 Ω at 0 °C (32 °F)) temperature sensors. Select the mode: [2] Pt 1000 [°C] and [4] Ni 1000 [°C] if operating in Celsius, or [3] Pt 1000 [°F] and [5] Ni 1000 [°F] if operating in Fahrenheit.

**NOTE:** If the input is not in use, set it for voltage.

If set for temperature and used as feedback, set the unit for either Celsius or Fahrenheit.

- Parameter 20-12 Reference/ Feedback Unit.

- Parameter 21-10 Ext. 1 Ref./ Feedback Unit.

- Parameter 21-30 Ext. 2 Ref./ Feedback Unit.

- Parameter 21-50 Ext. 3 Ref./ Feedback Unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Voltage</td><td></td></tr>
<tr><td>[2]</td><td>Pt 1000 [°C]</td><td></td></tr>
<tr><td>[3]</td><td>Pt 1000 [°F]</td><td></td></tr>
<tr><td>[4]</td><td>Ni 1000 [°C]</td><td></td></tr>
<tr><td>[5]</td><td>Ni 1000 [°F]</td><td></td></tr>
</table>
</div>

![](../_img/p0538-13.png){width=362px}

### 26-01 Terminal X42/3 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Voltage</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Terminal X42/3 can be programmed as an analog input accepting a voltage or input from either Pt 1000 (1000 Ω at 0 °C (32 °F)) or Ni 1000 (1000 Ω at 0 °C (32 °F)) temperature sensors. Select the mode: [2] Pt 1000 [°C] and [4] Ni 1000 [°C] if operating in Celsius, or [3] Pt 1000 [°F] and [5] Ni 1000 [°F] if operating in Fahrenheit.

**NOTE:** If the input is not in use, set it for voltage.

If set for temperature and used as feedback, set the unit for either Celsius or Fahrenheit.

- Parameter 20-12 Reference/ Feedback Unit.

- Parameter 21-10 Ext. 1 Ref./ Feedback Unit.

- Parameter 21-30 Ext. 2 Ref./ Feedback Unit.

<span id="page-539"></span>

- Parameter 21-50 Ext. 3 Ref./ Feedback Unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Voltage</td><td></td></tr>
<tr><td>[2]</td><td>Pt 1000 [°C]</td><td></td></tr>
<tr><td>[3]</td><td>Pt 1000 [°F]</td><td></td></tr>
<tr><td>[4]</td><td>Ni 1000 [°C]</td><td></td></tr>
<tr><td>[5]</td><td>Ni 1000 [°F]</td><td></td></tr>
</table>
</div>

![](../_img/p0539-03.png){width=362px}

### 26-02 Terminal X42/5 Mode

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Voltage</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Terminal X42/5 can be programmed as an analog input accepting a voltage or input from either Pt 1000 (1000 Ω at 0 °C (32 °F)) or Ni 1000 (1000 Ω at 0 °C (32 °F)) temperature sensors. Select the mode: [2] Pt 1000 [°C] and [4] Ni 1000 [°C] if operating in Celsius, or [3] Pt 1000 [°F] and [5] Ni 1000 [°F] if operating in Fahrenheit.

**NOTE:** If the input is not in use, set it for voltage.

If set for temperature and used as feedback, set the unit for either Celsius or Fahrenheit.

- Parameter 20-12 Reference/Feedback Unit.

- Parameter 21-10 Ext. 1 Ref./Feedback Unit.

- Parameter 21-30 Ext. 2 Ref./Feedback Unit.

- Parameter 21-50 Ext. 3 Ref./Feedback Unit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[1]*</td><td>Voltage</td><td></td></tr>
<tr><td>[2]</td><td>Pt 1000 [°C]</td><td></td></tr>
<tr><td>[3]</td><td>Pt 1000 [°F]</td><td></td></tr>
<tr><td>[4]</td><td>Ni 1000 [°C]</td><td></td></tr>
<tr><td>[5]</td><td>Ni 1000 [°F]</td><td></td></tr>
</table>
</div>

## 5.25.3 26-1* Analog Input X42/1

Parameters for configuring the scaling and limits for analog input terminal X42/1.

### 26-10 Terminal X42/1 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 26-11</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low-voltage value. This analog input scaling value should correspond to the low reference/feedback value set in parameter 26-14 Term. X42/1 Low Ref./Feedb. Value.

<span id="page-540"></span>

### 26-11 Terminal X42/1 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, Par. 26-10 - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high-voltage value. This analog input scaling value should correspond to the high reference/ feedback value set in parameter 26-15 Term. X42/1 High Ref./Feedb. Value.

### 26-14 Term. X42/1 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the low-voltage value set in parameter 26-10 Terminal X42/1 Low Voltage.

### 26-15 Term. X42/1 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the high-voltage value set in parameter 26-11 Terminal X42/1 High Voltage.

### 26-16 Term. X42/1 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.005 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

This is a first-order digital low-pass filter time constant for suppressing noise in terminal X42/1. A high value of time constant improves dampening, but also increases the time delay through the filter.

### 26-17 Term. X42/1 Live Zero

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter makes it possible to enable the live zero monitoring, for example, where the analog input is the drive control, rather than being used as a decentral I/O system, such as a building management system. If set for temperature and used as feedback, set the unit for either Celsius or Fahrenheit.

<span id="page-541"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

## 5.25.4 26-2* Analog Input X42/3

Parameters for configuring the scaling and limits for analog input terminal X42/3.

### 26-20 Terminal X42/3 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 26-21</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low-voltage value. This analog input scaling value should correspond to the low reference/feedback value set in parameter 26-24 Term. X42/3 Low Ref./Feedb. Value.

### 26-21 Terminal X42/3 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, Par. 26-20 - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high-voltage value. This analog input scaling value should correspond to the high reference/feedback value set in parameter 26-25 Term. X42/3 High Ref./Feedb. Value.

### 26-24 Term. X42/3 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the low-voltage value set in parameter 26-20 Terminal X42/3 Low Voltage.

### 26-25 Term. X42/3 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the high-voltage value set in parameter 26-21 Terminal X42/3 High Voltage.

### 26-26 Term. X42/3 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.005 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-542"></span>

This is a first-order digital low-pass filter time constant for suppressing noise in terminal X42/3. A high value of time constant improves dampening, but also increases the time delay through the filter.

### 26-27 Term. X42/3 Live Zero

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter makes it possible to enable the live zero monitoring, for example, where the analog input is the drive control, rather than being used as a decentral I/O system, such as a building management system. If set for temperature and used as feedback, set the unit for either Celsius or Fahrenheit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

## 5.25.5 26-3* Analog Input X42/5

Parameters for configuring the scaling and limits for analog input terminal X42/5.

### 26-30 Terminal X42/5 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.007 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 26-31</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low-voltage value. This analog input scaling value should correspond to the low reference/feedback value set in parameter 26-34 Term. X42/5 Low Ref./Feedb. Value.

### 26-31 Terminal X42/5 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, Par. 26-30 - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high-voltage value. This analog input scaling value should correspond to the high reference/feedback value set in parameter 26-35 Term. X42/5 High Ref./Feedb. Value.

### 26-34 Term. X42/5 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the low-voltage value set in parameter 26-30 Terminal X42/5 Low Voltage.

<span id="page-543"></span>

### 26-35 Term. X42/5 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the high-voltage value set in parameter 26-31 Terminal X42/5 High Voltage.

### 26-36 Term. X42/5 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.005 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

This is a first-order digital low-pass filter time constant for suppressing noise in terminal X42/5. A high value of time constant improves dampening, but also increases the time delay through the filter.

### 26-37 Term. X42/5 Live Zero

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

This parameter makes it possible to enable the live zero monitoring, for example, where the analog input is the drive control, rather than being used as a decentral I/O system, such as a building management system. If set for temperature and used as feedback, set the unit for either Celsius or Fahrenheit.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

## 5.25.6 26-4* Analog Out X42/7

Parameters for configuring the scaling and output function for analog output terminal X42/7.

### 26-40 Terminal X42/7 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0543-16.png){width=362px}

Set the function of terminal X42/7 as an analog current output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td></td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
</table>
</div>

![](../_img/p0543-19.png){width=702px}

<span id="page-544"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td>0–100 Hz, (0–10 V)</td></tr>
<tr><td>[101]</td><td>Reference Min-Max</td><td>Minimum reference–maximum reference, (0–10 V).</td></tr>
<tr><td>[102]</td><td>Feedback +-200%</td><td>-200%...+200% of parameter 3-03 Maximum Reference (0–10 V)</td></tr>
<tr><td>[103]</td><td>Motor cur. 0–Imax</td><td>0–inverter maximum current (parameter 16-37 Inv. Max. Current), (0–10 V).</td></tr>
<tr><td>[104]</td><td>Torque 0–Tlim</td><td>0–torque limit (parameter 4-16 Torque Limit Motor Mode ), (0–10 V).</td></tr>
<tr><td>[105]</td><td>Torque 0–Tnom</td><td>0–motor rated torque, (0–10 V).</td></tr>
<tr><td>[106]</td><td>Power 0–Pnom</td><td>0–motor rated power, (0–10 V).</td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td>0–speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit [Hz]), (0–10 V).</td></tr>
<tr><td>[108]</td><td>Torque +-160%</td><td></td></tr>
<tr><td>[109]</td><td>Out frq 0-Fmax</td><td></td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[139]</td><td>Bus ctrl</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[147]</td><td>Main act val</td><td></td></tr>
<tr><td>[156]</td><td>Flow rate</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td></td></tr>
</table>
</div>

### 26-41 Terminal X42/7 Min. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the minimum output of the selected analog signal at terminal X42/7 as a percentage of the maximum signal level. For example, if 0 V (or 0 Hz) is required at 25% of the maximum output value, program 25%. Scaling values up to 100% can never be higher than the corresponding setting in parameter 26-42 Terminal X42/7 Max. Scale.

### 26-42 Terminal X42/7 Max. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the maximum output of the selected analog signal at terminal X42/7. Set the value to the maximum value of the voltage signal output. Scale the output to give a voltage lower than 10 V at full scale; or 10 V at an output below 100% of the maximum signal value. If 10 V is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, that is 50%=10 V. If a voltage 0–10 V is required at maximum output, calculate the percentage as follows:

<span id="page-545"></span>

#### that is

### 26-43 Terminal X42/7 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the level of terminal X42/7 if controlled by bus.

### 26-44 Terminal X42/7 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the preset level of terminal X42/7. If a fieldbus and a timeout function are selected in parameter 26-50 Terminal X42/9 Output, the output presets to this level.

## 5.25.7 26-5* Analog Out X42/9

Parameters for configuring the scaling and output function for analog output X42/9.

### 26-50 Terminal X42/9 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the function of terminal X42/9 as an analog current output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td></td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td>0–100 Hz, (0–10 V)</td></tr>
<tr><td>[101]</td><td>Reference Min-Max</td><td>Minimum reference–maximum reference, (0–10 V).</td></tr>
<tr><td>[102]</td><td>Feedback +-200%</td><td>-200%...+200% of parameter 3-03 Maximum Reference (0–10 V)</td></tr>
<tr><td>[103]</td><td>Motor cur. 0–Imax</td><td>0–inverter maximum current (parameter 16-37 Inv. Max. Current), (0–10 V).</td></tr>
<tr><td>[104]</td><td>Torque 0–Tlim</td><td>0–torque limit (parameter 4-16 Torque Limit Motor Mode), (0–10 V).</td></tr>
<tr><td>[105]</td><td>Torque 0–Tnom</td><td>0–motor rated torque, (0–10 V).</td></tr>
<tr><td>[106]</td><td>Power 0–Pnom</td><td>0–motor rated power, (0–10 V).</td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td>0–speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit [Hz]), (0–10 V).</td></tr>
<tr><td>[108]</td><td>Torque +-160%</td><td></td></tr>
<tr><td>[109]</td><td>Out frq 0-Fmax</td><td></td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td>0–100%, (0–10 V).</td></tr>
</table>
</div>

<span id="page-546"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[139]</td><td>Bus ctrl</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[147]</td><td>Main act val</td><td></td></tr>
<tr><td>[156]</td><td>Flow rate</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td></td></tr>
</table>
</div>

![](../_img/p0546-02.png){width=362px}

### 26-51 Terminal X42/9 Min. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the minimum output of the selected analog signal at terminal X42/9 as a percentage of the maximum signal level. For example, if 0 V (or 0 Hz) is required at 25% of the maximum output value, program 25%. Scaling values up to 100% can never be higher than the corresponding setting in parameter 26-52 Terminal X42/9 Max. Scale.

### 26-52 Terminal X42/9 Max. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the maximum output of the selected analog signal at terminal X42/9. Set the value to the maximum value of the voltage signal output. Scale the output to give a voltage lower than 10 V at full scale; or 10 V at an output below 100% of the maximum signal value. If 10 V is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, that is 50%=10 V. If a voltage 0–10 V is required at maximum output, calculate the percentage as follows:

#### that is

### 26-53 Terminal X42/9 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the level of terminal X42/9 if controlled by bus.

### 26-54 Terminal X42/9 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-547"></span>

Holds the preset level of terminal X42/9. If a fieldbus and a timeout function are selected in parameter 26-60 Terminal X42/11 Output, the output presets to this level.

## 5.25.8 26-6* Analog Out X42/11

Parameter for configuring the scaling and output function for analog output terminal X42/11.

### 26-60 Terminal X42/11 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the function of terminal X42/11 as an analog current output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td></td></tr>
<tr><td>[52]</td><td>MCO</td><td></td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td>0–100 Hz, (0–10 V)</td></tr>
<tr><td>[101]</td><td>Reference Min-Max</td><td>Minimum reference–maximum reference, (0–10 V).</td></tr>
<tr><td>[102]</td><td>Feedback +-200%</td><td>-200%...+200% of parameter 3-03 Maximum Reference (0–10 V)</td></tr>
<tr><td>[103]</td><td>Motor cur. 0–Imax</td><td>0–inverter maximum current (parameter 16-37 Inv. Max. Current), (0–10 V).</td></tr>
<tr><td>[104]</td><td>Torque 0–Tlim</td><td>0–torque limit (parameter 4-16 Torque Limit Motor Mode), (0–10 V).</td></tr>
<tr><td>[105]</td><td>Torque 0–Tnom</td><td>0–motor rated torque, (0–10 V).</td></tr>
<tr><td>[106]</td><td>Power 0–Pnom</td><td>0–motor rated power, (0–10 V).</td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td>0–speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter Motor Speed High Limit [Hz]), (0–10 V).</td></tr>
<tr><td>[108]</td><td>Torque +-160%</td><td></td></tr>
<tr><td>[109]</td><td>Out frq 0-Fmax</td><td></td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[139]</td><td>Bus ctrl</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>0–100%, (0–10 V).</td></tr>
<tr><td>[147]</td><td>Main act val</td><td></td></tr>
<tr><td>[156]</td><td>Flow rate</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td></td></tr>
</table>
</div>

### 26-61 Terminal X42/11 Min. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
</table>
</div>

<span id="page-548"></span>

#### Data type: Int16 Change during operation: True

Scale the minimum output of the selected analog signal at terminal X42/11 as a percentage of the maximum signal level. For example, if 0 V (or 0 Hz) is required at 25% of the maximum output value, program 25%. Scaling values up to 100% can never be higher than the corresponding setting in parameter 26-62 Terminal X42/11 Max. Scale.

### 26-62 Terminal X42/11 Max. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the maximum output of the selected analog signal at terminal X42/11. Set the value to the maximum value of the voltage signal output. Scale the output to give a voltage lower than 10 V at full scale; or 10 V at an output below 100% of the maximum signal value. If 10 V is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, that is 50%=10 V. If a voltage 0–10 V is required at maximum output, calculate the percentage as follows:

that is

### 26-63 Terminal X42/11 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the level of terminal X42/11 if controlled by bus.

### 26-64 Terminal X42/11 Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the preset level of terminal X42/11. If a fieldbus and a timeout function are selected, the output presets to this level.
