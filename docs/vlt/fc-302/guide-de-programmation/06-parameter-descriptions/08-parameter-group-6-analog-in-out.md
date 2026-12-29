# 6.8 Parameter Group 6- Analog In/Out

## 6.8.1 6-0* Analog I/O Mode

The analog inputs can be allocated to be either voltage (FC 301: 0–10 V, FC 302: 0 to ±10 V) or current input (0/4–20 mA).

NOTE: Thermistors may be connected to either an analog or a digital input.

### 6-00 Live Zero Timeout Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 99 s</td></tr>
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

- Parameter 6-12 Terminal 53 Low Current

- Parameter 6-20 Terminal 54 Low Voltage

- Parameter 6-22 Terminal 54 Low Current

<span id="page-272"></span>

for a time period defined in parameter 6-00 Live Zero Timeout Time, then the function set in parameter 6-01 Live Zero Timeout Function is activated. If several timeouts occur simultaneously, the drive prioritizes the timeout functions as follows:

- Parameter 6-01 Live Zero Timeout Function

#### Parameter 8-04 Control Word Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Off</td><td></td></tr>
<tr><td>[1]</td><td>Freeze output</td><td>Frozen at the present value.</td></tr>
<tr><td>[2]</td><td>Stop</td><td>Overruled to stop.</td></tr>
<tr><td>[3]</td><td>Jogging</td><td>Overruled to jog speed.</td></tr>
<tr><td>[4]</td><td>Max. speed</td><td>Overruled to maximum speed.</td></tr>
<tr><td>[5]</td><td>Stop and trip</td><td>Overruled to stop with subsequent trip.</td></tr>
<tr><td>[20]</td><td>Coast</td><td></td></tr>
<tr><td>[21]</td><td>Coast and trip</td><td></td></tr>
<tr><td>[30]</td><td>Warning only</td><td></td></tr>
</table>
</div>

### 6-02 Emergency Mode Live Zero Timeout Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the timeout function when emergency mode is active. The function set in this parameter is activated if the input signal on analog inputs is below 50% of the low value for a period defined in parameter 6-00 Live Zero Timeout Time.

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

## 6.8.2 6-1* Analog Input 1

Parameters for configuring the scaling and limits for analog input 1 (terminal 53).

<span id="page-273"></span>

![](../_img/p0273-01.png){width=682px}

**Figure 73: Analog Input 1**

### 6-10 Terminal 53 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -10.00 - par. 6-11 V</td></tr>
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
<tr><td><strong>Default value:</strong></td><td>0.14 mA</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 6-13 mA</td></tr>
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

<span id="page-274"></span>

### 6-14 Terminal 53 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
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
<tr><td><strong>Default value:</strong></td><td>0.001 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This constant is a first-order digital low-pass filter time for suppressing electrical noise in terminal 53. A high value improves dampening but also increases the delay through the filter.

## 6.8.3 6-2* Analog Input 2

This parameter group contains parameters for configuring the scaling and limits for analog input 2 (terminal 54).

### 6-20 Terminal 54 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -10 - par. 6-21 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the low voltage value. This analog input scaling value should correspond to the minimum reference value set in parameter 3-02 Minimum Reference.

### 6-21 Terminal 54 High Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>10 V</td><td><strong>Parameter type:</strong></td><td>Range, par. 6-20 V - 10 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
</table>
</div>

<span id="page-275"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the high voltage value. This analog input scaling value should correspond to the high reference feedback value set in parameter 6-25 Terminal 54 High Ref./Feedb. Value.

### 6-22 Terminal 54 Low Current

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 6-23 mA</td></tr>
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

6-24 Terminal 54 Low Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the minimum reference feedback value set in parameter 3-02 Minimum Reference.

### 6-25 Terminal 54 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the analog input scaling value that corresponds to the maximum reference feedback value set in parameter 3-03 Maximum Reference.

### 6-26 Terminal 54 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.001 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-276"></span>

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal 54. Increasing the value improves dampening but also increases the time delay through the filter.

## 6.8.4 6-3* Analog Input 3 General Purpose I/O MCB 101

This parameter group contains parameters for configuring the scale and limits for analog input 3 (X30/11) in VLT® General Purpose I/O MCB 101.

### 6-30 Terminal X30/11 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - setting in par. 6-31 V</td></tr>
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
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the low voltage value (set in parameter 6-30 Terminal X30/11 Low Voltage).

