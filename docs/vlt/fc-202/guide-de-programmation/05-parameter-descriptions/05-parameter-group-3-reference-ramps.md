# 5.5 Parameter Group 3- Reference/Ramps

## 5.5.1 3-0* Reference Limits

#### 3-02 Minimum Reference

|**Default value:**|Size related|**Parameter type:**|Range, -999999.999|
|---|---|---|---|
||||ReferenceFeedbackUnit - par.|
||||3-03 Maximum Reference|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the minimum reference. The minimum reference is the lowest value obtainable by summing all references. Minimum reference is active only when parameter 3-00 Reference Range is set to [0] Min.- Max. The minimum reference unit matches:

- The configuration of parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-01 Reference/ Feedback Unit.

If option [10] Synchronization is selected in parameter 1-00 Configuration Mode, this parameter defines the maximum speed deviation when performing the position offset defined in parameter 3-26 Master Offset. Also see parameter 3-28 Master Offset Speed Ref.

#### 3-03 Maximum Reference

|**Default value:**|Size related|**Parameter type:**|Range, par. 3-02 Minimum|
|---|---|---|---|
||||Reference - 999999.999|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the maximum reference. The maximum reference is the highest value obtainable by summing all references. The maximum reference unit matches:

- The configuration selected in parameter 1-00 Configuration Mode: For [1] Speed closed loop, RPM; for [2] Torque, Nm.

- The unit selected in parameter 3-00 Reference Range.

If [9] Positioning is selected in parameter 1-00 Configuration Mode, this parameter defines the default speed for positioning.

<span id="page-122"></span>

#### 3-04 Reference Function

|**Default value:**|[0] Sum|**Parameter type:**<br>Option|
|---|---|---|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|
|**Option**|**Name**|**Description**|
|[0]*|Sum|Sums both external and preset reference sources.|
|[1]|External/Preset|Use either the preset or the external reference source. Shift<br>between external and preset via a command or a digital input.|

#### 3-05 On Reference Window

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 999999.999|
|---|---|---|---|
||||ReferenceFeedbackUnit|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|Int32|**Change during operation:**|True|

Enter the tolerance window for on-reference status. Depending on the option selected in parameter 1-00 Configuration Mode, this parameter defines the following:

- Speed mode: Speed window for on-reference status.

- Torque mode: Torque window for on-reference status.

## 5.5.2 3-1* References

Select the preset references. Select [16] Preset ref bit 0, [17] Preset ref bit 1, or [18] Preset ref bit 2 for the corresponding digital inputs in parameter group 5-1* Digital Inputs.

#### 3-10 Preset Reference

|**Default value:**|0%|**Parameter type:**|Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Enter up to 8 different preset references (0–7) in this parameter, using array programming. The preset reference is stated as a percentage of the value RefMAX (parameter 3-03 Maximum Reference). If a RefMIN different from 0 (parameter 3-02 Minimum Reference) is programmed, the preset reference is calculated as a percentage of the full reference range, that is on the basis of the difference between RefMAX and RefMIN. Afterwards, the value is added to RefMIN. When using preset references, select preset reference bit 0/1/2 [16], [17] or [18] for the corresponding digital inputs in parameter group 5-1* Digital Inputs.

<span id="page-123"></span>

![](../_img/p0123-01.png){width=682px}

**Figure 45: Preset Reference**

![](../_img/p0123-03.png){width=682px}

**Figure 46: Preset Reference Scheme**

**Table 20: Preset Referenece Bits**

|**Preset ref. bit**|**2**|**1**|**0**|
|---|---|---|---|
|Preset ref. 0|0|0|0|
|Preset ref. 1|0|0|1|
|Preset ref. 2|0|1|0|
|Preset ref. 3|0|1|1|
|Preset ref. 4|1|0|0|
|Preset ref. 5|1|0|1|
|Preset ref. 6|1|1|0|
|Preset ref. 7|1|1|1|

<span id="page-124"></span>

#### 3-11 Jog Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

The jog speed is a fixed output speed at which the drive is running when the jog function is activated. See also parameter 3-80 Jog/ Homing Ramp Time.

#### 3-13 Reference Site

