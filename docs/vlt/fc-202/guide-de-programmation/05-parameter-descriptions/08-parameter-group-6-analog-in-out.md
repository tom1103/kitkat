# 5.8 Parameter Group 6- Analog In/Out

## 5.8.1 6-0* Analog I/O Mode

Parameter group for setting up the analog I/O configuration.

The drive is equipped with 2 analog inputs:

- Terminal 53

- Terminal 54

The analog inputs can be allocated freely to either voltage (0–10 V) or current input (0/4–20 mA).

**NOTE:** Thermistors may be connected to either an analog or a digital input.

### 6-00 Live Zero Timeout Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 99 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the live zero timeout in s. Live zero timeout time is active for analog inputs, that is terminal 53 or terminal 54, used as reference or feedback sources. If the reference signal value associated with the selected current input drops below 50% of the value set in:

- Parameter 6-10 Terminal 53 Low Voltage

- Parameter 6-12 Terminal 53 Low Current

- Parameter 6-20 Terminal 54 Low Voltage

- Parameter 6-22 Terminal 54 Low Current

for a time period longer than the time set in parameter 6-00 Live Zero Timeout Time, the function selected in parameter 6-01 Live Zero Timeout Function is activated.

### 6-01 Live Zero Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the timeout function. If the input signal on terminal 53 or 54 is below 50% of the value in

- Parameter 6-10 Terminal 53 Low Voltage

<span id="page-186"></span>

- Parameter 6-12 Terminal 53 Low Current

- Parameter 6-20 Terminal 54 Low Voltage

- Parameter 6-22 Terminal 54 Low Current

for a time period defined in parameter 6-00 Live Zero Timeout Time, the function set in parameter 6-01 Live Zero Timeout Function is

activated. If several timeouts occur simultaneously, the drive prioritizes the timeout functions as follows:

- Parameter 6-01 Live Zero Timeout Function

- Parameter 8-04 Control Word Timeout Function

![](../_img/p0186-08.png){width=703px}

![](../_img/p0186-09.png){width=683px}

**Figure 63: Live Zero Conditions**

### 6-02 Emergency Mode Live Zero Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the timeout function when emergency mode is active. The function set in this parameter is activated if the input signal on analog inputs is below 50% of the low value for a period defined in parameter 6-00 Live Zero Timeout Time.

<span id="page-187"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Freeze output</td><td>Frozen at the present value.</td></tr>
<tr><td>[2]</td><td>Stop</td><td>Overruled to stop.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Overruled to jog speed.</td></tr>
<tr><td>[4]</td><td>Max. speed</td><td>Overruled to maximum speed.</td></tr>
</table>
</div>

## 5.8.2 6-1* Analog Input 1

Parameters for configuring the scaling and limits for analog input 1 (terminal 53).

### 6-10 Terminal 53 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 6-11 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low voltage value. This analog input scaling value should correspond to the minimum reference value set in parameter 6-14 Terminal 53 Low Ref./Feedb. Value.

### 6-11 Terminal 53 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, par. 6-10 V - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high voltage value. This analog input scaling value should correspond to the high reference feedback value set in parameter 6-15 Terminal 53 High Ref./Feedb. Value.

### 6-12 Terminal 53 Low Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>4 mA</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 6-13 mA</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-5</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low current value. This reference signal should correspond to the minimum reference value, set in parameter 3-02 Minimum Reference. Set the value to exceed 2 mA to activate the live zero timeout function in parameter 6-01 Live Zero Timeout Function.

### 6-13 Terminal 53 High Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20 mA</td><td><strong>Parameter type:</strong></td><td>Range, par. 6-12 mA - 20 mA</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-5</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high current value corresponding to the high reference/feedback set in parameter 6-15 Terminal 53 High Ref./Feedb. Value.

### 6-14 Terminal 53 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
</table>
</div>

![](../_img/p0187-18.png){width=702px}

<span id="page-188"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the low voltage/low current set in parameter 6-10 Terminal 53 Low Voltage and parameter 6-12 Terminal 53 Low Current.

### 6-15 Terminal 53 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the maximum reference feedback value set in parameter 6-11 Terminal 53 High Voltage and parameter 6-13 Terminal 53 High Current.

### 6-16 Terminal 53 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.005 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This constant is a first-order digital low-pass filter time for suppressing electrical noise in terminal 53. A high value improves dampening but also increases the delay through the filter.