### 6-35 Term. X30/11 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the high-voltage value (set in parameter 6-31 Terminal X30/11 High Voltage).

<span id="page-277"></span>

### 6-36 Term. X30/11 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.001 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X30/11. Increasing the value improves dampening but also increases the time delay through the filter.

## 6.8.5 6-4* Analog Input X30/12

This parameter group contains parameters for configuring the scale and limits for analog input 4 (X30/12) in VLT® General Purpose I/O MCB 101.

### 6-40 Terminal X30/12 Low Voltage

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.07 V</td><td><strong>Parameter type:</strong></td><td>Range, 0 - setting in par. 6-41 V</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the low reference feedback value set in parameter 6-44 Term. X30/12 Low Ref./ Feedb. Value.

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
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog output scaling value to correspond to the low voltage value set in parameter 6-40 Terminal X30/12 Low Voltage.

### 6-45 Term. X30/12 High Ref./Feedb. Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999<br>- 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
</table>
</div>

<span id="page-278"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Sets the analog input scaling value to correspond to the high voltage value set in parameter 6-41 Terminal X30/12 High Voltage.

### 6-46 Term. X30/12 Filter Time Constant

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.001 s</td><td><strong>Parameter type:</strong></td><td>Range, 0.001 - 10 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

NOTE: This parameter cannot be adjusted while the motor is running.

Enter the filter time constant. This is a first-order digital low-pass filter time constant for suppressing electrical noise in terminal X30/12. Increasing the value improves dampening but also increases the time delay through the filter.

## 6.8.6 6-5* Analog Output 1

This parameter group contains parameters for configuring the scaling and limits for analog output 1, that is terminal 42. Analog outputs are current outputs of 0/4–20 mA. Common terminal (terminal 39) is the same terminal and has the same electrical potential for analog common and digital common connection. The resolution on analog output is 12 bit.

### 6-50 Terminal 42 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function of terminal 42 as an analog current output. Depending on the selection, the output is either a 0–20 mA or 4–20 mA output. The current value can be read out in the LCP in parameter 16-65 Analog Output 42 [mA].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Indicates no signal on the analog output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[53]</td><td>MCO 4–20mA</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[58]</td><td>Actual position</td><td>NOTE: This option is available only with software version 48.0X or newer.<br>The actual position. 0–20 mA corresponds to parameter 3-06 Minimum Position to parameter 3-07 Maximum Position.</td></tr>
<tr><td>[59]</td><td>Actual position 4–20 mA</td><td>NOTE: This option is available only with software version 48.0X. The actual position. 4–20 mA corresponds to parameter 3-06 Minimum Position to parameter 3-07 Maximum Position.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td>0 Hz = 0 mA; 100 Hz = 20 mA.</td></tr>
</table>
</div>

<span id="page-279"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[101]</td><td>Reference</td><td>Parameter 3-00 Reference Range [Min - Max] 0% = 0 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max - Max] -100% = 0 mA; 0% = 10 mA; +100% = 20 mA.</td></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
<tr><td>[103]</td><td>Motor current</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 20 mA. <strong>Example:</strong> Inverter normal current (11 kW) is 24 A. 160 %=38.4 A. Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[105]</td><td>Torque relate to rated</td><td>The torque is related to the motor torque setting.</td></tr>
<tr><td>[106]</td><td>Power</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
<tr><td>[107]</td><td>Speed</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA equals the value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[108]</td><td>Torque</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[109]</td><td>Max out freq</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>PID clamped output</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20mS</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
<tr><td>[123]</td><td>Speed both dir</td><td></td></tr>
<tr><td>[124]</td><td>Speed both dir 4–20 mA</td><td></td></tr>
<tr><td>[130]</td><td>Output freq. 4–20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
<tr><td>[131]</td><td>Reference 4–20mA</td><td>Parameter 3-00 Reference Range [Min-Max] 0% = 4 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max-Max] -100% = 4 mA; 0% = 12 mA; +100% = 20 mA.</td></tr>
<tr><td>[132]</td><td>Feedback 4–20mA</td><td></td></tr>
<tr><td>[133]</td><td>Motor cur. 4–20mA</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 16 mA. Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A. Motor normal current is 22 A, the readout is 13.17 mA.<br>If the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
</table>
</div>

![](../_img/p0279-02.png){width=720px}

