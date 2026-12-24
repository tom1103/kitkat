# 8.7.2 Group 5.1 Application Status

### P 5.1.1 Motor Ctrl. Status Word

Shows the motor control status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1714|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 92: Motor Ctrl. Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Ready|
|1|Run|
|2|Reverse|
|3|Fault|
|4|Reserved|

<span id="page-180"></span>

**Table 92: Motor Ctrl. Status Word bit descriptions -** (continued)

|**Bit**|**Description**|
|---|---|
|5|At reference|
|6|Zero speed|
|7|Protection mode active|

### P 5.1.2 Motor Ctrl. Ready Status Word

Shows the motor control ready status word. All status bits must be true before the drive is ready.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1716|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 93: Motor Ctrl. Ready Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Run Enable high.|
|1|No fault active.|
|2|DC-link pre-charging done.|
|3|DC Voltage within limits.|
|4|Power manager initialized.|
|5|Brake test not running.|
|6|System software is not blocking start.|
|7|Grid voltage within limits.|
|8|Temperature within limits.|
|9|Valid motor data.|
|10|Valid control configuration.|

### P 5.1.3 Motor Regulator Status Word

Shows the current state of the motor regulator status word. The status word indicates if a limit controller is active.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1715|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 94: Motor Regulator Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Current limit control active (motoring side).|
|1|Current limit control active (generator side).|
|2|Torque limit control active (motoring side).|
|3|Torque limit control active (generator side).|
|4|Overvoltage control active.|

<span id="page-181"></span>

**Table 94: Motor Regulator Status Word bit descriptions -** (continued)

|**Bit**|**Description**|
|---|---|
|5|Undervoltage control active.|
|6|Power limit control active (motoring side).|
|7|Power limit control active (generator side).|
|8|Speed limit control active.|
|9|AC-brake control active.|

### P 5.1.5 Fault Status Word 1

Shows the fault status word 1.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6203|**Unit:**|–|
|**Data Type:**|DWORD|**Access Type:**|–|

**Table 95: Fault Status Word 1 bit descriptions**

|**Bit**|**Description**|**Event number**|
|---|---|---|
|0|Overcurrent|4384, 4373, 5170, 4368, 4369, 4375, 4377, 4380, 4097|
|1|Overvoltage|4164, 4162, 4144 4145|
|2|Undervoltage|4165, 4146|
|3|Unit temperature high|4117, 4118, 4119|
|4|Unit temperature low|4116|
|5|Control board overtemperature|4121, 4122, 4123, 4120|
|6|Input phase|4160, 4163|
|7|Output phase|4175, 4176|
|8|Ground fault|4379, 4352, 4353, 4354, 4355|
|9|Fan failure|4128, 4129, 4133, 4130|
|10|Fieldbus communication|5162, 4256, 4257, 4258, 4260, 4261, 4263, 4265,<br>4266 ,4267, 4268, 4269, 4280, 4281, 4270, 4271, 4272,<br>4273, 4282, 4274, 4275, 4276, 4277, 4283, 4278, 4279|
|11|HMI connection|5141, 5142|
|12|Feedback connection|4418|
|13|Thermistor input|5157|
|14|Auxiliary device (temperature)|4200, 4201, 4203, 4202|
|15|External temperature measurement|5132, 5133, 5134, 5135, 5136, 5137, 5158|

### P 5.1.8 Warning Status Word 1

Shows the warning status word 1.

|**Default Value:**<br>–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|
|**Parameter Number:**<br>6205|**Unit:**|–|

![](../../_img/p0181-11.png){width=720px}

<span id="page-182"></span>

|**Data Type:**|DWORD|**Access Type:**<br>–|
|---|---|---|

**Table 96: Warning Status Word 1 bit descriptions**