|**Default value:**|[0] Linked to hand/auto|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select which reference site to activate.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Linked to hand/auto|Use local reference when in hand-on mode, or remote reference<br>when in auto-on mode.|
|[1]|Remote|Use remote reference in both hand-on mode and auto-on mode.|
|[2]|Local|Use local reference in both hand-on and auto-on mode.|
|||**NOTE:**When set to[2] Local, the drive starts with this setting<br>again after a power-down.|
|[3]|Linked to H/A MCO|Select this option to enable the FFACC factor in parameter32-66<br>Acceleration Feed-Forward. Enabling FFACC reduces jitter and<br>makes the transmission from the motion controller to the control<br>card of the drive faster. This leads to faster response times for<br>dynamic applications and position control. For more information<br>about FFACC, see VLT® Motion Control MCO 305 Operating<br>Instructions.|

#### 3-14 Preset Relative Reference

|**Default value:**|0%|**Parameter type:**|Range, -100 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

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

|**Default value:**|[1] Analog input 53|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the reference input to be used for the 1st reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function||
|[1]*|Analog Input 53||
|[2]|Analog Input 54||
|[7]|Frequency Input 29||
|[8]|Frequency Input 33||
|[11]|Local Bus Reference|Reference from terminals 68 and 69.|
|[20]|Digital Potmeter||
|[21]|Analog Input X30/11|VLT® General Purpose I/O MCB 101|
|[22]|Analog Input X30/12|VLT® General Purpose I/O MCB 101|
|[23]|Analog Input X42/1||
|[24]|Analog Input X42/3||
|[25]|Analog Input X42/5||
|[29]|Analog Input X48/2||
|[30]|Ext. closed loop 1||
|[31]|Ext. closed loop 2||
|[32]|Ext. closed loop 3||

<span id="page-126"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[35]|Digital input select|The drive selects AI53 or AI54 as the reference source based on<br>the input signal defined in option[42] Ref source bit 0as 1 of the<br>digital inputs. For more information, see parameter group5-1*<br>Digital Inputs,[42] Ref source bit 0.|
|[37]|Analog Input X49/1||
|[38]|Analog Input X49/3||
|[39]|Analog Input X49/5||
|[133]|Fieldbus REF 1||
|**3-16 Reference R**|**esource 2**||
|**Default value**|[0] No function|**Parameter type:**<br>Option|
|**Setup:**|All setups|**Conversion index:**<br>–|
|**Data type:**|Uint8|**Change during operation:**<br>True|

Select the reference input to be used for the 2nd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Analog Input 53||
|[2]|Analog Input 54||
|[7]|Frequency Input 29||
|[8]|Frequency Input 33||
|[11]|Local Bus Reference|Reference from terminals 68 and 69.|
|[15]|MCO Encoder 1 X56||
|[20]|Digital Potmeter||
|[21]|Analog Input X30/11|VLT® General Purpose I/O MCB 101|
|[22]|Analog Input X30/12|VLT® General Purpose I/O MCB 101|
|[23]|Analog Input X42/1||
|[24]|Analog Input X42/3||
|[25]|Analog Input X42/5||
|[29]|Analog Input X48/2||
|[30]|Ext. closed loop 1||
|[31]|Ext. closed loop 2||
|[32]|Ext. closed loop 3||
|[35]|Digital input select|The drive selects AI53 or AI54 as the reference source based on|
|||the input signal defined in option[42] Ref source bit 0as 1 of the|
|||digital inputs. For more information, see parameter group5-1*|
|||Digital Inputs, option[42] Ref source bit 0.|
|[37]|Analog Input X49/1||

<span id="page-127"></span>

|**Option**|**Name**|**Description**||
|---|---|---|---|
|[38]|Analog Input X49/3|||
|[39]|Analog Input X49/5|||
|[133]<br>**-17 Reference R**|Fieldbus REF 1<br>**esource 3**|||
|**Default value:**|[0] No function|**Parameter type:**|Option|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

### 3-17 Reference Resource 3

Select the reference input to be used for the 3rd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|No function||
|[1]|Analog Input 53||
|[2]|Analog Input 54||
|[7]|Frequency Input 29||
|[8]|Frequency Input 33||
|[11]|Local Bus Reference|Reference from terminals 68 and 69.|
|[20]|Digital Potmeter||
|[21]|Analog Input X30/11||
|[22]|Analog Input X30/12||
|[23]|Analog Input X42/1||
|[24]|Analog Input X42/3||
|[25]|Analog Input X42/5||
|[29]|Analog Input X48/2||
|[30]|Ext. closed loop 1||
|[31]|Ext. closed loop 2||
|[32]|Ext. closed loop 3||
|[35]|Digital input select|The drive selects AI53 or AI54 as the reference source based on|
|||the input signal defined in option[42] Ref source bit 0as 1 of the|
|||digital inputs. For more information, see parameter group5-1*|
|||Digital inputs,[42] Ref source bit 0.|
|[37]|Analog Input X49/1||
|[38]|Analog Input X49/3||
|[39]|Analog Input X49/5||
|[133]|Fieldbus REF 1||