<span id="page-280"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[134]</td><td>Torq.% lim 4–20mA</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[135]</td><td>Torq.% nom 4–20mA</td><td>The torque setting is related to the motor torque setting.</td></tr>
<tr><td>[136]</td><td>Power 4–20mA</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
<tr><td>[137]</td><td>Speed 4–20mA</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA = value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[138]</td><td>Torque 4–20mA</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[139]</td><td>Bus ctrl.</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[140]</td><td>Bus ctrl. 4-20mA</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[142]</td><td>Bus ctrl 4-20mA t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[147]</td><td>Main act val</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[148]</td><td>Main act val 4-20mA</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[149]</td><td>Torque % lim 4-20mA</td><td>Analog output at 0 torque is 12 mA. Motoring torque increases the output current to maximum torque limit 20 mA (set in parameter 4-16 Torque Limit Motor Mode). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter 4-17 Torque Limit Generator Mode) Example: Parameter 4-16 Torque Limit Motor Mode = 200% and parameter 4-17 Torque Limit Generator Mode = 200%. 20 mA = 200% motoring and 4 mA = 200% generating.</td></tr>
<tr><td>[150]</td><td>Max Out Fr 4-20mA</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[158]</td><td>Motor Volt.</td><td>An output value based on actual motor voltage.</td></tr>
<tr><td>[159]</td><td>Motor Volt. 4-20mA</td><td>An output value based on actual motor voltage.</td></tr>
<tr><td>[184]</td><td>Mirror AI53 mA</td><td></td></tr>
<tr><td>[185]</td><td>Mirror AI54 mA</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td>With this parameter selected, the terminal output shows the scaled DC-link voltage. See also the next 2 tables and the following drawing.</td></tr>
<tr><td>[255]</td><td>DC link 4-20mA</td><td>The function is the same as [254] DC Link 0–20 mA.</td></tr>
</table>
</div>

### 6-51 Terminal 42 Output Min Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-281"></span>

Scale for the minimum output (0 mA or 4 mA) of the analog signal at terminal 42. Set the value to be the percentage of the full range of the variable selected in parameter 6-50 Terminal 42 Output.

### 6-52 Terminal 42 Output Max Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>100%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scale the maximum output of the selected analog signal at terminal 42. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale; or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value 0–100% of the full-scale output, program the percentage value in the parameter, that is 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows: 20 mA/desired maximum current x 100%

![](../_img/p0281-05.png){width=682px}

**Figure 74: Output Maximum Scale**

### 6-53 Term 42 Output Bus Ctrl

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>N2</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the level of output 42 if controlled by bus.

### 6-54 Term 42 Output Timeout Preset

![](../_img/p0281-11.png){width=696px}

Holds the preset level of output 42. If a timeout function is selected in parameter 6-50 Terminal 42 Output, the output is preset to this level if a fieldbus timeout occurs.

<span id="page-282"></span>

### 6-55 Analog Output Filter

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The following readout parameters from selection in parameter 6-50 Terminal 42 Output have a filter selected when parameter 6-55 Analog Output Filter is on.

**Table 39: Readout Parameters**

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

## 6.8.7 6-6* Analog Output 2 MCB 101

Analog outputs are current outputs: 0/4–20 mA. Common terminal (terminal X30/8) is the same terminal and electrical potential for analog common communication. The resolution on analog output is 12 bit.

### 6-60 Terminal X30/8 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the function of terminal X30/8 as an analog current output. Depending on the selection, the output is either a 0–20 mA or 4– 20 mA output. The current value can be read out in the LCP in parameter 16-65 Analog Output 42 [mA].

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Indicates no signal on the analog output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td>0 Hz = 0 mA; 100 Hz = 20 mA.</td></tr>
<tr><td>[101]</td><td>Reference</td><td>Parameter 3-00 Reference Range [Min - Max] 0% = 0 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max - Max] -100% = 0 mA; 0% = 10 mA; +100% = 20 mA.</td></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
</table>
</div>

