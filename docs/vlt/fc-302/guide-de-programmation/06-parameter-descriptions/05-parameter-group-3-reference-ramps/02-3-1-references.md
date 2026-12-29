# 6.5.2 3-1* References

Select the preset references. Select Preset ref. bit 0/1/2 [16[, [17], or [18] for the corresponding digital inputs in parameter group 5-1* Digital Inputs.

### 3-10 Preset Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter up to 8 different preset references (0–7) in this parameter, using array programming. The preset reference is stated as a percentage of the value RefMAX (parameter 3-03 Maximum Reference). If a RefMIN different from 0 (parameter 3-02 Minimum Reference) is

programmed, the preset reference is calculated as a percentage of the full reference range, that is on the basis of the difference between RefMAX and RefMIN. Afterwards, the value is added to RefMIN. When using preset references, select preset reference bit 0/1/2 [16], [17] or [18] for the corresponding digital inputs in parameter group 5-1* Digital Inputs.

![](../../_img/p0144-10.png){width=394px}

**Figure 50: Preset Reference**

<span id="page-145"></span>

|||12|(+24V)|a149.11|
|---|---|---|---|---|
|Preset|10101010<br>76543210|29|[P 5-13=Preset ref. bit 0]|e30b|
||11001100|32|[P 5-14=Preset ref. bit 1]||
||11110000|33|[P 5-15=Preset ref. bit 2]||

**Figure 51: Preset Reference Scheme**

**Table 20: Preset Referenece Bits**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Preset ref. bit</strong></th><th><strong>2</strong></th><th><strong>1</strong></th><th><strong>0</strong></th></tr>
<tr><td>Preset ref. 0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Preset ref. 1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>Preset ref. 2</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>Preset ref. 3</td><td>0</td><td>1</td><td>1</td></tr>
<tr><td>Preset ref. 4</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td>Preset ref. 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>Preset ref. 6</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>Preset ref. 7</td><td>1</td><td>1</td><td>1</td></tr>
</table>
</div>

### 3-11 Jog Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The jog speed is a fixed output speed at which the drive is running when the jog function is activated. See also parameter 3-80 Jog/ Homing Ramp Time.

### 3-12 Catch Up/Slow Down Value

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a percentage (relative) value to be either added to or deducted from the actual reference for catch up or slow down. If catch up is selected via 1 of the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input), the percentage (relative) value is added to the total reference. If slow down is selected via 1 of the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input), the percentage (relative) value is deducted from the total reference. Obtain extended functionality with the DigiPot function. See parameter group 3-9* Digital Potentiometer.

<span id="page-146"></span>

### 3-13 Reference Site

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select which reference site to activate.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>Linked to hand/auto</td><td>Use local reference when in hand-on mode, or remote reference when in auto-on mode.</td></tr>
<tr><td>[1]</td><td>Remote</td><td>Use remote reference in both hand-on mode and auto-on mode.</td></tr>
<tr><td>[2]</td><td>Local</td><td>Use local reference in both hand-on and auto-on mode.<br>NOTE: When set to [2] Local, the drive starts with this setting again after a power-down.</td></tr>
<tr><td>[3]</td><td>Linked to H/A MCO</td><td>Select this option to enable the FFACC factor in parameter 32-66 Acceleration Feed-Forward. Enabling FFACC reduces jitter and makes the transmission from the motion controller to the control card of the drive faster. This leads to faster response times for dynamic applications and position control. For more information about FFACC, see VLT® Motion Control MCO 305 Operating Instructions.</td></tr>
</table>
</div>

### 3-14 Preset Relative Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The actual reference, X, is increased or decreased with percentage Y, which gives the resulting actual reference, Z. The actual reference (X) is the sum of the inputs selected in:

- Parameter 3-15 Reference Resource 1.

- Parameter 3-16 Reference Resource 2.

- Parameter 3-17 Reference Resource 3.

- Parameter 8-02 Control Word Source.

![](../../_img/p0146-12.png){width=682px}

**Figure 52: Preset Relative Reference**

<span id="page-147"></span>

![](../../_img/p0147-01.png){width=682px}

**Figure 53: Actual Reference**