### 6-17 Terminal 53 Live Zero

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Disables the live zero monitoring, for example, if the analog outputs are used as part of a decentral I/O system (if these are used to feed a building management system with data, and not as part of any control functions related to the drive).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

## 5.8.3 6-2* Analog Input 2

Parameters for configuring the scaling and limits for analog input 2 (terminal 54).

### 6-20 Terminal 54 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 6-21 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-189"></span>

Enter the low voltage value. This analog input scaling value should correspond to the minimum reference value set in parameter 3-02 Minimum Reference.

### 6-21 Terminal 54 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, par. 6-20 V - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high voltage value. This analog input scaling value should correspond to the high reference feedback value set in parameter 6-25 Terminal 54 High Ref./Feedb. Value.

### 6-22 Terminal 54 Low Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>4 mA</td><td><strong>Parameter type:</strong></td><td>Range,0 - par. 6-23 mA</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-5</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low current value. This reference signal should correspond to the minimum reference value, set in parameter 3-02 Minimum Reference. Enter the value that exceeds 2 mA to activate the live zero timeout function in parameter 6-01 Live Zero Timeout Function.

### 6-23 Terminal 54 High Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>20 mA</td><td><strong>Parameter type:</strong></td><td>Range, par. 6-22 mA - 20 mA</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-5</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high current value corresponding to the high reference feedback value set in parameter 6-25 Terminal 54 High Ref./Feedb. Value.

### 6-24 Terminal 54 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 -999999.999</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the minimum reference feedback value set in parameter 3-02 Minimum Reference.

### 6-25 Terminal 54 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ReferenceFeedbackUnit</td><td><strong>Parameter type:</strong></td><td>-999999.999 - 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the maximum reference feedback value set in parameter 3-03 Maximum Reference.

### 6-26 Terminal 54 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.005 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 10 s</td></tr>
</table>
</div>

<span id="page-190"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal 54. Increasing the value improves dampening but also increases the time delay through the filter.

### 6-27 Terminal 54 Live Zero

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Disables the live zero monitoring, for example, if the analog outputs are used as part of a decentral I/O system (if these are uesd to feed a building management system with data, and not as part of any control functions related to the drive).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

## 5.8.4 6-3* Analog Input X30/11

Parameter group for configuring the scale and limits for analog input 3 (X30/11) placed on VLT® General Purpose I/O MCB 101.

### 6-30 Terminal X30/11 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 6-31 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the low reference feedback value (set in parameter 6-34 Term. X30/11 Low Ref./ Feedb. Value).

### 6-31 Terminal X30/11 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, par. 6-30 V - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the high reference feedback value (set in parameter  6-35 Term. X30/11 High Ref./ Feedb. Value).

### 6-34 Term. X30/11 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ReferenceFeedbackUnit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-191"></span>

Sets the analog input scaling value to correspond to the low voltage value (set in parameter 6-30 Terminal X30/11 Low Voltage).

### 6-35 Term. X30/11 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ReferenceFeedbackUnit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the high-voltage value (set in parameter 6-31 Terminal X30/11 High Voltage).

### 6-36 Term. X30/11 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.005 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X30/11. Increasing the value improves dampening but also increases the time delay through the filter.

### 6-37 Terminal X30/11 Live Zero

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Disables the live zero monitoring, for example, if the analog outputs are used as part of a decentral I/O system (when an analog output does not fulfill any control function, but feeds a data storage device).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

## 5.8.5 6-4* Analog Input X30/12

Parameter group for configuring the scale and limits for analog input 4 (X30/12) placed on VLT® General Purpose I/O MCB 101.

### 6-40 X30/12 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 6-41 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the low reference feedback value set in parameter 6-44 Term. X30/12 Low Ref./ Feedb. Value.

<span id="page-192"></span>

### 6-41 Terminal X30/12 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, par. 6-40 V - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the high reference feedback value set in parameter 6-45 Term. X30/12 High Ref./ Feedb. Value.

### 6-44 Term. X30/12 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 ReferenceFeedbackUnit</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog output scaling value to correspond to the low voltage value set in parameter 6-40 Terminal X30/12 Low Voltage.

### 6-45 Term. X30/12 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100 ReferenceFeedbackValue</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackValue</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the high voltage value set in parameter 6-41 Terminal X30/12 High Voltage.

