# 6.5.2 3-1* References

Select the preset references. Select Preset ref. bit 0/1/2 [16[, [17], or [18] for the corresponding digital inputs in parameter group 5-1* Digital Inputs.

### 3-10 Preset Reference

|**Default value:**|0%|**Parameter type:**|Array [8]|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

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

### 3-11 Jog Speed [Hz]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-14 Hz|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-1|
|**Data type:**|Uint16|**Change during operation:**|True|

The jog speed is a fixed output speed at which the drive is running when the jog function is activated. See also parameter 3-80 Jog/ Homing Ramp Time.

### 3-12 Catch Up/Slow Down Value

|**Default value:**|0%|**Parameter type:**|Range, 0 - 100%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int16|**Change during operation:**|True|

Enter a percentage (relative) value to be either added to or deducted from the actual reference for catch up or slow down. If catch up is selected via 1 of the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input), the percentage (relative) value is added to the total reference. If slow down is selected via 1 of the digital inputs (parameter 5-10 Terminal 18 Digital Input to parameter 5-15 Terminal 33 Digital Input), the percentage (relative) value is deducted from the total reference. Obtain extended functionality with the DigiPot function. See parameter group 3-9* Digital Potentiometer.

<span id="page-146"></span>

### 3-13 Reference Site

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select which reference site to activate.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|Linked to hand/auto|Use local reference when in hand-on mode, or remote reference<br>when in auto-on mode.|
|[1]|Remote|Use remote reference in both hand-on mode and auto-on mode.|
|[2]|Local|Use local reference in both hand-on and auto-on mode.|
|||NOTE:When set to[2] Local, the drive starts with this setting again<br>after a power-down.|
|[3]|Linked to H/A MCO|Select this option to enable the FFACC factor in parameter32-66<br>Acceleration Feed-Forward. Enabling FFACC reduces jitter and<br>makes the transmission from the motion controller to the control<br>card of the drive faster. This leads to faster response times for<br>dynamic applications and position control. For more information<br>about FFACC, see VLT® Motion Control MCO 305 Operating<br>Instructions.|

### 3-14 Preset Relative Reference

|**Default value:**|0%|**Parameter type:**|Range, -200 - 200%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Int32|**Change during operation:**|True|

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

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the reference input to be used for the 1st reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference. Select the speed reference source in parameter 3-15 Reference Resource 1 when parameter 1-00 Configuration Mode is set to [9] Positioning in positioning mode.

NOTE: The options [3],[4], and [5] are only available in FC 302 with IMC software version 48.0X and newer.

NOTE: The options [6], [12], [13], and [14] are only available in FC 302 with IMC software version 48.3X and newer.

NOTE: The options [15] and [16] are only available in FC 302 with IMC software version 48.4X and newer.

![](../../_img/p0147-09.png){width=703px}

<span id="page-148"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[12]|Preset Reference|Select this option to set the speed reference in parameter3-10<br>Preset Referencetogether with the preset target in parameter3-20<br>Preset Targetto calculate speed profile for positioning.|
|[13]|24V Encoder 27/29||
|[14]|MCB 102 Absolute||
|[15]|MCO Encoder 1 X56||
|[16]|MCO Encoder 2 X55||
|[20]|Digital Potmeter||
|[21]|Analog Input X30/11|VLT® General Purpose I/O MCB 101|
|[22]|Analog Input X30/12|VLT® General Purpose I/O MCB 101|
|[29]|Analog Input X48/2||
|[37]|Analog Input X49/1||
|[38]|Analog Input X49/3||
|[39]|Analog Input X49/5||

### 3-16 Reference Resource 2

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the reference input to be used for the 2nd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference. When parameter 1-00 Configuration Mode is set to [9] Positioning. Configure parameter 3-16 Reference Resource 2 to select the source for target position.

NOTE: The options [3],[4], and [5] are only available in FC 302 with IMC software version 48.0X and newer.

NOTE: The options [6], [12], [13], and [14] are only available in FC 302 with IMC software version 48.3X and newer.

NOTE: The options [15] and [16] are only available in FC 302 with IMC software version 48.4X and newer.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function||
|[1]|Analog Input 53||
|[2]|Analog Input 54||
|[3]|24V Encoder 32/33|Single signal generated from 24 V High Threshold Logic (HTL)<br>encoder connected to terminals 32 and 33. Configure the 24 V|
|||encoder interface in parameter group5–7* 24 V Encoder Option.|
|||Program terminals 32/33 to[0] No operation.|

![](../../_img/p0148-09.png){width=701px}

<span id="page-149"></span>

|**Option**|**Name**|**Description**|
|---|---|---|
|[4]|MCB 102|This is only available for VLT® Encoder Option MCB 102. Configure<br>the encoder interface in parameter groups17-0* Encoder<br>Interface,17-1* Inc. Enc. Interface, and17-2* Abs. Enc. Interface.|
|[5]|MCB 103|This is only available for VLT® Resolver Option MCB 103. Configure<br>the resolver interface in parameter group17-5* Resolver Interface.|
|[6]|Virtual Master|Master signal for the drive which hosts the virtual master without<br>an external connection. This option is only active when option<br>[10] Synchronizationis selected in parameter1-00 Configuration<br>Mode.|
|[7]|Frequency Input 29||
|||NOTE:This option is only available in FC 302.|
|[8]|Frequency Input 33||
|[11]|Local Bus Reference|Reference from terminals 68 and 69.|
|[12]|Preset Reference||
|[13]|24V Encoder 27/29|Single signal generated from 24 V High Threshold Logic (HTL)<br>encoder connected to terminals 27 and 29. Configure the 24 V<br>encoder interface in parameter group5.7* 24 V Encoder Input.<br>Program terminals 27/29 to[0] No operation.|
|[14]|MCB 102 Absolute|The option is only available for VLT® Encoder Option MCB 102<br>with version 4.00 and newer and when parameter17-00 Encoders<br>Connectedis set to option[1] Two Encoders.|
|[15]|MCO Encoder 1 X56||
|[16]|MCO Encoder 2 X55||
|[20]|Digital Potmeter||
|[21]|Analog Input X30/11|VLT® General Purpose I/O MCB 101|
|[22]|Analog Input X30/12|VLT® General Purpose I/O MCB 101|
|[29]|Analog Input X48/2||
|[37]|Analog Input X49/1||
|[38]|Analog Input X49/3||
|[39]|Analog Input X49/5||

### 3-17 Reference Resource 3

|**Default value:**|–|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the reference input to be used for the 3rd reference signal. Parameter 3-15 Resource Reference 1, parameter 3-16 Resource Reference 2, and parameter 3-17 Resource Reference 3 define up to 3 different reference signals. The sum of these reference signals defines the actual reference.

NOTE: The options [3], [4], and [5] are only available in FC 302 with IMC software version 48.0X and newer.

<span id="page-150"></span>

NOTE: The options [6], [12], [13], and [14] are only available in FC 302 with IMC software version 48.3X and newer.

NOTE: The options [15] and [16] are only available in FC 302 with IMC software version 48.4X and newer.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]|No function||
|[1]|Analog Input 53||
|[2]|Analog Input 54||
|[3]|24V Encoder 32/33||
|[4]|MCB 102||
|[5]|MCB 103||
|[6]|Virtual Master||
|[7]|Frequency Input 29||
|||NOTE:This option is only available in FC 302.|
|[8]|Frequency Input 33||
|[11]|Local Bus Reference|Reference from terminals 68 and 69.|
|[12]|Preset Reference||
|[13]|24V Encoder 27/29||
|[14]|MCB 102 Absolute||
|[15]|MCO Encoder 1 X56||
|[16]|MCO Encoder 2 X55||
|[20]|Digital Potmeter||
|[21]|Analog Input X30/11||
|[22]|Analog Input X30/12||
|[29]|Analog Input X48/2||
|[37]|Analog Input X49/1||
|[38]|Analog Input X49/3||
|[39]|Analog Input X49/5||

### 3-18 Relative Scaling Reference Resource

|**Default value:**|[0] No function|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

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

|**Option**|**Name**|**Description**|
|---|---|---|
|[29]|Analog Input X48/2||
|[37]|Analog Input X49/1||
|[38]|Analog Input X49/3||
|[39]|Analog Input X49/5||

## 3-19 Jog Speed [RPM]

|**Default value:**|Size related|**Parameter type:**|Range, 0 - par. 4-13 RPM|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|67|
|**Data type:**|Uint16|**Change during operation:**|True|

Enter a value for the jog speed nJOG, which is a fixed output speed. The drive runs at this speed when the jog function is activated. The maximum limit is defined in parameter 4-13 Motor Speed High Limit [RPM]. See also parameter 3-80 Jog/Homing Ramp Time.