<span id="page-128"></span>

### 3-19 Jog Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter a value for the jog speed nJOG, which is a fixed output speed. The drive runs at this speed when the jog function is activated. The maximum limit is defined in parameter 4-13 Motor Speed High Limit [RPM]. See also parameter 3-80 Jog/Homing Ramp Time.

## 5.5.3 3-4* Ramp 1

Configure the ramp times for each of the 2 ramps (parameter group 3-4* Ramp 1 and parameter group 3-5* Ramp 2).

![](../_img/p0128-06.png){width=683px}

**Figure 49: Ramp 1**

### 3-41 Ramp 1 Ramp Up Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the ramp-up time, that is the acceleration time from 0 RPM to parameter 1-25 Motor Nominal Speed. Select a ramp-up time such that the output current does not exceed the current limit in parameter 4-18 Current Limit during ramping. See ramp-down time in parameter 3-42 Ramp 1 Ramp Down Time.

### 3-42 Ramp 1 Ramp Down Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the ramp-down time, that is the deceleration time from parameter 1-25 Motor Nominal Speed–0 RPM. Select a ramp-down time preventing overvoltage from arising in the inverter due to regeneratibe operation of the motor. The ramp-down time should also be long enough to prevent that the generated current exceeds the current limit set in parameter 4-18 Current Limit See ramp-up time in parameter 3-41 Ramp 1 Ramp Up Time.

![](../_img/p0128-14.png){width=701px}

<span id="page-129"></span>

## 5.5.4 3-5* Ramp 2

To select ramp parameters, see parameter group 3-4* Ramp 1.

### 3-51 Ramp 2 Ramp Up Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the ramp-up time, that is the acceleration time from 0 RPM to parameter 1-25 Motor Nominal Speed. Select a ramp-up time such that the output current does not exceed the current limit in parameter 4-18 Current Limit during ramping. See ramp-down time in parameter 3-52 Ramp 2 Ramp Down Time.

### 3-52 Ramp 2 Ramp Down Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.10 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the ramp-down time, that is the deceleration time from parameter 1-25 Motor Nominal Speed–0 RPM. Select a ramp-down time preventing overvoltage from arising in the inverter due to regeneratibe operation of the motor. The ramp-down time should also be long enough to prevent that the generated current exceeds the current limit set in parameter 4-18 Current Limit See ramp-up time in parameter 3-51 Ramp 2 Ramp Up Time.

## 5.5.5 3-8* Other Ramps

### 3-80 Jog Ramp Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.1 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the jog ramp time, that is the acceleration/deceleration time between 0 RPM and the nominal motor speed (nM,N) (set in parameter 1-25 Motor Nominal Speed). Ensure that the resulting output current required for the given jog ramp time does not exceed the current limit in parameter 4-18 Current Limit. The jog ramp time starts after activating a jog signal via the control panel, a selected digital input, or the serial communication port.

<span id="page-130"></span>

![](../_img/p0130-01.png){width=331px}

![](../_img/p0130-02.png){width=10px}

**Figure 50: Jog Ramp Time**

### 3-81 Quick Stop Ramp Time

|**Default value:**|Size related|**Parameter type:**|Range,|1 - 3600 s|
|---|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-2||
|**Data type:**|Uint32|**Change during operation:**|True||

Enter the quick–stop ramp-down time, that is the deceleration time from the synchronous motor speed to 0 RPM. Ensure that no resulting overvoltage occurs in the inverter due to regenerative operation of the motor required to achieve the given ramp-down time. Ensure also that the generated current required to achieve the given ramp-down time does not exceed the current limit (set in parameter 4-18 Current Limit). Quick stop is activated with a signal on a selected digital input, or via the serial communication port.

![](../_img/p0130-07.png){width=683px}

**Figure 51: Quick Stop Ramp Time**

### 3-84 Initial Ramp Time

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|

![](../_img/p0130-11.png){width=701px}

<span id="page-131"></span>

|**Data type:**<br>Uint16|**Change during operation:**|True|
|---|---|---|

