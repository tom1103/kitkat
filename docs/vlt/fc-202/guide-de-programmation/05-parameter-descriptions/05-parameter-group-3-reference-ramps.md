# 5.5 Parameter Group 3- Reference/Ramps

## 5.5.1 3-0* Reference Limits

#### 3-02 Minimum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, -999999.999 ReferenceFeedbackUnit - par. 3-03 Maximum Reference</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the minimum reference. The minimum reference is the lowest value obtainable by summing all references. Minimum reference is active only when parameter 3-00 Reference Range is set to [0] Min.- Max. The minimum reference unit matches:

- The configuration of parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-01 Reference/ Feedback Unit.

If option [10] Synchronization is selected in parameter 1-00 Configuration Mode, this parameter defines the maximum speed deviation when performing the position offset defined in parameter 3-26 Master Offset. Also see parameter 3-28 Master Offset Speed Ref.

#### 3-03 Maximum Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, par. 3-02 Minimum Reference - 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the maximum reference. The maximum reference is the highest value obtainable by summing all references. The maximum reference unit matches:

- The configuration selected in parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-00 Reference Range.

If [9] Positioning is selected in parameter 1-00 Configuration Mode, this parameter defines the default speed for positioning.

<span id="page-122"></span>

#### 3-04 Reference Function

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Sum</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Sum</td><td>Sums both external and preset reference sources.</td></tr>
<tr><td>[1]</td><td>External/Preset</td><td>Use either the preset or the external reference source. Shift between external and preset via a command or a digital input.</td></tr>
</table>
</div>

#### 3-05 On Reference Window

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 999999.999 ReferenceFeedbackUnit</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the tolerance window for on-reference status. Depending on the option selected in parameter 1-00 Configuration Mode, this parameter defines the following:

- Speed mode: Speed window for on-reference status.

- Torque mode: Torque window for on-reference status.

## 5.5.2 3-1* References

Select the preset references. Select [16] Preset ref bit 0, [17] Preset ref bit 1, or [18] Preset ref bit 2 for the corresponding digital inputs in parameter group 5-1* Digital Inputs.

#### 3-10 Preset Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Array [8]</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter up to 8 different preset references (0–7) in this parameter, using array programming. The preset reference is stated as a percentage of the value RefMAX (parameter 3-03 Maximum Reference). If a RefMIN different from 0 (parameter 3-02 Minimum Reference) is programmed, the preset reference is calculated as a percentage of the full reference range, that is on the basis of the difference between RefMAX and RefMIN. Afterwards, the value is added to RefMIN. When using preset references, select preset reference bit 0/1/2 [16], [17] or [18] for the corresponding digital inputs in parameter group 5-1* Digital Inputs.

<span id="page-123"></span>

![](../_img/p0123-01.png){width=682px}

**Figure 45: Preset Reference**

![](../_img/p0123-03.png){width=682px}

**Figure 46: Preset Reference Scheme**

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

<span id="page-124"></span>

#### 3-11 Jog Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-14 Hz</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The jog speed is a fixed output speed at which the drive is running when the jog function is activated. See also parameter 3-80 Jog/ Homing Ramp Time.

#### 3-13 Reference Site

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Linked to hand/auto</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select which reference site to activate.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>Linked to hand/auto</td><td>Use local reference when in hand-on mode, or remote reference when in auto-on mode.</td></tr>
<tr><td>[1]</td><td>Remote</td><td>Use remote reference in both hand-on mode and auto-on mode.</td></tr>
<tr><td>[2]</td><td>Local</td><td>Use local reference in both hand-on and auto-on mode.<br><strong>NOTE:</strong> When set to [2] Local, the drive starts with this setting again after a power-down.</td></tr>
<tr><td>[3]</td><td>Linked to H/A MCO</td><td>Select this option to enable the FFACC factor in parameter 32-66 Acceleration Feed-Forward. Enabling FFACC reduces jitter and makes the transmission from the motion controller to the control card of the drive faster. This leads to faster response times for dynamic applications and position control. For more information about FFACC, see VLT® Motion Control MCO 305 Operating Instructions.</td></tr>
</table>
</div>

#### 3-14 Preset Relative Reference

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, -100 - 100%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

The actual reference, X, is increased or decreased with percentage Y, which gives the resulting actual reference, Z. The actual reference (X) is the sum of the inputs selected in:

- Parameter 3-15 Reference Resource 1.

- Parameter 3-16 Reference Resource 2.

- Parameter 3-17 Reference Resource 3.