### 3-15 Reference Resource 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the reference input to be used for the 1st reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference. Select the speed reference source in parameter 3-15 Reference Resource 1 when parameter 1-00 Configuration Mode is set to [9] Positioning in positioning mode.

NOTE: The options [3],[4], and [5] are only available in FC 302 with IMC software version 48.0X and newer.

NOTE: The options [6], [12], [13], and [14] are only available in FC 302 with IMC software version 48.3X and newer.

NOTE: The options [15] and [16] are only available in FC 302 with IMC software version 48.4X and newer.

![](../../_img/p0147-09.png){width=703px}

<span id="page-148"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[12]</td><td>Preset Reference</td><td>Select this option to set the speed reference in parameter 3-10 Preset Reference together with the preset target in parameter 3-20 Preset Target to calculate speed profile for positioning.</td></tr>
<tr><td>[13]</td><td>24V Encoder 27/29</td><td></td></tr>
<tr><td>[14]</td><td>MCB 102 Absolute</td><td></td></tr>
<tr><td>[15]</td><td>MCO Encoder 1 X56</td><td></td></tr>
<tr><td>[16]</td><td>MCO Encoder 2 X55</td><td></td></tr>
<tr><td>[20]</td><td>Digital Potmeter</td><td></td></tr>
<tr><td>[21]</td><td>Analog Input X30/11</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[22]</td><td>Analog Input X30/12</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[29]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[37]</td><td>Analog Input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog Input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog Input X49/5</td><td></td></tr>
</table>
</div>

### 3-16 Reference Resource 2

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the reference input to be used for the 2nd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference. When parameter 1-00 Configuration Mode is set to [9] Positioning. Configure parameter 3-16 Reference Resource 2 to select the source for target position.

NOTE: The options [3],[4], and [5] are only available in FC 302 with IMC software version 48.0X and newer.

NOTE: The options [6], [12], [13], and [14] are only available in FC 302 with IMC software version 48.3X and newer.

NOTE: The options [15] and [16] are only available in FC 302 with IMC software version 48.4X and newer.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog Input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog Input 54</td><td></td></tr>
<tr><td>[3]</td><td>24V Encoder 32/33</td><td>Single signal generated from 24 V High Threshold Logic (HTL) encoder connected to terminals 32 and 33. Configure the 24 V encoder interface in parameter group 5–7* 24 V Encoder Option. Program terminals 32/33 to [0] No operation.</td></tr>
</table>
</div>

![](../../_img/p0148-09.png){width=701px}

<span id="page-149"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[4]</td><td>MCB 102</td><td>This is only available for VLT® Encoder Option MCB 102. Configure the encoder interface in parameter groups 17-0* Encoder Interface, 17-1* Inc. Enc. Interface, and 17-2* Abs. Enc. Interface.</td></tr>
<tr><td>[5]</td><td>MCB 103</td><td>This is only available for VLT® Resolver Option MCB 103. Configure the resolver interface in parameter group 17-5* Resolver Interface.</td></tr>
<tr><td>[6]</td><td>Virtual Master</td><td>Master signal for the drive which hosts the virtual master without an external connection. This option is only active when option [10] Synchronizationis selected in parameter 1-00 Configuration Mode.</td></tr>
<tr><td>[7]</td><td>Frequency Input 29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[8]</td><td>Frequency Input 33</td><td></td></tr>
<tr><td>[11]</td><td>Local Bus Reference</td><td>Reference from terminals 68 and 69.</td></tr>
<tr><td>[12]</td><td>Preset Reference</td><td></td></tr>
<tr><td>[13]</td><td>24V Encoder 27/29</td><td>Single signal generated from 24 V High Threshold Logic (HTL) encoder connected to terminals 27 and 29. Configure the 24 V encoder interface in parameter group 5.7* 24 V Encoder Input. Program terminals 27/29 to [0] No operation.</td></tr>
<tr><td>[14]</td><td>MCB 102 Absolute</td><td>The option is only available for VLT® Encoder Option MCB 102 with version 4.00 and newer and when parameter 17-00 Encoders Connected is set to option [1] Two Encoders.</td></tr>
<tr><td>[15]</td><td>MCO Encoder 1 X56</td><td></td></tr>
<tr><td>[16]</td><td>MCO Encoder 2 X55</td><td></td></tr>
<tr><td>[20]</td><td>Digital Potmeter</td><td></td></tr>
<tr><td>[21]</td><td>Analog Input X30/11</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[22]</td><td>Analog Input X30/12</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[29]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[37]</td><td>Analog Input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog Input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog Input X49/5</td><td></td></tr>
</table>
</div>