### 6-46 X30/12 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.005 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.005 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X30/12. Increasing the value improves dampening but also increases the time delay through the filter.

### 6-47 Terminal X30/12 Live Zero

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Enabled</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Disables the live zero monitoring, for example, if the analog outputs are used as part of a decentral I/O system (when an analog output does not fulfill any control function, but feeds a data storage device).

<span id="page-193"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Disabled</td><td></td></tr>
<tr><td>[1]*</td><td>Enabled</td><td></td></tr>
</table>
</div>

## 5.8.6 6-5* Analog Output 1

Parameters for configuring the scaling and limits for analog output 1 (terminal 42). Analog outputs are current outputs: 0/4–20 mA. Common terminal (terminal 39) is the same terminal and has the same electrical potential for analog common and digital common connection. Resolution on the analog output is 12 bit.

### 6-50 Terminal 42 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[100] Output freq. 0–100</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

**NOTE:** Values for setting the minimum reference are found in parameter 3-02 Minimum Reference and values for maximum reference are found in parameter 3-03 Maximum Reference.

Select the function of terminal 42 as an analog current output. A motor current of 20 mA corresponds to IMAX.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>There is no signal on the analog output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[100]*</td><td>Output freq. 0–100</td><td>0–100 Hz (0–20 mA).</td></tr>
<tr><td>[101]</td><td>Reference min-max</td><td>Minimum reference - maximum reference (0–20 mA).</td></tr>
<tr><td>[102]</td><td>Feedback ±200%</td><td>-200% to + 200% of parameter 3-03 Maximum Reference (0–<br>20 mA).</td></tr>
<tr><td>[103]</td><td>Motor cur. 0–Imax</td><td>0–Inverter maximum current (parameter 16-37 Inv. Max. Current), (0–20 mA).</td></tr>
<tr><td>[104]</td><td>Torque 0–Tlim</td><td>0–Torque limit (parameter 4-16 Torque Limit Motor Mode), (0–<br>20 mA).</td></tr>
<tr><td>[105]</td><td>Torque 0–Tnom</td><td>0–Motor rated torque (0–20 mA).</td></tr>
<tr><td>[106]</td><td>Power 0–Pnom</td><td>0–Motor rated power (0–20 mA).</td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td>0–Speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit [Hz], 0—20 mA.</td></tr>
<tr><td>[108]</td><td>Torque ±160%</td><td>0–20 mA.</td></tr>
<tr><td>[109]</td><td>Out frq 0–fmax</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td>0–100% (0–20 mA).</td></tr>
</table>
</div>

<span id="page-194"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[116]</td><td>Cascade reference</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
<tr><td>[130]</td><td>Out frq 0–100 4–20mA</td><td>0–100 Hz.</td></tr>
<tr><td>[131]</td><td>Reference 4–20mA</td><td>Minimum reference–maximum reference.</td></tr>
<tr><td>[132]</td><td>Feedback 4–20mA</td><td>-200% to 200% of parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[133]</td><td>Motor cur. 4–20mA</td><td>0–Inverter maximum current (parameter 16-37 Inv. Max. Current).</td></tr>
<tr><td>[134]</td><td>Torq.0–lim 4–20mA</td><td>0–Torque limit (parameter 4-16 Torque Limit Motor Mode).</td></tr>
<tr><td>[135]</td><td>Torq.0–nom 4–20mA</td><td>0–Motor rated torque.</td></tr>
<tr><td>[136]</td><td>Power 4–20mA</td><td>0–Motor rated power.</td></tr>
<tr><td>[137]</td><td>Speed 4–20mA</td><td>0–Speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit (Hz).</td></tr>
<tr><td>[138]</td><td>Torque 4–20mA</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[139]</td><td>Bus ctrl</td><td>0–100% (0–20 mA)</td></tr>
<tr><td>[140]</td><td>Bus ctrl 4–20mA</td><td>0–100%</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>0–100% (0–20 mA)</td></tr>
<tr><td>[142]</td><td>Bus ctrl t.o. 4–20mA</td><td>0–100%</td></tr>
<tr><td>[143]</td><td>Ext. CL 1 4–20mA</td><td>0–100%</td></tr>
<tr><td>[144]</td><td>Ext. CL 2 4–20mA</td><td>0–100%</td></tr>
<tr><td>[145]</td><td>Ext. CL 3 4–20mA</td><td>0–100%</td></tr>
<tr><td>[146]</td><td>Cascade ref. 4–20mA</td><td></td></tr>
<tr><td>[147]</td><td>Main act val</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[148]</td><td>Main act val 4–20mA</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[150]</td><td>Out frq 0–Fmax 4–20mA</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[156]</td><td>Flow rate</td><td></td></tr>
<tr><td>[157]</td><td>Flow rate 4–20mA</td><td></td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[210]</td><td>Sensorless signal</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td>With this parameter selected, the terminal output shows the scaled DC-link voltage. See also the next 2 tables and the following drawing.</td></tr>
<tr><td>[255]</td><td>DC link 4–20mA</td><td>The function is the same as [254] DC Link 0–20 mA.</td></tr>
</table>
</div>