Enter the initial ramp-up time from 0 speed to motor speed low limit (parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz]). Submersible deep-well pumps can be damaged by running below minimum speed. A fast ramp time below minimum pump speed is recommended. This parameter may be applied as a fast ramp rate from 0 speed to motor low speed limit, see the figure below.

![](../_img/p0131-03.png){width=682px}

**Figure 52: Initial and Final Ramp Time**

### 3-85 Check Valve Ramp

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 650 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

To protect ball check valves in a stop situation, the check valve ramp can be utilized as a slow ramp rate from parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] to check valve ramp and speed, which is set in parameter 3-86 Check Valve Ramp End Speed [RPM] or parameter 3-87 Check Valve Ramp End Speed [hz]. When parameter 3-85 Check Valve Ramp Time is different from 0 s, the check valve ramp time is effectuated and is used to ramp down the speed from motor speed low limit to the check valve end speed in parameter 3-86 Check Valve Ramp End Speed [RPM] or parameter 3-87 Check Valve Ramp End Speed [Hz]. See the figure below.

![](../_img/p0131-08.png){width=682px}

**Figure 53: Check Valve Ramp**

### 3-86 Check Valve Ramp End Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-11 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the speed in [RPM] below motor speed low limit where the check valve is expected to be closed. Check that the valve is no longer active.

<span id="page-132"></span>

### 3-87 Check Valve Ramp End Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-12|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

Set the speed in [Hz] below motor speed low limit where the check valve ramp is no longer active.

### 3-88 Final Ramp Time

|**Default value:**|0 s|**Parameter type:**|Range, 0 - 60 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the final ramp time to be used when ramping down from parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] to 0 speed.

Submersible deep-well pumps can be damaged by running below minimum speed. A fast ramp time below minimum pump speed is recommended. This parameter may be applied as a fast ramp rate from parameter 4-11 Motor Speed Low Limit [RPM] or parameter 4-12 Motor Speed Low Limit [Hz] to 0 speed.

## 5.5.6 3-9* Digital Pot.Meter

Use the digital potentiometer function to increase or decrease the actual reference by adjusting the setup of the digital inputs using the functions increase, decrease, or clear. To activate the function, at least 1 digital input must be set to increase or decrease.

### 3-90 Step Size

|**Default value:**|0.10%|**Parameter type:**|Range, 0.01 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter the increment size required for increase/decrease as a percentage of the synchronous motor speed, ns. If increase/decrease is activated, the resulting reference is increased or decreased by the value set in this parameter.

### 3-91 Ramp Time

|**Default value:**|1 s|**Parameter type:**|Range, 0 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the ramp time, that is the time for adjustment of the reference 0–100% of the specified digital potentiometer function (increase, decrease, or clear). If increase/decrease is activated for longer than the ramp delay period specified in parameter 3-95 Ramp Delay, the actual reference is ramped up/down according to this ramp time. The ramp time is defined as the time used to adjust the reference by the step size specified in parameter 3-90 Step Size.

### 3-92 Power Restore

|**Default value:**|[0] Off|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

<span id="page-133"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Off|Resets the digital potentiometer reference to 0% after power-up.|
|[1]|On|Restores the most recent digital potentiometer reference at|
|||power-up.|
|**3-93 Maximum L**|**imit**||
|**Default value:**|100%|**Parameter type:**<br>Range, -200 - 200%|
|**Setup:**|All setups|**Conversion index:**<br>0|
|**Data type:**|Int16|**Change during operation:**<br>True|

Set the maximum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

### 3-94 Minimum Limit

|**Default value:**|0%|**Parameter type:**|Range, -200 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Int16|**Change during operation:**|True|

Set the minimum allowed value for the resulting reference. This is recommended if the digital potentiometer is used for fine-tuning of the resulting reference.

### 3-95 Ramp Delay

|**Default value:**|Size related|**Parameter type:**|Range, 0 - 0|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-3|
|**Data type:**|TimD|**Change during operation:**|True|

Enter the delay required from activation of the digital potentiometer function until the drive starts to ramp the reference. With a delay of 0 ms, the reference starts to ramp when increase/decrease is activated. See also parameter 3-91 Ramp Time.

![](../_img/p0133-09.png){width=682px}

**Figure 54: Ramp Delay, Case 1**

<span id="page-134"></span>

![](../_img/p0134-01.png){width=683px}

**Figure 55: Ramp Delay, Case 2**