|**Bit**|**Description**|**Event number**|
|---|---|---|
|0|Overcurrent|4384, 4373, 5170, 4368, 4369, 4375, 4377, 4380, 4097|
|1|Overvoltage|4164, 4162, 4144 4145|
|2|Undervoltage|4165, 4146|
|3|Unit temperature high|4117, 4118, 4119|
|4|Unit temperature low|4116|
|5|Control board overtemperature|4121, 4122, 4123, 4120|
|6|Input phase|4160, 4163|
|7|Output phase|4175, 4176|
|8|Ground fault|4379, 4352, 4353, 4354, 4355|
|9|Fan failure|4128, 4129, 4133, 4130|
|10|Fieldbus communication|5162, 4256, 4257, 4258, 4260, 4261, 4263, 4265,<br>4266 ,4267, 4268, 4269, 4280, 4281, 4270, 4271, 4272,<br>4273, 4282, 4274, 4275, 4276, 4277, 4283, 4278, 4279|
|11|HMI connection|5141, 5142|
|12|Feedback connection|4418|
|13|Thermistor input|5157|
|14|Auxiliary device (temperature)|4200, 4201, 4203, 4202|
|15|External temperature measurement|5132, 5133, 5134, 5135, 5136, 5137, 5158|

### P 5.1.13 Application Status Word

Shows the application-specific status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1608|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 97: Application Status Word bit descriptions**

|**Bit**|**Bit = False**|**Bit = True**|
|---|---|---|
|0|Local Control|Remote Control|
|1|Jogging not Active|Jogging Active|
|2|Reserved|Reserved|
|3|-|Start Interlock|
|4|STO Not Active|STO Active|
|5|No Warning|Warning Active|
|6|No Fault|Fault Active|
|7|No Homing Attained|Homing Attained|

<span id="page-183"></span>

**Table 97: Application Status Word bit descriptions -** (continued)

|**Bit**|**Bit = False**|**Bit = True**|
|---|---|---|
|8|Not In Sync with Master|In Sync with Master|
|9|Position Error Present|No Position Error|
|10|No Target Reached for Position/Superimposed|Target Reached for Position/Superimposed|
|11|Reserved|Reserved|
|12|Reserved|Reserved|
|13|Normal Reference|Freeze Reference|
|14|Normal Reference|Reverse Reference|
|15|Speed Within Limits|Speed Limit Active|

### P 5.1.22 Motion Error Function Block Instance

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 4294967295)|
|---|---|---|---|
|**Parameter Number:**|1170|**Unit:**|–|
|**Data Type:**|UDINT|**Access Type:**|Read Only|

### P 5.1.23 Motion Error Information

Shows the specific error information which was raised by a function block.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|1171|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read Only|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No motion error||
|1|No communication||
|2|Fault active; Please reset||
|3|Timeout Op mode change||
|4|Internal error||
|5|Command rejected||
|6|Drive not started||
|7|In stopping state||
|8|In homing state||
|9|Unknown drive state||
|10|Executing non-abortable command||
|11|Parameter out of range||
|12|Local Control Active||
|13|Invalid enumeration value||
|14|Internal homing error||

<span id="page-184"></span>

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|15|Home mode not allowed in stopped||
|16|Invalid Home Mode||
|17|Homing error, ending in standstill||
|18|Homing error, not in standstill||
|19|Drive is not homed||
|20|Executing continuous motion||
|21|Executing discrete motion||
|22|Executing synchronized motion||
|23|Invalid Superimposed Mode||
|24|Superimposed error||
|25|Touchprobe timeout||
|26|Not at zero speed||
|256|Too many buffered commands||
|512|Continuous update not applicable for||
||buffered command||

### P 5.1.34 Estimated Motor Temperature

Shows the calculated motor temperature based on the thermal model. This value is an estimate and depends on the correct configuration of the motor parameters.

|**Default Value:**|NA|**Parameter Type:**|Range (-60 — 250)|
|---|---|---|---|
|**Parameter Number:**|1014|**Unit:**|°C|
|**Data Type:**|REAL|**Access Type:**|Read Only|