<span id="page-195"></span>

**Table 32: Relationship Between the DC-ink Voltage and the Terminal Output**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>DC-link voltage (V)</strong></th><th><strong>Terminal output</strong></th></tr>
<tr><td>V ≤undervoltage limit</td><td>0%</td></tr>
<tr><td>V ≥overvoltage limit</td><td>100%</td></tr>
<tr><td>Voltage within range:<br>Undervoltage &lt;V&lt;Overvoltage</td><td>Linearly interpolated</td></tr>
</table>
</div>

**Table 33: Undervoltage and Overvoltage Limits for Different Drive Sizes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Drive size</strong></th><th><strong>Unervoltage limit [V]</strong></th><th><strong>Overvoltage limit [V]</strong></th></tr>
<tr><td>T2/S2</td><td>185</td><td>410</td></tr>
<tr><td>T4/S4</td><td>373</td><td>855</td></tr>
<tr><td>T6/T7</td><td>553</td><td>1130</td></tr>
</table>
</div>

**Figure 64: The Analog Output of Terminal 42 on the T4 Drive with Option [254] DC Link 0–20 mA Selected**

![](../_img/p0195-06.png){width=703px}

### 6-51 Terminal 42 Output Min Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale for the minimum output (0 mA or 4 mA) of the analog signal at terminal 42. Set the value to be the percentage of the full range of the variable selected in parameter 6-50 Terminal 42 Output.

### 6-52 Terminal 42 Output Max Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-196"></span>

Scale the maximum output of the selected analog signal at terminal 42. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale; or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value 0–100% of the full-scale output, program the percentage value in the parameter, that is 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows: 20 mA/desired maximum current x 100%

![](../_img/p0196-02.png){width=683px}

**Figure 65: Output Maximum Scale**

**Example 1**

Variable value = output frequency, range = 0–100 Hz.

Range needed for output = 0–50 Hz.

Output signal 0 mA or 4 mA is needed at 0 Hz (0% of range). Set parameter 6-51 Terminal 42 Output Min Scale to 0%.

Output signal 20 mA is needed at 50 Hz (50% of range). Set parameter 6-52 Terminal 42 Output Max Scale to 50%.

![](../_img/p0196-09.png){width=683px}

**Figure 66: Example 1**

### Example 2

Variable = feedback, range = -200% to +200%.

Range needed for output = 0–100%.

<span id="page-197"></span>

Output signal 0 mA or 4 mA is needed at 0% (50% of range). Set parameter 6-51 Terminal 42 Output Min Scale to 50%.

Output signal 20 mA is needed at 100% (75% of range). Set parameter 6-52 Terminal 42 Output Max Scale to 75%.

![](../_img/p0197-03.png){width=682px}

**Example 3**

Variable value = reference, range = minimum reference–maximum reference.

Range needed for output = minimum reference (0%)–maximum reference (100%), 0–10 mA.

Output signal 0 mA or 4 mA is needed at minimum reference. Set parameter 6-51 Terminal 42 Output Min Scale to 0%.

Output signal 10 mA is needed at maximum reference (100% of range). Set parameter 6-52 Terminal 42 Output Max Scale to 200%. (20 mA/10 mA x 100% = 200%).

![](../_img/p0197-09.png){width=682px}

**Figure 68: Example 3**

### 6-53 Term 42 Output Bus Ctrl

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0197-13.png){width=701px}

<span id="page-198"></span>

Holds the level of output 42 if controlled by bus.

### 6-54 Term 42 Output Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the preset level of output 42. If a timeout function is selected in parameter 6-50 Terminal 42 Output, the output is preset to this level if a fieldbus timeout occurs.