<span id="page-283"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[103]</td><td>Motor current</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 20 mA. <strong>Example:</strong> Inverter normal current (11 kW) is 24 A. 160 %=38.4 A. Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[105]</td><td>Torque relate to rated</td><td>The torque is related to the motor torque setting.</td></tr>
<tr><td>[106]</td><td>Power</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
<tr><td>[107]</td><td>Speed</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA equals the value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[108]</td><td>Torque</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[109]</td><td>Max out freq</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>PID clamped output</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20mS</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
<tr><td>[123]</td><td>Speed both dir</td><td></td></tr>
<tr><td>[124]</td><td>Speed both dir 4–20 mA</td><td></td></tr>
<tr><td>[130]</td><td>Output freq. 4–20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
<tr><td>[131]</td><td>Reference 4–20mA</td><td>Parameter 3-00 Reference Range [Min-Max] 0% = 4 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max-Max] -100% = 4 mA; 0% = 12 mA; +100% = 20 mA.</td></tr>
<tr><td>[132]</td><td>Feedback 4–20mA</td><td></td></tr>
<tr><td>[133]</td><td>Motor cur. 4–20mA</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 16 mA. Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A. Motor normal current is 22 A, the readout is 13.17 mA.<br>If the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
<tr><td>[134]</td><td>Torq.% lim 4–20mA</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[135]</td><td>Torq.% nom 4–20mA</td><td>The torque setting is related to the motor torque setting.</td></tr>
<tr><td>[136]</td><td>Power 4–20mA</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
</table>
</div>

<span id="page-284"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[137]</td><td>Speed 4–20mA</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA = value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[138]</td><td>Torque 4–20mA</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[139]</td><td>Bus ctrl.</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[140]</td><td>Bus ctrl. 4-20mA</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[142]</td><td>Bus ctrl 4-20mA t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[147]</td><td>Main act val</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[148]</td><td>Main act val 4-20mA</td><td>An output value based on main actual value from serial communication.</td></tr>
<tr><td>[149]</td><td>Torque % lim 4-20mA</td><td>Analog output at 0 torque is 12 mA. Motoring torque increases the output current to maximum torque limit 20 mA (set in Parameter 4-16 Torque Limit Motor Mode). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter 4-17 Torque Limit Generator Mode) Example: Parameter 4-16 Torque Limit Motor Mode = 200% and parameter 4-17 Torque Limit Generator Mode = 200%. 20 mA = 200% motoring and 4 mA = 200% generating.</td></tr>
<tr><td>[150]</td><td>Max Out Fr 4-20mA</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[158]</td><td>Motor Volt.</td><td>An output value based on actual motor voltage.</td></tr>
<tr><td>[159]</td><td>Motor Volt. 4-20mA</td><td>An output value based on actual motor voltage.</td></tr>
<tr><td>[254]</td><td>DC link</td><td></td></tr>
<tr><td>[255]</td><td>DC link 4–20mA</td><td></td></tr>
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
</table>
</div>

![](../_img/p0284-07.png){width=701px}

<span id="page-285"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Scales the maximum output of the selected analog signal on terminal X30/8. Scale the value to the required maximum value of the current signal output. Scale the output to give a lower current than 20 mA at full scale or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the fullscale output, program the percentage value in the parameter, that is 50%=20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows: 20 mA/desired maximum current x 100%.

### 6-63 Terminal X30/8 Bus Control

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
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

## 6.8.8 6-7* Analog Output 3 MCB 113

This parameter group contains parameters for configuring the scaling and limits for analog output 3, terminals X45/1 and X45/2. Analog outputs are current outputs: 0/4–20 mA. The resolution of analog output is 12 bit.

### 6-70 Terminal X45/1 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td></td><td></td></tr>
</table>
</div>

Select the function of terminal X45/1 as an analog current output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No operation</td><td>Indicates no signal on the analog output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td>0 Hz = 0 mA; 100 Hz = 20 mA.</td></tr>
<tr><td>[101]</td><td>Reference</td><td>Parameter 3-00 Reference Range [-Max - Max] 0% = 0 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max - Max] -100% = 0 mA; 0% = 10 mA; +100% = 20 mA.</td></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
</table>
</div>

<span id="page-286"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[103]</td><td>Motor current</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 20 mA. <strong>Example:</strong> Inverter normal current (11 kW) is 24 A. 160 %=38.4 A. Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[105]</td><td>Torque relate to rated</td><td>The torque is related to the motor torque setting.</td></tr>
<tr><td>[106]</td><td>Power</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
<tr><td>[107]</td><td>Speed</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA equals the value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[108]</td><td>Torque</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[109]</td><td>Max out freq</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>PID clamped output</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20mA</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
<tr><td>[123]</td><td>Speed both dir</td><td></td></tr>
<tr><td>[124]</td><td>Speed both dir 4–20mA</td><td></td></tr>
<tr><td>[130]</td><td>Output freq. 4–20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
<tr><td>[131]</td><td>Reference 4–20mA</td><td>Parameter 3-00 Reference Range [Min-Max] 0% = 4 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max-Max] -100% = 4 mA; 0% = 12 mA; +100% = 20 mA.</td></tr>
<tr><td>[132]</td><td>Feedback 4–20mA</td><td></td></tr>
<tr><td>[133]</td><td>Motor cur. 4–20mA</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 20 mA. Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A. Motor normal current is 22 A, the readout is 11.46 mA.<br>If the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
<tr><td>[134]</td><td>Torq.% lim 4–20mA</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[135]</td><td>Torq.% nom 4–20mA</td><td>The torque setting is related to the motor torque setting.</td></tr>
<tr><td>[136]</td><td>Power 4–20mA</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
</table>
</div>