- Parameter 8-02 Control Word Source.

<span id="page-125"></span>

![](../_img/p0125-01.png){width=682px}

*Figure 47: Preset Relative Reference*

**Figure 48: Actual Reference**

#### 3-15 Reference Resource 1

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[1] Analog input 53</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the reference input to be used for the 1st reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]</td><td>No function</td><td></td></tr>
<tr><td>[1]*</td><td>Analog Input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog Input 54</td><td></td></tr>
<tr><td>[7]</td><td>Frequency Input 29</td><td></td></tr>
<tr><td>[8]</td><td>Frequency Input 33</td><td></td></tr>
<tr><td>[11]</td><td>Local Bus Reference</td><td>Reference from terminals 68 and 69.</td></tr>
<tr><td>[20]</td><td>Digital Potmeter</td><td></td></tr>
<tr><td>[21]</td><td>Analog Input X30/11</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[22]</td><td>Analog Input X30/12</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[23]</td><td>Analog Input X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Analog Input X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Analog Input X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[31]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[32]</td><td>Ext. closed loop 3</td><td></td></tr>
</table>
</div>

<span id="page-126"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[35]|Digital input select|The drive selects AI53 or AI54 as the reference source based on<br>the input signal defined in option[42] Ref source bit 0as 1 of the<br>digital inputs. For more information, see parameter group5-1*<br>Digital Inputs,[42] Ref source bit 0.|
|[37]|Analog Input X49/1||
|[38]|Analog Input X49/3||
|[39]|Analog Input X49/5||
|[133]|Fieldbus REF 1||
|**3-16 Reference Resource 2**|||
|**Default value**|[0] No function|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

Select the reference input to be used for the 2nd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog Input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog Input 54</td><td></td></tr>
<tr><td>[7]</td><td>Frequency Input 29</td><td></td></tr>
<tr><td>[8]</td><td>Frequency Input 33</td><td></td></tr>
<tr><td>[11]</td><td>Local Bus Reference</td><td>Reference from terminals 68 and 69.</td></tr>
<tr><td>[15]</td><td>MCO Encoder 1 X56</td><td></td></tr>
<tr><td>[20]</td><td>Digital Potmeter</td><td></td></tr>
<tr><td>[21]</td><td>Analog Input X30/11</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[22]</td><td>Analog Input X30/12</td><td>VLT® General Purpose I/O MCB 101</td></tr>
<tr><td>[23]</td><td>Analog Input X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Analog Input X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Analog Input X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[31]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[32]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[35]</td><td>Digital input select</td><td>The drive selects AI53 or AI54 as the reference source based on the input signal defined in option [42] Ref source bit 0 as 1 of the digital inputs. For more information, see parameter group 5-1* Digital Inputs, option [42] Ref source bit 0.</td></tr>
<tr><td>[37]</td><td>Analog Input X49/1</td><td></td></tr>
</table>
</div>

<span id="page-127"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[38]</td><td>Analog Input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog Input X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

### 3-17 Reference Resource 3

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] No function</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Select the reference input to be used for the 3rd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Option</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>[0]*</td><td>No function</td><td></td></tr>
<tr><td>[1]</td><td>Analog Input 53</td><td></td></tr>
<tr><td>[2]</td><td>Analog Input 54</td><td></td></tr>
<tr><td>[7]</td><td>Frequency Input 29</td><td></td></tr>
<tr><td>[8]</td><td>Frequency Input 33</td><td></td></tr>
<tr><td>[11]</td><td>Local Bus Reference</td><td>Reference from terminals 68 and 69.</td></tr>
<tr><td>[20]</td><td>Digital Potmeter</td><td></td></tr>
<tr><td>[21]</td><td>Analog Input X30/11</td><td></td></tr>
<tr><td>[22]</td><td>Analog Input X30/12</td><td></td></tr>
<tr><td>[23]</td><td>Analog Input X42/1</td><td></td></tr>
<tr><td>[24]</td><td>Analog Input X42/3</td><td></td></tr>
<tr><td>[25]</td><td>Analog Input X42/5</td><td></td></tr>
<tr><td>[29]</td><td>Analog Input X48/2</td><td></td></tr>
<tr><td>[30]</td><td>Ext. closed loop 1</td><td></td></tr>
<tr><td>[31]</td><td>Ext. closed loop 2</td><td></td></tr>
<tr><td>[32]</td><td>Ext. closed loop 3</td><td></td></tr>
<tr><td>[35]</td><td>Digital input select</td><td>The drive selects AI53 or AI54 as the reference source based on the input signal defined in option [42] Ref source bit 0 as 1 of the digital inputs. For more information, see parameter group 5-1* Digital inputs, [42] Ref source bit 0.</td></tr>
<tr><td>[37]</td><td>Analog Input X49/1</td><td></td></tr>
<tr><td>[38]</td><td>Analog Input X49/3</td><td></td></tr>
<tr><td>[39]</td><td>Analog Input X49/5</td><td></td></tr>
<tr><td>[133]</td><td>Fieldbus REF 1</td><td></td></tr>
</table>
</div>