### 6-55 Analog Output Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The following readout parameters from selection in parameter 6-50 Terminal 42 Output have a filter selected when parameter 6-55 Analog Output Filter is on.

**Table 34: Readout Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Selection</strong></th><th><strong>0–20 mA</strong></th><th><strong>4–20 mA</strong></th></tr>
<tr><td>Motor current (Imax)</td><td>[103]</td><td>[133]</td></tr>
<tr><td>Torque limit (0–Tlim)</td><td>[104]</td><td>[134]</td></tr>
<tr><td>Rated torque (0–Tnom)</td><td>[105]</td><td>[135]</td></tr>
<tr><td>Power (0–Pnom)</td><td>[106]</td><td>[136]</td></tr>
<tr><td>Speed (0–Speedmax)</td><td>[107]</td><td>[137]</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td>Filter off.</td></tr>
<tr><td>[1]</td><td>On</td><td>Filter on.</td></tr>
</table>
</div>

## 5.8.7 6-6* Analog Output X30/8

Analog outputs are current outputs: 0/4–20 mA. Common terminal (terminal X30/8) is the same terminal and electrical potential for analog common connection. Resolution on the analog output is 12 bit.

### 6-60 Terminal X30/8 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function of terminal X30/8 as an analog current output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>There is no signal on the output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
</table>
</div>

![](../_img/p0198-16.png){width=702px}

<span id="page-199"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td>0–100 Hz (0–20 mA).</td></tr>
<tr><td>[101]</td><td>Reference min-max</td><td>Minimum reference - maximum reference (0–20 mA).</td></tr>
<tr><td>[102]</td><td>Feedback ±200%</td><td>-200% to + 200% of parameter 3-03 Maximum Reference (0–<br>20 mA).</td></tr>
<tr><td>[103]</td><td>Motor cur. 0–Imax</td><td>0–Inverter maximum current (parameter 16-37 Inv. Max. Current), (0–20 mA).</td></tr>
<tr><td>[104]</td><td>Torque 0–Tlim</td><td>0–Torque limit (parameter 4-16 Torque Limit Motor Mode), (0–<br>20 mA).</td></tr>
<tr><td>[105]</td><td>Torque 0–Tnom</td><td>0–Motor rated torque (0–20 mA).</td></tr>
<tr><td>[106]</td><td>Power 0–Pnom</td><td>0–Motor rated power (0–20 mA).</td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td>0–Speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit [Hz], 0—20 mA.</td></tr>
<tr><td>[108]</td><td>Torque ±160%</td><td>0–20 mA.</td></tr>
<tr><td>[109]</td><td>Out frq 0–fmax</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[116]</td><td>Cascade reference</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
<tr><td>[130]</td><td>Out frq 0–100 4–20mA</td><td>0–100 Hz.</td></tr>
<tr><td>[131]</td><td>Reference 4–20mA</td><td>Minimum reference–maximum reference.</td></tr>
<tr><td>[132]</td><td>Feedback 4–20mA</td><td>-200% to 200% of parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[133]</td><td>Motor cur. 4–20mA</td><td>0–Inverter maximum current (parameter 16-37 Inv. Max. Current).</td></tr>
<tr><td>[134]</td><td>Torq.0–lim 4–20mA</td><td>0–Torque limit (parameter 4-16 Torque Limit Motor Mode).</td></tr>
<tr><td>[135]</td><td>Torq.0–nom 4–20mA</td><td>0–Motor rated torque.</td></tr>
<tr><td>[136]</td><td>Power 4–20mA</td><td>0–Motor rated power.</td></tr>
<tr><td>[137]</td><td>Speed 4–20mA</td><td>0–Speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit (Hz).</td></tr>
<tr><td>[138]</td><td>Torque 4–20mA</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[139]</td><td>Bus ctrl</td><td>0–100% (0–20 mA)</td></tr>
<tr><td>[140]</td><td>Bus ctrl 4–20mA</td><td>0–100%</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>0–100% (0–20 mA)</td></tr>
<tr><td>[142]</td><td>Bus ctrl t.o. 4–20mA</td><td>0–100%</td></tr>
<tr><td>[143]</td><td>Ext. CL 1 4–20mA</td><td>0–100%</td></tr>
<tr><td>[144]</td><td>Ext. CL 2 4–20mA</td><td>0–100%</td></tr>
</table>
</div>

