# 6.5.9 3-8* Other Ramps

## 3-80 Jog/Homing Ramp Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 3600 s|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the jog ramp time, that is the acceleration/deceleration time between 0 RPM and the rated motor frequency ns. Ensure that the resulting output current required for the given jog ramp time does not exceed the current limit in parameter 4-18 Current Limit. The jog ramp time starts after activation of a jog signal via the LCP, a selected digital input, or the serial communication port. When jog state is disabled, then the normal ramping times are valid.

![](../../_img/p0172-05.png){width=682px}

**Figure 57: Jog Ramp Time**

## 3-81 Quick Stop Ramp Time

|**Default value:**|Size related|**Parameter type:**|Range, 0.01 - 3600 s|
|---|---|---|---|
|**Setup:**|2 setups|**Conversion index:**|-2|
|**Data type:**|Uint32|**Change during operation:**|True|

Enter the quick-stop ramp-down time, that is the deceleration time from the synchronous motor speed to 0 RPM. Ensure that no resulting overvoltage occurs in the inverter due to regenerative operation of the motor required to achieve the given ramp-down time. Ensure also that the generated current required to achieve the given ramp-down time does not exceed the current limit (set in parameter 4-18 Current Limit). Quick stop is activated with a signal on a selected digital input, or via the serial communication port.

<span id="page-173"></span>

![](../../_img/p0173-01.png){width=682px}

**Figure 58: Quick Stop Ramp Time**

## 3-82 Quick Stop Ramp Type

|**Default value:**|[1] Linear|**Parameter type:**|Option|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|–|
|**Data type:**|Uint8|**Change during operation:**|True|

Select the ramp type, depending on requirements for acceleration/deceleration. A linear ramp gives constant acceleration during ramping. An S-ramp gives non-linear acceleration, compensating for jerk in the application.

|**Option**|**Name**|**Description**|
|---|---|---|
|[0]*|Linear||
|[1]|S-ramp Const Jerk|Acceleration with the lowest possible jerk.|
|[2]|S-ramp Const Time|S-ramp based on the values set in parameter3-83 Quick Stop S-|
|||ramp Ratio at Decel. Startand parameter3-84 Quick Stop S-ramp|
|||Ratio at Decel. End.|

## 3-83 Quick Stop S-ramp Ratio at Decel. Start

|**Default value:**|50%|**Parameter type:**|Range, 1 - 99%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

Enter the proportion of the total ramp-up time (parameter 3-41 Ramp 1 Ramp Up Time) where the deceleration torque increases. The larger the percentage value, the greater the jerk compensation achieved, and thus the lower the torque jerks in the application.

## 3-84 Quick Stop S-ramp at Decel. End

|**Default value:**|50%|**Parameter type:**|Range, 1 - 99%|
|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|0|
|**Data type:**|Uint8|**Change during operation:**|True|

![](../../_img/p0173-12.png){width=720px}

<span id="page-174"></span>

## 3-89 Ramp Lowpass Filter Time

|**Default value:**|1 ms|**Parameter type:**|Range,|1 - 200 ms|
|---|---|---|---|---|
|**Setup:**|All setups|**Conversion index:**|-4||
|**Data type:**|Uint16|**Change during operation:**|True||

Use this parameter to set how smoothly the speed changes.