<span id="page-128"></span>

### 3-19 Jog Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-13 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter a value for the jog speed nJOG, which is a fixed output speed. The drive runs at this speed when the jog function is activated. The maximum limit is defined in parameter 4-13 Motor Speed High Limit [RPM]. See also parameter 3-80 Jog/Homing Ramp Time.

## 5.5.3 3-4* Ramp 1

Configure the ramp times for each of the 2 ramps (parameter group 3-4* Ramp 1 and parameter group 3-5* Ramp 2).

![](../_img/p0128-06.png){width=683px}

**Figure 49: Ramp 1**

### 3-41 Ramp 1 Ramp Up Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the ramp-up time, that is the acceleration time from 0 RPM to parameter 1-25 Motor Nominal Speed. Select a ramp-up time such that the output current does not exceed the current limit in parameter 4-18 Current Limit during ramping. See ramp-down time in parameter 3-42 Ramp 1 Ramp Down Time.

### 3-42 Ramp 1 Ramp Down Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the ramp-down time, that is the deceleration time from parameter 1-25 Motor Nominal Speed–0 RPM. Select a ramp-down time preventing overvoltage from arising in the inverter due to regeneratibe operation of the motor. The ramp-down time should also be long enough to prevent that the generated current exceeds the current limit set in parameter 4-18 Current Limit See ramp-up time in parameter 3-41 Ramp 1 Ramp Up Time.

![](../_img/p0128-14.png){width=701px}

<span id="page-129"></span>

## 5.5.4 3-5* Ramp 2

To select ramp parameters, see parameter group 3-4* Ramp 1.

### 3-51 Ramp 2 Ramp Up Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the ramp-up time, that is the acceleration time from 0 RPM to parameter 1-25 Motor Nominal Speed. Select a ramp-up time such that the output current does not exceed the current limit in parameter 4-18 Current Limit during ramping. See ramp-down time in parameter 3-52 Ramp 2 Ramp Down Time.

### 3-52 Ramp 2 Ramp Down Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.10 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the ramp-down time, that is the deceleration time from parameter 1-25 Motor Nominal Speed–0 RPM. Select a ramp-down time preventing overvoltage from arising in the inverter due to regeneratibe operation of the motor. The ramp-down time should also be long enough to prevent that the generated current exceeds the current limit set in parameter 4-18 Current Limit See ramp-up time in parameter 3-51 Ramp 2 Ramp Up Time.

## 5.5.5 3-8* Other Ramps

### 3-80 Jog Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0.1 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the jog ramp time, that is the acceleration/deceleration time between 0 RPM and the nominal motor speed (nM,N) (set in parameter 1-25 Motor Nominal Speed). Ensure that the resulting output current required for the given jog ramp time does not exceed the current limit in parameter 4-18 Current Limit. The jog ramp time starts after activating a jog signal via the control panel, a selected digital input, or the serial communication port.

<span id="page-130"></span>

![](../_img/p0130-01.png){width=331px}

![](../_img/p0130-02.png){width=10px}

**Figure 50: Jog Ramp Time**

### 3-81 Quick Stop Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 1 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>2 setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the quick–stop ramp-down time, that is the deceleration time from the synchronous motor speed to 0 RPM. Ensure that no resulting overvoltage occurs in the inverter due to regenerative operation of the motor required to achieve the given ramp-down time. Ensure also that the generated current required to achieve the given ramp-down time does not exceed the current limit (set in parameter 4-18 Current Limit). Quick stop is activated with a signal on a selected digital input, or via the serial communication port.

![](../_img/p0130-07.png){width=683px}

**Figure 51: Quick Stop Ramp Time**

### 3-84 Initial Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
</table>
</div>

![](../_img/p0130-11.png){width=701px}

<span id="page-131"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the initial ramp-up time from 0 speed to motor speed low limit (parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz]). Submersible deep-well pumps can be damaged by running below minimum speed. A fast ramp time below minimum pump speed is recommended. This parameter may be applied as a fast ramp rate from 0 speed to motor low speed limit, see the figure below.