![](../_img/p0199-02.png){width=701px}

<span id="page-200"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[145]</td><td>Ext. CL 3 4–20mA</td><td>0–100%</td></tr>
<tr><td>[146]</td><td>Cascade ref. 4–20mA</td><td></td></tr>
<tr><td>[147]</td><td>Main act val</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[148]</td><td>Main act val 4–20mA</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[150]</td><td>Out frq 0–Fmax 4–20mA</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[156]</td><td>Flow rate</td><td></td></tr>
<tr><td>[157]</td><td>Flow rate 4–20mA</td><td></td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[210]</td><td>Sensorless signal</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td>With this parameter selected, the terminal output shows the scaled DC-link voltage. See also the tables and the illustration in parameter 6-50 Terminal 42 Output.</td></tr>
<tr><td>[255]</td><td>DC link 4–20mA</td><td>The function is the same as [254] DC Link 0–20 mA.</td></tr>
</table>
</div>

### 6-61 Terminal X30/8 Min. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scales the minimum output of the selected analog signal on terminal X30/8. Scale the minimum value as a percentage of the maximum signal value. For example, enter the value 25% if the output should be 0 mA at 25% of the maximum output value. The value cannot exceed the corresponding setting in parameter 6-62 Terminal X30/8 Max. Scale if the value is below 100%. This parameter is active when VLT® General Purpose I/O MCB 101 is mounted in the drive.

### 6-62 Terminal X30/8 Max. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scales the maximum output of the selected analog signal on terminal X30/8. Scale the value to the required maximum value of the current signal output. Scale the output to give a lower current than 20 mA at full scale or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the fullscale output, program the percentage value in the parameter, that is 50%=20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows: 20 mA/desired maximum current x 100%

### 6-63 Terminal X30/8 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
</table>
</div>

![](../_img/p0200-10.png){width=701px}

<span id="page-201"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the level of output X30/8 if controlled by bus.

### 6-64 Terminal X30/8 Output Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the preset level of output X30/8. If a timeout function is selected in parameter 6-60 Terminal X30/8 Output, the output is preset to this level if a fieldbus timeout occurs.

## 5.8.8 6-7* Analog Output X45/1

Parameters for configuring the scaling and limits for analog output 3, terminal X45/1. Analog outputs are current outputs: 0/4–20 mA. Resolution on the analog output is 11 bit.

### 6-70 Terminal X45/1 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the output of terminal X45/1 of VLT® Extended Relay Card MCB 113.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>There is not signal on the analog output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td>0–100 Hz (0–20 mA).</td></tr>
<tr><td>[101]</td><td>Reference min-max</td><td>Minimum reference - maximum reference (0–20 mA).</td></tr>
<tr><td>[102]</td><td>Feedback ±200%</td><td>-200% to + 200% of parameter 3-03 Maximum Reference (0–<br>20 mA).</td></tr>
<tr><td>[103]</td><td>Motor cur. 0–Imax</td><td>0–Inverter maximum current (parameter 16-37 Inv. Max. Current), (0–20 mA).</td></tr>
<tr><td>[104]</td><td>Torque 0–Tlim</td><td>0–Torque limit (parameter 4-16 Torque Limit Motor Mode), (0–<br>20 mA).</td></tr>
<tr><td>[105]</td><td>Torque 0–Tnom</td><td>0–Motor rated torque (0–20 mA).</td></tr>
<tr><td>[106]</td><td>Power 0–Pnom</td><td>0–Motor rated power (0–20 mA).</td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td>0–Speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit [Hz], 0—20 mA).</td></tr>
<tr><td>[108]</td><td>Torque ±160%</td><td>0–20 mA.</td></tr>
<tr><td>[109]</td><td>Out frq 0–fmax</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td>0–100% (0–20 mA).</td></tr>
</table>
</div>