### 3-17 Reference Resource 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>–</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the reference input to be used for the 3rd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

NOTE: The options [3], [4], and [5] are only available in FC 302 with IMC software version 48.0X and newer.

<span id="page-150"></span>

NOTE: The options [6], [12], [13], and [14] are only available in FC 302 with IMC software version 48.3X and newer.

NOTE: The options [15] and [16] are only available in FC 302 with IMC software version 48.4X and newer.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog Input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog Input 54</td><td></td></tr>
<tr><td>[3]</td><td>24V Encoder 32/33</td><td></td></tr>
<tr><td>[4]</td><td>MCB 102</td><td></td></tr>
<tr><td>[5]</td><td>MCB 103</td><td></td></tr>
<tr><td>[6]</td><td>Virtual Master</td><td></td></tr>
<tr><td>[7]</td><td>Frequency Input 29</td><td>NOTE: This option is only available in FC 302.</td></tr>
<tr><td>[8]</td><td>Frequency Input 33</td><td></td></tr>
<tr><td>[11]</td><td>Local Bus Reference</td><td>Reference from terminals 68 and 69.</td></tr>
<tr><td>[12]</td><td>Preset Reference</td><td></td></tr>
<tr><td>[13]</td><td>24V Encoder 27/29</td><td></td></tr>
<tr><td>[14]</td><td>MCB 102 Absolute</td><td></td></tr>
<tr><td>[15]</td><td>MCO Encoder 1 X56</td><td></td></tr>
<tr><td>[16]</td><td>MCO Encoder 2 X55</td><td></td></tr>
<tr><td>[20]</td><td>Digital Potmeter</td><td></td></tr>
<tr><td>[21]</td><td>Analog Input X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Analog Input X30/12</td><td></td></tr>
<tr><td>[29]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[37]</td><td>Analog Input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog Input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog Input X49/5</td><td></td></tr>
</table>
</div>

### 3-18 Relative Scaling Reference Resource

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-151"></span>

NOTE: The options [3], [4], and [5] are only available in FC 302 with IMC software version 48.0X and newer.

NOTE: The options [6], [12], [13], and [14] are only available in FC 302 with IMC software version 48.3X and newer.

NOTE: The options [15] and [16] are only available in FC 302 with IMC software version 48.4X and newer.

Select a variable value to be added to the fixed value (defined in parameter 3-14 Preset Relative Reference). The sum of the fixed and variable values (labeled Y in the following drawing) is multiplied by the actual reference (labeled X in the following drawing). This product is then added to the actual reference (X+X*Y/100) to give the resulting actual reference.

![](../../_img/p0151-05.png){width=682px}

**Figure 54: Resulting Actual Reference**

- **Option Name Description** [0]* No function [1] Analog Input 53 [2] Analog Input 54 [3] 24V Encoder 32/33 [4] MCB 102 [5] MCB 103 [6] Virtual Master [7] Frequency Input 29 NOTE: This option is only available in FC 302.

- [8] Frequency Input 33 [11] Local Bus Reference Reference from terminals 68 and 69. [12] Preset Reference [13] 24V Encoder 27/29 [14] MCB 102 Absolute [15] MCO Encoder 1 X56 [16] MCO Encoder 2 X55 [20] Digital Potmeter [21] Analog Input X30/11 [22] Analog Input X30/12

![](../../_img/p0151-08.png){width=720px}

<span id="page-152"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[29]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[37]</td><td>Analog Input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog Input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog Input X49/5</td><td></td></tr>
</table>
</div>

## 3-19 Jog Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a value for the jog speed nJOG, which is a fixed output speed. The drive runs at this speed when the jog function is activated. The maximum limit is defined in parameter 4-13 Motor Speed High Limit [RPM]. See also parameter 3-80 Jog/Homing Ramp Time.
