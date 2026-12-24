# Group 5.1 Application Status

### P 5.1.1 Motor Ctrl. Status Word

Shows the motor control status word.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1714|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 36: Motor Ctrl. Status Word Bit Descriptions**

|**Bit**|**Description**|
|---|---|
|0|Ready|
|1|Run|
|2|Reverse|
|3|Fault|
|4|Reserved|
|5|At reference|
|6|Zero speed|
|7|Protection mode active|

### P 5.1.2 Motor Ctrl. Ready Status Word

Shows the motor control ready status word. All status bits must be true before the drive is ready.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1716|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 37: Motor Ctrl. Ready Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Run Enable high.|
|1|No fault active.|
|2|DC-link precharging done.|
|3|DC Voltage within limits.|
|4|Power manager initialized.|
|5|Brake test not running.|
|6|System software is not blocking start.|
|7|Grid voltage within limits.|
|8|Temperature within limits.|
|9|Valid motor data.|
|10|Valid control configuration.|

<span id="page-139"></span>

### P 5.1.3 Motor Regulator Status Word

Shows the current state of the motor regulator status word. The status word indicates if a limit controller is active.

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1715|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 38: Motor Regulator Status Word bit descriptions**

|**Bit**|**Description**|
|---|---|
|0|Current limit control active (motoring side).|
|1|Current limit control active (generator side).|
|2|Torque limit control active (motoring side).|
|3|Torque limit control active (generator side).|
|4|Overvoltage control active.|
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

**Table 39: Fault Status Word 1 bit descriptions**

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

<span id="page-140"></span>

**Table 39: Fault Status Word 1 bit descriptions -** (continued)

|**Bit**|**Description**|**Event number**|
|---|---|---|
|10|Fieldbus communication|5162, 4256, 4257, 4258, 4260, 4261, 4263, 4265,|
|||4266 ,4267, 4268, 4269, 4280, 4281, 4270, 4271, 4272,<br>4273, 4282, 4274, 4275, 4276, 4277, 4283, 4278, 4279|
|11|HMI connection|5141, 5142|
|12|Feedback connection|4418|
|13|Thermistor input|5157|
|14|Auxiliary device (temperature)|4200, 4201, 4203, 4202|
|15|External temperature measurement|5132, 5133, 5134, 5135, 5136, 5137, 5158|

### P 5.1.8 Warning Status Word 1

Shows the warning status word 1.

|**Default Value:**|–|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|6205|**Unit:**|–|
|**Data Type:**|DWORD|**Access Type:**|–|

**Table 40: Warning Status Word 1 bit descriptions**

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

<span id="page-141"></span>

|**Default Value:**|NA|**Parameter Type:**|Range (\* — \*)|
|---|---|---|---|
|**Parameter Number:**|1608|**Unit:**|–|
|**Data Type:**|WORD|**Access Type:**|Read Only|

**Table 41: Application Status Word bit descriptions**

|**Bit**|**Bit = False**|**Bit = True**|
|---|---|---|
|0|Reserved|Reserved|
|1|Inching not Active|Inching Active|
|2|Process Control not Active|Process Control Active|
|3|Reserved|Reserved|
|4|Reserved|Reserved|
|5|Reserved|Reserved|
|6|Reserved|Reserved|
|7|Reserved|Reserved|
|8|Reserved|Reserved|
|9|Reserved|Reserved|
|10|Reserved|Reserved|
|11|Reserved|Reserved|
|12|Reserved|Reserved|
|13|Normal Reference|Freeze Reference|
|14|Normal Reference|Reverse Reference|
|15|Speed Within Limits|Speed Limit Active|

### P 5.1.32 Logic State

Shows the current active state in Logic.

|**Default Value:**|NA|**Parameter Type:**|Selection|
|---|---|---|---|
|**Parameter Number:**|21094|**Unit:**|–|
|**Data Type:**|UINT|**Access Type:**|Read/Write|

The following are the selections for the parameter.

|**Selection Number**|**Selection Name**|**Selection Description**|
|---|---|---|
|0|No State|No state active.|
|1|State 1|State 1 active.|
|2|State 2|State 2 active.|
|3|State 3|State 3 active.|
|4|State 4|State 4 active.|
|5|State 5|State 5 active.|

<span id="page-142"></span>

### P 5.1.33 Logic Time In Current State

Shows the time that the current state in Logic has been active.

|**Default Value:**|NA|**Parameter Type:**|Range (0 — 36000000)|
|---|---|---|---|
|**Parameter Number:**|21095|**Unit:**|s|
|**Data Type:**|REAL|**Access Type:**|Read/Write|