<span id="page-202"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[116]</td><td>Cascade reference</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
<tr><td>[130]</td><td>Out frq 0–100 4–20mA</td><td>0–100 Hz.</td></tr>
<tr><td>[131]</td><td>Reference 4–20mA</td><td>Minimum reference–maximum reference.</td></tr>
<tr><td>[132]</td><td>Feedback 4–20mA</td><td>-200% to 200% of parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[133]</td><td>Motor cur. 4–20mA</td><td>0–Inverter maximum current (parameter 16-37 Inv. Max. Current).</td></tr>
<tr><td>[134]</td><td>Torq.0–lim 4–20mA</td><td>0–Torque limit (parameter 4-16 Torque Limit Motor Mode).</td></tr>
<tr><td>[135]</td><td>Torq.0–nom 4–20mA</td><td>0–Motor rated torque.</td></tr>
<tr><td>[136]</td><td>Power 4–20mA</td><td>0–Motor rated power.</td></tr>
<tr><td>[137]</td><td>Speed 4–20mA</td><td>0–Speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit (Hz).</td></tr>
<tr><td>[138]</td><td>Torque 4–20mA</td><td></td></tr>
<tr><td>[139]</td><td>Bus ctrl</td><td>0–100% (0–20 mA)</td></tr>
<tr><td>[140]</td><td>Bus ctrl 4–20mA</td><td>0–100%</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>0–100% (0–20 mA)</td></tr>
<tr><td>[142]</td><td>Bus ctrl t.o. 4–20mA</td><td>0–100%</td></tr>
<tr><td>[143]</td><td>Ext. CL 1 4–20mA</td><td>0–100%</td></tr>
<tr><td>[144]</td><td>Ext. CL 2 4–20mA</td><td>0–100%</td></tr>
<tr><td>[145]</td><td>Ext. CL 3 4–20mA</td><td>0–100%</td></tr>
<tr><td>[146]</td><td>Cascade ref. 4–20mA</td><td></td></tr>
<tr><td>[147]</td><td>Main act val</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[148]</td><td>Main act val 4–20mA</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[150]</td><td>Out frq 0–Fmax 4–20mA</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[156]</td><td>Flow rate</td><td></td></tr>
<tr><td>[157]</td><td>Flow rate 4–20mA</td><td></td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[210]</td><td>Sensorless signal</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td>With this parameter selected, the terminal output shows the scaled DC-link voltage. See also the tables and illustration in parameter 6-50 Terminal 42 Output.</td></tr>
<tr><td>[255]</td><td>DC link 4–20mA</td><td>The function is the same as [254] DC Link 0–20 mA.</td></tr>
</table>
</div>

<span id="page-203"></span>

### 6-71 Terminal X45/1 Min. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the minimum output of the selected analog signal at terminal X45/1 as a percentage of the maximum signal value. For example, if 0 mA (or 0 Hz) is required at 25% of the maximum output value, then program 25%. Scaling values up to 100% cannot exceed the corresponding setting in parameter 6-72 Terminal X45/1 Max. Scale.

### 6-72 Terminal X45/1 Max. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the maximum output of the selected analog signal at terminal X45/1. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale, or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, for example 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows (example where required maximum output is 10 mA):

####=

![](../_img/p0203-08.png){width=682px}

**Figure 69: Output Maximum Scale**

### 6-73 Terminal X45/1 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the level of analog output 3 (terminal X45/1) if controlled by bus.

### 6-74 Terminal X45/1 Output Timeout Preset

![](../_img/p0203-14.png){width=703px}

<span id="page-204"></span>

**Setup:** 1 setup **Conversion index:** -2 **Data type:** Uint16 **Change during operation:** True

Holds the preset level of analog output 3 (terminal X45/1). If there is a fieldbus timeout and a timeout function is selected in parameter 6-70 Terminal X45/1 Output, the output is preset to this level.

## 5.8.9 6-8* Analog Output X45/3

Parameters for configuring the scaling and limits for analog input 4 (terminal X45/3). Analog outputs are current outputs: 0/4–20 mA. Resolution on the analog output is 11 bits.