<span id="page-287"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[137]</td><td>Speed 4–20mA</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA = value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[138]</td><td>Torque 4–20mA</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[139]</td><td>Bus ctrl.</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[140]</td><td>Bus ctrl. 4–20mA</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[142]</td><td>Bus ctrl 4-20mA t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[147]</td><td>Main act val</td><td></td></tr>
<tr><td>[148]</td><td>Main act val 4-20mA</td><td></td></tr>
<tr><td>[149]</td><td>Torque % lim 4-20mA</td><td>Analog output at 0 torque is 12 mA. Motoring torque increases the output current to maximum torque limit 20 mA (set in parameter 4-16 Torque Limit Motor Mode). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter 4-17 Torque Limit Generator Mode) Example: Parameter 4-16 Torque Limit Motor Mode = 200% and parameter 4-17 Torque Limit Generator Mode = 200%. 20 mA = 200% motoring and 4 mA = 200% generating.</td></tr>
<tr><td>[150]</td><td>Max Out Fr 4-20mA</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[158]</td><td>Motor Volt.</td><td></td></tr>
<tr><td>[159]</td><td>Motor Volt. 4-20mA</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td></td></tr>
<tr><td>[255]</td><td>DC link 4–20mA</td><td></td></tr>
</table>
</div>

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

<span id="page-288"></span>

Scale the maximum output of the selected analog signal at terminal X45/1. Set the value to the maximum value of the current signal output. Scale the output to give a current lower than 20 mA at full scale, or 20 mA at an output below 100% of the maximum signal value. If 20 mA is the required output current at a value between 0–100% of the full-scale output, program the percentage value in the parameter, for example 50% = 20 mA. If a current 4–20 mA is required at maximum output (100%), calculate the percentage value as follows (example where required maximum output is 10 mA):

![](../_img/p0288-02.png){width=690px}

**Figure 75: Output Maximum Scale**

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

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>1 setup</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Holds the preset level of analog output 3 (terminal X45/1). If there is a fieldbus timeout and a timeout function is selected in parameter 6-70 Terminal X45/1 Output, the output is preset to this level.

## 6.8.9 6-8* Analog Output 4 MCB 113

This parameter group contains parameters for configuring the scaling and limits for analog output 4, terminals X45/3 and X45/4. Analog outputs are current outputs: 0/4–20 mA. The resolution on analog output is 11 bit.

### 6-80 Terminal X45/3 Output

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:Uint8</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

![](../_img/p0288-14.png){width=701px}

<span id="page-289"></span>