![](../_img/p0131-03.png){width=682px}

**Figure 52: Initial and Final Ramp Time**

### 3-85 Check Valve Ramp

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 650 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

To protect ball check valves in a stop situation, the check valve ramp can be utilized as a slow ramp rate from parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] to check valve ramp and speed, which is set in parameter 3-86 Check Valve Ramp End Speed [RPM] or parameter 3-87 Check Valve Ramp End Speed [hz]. When parameter 3-85 Check Valve Ramp Time is different from 0 s, the check valve ramp time is effectuated and is used to ramp down the speed from motor speed low limit to the check valve end speed in parameter 3-86 Check Valve Ramp End Speed [RPM] or parameter 3-87 Check Valve Ramp End Speed [Hz]. See the figure below.

![](../_img/p0131-08.png){width=682px}

**Figure 53: Check Valve Ramp**

### 3-86 Check Valve Ramp End Speed [RPM]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-11 RPM</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>67</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the speed in [RPM] below motor speed low limit where the check valve is expected to be closed. Check that the valve is no longer active.

<span id="page-132"></span>

### 3-87 Check Valve Ramp End Speed [Hz]

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - par. 4-12</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-1</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the speed in [Hz] below motor speed low limit where the check valve ramp is no longer active.

### 3-88 Final Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 60 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the final ramp time to be used when ramping down from parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] to 0 speed.

Submersible deep-well pumps can be damaged by running below minimum speed. A fast ramp time below minimum pump speed is recommended. This parameter may be applied as a fast ramp rate from parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] to 0 speed.

## 5.5.6 3-9* Digital Pot.Meter

Use the digital potentiometer function to increase or decrease the actual reference by adjusting the setup of the digital inputs using the functions increase, decrease, or clear. To activate the function, at least 1 digital input must be set to increase or decrease.

### 3-90 Step Size

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0.10%</td><td><strong>Parameter type:</strong></td><td>Range, 0.01 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the increment size required for increase/decrease as a percentage of the synchronous motor speed, ns. If increase/decrease is activated, the resulting reference is increased or decreased by the value set in this parameter.

### 3-91 Ramp Time

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>1 s</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 3600 s</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-2</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint32</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the ramp time, that is the time for adjustment of the reference 0–100% of the specified digital potentiometer function (increase, decrease, or clear). If increase/decrease is activated for longer than the ramp delay period specified in parameter 3-95 Ramp Delay, the actual reference is ramped up/down according to this ramp time. The ramp time is defined as the time used to adjust the reference by the step size specified in parameter 3-90 Step Size.

### 3-92 Power Restore

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>[0] Off</td><td><strong>Parameter type:</strong></td><td>Option</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>–</td></tr>
<tr><td><strong>Data type:</strong></td><td>Uint8</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

<span id="page-133"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Resets the digital potentiometer reference to 0% after power-up.|
|[1]|On|Restores the most recent digital potentiometer reference at|
|||power-up.|
|**3-93 Maximum Limit**|||
|**Default value:**|100%|**Parameter type:**<br>Range, -200 - 200%|
|**Setup:**|All setups|**Conversion index:**<br>0|
|**Data type:**|Int16|**Change during operation:**<br>True|

Set the maximum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

### 3-94 Minimum Limit

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>0%</td><td><strong>Parameter type:</strong></td><td>Range, -200 - 200%</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>0</td></tr>
<tr><td><strong>Data type:</strong></td><td>Int16</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Set the minimum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

### 3-95 Ramp Delay

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default value:</strong></td><td>Size related</td><td><strong>Parameter type:</strong></td><td>Range, 0 - 0</td></tr>
<tr><td><strong>Setup:</strong></td><td>All setups</td><td><strong>Conversion index:</strong></td><td>-3</td></tr>
<tr><td><strong>Data type:</strong></td><td>TimD</td><td><strong>Change during operation:</strong></td><td>True</td></tr>
</table>
</div>

Enter the delay required from activation of the digital potentiometer function until the drive starts to ramp the reference. With a delay of 0 ms, the reference starts to ramp when increase/decrease is activated. See also parameter 3-91 Ramp Time.

![](../_img/p0133-09.png){width=682px}

**Figure 54: Ramp Delay, Case 1**

<span id="page-134"></span>

![](../_img/p0134-01.png){width=683px}

**Figure 55: Ramp Delay, Case 2**