### 6-80 Terminal X45/3 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No operation</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the output of terminal X45/3 of VLT® Extended Relay Card MCB 113.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>There is no signal on the analog output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[100]</td><td>Output freq. 0–100</td><td>0–100 Hz (0–20 mA).</td></tr>
<tr><td>[101]</td><td>Reference min-max</td><td>Minimum reference - maximum reference (0–20 mA).</td></tr>
<tr><td>[102]</td><td>Feedback ±200%</td><td>-200% to + 200% of parameter 3-03 Maximum Reference (0–<br>20 mA).</td></tr>
<tr><td>[103]</td><td>Motor cur. 0–Imax</td><td>0–Inverter maximum current (parameter 16-37 Inv. Max. Current), (0–20 mA).</td></tr>
<tr><td>[104]</td><td>Torque 0–Tlim</td><td>0–Torque limit (parameter 4-16 Torque Limit Motor Mode), (0–<br>20 mA).</td></tr>
<tr><td>[105]</td><td>Torque 0–Tnom</td><td>0–Motor rated torque (0–20 mA).</td></tr>
<tr><td>[106]</td><td>Power 0–Pnom</td><td>0–Motor rated power (0–20 mA).</td></tr>
<tr><td>[107]</td><td>Speed 0–HighLim</td><td>0–Speed high limit (parameter 4-13 Motor Speed High Limit [RPM] and parameter 4-14 Motor Speed High Limit [Hz], 0—20 mA.</td></tr>
<tr><td>[108]</td><td>Torque ±160%</td><td>0–20 mA.</td></tr>
<tr><td>[109]</td><td>Out frq 0–fmax</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>Ext. closed loop 1</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[114]</td><td>Ext. closed loop 2</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[115]</td><td>Ext. closed loop 3</td><td>0–100% (0–20 mA).</td></tr>
<tr><td>[116]</td><td>Cascade reference</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20 mA</td><td></td></tr>
</table>
</div>

<span id="page-205"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[130]|Out frq 0–100 4–20mA|0–100 Hz.|
|[131]|Reference 4–20mA|Minimum reference–maximum reference.|
|[132]|Feedback 4–20mA|-200% to 200% of parameter3-03 Maximum Reference.|
|[133]|Motor cur. 4–20mA|0–Inverter maximum current (parameter16-37 Inv. Max. Current).|
|[134]|Torq.0–lim 4–20mA|0–Torque limit (parameter4-16 Torque Limit Motor Mode).|
|[135]|Torq.0–nom 4–20mA|0–Motor rated torque.|
|[136]|Power 4–20mA|0–Motor rated power.|
|[137]|Speed 4–20mA|0–Speed high limit (parameter4-13 Motor Speed High Limit [RPM]<br>and parameter4-14 Motor Speed High Limit (Hz).|
|[138]|Torque 4–20mA|Torque reference related to 160% torque.|
|[139]|Bus ctrl|0–100% (0–20 mA)|
|[140]|Bus ctrl 4–20mA|0–100%|
|[141]|Bus ctrl t.o.|0–100% (0–20 mA)|
|[142]|Bus ctrl t.o. 4–20mA|0–100%|
|[143]|Ext. CL 1 4–20mA|0–100%|
|[144]|Ext. CL 2 4–20mA|0–100%|
|[145]|Ext. CL 3 4–20mA|0–100%|
|[146]|Cascade ref. 4–20mA||
|[147]|Main act val||
|[148]|Main act val 4–20mA||
|[150]|Out frq 0–Fmax4–20mA|0 Hz = 0 mA, parameter4-19 Max Output Frequency= 20 mA.|
|[156]|Flow rate||
|[157]|Flow rate 4–20mA||
|[184]|Mirror AI53 mA||
|[185]|Mirror AI54 mA||
|[210]|Sensorless signal||
|[254]|DC link|With this parameter selected, the terminal output shows the<br>scaled DC-link voltage. See also the tables and illustration in<br>parameter6-50 Terminal 42 Output.|
|[255]|DC link 4–20mA|The function is the same as[254] DC Link 0–20 mA.|
|**6-81 Terminal**|**X45/3 Min. Scale**||

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-206"></span>

Scales the minimum output of the selected analog signal on terminal X45/3. Scale the minimum value as a percentage of the maximum signal value, for example, 0 mA (or 0 Hz) is required at 25% of the maximum output value and 25% is programmed. The value cannot exceed the corresponding setting in parameter 6-82 Terminal X45/3 Max. Scale if the value is below 100%. This parameter is active when VLT® Extended Relay Card MCB 113 is mounted in the drive.

### 6-82 Terminal X45/3 Max. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the maximum output of the selected analog signal at terminal X45/3. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale, or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, for example 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows (example where required maximum output is 10 mA):
=

### 6-83 Terminal X45/3 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the level of analog output 4 (terminal X45/3) if controlled by bus.

### 6-84 Terminal X45/3 Output Timeout Preset

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the preset level of output 4 (X45/3). If there is a fieldbus timeout and a timeout function is selected in parameter 6-80 Terminal X45/3 Output, the output is preset to this level.