Select the function of terminal X45/3 as an analog current output.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No operation</td><td>Indicates no signal on the analog output.</td></tr>
<tr><td>[52]</td><td>MCO</td><td>The analog value is set by the MCO 305 application program using the command OUTDA.</td></tr>
<tr><td>[100]</td><td>Output frequency</td><td>0 Hz = 0 mA; 100 Hz = 20 mA.</td></tr>
<tr><td>[101]</td><td>Reference</td><td>Parameter 3-00 Reference Range [Min - Max] 0% = 0 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max - Max] -100% = 0 mA; 0% = 10 mA; +100% = 20 mA.</td></tr>
<tr><td>[102]</td><td>Feedback</td><td></td></tr>
<tr><td>[103]</td><td>Motor current</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 20 mA. <strong>Example:</strong> Inverter normal current (11 kW) is 24 A. 160 %=38.4 A. Motor normal current is 22 A, the readout is 11.46 mA.<br>When the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
<tr><td>[104]</td><td>Torque rel to limit</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[105]</td><td>Torque relate to rated</td><td>The torque is related to the motor torque setting.</td></tr>
<tr><td>[106]</td><td>Power</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
<tr><td>[107]</td><td>Speed</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA equals the value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[108]</td><td>Torque</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[109]</td><td>Max out freq</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[113]</td><td>PID clamped output</td><td></td></tr>
<tr><td>[117]</td><td>Shaft power</td><td></td></tr>
<tr><td>[118]</td><td>Shaft power 4–20mA</td><td></td></tr>
<tr><td>[119]</td><td>Torque % lim</td><td></td></tr>
<tr><td>[123]</td><td>Speed both dir</td><td></td></tr>
<tr><td>[124]</td><td>Speed both dir 4–20mA</td><td></td></tr>
<tr><td>[130]</td><td>Output freq. 4–20mA</td><td>0 Hz = 4 mA, 100 Hz = 20 mA.</td></tr>
<tr><td>[131]</td><td>Reference 4–20mA</td><td>Parameter 3-00 Reference Range [Min-Max] 0% = 4 mA; 100% = 20 mA<br>Parameter 3-00 Reference Range [-Max-Max] -100% = 4 mA; 0% = 12 mA; +100% = 20 mA.</td></tr>
<tr><td>[132]</td><td>Feedback 4–20mA</td><td></td></tr>
</table>
</div>

<span id="page-290"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[133]</td><td>Motor cur. 4–20mA</td><td>The value is taken from parameter 16-37 Inv. Max. Current. The inverter maximum current (160% current) is equal to 20 mA. Example: Inverter normal current (11 kW) is 24 A. 160% = 38.4 A. Motor normal current is 22 A, the readout is 11.46 mA.<br>If the normal motor current is equal to 20 mA, the output setting of parameter 6-52 Terminal 42 Output Max Scale is:</td></tr>
<tr><td>[134]</td><td>Torq.% lim 4–20mA</td><td>The torque setting is related to the setting in parameter 4-16 Torque Limit Motor Mode.</td></tr>
<tr><td>[135]</td><td>Torq.% nom 4–20mA</td><td>The torque setting is related to the motor torque setting.</td></tr>
<tr><td>[136]</td><td>Power 4–20mA</td><td>Taken from parameter 1-20 Motor Power [kW].</td></tr>
<tr><td>[137]</td><td>Speed 4–20mA</td><td>Taken from parameter 3-03 Maximum Reference. 20 mA = value in parameter 3-03 Maximum Reference.</td></tr>
<tr><td>[138]</td><td>Torque 4–20mA</td><td>Torque reference related to 160% torque.</td></tr>
<tr><td>[139]</td><td>Bus ctrl.</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[140]</td><td>Bus ctrl. 4–20mA</td><td>An output value set from fieldbus process data. The output works independently of internal functions in the drive.</td></tr>
<tr><td>[141]</td><td>Bus ctrl t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[142]</td><td>Bus ctrl 4-20mA t.o.</td><td>Parameter 4-54 Warning Reference Low defines the behavior of the analog output in case of fieldbus timeout.</td></tr>
<tr><td>[147]</td><td>Main act val</td><td></td></tr>
<tr><td>[148]</td><td>Main act val 4-20mA</td><td></td></tr>
<tr><td>[149]</td><td>Torque % lim 4-20mA</td><td>Analog output at 0 torque is 12 mA. Motoring torque increases the output current to maximum torque limit 20 mA (set in parameter 4-16 Torque Limit Motor Mode). Generating torque decreases<br>the output to torque limit in generator mode (set in parameter 4-17 Torque Limit Generator Mode) Example: Parameter 4-16 Torque Limit Motor Mode = 200% and parameter 4-17 Torque Limit Generator Mode = 200%. 20 mA = 200% motoring and 4 mA = 200% generating.</td></tr>
<tr><td>[150]</td><td>Max Out Fr 4-20mA</td><td>0 Hz = 0 mA, parameter 4-19 Max Output Frequency = 20 mA.</td></tr>
<tr><td>[158]</td><td>Motor Volt.</td><td></td></tr>
<tr><td>[159]</td><td>Motor Volt. 4-20mA</td><td></td></tr>
<tr><td>[254]</td><td>DC link</td><td></td></tr>
<tr><td>[255]</td><td>DC link 4–20mA</td><td></td></tr>
</table>
</div>

6-81 Terminal X45/3 Min. Scale

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
</table>
</div>

![](../_img/p0290-03.png){width=701px}

<span id="page-291"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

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
